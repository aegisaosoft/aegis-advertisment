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
"""Check langs/<lang>_dec.json against langs/src/<lang>.json:  python -X utf8 check_dec.py ru fr"""
import io, json, sys
bad = 0
for lang in sys.argv[1:]:
    src = json.load(io.open('langs/src/%s.json' % lang, encoding='utf-8'))['episodes']
    out = json.load(io.open('langs/%s_dec.json' % lang, encoding='utf-8'))
    def fail(msg):
        global bad
        bad += 1
        print(lang, msg)
    for n, s in src.items():
        t = out.get(n)
        if not t:
            fail('episode %s missing' % n); continue
        if len(t['title']) > 80: fail('ep%s title is %d characters (max 80)' % (n, len(t['title'])))
        if not t.get('sub'): fail('ep%s no sub' % n)
        if len(t['lines']) != len(s['lines']): fail('ep%s has %d lines, needs %d' % (n, len(t['lines']), len(s['lines']))); continue
        for i, (a, b) in enumerate(zip(s['lines'], t['lines'])):
            if not isinstance(b, dict) or not (b.get('text') or '').strip(): fail('ep%s line %d has no text' % (n, i)); continue
            if 'label' in a and not (b.get('label') or '').strip() and a['label'].strip(): fail('ep%s line %d needs a label' % (n, i))
            if b['text'] == a['text']: fail('ep%s line %d is still English' % (n, i))
            if any(x in (b.get('say') or b['text']) for x in ('<', '>', '{{', '**')): fail('ep%s line %d has markup' % (n, i))
            if len(b['text']) > 1.7 * len(a['text']) + 25: fail('ep%s line %d is much longer than the English' % (n, i))
print('ok' if not bad else '%d problems' % bad)
sys.exit(bool(bad))
