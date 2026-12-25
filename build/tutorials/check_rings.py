# -*- coding: utf-8 -*-
"""Find rings and clicks that light an empty place in the built pages (epNN.<lang>.html).

    python -X utf8 check_rings.py [--sheet DIR] <num>:<lang> ...

A ring is empty when the picture inside it holds next to no ink. --sheet saves a strip of every ring of the
page, to look at with the eye: a ring on the wrong control is not empty.
"""
import io
import json
import os
import re
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_INK = 0.004   # part of the pixels that differ from the background


def film(num, lang):
    page = io.open(os.path.join(HERE, 'ep%02d.%s.html' % (num, lang)), encoding='utf-8').read()
    start = re.search(r'\{"total":', page).start()
    return json.JSONDecoder().raw_decode(page, start)[0]


def ink(img, box):
    """Part of the area that is not background; the frame's border lines do not count."""
    x, y, w, h = box
    W, H = img.size
    a = np.asarray(img.convert('L').crop((int(x * W), int(y * H), int((x + w) * W), int((y + h) * H))), np.int16)
    if a.size == 0:
        return 0.0
    mark = abs(a - int(np.median(a))) > 40
    # A line of a card border crosses the whole width or height; text never does.
    mark = mark & ~(mark.mean(1) > .9)[:, None] & ~(mark.mean(0) > .9)[None, :]
    return float(mark.mean())


def check(num, lang, sheet=None):
    f, bad, tiles, cache = film(num, lang), [], [], {}
    src = {s['key']: s['src'].replace('file:///', '') for s in f['shots']}
    for i, b in enumerate(f['beats']):
        if not b['ring'] and not (b['point'] and b['click'] is not None):
            continue
        img = cache.setdefault(b['shot'], Image.open(src[b['shot']]).convert('RGB'))
        W, H = img.size
        if b['ring']:
            x, y, w, h = b['ring']
            if ink(img, b['ring']) < MIN_INK or x < -.01 or y < -.01 or x + w > 1.01 or y + h > 1.01:
                bad.append('ep%02d %s beat %d: ring lights an empty place on %s' % (num, lang, i + 1, b['shot']))
        else:
            x, y, w, h = b['point'][0] - .02, b['point'][1] - .02, .04, .04
            if ink(img, (max(x, 0), max(y, 0), w, h)) < MIN_INK:
                bad.append('ep%02d %s beat %d: click on an empty place on %s' % (num, lang, i + 1, b['shot']))
        if sheet:
            t = img.copy()
            ImageDraw.Draw(t).rectangle((x * W, y * H, (x + w) * W, (y + h) * H), outline='red', width=8)
            cx, cy, r = (x + w / 2) * W, (y + h / 2) * H, max(w * W, h * H * 1.6, 1100) * .55
            t = t.crop((int(cx - r), int(cy - r * .6), int(cx + r), int(cy + r * .6))).resize((400, 240))
            ImageDraw.Draw(t).text((4, 4), '%d %s %d' % (num, lang, i + 1), fill='blue')
            tiles.append(t)
    if sheet and tiles:
        out = Image.new('RGB', (400 * len(tiles), 240))
        for k, t in enumerate(tiles):
            out.paste(t, (400 * k, 0))
        out.save(os.path.join(sheet, 'rings-%02d-%s.jpg' % (num, lang)), quality=85)
    return bad


def main(args):
    sheet = args[1] if args[:1] == ['--sheet'] else None
    bad = []
    for a in args[2 if sheet else 0:]:
        num, lang = a.split(':')
        bad += check(int(num), lang, sheet)
    print('\n'.join(bad) or 'every ring and click has something under it')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
