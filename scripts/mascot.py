#!/usr/bin/env python3
"""Mascota de be-energy ("Chispa"): personaje propio que narra reels e historias.

draw(mouth=0..1, blink=0..1, pose="rest"|"wave"|"point"|"think", t=segundos, look=(dx,dy))
devuelve una imagen RGBA de BASE_W x BASE_H (fondo transparente) que se escala al pegarla.

Uso suelto para ver las poses:  python scripts/mascot.py salida.png
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import LIME, TEAL, WHITE  # noqa: E402

BASE_W, BASE_H = 600, 760
SS = 2  # supermuestreo para bordes suaves
OUT = 10  # grosor del contorno
LIME_L = (205, 226, 120)
LIME_D = (140, 168, 30)
CHEEK = (236, 160, 120, 120)
MOUTH_IN = (30, 44, 44)
TONGUE = (226, 108, 96)


def _p(v):
    return int(round(v * SS))


def _box(x0, y0, x1, y1):
    return [_p(x0), _p(y0), _p(x1), _p(y1)]


def _limb(d, pts, width):
    pts = [(_p(x), _p(y)) for x, y in pts]
    d.line(pts, fill=TEAL, width=_p(width), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = _p(width) // 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=TEAL)


def _hand(d, x, y, r=26):
    d.ellipse(_box(x - r, y - r, x + r, y + r), fill=LIME, outline=TEAL, width=_p(7))


def _bolt(d, cx, top, s=1.0, rot=0.0):
    pts = [(10, 0), (-28, 62), (-2, 62), (-16, 118), (30, 46), (4, 46), (20, 0)]
    c, si = math.cos(rot), math.sin(rot)
    poly = []
    for x, y in pts:
        x, y = x * s, (y - 60) * s
        poly.append((_p(cx + x * c - y * si), _p(top + 60 * s + x * si + y * c)))
    d.polygon(poly, fill=LIME, outline=TEAL)
    d.line(poly + [poly[0]], fill=TEAL, width=_p(7), joint="curve")


def _cable(d, t):
    # cola: cable que sale del costado derecho y acaba en un enchufe
    sway = math.sin(t * 2.2) * 8
    pts = []
    for k in range(21):
        u = k / 20
        x = 455 + u * 70
        y = 560 + math.sin(u * math.pi * 1.4) * 40 + u * 40 + sway * u
        pts.append((x, y))
    d.line([(_p(x), _p(y)) for x, y in pts], fill=TEAL, width=_p(14), joint="curve")
    ex, ey = pts[-1]
    d.rounded_rectangle(_box(ex - 6, ey - 26, ex + 34, ey + 26), radius=_p(8), fill=TEAL)
    for dy in (-12, 12):
        d.rectangle(_box(ex + 34, ey + dy - 4, ex + 52, ey + dy + 4), fill=(180, 190, 190))


def _santa_hat(d, top, t):
    sw = math.sin(t * 2.6) * 10
    red, white = (206, 52, 52), (250, 250, 250)
    tipx, tipy = 468 + sw, top - 120
    cone = [(160, top + 40), (440, top + 40), (420, top - 20), (tipx - 10, tipy + 10), (tipx, tipy),
            (330, top - 105), (230, top - 60)]
    poly = [(_p(x), _p(y)) for x, y in cone]
    d.polygon(poly, fill=red)
    d.line(poly + [poly[0]], fill=TEAL, width=_p(7), joint="curve")
    d.rounded_rectangle(_box(136, top + 8, 464, top + 64), radius=_p(28), fill=white, outline=TEAL, width=_p(7))
    d.ellipse(_box(tipx - 30, tipy - 30, tipx + 30, tipy + 30), fill=white, outline=TEAL, width=_p(7))


def draw(mouth=0.0, blink=0.0, pose="rest", t=0.0, look=(0.0, 0.0), hat=False):
    img = Image.new("RGBA", (BASE_W * SS, BASE_H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    breathe = math.sin(t * 2.4) * 4

    _cable(d, t)
    # pies
    for fx in (230, 370):
        d.ellipse(_box(fx - 48, 650, fx + 48, 700), fill=TEAL)

    # brazos (detrás del cuerpo solo el arranque)
    # izquierdo: en reposo, un poco hacia fuera
    _limb(d, [(150, 470), (96, 540), (100, 600)], 20)
    _hand(d, 100, 604)
    # derecho según la pose
    if pose == "wave":
        a = math.sin(t * 9) * 0.35
        hx, hy = 520 + math.sin(a) * 40, 250 - math.cos(a) * 20
        _limb(d, [(450, 440), (510, 360), (hx, hy)], 20)
        _hand(d, hx, hy, 30)
    elif pose == "point":
        hx, hy = 540 + math.sin(t * 4) * 6, 300
        _limb(d, [(450, 440), (520, 380), (hx, hy)], 20)
        _hand(d, hx, hy, 26)
        d.line([(_p(hx), _p(hy - 20)), (_p(hx + 6), _p(hy - 62))], fill=TEAL, width=_p(16))
        d.ellipse(_box(hx - 2, hy - 74, hx + 14, hy - 58), fill=TEAL)
    elif pose == "think":
        _limb(d, [(450, 450), (470, 520), (390, 520)], 20)
        _hand(d, 384, 516)
    else:
        _limb(d, [(450, 470), (504, 540), (500, 600)], 20)
        _hand(d, 500, 604)

    # cuerpo
    top = 200 - breathe
    d.rounded_rectangle(_box(120, top, 480, 670), radius=_p(170), fill=LIME, outline=TEAL, width=_p(OUT))
    d.ellipse(_box(170, top + 40, 300, top + 120), fill=LIME_L)  # brillo
    d.rounded_rectangle(_box(200, 520, 400, 650), radius=_p(70), fill=LIME_D)  # barriga
    # "medidor" en la barriga: tres barras
    for k, hgt in enumerate((30, 50, 70)):
        x = 255 + k * 32
        d.rounded_rectangle(_box(x, 625 - hgt, x + 18, 625), radius=_p(6), fill=TEAL if k < 2 else WHITE)

    if not hat:
        # rayo en la cabeza (antena)
        d.line([(_p(300), _p(top + 6)), (_p(300), _p(top - 34))], fill=TEAL, width=_p(10))
        _bolt(d, 300, top - 150, 1.0, math.sin(t * 3) * 0.12)
    else:
        _santa_hat(d, top, t)

    # mejillas
    cheek = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(cheek)
    for cx in (186, 414):
        cd.ellipse(_box(cx - 32, 438 - breathe, cx + 32, 470 - breathe), fill=CHEEK)
    img.alpha_composite(cheek)
    d = ImageDraw.Draw(img)

    # ojos
    ey = 360 - breathe
    lx, ly = look
    for ex in (232, 368):
        h = max(6, 92 * (1 - blink))
        d.ellipse(_box(ex - 40, ey - h / 2, ex + 40, ey + h / 2), fill=WHITE, outline=TEAL, width=_p(7))
        if blink < 0.7:
            px, py = ex + lx * 12, ey + 6 + ly * 12
            pr = 22 * min(1.0, (1 - blink) * 1.4)
            d.ellipse(_box(px - pr, py - pr, px + pr, py + pr), fill=TEAL)
            d.ellipse(_box(px - pr + 8, py - pr + 6, px - pr + 20, py - pr + 18), fill=WHITE)
        else:
            d.arc(_box(ex - 34, ey - 14, ex + 34, ey + 14), 10, 170, fill=TEAL, width=_p(8))
    # cejas: arcos suaves (cara amable); más altas al saludar o señalar
    lift = 10 if pose in ("wave", "point") else 0
    for ex in (232, 368):
        d.arc(_box(ex - 34, ey - 92 - lift, ex + 34, ey - 52 - lift), 200, 340, fill=TEAL, width=_p(9))

    # boca
    my = 470 - breathe
    if mouth < 0.08:
        d.arc(_box(258, my - 34, 342, my + 18), 20, 160, fill=TEAL, width=_p(10))
    else:
        mh = 14 + 62 * mouth
        mw = 92 - 18 * mouth
        d.rounded_rectangle(_box(300 - mw / 2, my - 10, 300 + mw / 2, my - 10 + mh),
                            radius=_p(min(mh, mw) / 2), fill=MOUTH_IN, outline=TEAL, width=_p(7))
        if mh > 34:
            d.ellipse(_box(300 - mw / 3, my - 10 + mh * 0.55, 300 + mw / 3, my - 10 + mh - 6), fill=TONGUE)

    # borde blanco tipo pegatina: se ve igual sobre fondo oscuro o claro
    img = img.resize((BASE_W, BASE_H), Image.LANCZOS)
    halo = img.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(255, v * 8))
    out = Image.new("RGBA", img.size, WHITE + (0,))
    out.putalpha(halo)
    out.alpha_composite(img)
    return out


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "mascota.png"
    poses = [dict(hat=True), dict(mouth=0.8, pose="wave", t=0.1, hat=True), dict(mouth=0.4, pose="point"),
             dict(blink=1.0, pose="think", look=(0.6, -0.5)), dict(mouth=1.0, pose="wave", t=0.3)]
    sheet = Image.new("RGB", (BASE_W * len(poses), BASE_H), (45, 64, 64))
    for i, kw in enumerate(poses):
        sheet.paste(draw(**kw), (i * BASE_W, 0), draw(**kw))
    sheet.save(out)
    print(out)
