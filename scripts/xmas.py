#!/usr/bin/env python3
"""Decoración navideña de be-energy (del 1 de diciembre al 6 de enero).

active(spec): True si la pieza se publica en esas fechas. Se fuerza con "theme": "navidad"
y se desactiva con "theme": "normal" en post.json.
garland(img, y, t): guirnalda de luces (t anima el parpadeo en vídeo).
snow(img, dark, seed, t, n): copos de nieve (t > 0 los hace caer en vídeo).
decorate_slide(img): guirnalda + nieve suave para imágenes del feed.
"""
import math
from datetime import datetime

import numpy as np
from PIL import Image, ImageDraw

from render import LIME, TEAL

RED = (206, 52, 52)
GOLD = (236, 190, 70)
SNOW_DARK = (235, 242, 240)
SNOW_LIGHT = (196, 212, 214)
BULBS = [RED, LIME, GOLD, (240, 240, 240)]


def active(spec):
    th = spec.get("theme")
    if th == "navidad":
        return True
    if th == "normal":
        return False
    try:
        d = datetime.fromisoformat(spec["publish_at"])
    except (KeyError, ValueError):
        return False
    return (d.month == 12) or (d.month == 1 and d.day <= 6)


def garland(img, y=0, t=None, sag=34, n=13):
    W = img.width
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pts = []
    seg = W / (n - 1)
    for k in range(n * 10 + 1):
        x = k * W / (n * 10)
        u = (x % seg) / seg
        pts.append((x, y + 10 + sag * math.sin(u * math.pi)))
    d.line(pts, fill=(30, 46, 46, 255), width=4)
    for k in range(n - 1):
        x = (k + 0.5) * seg
        yy = y + 10 + sag
        col = BULBS[k % len(BULBS)]
        on = 1.0 if t is None else 0.55 + 0.45 * (math.sin(t * 4 + k * 1.7) > -0.2)
        glow = tuple(int(c) for c in col) + (int(70 * on),)
        d.ellipse([x - 22, yy - 4, x + 22, yy + 40], fill=glow)
        d.rectangle([x - 6, yy - 6, x + 6, yy + 4], fill=(60, 72, 72, 255))
        c = tuple(int(v * (0.6 + 0.4 * on)) for v in col) + (255,)
        d.ellipse([x - 11, yy + 2, x + 11, yy + 30], fill=c)
        d.ellipse([x - 5, yy + 7, x + 1, yy + 14], fill=(255, 255, 255, 170))
    img.paste(layer, (0, 0), layer)
    return img


def _flake(d, x, y, r, col, rot):
    if r < 7:
        d.ellipse([x - r / 2, y - r / 2, x + r / 2, y + r / 2], fill=col)
        return
    for k in range(3):
        a = rot + k * math.pi / 3
        dx, dy = math.cos(a) * r, math.sin(a) * r
        d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=col, width=3)


def _clear(arr, bg, x, y, r):
    """True si la zona del copo es solo fondo (para no tapar texto)."""
    h, w = arr.shape[:2]
    x0, x1 = int(max(0, x - r - 20)), int(min(w, x + r + 20))
    y0, y1 = int(max(0, y - r - 20)), int(min(h, y + r + 20))
    if x0 >= x1 or y0 >= y1:
        return False
    return int(np.abs(arr[y0:y1, x0:x1].astype(int) - bg).max()) < 40


def snow(img, dark, seed=0, t=0.0, n=26, top=0, avoid=False):
    W, H = img.size
    arr = np.asarray(img.convert("RGB")) if avoid else None
    bg = np.array(img.convert("RGB").getpixel((8, H // 2))) if avoid else None
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rng = np.random.default_rng(seed)
    base = SNOW_DARK if dark else SNOW_LIGHT
    for k in range(n):
        x0 = rng.uniform(20, W - 20)
        y0 = rng.uniform(0, H)
        sp = rng.uniform(50, 120)
        r = rng.choice([4, 5, 6, 9, 12, 14])
        a = int(rng.uniform(110, 220))
        y = (y0 + t * sp) % (H - top) + top
        x = x0 + math.sin(t * 1.1 + k) * 20
        if avoid and not _clear(arr, bg, x, y, r):
            continue
        _flake(d, x, y, r, base + (a,), t * 0.8 + k)
    img.paste(layer, (0, 0), layer)
    return img


def decorate_slide(img):
    dark = sum(img.getpixel((8, img.height // 2))) < 300
    snow(img, dark, seed=img.width, n=40, top=90, avoid=True)
    garland(img, y=0)
    return img
