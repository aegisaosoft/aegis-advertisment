# -*- coding: utf-8 -*-
"""python -X utf8 test_cover_names.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import cover_blur
import cover_names

im = Image.new('RGB', (600, 100), 'white')
ImageDraw.Draw(im).text((227, 32), 'SOME CUSTOMER LLC', font=ImageFont.truetype(cover_names.FONT, 25), fill=(40, 40, 40))
img = np.asarray(im)[:, :, ::-1].copy()

out = cover_names.rename(img, [(222, 22, 300, 38)])
assert (out[:, :220] == img[:, :220]).all()                      # nothing outside the cell is touched
assert (out[22:60, 222:380] < 100).any()                         # the new name is written
assert (out[22:60, 400:520] == 255).all()                        # and the longer old one is gone

bar = cover_blur.cover(img, [(222, 28, 280, 26)])
assert bar[24:58, 222:500].min() > 200                           # nothing of the letters is left under the bar
print('ok')
