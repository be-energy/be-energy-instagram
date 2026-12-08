#!/usr/bin/env python3
"""Voz en off para reels e historias narrados.

load_audio(text, out_wav, folder, scene) -> (samples float32 mono, sample_rate) o None
  1) Si la escena trae "audio": "archivo.wav|mp3|m4a" (grabación real dentro de la carpeta), se usa esa.
  2) Si hay un modelo de Piper en assets/voices/*.onnx, se sintetiza el texto (voz libre, sin conexión).
     Se elige en assets/voices/voz.json: {"model": "es_ES-sharvard-medium", "speaker": "F"}
     (o con las variables VOICE y VOICE_SPEAKER); si no, el primer .onnx.
  3) Si no hay ninguna de las dos, devuelve None y el vídeo sale sin voz (solo subtítulos).
"""
import os
import subprocess
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RATE = 22050
_voice = None


def _read_wav(path):
    with wave.open(str(path), "rb") as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        data = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1:
        data = data.reshape(-1, ch).mean(axis=1)
    return data, sr


def _to_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ac", "1", "-ar", str(RATE), str(dst)],
                   check=True)


def _conf():
    import json
    f = ROOT / "assets" / "voices" / "voz.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def _cfg():
    c = _conf()
    return os.environ.get("VOICE", c.get("model", "")), os.environ.get("VOICE_SPEAKER", c.get("speaker", ""))


def _speaker_id(model):
    import json
    want = _cfg()[1]
    if not want:
        return None
    ids = json.loads(Path(str(model) + ".json").read_text(encoding="utf-8")).get("speaker_id_map", {})
    return ids.get(want)


def piper_model():
    models = sorted((ROOT / "assets" / "voices").glob("*.onnx"))
    want = _cfg()[0]
    for m in models:
        if m.stem == want:
            return m
    return models[0] if models else None


def _piper(text, out_wav):
    global _voice
    model = piper_model()
    if not model:
        return False
    try:
        try:
            from piper_tts import PiperVoice
        except ImportError:
            from piper import PiperVoice
    except ImportError:
        raise SystemExit("Falta piper-tts: pip install --break-system-packages piper-tts")
    if _voice is None:
        _voice = PiperVoice.load(str(model))
    with wave.open(str(out_wav), "wb") as wf:
        try:
            try:
                from piper_tts import SynthesisConfig
            except ImportError:
                from piper import SynthesisConfig
            _voice.synthesize_wav(text, wf, syn_config=SynthesisConfig(
                length_scale=float(os.environ.get("VOICE_SPEED", _conf().get("speed", 0.95))),
                noise_scale=float(_conf().get("noise_scale", 0.667)),
                noise_w_scale=float(_conf().get("noise_w", 0.8)),
                sentence_silence=float(_conf().get("sentence_silence", 0.0)),
                speaker_id=_speaker_id(model)))
        except ImportError:
            _voice.synthesize(text, wf)
    pitch = float(_conf().get("pitch", 1.0))
    if abs(pitch - 1.0) > 0.01:
        # tono algo más agudo (voz de personaje) manteniendo más o menos la duración
        tmp = Path(str(out_wav) + ".p.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_wav), "-af",
                        f"asetrate={RATE}*{pitch},aresample={RATE},atempo={1 / pitch * 1.075:.3f},"
                        "equalizer=f=3000:t=q:w=1:g=3", str(tmp)], check=True)
        os.replace(tmp, out_wav)
    return True


import re

# Pronunciación: cómo debe decir la voz algunas palabras (solo afecta al audio, no a los subtítulos).
# be-energy se pronuncia "bi, enerlly" (indicación de Gerardo, 08/12/2026).
SPOKEN = [
    (r"\bbe[- ]?energy(?:\.es| punto es)", "bi, enerlly punto es"),
    (r"\bbe[- ]?energy\b", "bi, enerlly"),
]


def spoken(text):
    for pat, rep in SPOKEN:
        text = re.sub(pat, rep, text, flags=re.IGNORECASE)
    return text


def load_audio(text, out_wav, folder, scene):
    out_wav = Path(out_wav)
    if scene.get("audio"):
        _to_wav(Path(folder) / scene["audio"], out_wav)
    elif not text or not _piper(spoken(text), out_wav):
        return None
    data, sr = _read_wav(out_wav)
    if sr != RATE:
        _to_wav(out_wav, out_wav.with_suffix(".r.wav"))
        data, sr = _read_wav(out_wav.with_suffix(".r.wav"))
    # recorta silencios del principio y del final
    idx = np.where(np.abs(data) > 0.02)[0]
    if len(idx):
        data = data[max(0, idx[0] - 600): idx[-1] + 1200]
    return data, sr
