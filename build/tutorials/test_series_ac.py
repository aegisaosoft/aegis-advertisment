# -*- coding: utf-8 -*-
"""Episode 72 (the visual designer): every language is complete, and what is lit was measured on its own capture.

    python -m pytest -q test_series_ac.py
"""
import episodes
import model

EP = episodes.BY_NUM[72]


def test_it_is_in_every_language():
    assert set(EP.langs) == set(model.LANGS)
    for b in EP.beats:
        for lang in EP.langs:
            assert b.say[lang].strip() and b.label[lang].strip(), (lang, b.text['en'][:40])


def test_every_highlight_is_measured_in_every_language():
    for b in EP.beats:
        if b.ring:
            assert set(b.ring) == set(model.LANGS), b.text['en'][:40]


def test_the_button_that_is_gone_is_not_mentioned():
    # The designer opened with a button for one day; now it is the Home, About and Contact tabs.
    assert not any('Press Visual designer' in b.text['en'] for b in EP.beats)


def test_it_goes_first_in_english_spanish_and_russian():
    import publish
    assert [publish.goes_first({'num': 72, 'lang': lang}) for lang in ('en', 'es', 'ru', 'tr')] == [True, True, True, False]
