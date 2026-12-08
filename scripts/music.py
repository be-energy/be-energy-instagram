#!/usr/bin/env python3
"""Música de fondo suave y original (generada por código, sin derechos de terceros).

make(seconds, rate, xmas=False, seed=0) -> numpy float32 mono, pico ~0.5
  Acordes cálidos (pad), arpegio tipo caja de música y bajo suave; con xmas=True añade
  campanillas y cascabeles discretos. La progresión cambia con `seed` para no repetir siempre igual.
duck(music, voice, rate): baja la música mientras habla la voz.

Uso suelto:  python scripts/music.py muestra.wav 30 [--xmas]
"""
import sys
import wave

import numpy as np

BPM = 84
NOTE = {"C": 261.63, "D": 293.66, "E": 329.63, "F": 349.23, "G": 392.00, "A": 440.00, "B": 493.88}
PROGS = [
    [("C", "E", "G"), ("A", "C", "E"), ("F", "A", "C"), ("G", "B", "D")],   # I vi IV V
    [("F", "A", "C"), ("C", "E", "G"), ("G", "B", "D"), ("A", "C", "E")],   # IV I V vi
    [("C", "E", "G"), ("G", "B", "D"), ("A", "C", "E"), ("F", "A", "C")],   # I V vi IV
]


def _freqs(chord, octave=0):
    out, prev = [], 0
    for n in chord:
        f = NOTE[n] * (2 ** octave)
        while f <= prev:
            f *= 2
        out.append(f)
        prev = f
    return out


def _env(n, rate, attack, release):
    e = np.ones(n, dtype=np.float32)
    a, r = int(attack * rate), int(release * rate)
    if a:
        e[:a] = np.linspace(0, 1, a)
    if r:
        e[-r:] *= np.linspace(1, 0, r)
    return e


def make(seconds, rate=22050, xmas=False, seed=0):
    rng = np.random.default_rng(seed)
    prog = PROGS[seed % len(PROGS)]
    n = int(seconds * rate)
    beat = 60 / BPM
    bar = 4 * beat
    nbars = int(np.ceil(seconds / bar)) + 1
    out = np.zeros(int((nbars * bar + 4) * rate), dtype=np.float32)
    t_bar = np.arange(int((bar + 1.2) * rate)) / rate
    for b in range(nbars):
        chord = prog[b % len(prog)]
        start = int(b * bar * rate)
        # pad: notas del acorde, senoidales con leve desafinado y entrada lenta
        seg = np.zeros(len(t_bar), dtype=np.float32)
        for f in _freqs(chord, -1):
            for det in (0.998, 1.002):
                seg += 0.05 * np.sin(2 * np.pi * f * det * t_bar) + 0.012 * np.sin(4 * np.pi * f * det * t_bar)
        seg *= _env(len(seg), rate, 0.6, 1.2) * (1 + 0.08 * np.sin(2 * np.pi * 0.3 * t_bar))
        # bajo
        fb = NOTE[chord[0]] / 4
        seg += 0.09 * np.sin(2 * np.pi * fb * t_bar) * np.exp(-t_bar * 0.9)
        out[start:start + len(seg)] += seg
        # arpegio tipo caja de música (corcheas)
        notes = _freqs(chord, 1)
        pattern = [0, 1, 2, 1, 0, 2, 1, 2]
        for k, idx in enumerate(pattern):
            if rng.random() < 0.15:
                continue
            f = notes[idx]
            tt = np.arange(int(1.2 * rate)) / rate
            pl = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 4.5) * 0.07
            s = start + int(k * beat / 2 * rate)
            out[s:s + len(pl)] += pl.astype(np.float32)
        if xmas:
            # campanilla en el primer tiempo de cada compás (parciales inarmónicos)
            f = notes[0] * 2
            tt = np.arange(int(2.0 * rate)) / rate
            bell = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt)
                    + 0.25 * np.sin(2 * np.pi * f * 5.4 * tt)) * np.exp(-tt * 2.2) * 0.035
            out[start:start + len(bell)] += bell.astype(np.float32)
            # cascabeles suaves a contratiempo
            for k in range(4):
                s = start + int((k + 0.5) * beat * rate)
                ln = int(0.12 * rate)
                noise = rng.standard_normal(ln).astype(np.float32)
                noise = np.diff(noise, prepend=0)  # agudo
                jingle = noise * np.exp(-np.arange(ln) / rate * 30) * 0.012
                out[s:s + ln] += jingle
    out = out[:n]
    # suavizado general (paso bajo sencillo) y fundidos
    out = np.convolve(out, np.ones(3, dtype=np.float32) / 3, mode="same")
    out *= _env(n, rate, 1.0, 2.0)
    peak = np.max(np.abs(out)) or 1
    return (out / peak * 0.5).astype(np.float32)


def duck(music, voice, rate, low=0.35):
    """Baja la música (a `low`) cuando hay voz, con transiciones suaves."""
    m = len(music)
    v = np.abs(voice[:m]) if len(voice) >= m else np.pad(np.abs(voice), (0, m - len(voice)))
    win = int(0.25 * rate)
    env = np.convolve(v, np.ones(win) / win, mode="same")
    on = (env > 0.01).astype(np.float32)
    sm = int(0.3 * rate)
    on = np.convolve(on, np.ones(sm) / sm, mode="same")
    return music * (1 - (1 - low) * np.clip(on, 0, 1))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "musica.wav"
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 30
    m = make(secs, xmas="--xmas" in sys.argv)
    with wave.open(out, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(22050)
        w.writeframes((m * 32767).astype(np.int16).tobytes())
    print(out)
