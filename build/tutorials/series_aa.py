# -*- coding: utf-8 -*-
"""Episodes 65-66, new on 24.12.2026: voice commands; the car's own insurance.

  65  The microphone (phone: top of the screen; computer: next to the logo) → say it → the list opens with those
      filters → "Extend by three days" on the booking card in front of you → Book vehicle → on a computer, by row →
      several match: choose → what it never does → languages and browsers
  66  Vehicle → Pricing → Insurance → Add insurance → photo or PDF of the card → the fields fill in → the check →
      Save insurance → what the page shows afterwards

Frames (`vp-*`, `vd-*`, `ci-*`: capture-dec-features.js, compose_dec.py) are the real dev portal shown as an owner,
with DEMO DATA. The microphone and the server's reading of the phrase are stand-ins; the filters, the window and the
new dates are the portal's own code acting on that reading. Nothing was saved.

Facts the narration states, checked against owner-web origin/main 24.12.2026 and API 3.0.576:
VoiceCommandButton (hidden where the browser has no speech recognition: not in Firefox); assistantCommands.ts (a list
opens with what was asked for and nothing left from before; edit / extend / cancel without a name act on the record on
screen; "#3" is the third row; several matches are offered as a choice; a page with unsaved changes holds it back;
it only opens and fills in, the user presses the last button); the catalogue is the user's own menu.
CarInsuranceSection / CarInsuranceModal: Liability and Full Coverage each with its own policy; company and policy
number required; VIN_MISMATCH and INSURED_NOT_OWNER only warn; saved at once on an existing car, with the vehicle on a
new one; "The policy has expired." after the end date.
"""
import io
import json
import os

import compose_dec
from model import B, E, LANGS as SERIES_LANGS

HERE = os.path.dirname(os.path.abspath(__file__))
WIDE = (0.5, 0.5, 1.0)


def _boxes():
    try:
        return json.loads(io.open(os.path.join(HERE, 'shots', '_dec_boxes.json'), encoding='utf-8').read())
    except (IOError, ValueError):
        return {}


BOXES = _boxes()


def ring(shot, *keys):
    """{lang: rect} around the measured elements `keys` of `shot`; phone frames are moved onto the canvas."""
    out = {}
    for lang in SERIES_LANGS:
        b = BOXES.get('%s/%s' % (lang, shot), {})
        rs = [b[k] for k in keys if k in b]
        if not rs:
            continue
        if shot.startswith('vp-'):
            rs = [compose_dec.to_canvas(r) for r in rs]
        x0 = max(0.0, min(r[0] for r in rs) - 0.007)
        y0 = max(0.0, min(r[1] for r in rs) - 0.009)
        x1 = min(1.0, max(r[0] + r[2] for r in rs) + 0.007)
        y1 = min(1.0, max(r[1] + r[3] for r in rs) + 0.009)
        out[lang] = (round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4))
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


def more(base, measured):
    """Hand-written coordinates (one value, or per language) plus the languages measured on their own capture."""
    out = dict(base) if isinstance(base, dict) else {'en': base}
    out.update(measured if isinstance(measured, dict) else {})
    return out if len(out) > 1 else base


P_MIC = ring('vp-01-home', 'mic')
P_LISTEN = ring('vp-02-listening', 'mic', 'heard')
P_JAN = ring('vp-03-january', 'heard')
P_DATES = ring('vp-04-list', 'dates')
P_EXTEND = ring('vp-05-extend', 'heard')
P_NEW_END = ring('vp-06-edit', 'dates')
P_BOOK = ring('vp-07-book', 'heard')
D_MIC = ring('vd-01-header', 'mic')
D_THIRD = ring('vd-02-third', 'heard')
D_EDIT = ring('vd-03-edit', 'dialog')
D_CHOICE = ring('vd-04-choose', 'heard')

TAB = ring('ci-01-pricing', 'pricing')
BOTH = ring('ci-01-pricing', 'liability', 'full')
ADD = ring('ci-01-pricing', 'add')
CERT = ring('ci-02-window', 'cert')
FILLED = ring('ci-03-read', 'company', 'policy', 'end')
WARN = ring('ci-04-warning', 'warn')
SAVE = ring('ci-03-read', 'save')
SAVED = ring('ci-05-saved', 'liability')


# =============================================================================== 65
EP65 = E(
    65, 'voice-commands',
    'Voice commands: say it, and the portal opens it',
    'Comandos de voz: dígalo y el portal lo abre',
    'Made for the phone: bookings, dates and vehicles without menus. You press the last button.',
    'Pensado para el teléfono: reservas, fechas y vehículos sin menús. El último botón lo pulsa usted.',
    [
        B(en='On a phone, menus and small tables are slow. So now you can just say what you need. Tap the '
             'microphone at the top of the screen.',
          es='En el teléfono, los menús y las tablas pequeñas son lentos. Ahora puede decir lo que necesita. Toque '
             'el micrófono, en la parte superior de la pantalla.',
          shot='vp-01-home', url='@owner.myeztoll.com · Android', cam=look(P_MIC, 1.7), ring=P_MIC, point=mid(P_MIC), click=5.2,
          label_en='The microphone', label_es='El micrófono'),

        B(en='The first time, the browser asks to use the microphone. Allow it. When you see Listening, speak.',
          es='La primera vez, el navegador pide permiso para usar el micrófono. Permítalo. Cuando vea Escuchando, '
             'hable.',
          shot='vp-02-listening', cam=look(P_LISTEN, 1.7), ring=P_LISTEN),

        B(en='For example: Show my bookings for January. What was heard is written under the button.',
          es='Por ejemplo: Muestra mis reservas de enero. Lo que ha oído aparece escrito debajo del botón.',
          shot='vp-03-january', cam=look(P_JAN, 1.7), ring=P_JAN,
          label_en='Say it', label_es='Dígalo'),

        B(en='The bookings open, and the dates are already set: the first to the thirty-first of January. A search you '
             'made before is cleared.',
          es='Se abren las reservas con las fechas ya puestas: del uno al treinta y uno de enero. La búsqueda que '
             'hizo antes se borra.',
          shot='vp-04-list', cam=look(P_DATES, 1.5), ring=P_DATES,
          label_en='Filters set for you', label_es='Los filtros, ya puestos'),

        B(en='Now a booking is in front of you, and the renter wants to keep the car. Tap the microphone and say: '
             'Extend by three days. No name, no number. It works on the booking you are looking at.',
          es='Ahora tiene una reserva delante y el arrendatario quiere quedarse con el coche. Toque el micrófono y '
             'diga: Extiende tres días. Sin nombre ni número. Actúa sobre la reserva que está viendo.',
          shot='vp-05-extend', cam=(0.5, 0.5, 1.06), ring=P_EXTEND,
          label_en='The booking on your screen', label_es='La reserva en pantalla'),

        B(en='The window opens with the new end date filled in: the fifteenth instead of the twelfth. Check it, and '
             'press Save Changes yourself.',
          es='Se abre la ventana con la nueva fecha de fin: el día quince en lugar del doce. Revísela y pulse '
             'guardar usted mismo.',
          shot='vp-06-edit', cam=look(P_NEW_END, 1.5), ring=P_NEW_END),

        B(en='The same way, you can say Edit, or Cancel this booking. Nothing is saved, booked or cancelled until you '
             'press the last button.',
          es='Del mismo modo puede decir Editar, o Cancela esta reserva. Nada se guarda, se reserva ni se cancela '
             'hasta que usted pulse el último botón.',
          cam=WIDE, label_en='You press the last button', label_es='El último botón es suyo'),

        B(en='To book a car, say its plate and the dates.',
          es='Para reservar un coche, diga su matrícula y las fechas.',
          shot='vp-07-book', cam=look(P_BOOK, 1.6), ring=P_BOOK,
          label_en='Book by voice', label_es='Reservar con la voz'),

        B(en='The booking window opens for that car, with those days chosen. Add the driver and finish.',
          es='Se abre la ventana de reserva de ese coche, con esos días elegidos. Añada el conductor y termine.',
          shot='vp-08-booking', cam=(0.5, 0.62, 1.4)),

        B(en='On a computer, the microphone is next to the logo.',
          es='En el ordenador, el micrófono está junto al logotipo.',
          shot='vd-01-header', url='/dashboard', cam=look(D_MIC, 1.9), ring=D_MIC, point=mid(D_MIC), click=1.6,
          label_en='On a computer', label_es='En el ordenador'),

        B(en='There you can go by row: Extend the third booking by five days.',
          es='Allí puede ir por filas: Extiende la tercera reserva cinco días.',
          shot='vd-02-third', url='/bookings', cam=look(D_THIRD, 1.5), ring=D_THIRD),

        B(en='It opens the third booking in the table, with five days added.',
          es='Se abre la tercera reserva de la tabla, con cinco días más.',
          shot='vd-03-edit', cam=look(D_EDIT, 1.4), ring=D_EDIT),

        B(en='If several bookings match, for example two for the same renter, choose the right one from the list.',
          es='Si hay varias coincidencias, por ejemplo dos reservas del mismo arrendatario, elija la correcta en la '
             'lista.',
          shot='vd-04-choose', url='/dashboard', cam=look(D_CHOICE, 1.6), ring=D_CHOICE,
          label_en='Several match', label_es='Varias coincidencias'),

        B(en='It opens other pages too: Open toll accounts. Add a driver. Show vehicle, and the plate. Only the pages '
             'in your own menu can be opened.',
          es='También abre otras páginas: Abre las cuentas de peaje. Agrega un conductor. Muestra el vehículo, y la '
             'matrícula. Solo se abren las páginas que están en su propio menú.',
          shot='vd-01-header', cam=WIDE, label_en='Other things to say', label_es='Otras cosas que decir'),

        B(en='Speak the language the portal is set to. All eighteen work. Use Chrome or Safari: if there is no '
             'microphone button, that browser cannot listen.',
          es='Hable en el idioma en que tiene el portal. Funcionan los dieciocho. Use Chrome o Safari: si no aparece '
             'el botón del micrófono, ese navegador no puede escuchar.',
          cam=WIDE, label_en='Eighteen languages', label_es='Dieciocho idiomas'),
    ])


# =============================================================================== 66
EP66 = E(
    66, 'car-insurance',
    'Your car’s insurance: add it from a photo of the card',
    'El seguro de su coche: añádalo con una foto de la tarjeta',
    'Liability and full coverage, each with its policy, its dates and its document',
    'Responsabilidad civil y cobertura total, cada una con su póliza, sus fechas y su documento',
    [
        B(en='Your own insurance on a car is kept on the vehicle itself. Open the vehicle, and choose the Pricing tab.',
          es='El seguro que usted tiene para un coche se guarda en el propio vehículo. Abra el vehículo y elija la '
             'pestaña Precios.',
          shot='ci-01-pricing', url='/all-vehicles', cam=look(TAB, 1.5), ring=TAB, point=mid(TAB), click=4.6,
          label_en='Edit Vehicle · Pricing', label_es='Editar vehículo · Precios'),

        B(en='At the bottom is Insurance: liability on the left, full coverage on the right. Each one has its own '
             'policy.',
          es='Abajo está Seguro: responsabilidad civil a la izquierda, cobertura total a la derecha. Cada uno tiene '
             'su propia póliza.',
          cam=look(BOTH, 1.3), ring=BOTH,
          label_en='Insurance', label_es='Seguro'),

        B(en='Press Add insurance.',
          es='Pulse Añadir seguro.',
          cam=look(ADD, 1.7), ring=ADD, point=mid(ADD), click=1.0),

        B(en='Start with the insurance card. Take a photo, upload a photo or a PDF, or take the picture with your '
             'phone.',
          es='Empiece por la tarjeta del seguro. Tome una foto, suba una foto o un PDF, o haga la foto con su '
             'teléfono.',
          shot='ci-02-window', cam=look(CERT, 1.6), ring=CERT,
          label_en='The insurance card', label_es='La tarjeta del seguro'),

        B(en='The card is read for you. The company, the policy number and the dates fill in by themselves. Check '
             'them.',
          es='La tarjeta se lee sola. La compañía, el número de póliza y las fechas se rellenan solos. Revíselos.',
          shot='ci-03-read', cam=look(FILLED, 1.35), ring=FILLED,
          label_en='Read for you', label_es='Se lee sola'),

        B(en='The document is also compared with the car. If the policy is for another vehicle, or in another person\'s '
             'name, you see a warning. It does not stop you from saving.',
          es='El documento también se compara con el coche. Si la póliza es de otro vehículo, o está a nombre de otra '
             'persona, verá un aviso. No le impide guardar.',
          shot='ci-04-warning', cam=look(WARN, 1.5), ring=WARN,
          label_en='Checked against the car', label_es='Comparado con el coche'),

        B(en='Press Save insurance. On a car you already have, it is saved at once. On a new car, it is saved together '
             'with the vehicle.',
          es='Pulse Guardar seguro. En un coche que ya tiene, se guarda en el momento. En uno nuevo, se guarda junto '
             'con el vehículo.',
          shot='ci-03-read', cam=look(SAVE, 1.6), ring=SAVE, point=mid(SAVE), click=1.4,
          label_en='Save insurance', label_es='Guardar seguro'),

        B(en='Now the page shows the company, the policy number, the dates and the document. When the end date passes, '
             'it says that the policy has expired.',
          es='Ahora la página muestra la compañía, el número de póliza, las fechas y el documento. Cuando pasa la '
             'fecha de fin, avisa de que la póliza ha vencido.',
          shot='ci-05-saved', cam=look(SAVED, 1.6), ring=SAVED,
          label_en='Always at hand', label_es='Siempre a mano'),

        B(en='This is your own insurance on the car. The insurance for one rental is recorded on the booking: episode '
             'fifty-nine shows how.',
          es='Este es su propio seguro para el coche. El seguro de un alquiler concreto se registra en la reserva: el '
             'episodio cincuenta y nueve lo explica.',
          cam=WIDE, label_en='One car, not one rental', label_es='El coche, no un alquiler'),
    ])
