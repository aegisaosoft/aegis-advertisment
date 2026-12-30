/*
 * Copyright (c) 2025-2026 Aegis AO Soft LLC and Alexander Orlov.
 * 34 Middletown Ave, Atlantic Highlands, NJ 07716
 *
 * THIS SOFTWARE IS THE CONFIDENTIAL AND PROPRIETARY INFORMATION OF
 * Aegis AO Soft LLC and Alexander Orlov.
 *
 * This code may be used, reproduced, modified, or distributed ONLY with the
 * prior written permission of Aegis AO Soft LLC / Alexander Orlov.
 *
 * Author: Alexander Orlov
 * Aegis AO Soft LLC
 */

/*
 * Screenshots for episodes 67-72 (My E-Z Wheels: the site, a renter's booking, the design, the templates, the designer).
 *
 * The real owner-web and myezwheels builds, with NO SERVER BEHIND THEM: every request is answered in this file, so no
 * sign-in is needed, no customer's data can appear and nothing can be saved. The stock car pictures (--cars) are copies of
 * the ones the storefront shows, from the public blob container model-pictures.
 *
 *   node capture-storefront.js --ow=<owner-web build> --mw=<myezwheels build> --photos=<wwwroot/design-templates>
 *        --catalog=<StorefrontDesignTemplateCatalog.cs> --i18n=<dir with i18n-<lang>.json> --cars=<dir>
 *        --locales=<owner-web src/locales> [--lang=en,es] [--only=sd-,st-]
 *
 * i18n-<lang>.json is the public answer of GET /api/storefront/i18n/<lang>.
 */

const fs = require('fs');
const path = require('path');
const puppeteer = require('C:/aegis-aa/node_modules/puppeteer-core');
const { sleep } = require('./capture-common');

const args = process.argv.slice(2);
const argVal = (name, dflt) => {
  const hit = args.find((a) => a.startsWith(`--${name}=`));
  return hit ? hit.slice(name.length + 3) : dflt;
};
const need = (name) => { const v = argVal(name); if (!v) throw new Error(`--${name}= is required`); return v; };
const OW = need('ow'); const MW = need('mw'); const PHOTOS = need('photos'); const I18N = need('i18n'); const CARS_DIR = need('cars');
const CATALOG = fs.readFileSync(need('catalog'), 'utf8');
const LANGS = argVal('lang', 'en,es').split(',').filter(Boolean);
const ONLY = argVal('only', '').split(',').filter(Boolean);
const SHOTS = path.join(__dirname, 'shots');
const CHROME = argVal('chrome', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe');

const PORTAL = 'https://owner.myeztoll.com';
const SITE = 'https://yourcompany.myezwheels.com';
const DESKTOP = { width: 1600, height: 1000, deviceScaleFactor: 2 };

// ------------------------------------------------------------------ made-up data

const OWNER_ID = '11111111-2222-4333-8444-000000000001';
const CAR_ID = '11111111-2222-4333-8444-555555555555';
const OWNER = {
  id: OWNER_ID, email: 'yourcompany@mail.myeztoll.com', firstName: 'Your', lastName: 'Company', companyName: 'Your Company',
  isAdmin: false, isOwner: true, isPartner: false, isMainAdmin: false, isShareholder: false,
};
const LOGO = `<svg xmlns="http://www.w3.org/2000/svg" width="240" height="96" viewBox="0 0 240 96"><rect width="240" height="96" rx="18" fill="#0F766E"/>
<path d="M34 60h70l-9-22H48z" fill="#fff"/><circle cx="50" cy="64" r="9" fill="#fff"/><circle cx="90" cy="64" r="9" fill="#fff"/>
<text x="122" y="64" font-family="Arial" font-size="44" font-weight="700" fill="#fff">YC</text></svg>`;
const LOGO_URL = `${PORTAL}/demo/logo.svg`;
const PHOTO_URL = `${PORTAL}/demo/airport.jpg`;
const BANNER_URL = `${PORTAL}/demo/our-photo.jpg`;

// The made-up company's own words in the other languages: langs/<lang>_ab.json, "demo". The site is in English for a
// language it does not have, and so are the words on it.
const SITE_LANG = { en: 'en', es: 'es', pt: 'pt', fr: 'fr', de: 'de', it: 'it', ru: 'ru', 'zh-Hans': 'zh-CN', 'zh-Hant': 'zh-TW' };
const siteLang = (lang) => SITE_LANG[lang] || 'en';
const DEMO = Object.fromEntries(LANGS.filter((l) => !['en', 'es'].includes(l))
  .map((l) => [l, JSON.parse(fs.readFileSync(path.join(__dirname, 'langs', `${l}_ab.json`), 'utf8')).demo]));
/** {en, es} plus the other languages from their demo texts, under the site's own language codes. */
const said = (texts, key) => {
  const out = { ...texts };
  Object.entries(DEMO).forEach(([l, d]) => {
    if (SITE_LANG[l]) out[SITE_LANG[l]] = d[key];
    // The designer looks for the owner's language by the portal's code; without it its panel is empty
    if (SITE_LANG[l] !== l) out[l] = SITE_LANG[l] ? d[key] : texts.en;
  });
  return out;
};
const DESCRIPTION = { en: 'Comfortable mid-size sedan', es: 'Sedán mediano y cómodo', ...Object.fromEntries(Object.entries(DEMO).map(([l, d]) => [l, d.carDescription])) };
const TEMPLATE_NAME = { en: 'Our summer', es: 'Nuestro verano', ...Object.fromEntries(Object.entries(DEMO).map(([l, d]) => [l, d.templateName])) };
const car = (n, brand, model, year, plate, category, daily, shown = true) => ({
  id: n === 1 ? CAR_ID : `11111111-2222-4333-8444-55555555555${n}`, ownerId: OWNER_ID, title: `${brand} ${model}`, brand, model, year,
  carBrand: brand, carModel: model, carPlateNumber: plate, plateNumber: plate, carPlateNumberState: 'NJ', color: 'Silver', interiorColor: 'Black',
  categoryName: category.en, categoryNameJson: JSON.stringify(category), categoryPosition: category.pos,
  published: shown, isPublished: shown, showInMyEzWheels: shown, tollAgencies: 1, tollAgenciesWithoutTransponder: 0, companyName: 'Your Company', rentalType: 2, pricingPeriod: 1, pricePerWeek: 0,
  priceDaily: daily, priceWeekly: daily * 6, priceMonthly: daily * 22, city: 'Newark', state: 'NJ', country: 'US', currency: 'USD',
  type: { id: '', name: 'CarSharing' }, carTypeName: 'CarSharing', carTypeId: '', axles: 2, mileage: 18250, vin: '4T1C11AK5RU123456',
  addressLine1: '', zipCode: '', priceSecurityDeposit: 200, minimumReservationDays: 1,
  description: DESCRIPTION.en,
});
const SEDAN = { ...said({ en: 'Sedan', es: 'Sedán' }, 'sedan'), pos: 1 };
const SUV = { ...said({ en: 'SUV', es: 'SUV' }, 'suv'), pos: 2 };
const SPORT = { ...said({ en: 'Sports', es: 'Deportivo' }, 'sports'), pos: 3 };
const CARS = [
  car(1, 'Toyota', 'Camry', 2025, 'ABC1234', SEDAN, 65), car(2, 'Honda', 'Accord', 2025, 'NJL8830', SEDAN, 68),
  car(3, 'Hyundai', 'Sonata', 2024, 'NJP5521', SEDAN, 59), car(4, 'Toyota', 'RAV4', 2025, 'NJR7702', SUV, 79),
  car(5, 'Chevrolet', 'Tahoe', 2024, 'NJT3316', SUV, 129), car(6, 'Ford', 'Mustang', 2024, 'NJM9041', SPORT, 115),
];

/** The three globes: four cars on the site, one switched on but not published, one off and without a price. */
const SHOWN = CARS.map((c, i) => (i < 4 ? c : i === 4 ? { ...c, published: false, isPublished: false }
  : { ...c, published: false, isPublished: false, showInMyEzWheels: false, priceDaily: 0, priceWeekly: 0, priceMonthly: 0 }));

/** The ready-made templates, read out of the API's own catalogue. */
const TEMPLATES = [...CATALOG.matchAll(/T\("([^"]+)", "([^"]+)", "(#\w{6})", "(#\w{6})", "(#\w{6})", "(#\w{6})"(?:, "([A-Z]{2})")?(, photo: false)?\)/g)]
  .map(([, key, name, primaryColor, secondaryColor, accentColor, backgroundColor, country, plain]) => ({
    key, name, country: country || null, builtIn: true, edited: false, primaryColor, secondaryColor, accentColor, backgroundColor,
    bannerImageUrl: plain ? null : `/api/design-templates/${key}.jpg`, backgroundImageUrl: null,
  }));
if (TEMPLATES.length < 10) throw new Error('the template catalogue could not be read');
const template = (key) => { const x = TEMPLATES.find((y) => y.key === key); if (!x) throw new Error(`no template ${key}`); return x; };
const colorsOf = ({ primaryColor, secondaryColor, accentColor, backgroundColor, bannerImageUrl }) =>
  ({ primaryColor, secondaryColor, accentColor, backgroundColor, bannerImageUrl, backgroundImageUrl: null });

const both = (en, es) => JSON.stringify({ en, es });
const TERMS = both(
  '<h3>Rental terms</h3><ul><li>The driver is at least 21 years old and has a valid licence.</li><li>The car comes back with the same amount of fuel.</li><li>No smoking in the car.</li></ul>',
  '<h3>Condiciones de alquiler</h3><ul><li>El conductor tiene al menos 21 años y un permiso válido.</li><li>El coche se devuelve con el mismo combustible.</li><li>No se fuma en el coche.</li></ul>',
);
const note = (key, en, es, ten, tes) => ({ title: said({ en, es }, key), text: said({ en: ten, es: tes }, `${key}t`), caption: { en: '', es: '' }, symbolForeColor: '' });
const CONTENT = JSON.stringify([{
  title: said({ en: 'Your car in Newark', es: 'Su coche en Newark' }, 'heroTitle'),
  description: said({ en: 'Book online in minutes', es: 'Reserve en línea en minutos' }, 'heroText'),
  notes: [note('n1', 'Free delivery', 'Entrega gratis', 'To the airport and to your hotel', 'Al aeropuerto y a su hotel'),
    note('n2', 'New cars', 'Coches nuevos', 'Every car is 2024 or newer', 'Todos son de 2024 o posteriores'),
    note('n3', 'We answer', 'Le atendemos', 'By phone, every day', 'Por teléfono, todos los días')],
}]);
// What is made in the visual designer (ep. 72). Its texts are in "demo" of langs/<lang>_ab.json too.
const NEW_TITLE = { en: 'Rent a car in Newark today', es: 'Alquile un coche en Newark hoy', ...Object.fromEntries(Object.entries(DEMO).map(([l, d]) => [l, d.newTitle || 'Rent a car in Newark today'])) };
const sectionOf = (key, en, es, den, des, notes) => ({ backColor: '#0B2B2A', foreColor: '#FFFFFF', notesLayout: 'horizontal', alignment: 'center',
  title: said({ en, es }, key), description: said({ en: den, es: des }, `${key}t`), notes });
const card = (...texts) => ({ ...note(...texts), backColor: '#14403E' });
const MADE = [
  sectionOf('s1', 'Good to know', 'Conviene saberlo', 'Everything for your trip', 'Todo para su viaje', [
    card('s1a', 'Airport pickup', 'Recogida en el aeropuerto', 'We meet you at the terminal', 'Le esperamos en la terminal'),
    card('s1b', 'Child seat', 'Silla infantil', 'Tell us the age of the child', 'Díganos la edad del niño'),
    card('s1c', 'Second driver', 'Segundo conductor', 'Add one when you book', 'Añádalo al reservar')]),
  sectionOf('s2', 'Questions?', '¿Preguntas?', 'Call us, we are glad to help', 'Llámenos, le ayudaremos con gusto', []),
];
const EMPTY_SECTION = { backColor: '#ffffff', foreColor: '#000000', notesLayout: 'vertical', alignment: 'left', title: {}, description: {}, notes: [] };
const designed = (...sections) => {
  const [top] = JSON.parse(CONTENT);
  top.title = Object.fromEntries(Object.entries(NEW_TITLE).flatMap(([l, t]) => [[SITE_LANG[l] || l, t], [l, t]]));
  top.notes[0].picture = { url: PHOTO_URL };
  return { ...OWN, contentJson: JSON.stringify([top, ...sections]) };
};
const ABOUT = JSON.stringify([{
  title: said({ en: 'A family company', es: 'Una empresa familiar' }, 'aboutTitle'),
  description: said({ en: 'We rent cars in Newark and look after every one of them ourselves.', es: 'Alquilamos coches en Newark y cuidamos de cada uno personalmente.' }, 'aboutText'), notes: [],
}]);
const SITE_BASE = {
  ownerId: OWNER_ID, subdomain: 'yourcompany', displayName: 'Your Company', isActive: true, vehicleDisplayMode: 'both', translatedLanguages: ['en', 'es', ...Object.keys(DEMO).filter((l) => SITE_LANG[l]).map((l) => SITE_LANG[l])],
  termsJson: TERMS, terms: JSON.parse(TERMS).en, contactEmail: 'yourcompany@mail.myeztoll.com', contactPhone: '+1 201 555 0123',
  contactAddress: '100 Main Street, Newark, NJ 07102', contactAddressJson: both('100 Main Street, Newark, NJ 07102', '100 Main Street, Newark, NJ 07102'),
};
const PLAIN = { ...SITE_BASE, primaryColor: '#FFD400', secondaryColor: '#FFC107', accentColor: '#FFD400', backgroundColor: '#000000' };
const OWN_COLORS = { primaryColor: '#14B8A6', secondaryColor: '#99F6E4', accentColor: '#14B8A6', backgroundColor: '#06201F' };
const OWN = { ...SITE_BASE, ...OWN_COLORS, logoUrl: LOGO_URL, bannerImageUrl: BANNER_URL, contentJson: CONTENT, sectionsJson: ABOUT };
/** The site after a template is used: the template's colours and photo, everything else as it was. */
const styled = (key) => ({ ...OWN, ...colorsOf(template(key)) });

const EXTRAS = {
  seat: { en: 'Child seat', es: 'Silla infantil', pt: 'Cadeirinha infantil', fr: 'Siège enfant', de: 'Kindersitz', it: 'Seggiolino per bambini', ru: 'Детское кресло', 'zh-CN': '儿童座椅', 'zh-TW': '兒童座椅' },
  airport: { en: 'Airport delivery', es: 'Entrega en el aeropuerto', pt: 'Entrega no aeroporto', fr: 'Livraison à l’aéroport', de: 'Lieferung zum Flughafen', it: 'Consegna in aeroporto', ru: 'Доставка в аэропорт', 'zh-CN': '机场送车', 'zh-TW': '機場送車' },
};
const BOOKING_INFO = {
  found: true, carId: CAR_ID, ownerId: OWNER_ID, price: 65, securityDeposit: 200, pricingPeriod: 1, priceDaily: 65, priceWeekly: 390, priceMonthly: 1430,
  minimumReservationDays: 1, usesBookingPlugin: false, requiresAgreement: true, canChooseCard: true, currency: 'USD', timeZone: 'America/New_York',
  services: [
    { additionalServiceId: 's1', name: 'Child seat', nameJson: JSON.stringify(EXTRAS.seat), price: 8, pricingType: 'per_day', isMandatory: false },
    { additionalServiceId: 's2', name: 'Airport delivery', nameJson: JSON.stringify(EXTRAS.airport), price: 25, pricingType: 'one_time', isMandatory: false },
  ],
};
const RENTER = { id: 'demo-renter', email: 'riley.morgan@example.com', firstName: 'Riley', lastName: 'Morgan', token: 'demo' };
const renterBooking = (id, c, from, to, status, total) => ({
  bookingId: id, carId: c.id, carTitle: c.title, carBrand: c.brand, carModel: c.model, carMake: c.brand, brand: c.brand, model: c.model, year: c.year, carYear: c.year,
  dateFrom: `${from}T15:00:00Z`, dateTo: `${to}T15:00:00Z`, status, total, totalPrice: total, price: total, totalAmount: total, rentalTotal: total, currency: 'USD', timeZone: 'America/New_York',
  companyName: 'Your Company', ownerName: 'Your Company',
});
const RENTER_BOOKINGS = [renterBooking('BK-60125', CARS[0], '2027-01-11', '2027-01-15', 6, 260), renterBooking('BK-59020', CARS[3], '2026-11-06', '2026-11-09', 7, 237)];

// ------------------------------------------------------------------ answers

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.json': 'application/json', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.ico': 'image/x-icon', '.webp': 'image/webp' };
const unknown = new Set();

function api(p, m, s, lang, body) {
  const ok = (result) => ({ result, reason: 0 });
  // ---- storefront
  const bundle = /^\/storefront\/i18n\/([\w-]+)$/.exec(p);
  if (bundle) {
    if (bundle[1] === 'manifest') return ok([['en', 'English', 'English', '🇺🇸'], ['es', 'Spanish', 'Español', '🇪🇸'], ['pt', 'Portuguese', 'Português', '🇵🇹'],
      ['fr', 'French', 'Français', '🇫🇷'], ['de', 'German', 'Deutsch', '🇩🇪'], ['it', 'Italian', 'Italiano', '🇮🇹'], ['ru', 'Russian', 'Русский', '🇷🇺'],
      ['zh-TW', 'Chinese (Traditional)', '繁體中文', '🇹🇼'], ['zh-CN', 'Chinese (Simplified)', '简体中文', '🇨🇳']].map(([code, englishName, nativeName, flag]) => ({ code, englishName, nativeName, flag, version: 23 })));
    return JSON.parse(fs.readFileSync(path.join(I18N, `i18n-${bundle[1]}.json`), 'utf8'));
  }
  if (p === '/storefront/tenant') return ok(s.site || OWN);
  if (p === '/storefront/search') return ok(s.empty ? [] : CARS);
  if (p === '/storefront/places') return ok([{ city: 'Newark', state: 'NJ', country: 'US' }]);
  if (p === '/storefront/partners' || p === '/storefront/contact-locations' || p === '/storefront/locations') return ok([]);
  if (p.startsWith('/storefront/car/')) return ok([{ ...(CARS.find((c) => p.endsWith(c.id)) || CARS[0]), description: DESCRIPTION[SITE_LANG[lang] ? lang : 'en'] }]);
  if (p.startsWith('/storefront/booking-info/')) return ok(BOOKING_INFO);
  if (p === '/storefront/availability-calendar') return ok({ busyDays: ['2027-01-05', '2027-01-06', '2027-01-07', '2027-01-20', '2027-01-21'] });
  if (p === '/storefront/availability') return ok({ available: true });
  if (p === '/storefront/renter-insurance/waiting') return ok([]);
  if (p === '/Booking/get-renter-bookings') return ok({ bookings: RENTER_BOOKINGS });
  // ---- portal: the design
  if (p === '/owner-site/company-domain') return { companyName: 'Your Company', domain: 'yourcompany', baseDomain: 'myezwheels.com',
    fullDomain: s.noDomain ? null : 'yourcompany.myezwheels.com', status: s.noDomain ? null : 'Active', canEdit: !!s.noDomain };
  if (p === '/owner-site/company-domain/progress') return { step: 'ssl' };
  if (p === '/owner-site/company-domain/create') return null; // never answered: the progress list stays on screen
  if (p === '/owner-site/design-templates') return ok([...TEMPLATES, ...(s.mine || [])]);
  if (p === '/owner-site') return ok(m === 'PUT' ? body : (s.design || PLAIN));
  if (p === '/owner-site/translate' || p === '/owner-site/translate/status') return ok({ running: false, total: 4, done: 4, percent: 100 });
  // ---- portal: the cars
  if (/^\/Cars\/AllCarList\/page/i.test(p)) return ok({ items: s.cars || CARS, totalCount: 6, page: 1, pageSize: 10, availableTypes: [] });
  if (/^\/Cars\/AllCarList/i.test(p)) return ok(CARS);
  if (p.toLowerCase() === `/cars/${CAR_ID}`) return ok({ ...CARS[0], carBrand: 'TOYOTA', description: DESCRIPTION[lang], ...(s.car || {}) });
  if (/get-owner-bookings-paged/i.test(p)) return ok({ items: [{
    bookingId: 'BK-60125', carId: CAR_ID, renterId: RENTER.id, renterFirstName: 'Riley', renterLastName: 'Morgan', renterPhoneNumber: '+12015550142',
    renterEmail: RENTER.email, dateFrom: '2027-01-11T15:00:00Z', dateTo: '2027-01-15T15:00:00Z', status: 6, isApproved: true, rentalType: 0,
    carTitle: 'Toyota Camry', carBrand: 'Toyota', carModel: 'Camry', carYear: 2025, carPlateNumber: 'ABC1234', carPlateNumberState: 'NJ', approvalFlags: 63,
    tollAmount: 0, registrationFee: 0, paymentStatusCode: 'none', origin: 'own', originName: 'Our booking' }], totalCount: 1, page: 1, pageSize: 10 });
  if (p === '/OwnerTollBalance/stripe-status') return ok({ isConnected: true, onboardingComplete: true, chargesEnabled: true, payoutsEnabled: true, requirements: { pastDue: [] } });
  if (/^\/OwnerSettings\//.test(p)) return ok({});
  if (p === '/owner-stripe-account' || p === '/partner-api/my-access' || p === '/email-relay/alias') return {};
  if (p === '/additional-services/owner-currency') return { currency: 'USD', country: 'US' };
  // These answer with a bare list, no envelope around it.
  if (/^\/owners\/|^\/partner-api\/integrations|car-catalog\/regions$/.test(p)) return [];
  unknown.add(`${m} ${p}`);
  return ok([]);
}

const PORTAL_ENV = 'window.__ENV__={"SANDBOX":false};';
function onRequest(state) {
  return async (req) => {
    const url = new URL(req.url()); const m = req.method();
    const send = (status, contentType, body) => req.respond({ status, contentType, body, headers: { 'access-control-allow-origin': '*' } }).catch(() => {});
    const file = (f) => (fs.existsSync(f) && fs.statSync(f).isFile() ? send(200, MIME[path.extname(f)] || 'application/octet-stream', fs.readFileSync(f)) : null);
    if (url.protocol === 'data:' || url.protocol === 'blob:') return req.continue().catch(() => {});
    if (url.hostname === 'aegisagblob.blob.core.windows.net' && url.pathname.startsWith('/model-pictures/')) return file(path.join(CARS_DIR, path.basename(decodeURIComponent(url.pathname)))) || send(404, 'text/plain', '');
    if (url.origin !== PORTAL && url.origin !== SITE) return req.abort('blockedbyclient').catch(() => {});
    if (url.pathname === '/demo/logo.svg') return send(200, 'image/svg+xml', LOGO);
    if (url.pathname === '/demo/our-photo.jpg') return file(path.join(PHOTOS, 'coast-road.jpg'));
    if (url.pathname === '/demo/airport.jpg') return file(path.join(PHOTOS, 'miami.jpg'));
    const photo = /^\/api\/design-templates\/([\w-]+\.jpg)$/.exec(url.pathname);
    if (photo) return file(path.join(PHOTOS, photo[1])) || send(404, 'text/plain', '');
    if (url.pathname.startsWith('/api/')) {
      let body = null; try { body = JSON.parse(req.postData() || 'null'); } catch (e) { /* a form */ }
      if (process.env.TRACE) console.log(m, url.pathname);
      const answer = api(url.pathname.slice(4).replace(/\/$/, ''), m, state.screen, state.lang, body);
      return answer === null ? undefined : send(200, 'application/json', JSON.stringify(answer));
    }
    const root = url.origin === PORTAL ? OW : MW;
    if (/env(-config)?\.js$/.test(url.pathname)) return send(200, 'text/javascript', PORTAL_ENV);
    const hit = url.pathname !== '/' && file(path.join(root, decodeURIComponent(url.pathname)));
    if (hit) return hit;
    const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8').replace('<head>', `<head><script>${PORTAL_ENV}</script>`);
    return send(200, 'text/html', html);
  };
}

// ------------------------------------------------------------------ in the page

const b64 = (o) => Buffer.from(JSON.stringify(o)).toString('base64url');
const TOKEN = `${b64({ alg: 'none' })}.${b64({ sub: OWNER_ID, exp: 1893456000 })}.demo`;

const SEED = function (portal, lang, site, user, token, renter) {
  localStorage.setItem('mezw_lang', site); // the preview opens the site inside the portal
  if (portal) {
    localStorage.setItem('aegis-language', lang);
    localStorage.setItem('layout-header-pinned', 'true');
    localStorage.setItem('aegis-auth-storage', JSON.stringify({ state: { ...user, user, token, isAuthenticated: true }, version: 0 }));
  } else {
    ['authToken', 'authUser'].forEach((k) => localStorage.removeItem(k));
    if (renter) { localStorage.setItem('authToken', 'demo'); localStorage.setItem('authUser', JSON.stringify(renter)); }
  }
};

/** Where an element of the site is in the window: puppeteer's own boundingBox does not know that the frame is shrunk. */
const insideBox = async (page, css) => {
  const f = await page.evaluate(() => { const e = document.querySelector('[data-testid="visual-designer"] iframe'); const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, k: r.width / e.offsetWidth }; });
  const b = await siteFrame(page).evaluate((c) => { const e = document.querySelector(c); const r = e && e.getBoundingClientRect(); return r && { x: r.left, y: r.top, width: r.width, height: r.height }; }, css);
  return b && { x: f.x + b.x * f.k, y: f.y + b.y * f.k, width: b.width * f.k, height: b.height * f.k };
};

/** Elements of the site inside the designer, in the fractions of the whole window: [key, css]. */
const measureInside = async (page, want) => {
  const out = {};
  for (const [key, css] of want) {
    const b = await insideBox(page, css);
    if (b) out[key] = [b.x / DESKTOP.width, b.y / DESKTOP.height, b.width / DESKTOP.width, b.height / DESKTOP.height].map((v) => Math.round(v * 10000) / 10000);
  }
  return out;
};

const MEASURE = function (want) {
  const W = window.innerWidth; const H = window.innerHeight;
  const vis = (el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < H && getComputedStyle(el).visibility !== 'hidden'; };
  const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
  const out = {};
  want.forEach(([key, what, kind, up]) => {
    let els;
    if (kind === 'css') els = Array.from(document.querySelectorAll(what)).filter(vis);
    else {
      const sel = { btn: 'button, a', label: 'label' }[kind] || 'h1,h2,h3,h4,p,span,label,div,button,a';
      els = Array.from(document.querySelectorAll(sel)).filter(vis).filter((n) => norm(n.textContent).startsWith(norm(what)))
        .sort((a, b) => (a.textContent || '').length - (b.textContent || '').length).slice(0, 1);
    }
    for (let i = 0; i < (up || 0); i += 1) els = els.map((e) => e.parentElement);
    if (!els.length) return;
    const rs = els.map((e) => e.getBoundingClientRect());
    const x0 = Math.max(0, Math.min(...rs.map((q) => q.left))); const y0 = Math.max(0, Math.min(...rs.map((q) => q.top)));
    const x1 = Math.min(W, Math.max(...rs.map((q) => q.right))); const y1 = Math.min(H, Math.max(...rs.map((q) => q.bottom)));
    out[key] = [x0 / W, y0 / H, (x1 - x0) / W, (y1 - y0) / H].map((v) => Math.round(v * 10000) / 10000);
  });
  return out;
};

// ------------------------------------------------------------------ steps

const press = (label) => async (page) => {
  const ok = await page.evaluate((l) => {
    const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
    const b = Array.from(document.querySelectorAll('button, a')).filter((x) => x.getClientRects().length).find((x) => norm(x.textContent) === norm(l));
    if (b) b.click();
    return !!b;
  }, label);
  if (!ok) throw new Error(`no button "${label}"`);
  await sleep(900);
};
/** A group of the portal's menu, by its title. */
const group = (title) => async (page) => {
  const ok = await page.evaluate((t) => {
    const b = Array.from(document.querySelectorAll('.sidebar-nav *')).filter((x) => (x.textContent || '').trim().toLowerCase() === t.toLowerCase()).pop();
    if (b) b.click();
    return !!b;
  }, title);
  if (!ok) throw new Error(`no menu group "${title}"`);
  await sleep(700);
};
// ---- in the visual designer: the site is in a frame
const siteFrame = (page) => { const f = page.frames().find((x) => x.url().startsWith(SITE)); if (!f) throw new Error('the site did not open'); return f; };
const part = (p) => `[data-design="${p}"]`;
/** Click an element of the site; then the mouse leaves, so that nothing else is outlined. */
const pick = (css) => async (page) => {
  await siteFrame(page).waitForSelector(css, { timeout: 15000 });
  const b = await insideBox(page, css);
  await page.mouse.click(b.x + b.width / 2, b.y + b.height / 2); await sleep(500); await page.mouse.move(700, 4); await sleep(500);
};
const retype = (css, text) => async (page) => {
  await pick(css)(page);
  await page.keyboard.down('Control'); await page.keyboard.press('KeyA'); await page.keyboard.up('Control');
  await page.keyboard.type(text); await sleep(500);
};
const type = (css, text) => async (page) => { await page.click(css, { clickCount: 3 }); await page.type(css, text); await sleep(300); };
/** Bring an element to `at` of the window's height (0 = top). */
const show = (css, at = 0.12) => async (page) => {
  const ok = await page.evaluate((c, k) => {
    const el = document.querySelector(c); if (!el) return false;
    let box = el.parentElement;
    while (box && !(box.scrollHeight > box.clientHeight + 4 && /auto|scroll/.test(getComputedStyle(box).overflowY))) box = box.parentElement;
    const by = el.getBoundingClientRect().top - window.innerHeight * k;
    if (box && box !== document.body && box !== document.documentElement) box.scrollTop += by; else window.scrollBy({ top: by, behavior: 'instant' });
    return true;
  }, css, at);
  if (!ok) throw new Error(`nothing at ${css}`);
  await sleep(500);
};

function screens(L, S) {
  const tab = (k, f) => press(L(`design.tabs.${k}`, f));
  const tabs = [['tab', '[role="tablist"], nav[aria-label="Tabs"]', 'css']];
  const save = ['save', L('design.save', 'Save'), 'btn'];
  const own = { design: OWN };
  const at = (key) => `[data-testid="template-${key}"]`;
  const used = L('design.templates.use', 'Use');
  const use = (key) => async (page) => {
    await page.evaluate((c, label) => Array.from(document.querySelectorAll(`${c} button`)).find((b) => b.textContent.trim() === label).click(), at(key), used);
    await sleep(700);
  };
  const edit = (key) => async (page) => {
    await page.evaluate((c, label) => Array.from(document.querySelectorAll(`${c} button`)).find((b) => b.textContent.trim() === label).click(), at(key), L('common.edit', 'Edit'));
    await sleep(900);
  };
  const company = group(L('nav.sections.company', 'Company'));
  const menu = (href) => ['menu', `.sidebar-nav a[href="${href}"]`, 'css'];
  const onCard = (key, label) => async (page) => {
    await page.evaluate((c, l) => Array.from(document.querySelectorAll(`${c} button`)).find((b) => b.textContent.trim() === l).click(), at(key), label);
    await page.waitForFunction(() => !document.querySelector('.h-\\[72vh\\] .absolute.inset-0'), { timeout: 15000 });
    await sleep(2000);
  };
  const look = L('design.preview.title', 'Preview');
  const openDesigner = async (page) => {
    await press(L('design.visual.home', 'Home'))(page);
    await page.waitForFunction(() => document.querySelector('[data-testid="visual-designer"] iframe') && !document.querySelector('[data-testid="visual-designer"] .absolute.inset-0'), { timeout: 20000 });
    await siteFrame(page).waitForSelector('[data-design="contentJson/0"]', { timeout: 15000 });
    await sleep(2500); // the site starts in English and then takes its language
  };
  const inDesigner = (css) => `[data-testid="visual-designer"] ${css}`;
  const pageTab = (n) => `nav[aria-label="Tabs"] button:nth-child(${n})`;
  const frameParts = [['panel', inDesigner('aside'), 'css'], ['others', `${pageTab(5)}, ${pageTab(6)}`, 'css'], ['devices', inDesigner('header > [role="group"]'), 'css'],
    ['full', inDesigner('header button:has(svg[class*="maximize"])'), 'css'],
    ['undo', `button[aria-label="${L('design.visual.undo', 'Undo')}"], button[aria-label="${L('design.visual.redo', 'Redo')}"]`, 'css'], save];
  const row = (n) => `tbody tr:nth-child(${n}) button:has(svg.lucide-globe)`;
  const globes = [['green', row(1), 'css'], ['amber', row(5), 'css'], ['grey', row(6), 'css'], ['column', 'tbody button:has(svg.lucide-globe)', 'css']];
  const book = ['book', S('card.book', 'Book'), 'btn'];
  return [
    // ---- the portal (sd-)
    { name: 'sd-01-domain', path: '/settings', noDomain: true, steps: [company], measure: [menu('/settings'), ['card', 'div:has(> div input[maxlength="63"]):has(h3):not(:has(input[type="number"]))', 'css'], ['domain', 'input[maxlength="63"]', 'css', 1], ['create', L('companyDomain.createDomain', 'Create domain'), 'btn']] },
    { name: 'sd-02-creating', path: '/settings', noDomain: true, steps: [press(L('companyDomain.createDomain', 'Create domain')), (p) => sleep(2600)], measure: [['steps', '.border-blue-100.bg-blue-50', 'css']] },
    { name: 'sd-03-active', path: '/settings', measure: [['link', 'a[href^="https://yourcompany."]', 'css'], ['status', L('companyDomain.statusActive', 'Active'), '']] },
    { name: 'sd-04-car', path: `/all-vehicles/${CAR_ID}`, car: { published: true, showInMyEzWheels: true }, measure: [['publish', L('carForm.publishListing', 'Publish listing'), 'label'], ['show', L('carForm.showInMyEzWheels', 'Show on My E-Z Wheels'), 'label'], ['pricing', L('carForm.tabPricing', 'Pricing'), 'btn'], ['photos', L('carPhotos.tab', 'Photos'), 'btn']] },
    { name: 'sd-05-price', path: `/all-vehicles/${CAR_ID}`, steps: [press(L('carForm.tabPricing', 'Pricing'))], measure: [['prices', 'input[type="number"]', 'css']] },
    { name: 'sd-06-list', path: '/all-vehicles', cars: SHOWN, measure: globes },
    { name: 'sd-07-ask-price', path: '/all-vehicles', cars: SHOWN, steps: [async (p) => { await p.evaluate(() => document.querySelectorAll('svg.lucide-globe')[5].closest('button').click()); await sleep(900); }],
      measure: [['dialog', '[role="dialog"], [role="alertdialog"], .fixed input', 'css']] },
    { name: 'sd-08-hidden', path: '/all-vehicles', cars: SHOWN.map((c, i) => (i ? c : { ...c, showInMyEzWheels: false })), measure: globes },
    { name: 'sd-09-menu', path: '/all-vehicles', cars: SHOWN, steps: [async (p) => { await p.evaluate(() => { const row = document.querySelector('tbody tr'); const q = row.getBoundingClientRect();
      row.dispatchEvent(new MouseEvent('contextmenu', { bubbles: true, cancelable: true, clientX: q.left + 420, clientY: q.top + 20 })); }); await sleep(900); }],
      measure: [['item', L('carSharing.myEzWheelsHide', 'Hide from My E-Z Wheels'), '']] },
    { name: 'sd-10-main', path: '/design', ...own, steps: [company], measure: [menu('/design'), ...tabs, ['modes', 'label:has(input[name="vehicleDisplayMode"])', 'css'], save] },
    { name: 'sd-11-design', path: '/design', steps: [tab('design', 'Design')], measure: [...tabs, ['colors', 'input[type="color"]', 'css', 2], save] },
    { name: 'sd-12-colors', path: '/design', design: { ...PLAIN, ...OWN_COLORS }, steps: [tab('design', 'Design')], measure: [['colors', 'input[type="color"]', 'css', 2], ['back', L('design.backgroundColor', 'Page background color'), 'label', 1]] },
    { name: 'sd-13-pictures', path: '/design', ...own, steps: [tab('design', 'Design')], measure: [['colors', 'input[type="color"]', 'css', 2], ['logo', L('design.logo', 'Logo'), 'label', 1], ['banner', L('design.banner', 'Banner Image'), 'label', 1], ['background', L('design.background', 'Background Image'), 'label', 1], ['look', L('design.preview.title', 'Preview'), 'btn'], save] },
    { name: 'sd-14-contact', path: '/design', ...own, steps: [tab('design', 'Design'), show('input[type="tel"]', 0.55)], measure: [['tag', L('design.tagLine', 'Tag line'), 'label', 1], ['contact', L('design.contact', 'Contact'), '', 1]] },
    { name: 'sd-15-content', path: '/design', ...own, steps: [tab('content', 'Content')], measure: [...tabs] },
    { name: 'sd-16-about', path: '/design', ...own, steps: [tab('about', 'About')], measure: [...tabs] },
    { name: 'sd-17-terms', path: '/design', ...own, steps: [tab('terms', 'Terms')], measure: [...tabs, ['editor', '[contenteditable="true"]', 'css']] },
    { name: 'sd-18-languages', path: '/design', ...own, steps: [tab('languages', 'Languages')], measure: [...tabs, ['add', L('design.languages.add', 'Add language'), 'btn']] },
    { name: 'sd-20-templates', path: '/design', ...own, steps: [tab('templates', 'Templates')], measure: [...tabs, ['keep', L('design.templates.saveCurrent', 'Save current design as template'), 'btn'], ['new', L('design.templates.new', 'New template'), 'btn'], ['first', at('new-york'), 'css'], ['grid', '[data-testid^="template-"]', 'css']] },
    { name: 'sd-19-country', path: '/design', ...own, steps: [tab('templates', 'Templates'), async (p) => {
      // Classic Yellow has no country, Britain starts with London: the chip that leaves London in the list is Britain's.
      const chips = await p.$$eval('button.rounded-full[aria-pressed]', (b) => b.length);
      for (let i = 1; i < chips; i += 1) {
        await p.evaluate((k) => document.querySelectorAll('button.rounded-full[aria-pressed]')[k].click(), i);
        await sleep(400);
        if (await p.$(at('london'))) return;
      }
      throw new Error('no country filter');
    }], measure: [['chips', 'button.rounded-full[aria-pressed]', 'css'], ['grid', '[data-testid^="template-"]', 'css']] },
    { name: 'sd-21-cities', path: '/design', ...own, steps: [tab('templates', 'Templates'), show(at('seattle'), 0.1)], measure: [['grid', '[data-testid^="template-"]', 'css']] },
    { name: 'sd-22-choose', path: '/design', ...own, steps: [tab('templates', 'Templates'), show(at('miami'), 0.4)], measure: [['miami', at('miami'), 'css'], ['use', `${at('miami')} button`, 'css'], ['buttons', `${at('miami')} .flex-wrap`, 'css']] },
    { name: 'sd-23-replace', path: '/design', ...own, steps: [tab('templates', 'Templates'), use('miami')], measure: [['dialog', '[role="dialog"] > div, [role="alertdialog"]', 'css']] },
    { name: 'sd-24-used', path: '/design', design: styled('miami'), steps: [tab('templates', 'Templates')], measure: [['miami', at('miami'), 'css'], save] },
    { name: 'sd-25-edit', path: '/design', ...own, steps: [tab('templates', 'Templates'), edit('miami')], measure: [['preview', '.h-56', 'css', 1], ['name', '#design-template-name', 'css', 1], ['schemes', L('design.templates.scheme', 'Color scheme'), '', 1]] },
    { name: 'sd-26-scheme', path: '/design', ...own, steps: [tab('templates', 'Templates'), edit('miami'),
      async (p) => { await p.evaluate(() => { const b = Array.from(document.querySelectorAll('button[aria-pressed]')).find((x) => /San Francisco/.test(x.textContent)); b.click(); b.scrollIntoView({ block: 'nearest' }); }); await sleep(500); },
      type('#design-template-name', TEMPLATE_NAME[L.lang])], measure: [['preview', '.h-56', 'css', 1], ['name', '#design-template-name', 'css', 1], ['schemes', L('design.templates.scheme', 'Color scheme'), '', 1]] },
    { name: 'sd-27-save-as', path: '/design', ...own, steps: [tab('templates', 'Templates'), edit('miami'), type('#design-template-name', TEMPLATE_NAME[L.lang]),
      async (p) => { await p.evaluate((l) => { Array.from(document.querySelectorAll('button')).find((x) => x.textContent.trim() === l).scrollIntoView({ block: 'end' }); }, L('design.templates.save', 'Save template')); await sleep(500); }],
      measure: [['copy', L('design.templates.saveCopy', 'Save as a new template'), 'btn'], ['store', L('design.templates.save', 'Save template'), 'btn']] },
    { name: 'sd-28-mine', path: '/design', ...own, mine: [{ ...template('miami'), ...colorsOf({ ...template('san-francisco'), bannerImageUrl: template('miami').bannerImageUrl }), key: 'mine-1', name: TEMPLATE_NAME[L.lang], builtIn: false }],
      steps: [tab('templates', 'Templates'), show(at('mine-1'), 0.45)], measure: [['mine', at('mine-1'), 'css']] },
    { name: 'sd-29-preview', path: '/design', ...own, steps: [tab('templates', 'Templates'), onCard('miami', look)], measure: [['frame', 'iframe', 'css'], ['devices', '[role="group"].bg-gray-100', 'css'], ['note', L('design.preview.note', 'Your site with this design.'), '']] },
    { name: 'sd-31-phone', path: '/design', ...own, steps: [tab('templates', 'Templates'), onCard('miami', look), press(L('design.preview.phone', 'Phone')), () => sleep(1500)], measure: [['frame', 'iframe', 'css'], ['devices', '[role="group"].bg-gray-100', 'css']] },
    // ---- the visual designer (ep. 72)
    { name: 'sd-40-open', path: '/design', ...own, steps: [company], measure: [menu('/design'), ['home', pageTab(4), 'css']] },
    { name: 'sd-41-designer', path: '/design', ...own, steps: [openDesigner], measure: [...frameParts] },
    { name: 'sd-42-title', path: '/design', ...own, steps: [openDesigner, retype(part('contentJson/0/title'), NEW_TITLE[L.lang])], measure: [...frameParts], inside: [['title', part('contentJson/0/title')]] },
    { name: 'sd-43-note', path: '/design', ...own, steps: [openDesigner, pick(`${part('contentJson/0/notes/0')} svg, ${part('contentJson/0/notes/0')} > div`)], measure: [...frameParts], inside: [['note', part('contentJson/0/notes/0')]] },
    { name: 'sd-44-picture', path: '/design', design: designed(), steps: [openDesigner, pick(`${part('contentJson/0/notes/0')} img`)],
      measure: [...frameParts, ['upload', L('design.upload', 'Upload'), 'btn'], ['picture', L('design.sections.pictureUrl', 'Picture URL'), 'label', 1]], inside: [['note', part('contentJson/0/notes/0')]] },
    { name: 'sd-45-top', path: '/design', design: designed(), steps: [openDesigner, async (p) => { await p.evaluate(() => document.querySelector('[data-testid="visual-designer"] aside li button').click()); await sleep(900); },
      async (p) => { await p.evaluate((l) => { const a = document.querySelector('[data-testid="visual-designer"] aside'); const x = Array.from(a.querySelectorAll('label')).find((n) => n.textContent.trim() === l); a.scrollTop += x.getBoundingClientRect().top - 200; }, L('design.banner', 'Banner Image')); await sleep(500); }],
      measure: [...frameParts, ['banner', L('design.banner', 'Banner Image'), 'label', 1], ['background', L('design.background', 'Background Image'), 'label', 1]] },
    { name: 'sd-46-empty', path: '/design', design: designed(), steps: [openDesigner, press(L('design.sections.addSection', 'Add Section')), () => sleep(1200)], measure: [...frameParts], inside: [['section', part('contentJson/1')]] },
    { name: 'sd-47-section', path: '/design', design: designed(...MADE), steps: [openDesigner, async (p) => { await p.evaluate((n) => { Array.from(document.querySelectorAll('[data-testid="visual-designer"] aside li button')).find((b) => b.textContent.includes(n)).click(); }, L('design.sections.section', 'Section {{n}}').replace('{{n}}', '1')); await sleep(1500); }],
      measure: [...frameParts], inside: [['section', part('contentJson/1')], ['tools', '.design-tools']] },
    { name: 'sd-48-about', path: '/design', design: designed(...MADE), steps: [openDesigner, async (p) => { await p.click(pageTab(5)); await sleep(2000); }], measure: [...frameParts] },
    { name: 'sd-49-phone', path: '/design', design: designed(...MADE), steps: [openDesigner, press(L('design.preview.phone', 'Phone')), () => sleep(1500)], measure: [...frameParts, ['frame', 'iframe', 'css']] },
    { name: 'sd-4a-save', path: '/design', design: designed(...MADE), steps: [openDesigner], measure: [...frameParts] },
    { name: 'sd-30-bookings', path: '/bookings', measure: [['row', 'tbody tr', 'css']] },
    // ---- the site (st-)
    { name: 'st-00-new', site: PLAIN, empty: true, path: '/', measure: [] },
    { name: 'st-01-plain', site: PLAIN, path: '/', measure: [['form', '.booking-card', 'css']] },
    { name: 'st-02-own', path: '/', measure: [['form', '.booking-card', 'css'], ['logo', 'header img', 'css'], ['header', 'header', 'css'], ['title', 'h1', 'css'], ['notes', 'h1 ~ div', 'css']] },
    { name: 'st-03-cars', path: '/', steps: [show('.vehicle-card', 0.42)], measure: [['card', '.vehicle-card', 'css'], ['switch', '.mt-6 button', 'css'], book] },
    { name: 'st-04-car', path: `/car/${CAR_ID}`, dates: true, measure: [['total', S('booking.total', 'Total'), '', 1], ['submit', S('booking.completeBooking', 'Complete booking'), 'btn']] },
    { name: 'st-05-extras', path: `/car/${CAR_ID}`, dates: true, steps: [async (p) => { await p.evaluate(() => document.querySelectorAll('input[type="checkbox"]')[1].click()); await sleep(400); }, show('input[type="checkbox"]', 0.3)],
      measure: [['extras', 'div:has(> label > input[type="checkbox"])', 'css'], ['total', S('booking.total', 'Total'), '', 1], ['submit', S('booking.completeBooking', 'Complete booking'), 'btn']] },
    { name: 'st-06-email', path: `/car/${CAR_ID}`, dates: true, steps: [press(S('booking.completeBooking', 'Complete booking')), type('.dialog-card input[type="email"]', RENTER.email)], measure: [['dialog', '.dialog-card', 'css']] },
    { name: 'st-07-my-bookings', path: '/my-bookings', renter: true, measure: [['menu', 'header a[href="/my-bookings"]', 'css'], ['change', S('myBookings.editDates', 'Change return date'), 'btn'], ['cancel', S('myBookings.cancel', 'Cancel booking'), 'btn'], ['cards', S('cards.title', 'Payment methods'), 'btn']] },
    { name: 'st-13-designed', site: designed(...MADE), path: '/', measure: [] },
    { name: 'st-14-section', site: designed(...MADE), path: '/', steps: [async (p) => { await p.evaluate((c) => document.querySelector(c).scrollIntoView({ block: 'center' }), part('contentJson/1')); await sleep(500); }], measure: [] },
    { name: 'st-08-contact', path: '/contact', measure: [['card', '.shadow-lg', 'css']] },
    { name: 'st-10-template', site: styled('miami'), path: '/', measure: [['form', '.booking-card', 'css']] },
    { name: 'st-11-template-2', site: styled('london'), path: '/', measure: [] },
    { name: 'st-12-template-3', site: styled('fjord'), path: '/', measure: [] },
  ];
}

const deep = (o, key) => key.split('.').reduce((a, k) => (a && typeof a === 'object' ? a[k] : undefined), o);
const labels = (bundle, lang) => {
  const f = (key, fallback) => { const v = deep(bundle, key); return typeof v === 'string' && v.trim() ? v : fallback; };
  f.lang = lang;
  return f;
};
/** The portal's texts of the commit the build was made from. */
const portalTexts = (lang) => JSON.parse(fs.readFileSync(path.join(need('locales'), lang, 'common.json'), 'utf8'));

const boxesFile = path.join(SHOTS, '_sf_boxes.json');
const save = (boxes) => fs.writeFileSync(boxesFile, JSON.stringify(boxes, null, 1));

async function run(browser, lang, boxes, failures) {
  const L = labels(portalTexts(lang), lang);
  const S = labels(JSON.parse(fs.readFileSync(path.join(I18N, `i18n-${siteLang(lang)}.json`), 'utf8')).result.translation, lang);
  const list = screens(L, S).filter((x) => !ONLY.length || ONLY.some((o) => x.name.includes(o)));
  const work = async (mine) => {
    // A window of its own: tabs of one window paint only while they are in front, and the others time out.
    const context = await browser.createBrowserContext();
    for (const s of mine) {
      const page = await context.newPage(); if (process.env.TRACE) { page.on('pageerror', (e) => console.log('PAGEERROR', e.message)); page.on('console', (c) => c.type() === 'error' && console.log('CONSOLE', c.text().slice(0, 300))); page.on('requestfailed', (q) => console.log('FAIL', q.url().slice(0,150), q.failure()?.errorText)); }
      const state = { screen: s, lang };
      try {
        page.on('dialog', (d) => d.accept().catch(() => {}));
        await page.setViewport(DESKTOP);
        await page.emulateTimezone('America/New_York');
        await page.setRequestInterception(true);
        page.on('request', onRequest(state));
        const portal = s.name.startsWith('sd-');
        await page.evaluateOnNewDocument(SEED, portal, lang, siteLang(lang), OWNER, TOKEN, s.renter ? RENTER : null);
        const base = portal ? PORTAL : SITE;
        const q = s.dates ? '?from=2027-01-11&to=2027-01-15' : '';
        await page.goto(base + s.path.split('?')[0] + q, { waitUntil: 'networkidle2', timeout: 12000 }).catch(() => {});
        await page.waitForFunction(() => document.body.innerText.trim().length > 60, { timeout: 20000 });
        await sleep(900);
        for (const step of s.steps || []) await step(page);
        // Toasts say what was just saved here, where nothing is saved; the ones a film is about are spoken instead.
        await page.evaluate(() => Array.from(document.querySelectorAll('[role="status"]')).forEach((el) => { const b = el.closest('div[style]'); (b || el).style.visibility = 'hidden'; }));
        // The black bar at the bottom covers a tenth of every page; the films are about the page.
        if (portal) await page.evaluate(() => document.querySelectorAll('footer, .pin-floating-group-bottom').forEach((el) => { el.style.display = 'none'; }));
        await page.evaluate(() => document.fonts.ready);
        await sleep(400);
        const box = { ...await page.evaluate(MEASURE, s.measure), ...await measureInside(page, s.inside || []) };
        boxes[`${lang}/${s.name}`] = box;
        fs.mkdirSync(path.join(SHOTS, lang), { recursive: true });
        fs.writeFileSync(path.join(SHOTS, lang, `${s.name}.png`), await page.screenshot());
        const missing = [...s.measure, ...(s.inside || [])].map((x) => x[0]).filter((k) => !box[k]);
        console.log(`[${lang}] ${s.name}${missing.length ? `  not on screen: ${missing.join(', ')}` : ''}`);
      } catch (e) {
        failures.push(`${lang}/${s.name}: ${e.message.split('\n')[0]}`);
      } finally {
        await page.close().catch(() => {});
      }
    }
    await context.close().catch(() => {});
  };
  await Promise.all([0, 1, 2].map((k) => work(list.filter((x, i) => i % 3 === k))));
  save(boxes);
}

(async () => {
  const boxes = fs.existsSync(boxesFile) ? JSON.parse(fs.readFileSync(boxesFile, 'utf8')) : {};
  const failures = [];
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, protocolTimeout: 60000,
    args: ['--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', '--hide-scrollbars',
      // The preview is another site in a frame; drawn by a process of its own it comes out cut at this pixel density.
      '--disable-site-isolation-trials', '--disable-features=IsolateOrigins,site-per-process'] });
  try {
    for (let i = 0; i < LANGS.length; i += 2) await Promise.all(LANGS.slice(i, i + 2).map((lang) => run(browser, lang, boxes, failures)));
  } finally {
    await browser.close();
  }
  if (unknown.size) console.log(`answered with an empty list:\n  ${[...unknown].sort().join('\n  ')}`);
  if (failures.length) { console.log(`FAILED:\n  ${failures.join('\n  ')}`); process.exitCode = 1; }
})();
