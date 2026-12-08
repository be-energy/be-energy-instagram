#!/usr/bin/env python3
"""Voz en off para reels e historias narrados.

load_audio(text, out_wav, folder, scene) -> (samples float32 mono, sample_rate) o None
  1) Si la escena trae "audio": "archivo.wav|mp3|m4a" (grabación real dentro de la carpeta), se usa esa.
  2) Si hay un modelo de Piper en assets/voices/*.onnx, se sintetiza el texto (voz libre, sin conexión).
     Se elige con la variable VOICE (nombre del .onnx sin extensión); por defecto el primero.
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


def piper_model():
    models = sorted((ROOT / "assets" / "voices").glob("*.onnx"))
    want = os.environ.get("VOICE", "")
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
            _voice.synthesize_wav(text, wf, syn_config=SynthesisConfig(length_scale=float(os.environ.get("VOICE_SPEED", "0.95"))))
        except ImportError:
            _voice.synthesize(text, wf)
    return True


def load_audio(text, out_wav, folder, scene):
    out_wav = Path(out_wav)
    if scene.get("audio"):
        _to_wav(Path(folder) / scene["audio"], out_wav)
    elif not text or not _piper(text, out_wav):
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
