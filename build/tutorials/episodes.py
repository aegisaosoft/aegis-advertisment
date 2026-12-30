# -*- coding: utf-8 -*-
"""The tutorial series, assembled.

The shape of an episode is in `model.py`; the content is in the `series_*.py` files,
grouped in roughly the order somebody would work through them in their first week.
This file only puts them in order, so `tts.py`, `build.py` and `render.js` have one
list to iterate and none of them has to know how many files the content is spread over.
"""
from model import B, E, CARD           # noqa: F401 - re-exported for the content files

import series_a
import series_b
import series_c
import series_d
import series_e
import series_f
import series_g
import series_h
import series_i
import series_j
import series_k
import series_l
import series_m
import series_n
import series_o
import series_p
import series_q
import series_r
import series_s
import series_t
import series_u
import series_v
import series_w
import series_x
import series_y
import series_z
import series_aa
import series_ab
import series_ac

SERIES = [
    series_a.EP01, series_a.EP02,                   # find your way around, set the rules
    series_b.EP03, series_b.EP04, series_b.EP05,    # agencies, the fleet list, adding cars
    series_c.EP06, series_c.EP07, series_c.EP08,    # transponders, prices, bookings
    series_d.EP09, series_d.EP10, series_d.EP11,    # tolls, charges, violations
    series_e.EP12, series_e.EP13, series_e.EP14,    # payments, Stripe, payouts
    series_f.EP15, series_f.EP16, series_f.EP17,    # GPS, alerts, drivers
    series_g.EP18, series_g.EP19,                   # platform bookings, storefront
    series_h.EP20, series_h.EP21,                   # reports, the last settings tabs
    series_i.EP22, series_i.EP23, series_i.EP24, series_i.EP25, series_i.EP26,  # Turo
    series_j.EP27, series_j.EP28, series_j.EP29, series_j.EP30,  # HQ Rental Software
    series_k.EP31, series_k.EP32, series_k.EP33,  # collections agencies
    series_l.EP34, series_l.EP35,  # registration: owner, partner
    series_m.EP36, series_m.EP37, series_m.EP38,  # partners: payment options
    series_m.EP39, series_m.EP40,                 # partners: the amounts
    series_n.EP41, series_n.EP42, series_n.EP43, series_n.EP44, series_n.EP45,  # partners: the API
    series_o.EP46, series_o.EP47, series_o.EP48, series_o.EP49, series_o.EP50,  # Tesla
    series_p.EP51,                                # partners: plugins for the owners they brought
    series_q.EP52, series_q.EP53,                 # new 19.10: re-read Turo emails, refer a booking by hand
    series_r.EP54,                                # partners: the Partners page — row menu, owner pages
    series_s.EP55, series_s.EP56,                 # integrations: FleetBold, Fleetwire
    series_t.EP57,                                # new 07.11: a ticket that came by mail
    series_u.EP58,                                # new 19.11: transfer a notice to the renter
    series_v.EP59,                                # new 01.12: Booking Info actions, booking insurance
    series_w.EP60,                                # new 08.12: Turo bookings, charge by hand or send an invoice
    series_x.EP61,                                # new 10.12: paper toll statements and bills
    series_y.EP62,                                # new 10.12: Turo earnings CSV + toll invoice for Turo
    series_z.EP63, series_z.EP64,                 # new 11.12: add a driver yourself; HQ with your own keys
]

SERIES += [series_aa.EP65, series_aa.EP66]        # new 24.12: voice commands, the car's own insurance

SERIES += series_ab.EPISODES                       # new 29.12: the owner's site on My E-Z Wheels
SERIES += series_ac.EPISODES                       # new 30.12: the visual designer of that site

BY_NUM = dict((e.num, e) for e in SERIES)


def _load_translations():
    """Add the languages in langs/<lang>_<range>.py: EPISODES = {num: dict(title, sub, lines)}.

    A language other than English and Spanish lives in its own file per batch of episodes, so a batch can
    be added without touching the series files.
    """
    import importlib.util
    import io
    import json
    import os
    import re
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'langs')
    if not os.path.isdir(here):
        return
    for fn in sorted(os.listdir(here)):
        m = re.match(r'^([a-z]{2}(?:-[A-Za-z]+)?)_\w+\.py$', fn)
        if not m:
            continue
        spec = importlib.util.spec_from_file_location('langs_' + fn[:-3], os.path.join(here, fn))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for num, t in mod.EPISODES.items():
            BY_NUM[num].translate(m.group(1), t['title'], t['sub'], t['lines'])

    # Whole-language batches (24.12.2026 on): langs/<lang>_dec.json and _ab.json (67-71, under "films"), the same shape.
    for fn in sorted(os.listdir(here)):
        m = re.match(r'^([a-z]{2}(?:-[A-Za-z]+)?)_(?:dec|ab)\.json$', fn)
        if not m:
            continue
        with io.open(os.path.join(here, fn), encoding='utf-8') as f:
            batch = json.load(f)
            for num, t in batch.get('films', batch).items():
                if len(t.get('lines') or []) != len(BY_NUM[int(num)].beats):
                    print('%s: episode %s is not complete, left out' % (fn, num))
                    continue
                BY_NUM[int(num)].translate(m.group(1), t['title'], t['sub'], t['lines'])


_load_translations()
