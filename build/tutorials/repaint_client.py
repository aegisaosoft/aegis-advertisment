# -*- coding: utf-8 -*-
"""Put "Your Company" over the second documented customer in the greeting (01, 02) and on Owner Settings (30), and
clear the acting-as card of the Spanish collections frames.

    python -X utf8 repaint_client.py <list from client_names.py>      (originals: shots/_originals/<lang>/)
"""
import io
import os
import shutil
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = r'C:\Windows\Fonts\Inter-%s-slnt=0.ttf'
NAME = 'Your Company'


def lum(p):
    return 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]


def greeting(im, words, rtl):
    """words: boxes of the three words of the name (the last with the exclamation mark). The rest of the sentence closes up."""
    font, d = ImageFont.truetype(FONTS % 'Regular', 38), ImageDraw.Draw(im)
    x0, x1, y = words[0][0], words[-1][0] + words[-1][2], words[0][1]
    top, bottom = y - 12, y + 44
    bg = im.getpixel((x0, top))
    ink = min(im.crop((x0, y, x1, y + 28)).getdata(), key=lum)
    text = '!' + NAME if rtl else NAME + '!'
    w = int(round(d.textlength(text, font=font)))
    if rtl:
        rest = im.crop((900, top, x0 - 4, bottom))
        d.rectangle((900, top, x1 + 3, bottom - 1), fill=bg)
        im.paste(rest, (900 + (x1 - x0) - w, top))
        d.text((x1 - w, y - 1), text, font=font, fill=ink, anchor=None)
    else:
        rest = im.crop((x1 + 5, top, 2500, bottom))
        d.rectangle((x0 - 3, top, 2499, bottom - 1), fill=bg)
        im.paste(rest, (x0 + w + 5, top))
        d.text((x0 - 3, y + 14), text, font=font, fill=ink, anchor='lm')
        return
    d.rectangle((x1 - w - 1, top, x1 + 3, bottom - 1), fill=bg)
    d.text((x1 + 1, y + 14), text, font=font, fill=ink, anchor='rm')


def settings(im, words, rtl):
    """The bold name; the owner's id beside it goes."""
    font, d = ImageFont.truetype(FONTS % 'Bold', 25), ImageDraw.Draw(im)
    x0, y = words[0][0], words[0][1]
    if rtl:
        x1 = words[-1][0] + words[-1][2] + 8
    else:
        x1 = words[-1][0] + words[-1][2] + 530
    ink = min(im.crop((x0, y, x0 + 180, y + 18)).getdata(), key=lum)
    d.rectangle((x0 - 4, y - 8, x1, y + 28), fill=im.getpixel((x0, y - 9)))
    d.text((x1 - 6 if rtl else x0 - 2, y + 9), NAME, font=font, fill=ink, anchor='rm' if rtl else 'lm')


def main(names):
    done = set()
    for line in io.open(names, encoding='utf-8'):
        _, lang, shot, text, boxes, path = [p.strip() for p in line.split(' | ')]
        if path in done or not (shot[:3] in ('01-', '02-', '30-') or shot.startswith('col-')):
            continue
        done.add(path)
        keep = os.path.join(HERE, 'shots', '_originals', lang, 'client-' + shot + '.png')
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        if not os.path.exists(keep):
            shutil.copy2(path, keep)
        im = Image.open(path).convert('RGB')
        words = [[int(v) for v in b.split(',')] for b in boxes.split(' ')]
        rtl = lang in ('fa', 'ur')
        if shot.startswith('col-'):
            ImageDraw.Draw(im).rectangle((16, 500, 590, 700), fill=im.getpixel((300, 800)))
        elif shot.startswith('30-'):
            settings(im, words[-4:], rtl)
        else:
            k = len(words) - 3 if rtl else next(i for i, b in enumerate(words) if b[2] < 25 and i) - 1
            greeting(im, words[k:k + 3], rtl)
        im.save(path)
        print(lang, shot)


if __name__ == '__main__':
    main(sys.argv[1])
