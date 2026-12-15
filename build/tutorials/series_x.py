# -*- coding: utf-8 -*-
"""Episode 61 — new on 10.12.2026: paper toll statements and bills.

  61  Toll Transactions → Add paper toll bill → upload the PDF or a scan, or a photo (the computer's camera, or the
      phone through a QR code) → a bill of several pages: tick "These are pages of one bill", add the pages, Read and
      save the bill → read on the server, the window can be closed → the agency's own plugin reads every toll and
      saves it on the car with that tag or plate → a toll already loaded from the account is not added twice →
      the page switches to the statement's dates.

Frames (`pb-NN-*`, capture-paper-bills.js) are the real dev portal shown as an owner, with DEMO DATA: the company
"Your Company", an E-ZPass New Jersey account, two cars (NJT6021, NJL7734) and a made-up November statement
(ezpass-nj-statement-nov-2026.pdf, 12 tolls, $43.18, 10 new and 2 already recorded). The upload and the job polls
are answered in the browser; nothing was sent or saved.

Facts the narration states, checked against the code (owner-web origin/main: AddTollBillModal.tsx,
TollTransactionsPage.tsx, api/ownerTollBills.ts, locales tollBill.* / tollTransactions.paperBill): the button is
tollTransactions.paperBill; the window offers takePhoto, uploadFiles and phone.open (QR, desktop only); pagesMode
with MAX_PAGES = 10 and readPages; a file up to 10 MB (MAX_BYTES); the upload starts a server job that is polled,
with the steps reading / recognizing / saving, and tollBill.background says the window can be closed; the result
line is statementRead ("{{provider}}: {{n}} toll(s), {{amount}}") and statementSaved ("{{saved}} new toll(s) saved,
{{dupes}} already recorded"); onSaved switches the page to statementDates(result). The plugins match statement
rows by date, time and car; payments, account fees and tag purchases are not tolls, a refund cancels its toll
(ReadStatement in aegis-ao-tolls, PRs #82-#89 and earlier). Agencies named: those whose plugins read statements
on prod (10.12.2026).

Rings come from the capture's own measurements (shots/_pb_boxes.json), per language.
"""
import io
import json
import os

from model import B, E, LANGS as SERIES_LANGS
import series_x_langs

HERE = os.path.dirname(os.path.abspath(__file__))
WIDE = (0.5, 0.5, 1.0)


def _boxes():
    try:
        return json.loads(io.open(os.path.join(HERE, 'shots', '_pb_boxes.json'), encoding='utf-8').read())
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



ADD = ring('pb-01-page', 'add')
SOURCES = ring('pb-02-dialog', 'take', 'upload')
UPLOAD = ring('pb-02-dialog', 'upload')
PHONE_BTN = ring('pb-02-dialog', 'phone')
QR = ring('pb-03-phone', 'qr')
PAGES = ring('pb-04-pages', 'pagesMode', 'pages')
READ = ring('pb-04-pages', 'read')
READING = ring('pb-05-reading', 'rows', 'bg')
DONE = ring('pb-06-done', 'rows')
AFTER = ring('pb-07-page-after', 'dates')
TABLE = ring('pb-07-page-after', 'table')


# =============================================================================== 61
EP61 = E(
    61, 'paper-toll-bills',
    'Paper toll statements: upload, and the tolls are read',
    'Estados de cuenta en papel: súbalos y los peajes se leen solos',
    'A statement or a toll bill on paper: upload the PDF or a photo, and every toll lands on the right car',
    'Un estado de cuenta o una factura de peaje en papel: suba el PDF o una foto, y cada peaje va al auto correcto',
    [
        B(en='Every toll agency sends a monthly statement, and some bills come on paper. You do not have to type '
             'them in. Open Toll Transactions and press Add paper toll bill.',
          es='Cada agencia de peaje envía un estado de cuenta mensual, y algunas facturas llegan en papel. No tiene '
             'que escribirlas a mano. Abra Transacciones de peaje y pulse Factura de peaje en papel.',
          shot='pb-01-page', url='/toll-transactions', cam=look(ADD, 1.6), ring=ADD, point=mid(ADD), click=7.5,
          label_en='Add paper toll bill', label_es='Factura en papel'),

        B(en='Upload the PDF or a scan, or take a photo of the bill with the computer\'s camera.',
          es='Suba el PDF o un escaneo, o tome una foto de la factura con la cámara de la computadora.',
          shot='pb-02-dialog', cam=look(SOURCES, 1.5), ring=SOURCES, point=mid(UPLOAD)),

        B(en='Or press Take the photo with your phone. Scan the code with your phone camera and photograph the bill '
             'there. It is saved here, on the computer.',
          es='O pulse Tomar la foto con el teléfono. Escanee el código con la cámara del teléfono y fotografíe la '
             'factura allí. Se guarda aquí, en la computadora.',
          shot='pb-03-phone', cam=look(QR, 1.4), ring=QR,
          label_en='From your phone', label_es='Desde su teléfono'),

        B(en='A paper bill with several pages? Tick These are pages of one bill, add every page, up to ten, and '
             'press Read and save the bill.',
          es='¿Una factura de varias páginas? Marque Son páginas de una sola factura, agregue cada página, hasta '
             'diez, y pulse Leer y guardar la factura.',
          shot='pb-04-pages', cam=look(PAGES, 1.5), ring=PAGES, point=mid(READ), click=7.0,
          label_en='Several pages', label_es='Varias páginas'),

        B(en='The bill is read on the server. A long statement takes a while, so you can close this window: its '
             'tolls appear on the page when it is done.',
          es='La factura se lee en el servidor. Un estado de cuenta largo tarda un poco, así que puede cerrar esta '
             'ventana: sus peajes aparecen en la página cuando termina.',
          shot='pb-05-reading', cam=look(READING, 1.5), ring=READING,
          label_en='Read on the server', label_es='Se lee en el servidor'),

        B(en='The agency\'s own plugin reads every toll: date, time, tag or plate, toll point and amount. Each toll '
             'is saved on the car that carries that tag or plate.',
          es='El propio complemento de la agencia lee cada peaje: fecha, hora, etiqueta o placa, punto de peaje e '
             'importe. Cada peaje se guarda en el auto que lleva esa etiqueta o placa.',
          shot='pb-06-done', cam=look(DONE, 1.6), ring=DONE,
          label_en='Every toll is read', label_es='Se lee cada peaje'),

        B(en='A toll already loaded from the agency account is not added twice. Here, ten new tolls were saved, and '
             'two were already recorded. Payments and account fees are left out.',
          es='Un peaje ya cargado desde la cuenta de la agencia no se agrega dos veces. Aquí se guardaron diez '
             'peajes nuevos, y dos ya estaban registrados. Los pagos y los cargos de la cuenta se omiten.',
          cam=look(DONE, 1.6), ring=DONE,
          label_en='Nothing twice', label_es='Nada dos veces'),

        B(en='Close the window. The page now shows the statement\'s dates, with its tolls on your cars.',
          es='Cierre la ventana. La página muestra ahora las fechas del estado de cuenta, con sus peajes en sus '
             'autos.',
          shot='pb-07-page-after', cam=look(AFTER, 1.3), ring=AFTER,
          label_en='On your cars', label_es='En sus autos'),

        B(en='It works with statements from E-ZPass in every state, SunPass, I-PASS, FasTrak, The Toll Roads, HCTRA, '
             'NTTA, ExpressToll, Peach Pass, PikePass and more.',
          es='Funciona con los estados de cuenta de E-ZPass de todos los estados, SunPass, I-PASS, FasTrak, The Toll '
             'Roads, HCTRA, NTTA, ExpressToll, Peach Pass, PikePass y más.',
          cam=WIDE, ring=TABLE,
          label_en='Many agencies', label_es='Muchas agencias'),
    ])

# The other series languages (series_x_langs.py).
for _lang, _t in series_x_langs.LANGS.items():
    EP61.translate(_lang, _t['title'], _t['sub'], _t['lines'])
