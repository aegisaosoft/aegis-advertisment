# -*- coding: utf-8 -*-
# Copyright (c) 2025-2026 Aegis AO Soft LLC and Alexander Orlov.
# 34 Middletown Ave, Atlantic Highlands, NJ 07716
#
# THIS SOFTWARE IS THE CONFIDENTIAL AND PROPRIETARY INFORMATION OF
# Aegis AO Soft LLC and Alexander Orlov.
#
# This code may be used, reproduced, modified, or distributed ONLY with the
# prior written permission of Aegis AO Soft LLC / Alexander Orlov.
#
# Author: Alexander Orlov
# Aegis AO Soft LLC
"""Put the phone frames of capture-dec-features.js on the film's 16:10 canvas (see compose_phone.py).

    python compose_dec.py

Reads shots/_dec/<lang>/vp-*.png, writes shots/<lang>/vp-*.png. `to_canvas` turns a box measured on the phone
screen (fractions of it) into fractions of the canvas; series_aa.py uses it for its rings.
"""
import glob
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
CANVAS = (3200, 2000)
SCREEN = (412, 860)            # the emulated phone, CSS pixels
SCREEN_H = 1860
SCREEN_W = int(round(SCREEN_H * SCREEN[0] / float(SCREEN[1])))
LEFT = (CANVAS[0] - SCREEN_W) // 2
TOP = (CANVAS[1] - SCREEN_H) // 2
BG = (238, 240, 246)
BEZEL = (22, 22, 30)
BEZEL_W = 26
RADIUS = 70


def to_canvas(box):
    """(x, y, w, h) as fractions of the phone screen -> the same as fractions of the canvas."""
    x, y, w, h = box
    return ((LEFT + x * SCREEN_W) / CANVAS[0], (TOP + y * SCREEN_H) / CANVAS[1],
            w * SCREEN_W / CANVAS[0], h * SCREEN_H / CANVAS[1])


def compose(src, out):
    screen = Image.open(src).convert('RGB').resize((SCREEN_W, SCREEN_H), Image.LANCZOS)
    canvas = Image.new('RGB', CANVAS, BG)
    ImageDraw.Draw(canvas).rounded_rectangle(
        (LEFT - BEZEL_W, TOP - BEZEL_W, LEFT + SCREEN_W + BEZEL_W, TOP + SCREEN_H + BEZEL_W), radius=RADIUS + BEZEL_W, fill=BEZEL)
    mask = Image.new('L', (SCREEN_W, SCREEN_H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, SCREEN_W, SCREEN_H), radius=RADIUS, fill=255)
    canvas.paste(screen, (LEFT, TOP), mask)
    canvas.save(out)


if __name__ == '__main__':
    for path in sorted(glob.glob(os.path.join(HERE, 'shots', '_dec', '*', 'vp-*.png'))):
        lang = os.path.basename(os.path.dirname(path))
        compose(path, os.path.join(HERE, 'shots', lang, os.path.basename(path)))
        print(lang, os.path.basename(path))
