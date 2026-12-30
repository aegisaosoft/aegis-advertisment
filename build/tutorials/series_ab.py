# -*- coding: utf-8 -*-
"""Episodes 67-71, new on 29.12.2026: the owner's own car rental site on My E-Z Wheels.

  67  Create the site: Company → Settings → Company & Domain → Create domain; what it looks like on the first day
  68  Put a car on the site and take it off: the globe in the list, the price question, the row menu, the car's card
  69  How a renter books: search → car → dates and extras → e-mail → registration, card, agreement → My bookings
  70  Your own design: colours, logo, photo, words, contact, terms, languages, Save
  71  Design templates: choose, use, change, save as your own

Frames (`sd-*` the portal, `st-*` the site: capture-storefront.js) are the real owner-web and myezwheels builds with every
answer made up; nothing was saved anywhere. Facts checked against owner-web and myezwheels origin/dev and the API,
29.12.2026: CompanyDomainCard (locked once created), StorefrontController (published + ShowInMyEzWheels + a price > 0 +
an active domain), planMyEzWheelsClick (green hides; amber and grey ask for a price, publish, switch on), DesignPage and
TemplatesTab (a template fills the page, the site changes on Save; it covers four colours, the banner and the background
image), BookingCommissionDefaults (the percentage is taken only
from bookings charged through our own booking system), BookingView / BookingAuthModal / BookingWizardModal, MyBookingsPage.
"""
import io
import json
import os

from model import B, E, LANGS as SERIES_LANGS
from series_aa import WIDE, look, mid

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = '@yourcompany.myezwheels.com'


def _boxes():
    try:
        return json.loads(io.open(os.path.join(HERE, 'shots', '_sf_boxes.json'), encoding='utf-8').read())
    except (IOError, ValueError):
        return {}


BOXES = _boxes()


def ring(shot, *keys):
    """{lang: rect} around the measured elements `keys` of `shot`."""
    out = {}
    for lang in SERIES_LANGS:
        b = BOXES.get('%s/%s' % (lang, shot), {})
        rs = [b[k] for k in keys if k in b]
        if not rs:
            continue
        x0 = max(0.0, min(r[0] for r in rs) - 0.006)
        y0 = max(0.0, min(r[1] for r in rs) - 0.009)
        x1 = min(1.0, max(r[0] + r[2] for r in rs) + 0.006)
        y1 = min(1.0, max(r[1] + r[3] for r in rs) + 0.009)
        out[lang] = (round(x0, 4), round(y0, 4), round(x1 - x0, 4), round(y1 - y0, 4))
    return out or None


def view(x, y, zoom):
    """A plain camera on a portal page: mirrored in the languages written right to left, as the page is."""
    return {'en': (x, y, zoom), 'fa': (round(1 - x, 3), y, zoom), 'ur': (round(1 - x, 3), y, zoom)}


def at(shot, *keys, **kw):
    """Camera and ring on `keys` of `shot`; click=seconds also sends the cursor there."""
    r = ring(shot, *keys)
    out = dict(shot=shot, cam=look(r, kw.get('zoom', 1.5)), ring=r)
    if 'click' in kw:
        out.update(point=mid(r), click=kw['click'])
    return out


# =============================================================================== 67
EP67 = E(
    67, 'myezwheels-site',
    'Your own page on the My E-Z Wheels marketplace',
    'Su propia página en el marketplace My E-Z Wheels',
    'Choose the address, press one button, and the site is open',
    'Elija la dirección, pulse un botón y el sitio está abierto',
    [
        B(en='My E-Z Wheels is a marketplace for car rental. You get your own page there, at your own address, where '
             'customers see your cars and book them.',
          es='My E-Z Wheels es un marketplace de alquiler de coches. Allí tiene su propia página, con su propia dirección, '
             'donde los clientes ven sus coches y los reservan.',
          shot='st-02-own', url=SITE, cam=WIDE, label_en='A marketplace, and your page on it', label_es='Un marketplace, y su página en él'),
        B(en='In the portal, open Company, then Settings.',
          es='En el portal, abra Empresa y después Configuración.',
          url='/settings', label_en='Company · Settings', label_es='Empresa · Configuración',
          **at('sd-01-domain', 'menu', zoom=1.7, click=1.8)),
        B(en='Find Company and Domain. Type your company name, the way customers should see it.',
          es='Busque Empresa y dominio. Escriba el nombre de su empresa, tal como deben verlo los clientes.',
          label_en='Company & Domain', label_es='Empresa y dominio', **at('sd-01-domain', 'card', zoom=1.4)),
        B(en='Then type the address of the site: small letters, digits and hyphens. Choose it carefully. Once the site is '
             'created, the name and the address are locked.',
          es='Después escriba la dirección del sitio: letras minúsculas, cifras y guiones. Elíjala con cuidado. Una vez '
             'creado el sitio, el nombre y la dirección quedan bloqueados.',
          label_en='The address', label_es='La dirección', **at('sd-01-domain', 'domain', zoom=1.8)),
        B(en='Press Create domain.', es='Pulse Crear dominio.', **at('sd-01-domain', 'create', zoom=1.8, click=0.9)),
        B(en='The steps are shown one after another. Wait until they finish. The last one, the security certificate, can '
             'take about two minutes.',
          es='Los pasos aparecen uno tras otro. Espere a que terminen. El último, el certificado de seguridad, puede '
             'tardar unos dos minutos.',
          label_en='Wait for the steps', label_es='Espere los pasos', **at('sd-02-creating', 'steps', zoom=1.5)),
        B(en='When you see Active, the site is open. Click the link to look at it.',
          es='Cuando vea Activo, el sitio está abierto. Pulse el enlace para verlo.',
          label_en='The site is open', label_es='El sitio está abierto', **at('sd-03-active', 'link', zoom=1.8, click=3.0)),
        B(en='This is how it looks on the first day: black and yellow, with the standard words.',
          es='Así se ve el primer día: negro y amarillo, con los textos estándar.',
          shot='st-00-new', url=SITE, cam=WIDE, label_en='The first day', label_es='El primer día'),
        B(en='What does it cost? If you work with your own booking system, My E-Z Wheels is free, and the bookings go to your '
             'system. If you use our booking system, you pay us a small agreed percentage of each booking.',
          es='¿Cuánto cuesta? Si trabaja con su propio sistema de reservas, My E-Z Wheels es gratis y las reservas van a su '
             'sistema. Si usa nuestro sistema de reservas, nos paga un pequeño porcentaje acordado de cada reserva.',
          cam=WIDE, label_en='What it costs', label_es='Cuánto cuesta'),
        B(en='A new site has no cars yet. You decide which cars appear on it. That is the next episode.',
          es='Un sitio nuevo todavía no tiene coches. Usted decide cuáles aparecen. Lo vemos en el próximo episodio.',
          cam=(0.5, 0.75, 1.3), label_en='Next: your cars', label_es='Ahora, sus coches'),
    ])


# =============================================================================== 68
EP68 = E(
    68, 'myezwheels-cars',
    'Put a car on your website, or take it off',
    'Ponga un coche en su sitio, o quítelo',
    'One click on the globe: green is on the site, grey is not',
    'Un clic en el globo: verde está en el sitio, gris no',
    [
        B(en='A car appears on your website only when you say so. Open All Vehicles, and look at the globe in each row.',
          es='Un coche aparece en su sitio solo cuando usted lo decide. Abra Todos los vehículos y mire el globo de cada '
             'fila.',
          url='/all-vehicles', label_en='All Vehicles', label_es='Todos los vehículos',
          **at('sd-06-list', 'column', zoom=1.5)),
        B(en='Green: the car is on the site, and customers can book it.',
          es='Verde: el coche está en el sitio y los clientes pueden reservarlo.',
          label_en='Green: on the site', label_es='Verde: en el sitio', **at('sd-06-list', 'green', zoom=2.2)),
        B(en='Grey: the car is not on the site.',
          es='Gris: el coche no está en el sitio.',
          label_en='Grey: not on the site', label_es='Gris: no está en el sitio', **at('sd-06-list', 'grey', zoom=2.2)),
        B(en='Amber: it is switched on, but customers still do not see it. It has no price, or it is not published. Hold the '
             'mouse over the globe, and it tells you which.',
          es='Ámbar: está activado, pero los clientes aún no lo ven. No tiene precio o no está publicado. Ponga el ratón '
             'sobre el globo y se lo dirá.',
          label_en='Amber: something is missing', label_es='Ámbar: falta algo', **at('sd-06-list', 'amber', zoom=2.2)),
        B(en='To put a car on the site, click its grey or amber globe. That is all.',
          es='Para poner un coche en el sitio, pulse su globo gris o ámbar. Nada más.',
          label_en='Put it on the site', label_es='Ponerlo en el sitio', **at('sd-06-list', 'grey', zoom=2.0, click=2.6)),
        B(en='If the car has no price, you are asked for a daily price. Type it, and press Set price and publish.',
          es='Si el coche no tiene precio, se le pide un precio diario. Escríbalo y pulse Fijar precio y publicar.',
          label_en='A price is needed', label_es='Hace falta un precio', **at('sd-07-ask-price', 'dialog', zoom=1.6)),
        B(en='To take a car off the site, click the green globe.',
          es='Para quitar un coche del sitio, pulse el globo verde.',
          label_en='Take it off the site', label_es='Quitarlo del sitio', **at('sd-06-list', 'green', zoom=2.0, click=2.2)),
        B(en='It turns grey, and customers no longer see the car. The car itself stays in your list, with its bookings and '
             'tolls.',
          es='Se pone gris y los clientes ya no ven el coche. El coche sigue en su lista, con sus reservas y sus peajes.',
          **at('sd-08-hidden', 'green', zoom=2.0)),
        B(en='The same is in the menu of the row: right-click it, and choose Hide from My E-Z Wheels.',
          es='Lo mismo está en el menú de la fila: pulse con el botón derecho y elija Ocultar de My E-Z Wheels.',
          label_en='The row menu', label_es='El menú de la fila', **at('sd-09-menu', 'item', zoom=1.8)),
        B(en='And it is in the card of the car. Two boxes must be ticked: Publish listing, and Show on My E-Z Wheels. Untick '
             'the second one to take the car off. Then press Save Vehicle.',
          es='Y está en la ficha del coche. Deben estar marcadas dos casillas: Publicar anuncio y Mostrar en My E-Z '
             'Wheels. Desmarque la segunda para quitar el coche. Después pulse Guardar vehículo.',
          label_en='In the card of the car', label_es='En la ficha del coche', **at('sd-04-car', 'publish', 'show', zoom=1.6)),
        B(en='Prices are on the Pricing tab: by the day, the week and the month. Fill in at least one.',
          es='Los precios están en la pestaña Precios: por día, por semana y por mes. Rellene al menos uno.',
          label_en='Pricing', label_es='Precios', shot='sd-05-price', cam=view(0.58, 0.34, 1.6)),
        B(en='And this is what customers see: the picture, the year, the city, the prices, and the Book button.',
          es='Y esto es lo que ven los clientes: la imagen, el año, la ciudad, los precios y el botón Reservar.',
          url=SITE, label_en='On the site', label_es='En el sitio', **at('st-03-cars', 'card', zoom=1.2)),
        B(en='If you do not see the globes at all, your site has not been created yet. Episode sixty-seven shows how.',
          es='Si no ve ningún globo, su sitio todavía no está creado. El episodio sesenta y siete explica cómo hacerlo.',
          url='/settings', label_en='No globes?', label_es='¿No hay globos?', **at('sd-01-domain', 'card', zoom=1.3)),
    ])


# =============================================================================== 69
EP69 = E(
    69, 'myezwheels-booking',
    'How a customer books a car on your website',
    'Cómo reserva un cliente en su sitio',
    'From the search to the signed agreement, and what you see in the portal',
    'De la búsqueda al contrato firmado, y lo que ve usted en el portal',
    [
        B(en='Let us book a car the way your customer does. They open your site and choose the dates, the category and the '
             'city.',
          es='Reservemos un coche como lo hace su cliente. Abre su sitio y elige las fechas, la categoría y la ciudad.',
          url=SITE, label_en='Find a car', label_es='Buscar un coche', **at('st-02-own', 'form', zoom=1.25)),
        B(en='Below are your cars, with prices. The customer presses Book.',
          es='Debajo están sus coches, con precios. El cliente pulsa Reservar.',
          label_en='Your cars', label_es='Sus coches', **at('st-03-cars', 'book', zoom=1.7, click=3.0)),
        B(en='The calendar shows the free days. Days when the car is already booked are pale, and cannot be chosen.',
          es='El calendario muestra los días libres. Los días en que el coche ya está reservado salen pálidos y no se '
             'pueden elegir.',
          shot='st-04-car', cam=(0.72, 0.38, 1.6), label_en='The dates', label_es='Las fechas'),
        B(en='Then the extras you offer, such as a child seat or delivery to the airport. The total changes at once.',
          es='Después, los extras que usted ofrece, como una silla infantil o la entrega en el aeropuerto. El total cambia '
             'al momento.',
          label_en='Extras and total', label_es='Extras y total', **at('st-05-extras', 'extras', 'total', zoom=1.6)),
        B(en='Complete booking.', es='Completar reserva.', **at('st-05-extras', 'submit', zoom=1.8, click=0.8)),
        B(en='The site asks for an e-mail. A customer who has an account signs in. A new one registers, adds a card and signs '
             'your agreement, all on the same site.',
          es='El sitio pide un correo. El cliente que ya tiene cuenta inicia sesión. El nuevo se registra, añade una '
             'tarjeta y firma su contrato, todo en el mismo sitio.',
          label_en='Who is booking', label_es='Quién reserva', **at('st-06-email', 'dialog', zoom=1.5)),
        B(en='If they stop halfway, they get a link by e-mail and can finish later.',
          es='Si lo deja a medias, recibe un enlace por correo y puede terminar más tarde.',
          cam=WIDE, label_en='They can finish later', label_es='Puede terminar después'),
        B(en='For the customer, everything is in My bookings. There they can change the return date, or cancel.',
          es='El cliente lo tiene todo en Mis reservas. Allí puede cambiar la fecha de devolución o cancelar.',
          label_en='My bookings', label_es='Mis reservas', **at('st-07-my-bookings', 'change', 'cancel', zoom=1.6)),
        B(en='And you see the booking in the portal, in Bookings, next to all the others.',
          es='Y usted ve la reserva en el portal, en Reservas, junto a todas las demás.',
          url='/bookings', label_en='In your portal', label_es='En su portal', **at('sd-30-bookings', 'row', zoom=1.3)),
        B(en='If you work with a booking system connected to the portal, the booking goes there.',
          es='Si trabaja con un sistema de reservas conectado al portal, la reserva va a ese sistema.',
          cam=WIDE, label_en='Your booking system', label_es='Su sistema de reservas'),
    ])


# =============================================================================== 70
EP70 = E(
    70, 'myezwheels-design',
    'Change the look of your website: colors, logo, photo and words',
    'Cambie el aspecto de su sitio: colores, logotipo y textos',
    'Everything is on one page of the portal: Storefront Design',
    'Todo está en una página del portal: Diseño del escaparate',
    [
        B(en='This is a new site. Let us give it the company\'s own logo, colors and photo.',
          es='Este es un sitio nuevo. Vamos a ponerle el logotipo, los colores y la foto de la empresa.',
          shot='st-01-plain', url=SITE, cam=WIDE, label_en='Before', label_es='Antes'),
        B(en='In the portal, open Company, then Storefront Design.',
          es='En el portal, abra Empresa y después Diseño del escaparate.',
          url='/design', label_en='Company · Storefront Design', label_es='Empresa · Diseño del escaparate',
          **at('sd-10-main', 'menu', zoom=1.7, click=2.2)),
        B(en='On the first tab you choose how the cars are listed: by models, by cars, or both, and then the visitor '
             'switches.',
          es='En la primera pestaña elige cómo se muestran los coches: por modelos, por coches, o ambos, y entonces el '
             'visitante cambia.',
          label_en='How to show your vehicles', label_es='Cómo mostrar sus vehículos', **at('sd-10-main', 'modes', zoom=1.3)),
        B(en='Open the Design tab. At the top are four colors. The primary color is for the buttons and the prices. The last '
             'one is the background of the page.',
          es='Abra la pestaña Diseño. Arriba hay cuatro colores. El primario es el de los botones y los precios. El último '
             'es el fondo de la página.',
          label_en='Four colors', label_es='Cuatro colores', **at('sd-11-design', 'colors', zoom=1.4)),
        B(en='Click a square to pick a color, or type its code. If a text would be hard to read on your background, the site '
             'makes it black or white by itself.',
          es='Pulse un cuadro para elegir el color, o escriba su código. Si un texto se leyera mal sobre su fondo, el sitio '
             'lo pone en negro o en blanco.',
          **at('sd-12-colors', 'colors', zoom=1.4)),
        B(en='Next, the pictures. Press Upload next to Logo, and choose the file.',
          es='Ahora, las imágenes. Pulse Subir junto a Logotipo y elija el archivo.',
          label_en='Logo', label_es='Logotipo', **at('sd-13-pictures', 'logo', zoom=1.5)),
        B(en='The banner is the big photo at the top of the main page. The background image is seen behind the other pages.',
          es='El banner es la foto grande de arriba en la página principal. La imagen de fondo se ve detrás de las demás '
             'páginas.',
          label_en='Banner and background', label_es='Banner y fondo', **at('sd-13-pictures', 'banner', 'background', zoom=1.3)),
        B(en='Lower down, fill in the contact e-mail, the phone and the address. Customers see them on the Contact page.',
          es='Más abajo, rellene el correo, el teléfono y la dirección de contacto. Los clientes los ven en la página '
             'Contacto.',
          label_en='Contact', label_es='Contacto', **at('sd-14-contact', 'contact', zoom=1.3)),
        B(en='The Content tab is the big heading on the main page and the short notes under it. About is the page about your '
             'company.',
          es='La pestaña Contenido es el título grande de la página principal y las notas breves de debajo. Acerca de es la '
             'página sobre su empresa.',
          shot='sd-15-content', cam=view(0.6, 0.36, 1.35), label_en='Your words', label_es='Sus textos'),
        B(en='Terms is for your rental rules.',
          es='Términos es para sus condiciones de alquiler.',
          label_en='Terms', label_es='Términos', shot='sd-17-terms', cam=view(0.6, 0.38, 1.35)),
        B(en='And in Languages you add the languages of the site. Write in one language: the rest is translated when you '
             'save.',
          es='Y en Idiomas añade los idiomas del sitio. Escriba en uno solo: el resto se traduce al guardar.',
          label_en='Languages', label_es='Idiomas', **at('sd-18-languages', 'add', zoom=1.5)),
        B(en='Before you save, press Preview. You see your own site with the new design, on a computer or on a phone. Visitors '
             'do not see it yet.',
          es='Antes de guardar, pulse Vista previa. Verá su propio sitio con el nuevo diseño, en un ordenador o en un '
             'teléfono. Los visitantes todavía no lo ven.',
          label_en='Preview', label_es='Vista previa', **at('sd-13-pictures', 'look', zoom=1.8, click=1.8)),
        B(en='The last step is Save. Until you press it, nothing changes on the site.',
          es='El último paso es Guardar. Hasta que lo pulse, nada cambia en el sitio.',
          label_en='Save', label_es='Guardar', **at('sd-13-pictures', 'save', zoom=1.8, click=1.2)),
        B(en='And here is the result.',
          es='Y este es el resultado.',
          shot='st-02-own', url=SITE, cam=WIDE, label_en='After', label_es='Después', hold=1.5),
        B(en='No time to choose colors? Take a ready-made template: that is the next episode.',
          es='¿No tiene tiempo de elegir colores? Use una plantilla ya hecha: es el próximo episodio.',
          url='/design', shot='sd-20-templates', cam=WIDE, label_en='Next: templates', label_es='Ahora, las plantillas'),
    ])


# =============================================================================== 71
EP71 = E(
    71, 'myezwheels-templates',
    'Design templates: a new look for your website in one minute',
    'Plantillas de diseño: un aspecto nuevo en un minuto',
    'Choose a city or a car, look at the preview, press Use and Save',
    'Elija una ciudad o un coche, mire la vista previa, pulse Usar y Guardar',
    [
        B(en='You do not have to choose colors yourself. In Storefront Design, open the Templates tab.',
          es='No hace falta que elija los colores usted mismo. En Diseño del escaparate, abra la pestaña Plantillas.',
          shot='sd-20-templates', url='/design', cam=WIDE, label_en='The Templates tab', label_es='La pestaña Plantillas'),
        B(en='A template is a photo with colors that go well with it. There are cities of the United States and Britain, '
             'Norway with its fjords, roads and cars.',
          es='Una plantilla es una foto con colores que combinan con ella. Hay ciudades de Estados Unidos y Gran Bretaña, '
             'Noruega con sus fiordos, carreteras y coches.',
          shot='sd-21-cities', cam=view(0.6, 0.55, 1.25), label_en='Cities, roads and cars',
          label_es='Ciudades, carreteras y coches'),
        B(en='With the buttons above, you see one country only. Here, Britain.',
          es='Con los botones de arriba ve un solo país. Aquí, Gran Bretaña.',
          label_en='By country', label_es='Por país', **at('sd-19-country', 'chips', zoom=1.4)),
        B(en='Under each one there are three buttons: Use, Preview and Edit.',
          es='Debajo de cada una hay tres botones: Usar, Vista previa y Editar.',
          label_en='Three buttons', label_es='Tres botones', **at('sd-22-choose', 'buttons', zoom=2.0)),
        B(en='Preview shows your own site, with your cars and your words, in this design. Visitors do not see it.',
          es='Vista previa muestra su propio sitio, con sus coches y sus textos, en este diseño. Los visitantes no lo ven.',
          shot='sd-29-preview', cam=WIDE, label_en='Preview', label_es='Vista previa', hold=1.0),
        B(en='Press Phone to see how it looks on a phone.',
          es='Pulse Teléfono para ver cómo queda en un teléfono.',
          label_en='On a phone', label_es='En un teléfono', **at('sd-31-phone', 'devices', zoom=1.35)),
        B(en='Do you like it? Press Use. If your current design is not among the templates, you are asked first: the colors, '
             'the banner and the background will be replaced.',
          es='¿Le gusta? Pulse Usar. Si su diseño actual no está entre las plantillas, primero se le pregunta: se '
             'reemplazarán los colores, el banner y el fondo.',
          label_en='Use', label_es='Usar', **at('sd-23-replace', 'dialog', zoom=1.5)),
        B(en='To keep the old design, press Cancel, and then Save current design as template.',
          es='Para conservar el diseño anterior, pulse Cancelar y después Guardar el diseño actual como plantilla.',
          label_en='Keep the old design', label_es='Conservar el diseño anterior', **at('sd-20-templates', 'keep', zoom=1.7)),
        B(en='The template is now marked Selected. Press Save. Only then does your site change.',
          es='La plantilla aparece ahora como Seleccionada. Pulse Guardar. Solo entonces cambia su sitio.',
          label_en='Save', label_es='Guardar', **at('sd-24-used', 'save', zoom=1.6, click=2.6)),
        B(en='The site is in the new colors. Your logo, your words, your contacts and your cars are the same as before.',
          es='El sitio tiene los colores nuevos. Su logotipo, sus textos, sus contactos y sus coches siguen igual.',
          shot='st-10-template', url=SITE, cam=WIDE, label_en='The new look', label_es='El nuevo aspecto', hold=1.0),
        B(en='This is the same site with the London template.',
          es='Este es el mismo sitio con la plantilla de Londres.',
          shot='st-11-template-2', cam=WIDE, label_en='London', label_es='Londres'),
        B(en='And with the Norwegian fjord.',
          es='Y con el fiordo noruego.',
          shot='st-12-template-3', cam=WIDE, label_en='Norwegian Fjord', label_es='Fiordo noruego'),
        B(en='You can change a template. Press Edit. The picture at the top shows every change at once.',
          es='Puede cambiar una plantilla. Pulse Editar. La imagen de arriba muestra cada cambio al momento.',
          url='/design', label_en='Edit a template', label_es='Editar una plantilla', **at('sd-25-edit', 'preview', zoom=1.4)),
        B(en='In Color scheme, take the colors of any other template. The photo stays. Here, Miami in the colors of San '
             'Francisco.',
          es='En Combinación de colores, tome los colores de cualquier otra plantilla. La foto se queda. Aquí, Miami con los '
             'colores de San Francisco.',
          label_en='Color scheme', label_es='Combinación de colores', **at('sd-26-scheme', 'schemes', zoom=1.5)),
        B(en='Give it your own name, and press Save as a new template. Save template would change this one instead, and only '
             'for you.',
          es='Póngale su propio nombre y pulse Guardar como plantilla nueva. Guardar plantilla cambiaría esta misma, y solo '
             'para usted.',
          label_en='Save as a new template', label_es='Guardar como plantilla nueva',
          **at('sd-27-save-as', 'copy', zoom=1.6, click=3.2)),
        B(en='Your template is at the end of the list, marked Mine. Only you see it. Press Use whenever you want this look.',
          es='Su plantilla está al final de la lista, con la marca Propia. Solo la ve usted. Pulse Usar cuando quiera este '
             'aspecto.',
          label_en='Your own template', label_es='Su propia plantilla', **at('sd-28-mine', 'mine', zoom=1.5)),
    ])


EPISODES = [EP67, EP68, EP69, EP70, EP71]
