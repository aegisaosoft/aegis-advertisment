# -*- coding: utf-8 -*-
"""Episodes 63-64 — add a driver yourself; connect HQ Rental Software yourself with your own two keys.

  63  Drivers → Add Driver → Scan License (front and back photo; the barcode on the back fills every field; "only the
      front side"; a USB licence scanner) → Your Information (check, add email and phone) → Review & Submit → Create
      Driver → the driver is on My Drivers. A licence that already belongs to a driver updates that driver.
  64  Your two HQ keys (Tenant API Token: Settings › Integrations; User API Token: Users › Custom Integration) →
      Administration → Settings → Booking Plugins (an owner sees only this tab there) → + Add booking plugin → HQ
      Rental Software → region, Tenant Token, User Token, optional ids left blank → Add integration → Verify → Sync
      now. Later: blank keeps a key, a new value replaces it; Remove disconnects.

Frames: `dr-NN-*` and `bp-NN-*` (capture-driver-hq.js) are the real dev portal shown as an owner, with DEMO DATA
(Your Company, driver Jordan Avery on a drawn SAMPLE licence). The licence reading, create driver, saving the HQ keys
and Verify were answered in the browser; nothing was saved. The HQ frames (`hq-1x-*`) are episode 27's.

Facts the narration states, checked against the code (owner-web origin/dev 11.12.2026, API 3.0.501):
UsersPage "Add Driver" opens CreateDriverWizardModal (manualOnly) with steps Scan License / Your Information / Review &
Submit; ScanLicenseStep: front OCR and back PDF417 barcode, "I only have the front side", "Use a USB license scanner";
email and phone are required; a licence number already on file shows "Submitting will update the existing driver".
/admin/settings opens for an owner and shows only the booking-plugins tab, without a tab bar (OwnerSettingsPage
ownerOnAdminPage);
OwnerBookingPluginsTab: "+ Add booking plugin" select, card with RegionSelect + the plugin's credentialFields
(HQ: Tenant Token, User Token required; Brand Id, Pickup Location Id, Vehicle Class Id optional), "Auto-sync every
(minutes)" default 60, "Also sync vehicles", Add integration; edit mode: Verify, Sync now, Remove, the privacy notice
"Leave a field blank to keep its existing value". At most one booking (fleet) plugin per owner. API: PUT/DELETE no
longer admin/partner only (OwnerBookingPluginsController, OwnerRouteScope).
"""
import io
import json
import os

from model import B, E, LANGS as SERIES_LANGS

HERE = os.path.dirname(os.path.abspath(__file__))
WIDE = (0.5, 0.5, 1.0)


def _boxes():
    try:
        return json.loads(io.open(os.path.join(HERE, 'shots', '_dh_boxes.json'), encoding='utf-8').read())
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


ADD = ring('dr-01-drivers', 'add')
ADD_INVITE = ring('dr-01-drivers', 'add', 'invite')
SIDES = ring('dr-02-scan-empty', 'front', 'imgs') or ring('dr-02-scan-empty', 'dlg')
SCANNED = ring('dr-03-scan-done', 'ok')
IMGS = ring('dr-03-scan-done', 'imgs')
WEDGE = ring('dr-03-scan-done', 'wedge')
NEXT1 = ring('dr-03-scan-done', 'next')
CONTACT = ring('dr-04-info', 'email', 'phone')
SECTIONS = ring('dr-04-info', 'licence', 'address')
CREATE = ring('dr-05-review', 'create')
NEW_ROW = ring('dr-06-created', 'row')

PICKER = ring('bp-01-tab', 'select')
TAB = ring('bp-01-tab', 'summary', 'select')
CARD = ring('bp-02-add', 'card')
REGION = ring('bp-03-filled', 'region')
KEYS = ring('bp-03-filled', 'tenant', 'user')
OPTIONAL = ring('bp-03-filled', 'optional')
ADD_INT = ring('bp-03-filled', 'add')
VERIFY = ring('bp-04-saved', 'verify')
VERIFY_SYNC = ring('bp-04-saved', 'verify', 'sync')
NOTICE = ring('bp-04-saved', 'notice')
REMOVE = ring('bp-04-saved', 'remove')


# =============================================================================== 63
EP63 = E(
    63, 'add-driver',
    'Add a driver yourself: scan the licence, check, create',
    'Agregue un conductor: escanee la licencia, revise y cree',
    'Two photos of the licence fill in the form; you add the email and the phone',
    'Dos fotos de la licencia rellenan el formulario; usted añade el correo y el teléfono',
    [
        B(en='When the renter is in front of you, add the driver yourself. Open Drivers and press Add Driver.',
          es='Cuando el arrendatario está delante de usted, agregue el conductor usted mismo. Abra Conductores y '
             'pulse Agregar conductor.',
          shot='dr-01-drivers', url='/users', cam=look(ADD, 1.8), ring=ADD, point=mid(ADD), click=3.6,
          label_en='Drivers', label_es='Conductores'),

        B(en='Invite Driver, next to it, sends the renter a link to fill in themselves. Here we do it in person.',
          es='Invitar conductor, al lado, le envía al arrendatario un enlace para que lo rellene él mismo. Aquí lo '
             'hacemos en persona.',
          cam=look(ADD_INVITE, 1.6), ring=ADD_INVITE),

        B(en='Step one: the licence. Take a photo of the front, and a photo of the back, or upload a file of each.',
          es='Primer paso: la licencia. Tome una foto del frente y otra del reverso, o suba un archivo de cada una.',
          shot='dr-02-scan-empty', cam=look(SIDES, 1.2), ring=SIDES,
          label_en='Scan License', label_es='Escanear licencia'),

        B(en='The barcode on the back carries everything: name, date of birth, licence number, expiry and address. '
             'When it is read, a green line says so.',
          es='El código de barras del reverso lo lleva todo: nombre, fecha de nacimiento, número de licencia, '
             'vencimiento y dirección. Cuando se lee, una línea verde lo confirma.',
          shot='dr-03-scan-done', cam=look(SCANNED, 1.4), ring=SCANNED),

        B(en='If you only have the front, tick the box for it. And with a USB licence scanner, press Use a USB '
             'license scanner and scan the back.',
          es='Si solo tiene el frente, marque esa casilla. Y con un escáner de licencias USB, pulse Usar un escáner '
             'de licencias USB y escanee el reverso.',
          cam=look(WEDGE, 1.3), ring=WEDGE),

        B(en='Press Next.',
          es='Pulse Siguiente.',
          cam=look(NEXT1, 1.8), ring=NEXT1, point=mid(NEXT1), click=0.8),

        B(en='Step two. The fields read from the licence are already filled in, in green. Check them, then type the '
             'driver’s email and phone: both are required.',
          es='Segundo paso. Los campos leídos de la licencia ya están rellenos, en verde. Revíselos y escriba el '
             'correo y el teléfono del conductor: los dos son obligatorios.',
          shot='dr-04-info', cam=look(CONTACT, 1.3), ring=CONTACT,
          label_en='Your Information', label_es='Tu información'),

        B(en='The licence and the address are folded below, to open and correct if needed. Then Next again.',
          es='La licencia y la dirección están plegadas abajo, para abrirlas y corregirlas si hace falta. Luego, '
             'Siguiente otra vez.',
          cam=look(SECTIONS, 1.3), ring=SECTIONS),

        B(en='Step three shows everything once more. If it is right, press Create Driver.',
          es='El tercer paso lo muestra todo una vez más. Si está bien, pulse Crear conductor.',
          shot='dr-05-review', cam=look(CREATE, 1.7), ring=CREATE, point=mid(CREATE), click=2.6,
          label_en='Review & Submit', label_es='Revisar y enviar'),

        B(en='The driver is on your list, with the licence on file, ready for a booking.',
          es='El conductor está en su lista, con la licencia archivada, listo para una reserva.',
          shot='dr-06-created', cam=look(NEW_ROW, 1.3), ring=NEW_ROW,
          label_en='My Drivers', label_es='Mis conductores'),

        B(en='One more thing: if that licence number is already on file, the portal says so before you submit, and '
             'updates that driver instead of making a second one.',
          es='Una cosa más: si ese número de licencia ya está archivado, el portal lo avisa antes de enviar, y '
             'actualiza ese conductor en lugar de crear otro.',
          cam=look(NEW_ROW, 1.3)),
    ])


# =============================================================================== 64
EP64 = E(
    64, 'hq-own-keys',
    'HQ Rental Software: connect it yourself with your own keys',
    'HQ Rental Software: conéctelo usted con sus claves',
    'Two keys from HQ, one card in Settings, and the portal reads your bookings',
    'Dos claves de HQ, una tarjeta en Configuración, y el portal lee sus reservas',
    [
        B(en='You can connect HQ Rental Software yourself. You need two keys from HQ, and one card in the portal.',
          es='Puede conectar HQ Rental Software usted mismo. Necesita dos claves de HQ y una tarjeta en el portal.',
          shot='bp-01-tab', url='/admin/settings', cam=WIDE,
          label_en='Booking Plugins', label_es='Plugins de reservas'),

        B(en='First, HQ. Open Settings, then Integrations. The Custom Integration Kit card should say Enabled. If it '
             'says Enable, press it once.',
          es='Primero, HQ. Abra Settings y luego Integrations. La tarjeta Custom Integration Kit debe decir Enabled, '
             'activado. Si dice Enable, púlselo una vez.',
          shot='hq-10-integrations', url='HQ · Settings › Integrations', cam=(0.457, 0.42, 1.18),
          ring=(0.357, 0.274, 0.200, 0.308),
          label_en='HQ · Integrations', label_es='HQ · Integraciones'),

        B(en='The first key is the Tenant API Token, in Settings, in the Integrations section. Copy it.',
          es='La primera clave es Tenant API Token, en Settings, en la sección Integrations. Cópiela.',
          shot='hq-12-tenant-token', url='HQ · Settings', cam=(0.60, 0.575, 1.42),
          ring=(0.455, 0.545, 0.300, 0.050),
          label_en='Tenant API Token', label_es='Tenant API Token'),

        B(en='The second is a user’s. Open User Management, then Users, and click Custom Integration.',
          es='La segunda es de un usuario. Abra User Management, luego Users, y haga clic en Custom Integration.',
          shot='hq-13-users', url='HQ · Settings › Users', cam=(0.30, 0.31, 1.30),
          point=(0.256, 0.304), click=2.6,
          ring=(0.206, 0.292, 0.130, 0.028),
          label_en='Users', label_es='Users'),

        B(en='Near the bottom is User API Token. Copy it too. Treat both like passwords.',
          es='Abajo está User API Token. Cópiela también. Trate las dos como contraseñas.',
          shot='hq-14-user-token', cam=(0.45, 0.56, 1.34),
          ring=(0.312, 0.535, 0.290, 0.050),
          label_en='User API Token', label_es='User API Token'),

        B(en='Now the portal. Open Administration, then Settings. There you see your booking plugins, and nothing '
             'connected yet.',
          es='Ahora el portal. Abra Administración y luego Configuración. Ahí ve sus plugins de reservas, todavía '
             'sin ninguno conectado.',
          shot='bp-01-tab', url='/admin/settings', cam=look(TAB, 1.3), ring=TAB,
          label_en='Administration › Settings', label_es='Administración › Configuración'),

        B(en='Open Add booking plugin, and choose HQ Rental Software.',
          es='Abra Añadir plugin de reservas y elija HQ Rental Software.',
          cam=look(PICKER, 1.8), ring=PICKER, point=mid(PICKER), click=1.6),

        B(en='A card opens. Choose the region where your HQ account lives. If you are not sure, HQ support can tell '
             'you.',
          es='Se abre una tarjeta. Elija la región donde está su cuenta de HQ. Si no está seguro, el soporte de HQ '
             'se lo puede decir.',
          shot='bp-03-filled', cam=look(REGION, 1.6), ring=REGION,
          label_en='HQ Rental Software', label_es='HQ Rental Software'),

        B(en='Paste the Tenant API Token into Tenant Token, and the User API Token into User Token.',
          es='Pegue Tenant API Token en Tenant Token, y User API Token en User Token.',
          cam=look(KEYS, 1.5), ring=KEYS),

        B(en='Leave the optional ids below empty: the portal works them out from each car.',
          es='Deje vacíos los identificadores opcionales de abajo: el portal los deduce de cada coche.',
          cam=look(OPTIONAL, 1.4), ring=OPTIONAL),

        B(en='Press Add integration.',
          es='Pulse Añadir integración.',
          cam=look(ADD_INT, 1.8), ring=ADD_INT, point=mid(ADD_INT), click=0.9),

        B(en='HQ is connected. Press Verify to check the keys, and Sync now to bring your cars, drivers and bookings '
             'right away. After that the portal asks HQ by itself, every hour by default.',
          es='HQ está conectado. Pulse Verificar para comprobar las claves, y Sincronizar ahora para traer sus '
             'coches, conductores y reservas en el momento. Después el portal le pregunta a HQ por su cuenta, cada '
             'hora por defecto.',
          shot='bp-04-saved', cam=look(VERIFY_SYNC, 1.5), ring=VERIFY_SYNC, point=mid(VERIFY), click=1.5,
          label_en='Connected', label_es='Conectado'),

        B(en='The keys are never shown again. To change one, type the new key and press Save changes; a field left '
             'blank keeps its key. Remove disconnects HQ.',
          es='Las claves no se vuelven a mostrar. Para cambiar una, escriba la nueva y pulse Guardar cambios; un '
             'campo vacío conserva su clave. Eliminar desconecta HQ.',
          cam=look(NOTICE, 1.3), ring=NOTICE),
    ])
