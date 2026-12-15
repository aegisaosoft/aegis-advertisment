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
 * Screenshots for episode 62 (Turo: link your cars from the Earnings CSV, and give Turo the toll invoice as a JPEG
 * or PDF), from the DEV portal, with DEMO DATA. The session is shown as an OWNER's (admin flags switched off in the
 * browser).
 *
 * Staged: three Turo listings in an Earnings CSV (a made-up file, never sent anywhere: the import is answered here),
 * two of them matching demo cars (by VIN, by plate), one new; a finished Turo booking of a made-up renter
 * (Jordan Avery) with two toll days the guest has not paid.
 *
 * The writes the episode shows are answered here: the earnings import (preview, then apply with "create missing").
 * The invoice JPEG / PDF are made in the browser and are not saved. Every other API request that is not a GET is
 * aborted before it leaves the browser. The last frame (ts-07) is a drawn card: the steps on turo.com are not shot.
 *
 * Usage:
 *   node capture-turo-start.js --cdp=9223 --lang=en,es
 *   node capture-turo-start.js --cdp=9223 --only=ts-03 --lang=es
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
  paymentStatusCode: 'failed', origin: 'turo', originName: 'Turo', hasUnpaidViolations: false, ...extra,
});
const TURO = booking('BK-60117', day(-9, 14), day(-4, 14), 7);
const OWN = booking('BK-60217', day(-1, 14), day(3, 14), 6, {
  renterId: 'demo-renter-2', renterFirstName: 'Casey', renterLastName: 'Lin', renterPhoneNumber: '+12015550188',
  renterEmail: 'casey.lin@example.com', carId: 'demo-car-2', carTitle: 'Honda Accord', carBrand: 'Honda',
  carModel: 'Accord', carYear: 2024, carPlateNumber: 'NJL7734', tollAmount: 0, paymentStatusCode: 'none',
  origin: 'own', originName: 'Our booking' });
const PLATE = { 'BK-60117': 'NJT6021', 'BK-60217': 'NJL7734' };
const VIN1 = '4T1DAACK5SU600117'; const VIN2 = '1HGCY2F57RA060217'; const VIN3 = 'KNAG34LE6R5060317';
const CARS = [['demo-car-1', 'Toyota', 'Camry', 2025, 'NJT6021', VIN1], ['demo-car-2', 'Honda', 'Accord', 2024, 'NJL7734', '']]
  .map(([id, b, m, y, p, vin]) => ({
    id, ownerId: 'self', title: `${b} ${m}`, carBrand: b, carModel: m, brand: b, model: m, year: y,
    carPlateNumber: p, plateNumber: p, carPlateNumberState: 'NJ', vin, published: false }));
const BOOKINGS = [TURO, OWN];

const PAY1 = 'demo-pay-1'; const PAY2 = 'demo-pay-2';
const PAYMENTS = [
  { id: PAY1, tollDate: dateOnly(-8), totalTollAmount: 6.85, totalCommision: 2.0, total: 8.85, platform: 'Turo',
    tollSystemName: 'E-ZPass NJ', invoiceStatus: 3, paymentStatus: 0, details: null, numberOfTolls: 2,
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

// The Earnings CSV: three listings. Preview first, then the answer to "Apply" with "Create missing cars" ticked.
const VEH = (o) => ({ tripCount: 0, ...o });
const EARN_ROWS = [
  VEH({ vehicleId: '2860117', vehicleName: 'Toyota Camry 2025', make: 'Toyota', model: 'Camry', year: 2025, vin: VIN1,
    plate: 'NJT6021', plateState: 'NJ', tripCount: 14, firstTripStart: '2026-01-04 10:00', lastTripEnd: '2026-12-06 14:00',
    status: 'match', matchedBy: 'vin', carId: 'demo-car-1' }),
  VEH({ vehicleId: '2860217', vehicleName: 'Honda Accord 2024', make: 'Honda', model: 'Accord', year: 2024, vin: VIN2,
    plate: 'NJL7734', plateState: 'NJ', tripCount: 9, firstTripStart: '2026-02-11 09:00', lastTripEnd: '2026-11-29 18:00',
    status: 'match', matchedBy: 'plate', carId: 'demo-car-2', vinUpdate: { from: '', to: VIN2, applied: false } }),
  VEH({ vehicleId: '2860317', vehicleName: 'Kia K5 2024', make: 'Kia', model: 'K5', year: 2024, vin: VIN3,
    plate: 'NJK5317', plateState: 'NJ', tripCount: 6, firstTripStart: '2026-06-20 12:00', lastTripEnd: '2026-12-02 11:00',
    status: 'no-match', canCreate: true }),
];
const earnings = (apply) => ({
  platformId: 'turo', applied: apply, tripRows: 29, skippedRows: 0, hasVehicleIdColumn: true,
  columns: ['Reservation ID', 'Vehicle', 'Vehicle name', 'Vehicle id', 'VIN', 'Trip start', 'Trip end'],
  vinsUpdated: apply ? 1 : 0, carsCreated: apply ? 1 : 0,
  vehicles: EARN_ROWS.map((r) => (!apply ? r
    : r.status === 'match' ? { ...r, status: 'linked', vinUpdate: r.vinUpdate ? { ...r.vinUpdate, applied: true } : undefined }
      : { ...r, status: 'created', carId: 'demo-car-3' })),
});
const DEMO_CSV = path.join(SHOTS, '_demo', 'turo_earnings_2026.csv');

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
  const staged = /Jordan|Avery|Casey|Lin\b|NJT6021|NJL7734|Camry|Accord|BK-60|PK60117|Kia|K5|NJK5317|2860[123]17|turo_earnings|turo\.com|\d{4}-\d{2}-\d{2} \d{2}:\d{2}|INV-|4T1DAACK|1HGCY2F|KNAG34|Demo|Sample St|example\.com|\+1201555|yourcompany@|Your Company|40\.7357|-74\.1724|NJTP|New Jersey Turnpike|E-ZPass/;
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

const pickFile = async (page) => {
  const input = await page.$('input[type="file"][accept*="csv"]');
  if (!input) throw new Error('no CSV file input');
  await input.uploadFile(DEMO_CSV);
  await sleep(2500);
};
const tickLabelStarting = (re) => async (page) => {
  const ok = await page.evaluate((src) => {
    const rx = new RegExp(src, 'i');
    const lab = Array.from(document.querySelectorAll('label')).filter((n) => n.getClientRects().length)
      .filter((n) => rx.test((n.textContent || '').replace(/\s+/g, ' ').trim())).pop();
    const input = lab && lab.querySelector('input[type="checkbox"]');
    if (input && !input.checked) input.click();
    return !!input;
  }, re);
  if (!ok) throw new Error(`no checkbox /${re}/`);
  await sleep(600);
};

// The drawn card: what to do on turo.com. Neutral boxes, no Turo look, the owner's own words.
const CARD = {
  en: { title: 'On turo.com', steps: ['Open the trip of this booking', 'Request a reimbursement for tolls', 'Enter the amount and attach the JPEG or PDF'],
    foot: 'Turo charges the guest and pays you. With your Turo mail forwarded to the portal, those tolls are marked paid by themselves.' },
  es: { title: 'En turo.com', steps: ['Abra el viaje de esta reserva', 'Solicite un reembolso de peajes', 'Indique el importe y adjunte el JPEG o el PDF'],
    foot: 'Turo cobra al huésped y le paga a usted. Con su correo de Turo reenviado al portal, esos peajes se marcan como pagados solos.' },
};
const cardHtml = (lang) => {
  const c = CARD[lang] || CARD.en;
  const steps = c.steps.map((s, i) => `<div class="step" id="s${i + 1}"><div class="n">${i + 1}</div><div>${s}</div></div>`).join('<div class="arrow">→</div>');
  return `<!doctype html><html><head><meta charset="utf-8"><style>
    body{margin:0;width:1600px;height:1000px;background:#f3f4f6;font-family:Inter,Segoe UI,Arial,sans-serif;display:flex;align-items:center;justify-content:center}
    .wrap{width:1360px}
    h1{font-size:46px;color:#111827;margin:0 0 48px;font-weight:700}
    .row{display:flex;align-items:center;gap:20px}
    .step{flex:1;background:#fff;border:2px solid #d1d5db;border-radius:18px;padding:34px 28px;font-size:30px;color:#1f2937;min-height:190px;box-shadow:0 6px 18px rgba(0,0,0,.06)}
    .n{width:54px;height:54px;border-radius:27px;background:#2563eb;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;margin-bottom:20px;font-size:28px}
    .arrow{font-size:48px;color:#9ca3af}
    .foot{margin-top:52px;font-size:28px;color:#374151;background:#ecfdf5;border:2px solid #a7f3d0;border-radius:14px;padding:24px 30px}
  </style></head><body><div class="wrap"><h1 id="title">${c.title}</h1><div class="row">${steps}</div><div class="foot" id="foot">${c.foot}</div></div></body></html>`;
};

function screens(L) {
  const csvBtn = L('turoEarnings.cardTitle', 'Turo earnings CSV');
  const choose = L('turoEarnings.choose', 'Choose CSV file');
  const applyRe = '^' + esc(L('turoEarnings.applyAll', 'Apply {{n}} changes')).replace('\\{\\{n\\}\\}', '\\d+');
  const createRe = '^' + esc(L('turoEarnings.createMissing', 'Create {{n}} missing cars')).replace('\\{\\{n\\}\\}', '\\d+').slice(0, 40);
  const createInv = L('bookingsPage.createInvoiceUnpaidTolls', 'Create Invoice (unpaid tolls)');
  const jpeg = L('driverInvoice.jpeg', 'JPEG');
  const pdf = L('driverInvoice.pdf', 'PDF');

  const p2p = [['csv', csvBtn, 'btn']];
  const applyTxt = L('turoEarnings.applyAll', 'Apply {{n}} changes').split('{{')[0].trim();
  const createTxt = L('turoEarnings.createMissing', 'Create {{n}} missing cars').split('{{')[0].trim();
  const modal = [
    ['how', 'p.text-sm.text-gray-600', 'tag'], ['choose', choose, 'btn'], ['another', L('turoEarnings.another', 'Choose another file'), 'btn'],
    ['apply', applyTxt, 'btn'], ['create', createTxt, 'label'],
    ['row1', 'Toyota Camry 2025', 'row'], ['row2', 'Honda Accord 2024', 'row'], ['row3', 'Kia K5 2024', 'row'],
  ];
  const menu = [['row1', 'NJT6021', 'row'], ['invoice', createInv, 'btn']];
  const inv = [
    ['doc', 'div.fixed div.bg-white.rounded-xl, div[role="dialog"]', 'tag'],
    ['jpeg', jpeg, 'btn'], ['pdf', pdf, 'btn'], ['total', 'tfoot tr, tr.font-semibold', 'tag'],
  ];
  const openModal = [clickButton(`^${esc(csvBtn)}$`), settle(1200)];
  return [
    { name: 'ts-01-csv-button', url: '/p2p-bookings/turo', steps: [], measure: p2p },
    { name: 'ts-02-csv-empty', url: '/p2p-bookings/turo', steps: openModal, measure: modal },
    { name: 'ts-03-csv-preview', url: '/p2p-bookings/turo', steps: [...openModal, pickFile], measure: modal },
    { name: 'ts-04-csv-applied', url: '/p2p-bookings/turo',
      steps: [...openModal, pickFile, tickLabelStarting(createRe), clickButton(applyRe), waitToasts], measure: modal },
    { name: 'ts-05-row-menu', url: '/bookings', steps: [rowMenu('BK-60117')], measure: menu },
    { name: 'ts-06-invoice', url: '/bookings', steps: [rowMenu('BK-60117'), clickButton(`^${esc(createInv)}$`), settle(2500)], measure: inv },
  ];
}

// ------------------------------------------------------------------ run

(async () => {
  fs.mkdirSync(path.dirname(DEMO_CSV), { recursive: true });
  fs.writeFileSync(DEMO_CSV, 'Reservation ID,Vehicle,Vehicle name,Vehicle id,VIN,Trip start,Trip end\n'
    + `60117,"Your Company's Toyota (NJ #NJT6021)",Toyota Camry 2025,2860117,${VIN1},2026-12-01 14:00,2026-12-06 14:00\n`);

  const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${CDP_PORT}`, defaultViewport: VIEWPORT, protocolTimeout: 600000 });
  const page = await browser.newPage();
  await page.setViewport(VIEWPORT);
  page.setDefaultNavigationTimeout(60000);
  page.on('dialog', (d) => d.dismiss().catch(() => {}));
  const failures = [];
  const boxesFile = path.join(SHOTS, '_ts_boxes.json');
  const boxes = fs.existsSync(boxesFile) ? JSON.parse(fs.readFileSync(boxesFile, 'utf8')) : {};

  // The drawn card first: no sign-in needed.
  for (const lang of LANGS) {
    if (ONLY.length && !ONLY.some((o) => 'ts-07-turo-steps'.includes(o))) continue;
    fs.mkdirSync(path.join(SHOTS, lang), { recursive: true });
    await page.setContent(cardHtml(lang), { waitUntil: 'load' });
    await sleep(300);
    boxes[`${lang}/ts-07-turo-steps`] = await page.evaluate(MEASURE_FN, [
      ['title', '#title', 'tag'], ['s1', '#s1', 'tag'], ['s2', '#s2', 'tag'], ['s3', '#s3', 'tag'], ['foot', '#foot', 'tag']]);
    fs.writeFileSync(path.join(SHOTS, lang, 'ts-07-turo-steps.png'), await page.screenshot());
    process.stdout.write(`[${lang}] ts-07-turo-steps (drawn)\n`);
  }

  await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
  await sleep(1500);
  const saved = await page.evaluate(() => ({ auth: localStorage.getItem('aegis-auth-storage'), app: localStorage.getItem('aegis-app-storage') }));
  if (!saved.auth || !JSON.parse(saved.auth).state?.token) {
    fs.writeFileSync(boxesFile, JSON.stringify(boxes, null, 2));
    throw new Error('nobody is signed in on dev-owner in this Chrome');
  }

  let current = null;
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
      if (/\/api\/Cars\/AllCarList/i.test(url)) return json({ result: CARS, reason: 0 });
      if (m === 'POST' && /\/api\/TollPayment\/get-successful-payments/i.test(url)) return json({ result: [], reason: 0 });
      if (m === 'GET' && /\/OwnerTollBalance\/(admin\/)?charges-by-booking\//i.test(p)) return json({ result: TOLLS_VIEW, reason: 0 });
      if (m === 'GET' && /\/toll-tracker\/bookings\/[^/]+\/gps-tolls$/i.test(p)) return json([]);
      if (m === 'GET' && /\/toll-tracker\/trackers$/i.test(p)) return json([]);
      if (m === 'GET' && /\/OwnerPendingBookings\/(bookings|drivers)$/i.test(p)) return json([]);
      if (m === 'POST' && /\/booking-plugins\/turo\/earnings-import$/i.test(p)) {
        // Multipart bodies are not readable here: the first call of a screen is the preview, the next one Apply.
        current.imports = (current.imports || 0) + 1;
        const apply = current.imports > 1;
        answered.push(`${m} ${p} apply=${apply}`);
        return json(earnings(apply));
      }
    }
    if (m !== 'GET' && m !== 'HEAD' && m !== 'OPTIONS' && /\/api\//i.test(url)) {
      blocked.push(`${m} ${url}`);
      return req.abort('blockedbyclient').catch(() => {});
    }
    return req.continue().catch(() => {});
  });

  const blurArgs = [REDACTION.markerSource(), REDACTION.PII_CLASS, RENAME];

  for (const lang of LANGS) {
    fs.mkdirSync(path.join(SHOTS, lang), { recursive: true });
    const L = labeller(lang);
    for (const s of screens(L).filter((x) => !ONLY.length || ONLY.some((o) => x.name.includes(o)))) {
      process.stdout.write(`[${lang}] ${s.name}\n`);
      current = s; s.imports = 0;
      try {
        await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
        await page.evaluate(STAGE_OWNER_FN, OWNER);
        await page.goto(`${BASE}${s.url}`, { waitUntil: 'domcontentloaded' });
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
