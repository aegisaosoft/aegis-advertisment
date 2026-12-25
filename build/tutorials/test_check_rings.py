# -*- coding: utf-8 -*-
"""python -X utf8 test_check_rings.py"""
from PIL import Image, ImageDraw

import check_rings

img = Image.new('RGB', (1000, 1000), 'white')
d = ImageDraw.Draw(img)
d.text((120, 120), 'Save the vehicle', fill='black', font_size=30)
d.line((0, 600, 1000, 600), fill='black', width=3)

assert check_rings.ink(img, (.1, .1, .3, .08)) > check_rings.MIN_INK      # a label
assert check_rings.ink(img, (.5, .1, .3, .08)) < check_rings.MIN_INK      # nothing there
assert check_rings.ink(img, (.1, .55, .3, .1)) < check_rings.MIN_INK      # only a border line
print('ok')
