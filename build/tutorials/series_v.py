# -*- coding: utf-8 -*-
"""Episode 59 — new on 01.12.2026: Booking Info, what you can do with a booking, and its insurance.

  59  Bookings → row menu → Booking Info: the buttons under the title follow the booking (before it starts,
      while it runs, after it ends); Add insurance → whose policy it is → photograph or upload the insurance
      card, or send it from the phone by QR → the fields fill themselves → the checks (another vehicle, another
      person) → the policy shows what the card said

Frames (`bi-NN-*`, capture-insurance.js) are the real dev portal shown as an owner, with DEMO DATA: a made-up
renter (Riley Morgan), the company "Your Company", a Camry NJT4102, and a sample insurance card (ins_card.py) —
the renter's own policy on a Honda. The writes are answered in the browser; nothing was saved.

Facts the narration states, checked against the code (aegis-ao-api 3.0.410, owner-web origin/main #901-#908,
aegis-ao-insurance Core 1.0.4 / manual-policy 2.0.4): the toolbar actions per stage are utils/bookingInfoActions.ts
(before the start Edit Reservation, Change Car, Cancel Booking; running Extend, Change Car, Complete Early; ended
Deposit when one is held and Reopen Booking; cancelled Restore Booking); the insurance button is disabled with a
reason when no plugin is connected or none can cover the booking (utils/bookingInsuranceToolbar.ts); the holder
question appears for a plugin whose coverage is Any (manual-policy); the card is read on the server and fills the
fields tagged Autofill; the check is InsuranceDocumentCheck (owner's policy: VIN must be the car's, insured the
owner; renter's own policy: insured the renter, another VIN expected) and only warns; the policy keeps the holder,
what the card said and the warnings (BookingInsurancePolicies.Holder / DocumentDataJson / DocumentWarnings); From
phone is offered on a computer only (isMobileDevice).

Rings come from the capture's own measurements (shots/_bi_boxes.json), per language.
"""
import io
import json
import os

from model import B, E, LANGS as SERIES_LANGS
import series_v_langs

HERE = os.path.dirname(os.path.abspath(__file__))
WIDE = (0.5, 0.5, 1.0)


def _boxes():
    try:
        return json.loads(io.open(os.path.join(HERE, 'shots', '_bi_boxes.json'), encoding='utf-8').read())
    except (IOError, ValueError):
        return {}


BOXES = _boxes()
# Every series language: the rings are the capture's own measurements per language (RTL included).
LANGS = SERIES_LANGS


def _pad(r, px=0.008, py=0.008):
    x, y, w, h = r
    nx, ny = max(0.0, x - px), max(0.0, y - py)
    return (round(nx, 4), round(ny, 4), round(min(1.0 - nx, w + 2 * px), 4), round(min(1.0 - ny, h + 2 * py), 4))


def _span(rs):
    x0 = min(r[0] for r in rs); y0 = min(r[1] for r in rs)
    x1 = max(r[0] + r[2] for r in rs); y1 = max(r[1] + r[3] for r in rs)
    return (x0, y0, x1 - x0, y1 - y0)


def ring(shot, *keys, pad=True):
    """{lang: rect} around the measured elements `keys` of `shot`; a language whose frame lacks one is left out."""
    out = {}
    for lang in LANGS:
        b = BOXES.get('%s/%s' % (lang, shot), {})
        rs = [b[k] for k in keys if k in b]
        if rs:
            r = _span(rs)
            out[lang] = _pad(r) if pad else tuple(round(v, 4) for v in r)
    return out or None


def look(rings, zoom):
    if not rings:
        return WIDE
    out = {}
    for lang, (x, y, w, h) in rings.items():
        z = max(1.0, min(zoom, 0.9 / max(w, 0.01), 0.85 / max(h, 0.01)))
        out[lang] = (round(x + w / 2, 4), round(y + h / 2, 4), round(z, 3))
    return out


def mid(rings):
    return {lang: (round(x + w / 2, 4), round(y + h / 2, 4)) for lang, (x, y, w, h) in rings.items()} if rings else None


INFO_ITEM = ring('bi-01-row-menu', 'info')
TB_UP = ring('bi-02-info-upcoming', 'edit', 'car', 'cancel', 'insurance')
TB_RUN = ring('bi-03-info-running', 'extend', 'car', 'early', 'insurance')
TB_END = ring('bi-04-info-ended', 'deposit', 'reopen', 'insurance')
INS_BTN = ring('bi-02-info-upcoming', 'insurance')
HOLDER = ring('bi-05-insurance', 'holder')
CERT = ring('bi-05-insurance', 'cert')
FILLED = ring('bi-06-card-owner', 'carrier', 'policyNo')
WARN = ring('bi-06-card-owner', 'warn', 'owner')
WARN_ONLY = ring('bi-06-card-owner', 'warn')
RENTER_OK = ring('bi-07-card-renter', 'renter', 'cert')
QR = ring('bi-08-phone-qr', 'qr')
ARCHIVE = ring('bi-09-policy', 'archive')


# =============================================================================== 59
EP59 = E(
    59, 'booking-info-insurance',
    'Booking Info: act on a booking and record its insurance',
    'Información de la reserva: acciones y seguro de la reserva',
    'The buttons follow the booking; the insurance card is read for you and checked against the car and the people',
    'Los botones siguen a la reserva; la tarjeta del seguro se lee sola y se compara con el coche y las personas',
    [
        B(en='Open Bookings. In the row menu of a booking, press Booking Info.',
          es='Abra Reservas. En el menú de la fila de una reserva, pulse Información de la reserva.',
          shot='bi-01-row-menu', url='/bookings', cam=look(INFO_ITEM, 1.5), ring=INFO_ITEM,
          point=mid(INFO_ITEM), click=2.4,
          label_en='Booking Info', label_es='Información de la reserva'),

        B(en='Under the title, buttons show what you can do with this booking right now. Before it starts: edit '
             'the dates, change the car, or cancel it.',
          es='Bajo el título, los botones muestran lo que puede hacer ahora con esta reserva. Antes de que '
             'empiece: cambiar las fechas, cambiar el coche o cancelarla.',
          shot='bi-02-info-upcoming', cam=look(TB_UP, 1.5), ring=TB_UP),

        B(en='While it runs: extend it, change the car, or end it early.',
          es='Mientras transcurre: extenderla, cambiar el coche o terminarla antes.',
          shot='bi-03-info-running', cam=look(TB_RUN, 1.5), ring=TB_RUN),

        B(en='After it ends: keep part of the deposit for damage or return it, or reopen the booking with a new '
             'end date.',
          es='Cuando termina: retener parte del depósito por daños o devolverlo, o reabrir la reserva con una '
             'nueva fecha de fin.',
          shot='bi-04-info-ended', cam=look(TB_END, 1.5), ring=TB_END,
          label_en='The buttons follow the booking', label_es='Los botones siguen a la reserva'),

        B(en='To record the insurance for a booking, press Add insurance.',
          es='Para registrar el seguro de una reserva, pulse Añadir seguro.',
          shot='bi-02-info-upcoming', cam=look(INS_BTN, 1.8), ring=INS_BTN, point=mid(INS_BTN), click=2.0,
          label_en='Add insurance', label_es='Añadir seguro'),

        B(en='First say whose policy it is: your own policy on this car, or the renter\'s own policy.',
          es='Primero indique de quién es la póliza: la suya para este coche, o la póliza propia del '
             'arrendatario.',
          shot='bi-05-insurance', cam=look(HOLDER, 1.6), ring=HOLDER),

        B(en='Then take a photo of the insurance card, upload a photo or a PDF, or press From phone.',
          es='Luego haga una foto de la tarjeta del seguro, suba una foto o un PDF, o pulse Desde el teléfono.',
          cam=look(CERT, 1.6), ring=CERT),

        B(en='The card is read for you: the insurance company, the policy number and the dates fill in by '
             'themselves. Check them.',
          es='La tarjeta se lee sola: la compañía de seguros, el número de póliza y las fechas se rellenan '
             'solos. Revíselos.',
          shot='bi-06-card-owner', cam=look(FILLED, 1.5), ring=FILLED,
          label_en='Read for you', label_es='Se lee sola'),

        B(en='Then it is checked against the booking. Here it says the policy is for another vehicle, and the '
             'insured is the renter, not you.',
          es='Después se compara con la reserva. Aquí indica que la póliza es de otro vehículo y que el '
             'asegurado es el arrendatario, no usted.',
          cam=look(WARN_ONLY, 1.4), ring=WARN_ONLY),

        B(en='That is right: this is the renter\'s own policy, on their own car. Choose The renter\'s own policy, '
             'and the warnings go away.',
          es='Es correcto: es la póliza propia del arrendatario, para su propio coche. Elija La póliza propia '
             'del arrendatario y los avisos desaparecen.',
          shot='bi-07-card-renter', cam=look(RENTER_OK, 1.4), ring=RENTER_OK,
          label_en='Whose policy?', label_es='¿De quién es la póliza?'),

        B(en='A warning never stops you. You can still save, and it is kept with the policy.',
          es='Un aviso nunca le detiene. Puede guardar igualmente, y queda guardado con la póliza.',
          cam=WIDE),

        B(en='On a computer, From phone shows a code. Scan it with your phone, take the photo there, and the '
             'fields fill in here.',
          es='En el ordenador, Desde el teléfono muestra un código. Escanéelo con el teléfono, haga la foto allí '
             'y los campos se rellenan aquí.',
          shot='bi-08-phone-qr', cam=look(QR, 1.4), ring=QR,
          label_en='From phone', label_es='Desde el teléfono'),

        B(en='After you save, the policy shows whose it is, and what the card said: the insured, the vehicle, the '
             'VIN and the dates.',
          es='Al guardar, la póliza muestra de quién es y lo que decía la tarjeta: el asegurado, el vehículo, el '
             'VIN y las fechas.',
          say_en='After you save, the policy shows whose it is, and what the card said: the insured, the vehicle, '
                 'the V I N and the dates.',
          say_es='Al guardar, la póliza muestra de quién es y lo que decía la tarjeta: el asegurado, el vehículo, '
                 'el número de bastidor y las fechas.',
          shot='bi-09-policy', cam=look(ARCHIVE, 1.5), ring=ARCHIVE,
          label_en='Kept with the policy', label_es='Guardado con la póliza'),
    ])

# The other series languages (series_v_langs.py).
for _lang, _t in series_v_langs.LANGS.items():
    EP59.translate(_lang, _t['title'], _t['sub'], _t['lines'])
