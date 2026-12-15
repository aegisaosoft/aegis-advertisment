# -*- coding: utf-8 -*-
"""Episode 62 — Turo: link your cars from the Earnings CSV, and give Turo the toll invoice as a JPEG or PDF.

  62  Turo pending bookings → Turo earnings CSV → on turo.com Business → Earnings → Download CSV → Choose CSV file →
      each listing is matched to a car (VIN, then plate, then make / model / year), nothing linked yet → Create
      missing cars → Apply → linked / created. Then the tolls: Bookings → row menu → Create Invoice (unpaid tolls)
      → JPEG or PDF → on turo.com request a reimbursement for tolls and attach the file → Turo charges the guest and
      pays the owner; with the Turo mail forwarded (episodes 22-23) the tolls are marked paid by themselves.

Frames (`ts-NN-*`, capture-turo-start.js) are the real dev portal shown as an owner, with DEMO DATA (Your Company,
renter Jordan Avery, cars NJT6021 / NJL7734 / a new Kia K5). The import is answered in the browser; nothing was
saved. ts-07 is a drawn card: turo.com itself is not shot.

Facts the narration states, checked against the code (owner-web origin/main 10.12.2026):
the button "Turo earnings CSV" sits in the header of /p2p-bookings/turo (PendingBookingsPage, Turo only); the modal
text turoEarnings.howTo (Business → Earnings → Download CSV; VIN first, then plate, then make, model and year;
nothing is linked until you confirm); "Create {{n}} missing cars from the file" shows when a row can be created;
"Apply {{n}} changes"; the Bookings row menu item bookingsPage.createInvoiceUnpaidTolls shows for a booking with
Failed / Not charged tolls (utils/bookingInvoiceGate.ts) and is "the statement to present to Turo" (BookingsPage
comment); DriverInvoiceModal exports Excel, PDF and JPEG. The Turo email "… has been charged for your reimbursement
invoice" settles the booking's unpaid tolls (TollReimbursementSettlementService, API 3.0.1+), which needs the Turo
mail forwarded to the portal (episodes 22-23).
"""
import io
import json
import os

from model import B, E, LANGS as SERIES_LANGS

HERE = os.path.dirname(os.path.abspath(__file__))
WIDE = (0.5, 0.5, 1.0)


def _boxes():
    try:
        return json.loads(io.open(os.path.join(HERE, 'shots', '_ts_boxes.json'), encoding='utf-8').read())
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


def ring(shot, *keys):
    out = {}
    for lang in LANGS:
        b = BOXES.get('%s/%s' % (lang, shot), {})
        rs = [b[k] for k in keys if k in b]
        if rs:
            out[lang] = _pad(_span(rs))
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


CSV_BTN = ring('ts-01-csv-button', 'csv')
HOW = ring('ts-02-csv-empty', 'how')
CHOOSE = ring('ts-02-csv-empty', 'choose')
HOW_CHOOSE = ring('ts-02-csv-empty', 'how', 'choose')
ROWS = ring('ts-03-csv-preview', 'row1', 'row2', 'row3')
CREATE_APPLY = ring('ts-03-csv-preview', 'create', 'apply')
APPLY = ring('ts-03-csv-preview', 'apply')
DONE = ring('ts-04-csv-applied', 'row1', 'row2', 'row3')
INV_ITEM = ring('ts-05-row-menu', 'invoice')
ROW = ring('ts-05-row-menu', 'row1')
EXPORT = ring('ts-06-invoice', 'pdf', 'jpeg')
JPEG = ring('ts-06-invoice', 'jpeg')
TOTAL = ring('ts-06-invoice', 'total')
STEPS = ring('ts-07-turo-steps', 's1', 's2', 's3')
FOOT = ring('ts-07-turo-steps', 'foot')


# =============================================================================== 62
EP62 = E(
    62, 'turo-csv-invoice',
    'Turo: link your cars from the Earnings CSV, send Turo the toll invoice',
    'Turo: el CSV de ganancias y la factura de peajes para Turo',
    'One file from turo.com ties every listing to its car; the toll invoice, as a JPEG or PDF, gets the tolls back',
    'Un archivo de turo.com vincula cada anuncio con su auto; la factura de peajes, en JPEG o PDF, le devuelve los '
    'peajes',
    [
        B(en='Two things connect your Turo cars to the portal. The Earnings file from Turo ties every listing to your '
             'car. And the toll invoice is what you give Turo to get the tolls back.',
          es='Dos cosas conectan sus autos de Turo con el portal. El archivo de ganancias de Turo vincula cada anuncio '
             'con su auto. Y la factura de peajes es lo que usted le entrega a Turo para recuperar los peajes.',
          shot='ts-01-csv-button', url='/p2p-bookings/turo', cam=WIDE,
          label_en='Turo, without the phone', label_es='Turo, sin el teléfono'),

        B(en='Open Turo pending bookings, and press Turo earnings CSV.',
          es='Abra Reservas pendientes de Turo y pulse CSV de ganancias de Turo.',
          cam=look(CSV_BTN, 1.8), ring=CSV_BTN, point=mid(CSV_BTN), click=2.4,
          label_en='Turo earnings CSV', label_es='CSV de ganancias de Turo'),

        B(en='First, on turo.com, open Business, then Earnings, and press Download CSV. Back here, press Choose CSV '
             'file and pick it.',
          es='Primero, en turo.com, abra Business, luego Earnings, y pulse Download CSV. De vuelta aquí, pulse Elegir '
             'archivo CSV y selecciónelo.',
          shot='ts-02-csv-empty', cam=look(HOW_CHOOSE, 1.5), ring=HOW_CHOOSE, point=mid(CHOOSE), click=6.0),

        B(en='The portal reads the Turo vehicle id, the VIN and the plate of every car in the file, and finds your '
             'car: by VIN first, then by plate, then by make, model and year. Nothing is linked yet.',
          es='El portal lee el ID de vehículo de Turo, el VIN y la placa de cada auto del archivo, y encuentra su '
             'auto: primero por VIN, luego por placa, luego por marca, modelo y año. Todavía no se vincula nada.',
          shot='ts-03-csv-preview', cam=look(ROWS, 1.3), ring=ROWS,
          label_en='Matched to your cars', label_es='Emparejados con sus autos'),

        B(en='A car your fleet does not have yet can be created from the file: tick Create missing cars. Then press '
             'Apply.',
          es='Un auto que aún no está en su flota se puede crear desde el archivo: marque Crear autos faltantes. '
             'Luego pulse Aplicar.',
          cam=look(CREATE_APPLY, 1.6), ring=CREATE_APPLY, point=mid(APPLY), click=4.6),

        B(en='Done. Every listing is tied to its car, and new Turo bookings land on the right car.',
          es='Listo. Cada anuncio queda vinculado a su auto, y las nuevas reservas de Turo llegan al auto correcto.',
          shot='ts-04-csv-applied', cam=look(DONE, 1.3), ring=DONE),

        B(en='Now the tolls. Turo does not charge the guest for tolls by itself: you ask Turo for them. Open '
             'Bookings, and in the row menu of the Turo booking press Create Invoice, unpaid tolls.',
          es='Ahora los peajes. Turo no le cobra los peajes al huésped por sí solo: usted se los pide a Turo. Abra '
             'Reservas y, en el menú de la fila de la reserva de Turo, pulse Crear factura, peajes impagados.',
          shot='ts-05-row-menu', url='/bookings', cam=look(INV_ITEM, 1.5), ring=INV_ITEM, point=mid(INV_ITEM),
          click=7.0, label_en='The toll invoice', label_es='La factura de peajes'),

        B(en='The invoice lists every unpaid toll of the trip, with the total. Press JPEG for a picture, or PDF for a '
             'document.',
          es='La factura muestra cada peaje impagado del viaje, con el total. Pulse JPEG para una imagen, o PDF para '
             'un documento.',
          shot='ts-06-invoice', cam=look(EXPORT, 1.6), ring=EXPORT, point=mid(JPEG), click=4.4),

        B(en='Then, on turo.com, open the trip, request a reimbursement for tolls, enter the amount, and attach the '
             'JPEG or the PDF.',
          es='Luego, en turo.com, abra el viaje, solicite un reembolso de peajes, indique el importe y adjunte el '
             'JPEG o el PDF.',
          shot='ts-07-turo-steps', cam=WIDE, ring=STEPS,
          label_en='On turo.com', label_es='En turo.com'),

        B(en='Turo charges the guest and pays you. With your Turo mail forwarded to the portal, episodes 22 and 23, '
             'those tolls are marked paid by themselves.',
          es='Turo cobra al huésped y le paga a usted. Con su correo de Turo reenviado al portal, episodios 22 y 23, '
             'esos peajes se marcan como pagados solos.',
          ring=FOOT),
    ])
