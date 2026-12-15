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
 * Screenshots for episode 60 (Turo bookings: charge by hand or send an invoice), from the DEV portal, with DEMO
 * DATA. The session is shown as an OWNER's (admin flags switched off in the browser).
 *
 * Staged: a finished Turo booking of a made-up renter (Jordan Avery) on a demo Camry, plus one ordinary booking
 * beside it; its tolls as charges-by-booking returns them for a rental-platform guest (manualChargeOnly: true) with
 * two toll days not paid yet (one New, one Failed); two fines on the booking (booking violations,
 * manualChargeOnly: true), neither charged.
 *
 * The two writes the episode shows are answered here: "Send Stripe invoice to driver"
 * (POST /TollPayment/driver-invoice/stripe-send → sent, with an amount and a pay link) and "Charge card"
 * (POST /api/ViolationCharge/request-manual-charge/{id} → queued; the next read shows the row as queued).
 *
 * READ-ONLY BY CONSTRUCTION. Every other API request that is not a GET is aborted before it leaves the browser.
 *
 * Usage:
 *   node capture-turo-manual.js --cdp=9223 --lang=en,es,fa,hy,ka,tr,uk,ur,uz
 *   node capture-turo-manual.js --cdp=9223 --only=tm-03 --lang=es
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
// The labels the deployed portal shows, read from the remote main branch of owner-web (the manual-action strings
// went in with PR "Rental-platform bookings: manual card charge and Stripe invoice buttons").
const OWNER_WEB = 'C:/aegis-aa/aegis-owner-web';

if (!/^https:\/\/dev-/.test(BASE)) throw new Error(`refusing a non-dev base: ${BASE}`);

const OWNER = { firstName: 'Your Company', lastName: '', email: 'yourcompany@mail.myeztoll.com' };
const RENAME = [
  ['Aegis AG Soft LLC', 'Your Company'], ['Aegis AA Soft LLC', 'Your Company'], ['AEGIS AG SOFT', 'YOUR COMPANY'],
  ['aegisagsoft@gmail.com', 'yourcompany@mail.myeztoll.com'], ['aegisaasoft@outlook.com', 'yourcompany@mail.myeztoll.com'],
  ['aegis admin', 'Your Company'],
];
const day = (d, h = 15, m = 0) => { const t = new Date(Date.now() + d * 86400000); t.setUTCHours(h, m, 0, 0); return t.toISOString(); };
const dateOnly = (d) => day(d, 0).slice(0, 10) + 'T00:00:00';

// ------------------------------------------------------------------ staged data

const booking = (id, from, to, status, extra = {}) => ({
  bookingId: id, carId: 'demo-car-1', renterId: 'demo-renter', renterFirstName: 'Jordan', renterLastName: 'Avery',
  renterPhoneNumber: '+12015550177', renterEmail: 'jordan.avery@example.com', dateFrom: from, dateTo: to, status,
  isApproved: true, rentalType: 0, carTitle: 'Toyota Camry', carBrand: 'Toyota', carModel: 'Camry', carYear: 2025,
  carPlateNumber: 'NJT6021', carPlateNumberState: 'NJ', approvalFlags: 63, tollAmount: 13.25, registrationFee: 0,
  paymentStatusCode: 'none', origin: 'turo', originName: 'Turo', hasUnpaidViolations: true, ...extra,
});
// The Turo booking the episode is about: ended four days ago.
const TURO = booking('BK-60117', day(-9, 14), day(-4, 14), 7);
// An ordinary booking beside it, so the list is a list.
const OWN = booking('BK-60217', day(-1, 14), day(3, 14), 6, {
  renterId: 'demo-renter-2', renterFirstName: 'Casey', renterLastName: 'Lin', renterPhoneNumber: '+12015550188',
  renterEmail: 'casey.lin@example.com', carId: 'demo-car-2', carTitle: 'Honda Accord', carBrand: 'Honda',
  carModel: 'Accord', carYear: 2024, carPlateNumber: 'NJL7734', tollAmount: 0, paymentStatusCode: 'none',
  origin: 'own', originName: 'Our booking', hasUnpaidViolations: false });
const PLATE = { 'BK-60117': 'NJT6021', 'BK-60217': 'NJL7734' };
const CARS = [['demo-car-1', 'Toyota', 'Camry', 2025, 'NJT6021'], ['demo-car-2', 'Honda', 'Accord', 2024, 'NJL7734']]
  .map(([id, b, m, y, p]) => ({
    id, ownerId: 'self', title: `${b} ${m}`, carBrand: b, carModel: m, year: y, carPlateNumber: p, plateNumber: p,
    carPlateNumberState: 'NJ', published: false }));
const BOOKINGS = [TURO, OWN];

// Two toll days not paid yet: the system did not charge this guest (New) / a retry did not go through (Failed).
const PAY1 = 'demo-pay-1'; const PAY2 = 'demo-pay-2';
const PAYMENTS = [
  { id: PAY1, tollDate: dateOnly(-8), totalTollAmount: 6.85, totalCommision: 2.0, total: 8.85, platform: 'Turo',
    tollSystemName: 'E-ZPass NJ', invoiceStatus: 0, paymentStatus: 0, details: null, numberOfTolls: 2,
    actualTollAmount: 6.85, dateCreated: day(-7, 6), currency: 'USD' },
  { id: PAY2, tollDate: dateOnly(-6), totalTollAmount: 6.4, totalCommision: 1.0, total: 7.4, platform: 'Turo',
    tollSystemName: 'E-ZPass NJ', invoiceStatus: 3, paymentStatus: 0, details: null, numberOfTolls: 1,
    actualTollAmount: 6.4, dateCreated: day(-5, 6), currency: 'USD' },
];
const toll = (id, d, h, entry, exit, amount, pay) => ({
  id, tollDate: day(d, h, 12), tollTime: day(d, h, 12).slice(11, 19), tollAuthority: 'NJTP', tollAuthorityDescription: 'New Jersey Turnpike',
  entry, exit, amount, adjustedAmount: null, plateNumber: 'NJT6021', transponderNumber: '', transactionType: 'Toll',
  dailyPaymentId: pay, currency: 'USD', source: 'Agency', gpsAmount: null, gpsTollId: null, agencyTimeZone: 'America/New_York',
});
const TOLLS = [
  toll(9001, -8, 14, '9', '11', 2.1, PAY1), toll(9002, -8, 19, '11', '9', 4.75, PAY1),
  toll(9003, -6, 13, '14', '18W', 6.4, PAY2),
];
const TOLLS_VIEW = {
  charges: [], payments: PAYMENTS, tolls: TOLLS, distributionMode: 'Owner', chargeMissingGpsTolls: false,
  gpsBilledCar: false, tollServiceFee: 1.0, tollFeeMode: 'PerToll', manualChargeOnly: true,
};

// What "Send Stripe invoice to driver" answers: one invoice for everything unpaid on the booking.
const INVOICE = {
  sent: true, sentEmail: true, sentSms: true, amountDue: 121.25, currency: 'USD',
  payUrl: 'https://invoice.stripe.com/i/demo/your-company-bk-60117', errors: [],
};

const V1 = 'a1b2c3d4-0000-4000-8000-000000060001';
const V2 = 'a1b2c3d4-0000-4000-8000-000000060002';
const violation = (id, citation, d, amount, address, agency) => ({
  id, chargeStatus: 'NotCharged', chargeError: null, citationNumber: citation, amount, issueDateUtc: day(d, 16, 40),
  address, agency, status: 'Open', payUrl: null, pluginKey: 'demo-parking', endpointKey: null,
  endpointDisplayName: null, distanceMiles: 0.4,
});
const violationsView = (queued) => ({
  success: true, manualChargeOnly: true, bookingId: TURO.bookingId, licensePlate: 'NJT6021', state: 'NJ',
  carLatitude: 40.7357, carLongitude: -74.1724, bookingFromUtc: TURO.dateFrom, bookingToUtc: TURO.dateTo,
  radiusMiles: 100, scopesQueried: 0, lastScannedAtUtc: day(-1, 9),
  violations: [
    violation(V1, 'PK60117001', -7, 65, '100 Demo Ave', 'Demo City'),
    violation(V2, 'PK60117002', -5, 40, '200 Sample St', 'Demo City'),
  ].map((v) => (queued.has(v.id) ? { ...v, chargeError: 'Manual charge requested by the owner' } : v)),
});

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
  // Staged people, plates, citations and places are made up and must be read: un-blur them.
  const staged = /Jordan|Avery|Casey|Lin\b|NJT6021|NJL7734|Camry|Accord|BK-60|PK60117|Demo|Sample St|example\.com|\+1201555|yourcompany@|Your Company|40\.7357|-74\.1724|NJTP|New Jersey Turnpike|E-ZPass/;
  Array.from(document.querySelectorAll('*'))
    .filter((el) => staged.test(el.textContent || '') && (el.textContent || '').length < 400)
    .forEach((el) => {
      for (let n = el; n && n !== document.body; n = n.parentElement) {
        n.classList.forEach((c) => { if (/pii|blur/i.test(c)) n.classList.remove(c); });
        if (n.style && n.style.filter) n.style.filter = '';
      }
    });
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
  const box = (rs) => {
    const x0 = Math.min(...rs.map((q) => q.left)); const y0 = Math.min(...rs.map((q) => q.top));
    const x1 = Math.max(...rs.map((q) => q.right)); const y1 = Math.max(...rs.map((q) => q.bottom));
    return [x0 / W, y0 / H, (x1 - x0) / W, (y1 - y0) / H].map((v) => Math.round(v * 10000) / 10000);
  };
  const out = {};
  want.forEach(([key, text, kind]) => {
    const t = norm(text);
    let el = null;
    if (kind === 'tags') {
      // Every visible match, as one box (e.g. all the retry arrows).
      const rs = Array.from(document.querySelectorAll(text)).filter(vis).map((n) => n.getBoundingClientRect());
      if (rs.length) out[key] = box(rs);
      return;
    }
    if (kind === 'tag') el = Array.from(document.querySelectorAll(text)).filter(vis).pop() || null;
    else if (kind === 'btn') el = Array.from(document.querySelectorAll('button, a')).filter(vis).filter((b) => norm(b.textContent).startsWith(t)).pop() || null;
    else if (kind === 'label') el = Array.from(document.querySelectorAll('label')).filter(vis).filter((n) => norm(n.textContent).startsWith(t)).pop() || null;
    else if (kind === 'row') el = Array.from(document.querySelectorAll('tbody tr')).filter(vis).filter((r) => norm(r.textContent).includes(t)).pop() || null;
    else {
      const c = Array.from(document.querySelectorAll('h1,h2,h3,div,span,p,label')).filter(vis).filter((n) => norm(n.textContent).startsWith(t));
      c.sort((a, b) => (a.textContent || '').length - (b.textContent || '').length);
      el = c[0] || null;
    }
    if (!el) return;
    out[key] = box([el.getBoundingClientRect()]);
  });
  return out;
};

const clickButton = (re) => async (page) => {
  const ok = await page.evaluate((src) => {
    const rx = new RegExp(src, 'i');
    const b = Array.from(document.querySelectorAll('button, a')).filter((x) => x.getClientRects().length)
      .filter((x) => rx.test((x.textContent || '').replace(/\s+/g, ' ').trim())).pop();
    if (b) b.click();
    return !!b;
  }, re);
  if (!ok) throw new Error(`no button /${re}/`);
  await sleep(1500);
};
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const tick = (label) => async (page) => {
  const ok = await page.evaluate((l) => {
    const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
    const lab = Array.from(document.querySelectorAll('label')).filter((n) => n.getClientRects().length)
      .filter((n) => norm(n.textContent) === norm(l)).pop();
    const input = lab && lab.querySelector('input[type="checkbox"]');
    if (input && !input.checked) input.click();
    return !!input;
  }, label);
  if (!ok) throw new Error(`no checkbox "${label}"`);
  await sleep(600);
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
const hideToasts = async (page) => {
  await page.evaluate(() => document.querySelectorAll('[role="status"]').forEach((el) => {
    const box = el.closest('div[style]'); (box || el).style.visibility = 'hidden';
  }));
};
const waitToasts = async (page) => { await sleep(4500); await hideToasts(page); };
const settle = (ms) => async () => { await sleep(ms); };
// The fines table is wider than its dialog: bring the last column (Charge card / Charge queued) into view.
const showActions = async (page) => {
  await page.evaluate(() => {
    const td = Array.from(document.querySelectorAll('tbody tr td:last-child')).filter((x) => x.getClientRects().length).pop();
    if (td) td.scrollIntoView({ inline: 'end', block: 'nearest' });
  });
  await sleep(600);
};

// ------------------------------------------------------------------ screens

function screens(L) {
  const viewTolls = L('bookingsPage.viewTolls', 'View Tolls');
  const viewViol = L('bookingsPage.viewViolations', 'View Violations');
  const refer = L('referToCollections.menu', 'Refer to collections');
  const send = L('bookingTolls.manual.sendInvoice', 'Send Stripe invoice to driver');
  const sms = L('bookingTolls.manual.sms', 'SMS');
  const email = L('bookingTolls.manual.email', 'Email');
  const openInv = L('bookingTolls.manual.openInvoice', 'Open invoice');
  const paymentsTab = L('bookingTolls.payments', 'Payments');
  const chargeCard = L('bookings.violations.chargeCard', 'Charge card');
  const pending = L('bookings.violations.chargePending', 'Charge queued');

  const menu = [['row1', 'NJT6021', 'row'], ['tolls', viewTolls, 'btn'], ['viol', viewViol, 'btn'], ['refer', refer, 'btn']];
  const tolls = [
    ['panel', 'div.border-amber-200.bg-amber-50', 'tag'], ['note', 'p.text-amber-800', 'tag'],
    ['email', email, 'label'], ['sms', sms, 'label'], ['send', send, 'btn'],
    ['result', 'div.border-amber-200 div.text-xs', 'tag'], ['open', openInv, 'btn'],
    ['tabs', 'div.bg-gray-100.rounded-lg.p-1', 'tag'], ['paymentsTab', paymentsTab, 'btn'],
    ['table', 'div.overflow-x-auto.border.rounded-lg', 'tag'],
    ['retry', 'button.text-orange-500', 'tags'], ['retry1', 'button.text-orange-500', 'tag'],
    ['header', 'div.bg-gray-50.rounded-lg.px-3.py-2', 'tag'],
  ];
  const viol = [
    ['table', 'div.overflow-x-auto.border.rounded', 'tag'], ['charge', 'button.text-orange-600', 'tags'],
    ['charge1', 'button.text-orange-600', 'tag'], ['queued', pending, 'text'],
    ['row1', 'PK60117001', 'row'], ['row2', 'PK60117002', 'row'],
  ];
  const openTolls = [rowMenu('BK-60117'), clickButton(`^${esc(viewTolls)}$`), settle(2000)];
  const openViol = [rowMenu('BK-60117'), clickButton(`^${esc(viewViol)}$`), settle(2000), showActions];
  return [
    { name: 'tm-01-row-menu', steps: [rowMenu('BK-60117')], measure: menu },
    { name: 'tm-02-tolls-panel', steps: openTolls, measure: tolls },
    { name: 'tm-03-invoice-sent', steps: [...openTolls, tick(sms), clickButton(`^${esc(send)}$`), waitToasts], measure: tolls },
    { name: 'tm-04-payments-retry', steps: [...openTolls, clickButton(`^${esc(paymentsTab)}`), settle(1200)], measure: tolls },
    { name: 'tm-05-violations', steps: openViol, measure: viol },
    // The last "Charge card" is pressed (the second fine): its row then reads "Charge queued".
    { name: 'tm-06-violation-queued', steps: [...openViol, clickButton(`^${esc(chargeCard)}$`), waitToasts, settle(800), showActions], measure: viol },
  ];
}

// ------------------------------------------------------------------ run

(async () => {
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
  const queued = new Set();
  const answered = [];
  const blocked = [];
  await page.setRequestInterception(true);
  page.on('request', (req) => {
    const url = req.url(); const m = req.method();
    const p = url.split('?')[0];
    const json = (body, status = 200) => req.respond({ status, contentType: 'application/json', body: JSON.stringify(body) }).catch(() => {});
    if (current) {
      if (m === 'GET' && /\/Booking\/get-owner-bookings-paged/i.test(url)) return json({ result: { items: BOOKINGS, totalCount: BOOKINGS.length, page: 1, pageSize: 10 }, reason: 0 });
      if (m === 'GET' && /\/Booking\/get-owner-bookings/i.test(url)) return json({ result: { bookings: BOOKINGS }, reason: 0 });
      if (m === 'GET' && /\/Booking\/car-history\//i.test(url)) return json({ result: [], reason: 0 });
      // Reads the page makes with POST: answered with the staged fleet / nothing paid, not aborted.
      if (/\/api\/Cars\/AllCarList/i.test(url)) return json({ result: CARS, reason: 0 });
      if (m === 'POST' && /\/api\/TollPayment\/get-successful-payments/i.test(url)) return json({ result: [], reason: 0 });
      if (m === 'GET' && /\/OwnerTollBalance\/(admin\/)?charges-by-booking\//i.test(p)) return json({ result: TOLLS_VIEW, reason: 0 });
      if (m === 'GET' && /\/toll-tracker\/bookings\/[^/]+\/gps-tolls$/i.test(p)) return json([]);
      if (m === 'GET' && /\/toll-tracker\/trackers$/i.test(p)) return json([]);
      if (m === 'GET' && /\/api\/bookings\/[^/]+\/violations$/i.test(p)) return json(violationsView(queued));
      if (m === 'POST' && /\/TollPayment\/driver-invoice\/stripe-send$/i.test(p)) {
        answered.push(`${m} ${p} ${req.postData() || ''}`);
        return json({ result: INVOICE, reason: 0 });
      }
      const mc = /\/ViolationCharge\/request-manual-charge\/([^/]+)$/i.exec(p);
      if (m === 'POST' && mc) {
        answered.push(`${m} ${p}`);
        queued.add(decodeURIComponent(mc[1]));
        return json({ result: { queued: true, message: '' }, reason: 0 });
      }
    }
    if (m !== 'GET' && m !== 'HEAD' && m !== 'OPTIONS' && /\/api\//i.test(url)) {
      blocked.push(`${m} ${url}`);
      return req.abort('blockedbyclient').catch(() => {});
    }
    return req.continue().catch(() => {});
  });

  const blurArgs = [REDACTION.markerSource(), REDACTION.PII_CLASS, RENAME];
  const failures = [];
  const boxesFile = path.join(SHOTS, '_tm_boxes.json');
  const boxes = fs.existsSync(boxesFile) ? JSON.parse(fs.readFileSync(boxesFile, 'utf8')) : {};

  for (const lang of LANGS) {
    fs.mkdirSync(path.join(SHOTS, lang), { recursive: true });
    const L = labeller(lang);
    for (const s of screens(L).filter((x) => !ONLY.length || ONLY.some((o) => x.name.includes(o)))) {
      process.stdout.write(`[${lang}] ${s.name}\n`);
      current = s; queued.clear();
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
        await hideToasts(page);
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
  if (answered.length) console.log(`\nWrites answered in the browser (nothing sent):\n  ${answered.slice(0, 20).join('\n  ')}`);
  if (blocked.length) console.log(`\nWrites blocked (nothing saved):\n  ${blocked.slice(0, 20).join('\n  ')}`);
  console.log(`\nDone. ${failures.length ? 'Failures: ' + JSON.stringify(failures) : 'all captured'}`);
  await page.close().catch(() => {});
  await browser.disconnect();
})().catch((e) => { console.error('FATAL', e); process.exit(1); });
