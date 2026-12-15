# -*- coding: utf-8 -*-
"""Episode 60 — new on 08.12.2026: Turo bookings, charge by hand or send an invoice.

  60  On a Turo booking nothing is charged and nothing is sent to the guest on its own; the owner decides.
      Bookings → row menu → View Tolls → the yellow panel: Email / SMS → Send Stripe invoice to driver → one
      payment link for everything unpaid (tolls and fines) → or, with a working card, the orange Retry Payment
      arrow on every unpaid day of the Payments tab → View Violations → Charge card → Charge queued (no working
      card: refused, send an invoice) → Turo reimburses you → the open invoice is voided by itself (part only:
      voided whole, send a new one for the rest) → still unpaid: Refer to collections (episode 53).

Frames (`tm-NN-*`, capture-turo-manual.js) are the real dev portal shown as an owner, with DEMO DATA: a made-up
renter (Jordan Avery), the company "Your Company", a finished Turo booking BK-60117 on a Camry NJT6021, two toll
days not paid yet, two fines. The two writes are answered in the browser; nothing was sent or saved.

Facts the narration states, checked against the code (aegis-ao-api 3.0.480 = wt-skip-rental-invoice 85cbf512,
owner-web origin/main 08ee9372 "Rental-platform bookings: manual card charge and Stripe invoice buttons"):
the panel shows only when charges-by-booking says manualChargeOnly (BookingTollsModal.tsx); its text is
bookingTolls.manual.note ("tolls and fines are not charged automatically … An invoice is voided automatically
when the platform reimburses you"); Email is ticked by default, SMS not, at least one is required (pickChannel);
the button posts /TollPayment/driver-invoice/stripe-send and the panel prints "Invoice for {{amount}}" with
· email / · SMS and an "Open invoice" link (rentalPlatformManual.ts, StripeDriverInvoiceSendResult); the invoice
is one Stripe payment link for everything still unpaid on the booking, tolls and fines together (API 3.0.480);
the retry arrow (bookingTolls.retryPayment) shows on Failed/PendingBlocking and, for manualChargeOnly, on New and
InProgress days too, and charges the driver's card (/TollPayment/retry-charge); Charge card shows for a fine not
charged yet (NotCharged / ChargeFailed) when the violations read says manualChargeOnly, and queues the fine for
the charger (RentalPlatformManualViolationCharge.RequestAsync: marker "Manual charge requested by the owner",
the row then shows bookings.violations.chargePending); without a card on file the answer is "The driver has no
card on file. Send them an invoice instead." (toast); a Turo reimbursement (the Turo email or an admin entry)
voids an open invoice that bills those tolls, a partial one voids the whole invoice and the button issues a new
one for the remainder (brief of 08.12, API 3.0.480); Refer to collections is in the same row menu for an ended
booking with something unpaid (utils/bookingInvoiceGate.ts) and is episode 53.

Rings come from the capture's own measurements (shots/_tm_boxes.json), per language.
"""
import io
import json
import os

from model import B, E, LANGS as SERIES_LANGS
import series_w_langs

HERE = os.path.dirname(os.path.abspath(__file__))
WIDE = (0.5, 0.5, 1.0)


def _boxes():
    try:
        return json.loads(io.open(os.path.join(HERE, 'shots', '_tm_boxes.json'), encoding='utf-8').read())
    except (IOError, ValueError):
        return {}


BOXES = _boxes()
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


ROW = ring('tm-01-row-menu', 'row1')
TOLLS_ITEM = ring('tm-01-row-menu', 'tolls')
REFER_ITEM = ring('tm-01-row-menu', 'refer')
PANEL = ring('tm-02-tolls-panel', 'panel')
SEND = ring('tm-02-tolls-panel', 'email', 'sms', 'send')
SEND_BTN = ring('tm-02-tolls-panel', 'send')
RESULT_ROW = ring('tm-03-invoice-sent', 'result')
RTL = ('fa', 'ur')


def _text_ring(rings, width):
    """The result line is a full-width block; ring only its start, where the text is (the right end in RTL)."""
    out = {}
    for lang, (x, y, w, h) in (rings or {}).items():
        ww = min(w, width)
        out[lang] = (round(x + w - ww, 4) if lang in RTL else x, y, ww, h)
    return out or None


RESULT = _text_ring(RESULT_ROW, 0.3)
RETRY = ring('tm-04-payments-retry', 'retry')
RETRY_VIEW = ring('tm-04-payments-retry', 'retry', 'paymentsTab')
CHARGE = ring('tm-05-violations', 'charge')
CHARGE_PRESSED = ring('tm-05-violations', 'charge1')   # the last one, which capture presses for tm-06
QUEUED = ring('tm-06-violation-queued', 'row2')
QUEUED_TXT = ring('tm-06-violation-queued', 'queued')


# =============================================================================== 60
EP60 = E(
    60, 'turo-manual-charge',
    'Turo bookings: charge by hand or send an invoice',
    'Reservas de Turo: cobre a mano o envíe una factura',
    'Nothing is charged or sent to a Turo guest on its own: you charge a working card, or send one Stripe invoice',
    'A un huésped de Turo no se le cobra ni se le escribe por sí solo: usted cobra una tarjeta válida o envía una '
    'factura de Stripe',
    [
        B(en='On a Turo booking, the portal never charges the guest\'s card and never writes to the guest on its own, '
             'for tolls or for fines. You decide, by hand.',
          es='En una reserva de Turo, el portal nunca cobra la tarjeta del huésped ni le escribe por sí solo, ni por '
             'peajes ni por multas. Usted decide, a mano.',
          shot='tm-01-row-menu', url='/bookings', cam=look(ROW, 1.3), ring=ROW,
          label_en='Turo bookings', label_es='Reservas de Turo'),

        B(en='Open Bookings. In the row menu of the Turo booking, press View Tolls.',
          es='Abra Reservas. En el menú de la fila de la reserva de Turo, pulse Ver peajes.',
          cam=look(TOLLS_ITEM, 1.6), ring=TOLLS_ITEM, point=mid(TOLLS_ITEM), click=2.6,
          label_en='View Tolls', label_es='Ver peajes'),

        B(en='At the top, a yellow panel. Tick Email, SMS or both, and press Send Stripe invoice to driver.',
          es='Arriba hay un panel amarillo. Marque Correo, SMS o ambos, y pulse Enviar factura de Stripe al '
             'conductor.',
          shot='tm-02-tolls-panel', cam=look(SEND, 1.6), ring=SEND, point=mid(SEND_BTN), click=4.2,
          label_en='Send an invoice', label_es='Enviar una factura'),

        B(en='The driver gets one Stripe payment link for everything still unpaid on this booking: tolls and fines '
             'together. The panel shows the amount, and Open invoice opens it.',
          es='El conductor recibe un solo enlace de pago de Stripe por todo lo que sigue sin pagar en esta reserva: '
             'peajes y multas juntos. El panel muestra el importe, y Abrir factura la abre.',
          shot='tm-03-invoice-sent', cam=look(RESULT, 1.6), ring=RESULT),

        B(en='If the guest has a working card, you can charge it instead. On the Payments tab, every day not paid '
             'yet has an orange arrow, Retry Payment. Press it to charge the card.',
          es='Si el huésped tiene una tarjeta válida, puede cobrarla. En la pestaña Pagos, cada día aún sin pagar '
             'tiene una flecha naranja, Reintentar pago. Púlsela para cobrar la tarjeta.',
          shot='tm-04-payments-retry', cam=look(RETRY_VIEW, 1.5), ring=RETRY, point=mid(RETRY),
          label_en='Charge the card', label_es='Cobrar la tarjeta'),

        B(en='For fines, press View Violations in the same row menu. Each fine not charged yet has Charge card.',
          es='Para las multas, pulse Ver infracciones en el mismo menú de la fila. Cada multa aún sin cobrar tiene '
             'Cobrar a la tarjeta.',
          shot='tm-05-violations', cam=look(CHARGE, 1.5), ring=CHARGE, point=mid(CHARGE_PRESSED), click=4.0,
          label_en='Charge card', label_es='Cobrar a la tarjeta'),

        B(en='Press it, and that fine waits for the next charging run: the row says Charge queued. With no working '
             'card, the portal refuses and tells you to send an invoice instead.',
          es='Púlselo y esa multa espera al próximo cobro: la fila dice Cobro en cola. Sin una tarjeta válida, el '
             'portal lo rechaza y le indica que envíe una factura.',
          shot='tm-06-violation-queued', cam=look(QUEUED, 1.4), ring=QUEUED_TXT),

        B(en='When Turo pays you back for those tolls, an open invoice that bills them is cancelled by itself. If '
             'Turo pays only part, the whole invoice is cancelled: send a new one for the rest with the same button.',
          es='Cuando Turo le reembolsa esos peajes, la factura abierta que los cobra se anula sola. Si Turo paga '
             'solo una parte, se anula toda la factura: envíe una nueva por el resto con el mismo botón.',
          shot='tm-02-tolls-panel', cam=look(SEND, 1.6), ring=SEND_BTN,
          label_en='Turo pays you back', label_es='Turo le reembolsa'),

        B(en='Still not paid? Refer to collections, in the same row menu. Episode 53 shows how.',
          es='¿Sigue sin pagar? Enviar a cobranza, en el mismo menú de la fila. El episodio 53 muestra cómo.',
          shot='tm-01-row-menu', cam=look(REFER_ITEM, 1.6), ring=REFER_ITEM, point=mid(REFER_ITEM),
          label_en='Refer to collections', label_es='Enviar a cobranza'),
    ])

# The other series languages (series_w_langs.py).
for _lang, _t in series_w_langs.LANGS.items():
    EP60.translate(_lang, _t['title'], _t['sub'], _t['lines'])
