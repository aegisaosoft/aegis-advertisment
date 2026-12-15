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
 * Screenshots for episode 59 (Booking Info: what you can do with a booking, and its insurance), from the DEV
 * portal, with DEMO DATA. The session is shown as an OWNER's (admin flags switched off in the browser).
 *
 * Staged: three bookings of a made-up renter (Riley Morgan) — one not started, one running, one finished with a
 * deposit still held; the insurance plugin as the real manual-policy 2.0.4 declares it (coverage Any, the four
 * fields with their Autofill); the insurance card (ins_card.py: the renter's own policy on a Honda) and what the
 * server "read" off it; the check the server runs (owner's policy → another vehicle + insured is the renter;
 * renter's own policy → nothing to flag); the QR hand-off; the policy after it is added.
 *
 * READ-ONLY BY CONSTRUCTION. The writes the episode shows are answered here; every other API request that is not
 * a GET is aborted before it leaves the browser.
 *
 * Usage:
 *   python ins_card.py                       # the card picture, once
 *   node capture-insurance.js --cdp=9223
 *   node capture-insurance.js --cdp=9223 --only=bi-06 --lang=es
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
const CDP_PORT = argVal('cdp', '9223');
const LANGS = argVal('lang', 'en,es').split(',').map((s) => s.trim()).filter(Boolean);
const ONLY = argVal('only', '').split(',').map((s) => s.trim()).filter(Boolean);
const SHOTS = path.join(__dirname, 'shots');
const VIEWPORT = { width: 1600, height: 1000, deviceScaleFactor: 2 };
const SETTLE_MS = 2600;
// The labels the deployed portal shows. The insurance strings are newer than the main checkout of owner-web,
// so they are read from the remote main branch, never from the working copy.
const OWNER_WEB = 'C:/aegis-aa/aegis-owner-web';

if (!/^https:\/\/dev-/.test(BASE)) throw new Error(`refusing a non-dev base: ${BASE}`);

const OWNER = { firstName: 'Your Company', lastName: '', email: 'yourcompany@mail.myeztoll.com' };
const RENAME = [
  ['Aegis AG Soft LLC', 'Your Company'], ['Aegis AA Soft LLC', 'Your Company'], ['AEGIS AG SOFT', 'YOUR COMPANY'],
  ['aegisagsoft@gmail.com', 'yourcompany@mail.myeztoll.com'], ['aegisaasoft@outlook.com', 'yourcompany@mail.myeztoll.com'],
  ['aegis admin', 'Your Company'],
];
const day = (d, h = 15, m = 0) => { const t = new Date(Date.now() + d * 86400000); t.setUTCHours(h, m, 0, 0); return t.toISOString(); };

// ------------------------------------------------------------------ staged data

const booking = (id, from, to, status, extra = {}) => ({
  bookingId: id, carId: 'demo-car-1', renterId: 'demo-renter', renterFirstName: 'Riley', renterLastName: 'Morgan',
  renterPhoneNumber: '+12015550142', renterEmail: 'riley.morgan@example.com', dateFrom: from, dateTo: to, status,
  isApproved: true, rentalType: 0, carTitle: 'Toyota Camry', carBrand: 'Toyota', carModel: 'Camry', carYear: 2025,
  carPlateNumber: 'NJT4102', carPlateNumberState: 'NJ', approvalFlags: 63, tollAmount: 0, registrationFee: 0,
  paymentStatusCode: 'none', origin: 'own', originName: 'Our booking', ...extra,
});
const UPCOMING = booking('BK-59117', day(2, 14), day(6, 14), 6);
// The rows are found by plate (the list shows no booking number), so each booking has its own car.
const RUNNING = booking('BK-59217', day(-1, 14), day(3, 14), 6, { tollAmount: 4.25, registrationFee: 4.25, paymentStatusCode: 'succeeded',
  carId: 'demo-car-2', carTitle: 'Honda Accord', carBrand: 'Honda', carModel: 'Accord', carYear: 2024, carPlateNumber: 'NJL8830' });
const ENDED = booking('BK-59317', day(-8, 14), day(-2, 14), 7, { tollAmount: 11.6, registrationFee: 11.6, paymentStatusCode: 'succeeded',
  depositAmount: 300, canReturnDeposit: true,
  carId: 'demo-car-3', carTitle: 'Hyundai Sonata', carBrand: 'Hyundai', carModel: 'Sonata', carYear: 2026, carPlateNumber: 'NJP5521' });
const PLATE = { 'BK-59117': 'NJT4102', 'BK-59217': 'NJL8830', 'BK-59317': 'NJP5521' };
const CARS = [['demo-car-1', 'Toyota', 'Camry', 2025, 'NJT4102'], ['demo-car-2', 'Honda', 'Accord', 2024, 'NJL8830'],
  ['demo-car-3', 'Hyundai', 'Sonata', 2026, 'NJP5521']].map(([id, b, m, y, p]) => ({
  id, ownerId: 'self', title: `${b} ${m}`, carBrand: b, carModel: m, year: y, carPlateNumber: p, plateNumber: p,
  carPlateNumberState: 'NJ', published: false }));
const BOOKINGS = [UPCOMING, RUNNING, ENDED];

// The manual-policy plugin as it declares itself (aegis-ao-insurance ManualPolicyInsuranceProvider, 2.0.4).
const MANUAL = (unavailable = null) => ({
  key: 'manual-policy', name: 'Policy bought elsewhere (manual entry)', country: 'US', jurisdictions: [],
  unavailable, account: null,
  rules: {
    capabilities: 2 | 4 | 8, coverage: 3, allowsStartedBooking: true, requiresQuote: false, settingsFields: [],
    description: 'Record a policy you already hold for this rental. The policy itself is managed with your insurer.',
    inputFields: [
      { key: 'carrier', label: 'Insurance company', kind: 0, required: true, autofill: 1 },
      { key: 'policyNumber', label: 'Policy number', kind: 0, required: true, autofill: 2 },
      { key: 'premium', label: 'Premium', kind: 2, required: false, autofill: 3 },
      { key: 'documentUrl', label: 'Certificate', kind: 5, required: false, autofill: 9 },
    ],
  },
});

// What the server "read" off shots/_ins/card.jpg (ins_card.py CARD) — keep both in step.
const READ_DATA = {
  carrierName: 'SAMPLE AUTO INSURANCE', policyNumber: 'SAI-4471-0926', naic: '10458', insuredName: 'RILEY MORGAN',
  effectiveDate: '2026-09-01', expirationDate: '2027-03-01', vin: '2HGFE2F50NH512345', vehicle: '2022 HONDA CIVIC',
  premium: null, currency: null,
};
const DOC_URL = 'https://demo.blob.core.windows.net/insurance-documents/your-company/card.jpg';
let CARD_PREVIEW = '';   // data: URL of the card, filled at start

const policy = (b) => ({
  id: 'demo-pol-1', providerKey: 'manual-policy', providerName: 'Policy bought elsewhere (manual entry)', status: 'Issued',
  policyNumber: READ_DATA.policyNumber, carrierName: READ_DATA.carrierName, premium: null, currency: null,
  startUtc: b.dateFrom, endUtc: b.dateTo, documentUrl: CARD_PREVIEW, notes: null,
  inputs: { carrier: READ_DATA.carrierName, policyNumber: READ_DATA.policyNumber, documentUrl: DOC_URL },
  createdUtc: day(0, 13), cancelledAtUtc: null, canChangePeriod: true, canCancelAtInsurer: true, periodOutOfSync: false,
  holder: 'Renter', documentData: READ_DATA, documentWarnings: [],
});

const view = (b, added) => ({
  bookingId: b.bookingId, bookingStartUtc: b.dateFrom, bookingEndUtc: b.dateTo,
  current: added ? policy(b) : null, history: added ? [policy(b)] : [],
  providers: [MANUAL(b.status === 7 ? 'The booking has ended.' : null)],
});

const TOKEN = 'Q'.repeat(43);

function labeller(lang) {
  let bundle = {};
  try {
    const raw = require('child_process').execFileSync('git', ['-C', OWNER_WEB, 'show', `origin/main:src/locales/${lang}/common.json`],
      { encoding: 'utf8', maxBuffer: 64 << 20 });
    bundle = JSON.parse(raw);
  } catch (e) { throw new Error(`cannot read origin/main locales for ${lang}: fetch aegis-owner-web first`); }
  return (key, fallback) => {
    const raw = key.split('.').reduce((acc, part) => (acc && typeof acc === 'object' ? acc[part] : undefined), bundle);
    return typeof raw === 'string' && raw.trim() ? raw : fallback;
  };
}

const STAGE_OWNER_FN = function (owner) {
  const auth = JSON.parse(localStorage.getItem('aegis-auth-storage') || '{}');
  if (!auth.state || !auth.state.user) return null;
  auth.state.isAdmin = false; auth.state.isPartner = false; auth.state.isOwner = true;
  auth.state.user = { ...auth.state.user, isAdmin: false, isPartner: false, isOwner: true, ...owner };
  localStorage.setItem('aegis-auth-storage', JSON.stringify(auth));
  const app = JSON.parse(localStorage.getItem('aegis-app-storage') || '{"state":{},"version":0}');
  app.state = app.state || {}; app.state.selectedOwner = null;
  localStorage.setItem('aegis-app-storage', JSON.stringify(app));
  return auth.state.user.id;
};

const TIDY_FN = function () {
  document.querySelectorAll('.bg-amber-400.text-amber-950, .pin-action-sandbox').forEach((el) => { el.style.visibility = 'hidden'; });
  Array.from(document.querySelectorAll('span, div, a, button'))
    .filter((el) => /^\s*(⚠\s*)?(sandbox|entorno de pruebas)\s*$/i.test(el.textContent || ''))
    .forEach((el) => { el.style.visibility = 'hidden'; });
  // Staged people, plates and the sample policy are made up and must be read: un-blur them.
  const staged = /Riley|Morgan|RILEY|NJT4102|NJL8830|NJP5521|Accord|Sonata|BK-59|SAI-4471|SAMPLE AUTO|10458|2HGFE2F50NH512345|HONDA|Camry|example\.com|\+1201555|yourcompany@|Your Company|2026-09-01|2027-03-01/;
  Array.from(document.querySelectorAll('*'))
    .filter((el) => staged.test(el.textContent || '') && (el.textContent || '').length < 400)
    .forEach((el) => {
      for (let n = el; n && n !== document.body; n = n.parentElement) {
        n.classList.forEach((c) => { if (/pii|blur/i.test(c)) n.classList.remove(c); });
        if (n.style && n.style.filter) n.style.filter = '';
      }
    });
  document.querySelectorAll('img').forEach((im) => { if (/^data:image/.test(im.src)) im.style.filter = ''; });
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const v = (n.nodeValue || '').trim();
    if (v === 'AA' || v === 'LW') n.nodeValue = n.nodeValue.replace(v, 'YC');
  }
};

const MEASURE_FN = function (want) {
  const W = window.innerWidth; const H = window.innerHeight;
  const vis = (el) => el.getClientRects().length > 0 && getComputedStyle(el).visibility !== 'hidden';
  const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
  const out = {};
  want.forEach(([key, text, kind]) => {
    const t = norm(text);
    let el = null;
    if (kind === 'tag') el = Array.from(document.querySelectorAll(text)).filter(vis).pop() || null;
    else if (kind === 'btn') el = Array.from(document.querySelectorAll('button, a')).filter(vis).filter((b) => norm(b.textContent).startsWith(t)).pop() || null;
    else if (kind === 'label') el = Array.from(document.querySelectorAll('label')).filter(vis).find((n) => norm(n.textContent).startsWith(t)) || null;
    else if (kind === 'row') el = Array.from(document.querySelectorAll('tbody tr')).filter(vis).find((r) => norm(r.textContent).includes(t)) || null;
    else {
      const c = Array.from(document.querySelectorAll('h1,h2,h3,div,span,p,label,legend,fieldset')).filter(vis).filter((n) => norm(n.textContent).startsWith(t));
      c.sort((a, b) => (a.textContent || '').length - (b.textContent || '').length);
      el = c[0] || null;
    }
    if (kind === 'tags') {
      // Every visible match, as one box (e.g. all the document warnings).
      const rs = Array.from(document.querySelectorAll(text)).filter(vis).map((n) => n.getBoundingClientRect());
      if (!rs.length) return;
      const x0 = Math.min(...rs.map((q) => q.left)); const y0 = Math.min(...rs.map((q) => q.top));
      const x1 = Math.max(...rs.map((q) => q.right)); const y1 = Math.max(...rs.map((q) => q.bottom));
      out[key] = [x0 / W, y0 / H, (x1 - x0) / W, (y1 - y0) / H].map((v) => Math.round(v * 10000) / 10000);
      return;
    }
    if (!el) return;
    const r = el.getBoundingClientRect();
    out[key] = [r.left / W, r.top / H, r.width / W, r.height / H].map((v) => Math.round(v * 10000) / 10000);
  });
  return out;
};

const clickButton = (re) => async (page) => {
  const ok = await page.evaluate((src) => {
    const rx = new RegExp(src, 'i');
    const b = Array.from(document.querySelectorAll('button, a')).filter((x) => x.getClientRects().length)
      .filter((x) => rx.test((x.textContent || '').trim())).pop();
    if (b) b.click();
    return !!b;
  }, re);
  if (!ok) throw new Error(`no button /${re}/`);
  await sleep(1500);
};
const rowMenu = (id) => async (page) => {
  const text = PLATE[id] || id;
  const rtl = await page.evaluate(() => getComputedStyle(document.documentElement).direction === 'rtl' || document.dir === 'rtl');
  const box = await page.evaluate((t) => {
    const r = Array.from(document.querySelectorAll('tbody tr')).find((x) => (x.textContent || '').includes(t));
    if (!r) return null;
    r.scrollIntoView({ block: 'center' });
    const b = r.querySelector('button');
    const rr = (b || r).getBoundingClientRect();
    return { x: rr.left + rr.width / 2, y: rr.top + rr.height / 2, hasBtn: !!b };
  }, text);
  if (!box) throw new Error(`no row ${text}`);
  // The click sometimes lands before the menu is wired up and nothing opens: retry until more buttons show.
  const visibleButtons = () => page.evaluate(() => Array.from(document.querySelectorAll('button, a')).filter((x) => x.getClientRects().length).length);
  const before = await visibleButtons();
  for (let attempt = 0; attempt < 4; attempt += 1) {
    if (rtl || !box.hasBtn) await page.mouse.click(box.x, box.y, { button: 'right' });
    else await page.mouse.click(box.x, box.y);
    await sleep(1000 + attempt * 1000);
    if ((await visibleButtons()) > before + 3) return;
    await page.keyboard.press('Escape');
    await sleep(500);
  }
  throw new Error(`row menu of ${text} did not open`);
};
const pickRadio = (label) => async (page) => {
  const ok = await page.evaluate((l) => {
    const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
    const lab = Array.from(document.querySelectorAll('label')).find((n) => norm(n.textContent) === norm(l));
    const input = lab && lab.querySelector('input[type="radio"]');
    if (input) input.click();
    return !!input;
  }, label);
  if (!ok) throw new Error(`no radio "${label}"`);
  await sleep(1500);
};
const uploadCard = (file) => async (page) => {
  const input = await page.$('[data-testid="insurance-certificate"] input[type="file"]');
  if (!input) throw new Error('no certificate input');
  await input.uploadFile(file);
  await sleep(3000);
};
const scrollDialog = (where) => async (page) => {
  await page.evaluate((w) => {
    const boxes = Array.from(document.querySelectorAll('div')).filter((d) => /overflow-y-auto/.test(d.className || '') && d.getClientRects().length);
    const box = boxes[boxes.length - 1];
    if (!box) return;
    box.scrollTop = w === 'bottom' ? box.scrollHeight : 0;
  }, where);
  await sleep(600);
};
const hideToasts = async (page) => {
  await page.evaluate(() => document.querySelectorAll('[role="status"]').forEach((el) => {
    const box = el.closest('div[style]'); (box || el).style.visibility = 'hidden';
  }));
};
const waitToasts = async (page) => { await sleep(4500); await hideToasts(page); };
const settle = (ms) => async () => { await sleep(ms); };

// ------------------------------------------------------------------ screens

function screens(L) {
  const info = L('bookingsPage.bookingInfo', 'Booking Info');
  const add = L('bookingInsurance.add', 'Add insurance');
  const owner = L('bookingInsurance.holderOwner', "The owner's policy on this car");
  const renter = L('bookingInsurance.holderRenter', "The renter's own policy");
  const phone = L('bookingInsurance.certPhone', 'From phone');
  const toolbar = [
    ['edit', L('bookingsPage.editReservation', 'Edit Reservation'), 'btn'], ['car', L('bookingsPage.changeCar', 'Change Car'), 'btn'],
    ['cancel', L('bookingsPage.cancelBooking', 'Cancel Booking'), 'btn'], ['extend', L('bookingsPage.extendBooking', 'Extend'), 'btn'],
    ['early', L('bookingsPage.completeEarly', 'Complete Early'), 'btn'], ['deposit', L('bookingsPage.toolbarDeposit', 'Deposit'), 'btn'],
    ['reopen', L('bookingsPage.reopenBooking', 'Reopen Booking'), 'btn'], ['insurance', add, 'btn'],
    ['insured', L('bookingInsurance.toolbarCovered', 'Insurance'), 'btn'],
    ['infoTitle', info, 'text'], ['sheet', 'div.max-w-4xl', 'tag'],
  ];
  const dialog = [
    ['dialog', 'div.max-w-lg', 'tag'], ['holder', '[data-testid="insurance-holder"]', 'tag'],
    ['cert', '[data-testid="insurance-certificate"]', 'tag'], ['owner', owner, 'label'], ['renter', renter, 'label'],
    ['photo', L('bookingInsurance.certPhoto', 'Take a photo'), 'btn'], ['upload', L('bookingInsurance.certUpload', 'Upload photo or PDF'), 'btn'],
    ['phone', phone, 'btn'], ['carrier', 'Insurance company', 'label'], ['policyNo', 'Policy number', 'label'],
    ['warn', '[data-testid="insurance-document-warning"]', 'tags'], ['qr', '[data-testid="insurance-phone-handoff"]', 'tag'],
    ['archive', '[data-testid="insurance-document-archive"]', 'tag'], ['save', add, 'btn'],
  ];
  const openInfo = (id) => [rowMenu(id), clickButton(`^${info}$`), settle(1200)];
  const openIns = (id) => [...openInfo(id), clickButton(`^${add}$`), settle(1500)];
  return [
    { name: 'bi-01-row-menu', steps: [rowMenu('BK-59117')], measure: [['row1', 'NJT4102', 'row'], ['info', info, 'btn']] },
    { name: 'bi-02-info-upcoming', steps: openInfo('BK-59117'), measure: toolbar },
    { name: 'bi-03-info-running', steps: openInfo('BK-59217'), measure: toolbar },
    { name: 'bi-04-info-ended', steps: openInfo('BK-59317'), measure: toolbar },
    { name: 'bi-05-insurance', steps: openIns('BK-59117'), measure: dialog },
    { name: 'bi-06-card-owner', steps: [...openIns('BK-59117'), pickRadio(owner), uploadCard(CARD_FILE), waitToasts], measure: dialog },
    { name: 'bi-07-card-renter', steps: [...openIns('BK-59117'), pickRadio(owner), uploadCard(CARD_FILE), waitToasts, pickRadio(renter)], measure: dialog },
    { name: 'bi-08-phone-qr', steps: [...openIns('BK-59117'), clickButton(`^${phone}$`), settle(1500)], measure: dialog },
    // With a policy on it, the toolbar button reads Insurance instead of Add insurance.
    { name: 'bi-09-policy', added: true,
      steps: [...openInfo('BK-59117'), clickButton(`^${L('bookingInsurance.toolbarCovered', 'Insurance')}$`), settle(1500)], measure: dialog },
  ];
}

const CARD_FILE = path.join(SHOTS, '_ins', 'card.jpg');

// ------------------------------------------------------------------ run

(async () => {
  if (!fs.existsSync(CARD_FILE)) throw new Error(`no card picture ${CARD_FILE} (run python ins_card.py first)`);
  CARD_PREVIEW = `data:image/jpeg;base64,${fs.readFileSync(CARD_FILE).toString('base64')}`;

  const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${CDP_PORT}`, defaultViewport: VIEWPORT, protocolTimeout: 600000 });
  const page = await browser.newPage();
  await page.setViewport(VIEWPORT);
  page.setDefaultNavigationTimeout(60000);
  page.on('dialog', (d) => d.dismiss().catch(() => {}));

  await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
  await sleep(1500);
  const saved = await page.evaluate(() => ({ auth: localStorage.getItem('aegis-auth-storage'), app: localStorage.getItem('aegis-app-storage') }));
  if (!saved.auth || !JSON.parse(saved.auth).state?.token) throw new Error('nobody is signed in on dev-owner in this Chrome');

  let current = null;
  let added = false;
  const blocked = [];
  await page.setRequestInterception(true);
  page.on('request', (req) => {
    const url = req.url(); const m = req.method();
    const json = (body, status = 200) => req.respond({ status, contentType: 'application/json', body: JSON.stringify(body) }).catch(() => {});
    if (current) {
      if (m === 'GET' && /\/Booking\/get-owner-bookings-paged/i.test(url)) return json({ result: { items: BOOKINGS, totalCount: BOOKINGS.length, page: 1, pageSize: 10 }, reason: 0 });
      if (m === 'GET' && /\/Booking\/get-owner-bookings/i.test(url)) return json({ result: { bookings: BOOKINGS }, reason: 0 });
      if (m === 'GET' && /\/Booking\/car-history\//i.test(url)) return json({ result: [], reason: 0 });
      // Reads the page makes with POST: answered with the staged fleet / nothing paid, not aborted.
      if (/\/api\/Cars\/AllCarList/i.test(url)) return json({ result: CARS, reason: 0 });
      if (m === 'POST' && /\/api\/TollPayment\/get-successful-payments/i.test(url)) return json({ result: [], reason: 0 });
      if (m === 'GET' && /\/booking-insurance\/bookings\/([^/?]+)$/i.test(url.split('?')[0])) {
        const id = decodeURIComponent(url.split('?')[0].split('/').pop());
        const b = BOOKINGS.find((x) => x.bookingId === id) || UPCOMING;
        return json(view(b, added && id === UPCOMING.bookingId));
      }
      if (m === 'POST' && /\/booking-insurance\/(bookings\/[^/]+\/)?certificate\/check/i.test(url)) {
        let holder = 0; try { holder = JSON.parse(req.postData() || '{}').holder; } catch (e) { /* */ }
        return json({ success: true, data: READ_DATA, warnings: holder === 1 ? ['VIN_MISMATCH', 'INSURED_NOT_OWNER'] : [] });
      }
      if (m === 'POST' && /\/booking-insurance\/certificate\/phone-session$/i.test(url)) {
        return json({ success: true, token: TOKEN, url: `https://owner.myeztoll.com/insurance-photo/${TOKEN}`, expiresAt: day(0, 23) });
      }
      if (m === 'GET' && /\/booking-insurance\/certificate\/phone-session\//i.test(url)) return json({ success: true, status: 'waiting', error: null, upload: null });
      if (m === 'POST' && /\/booking-insurance\/certificate$/i.test(url.split('?')[0])) {
        return json({ success: true, upload: { documentUrl: DOC_URL, previewUrl: CARD_PREVIEW, contentType: 'image/jpeg', data: READ_DATA, readError: null } });
      }
      if (m === 'POST' && /\/booking-insurance\/bookings\/[^/]+$/i.test(url.split('?')[0])) { added = true; return json({ success: true, notes: [] }); }
    }
    if (m !== 'GET' && m !== 'HEAD' && m !== 'OPTIONS' && /\/api\//i.test(url)) {
      blocked.push(`${m} ${url}`);
      return req.abort('blockedbyclient').catch(() => {});
    }
    return req.continue().catch(() => {});
  });

  const blurArgs = [REDACTION.markerSource(), REDACTION.PII_CLASS, RENAME];
  const failures = [];
  const boxesFile = path.join(SHOTS, '_bi_boxes.json');
  const boxes = fs.existsSync(boxesFile) ? JSON.parse(fs.readFileSync(boxesFile, 'utf8')) : {};

  for (const lang of LANGS) {
    fs.mkdirSync(path.join(SHOTS, lang), { recursive: true });
    const L = labeller(lang);
    for (const s of screens(L).filter((x) => !ONLY.length || ONLY.some((o) => x.name.includes(o)))) {
      process.stdout.write(`[${lang}] ${s.name}\n`);
      current = s; added = !!s.added;
      try {
        await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
        await page.evaluate(STAGE_OWNER_FN, OWNER);
        await page.goto(`${BASE}/bookings`, { waitUntil: 'domcontentloaded' });
        for (let i = 0; i < 2; i += 1) { await setLanguage(page, lang); await page.reload({ waitUntil: 'domcontentloaded' }); await sleep(1500); }
        await waitForApp(page);
        await sleep(SETTLE_MS);
        for (const step of s.steps || []) await step(page);
        await sleep(1000);
        await page.evaluate(BLUR_FN, ...blurArgs);
        await page.evaluate(TIDY_FN);
        await page.evaluate(() => document.querySelectorAll('.fixed input, .fixed select').forEach((el) => {
          for (let n = el; n && n !== document.body; n = n.parentElement) {
            n.classList.forEach((c) => { if (/pii|blur/i.test(c)) n.classList.remove(c); });
            if (n.style && n.style.filter) n.style.filter = '';
          }
        }));
        await page.evaluate(() => { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); });
        await sleep(500);
        boxes[`${lang}/${s.name}`] = await page.evaluate(MEASURE_FN, s.measure);
        fs.writeFileSync(path.join(SHOTS, lang, `${s.name}.png`), await page.screenshot());
      } catch (err) {
        console.log(`  FAILED: ${err.message}`);
        failures.push({ lang, name: s.name, error: err.message });
      }
    }
  }

  current = null;
  await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' }).catch(() => {});
  await page.evaluate((v) => {
    if (v.auth) localStorage.setItem('aegis-auth-storage', v.auth);
    if (v.app) localStorage.setItem('aegis-app-storage', v.app);
  }, saved).catch(() => {});
  fs.writeFileSync(boxesFile, JSON.stringify(boxes, null, 2));
  if (blocked.length) console.log(`\nWrites blocked (nothing saved):\n  ${blocked.slice(0, 20).join('\n  ')}`);
  console.log(`\nDone. ${failures.length ? 'Failures: ' + JSON.stringify(failures) : 'all captured'}`);
  await page.close().catch(() => {});
  await browser.disconnect();
})().catch((e) => { console.error('FATAL', e); process.exit(1); });
