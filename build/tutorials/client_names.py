# -*- coding: utf-8 -*-
"""Which episodes show a real customer's name: python -X utf8 client_names.py <ocr.tsv from ocr_find.ps1>"""
import io
import os
import re
import sys

import build
import episodes

# This repository is public, so the names themselves stay out of it: one regular expression, in the ignored folder.
NAMES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots', '_client_names.txt')
LANGS = 'en es tr uk uz ka hy fa ur'.split()


def norm(p):
    return os.path.normcase(os.path.abspath(p))


def main(tsv):
    names = re.compile(io.open(NAMES_FILE, encoding='utf-8').read().strip(), re.I)
    hits = {}
    for line in io.open(tsv, encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        if len(p) > 2 and names.search(p[1]):
            hits.setdefault(norm(p[0]), []).append(p[1:])
    for ep in episodes.SERIES:
        for lang in LANGS:
            for shot in dict.fromkeys(b.shot for b in ep.beats):
                f = norm(build.shot_file(lang, shot))
                for text, boxes in hits.get(f, []):
                    print(ep.num, lang, shot, text[:48], boxes, f, sep=' | ')


if __name__ == '__main__':
    main(sys.argv[1])
