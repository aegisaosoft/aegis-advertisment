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
 * Screenshots for episode 61 (Paper toll statements and bills), from the DEV portal, with DEMO DATA. The session is
 * shown as an OWNER's (admin flags switched off in the browser).
 *
 * Staged: the company "Your Company" with an E-ZPass New Jersey account and two demo cars; the Toll Transactions page
 * with three recent tolls; the "Add paper toll bill" window; a statement (made-up file name) being read on the server
 * and its result: E-ZPass New Jersey, 12 tolls, 10 new and 2 already recorded; the page then over the statement's
 * dates with its tolls.
 *
 * The upload and the job polls are answered here (POST /owner-toll-bills/bill/import → a job; GET …/import/{id} → its
 * progress, then the result); the phone hand-off (POST …/bill/phone-session) is answered with a demo link. No file
 * leaves the browser. READ-ONLY BY CONSTRUCTION: every other API request that is not a GET is aborted.
 *
 * Usage:
 *   node capture-paper-bills.js --cdp=9223 --lang=en,es,tr,uk,uz,ka,hy,fa,ur
 *   node capture-paper-bills.js --cdp=9223 --only=pb-04 --lang=es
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
// The labels the deployed portal shows, read from the remote main branch of owner-web.
const OWNER_WEB = 'C:/aegis-aa/aegis-owner-web';

if (!/^https:\/\/dev-/.test(BASE)) throw new Error(`refusing a non-dev base: ${BASE}`);

const OWNER = { firstName: 'Your Company', lastName: '', email: 'yourcompany@mail.myeztoll.com' };
const RENAME = [
  ['Aegis AG Soft LLC', 'Your Company'], ['Aegis AA Soft LLC', 'Your Company'], ['AEGIS AG SOFT', 'YOUR COMPANY'],
  ['aegisagsoft@gmail.com', 'yourcompany@mail.myeztoll.com'], ['aegisaasoft@outlook.com', 'yourcompany@mail.myeztoll.com'],
  ['aegis admin', 'Your Company'],
];

// ------------------------------------------------------------------ staged data

const day = (d, h = 15, m = 0) => { const t = new Date(Date.UTC(2026, 11, 8) + d * 86400000); t.setUTCHours(h, m, 0, 0); return t.toISOString(); };
const nov = (dd, h, m) => new Date(Date.UTC(2026, 10, dd, h, m, 0)).toISOString();
const ACCOUNT_ID = 'demo-acct-ezpass-nj';
const ACCOUNTS = [{ id: ACCOUNT_ID, tollProviderId: 'demo-prov', providerName: 'E-ZPass NJ', providerCategory: 'Toll',
  login: 'yourcompany', hasPassword: true, isActive: true, accountName: 'E-ZPass NJ' }];
const tx = (id, iso, plate, carId, tag, facility, entry, exit, amount, dup = false) => ({
  providerName: 'E-ZPass NJ', ownerTollAccountId: ACCOUNT_ID, accountLogin: 'yourcompany', externalTransactionId: id,
  carId, transponderNumber: tag, plateNumber: plate, plateState: 'NJ', amount, agencyCurrency: 'USD', transactionDate: iso,
  facilityName: facility, entryLocation: entry, exitLocation: exit, agencyName: 'E-ZPass New Jersey',
  agencyTimeZone: 'America/New_York', isDuplicate: dup,
});
const CAM = ['NJT6021', 'demo-car-1', '00872001144']; const ACC = ['NJL7734', 'demo-car-2', '00872001188'];
const TP = 'NEW JERSEY TURNPIKE'; const GSP = 'GARDEN STATE PARKWAY';
// What the agency account already gave: three recent tolls (December).
const RECENT = [
  tx('A-1', day(-1, 14, 12), ...CAM, TP, 'Interchange 9', 'Interchange 11', 2.1),
  tx('A-2', day(-1, 19, 40), ...CAM, TP, 'Interchange 11', 'Interchange 9', 2.1),
  tx('A-3', day(-2, 13, 5), ...ACC, GSP, '', 'Toll Plaza 127', 1.99),
];
// The statement: November, 12 tolls, $43.18.
const STATEMENT = [
  tx('S-01', nov(3, 13, 10), ...CAM, TP, 'Interchange 9', 'Interchange 14', 4.75),
  tx('S-02', nov(3, 22, 41), ...CAM, TP, 'Interchange 14', 'Interchange 9', 4.75),
  tx('S-03', nov(6, 12, 20), ...ACC, GSP, '', 'Toll Plaza 127', 1.99),
  tx('S-04', nov(9, 15, 2), ...CAM, TP, 'Interchange 11', 'Interchange 13', 2.1),
  tx('S-05', nov(12, 18, 33), ...ACC, GSP, '', 'Union Toll Plaza', 1.99),
  tx('S-06', nov(14, 11, 47), ...CAM, TP, 'Interchange 8A', 'Interchange 14', 4.36),
  tx('S-07', nov(17, 16, 15), ...ACC, TP, 'Interchange 7A', 'Interchange 11', 5.14),
  tx('S-08', nov(19, 14, 8), ...CAM, GSP, '', 'Toll Plaza 127', 1.99),
  tx('S-09', nov(22, 20, 54), ...ACC, TP, 'Interchange 11', 'Interchange 7A', 5.14),
  tx('S-10', nov(25, 13, 30), ...CAM, TP, 'Interchange 9', 'Interchange 11', 2.1),
  tx('S-11', nov(27, 17, 22), ...ACC, GSP, '', 'Union Toll Plaza', 1.99),
  tx('S-12', nov(28, 22, 40), ...CAM, TP, 'Interchange 14', 'Interchange 8A', 6.88),
];
const RESULT = { success: true, error: null, provider: 'E-ZPass New Jersey', read: 12, amount: 43.18, saved: 10, duplicates: 2,
  noCar: 0, fromDate: nov(3, 13, 10), toDate: nov(28, 22, 40) };
const PDF_NAME = 'ezpass-nj-statement-nov-2026.pdf';
const PAGE_NAMES = ['bill-page-1.jpg', 'bill-page-2.jpg'];
const FILES_DIR = path.join(__dirname, 'shots', '_pb_files');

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
  const staged = /NJT6021|NJL7734|Camry|Accord|ezpass-nj|bill-page|E-ZPass|NEW JERSEY TURNPIKE|GARDEN STATE|Interchange|yourcompany@|Your Company|00872|toll-bill-photo/;
  Array.from(document.querySelectorAll('*'))
    .filter((el) => staged.test(el.textContent || '') && (el.textContent || '').length < 400)
    .forEach((el) => {
      for (let n = el; n && n !== document.body; n = n.parentElement) {
        n.classList.forEach((c) => { if (/pii|blur/i.test(c)) n.classList.remove(c); });
        if (n.style && n.style.filter) n.style.filter = '';
      }
    });
  // The date range is the point of the last frame (the page jumps to the statement's dates): never blurred.
  document.querySelectorAll('input[type="date"]').forEach((el) => {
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
const settle = (ms) => async () => { await sleep(ms); };
const hideToasts = async (page) => {
  await page.evaluate(() => document.querySelectorAll('[role="status"]').forEach((el) => {
    const box = el.closest('div[style]'); (box || el).style.visibility = 'hidden';
  }));
};
const tickPages = async (page) => {
  const ok = await page.evaluate(() => { const c = document.querySelector('[data-testid="toll-bill-pages-mode"]'); if (c && !c.checked) c.click(); return !!c; });
  if (!ok) throw new Error('no pages-mode checkbox');
  await sleep(600);
};
const upload = (names) => async (page) => {
  const input = await page.$('[data-testid="toll-bill-file"]');
  if (!input) throw new Error('no file input');
  await input.uploadFile(...names.map((n) => path.join(FILES_DIR, n)));
  await sleep(1500);
};

// ------------------------------------------------------------------ screens

function screens(L) {
  const add = L('tollTransactions.paperBill', 'Add paper toll bill');
  const pagesMode = L('tollBill.pagesMode', 'These are pages of one bill');
  const readPages = L('tollBill.readPages', 'Read and save the bill');
  const phone = L('tollBill.phone.open', 'Take the photo with your phone (QR code)');
  const takePhoto = L('tollBill.takePhoto', 'Take a photo of the bill');
  const uploadFiles = L('tollBill.uploadFiles', 'Upload photos or PDFs');
  const page = [['add', add, 'btn'], ['table', 'table', 'tag'], ['dates', 'input[type="date"]', 'tags'], ['found', 'div.flex.items-center.gap-4', 'tag']];
  const dlg = [
    ['dialog', 'div[role="dialog"] > div', 'tag'], ['intro', 'div[role="dialog"] p.text-sm.text-gray-600', 'tag'],
    ['take', takePhoto, 'btn'], ['upload', uploadFiles, 'btn'], ['phone', phone, 'btn'], ['pagesMode', pagesMode, 'label'],
    ['pages', '[data-testid="toll-bill-pages"]', 'tag'], ['read', readPages, 'btn'],
    ['qr', '[data-testid="toll-bill-phone"]', 'tag'], ['qrsvg', 'div[role="dialog"] svg[height="168"]', 'tag'],
    ['rows', '[data-testid="toll-bill-rows"]', 'tag'], ['bg', '[data-testid="toll-bill-background"]', 'tag'],
  ];
  const open = [clickButton(`^${esc(add)}$`), settle(1200)];
  return [
    { name: 'pb-01-page', steps: [], measure: page },
    { name: 'pb-02-dialog', steps: open, measure: dlg },
    { name: 'pb-03-phone', steps: [...open, clickButton(`^${esc(phone)}$`), settle(2500)], measure: dlg },
    { name: 'pb-04-pages', steps: [...open, tickPages, upload(PAGE_NAMES)], measure: dlg },
    { name: 'pb-05-reading', steps: [...open, upload([PDF_NAME]), settle(2500)], measure: dlg },
    { name: 'pb-06-done', steps: [...open, upload([PDF_NAME]), settle(5000)], measure: dlg },
    { name: 'pb-07-page-after', steps: [...open, upload([PDF_NAME]), settle(5000), clickButton('^' + esc(L('common.close', 'Close')) + '$'), settle(2500)], measure: page },
  ];
}

// ------------------------------------------------------------------ run

(async () => {
  fs.mkdirSync(FILES_DIR, { recursive: true });
  // Stand-in files: never sent (the upload is answered in the browser), only their names show.
  fs.writeFileSync(path.join(FILES_DIR, PDF_NAME), '%PDF-1.4\n% demo\n');
  PAGE_NAMES.forEach((n) => fs.writeFileSync(path.join(FILES_DIR, n), Buffer.from([0xff, 0xd8, 0xff, 0xd9])));

  const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${CDP_PORT}`, defaultViewport: VIEWPORT, protocolTimeout: 600000 });
  const pg = await browser.newPage();
  await pg.setViewport(VIEWPORT);
  pg.setDefaultNavigationTimeout(60000);
  pg.on('dialog', (d) => d.dismiss().catch(() => {}));

  await pg.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
  await sleep(1500);
  const saved = await pg.evaluate(() => ({ auth: localStorage.getItem('aegis-auth-storage'), app: localStorage.getItem('aegis-app-storage') }));
  if (!saved.auth || !JSON.parse(saved.auth).state?.token) throw new Error('nobody is signed in on dev-owner in this Chrome');

  let current = null;
  let imported = false;
  let polls = 0;
  const answered = [];
  const blocked = [];
  await pg.setRequestInterception(true);
  pg.on('request', (req) => {
    const url = req.url(); const m = req.method();
    const p = url.split('?')[0];
    const json = (body, status = 200) => req.respond({ status, contentType: 'application/json', body: JSON.stringify(body) }).catch(() => {});
    if (current) {
      if (m === 'GET' && /\/TollProvider\/accounts\/[^/]+$/i.test(p)) return json({ result: ACCOUNTS });
      if (m === 'GET' && /\/TollProvider\/raw-transactions\//i.test(p)) {
        const q = new URL(url).searchParams; const from = q.get('fromDate') || ''; const to = q.get('toDate') || '9999';
        const all = imported ? [...STATEMENT, ...RECENT] : RECENT;
        const rows = all.filter((r) => r.transactionDate.slice(0, 10) >= from && r.transactionDate.slice(0, 10) <= to);
        return json({ transactions: rows, count: rows.length, currencyByProvider: { 'E-ZPass NJ': 'USD' } });
      }
      if (m === 'GET' && /\/TollProvider\/scrape\/[^/]+\/scan$/i.test(p)) return json({ status: 'idle' });
      if (m === 'POST' && /\/owner-toll-bills\/bill\/import$/i.test(p)) {
        answered.push(`${m} ${p}`); polls = 0;
        return json({ success: true, job: { id: 'demo-job', status: 'processing', progress: 12, step: 'reading' } });
      }
      if (m === 'GET' && /\/owner-toll-bills\/bill\/import\/[^/]+$/i.test(p)) {
        polls += 1;
        const finish = current.name !== 'pb-05-reading' && polls >= 2;
        if (finish) { imported = true; return json({ success: true, job: { id: 'demo-job', status: 'completed', progress: 100, step: 'done', result: RESULT } }); }
        return json({ success: true, job: { id: 'demo-job', status: 'processing', progress: 58, step: 'recognizing' } });
      }
      if (m === 'POST' && /\/owner-toll-bills\/bill\/phone-session$/i.test(p)) {
        answered.push(`${m} ${p}`);
        return json({ success: true, token: 'demo-token', url: `${BASE}/toll-bill-photo/demo-token` });
      }
      if (m === 'GET' && /\/owner-toll-bills\/bill\/phone-session\//i.test(p)) return json({ success: true, status: 'waiting' });
    }
    if (m !== 'GET' && m !== 'HEAD' && m !== 'OPTIONS' && /\/api\//i.test(url)) {
      blocked.push(`${m} ${url}`);
      return req.abort('blockedbyclient').catch(() => {});
    }
    return req.continue().catch(() => {});
  });

  const blurArgs = [REDACTION.markerSource(), REDACTION.PII_CLASS, RENAME];
  const failures = [];
  const boxesFile = path.join(SHOTS, '_pb_boxes.json');
  const boxes = fs.existsSync(boxesFile) ? JSON.parse(fs.readFileSync(boxesFile, 'utf8')) : {};

  for (const lang of LANGS) {
    fs.mkdirSync(path.join(SHOTS, lang), { recursive: true });
    const L = labeller(lang);
    for (const s of screens(L).filter((x) => !ONLY.length || ONLY.some((o) => x.name.includes(o)))) {
      process.stdout.write(`[${lang}] ${s.name}\n`);
      current = s; imported = false; polls = 0;
      try {
        await pg.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
        await pg.evaluate(STAGE_OWNER_FN, OWNER);
        await pg.goto(`${BASE}/toll-transactions`, { waitUntil: 'domcontentloaded' });
        for (let i = 0; i < 2; i += 1) { await setLanguage(pg, lang); await pg.reload({ waitUntil: 'domcontentloaded' }); await sleep(1500); }
        await waitForApp(pg);
        await sleep(SETTLE_MS);
        for (const step of s.steps || []) await step(pg);
        await sleep(1000);
        await pg.evaluate(BLUR_FN, ...blurArgs);
        await pg.evaluate(TIDY_FN);
        await hideToasts(pg);
        await pg.evaluate(() => { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); });
        await sleep(500);
        boxes[`${lang}/${s.name}`] = await pg.evaluate(MEASURE_FN, s.measure);
        fs.writeFileSync(path.join(SHOTS, lang, `${s.name}.png`), await pg.screenshot());
      } catch (err) {
        console.log(`  FAILED: ${err.message}`);
        failures.push({ lang, name: s.name, error: err.message });
      }
    }
  }

  current = null;
  await pg.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' }).catch(() => {});
  await pg.evaluate((v) => {
    if (v.auth) localStorage.setItem('aegis-auth-storage', v.auth);
    if (v.app) localStorage.setItem('aegis-app-storage', v.app);
  }, saved).catch(() => {});
  fs.writeFileSync(boxesFile, JSON.stringify(boxes, null, 2));
  if (answered.length) console.log(`\nWrites answered in the browser (nothing sent):\n  ${answered.slice(0, 20).join('\n  ')}`);
  if (blocked.length) console.log(`\nWrites blocked (nothing saved):\n  ${blocked.slice(0, 20).join('\n  ')}`);
  console.log(`\nDone. ${failures.length ? 'Failures: ' + JSON.stringify(failures) : 'all captured'}`);
  await pg.close().catch(() => {});
  await browser.disconnect();
})().catch((e) => { console.error('FATAL', e); process.exit(1); });
