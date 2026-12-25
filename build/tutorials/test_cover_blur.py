# -*- coding: utf-8 -*-
"""python test_cover_blur.py: a covered name leaves one flat tone and the crisp text beside it stays."""
import cv2
import numpy as np

import cover_blur as c

img = np.full((400, 900, 3), 255, np.uint8)
cv2.putText(img, 'JENNY SAMPLE', (60, 100), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (20, 20, 20), 3)
img[40:140] = cv2.GaussianBlur(img[40:140], (0, 0), 6)
cv2.putText(img, 'Completed', (60, 250), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (20, 20, 20), 3)
found = c.blurred_words(img)
assert len(found) == 1 and found[0][1] < 140, found
out = c.cover(img, c.words(img, 30, 600, 40, 160))
x, y, w, h = found[0]
bar = out[y + h // 2, x + 12:x + w - 12]
assert (bar == bar[0]).all(), 'letters are still there'
assert (out[200:300] == img[200:300]).all(), 'crisp text was touched'
print('ok')
