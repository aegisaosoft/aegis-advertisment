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
"""Draws the made-up insurance ID card episode 66 photographs (shots/_ins/car-card.jpg).

The owner's own policy on the demo Camry. Every name, number and company is invented; the card says SAMPLE on
its face.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'shots', '_ins', 'car-card.jpg')

# Facts the capture stages as "what was read" — keep both in step (capture-dec-features.js READ).
CARD = [
    ('NAIC NUMBER', '10458'),
    ('POLICY NUMBER', 'SAI-5520-1104'),
    ('EFFECTIVE DATE', '11/01/2026'),
    ('EXPIRATION DATE', '11/01/2027'),
    ('INSURED', 'YOUR COMPANY'),
    ('VEHICLE', '2025 TOYOTA CAMRY'),
    ('VIN', '4T1C11AK5RU123456'),
]


def main():
    font = lambda size, bold=False: ImageFont.truetype(
        'C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf', size)
    w, h = 1012, 638
    img = Image.new('RGB', (w, h), (246, 248, 252))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, 96], fill=(12, 92, 84))
    d.text((32, 24), 'SAMPLE AUTO INSURANCE', font=font(40, True), fill='white')
    d.text((w - 140, 36), 'SAMPLE', font=font(24, True), fill=(255, 220, 120))
    d.text((32, 112), 'AUTOMOBILE INSURANCE IDENTIFICATION CARD', font=font(28, True), fill=(12, 92, 84))
    y = 170
    for label, value in CARD:
        d.text((32, y), label, font=font(22, True), fill=(90, 100, 120))
        d.text((330, y), value, font=font(30), fill=(10, 10, 10))
        y += 56
    d.text((32, h - 46), 'Sample document for the MyEZToll tutorial. Not a real policy.', font=font(18), fill=(120, 120, 120))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, 'JPEG', quality=90)
    print(OUT)


if __name__ == '__main__':
    sys.exit(main())
