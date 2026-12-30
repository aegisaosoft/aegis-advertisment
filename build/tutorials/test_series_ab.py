# -*- coding: utf-8 -*-
"""Episodes 67-71 (My E-Z Wheels): what the voice says and what is lit on the screen agree.

    python -m pytest -q test_series_ab.py
"""
import re

import series_ab as s


def beat(ep, start):
    return next(b for b in ep.beats if b.text['en'].startswith(start))


def test_the_domain_card_is_lit_not_the_whole_page():
    for lang, (x, y, w, h) in s.ring('sd-01-domain', 'card').items():
        assert h < 0.3, lang


def test_a_new_site_is_shown_without_cars():
    assert beat(s.EP67, 'A new site has no cars').shot == 'st-00-new'


def test_the_price_is_told_without_a_figure():
    cost = beat(s.EP67, 'What does it cost').text
    assert 'free' in cost['en'] and 'small agreed percentage' in cost['en']
    assert not any(re.search(r'\d+\s*%', t) for t in cost.values())


def test_every_highlight_is_measured_in_both_languages():
    for ep in s.EPISODES:
        for b in ep.beats:
            if b.ring:
                assert {'en', 'es'} <= set(b.ring), (ep.num, b.text['en'][:40])


def test_english_spanish_and_russian_are_uploaded_first(monkeypatch):
    import publish
    q = {'%d-%s' % (n, l): {'num': n, 'lang': l} for n in (5, 66, 67, 71) for l in ('en', 'ru', 'tr')}
    monkeypatch.setattr(publish, 'load', lambda path, default: q)
    order = publish.order()
    assert set(order[:4]) == {'67-en', '67-ru', '71-en', '71-ru'} and order[0] == '67-en'
    assert order[4] == '5-en' and order[-1] == '71-tr'
