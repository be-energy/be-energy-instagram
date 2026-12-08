#!/usr/bin/env python3
"""Reels e historias NARRADOS por la mascota de be-energy (Chispa), con voz en off y subtítulos.

Lo usan render_reel.py (reel con "narrator": "chispa") y render_story.py (historia con story.type "narrated").
Cada escena es como las del reel (cover, point, stat, cta) y además lleva:
  "say":   texto que dice la mascota (voz en off + subtítulos en el bocadillo). Frases cortas y naturales.
  "pose":  opcional: wave (saluda), point (señala el texto), think, rest. Por defecto según el tipo.
  "audio": opcional: grabación real dentro de la carpeta (wav/mp3/m4a) en lugar de la voz sintética.
Arriba se ve el texto de la escena; en medio, el bocadillo con lo que se dice; abajo, la mascota hablando.
"""
import math
import os
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mascot  # noqa: E402
import music  # noqa: E402
import voice  # noqa: E402
import xmas  # noqa: E402
from render import GREY_L, LIGHT, LIME, TEAL, WHITE, ROOT, bebas, dm, draw_lines, fit  # noqa: E402
from render_reel import FPS, H, M, W, Scene, encode, ease  # noqa: E402

TOP = 250                     # bajo la barra de progreso / interfaz superior
CONTENT_BOTTOM = 740          # fin de la zona de texto principal
BUBBLE_Y = 770                # bocadillo de subtítulos
MASCOT_SCALE = 0.8
MASCOT_Y = 975                # la mascota acaba hacia y=1580 (por encima del pie de Instagram)
LEAD_IN = 0.35                # segundos antes de empezar a hablar en cada escena
TAIL = 0.5                    # segundos tras terminar de hablar
CHARS_PER_S = 15.0            # ritmo estimado si no hay voz
DEFAULT_POSE = {"cover": "wave", "point": "point", "stat": "point", "cta": "wave"}


# ---------------------------------------------------------------- texto principal (arriba)
def _block(sc, text, fontfn, sizes, maxh, color, hl, y, t, lh=1.0, marker=None, stagger=0.12):
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    f, lines, size = fit(probe, text, fontfn, W - 2 * M, maxh, sizes, lh)
    for line in lines:
        yy = y
        sc.add(lambda d, _l, line=line, yy=yy: draw_lines(d, [line], f, M, yy, size, color, hl, lh, marker=marker,
                                                          maxw=W - 2 * M), t)
        y += size * lh
        t += stagger
    return y, t


def _height(text, fontfn, sizes, maxh, lh):
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    _f, lines, size = fit(probe, text, fontfn, W - 2 * M, maxh, sizes, lh)
    return len(lines) * size * lh


def _pill(sc, text, y, t, fill=LIME, color=TEAL):
    k = text.upper()

    def dr(d, _l):
        f = dm(32, 700)
        tw = d.textlength(k, font=f)
        d.rounded_rectangle([M, y, M + tw + 48, y + 62], radius=31, fill=fill)
        d.text((M + 24, y + 12), k, font=f, fill=color)
    sc.add(dr, t, "left")


def build_content(s, dark):
    bg = background(dark)
    sc = Scene(bg, dark)
    y, t = TOP, 0.15
    typ = s["type"]
    txt = WHITE if dark else TEAL
    if typ == "cover":
        h = (96 if s.get("kicker") else 0) + _height(s["title"], bebas, range(190, 90, -6), 400, 0.95)
        y = TOP + max(0, (CONTENT_BOTTOM - TOP - h) / 2 - 20)
        if s.get("kicker"):
            _pill(sc, s["kicker"], y, t)
            y, t = y + 96, t + 0.25
        y, t = _block(sc, s["title"], bebas, range(190, 90, -6), CONTENT_BOTTOM - y - 20, txt, LIME, y, t, 0.95)
    elif typ == "point":
        n = str(s.get("n", ""))
        if n:
            def badge(d, _l, n=n):
                d.ellipse([M, y, M + 110, y + 110], fill=LIME)
                f = bebas(76)
                tw = d.textlength(n.zfill(2), font=f)
                d.text((M + 55 - tw / 2, y + 18), n.zfill(2), font=f, fill=TEAL)
            sc.add(badge, t, "scale")
            y, t = y + 140, t + 0.2
        y, t = _block(sc, s["title"], bebas, range(170, 80, -6), 330, txt, LIME if dark else TEAL, y, t, 0.95,
                      marker=None if dark else LIME)
        if s.get("body") and CONTENT_BOTTOM - y - 30 >= 75:
            _block(sc, s["body"], lambda z: dm(z, 500), range(52, 34, -2), CONTENT_BOTTOM - y - 30,
                   GREY_L if dark else (70, 88, 88), LIME, y + 30, t + 0.15, 1.3)
    elif typ == "stat":
        if s.get("kicker"):
            _pill(sc, s["kicker"], y, t)
            y, t = y + 90, t + 0.2
        y, t = _block(sc, s["value"], bebas, range(260, 120, -10), 260, LIME if dark else TEAL, LIME, y, t, 0.9)
        _block(sc, s.get("label", ""), lambda z: dm(z, 600), range(50, 34, -2), CONTENT_BOTTOM - y - 10,
               txt, LIME, y + 10, t + 0.1, 1.25)
    elif typ == "cta":
        h = _height(s["title"], bebas, range(180, 90, -6), 330, 0.95) + (140 if s.get("button") else 0)
        y = TOP - 20 + max(0, (CONTENT_BOTTOM - TOP - h) / 2 - 20)
        y, t = _block(sc, s["title"], bebas, range(180, 90, -6), 330, txt, LIME, y + 20, t, 0.95)
        if s.get("button"):
            b = s["button"]

            def btn(d, _l, y=y + 40):
                f = dm(44, 700)
                tw = d.textlength(b, font=f)
                d.rounded_rectangle([M, y, M + tw + 80, y + 100], radius=50, fill=LIME)
                d.text((M + 40, y + 24), b, font=f, fill=TEAL)
            sc.add(btn, t + 0.2, "scale")
    return sc


def background(dark):
    img = Image.new("RGB", (W, H), TEAL if dark else LIGHT)
    logo = Image.open(ROOT / "assets" / ("logo_dark.png" if dark else "logo_color.png")).convert("RGBA")
    lw = 150
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    img.paste(logo, (W - M - lw, 140), logo)
    return img


# ---------------------------------------------------------------- decoración animada
def deco(img, t, dark, seed):
    if HAT:  # modo Navidad: nieve que cae y guirnalda que parpadea
        d = ImageDraw.Draw(img)
        cx, cy, r = W // 2, MASCOT_Y + 330, 400
        a0 = (t * 40 + seed * 50) % 360
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 230, fill=LIME if dark else (205, 222, 150), width=16)
        xmas.snow(img, dark, seed=3, t=t, n=30, top=0)
        xmas.garland(img, y=0, t=t, sag=30)
        return
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(seed)
    # anillo que gira detrás de la mascota
    cx, cy, r = W // 2, MASCOT_Y + 330, 400
    a0 = (t * 40 + seed * 50) % 360
    col = LIME if dark else (205, 222, 150)
    d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 230, fill=col, width=16)
    # puntos que flotan hacia arriba
    for k in range(14):
        x0 = rng.uniform(40, W - 40)
        sp = rng.uniform(40, 110)
        ph = rng.uniform(0, H)
        rr = rng.uniform(5, 13)
        y = (ph - t * sp) % (H - 200) + 100
        x = x0 + math.sin(t * 1.3 + k) * 18
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col)


def progress(img, i, n, t, dur, dark):
    d = ImageDraw.Draw(img)
    base = (80, 102, 102) if dark else (214, 220, 208)
    gap, top = 12, 100
    seg = (W - 2 * M - gap * (n - 1)) / n
    for k in range(n):
        x0 = M + k * (seg + gap)
        d.rounded_rectangle([x0, top, x0 + seg, top + 8], radius=4, fill=base)
        fill = 1.0 if k < i else (min(t / dur, 1.0) if k == i else 0)
        if fill > 0:
            d.rounded_rectangle([x0, top, x0 + seg * fill, top + 8], radius=4, fill=LIME)


# ---------------------------------------------------------------- subtítulos en bocadillo
SUB_FONT = 50
SUB_W = W - 2 * M - 70


SHOW = {"be-energy punto es": "be-energy.es", "be energy punto es": "be-energy.es"}


def shown(text):
    """Texto de los subtítulos: deshace grafías pensadas solo para la voz."""
    for a, b in SHOW.items():
        text = text.replace(a, b)
    return text


def word_times(text, speech):
    words = shown(text).split()
    wts = []
    for w in words:
        wt = len(w) + 2
        if w[-1] in ",;:":
            wt += 5
        if w[-1] in ".?!…":
            wt += 9
        wts.append(wt)
    tot = sum(wts) or 1
    out, acc = [], 0.0
    for w, wt in zip(words, wts):
        st = acc / tot * speech
        acc += wt
        out.append((w, st, acc / tot * speech))
    return out


def pages(words):
    """Agrupa palabras en páginas de hasta 2 líneas que caben en el bocadillo."""
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    f = dm(SUB_FONT, 700)
    res, cur, lines, line = [], [], 1, ""
    for i, (w, _, _) in enumerate(words):
        test = (line + " " + w).strip()
        if probe.textlength(test, font=f) > SUB_W:
            if lines == 2:
                res.append(cur)
                cur, lines, line = [], 1, w
            else:
                lines, line = 2, w
        else:
            line = test
        cur.append(i)
        # corta página tras punto si ya hay bastante texto
        if w[-1] in ".?!" and len(cur) >= 4:
            res.append(cur)
            cur, lines, line = [], 1, ""
    if cur:
        res.append(cur)
    return res


def draw_bubble(img, words, pgs, ts, appear):
    if not words or ts < -0.2:
        return
    cur = 0
    for pi, pg in enumerate(pgs):
        if words[pg[0]][1] <= ts:
            cur = pi
    pg = pgs[cur]
    f = dm(SUB_FONT, 700)
    d = ImageDraw.Draw(img)
    # líneas
    lines, line = [], []
    for i in pg:
        test = " ".join(words[j][0] for j in line + [i])
        if line and d.textlength(test, font=f) > SUB_W:
            lines.append(line)
            line = [i]
        else:
            line.append(i)
    lines.append(line)
    lh = int(SUB_FONT * 1.3)
    bh = 60 + lh * 2
    y0 = BUBBLE_Y + int((1 - appear) * 40)
    x0, x1 = M - 10, W - M + 10
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    a = int(255 * appear)
    ld.rounded_rectangle([x0, y0, x1, y0 + bh], radius=44, fill=(255, 255, 255, a), outline=TEAL + (a,), width=6)
    tx = W // 2
    ld.polygon([(tx - 40, y0 + bh - 4), (tx + 30, y0 + bh - 4), (tx - 10, y0 + bh + 60)], fill=(255, 255, 255, a))
    ld.line([(tx - 40, y0 + bh), (tx - 10, y0 + bh + 60), (tx + 30, y0 + bh)], fill=TEAL + (a,), width=6)
    ty = y0 + 30 + (2 - len(lines)) * lh // 2
    for ln in lines:
        txt = " ".join(words[j][0] for j in ln)
        x = (W - ld.textlength(txt, font=f)) / 2
        for j in ln:
            w, st, en = words[j]
            ww = ld.textlength(w, font=f)
            if st <= ts < en:
                ld.rounded_rectangle([x - 8, ty - 4, x + ww + 8, ty + SUB_FONT + 12], radius=12, fill=LIME + (a,))
            col = TEAL if st <= ts else (150, 165, 165)
            ld.text((x, ty), w, font=f, fill=col + (a,))
            x += ww + ld.textlength(" ", font=f)
        ty += lh
    img.paste(layer, (0, 0), layer)


# ---------------------------------------------------------------- mascota
_cache = {}


HAT = False


def mascot_img(mouth, blink, pose, t, look):
    key = (round(mouth * 6), round(blink * 3), pose, int(t * 15) % 90, look, HAT)
    if key not in _cache:
        if len(_cache) > 600:
            _cache.clear()
        im = mascot.draw(mouth=key[0] / 6, blink=key[1] / 3, pose=pose, t=key[3] / 15, look=look, hat=HAT)
        _cache[key] = im.resize((int(im.width * MASCOT_SCALE), int(im.height * MASCOT_SCALE)), Image.LANCZOS)
    return _cache[key]


def blink_at(t):
    ph = (t + 0.7) % 3.4
    return max(0.0, 1 - abs(ph - 0.08) / 0.08) if ph < 0.16 else 0.0


# ---------------------------------------------------------------- montaje
def prepare(folder, scenes, td):
    """Devuelve una lista de escenas con duración, palabras con tiempos y envolvente de boca."""
    out = []
    for i, s in enumerate(scenes):
        say = s.get("say", "").strip()
        au = voice.load_audio(say, Path(td) / f"v{i:02d}.wav", folder, s) if (say or s.get("audio")) else None
        if au:
            data, sr = au
            speech = len(data) / sr
            hop = sr // FPS
            env = np.array([np.sqrt(np.mean(data[k:k + hop] ** 2)) for k in range(0, len(data), hop)] or [0])
            ref = np.percentile(env, 90) or 1
            env = np.clip(env / ref, 0, 1)
            env = np.convolve(env, [0.25, 0.5, 0.25], mode="same")
        else:
            data, sr, env = None, voice.RATE, None
            speech = len(say) / CHARS_PER_S if say else 0
        dur = round(max(LEAD_IN + speech + TAIL, 2.8), 2)
        dark = s["type"] in ("cover", "cta") if "dark" not in s else bool(s["dark"])
        out.append(dict(s=s, say=say, data=data, sr=sr, env=env, speech=speech, dur=dur, dark=dark,
                        words=word_times(say, speech) if say else []))
    return out


def mouth_at(sc, ts):
    if ts < 0 or ts > sc["speech"]:
        return 0.0
    if sc["env"] is not None:
        k = int(ts * FPS)
        return float(sc["env"][min(k, len(sc["env"]) - 1)])
    for w, st, en in sc["words"]:
        if st <= ts < en:
            return 0.35 + 0.65 * abs(math.sin((ts - st) * 13))
    return 0.0


MUSIC_GAIN = 0.22   # volumen de la música de fondo (la voz llega a 1.0)
MUSIC_ON = True


def render_video(folder, scenes, out_name, cover_name=None):
    folder = Path(folder)
    with tempfile.TemporaryDirectory() as td:
        prep = prepare(folder, scenes, td)
        n = len(prep)
        total = sum(p["dur"] for p in prep)
        t0s = np.cumsum([0] + [p["dur"] for p in prep])
        for p in prep:
            p["scene"] = build_content(p["s"], p["dark"])
            p["pages"] = pages(p["words"])

        def frames():
            nfr = int(round(total * FPS))
            for k in range(nfr):
                tg = k / FPS
                i = min(int(np.searchsorted(t0s, tg, side="right")) - 1, n - 1)
                p = prep[i]
                t = tg - t0s[i]
                img = p["scene"].frame(t)
                deco(img, tg, p["dark"], i)
                progress(img, i, n, t, p["dur"], p["dark"])
                ts = t - LEAD_IN
                pose = p["s"].get("pose") or DEFAULT_POSE.get(p["s"]["type"], "rest")
                if ts > p["speech"] + 0.2 and pose == "wave" and i != n - 1:
                    pose = "rest"
                look = (-0.3, -0.6) if pose == "point" else (0.0, 0.0)
                m = mascot_img(mouth_at(p, ts), blink_at(tg), pose, tg, look)
                # entrada con rebote en la primera escena; pequeño salto al cambiar de escena
                hop = 0
                if i == 0 and t < 0.6:
                    hop = int((1 - ease(t / 0.6)) * 500)
                elif t < 0.3:
                    hop = -int(math.sin(t / 0.3 * math.pi) * 30)
                img.paste(m, ((W - m.width) // 2, MASCOT_Y + hop), m)
                draw_bubble(img, p["words"], p["pages"], ts, ease((ts + 0.2) / 0.3))
                if t < 0.12 and i > 0:
                    img = Image.blend(Image.new("RGB", (W, H), TEAL), img, t / 0.12)
                yield img

        silent = folder / (out_name + ".v.mp4")
        encode(frames(), silent, total)
        # pista de audio: voz de cada escena colocada en su sitio
        track = np.zeros(int(total * voice.RATE) + voice.RATE, dtype=np.float32)
        for p, t0 in zip(prep, t0s):
            if p["data"] is not None:
                a = int((t0 + LEAD_IN) * voice.RATE)
                track[a:a + len(p["data"])] += p["data"][: len(track) - a]
        if MUSIC_ON:
            bg = music.make(len(track) / voice.RATE, voice.RATE, xmas=HAT, seed=sum(map(ord, folder.name))) * MUSIC_GAIN
            track = track + music.duck(bg, track, voice.RATE)
        wav = Path(td) / "voz.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(voice.RATE)
            w.writeframes((np.clip(track, -1, 1) * 32767).astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
                        "-ac", "2", "-t", f"{total:.2f}", "-movflags", "+faststart", str(folder / out_name)], check=True)
        silent.unlink()
        has_voice = any(p["data"] is not None for p in prep)
        if cover_name:
            p = prep[0]
            img = p["scene"].frame(p["dur"])
            deco(img, 0.5, p["dark"], 0)
            m = mascot_img(0, 0, "wave", 0.4, (0, 0))
            img.paste(m, ((W - m.width) // 2, MASCOT_Y), m)
            img.save(folder / cover_name, quality=92)
        return round(total, 1), has_voice


def _theme(spec):
    global HAT, MUSIC_ON
    HAT = xmas.active(spec)
    MUSIC_ON = spec.get("music", True) is not False
    _cache.clear()


def render_reel(folder, spec):
    _theme(spec)
    dur, has_voice = render_video(folder, spec["scenes"], "reel.mp4", "cover.jpg")
    spec.update(video="reel.mp4", cover="cover.jpg", duration=dur, voice=has_voice)
    return spec


def render_story(folder, spec):
    _theme(spec)
    scenes = spec["story"]["scenes"]
    dur, has_voice = render_video(folder, scenes, "story.mp4")
    spec.pop("images", None)
    spec.update(video="story.mp4", duration=dur, voice=has_voice)
    return spec
