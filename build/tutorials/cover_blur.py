# -*- coding: utf-8 -*-
"""Replace the renters' blurred names in the bookings frames (50, 51, 52) with
solid bars: the blur leaves them readable.

    python -X utf8 cover_blur.py [--dry DIR] <frame.png> ...

A blurred word is ink with no sharp edge near it, of the height and width of a word. The originals go to
shots/_originals/<lang>/ unless a copy is already there. --dry writes a marked preview to DIR and changes nothing.
"""
import os
import shutil
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SHARP, INK = 34, 9   # grey levels: step between neighbours of crisp text; contrast that counts as ink


def blurred_words(img):
    """[(x, y, w, h)] of the blurred words in a BGR image."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.int16)
    dx, dy = np.zeros_like(g), np.zeros_like(g)
    dx[:, 1:], dy[1:] = abs(g[:, 1:] - g[:, :-1]), abs(g[1:] - g[:-1])
    sharp = cv2.dilate((np.maximum(dx, dy) > SHARP).astype(np.uint8), np.ones((9, 9), np.uint8))
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (21, 21))
    u = g.astype(np.uint8)
    ink = ((cv2.dilate(u, k).astype(np.int16) - cv2.erode(u, k)) > INK * 3).astype(np.uint8) & (1 - sharp)
    ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    joined = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, np.ones((1, 31), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(joined)
    return [tuple(int(v) for v in s[:4]) for s in st[1:n]
            if s[2] >= 50 and 24 <= s[3] <= 80 and s[4] > .45 * s[2] * s[3]]


def words(img, x0, x1, y0, y1, crisp=True):
    """[(x, y, w, h)] of the words inside one area, blurred or not; crisp=False leaves the crisp ones out."""
    g = cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.int16)
    ink = (abs(g - int(np.median(g))) > INK).astype(np.uint8)
    ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    ink = cv2.morphologyEx(ink, cv2.MORPH_CLOSE, np.ones((1, 41), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(ink)
    out = []
    for x, y, w, h, _ in st[1:n]:
        step = abs(np.diff(g[y:y + h, x:x + w], axis=1))
        if w >= 24 and 12 <= h <= 110 and y + h < g.shape[0] - 1 and (crisp or not step.size or step.max() <= 2 * SHARP):
            out.append((int(x + x0), int(y + y0), int(w), int(h)))
    return out


def renters(img, name):
    """The boxes to cover on a bookings frame: the renter column, the row menu's title, the scheduler."""
    H, W = img.shape[:2]
    boxes = [b for b in blurred_words(img) if .25 * H < b[1] < (.87 if name.startswith('52') else .825) * H]
    if name.startswith('51'):
        # Cars on the side of the menu, bars with the renter's name over the calendar.
        a, b = (.661, .778) if name.endswith('rtl') else (.222, .339)
        cars = words(img, int(a * W), int(b * W), int(.31 * H), int(.79 * H), crisp=False)
        hsv, bars = cv2.cvtColor(img, cv2.COLOR_BGR2HSV), []
        for lo, hi in ((5, 22), (62, 88), (98, 118)):   # orange, green, blue
            m = ((hsv[:, :, 0] >= lo) & (hsv[:, :, 0] <= hi) & (hsv[:, :, 1] > 70)).astype(np.uint8)
            m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 61), np.uint8)),
                                 cv2.MORPH_OPEN, np.ones((21, 15), np.uint8))
            n, _, st, _ = cv2.connectedComponentsWithStats(m)
            bars += [tuple(int(v) for v in s[:4]) for s in st[1:n]
                     if .31 * H < s[1] < .79 * H and 24 < s[3] < 70 and (s[0] < .78 * W if name.endswith('rtl') else s[0] > .3 * W)]
        return cars, bars
    edge = (lambda b: b[0] + b[2]) if name.endswith('rtl') else (lambda b: b[0])
    column = [b for b in boxes if sum(abs(edge(b) - edge(o)) < 25 for o in boxes) >= 5]
    if not column:
        raise SystemExit('no renter column in ' + name)
    x0, x1 = min(b[0] for b in column) - 15, max(b[0] + b[2] for b in column) + 15
    y0, y1 = min(b[1] for b in column) - 10, int((.905 if name.endswith('es') else .87 if name.startswith('52') else .825) * H)
    title = [b for b in boxes if b not in column and .28 * H < b[1] < .40 * H and b[2] < 500 and name.startswith('52')]
    if name == '52-booking-row-menu-es':   # its title is too pale for the detector
        title = [(int(.372 * W), int(.362 * H), int(.09 * W), int(.022 * H)), (int(.672 * W), int(.897 * H), int(.12 * W), int(.011 * H))]
    return [b for b in words(img, x0, x1, y0, y1) if b[3] >= 24] + title, []


def cover(img, boxes, bars=()):
    """Every box becomes one flat tone, so nothing of the letters is left in it."""
    out = img.copy()
    for x, y, w, h in boxes:
        x, y, w, h = x - 6, y - 4, w + 12, h + 8
        bg = np.median(np.concatenate([img[y - 2, x:x + w], img[y + h + 1, x:x + w]]), axis=0)
        cv2.rectangle(out, (x, y), (x + w, y + h), tuple(float(v) for v in bg), -1)
        m = max(h // 2 - 12, 4)
        cv2.rectangle(out, (x + 6, y + m), (x + w - 6, y + h - m), tuple(float(v) * .86 for v in bg), -1)
    for x, y, w, h in bars:
        tone = np.median(img[y + 2:y + h - 2, x + 2:x + w - 2].reshape(-1, 3), axis=0)
        cv2.rectangle(out, (x, y), (x + w - 1, y + h - 1), tuple(float(v) for v in tone), -1)
    return out


def main(args):
    dry = args[1] if args[:1] == ['--dry'] else None
    for p in args[2 if dry else 0:]:
        img = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
        lang, name = os.path.basename(os.path.dirname(os.path.abspath(p))), os.path.basename(p)
        boxes, bars = renters(img, name[:-4] + ('-rtl' if lang in ('fa', 'ur') else '-es' if lang == 'es' and name[:2] == '52' else ''))
        out = cover(img, boxes, bars)
        if dry:
            for x, y, w, h in boxes:
                cv2.rectangle(out, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.imwrite(os.path.join(dry, 'cov-%s-%s.jpg' % (lang, name[:-4])), out)
        else:
            keep = os.path.join(HERE, 'shots', '_originals', lang, name)
            os.makedirs(os.path.dirname(keep), exist_ok=True)
            if not os.path.exists(keep):
                shutil.copy2(p, keep)
            cv2.imencode('.png', out)[1].tofile(p)
        print(lang, name, len(boxes), len(bars))


if __name__ == '__main__':
    main(sys.argv[1:])
