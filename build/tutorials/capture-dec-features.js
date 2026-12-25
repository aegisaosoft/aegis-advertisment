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
 * Screenshots for the December 2026 episodes, from the DEV portal, with DEMO DATA, shown as an OWNER:
 *   vp-NN / vd-NN  episode 65, voice commands (phone / computer); vd-01 is also episode 1's
 *   ci-NN          episode 66, the car's own insurance
 *   cf-NN          episode 5, the vehicle form with its four tabs
 *
 * The microphone is a stand-in SpeechRecognition that "hears" the phrase the frame is about, and the server's
 * reading of it (POST page-help/command) is answered here in the server's own shape; everything after that — the
 * page, the filters, the window, the new dates — is the portal's real code acting on it.
 *
 * READ-ONLY BY CONSTRUCTION. The writes the episodes show are answered here; every other API request that is not a
 * GET is aborted before it leaves the browser.
 *
 *   node capture-dec-features.js --cdp=9223 --only=vp- [--lang=en,es]
 *   node capture-dec-features.js --cdp=9223 --only=vd-,ci-,cf-,dl- [--lang=en,es]
 *
 * Phone frames are saved raw to shots/_dec/<lang>/ and put on the film's canvas by compose_dec.py.
 */

const fs = require('fs');
const path = require('path');
const puppeteer = require('C:/aegis-aa/node_modules/puppeteer-core');
const REDACTION = require('C:/aegis-aa/docs/tools/redaction-rules');
const { BLUR_FN, waitForApp, setLanguage, sleep } = require('./capture-common');

const args = process.argv.slice(2);
const argVal = (name, dflt) => {
  const hit = args.find((a) => a.startsWith(`--${name}=`));
  return hit ? hit.slice(name.length + 3) : dflt;
};
const BASE = argVal('base', 'https://dev-owner.myeztoll.com');
const LANGS = argVal('lang', 'en,es').split(',').filter(Boolean);
const ONLY = argVal('only', '').split(',').filter(Boolean);
const SHOTS = path.join(__dirname, 'shots');
const OWNER_WEB = 'C:/aegis-aa/aegis-owner-web';
if (!/^https:\/\/dev-/.test(BASE)) throw new Error(`refusing a non-dev base: ${BASE}`);

const DESKTOP = { width: 1600, height: 1000, deviceScaleFactor: 2 };
const PHONE = { width: 412, height: 860, deviceScaleFactor: 3, isMobile: true, hasTouch: true };
const PHONE_UA = 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36';
const OWNER = { firstName: 'Your Company', lastName: '', email: 'yourcompany@mail.myeztoll.com' };
const RENAME = [
  ['Aegis AG Soft LLC', 'Your Company'], ['Aegis AA Soft LLC', 'Your Company'], ['AEGIS AG SOFT', 'YOUR COMPANY'],
  ['aegisagsoft@gmail.com', OWNER.email], ['aegisaasoft@outlook.com', OWNER.email], ['aegis admin', 'Your Company'],
];

// ------------------------------------------------------------------ staged data

const booking = (id, from, to, first, last, car, plate) => ({
  bookingId: id, carId: `demo-${plate}`, renterId: `demo-${first}`, renterFirstName: first, renterLastName: last,
  renterPhoneNumber: '+12015550142', renterEmail: `${first}.${last}@example.com`.toLowerCase(),
  dateFrom: `${from}T15:00:00Z`, dateTo: `${to}T15:00:00Z`, status: 6, isApproved: true, rentalType: 0,
  carTitle: car.join(' '), carBrand: car[0], carModel: car[1], carYear: 2025, carPlateNumber: plate, carPlateNumberState: 'NJ',
  approvalFlags: 63, tollAmount: 0, registrationFee: 0, paymentStatusCode: 'none', origin: 'own', originName: 'Our booking',
});
const BOOKINGS = [
  booking('BK-60112', '2027-01-04', '2027-01-08', 'Jordan', 'Avery', ['Honda', 'Accord'], 'NJL8830'),
  booking('BK-60118', '2027-01-06', '2027-01-09', 'Casey', 'Lin', ['Hyundai', 'Sonata'], 'NJP5521'),
  booking('BK-60125', '2027-01-10', '2027-01-12', 'Riley', 'Morgan', ['Toyota', 'Camry'], 'ABC1234'),
  booking('BK-60131', '2027-01-18', '2027-01-22', 'Riley', 'Morgan', ['Honda', 'Accord'], 'NJL8830'),
];
const RILEY = BOOKINGS[2];
const CAR_SHARING = '';
const car = (brand, model, year, plate) => ({
  id: `demo-${plate}`, ownerId: 'self', title: `${brand} ${model}`, carBrand: brand, carModel: model, year, carPlateNumber: plate,
  plateNumber: plate, carPlateNumberState: 'NJ', published: false, priceDaily: 65, priceWeekly: 390, pricingPeriod: 1,
  type: { id: CAR_SHARING, name: 'CarSharing' }, carTypeName: 'CarSharing', color: 'Silver', interiorColor: 'Black',
});
const CARS = [car('Toyota', 'Camry', 2025, 'ABC1234'), car('Honda', 'Accord', 2025, 'NJL8830'), car('Hyundai', 'Sonata', 2025, 'NJP5521')];
const CAR_ID = '11111111-2222-4333-8444-555555555555';
const CAR = {
  ...CARS[0], id: CAR_ID, carBrand: 'TOYOTA', carTypeId: CAR_SHARING, title: 'Toyota Camry 2025', description: 'Comfortable mid-size sedan', vin: '4T1C11AK5RU123456', mileage: 18250,
  axles: 2, addressLine1: '', city: '', zipCode: '', priceMonthly: 1450, priceSecurityDeposit: 200, minimumReservationDays: 1,
};

// What the server "read" off shots/_ins/car-card.jpg (car_ins_card.py CARD): keep both in step.
const READ = {
  carrierName: 'SAMPLE AUTO INSURANCE', policyNumber: 'SAI-5520-1104', naic: '10458', insuredName: 'YOUR COMPANY',
  effectiveDate: '2026-11-01', expirationDate: '2027-11-01', vin: CAR.vin, vehicle: '2025 TOYOTA CAMRY', premium: null, currency: null,
};
const CARD_FILE = path.join(SHOTS, '_ins', 'car-card.jpg');
let CARD_PREVIEW = '';
const DOCUMENT = () => ({ documentUrl: 'https://demo.blob.core.windows.net/insurance-documents/your-company/car-card.jpg',
  previewUrl: CARD_PREVIEW, contentType: 'image/jpeg', data: READ, readError: null });
const POLICY = () => ({ id: 'demo-pol', kind: 0, carrierName: READ.carrierName, naic: READ.naic, policyNumber: READ.policyNumber, premium: null,
  effectiveDate: READ.effectiveDate, expirationDate: READ.expirationDate, document: DOCUMENT(), documentWarnings: [] });

const SAY = {
  en: { january: 'Show my bookings for January', extend: 'Extend by three days', third: 'Extend the third booking by five days',
    book: 'Book vehicle ABC1234 from January 14 to January 16', riley: 'Edit the booking of Riley Morgan' },
  es: { january: 'Muestra mis reservas de enero', extend: 'Extiende tres días', third: 'Extiende la tercera reserva cinco días',
    book: 'Reserva el vehículo ABC1234 del 14 al 16 de enero', riley: 'Edita la reserva de Riley Morgan' },
};
// The other languages' phrases, shared with whoever translates the episode: the voice says what the screen shows.
Object.assign(SAY, JSON.parse(fs.readFileSync(path.join(__dirname, 'voice_phrases.json'), 'utf8')));
const CMD = {
  january: { isCommand: true, screen: 'bookings', action: 'filter', values: [{ field: 'from', value: '2027-01-01' }, { field: 'to', value: '2027-01-31' }] },
  extend: { isCommand: true, screen: 'bookings', action: 'editReservation', values: [{ field: 'days', value: '3' }] },
  third: { isCommand: true, screen: 'bookings', action: 'editReservation', search: '#3', values: [{ field: 'days', value: '5' }] },
  book: { isCommand: true, screen: 'vehicle', action: 'book', search: 'ABC1234', values: [{ field: 'from', value: '2027-01-14' }, { field: 'to', value: '2027-01-16' }] },
  riley: { isCommand: true, screen: 'bookings', action: 'editReservation', search: 'Riley Morgan' },
};

function labeller(lang) {
  const raw = require('child_process').execFileSync('git', ['-C', OWNER_WEB, 'show', `origin/main:src/locales/${lang}/common.json`],
    { encoding: 'utf8', maxBuffer: 64 << 20 });
  const bundle = JSON.parse(raw);
  return (key, fallback) => {
    const v = key.split('.').reduce((acc, part) => (acc && typeof acc === 'object' ? acc[part] : undefined), bundle);
    return typeof v === 'string' && v.trim() ? v : fallback;
  };
}

// ------------------------------------------------------------------ in the page

/** A microphone that hears what the frame tells it to: window.__say(text, final). */
const FAKE_EAR = function () {
  class Ear {
    start() { window.__ear = this; if (this.onstart) this.onstart({}); }
    stop() { window.__ear = null; if (this.onend) this.onend({}); }
    abort() { this.stop(); }
  }
  window.SpeechRecognition = Ear; window.webkitSpeechRecognition = Ear;
  window.__say = (text, final) => {
    const ear = window.__ear;
    if (!ear) return false;
    const alt = { transcript: text, confidence: 0.95 };
    const res = { 0: alt, length: 1, isFinal: final, item: () => alt };
    ear.onresult({ resultIndex: 0, results: { 0: res, length: 1, item: () => res } });
    return true;
  };
};

const STAGE_OWNER_FN = function (owner) {
  const auth = JSON.parse(localStorage.getItem('aegis-auth-storage') || '{}');
  if (!auth.state || !auth.state.user) return;
  auth.state.isAdmin = false; auth.state.isPartner = false; auth.state.isOwner = true;
  auth.state.user = { ...auth.state.user, isAdmin: false, isPartner: false, isOwner: true, ...owner };
  localStorage.setItem('aegis-auth-storage', JSON.stringify(auth));
  const app = JSON.parse(localStorage.getItem('aegis-app-storage') || '{"state":{},"version":0}');
  app.state = app.state || {}; app.state.selectedOwner = null;
  localStorage.setItem('aegis-app-storage', JSON.stringify(app));
  localStorage.setItem('layout-header-pinned', 'true');
};

/** After BLUR_FN: bring the header back when the frame is about it, drop sandbox marks, un-blur what is made up. */
const TIDY_FN = function (keepHeader) {
  if (keepHeader) document.querySelectorAll('header, nav').forEach((el) => { el.style.display = ''; });
  document.querySelectorAll('.bg-amber-400.text-amber-950, .pin-action-sandbox').forEach((el) => { el.style.visibility = 'hidden'; });
  Array.from(document.querySelectorAll('span, div, a, button'))
    .filter((el) => /^\s*(⚠\s*)?(sandbox|entorno de pruebas)\s*$/i.test(el.textContent || ''))
    .forEach((el) => { el.style.visibility = 'hidden'; });
  // Everything personal on these pages is made up (bookings, cars, the policy, the company), and the redaction pass
  // marks it again on every re-render: its style goes, so the demo data reads. Look at every new frame all the same.
  const blur = document.getElementById('__doc_blur_style');
  if (blur) blur.textContent = '';
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const v = (n.nodeValue || '').trim();
    if (v === 'AA' || v === 'LW') n.nodeValue = n.nodeValue.replace(v, 'YC');
  }
};

const MEASURE_FN = function (want) {
  const W = window.innerWidth; const H = window.innerHeight;
  const vis = (el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < H && getComputedStyle(el).visibility !== 'hidden'; };
  const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
  const out = {};
  want.forEach(([key, text, kind]) => {
    let els;
    if (kind === 'css') els = Array.from(document.querySelectorAll(text)).filter(vis);
    else {
      const sel = { nav: '.sidebar-nav *', btn: 'button, a', label: 'label', row: 'tbody tr' }[kind] || 'h1,h2,h3,div,span,p,label';
      els = Array.from(document.querySelectorAll(sel)).filter(vis)
        .filter((n) => (kind === 'row' ? norm(n.textContent).includes(norm(text)) : norm(n.textContent).startsWith(norm(text))))
        .sort((a, b) => (a.textContent || '').length - (b.textContent || '').length).slice(0, 1);
    }
    if (!els.length) return;
    const rs = els.map((e) => e.getBoundingClientRect());
    const x0 = Math.max(0, Math.min(...rs.map((q) => q.left))); const y0 = Math.max(0, Math.min(...rs.map((q) => q.top)));
    const x1 = Math.min(W, Math.max(...rs.map((q) => q.right))); const y1 = Math.min(H, Math.max(...rs.map((q) => q.bottom)));
    out[key] = [x0 / W, y0 / H, (x1 - x0) / W, (y1 - y0) / H].map((v) => Math.round(v * 10000) / 10000);
  });
  return out;
};

// ------------------------------------------------------------------ steps

const mic = async (page) => {
  const ok = await page.evaluate(() => {
    const b = Array.from(document.querySelectorAll('[data-testid^="voice-command-"]')).find((x) => x.getClientRects().length);
    if (b) b.click();
    return !!b;
  });
  if (!ok) throw new Error('no microphone button on this page');
  await sleep(500);
};
const hear = (text, final = false) => async (page) => {
  if (!(await page.evaluate((t, f) => window.__say(t, f), text, final))) throw new Error('nobody is listening');
  await sleep(final ? 5000 : 500);
};
const button = (label) => async (page) => {
  const ok = await page.evaluate((l) => {
    const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
    const b = Array.from(document.querySelectorAll('button, a')).filter((x) => x.getClientRects().length).find((x) => norm(x.textContent) === norm(l));
    if (b) b.click();
    return !!b;
  }, label);
  if (!ok) throw new Error(`no button "${label}"`);
  await sleep(1500);
};
/** A sidebar group, by its title. */
const openGroup = (title) => async (page) => {
  const ok = await page.evaluate((t) => {
    const b = Array.from(document.querySelectorAll('.sidebar-nav *')).filter((x) => (x.textContent || '').trim().toLowerCase() === t.toLowerCase()).pop();
    if (b) b.click();
    return !!b;
  }, title);
  if (!ok) throw new Error(`no menu group "${title}"`);
  await sleep(1200);
};
const click = (css) => async (page) => {
  const ok = await page.evaluate((c) => { const b = document.querySelector(c); if (b) b.click(); return !!b; }, css);
  if (!ok) throw new Error(`nothing at ${css}`);
  await sleep(1500);
};
const center = (text) => async (page) => {
  await page.evaluate((t) => {
    const el = Array.from(document.querySelectorAll('div, tr, h2')).filter((x) => (x.textContent || '').includes(t) && x.getBoundingClientRect().height > 40)
      .sort((a, b) => a.textContent.length - b.textContent.length)[0];
    if (el) el.scrollIntoView({ block: 'center' });
  }, text);
  await sleep(1200);
};
const upload = async (page) => {
  const input = await page.$('[data-testid="insurance-certificate"] input[type="file"]');
  if (!input) throw new Error('no certificate input');
  await input.uploadFile(CARD_FILE);
  await sleep(3000);
};
const hideToasts = async (page) => {
  await page.evaluate(() => document.querySelectorAll('[role="status"]:not(.voice-heard)').forEach((el) => {
    const box = el.closest('div[style]'); (box || el).style.visibility = 'hidden';
  }));
};

function screens(L, lang) {
  const say = SAY[lang] || SAY.en;
  const micCss = '[data-testid^="voice-command-"]';
  const voice = [['mic', micCss, 'css'], ['heard', '.voice-heard', 'css']];
  const dates = ['dates', 'input[type="datetime-local"]', 'css'];
  const dialog = ['dialog', '[role="dialog"], .fixed .bg-white.shadow-2xl, .fixed .bg-white.shadow-xl', 'css'];
  const carPage = `/all-vehicles/${CAR_ID}`;
  const liability = '[data-testid="car-insurance-0"]';
  const ins = [
    ['liability', liability, 'css'], ['full', '[data-testid="car-insurance-1"]', 'css'], ['add', `${liability} button`, 'css'], dialog,
    ['cert', '[data-testid="insurance-certificate"]', 'css'], ['warn', '[data-testid="insurance-document-warning"]', 'css'],
    ['company', L('carInsurance.company', 'Insurance company'), 'label'], ['policy', L('carInsurance.policyNumber', 'Policy number'), 'label'],
    ['end', L('carInsurance.endDate', 'Policy end'), 'label'], ['save', L('carInsurance.save', 'Save insurance'), 'btn'],
  ];
  const tabs = ['basic', 'pricing', 'location', 'photos'].map((k) => [k, L({ basic: 'carForm.tabBasicInfo', pricing: 'carForm.tabPricing',
    location: 'carForm.tabLocation', photos: 'carPhotos.tab' }[k], k), 'btn']);
  const pricing = button(L('carForm.tabPricing', 'Pricing'));
  const openIns = [pricing, center(L('carForm.fullCoverageInsurance', 'Full Coverage Insurance')), click(`${liability} button`)];
  return [
    { name: 'vp-01-home', phone: true, path: '/dashboard', measure: voice },
    { name: 'vp-02-listening', phone: true, path: '/dashboard', steps: [mic], measure: voice },
    { name: 'vp-03-january', phone: true, path: '/dashboard', steps: [mic, hear(say.january)], measure: voice },
    { name: 'vp-04-list', phone: true, path: '/dashboard', cmd: 'january', steps: [mic, hear(say.january, true)],
      measure: [['dates', 'input[type="date"]', 'css'], ...voice] },
    { name: 'vp-05-extend', phone: true, path: '/bookings', only: [RILEY], steps: [center('ABC1234'), mic, hear(say.extend)],
      measure: [['card', 'ABC1234', 'row'], ...voice] },
    { name: 'vp-06-edit', phone: true, path: '/bookings', only: [RILEY], cmd: 'extend', steps: [mic, hear(say.extend, true)], measure: [dates, dialog] },
    { name: 'vp-07-book', phone: true, path: '/all-vehicles', steps: [mic, hear(say.book)], measure: voice },
    { name: 'vp-08-booking', phone: true, path: '/all-vehicles', cmd: 'book', steps: [mic, hear(say.book, true)], measure: [dates, dialog] },
    { name: 'vd-01-header', path: '/dashboard', header: true, measure: [...voice, ['logo', 'header img', 'css']] },
    { name: 'vd-02-third', path: '/bookings', header: true, steps: [mic, hear(say.third)], measure: [...voice, ['row3', 'ABC1234', 'row']] },
    { name: 'vd-03-edit', path: '/bookings', header: true, cmd: 'third', steps: [mic, hear(say.third, true)], measure: [dates, dialog] },
    { name: 'vd-04-choose', path: '/dashboard', header: true, cmd: 'riley', steps: [mic, hear(say.riley, true)],
      measure: [...voice, ['choices', '.voice-choice', 'css']] },
    { name: 'ci-01-pricing', path: carPage, header: true, steps: [pricing, center(L('carForm.fullCoverageInsurance', 'Full Coverage Insurance'))], measure: [...tabs, ...ins] },
    { name: 'ci-02-window', path: carPage, header: true, steps: openIns, measure: ins },
    { name: 'ci-03-read', path: carPage, header: true, steps: [...openIns, upload], measure: ins },
    { name: 'ci-04-warning', path: carPage, header: true, warnings: ['VIN_MISMATCH'], steps: [...openIns, upload], measure: ins },
    { name: 'ci-05-saved', path: carPage, header: true, insured: true, steps: [pricing, center(L('carForm.fullCoverageInsurance', 'Full Coverage Insurance'))], measure: ins },
    { name: 'cf-01-basic', path: carPage, header: true, measure: [...tabs,
      ['title', 'input[placeholder="' + L('carForm.titlePlaceholder', 'Vehicle listing title') + '"]', 'css'], ['desc', 'textarea', 'css'],
      ['publish', L('carForm.publishListing', 'Publish listing'), 'label'], ['mez', L('carForm.showInMyEzWheels', 'Show on My E-Z Wheels'), 'label'],
      ['toll', L('carForm.tollSystems', 'Toll Systems'), 'label'], ['tollAdd', L('carForm.addTollSystem', 'Add'), 'btn'],
      ['save', L('carForm.saveVehicle', 'Save Vehicle'), 'btn']] },
    // The shared screens of episodes 1 and 5, for the languages whose own captures were never made at this density.
    { name: '01-dashboard', path: '/dashboard', header: true, measure: [['admin', L('nav.sections.administration', 'Administration'), 'nav']] },
    { name: '02-navigation-menu', path: '/dashboard', header: true, steps: [openGroup(L('nav.sections.administration', 'Administration'))],
      measure: [['admin', L('nav.sections.administration', 'Administration'), 'nav'], ['lang', '.header-actions > *:nth-last-child(2)', 'css'],
        ['help', L('help.button', 'Help'), 'btn'], ['nav', '.sidebar-nav', 'css']] },
    { name: '10-all-vehicles', path: '/all-vehicles', header: true,
      measure: [['import', L('importVehicles.import', 'Import'), 'btn'], ['add', L('allVehicles.addNewVehicle', 'Add Vehicle'), 'btn']] },
    { name: '13-import-vehicles-modal', path: '/all-vehicles', header: true, steps: [button(L('importVehicles.import', 'Import'))], measure: [['drop', 'input[type="file"]', 'css']] },
    { name: 'dl-01-download', path: '/download', header: true, measure: [['play', 'a[href*="play.google.com"]', 'css']] },
    { name: 'cf-02-vehicle', path: carPage, header: true, steps: [center(L('carForm.vin', 'VIN'))],
      measure: [['plate', L('carForm.plateNumber', 'Plate Number'), 'label'], ['state', L('carForm.plateState', 'Plate State'), 'label'],
        ['axles', L('carForm.axles', 'Number of axles'), 'label'], ['type', L('carForm.vehicleType', 'Vehicle Type'), 'label'], ['imei', L('carForm.gpsImei', 'GPS Tracker IMEI'), 'label'], ['model', L('carForm.model', 'Model'), 'label'], ['vin', L('carForm.vin', 'VIN'), 'label']] },
  ];
}

// ------------------------------------------------------------------ run

(async () => {
  // The page hangs when the emulated device changes under it, so phone and computer frames are separate runs.
  const chosen = screens((k, f) => f, 'en').filter((x) => !ONLY.length || ONLY.some((o) => x.name.includes(o)));
  if (new Set(chosen.map((x) => !!x.phone)).size > 1) throw new Error('run phone frames (--only=vp-) and the others (--only=vd-,ci-,cf-,dl-) separately');
  CARD_PREVIEW = `data:image/jpeg;base64,${fs.readFileSync(CARD_FILE).toString('base64')}`;
  const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${argVal('cdp', '9223')}`, defaultViewport: null, protocolTimeout: 120000 });
  let page = await browser.newPage();
  const desktopUa = await browser.userAgent();
  page.setDefaultNavigationTimeout(60000);
  page.on('dialog', (d) => d.accept().catch(() => {}));
  await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
  await sleep(1500);
  const saved = await page.evaluate(() => ({ auth: localStorage.getItem('aegis-auth-storage'), app: localStorage.getItem('aegis-app-storage'),
    lang: localStorage.getItem('aegis-language'), pin: localStorage.getItem('layout-header-pinned') }));
  if (!saved.auth || !JSON.parse(saved.auth).state?.token) throw new Error('nobody is signed in on dev-owner in this Chrome');
  let current = null;
  const blocked = new Set();
  const onRequest = (req) => {
    const url = req.url(); const m = req.method(); const p = url.split('?')[0];
    const json = (body) => req.respond({ status: 200, contentType: 'application/json', body: JSON.stringify(body) }).catch(() => {});
    const paged = (items) => json({ result: { items, totalCount: items.length, page: 1, pageSize: 10, availableTypes: [] }, reason: 0 });
    if (current) {
      const rows = current.only || BOOKINGS;
      const q = (new URL(url).searchParams.get('search') || '').toLowerCase();
      if (/\/Booking\/get-owner-bookings-paged/i.test(p)) return paged(rows.filter((b) => !q || JSON.stringify(b).toLowerCase().includes(q.split(' ')[0])));
      if (/\/Booking\/(AllBookings|car-history)/i.test(p)) return json({ result: [], reason: 0 });
      if (/\/Cars\/AllCarList\/page/i.test(p)) {
        let s = ''; try { s = (JSON.parse(req.postData() || '{}').search || '').toLowerCase(); } catch (e) { /* none */ }
        return paged(CARS.filter((c) => !s || JSON.stringify(c).toLowerCase().includes(s)));
      }
      if (/\/Cars\/AllCarList/i.test(p)) return json({ result: CARS, reason: 0 });
      if (m === 'GET' && p.toLowerCase().endsWith(`/api/cars/${CAR_ID}`)) return json({ result: CAR, reason: 0 });
      if (/\/TollPayment\/get-(successful|failed)-payments/i.test(p)) return json({ result: [], reason: 0 });
      if (/\/OwnerTollBalance\/owner-health\//i.test(p)) return req.abort('blockedbyclient').catch(() => {});
      if (/\/page-help\/command$/i.test(p)) return json({ spellings: [], values: [], reply: '', ...CMD[current.cmd] });
      if (/\/booking-insurance\/cars\/[^/]+\/certificate\/check$/i.test(p)) return json({ success: true, data: READ, warnings: current.warnings || [] });
      if (m === 'GET' && /\/booking-insurance\/cars\/[^/]+$/i.test(p)) return json({ liability: current.insured ? POLICY() : null, fullCoverage: null });
      if (m === 'POST' && /\/booking-insurance\/certificate$/i.test(p)) return json({ success: true, upload: DOCUMENT() });
      if (m === 'GET' && /\/api\//i.test(url) && url.includes(CAR_ID)) return json({ result: null, reason: 0 });
    }
    if (!['GET', 'HEAD', 'OPTIONS'].includes(m) && /\/api\//i.test(url)) { blocked.add(`${m} ${p}`); return req.abort('blockedbyclient').catch(() => {}); }
    return req.continue().catch(() => {});
  };
  /** A tab of our own for the next frames. The one before it may be hung (the phone's booking window does that). */
  const freshPage = async () => {
    const old = page;
    page = await browser.newPage();
    page.setDefaultNavigationTimeout(60000);
    page.on('dialog', (d) => d.accept().catch(() => {}));
    await page.evaluateOnNewDocument(FAKE_EAR);
    await page.setRequestInterception(true);
    page.on('request', onRequest);
    await Promise.race([old.close({ runBeforeUnload: false }).catch(() => {}), sleep(5000)]);
  };

  const blurArgs = [REDACTION.markerSource(), REDACTION.PII_CLASS, RENAME];
  const failures = [];
  const boxesFile = path.join(SHOTS, '_dec_boxes.json');
  const readBoxes = () => (fs.existsSync(boxesFile) ? JSON.parse(fs.readFileSync(boxesFile, 'utf8')) : {});
  try {
    for (const lang of LANGS) {
      const L = labeller(lang);
      await freshPage();
      for (const s of screens(L, lang).filter((x) => !ONLY.length || ONLY.some((o) => x.name.includes(o)))) {
        current = s;
        try {
          await page.setUserAgent(s.phone ? PHONE_UA : desktopUa);
          await page.setViewport(s.phone ? PHONE : DESKTOP);
          await page.goto(`${BASE}/login`, { waitUntil: 'domcontentloaded' });
          await page.evaluate(STAGE_OWNER_FN, OWNER);
          await setLanguage(page, lang);
          await page.goto(`${BASE}${s.path}`, { waitUntil: 'domcontentloaded' });
          await waitForApp(page);
          await sleep(3500);
          // A page being left can write its own language back after ours, and the frame then comes out in the one before.
          for (let i = 0; i < 4 && (await page.evaluate(() => document.documentElement.lang)) !== lang; i += 1) {
            await setLanguage(page, lang);
            await page.reload({ waitUntil: 'domcontentloaded' });
            await waitForApp(page);
            await sleep(3500);
          }
          // A lost session lands on the sign-in page, with somebody's address filled in: never a frame.
          if (/\/login/.test(page.url()) || await page.$('input[type="password"]')) throw new Error('this is the sign-in page');
          const shown = await page.evaluate(() => document.documentElement.lang);
          if (shown !== lang) throw new Error(`the page is in "${shown}"`);
          for (const step of s.steps || []) await step(page);
          await hideToasts(page);
          await page.evaluate(BLUR_FN, ...blurArgs);
          await page.evaluate(TIDY_FN, !!(s.header || s.phone));
          await sleep(500);
          const box = await page.evaluate(MEASURE_FN, s.measure);
          const missing = s.measure.map((x) => x[0]).filter((k) => !box[k]);
          const boxes = readBoxes(); boxes[`${lang}/${s.name}`] = box;
          fs.writeFileSync(boxesFile, JSON.stringify(boxes, null, 1));
          const dir = s.phone ? path.join(SHOTS, '_dec', lang) : path.join(SHOTS, lang);
          fs.mkdirSync(dir, { recursive: true });
          fs.writeFileSync(path.join(dir, `${s.name}.png`), await page.screenshot());
          if (s.name === 'vp-08-booking') await freshPage();
          console.log(`[${lang}] ${s.name}${missing.length ? '  not on screen: ' + missing.join(', ') : ''}`);
        } catch (err) {
          console.log(`[${lang}] ${s.name} FAILED: ${err.message}`);
          failures.push(`${lang}/${s.name}`);
          await freshPage();
        }
      }
    }
  } finally {
    // The signed-in session goes back exactly as it was found.
    current = null;
    await freshPage().catch(() => {});
    await page.goto(`${BASE}/login`, { waitUntil: 'domcontentloaded' }).catch(() => {});
    await page.evaluate((v) => {
      if (v.auth) localStorage.setItem('aegis-auth-storage', v.auth);
      if (v.app) localStorage.setItem('aegis-app-storage', v.app);
      if (v.lang) localStorage.setItem('aegis-language', v.lang);
      if (v.pin) localStorage.setItem('layout-header-pinned', v.pin); else localStorage.removeItem('layout-header-pinned');
    }, saved).catch(() => {});
    if (blocked.size) console.log(`Writes blocked (nothing saved):\n  ${[...blocked].join('\n  ')}`);
    console.log(failures.length ? `Failures: ${failures.join(', ')}` : 'all captured');
    await page.close().catch(() => {});
    await browser.disconnect();
  }
})().catch((e) => { console.error('FATAL', e); process.exit(1); });
