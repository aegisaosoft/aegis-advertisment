# -*- coding: utf-8 -*-
"""Take the names off the English and Spanish frames that cover_blur.py and repaint_client.py cannot measure.

    python -X utf8 cover_names.py [--dry DIR]        (originals: shots/_originals/<lang>/)

Every place is given in pixels of its own capture. Run once per capture: a second run changes nothing it covered.
"""
import os
import shutil
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import build
import cover_blur

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = r'C:\Windows\Fonts\Inter-Regular-slnt=0.ttf'
SIZE = {'50': (3184, 2214), '51': (3184, 2404), '52': (3200, 2000), '93': (3200, 2000)}

# The mail list: nine renters' first names; four subjects are crisp and lose only the name.
MAIL = [(766, 568 + 106 * i, 86 if i in (3, 6, 7, 8) else 664, 26) for i in range(10)]
PLATE = (2972, 1764, 112, 28)      # a licence plate typed into the model field
BOXES = {
    ('en', '50-bookings'): [PLATE],
    ('en', '51-bookings-scheduler'): [(732, 1896, 136, 26)],
    ('es', '51-bookings-scheduler'): [(732, 1896, 136, 26)],
    ('en', '52-booking-row-menu'): [(1214, 728, 180, 26), (2166, 1764, 304, 28), PLATE],
    ('en', '93-messages'): MAIL,
    ('es', '93-messages'): MAIL,
    ('en', '66-disputes'): [(2618, 1128 + 82 * i, 280, 26) for i in range(4)],
    ('es', '66-disputes'): [b for i in range(4) for b in ((2652, 1168 + 114 * i, 112, 24), (2652, 1200 + 114 * i, 164, 24))],
}
# Owner column of the disputes: (x, y, w, h) of the customer's name, replaced by "Your Company".
OWNER = {
    ('en', '66-disputes'): [(2222, 1122 + 82 * i, 366, 38) for i in range(4)],
    ('es', '66-disputes'): [(2268, 1162 + 114 * i, 200, 70) for i in range(4)],
}


def rename(img, cells):
    im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    d, font = ImageDraw.Draw(im), ImageFont.truetype(FONT, 25)
    for x, y, w, h in cells:
        ink = min(im.crop((x, y, x + w, y + h)).get_flattened_data(), key=sum)
        d.rectangle((x, y, x + w, y + h), fill=im.getpixel((x, y)))
        d.text((x + 5, y + h // 2), 'Your Company', font=font, fill=ink, anchor='lm')
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)


def main(args):
    dry = args[1] if args[:1] == ['--dry'] else None
    for (lang, shot), boxes in BOXES.items():
        path = build.shot_file(lang, shot)
        img = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_COLOR)
        want = SIZE.get(shot[:2]) or ((3200, 2000) if lang == 'en' else (3184, 2018))
        if (img.shape[1], img.shape[0]) != want:
            raise SystemExit('%s %s was captured again: measure its boxes anew' % (lang, shot))
        out = cover_blur.cover(img, boxes)
        if (lang, shot) in OWNER:
            out = rename(out, OWNER[lang, shot])
        if dry:
            cv2.imwrite(os.path.join(dry, 'cn-%s-%s.png' % (lang, shot)), out)
            continue
        keep = os.path.join(HERE, 'shots', '_originals', lang, 'names-' + shot + '.png')
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        if not os.path.exists(keep):
            shutil.copy2(path, keep)
        cv2.imencode('.png', out)[1].tofile(path)
        print(lang, shot, len(boxes))


if __name__ == '__main__':
    main(sys.argv[1:])
