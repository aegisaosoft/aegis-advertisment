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
 * Screenshots for episodes 63 (add a driver yourself: scan the licence, check, create) and 64 (HQ Rental Software:
 * connect it yourself with your own two keys, on Administration → Settings → Booking Plugins), from the DEV portal
 * with DEMO DATA. The session is shown as an OWNER's (admin flags switched off in the browser).
 *
 * Staged: a made-up driver (Jordan Avery) on a drawn SAMPLE licence (not any state's design, never sent anywhere:
 * the licence reading is answered here), three made-up drivers already on the list; the booking-plugin list of
 * dev with nothing connected, and HQ connected after "Add integration".
 *
 * The writes the episodes show are answered here: licence front reading, back barcode, duplicate check, create
 * driver, saving the HQ keys, Verify. Every other API request that is not a GET is aborted before it leaves the
 * browser. The HQ side itself (where the keys are) is the episode-27 frames, shot by capture-hq.js.
 *
 * Usage:
 *   node capture-driver-hq.js --cdp=9223 --lang=en,es
 *   node capture-driver-hq.js --cdp=9223 --only=dr-03,bp-04 --lang=es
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
const PLUGINS_FILE = path.join(SHOTS, '_demo', 'booking-plugins-dev.json');

if (!/^https:\/\/dev-/.test(BASE)) throw new Error(`refusing a non-dev base: ${BASE}`);

const OWNER = { firstName: 'Your Company', lastName: '', email: 'yourcompany@mail.myeztoll.com' };
const RENAME = [
  ['Aegis AG Soft LLC', 'Your Company'], ['Aegis AA Soft LLC', 'Your Company'], ['AEGIS AG SOFT', 'YOUR COMPANY'],
  ['aegisagsoft@gmail.com', 'yourcompany@mail.myeztoll.com'], ['aegisaasoft@outlook.com', 'yourcompany@mail.myeztoll.com'],
  ['aegis admin', 'Your Company'],
];
const ago = (d) => new Date(Date.now() - d * 86400000).toISOString();

// ------------------------------------------------------------------ staged data

const driver = (id, first, last, phone, extra = {}) => ({
  id, email: `${first}.${last}@example.com`.toLowerCase(), firstName: first, lastName: last, phone, isNew: false,
  isEmailConfirmed: true, hasCard: true, licenseNumber: '', createdAt: ago(40), city: 'Newark', state: 'NJ', ...extra,
});
const DRIVERS = [
  driver('demo-drv-1', 'Casey', 'Lin', '+12015550188', { createdAt: ago(12) }),
  driver('demo-drv-2', 'Morgan', 'Reyes', '+12015550142', { createdAt: ago(30) }),
  driver('demo-drv-3', 'Taylor', 'Brooks', '+12015550163', { createdAt: ago(55), hasCard: false }),
];
const JORDAN = driver('demo-drv-9', 'Jordan', 'Avery', '+12015550177', { createdAt: new Date().toISOString(), hasCard: false,
  licenseNumber: 'S1234 56789 01234', isEmailConfirmed: false });

const LIC = {
  firstName: 'JORDAN', lastName: 'AVERY', middleName: '', documentNumber: 'S1234 56789 01234', licenseNumber: 'S1234 56789 01234',
  dateOfBirth: '1990-04-12', expirationDate: '2030-04-12', issuingState: 'NJ', state: 'NJ',
  addressLine1: '12 Sample St', address: '12 Sample St', city: 'Newark', zipCode: '07102', country: 'US',
};

const licenceHtml = (side) => `<!doctype html><html><head><meta charset="utf-8"><style>
  body{margin:0;background:#e5e7eb;display:flex;align-items:center;justify-content:center;width:1100px;height:720px;font-family:Arial,sans-serif}
  .card{width:1012px;height:638px;border-radius:34px;background:linear-gradient(135deg,#dbeafe,#f0f9ff 55%,#e0e7ff);position:relative;
    box-shadow:0 10px 30px rgba(0,0,0,.18);overflow:hidden;border:3px solid #93c5fd}
  .band{background:#1e3a8a;color:#fff;font-weight:700;font-size:44px;padding:22px 40px;letter-spacing:2px}
  .stamp{position:absolute;right:-30px;top:250px;transform:rotate(-24deg);font-size:120px;font-weight:900;color:rgba(220,38,38,.28);letter-spacing:12px}
  .photo{position:absolute;left:40px;top:130px;width:250px;height:320px;background:#cbd5e1;border-radius:16px;display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
  .head{width:120px;height:120px;border-radius:60px;background:#94a3b8;position:absolute;top:60px;left:65px}
  .body{width:200px;height:150px;border-radius:100px 100px 0 0;background:#94a3b8}
  .f{position:absolute;left:330px;font-size:30px;color:#111827}
  .k{font-size:20px;color:#475569;display:block;margin-bottom:2px;letter-spacing:1px}
  .bars{position:absolute;left:60px;right:60px;top:170px;height:300px;background:repeating-linear-gradient(90deg,#111 0 6px,#fff 6px 9px,#111 9px 11px,#fff 11px 17px,#111 17px 25px,#fff 25px 28px)}
  .note{position:absolute;left:60px;bottom:50px;font-size:26px;color:#334155}
</style></head><body><div class="card">
  <div class="band">DRIVER LICENSE · SAMPLE</div>
  ${side === 'front' ? `
  <div class="photo"><div class="head"></div><div class="body"></div></div>
  <div class="f" style="top:140px"><span class="k">DL NO</span>S1234 56789 01234</div>
  <div class="f" style="top:225px"><span class="k">NAME</span>AVERY, JORDAN</div>
  <div class="f" style="top:310px"><span class="k">ADDRESS</span>12 SAMPLE ST, NEWARK NJ 07102</div>
  <div class="f" style="top:395px"><span class="k">DOB</span>04/12/1990</div>
  <div class="f" style="top:395px;left:640px"><span class="k">EXPIRES</span>04/12/2030</div>
  <div class="note">Made-up example for a video. Not a real document.</div>` : `
  <div class="bars"></div>
  <div class="note">SAMPLE · barcode is decorative</div>`}
  <div class="stamp">SAMPLE</div>
</div></body></html>`;

let PLUGINS = [];
const pluginList = (connected) => PLUGINS.map((p) => (p.platformId === 'hqrental' && connected
  ? { ...p, isConfigured: true, region: 'americas', pollIntervalMinutes: null, syncVehicles: true,
    secretsPresent: { ...p.secretsPresent, tenantToken: true, userToken: true } }
  : { ...p, isConfigured: false, connected: false,
    secretsPresent: Object.fromEntries(Object.keys(p.secretsPresent || {}).map((k) => [k, false])) }));

function labeller(lang) {
  let bundle = {};
  try {
    const raw = require('child_process').execFileSync('git', ['-C', OWNER_WEB, 'show', `origin/dev:src/locales/${lang}/common.json`],
      { encoding: 'utf8', maxBuffer: 64 << 20 });
    bundle = JSON.parse(raw);
  } catch (e) { throw new Error(`cannot read origin/dev locales for ${lang}: fetch aegis-owner-web first`); }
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
  // Staged people and places are made up and must be read: un-blur them.
  const staged = /Jordan|Avery|JORDAN|AVERY|Casey|Lin\b|Morgan|Reyes|Taylor|Brooks|example\.com|\+1201555|201555|\(201\) 555|Sample St|SAMPLE ST|Newark|S1234|07102|yourcompany@|Your Company|HQ Rental|hqrental|Americas|1990|2030/;
  Array.from(document.querySelectorAll('*'))
    .filter((el) => staged.test(el.textContent || '') || staged.test(el.value || ''))
    .filter((el) => (el.textContent || '').length < 400)
    .forEach((el) => {
      for (let n = el; n && n !== document.body; n = n.parentElement) {
        n.classList.forEach((c) => { if (/pii|blur/i.test(c)) n.classList.remove(c); });
        if (n.style && n.style.filter) n.style.filter = '';
      }
    });
  document.querySelectorAll('input').forEach((el) => {
    if (staged.test(el.value || '')) {
      for (let n = el; n && n !== document.body; n = n.parentElement) {
        n.classList.forEach((c) => { if (/pii|blur/i.test(c)) n.classList.remove(c); });
        if (n.style && n.style.filter) n.style.filter = '';
      }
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
const hideToasts = async (page) => {
  await page.evaluate(() => document.querySelectorAll('[role="status"]').forEach((el) => {
    const box = el.closest('div[style]'); (box || el).style.visibility = 'hidden';
  }));
};
const waitToasts = async (page) => { await sleep(4500); await hideToasts(page); };
const settle = (ms) => async () => { await sleep(ms); };

// ------------------------------------------------------------------ steps

const LIC_FRONT = path.join(SHOTS, '_demo', 'licence-sample-front.png');
const LIC_BACK = path.join(SHOTS, '_demo', 'licence-sample-back.png');

const uploadLicence = async (page) => {
  const inputs = await page.$$('div[role="dialog"] input[type="file"], .fixed input[type="file"]');
  const files = [];
  for (const h of inputs) {
    const cap = await h.evaluate((el) => el.getAttribute('capture'));
    if (!cap) files.push(h);
  }
  const use = files.length >= 2 ? files : inputs;
  if (use.length < 2) throw new Error(`licence inputs: ${inputs.length}`);
  await use[0].uploadFile(LIC_FRONT);
  await sleep(3500);
  await use[use.length > 2 ? 2 : 1].uploadFile(LIC_BACK);
  await sleep(3500);
};
const typeInto = (selector, value) => async (page) => {
  const el = (await page.$$(selector)).pop();
  if (!el) throw new Error(`no ${selector}`);
  await el.click({ clickCount: 3 });
  await el.type(value, { delay: 15 });
  await sleep(400);
};
const typeByLabel = (labelText, value) => async (page) => {
  const handle = await page.evaluateHandle((l) => {
    const norm = (t) => (t || '').replace(/\s+/g, ' ').trim().toLowerCase();
    const lab = Array.from(document.querySelectorAll('label')).filter((n) => n.getClientRects().length)
      .find((n) => norm(n.textContent).startsWith(norm(l)));
    if (!lab) return null;
    for (let box = lab.parentElement; box; box = box.parentElement) {
      const input = box.querySelector('input:not([type="checkbox"])');
      if (input) return input;
    }
    return null;
  }, labelText);
  const el = handle.asElement();
  if (!el) throw new Error(`no input for "${labelText}"`);
  await el.click({ clickCount: 3 });
  await el.type(value, { delay: 10 });
  await sleep(400);
};
const pickOption = (value) => async (page) => {
  const ok = await page.evaluate((v) => {
    const sel = Array.from(document.querySelectorAll('select')).filter((s) => s.getClientRects().length)
      .find((s) => Array.from(s.options).some((o) => o.value === v));
    if (!sel) return false;
    const setter = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value').set;
    setter.call(sel, v);
    sel.dispatchEvent(new Event('change', { bubbles: true }));
    return true;
  }, value);
  if (!ok) throw new Error(`no select with ${value}`);
  await sleep(1500);
};

// ------------------------------------------------------------------ screens

function screens(L) {
  const addDriver = L('usersPage.addDriver', 'Add Driver');
  const next = L('wizard.buttons.next', 'Next');
  const create = L('modals.driverWizard.submitButton', 'Create Driver');
  const front = L('wizard.license.frontLabel', 'Front Side');
  const back = L('wizard.license.backLabel', 'Back Side');
  const addIntegration = L('pluginsSettings.ownerBooking.addIntegration', 'Add integration');
  const verify = L('pluginsSettings.ownerBooking.verify', 'Verify');
  const syncNow = L('pluginsSettings.ownerBooking.syncNow', 'Sync now');
  const remove = L('pluginsSettings.ownerBooking.remove', 'Remove');
  const openWizard = [clickButton(`^${esc(addDriver)}$`), settle(1500)];
  const toInfo = [...openWizard, uploadLicence, clickButton(`^${esc(next)}`), settle(2000)];
  const fillContact = [typeInto('div[role="dialog"] input[type="email"], .fixed input[type="email"]', 'jordan.avery@example.com'),
    typeInto('div[role="dialog"] input[type="tel"], .fixed input[type="tel"]', '2015550177')];
  const toReview = [...toInfo, ...fillContact, clickButton(`^${esc(next)}`), settle(1500)];
  const dlg = 'div[role="dialog"], div.fixed div.bg-white.rounded-lg, div.fixed div.bg-white.rounded-xl';

  const drivers = [['add', addDriver, 'btn'], ['invite', L('usersPage.inviteDriver', 'Invite Driver'), 'btn'], ['table', 'table', 'tag']];
  const scan = [['dlg', dlg, 'tag'], ['front', front, 'label'], ['back', back, 'label'], ['next', next, 'btn'],
    ['ok', 'div.bg-green-50, .text-green-700', 'tags'], ['wedge', L('wizard.scan.wedgeOpen', 'Use a USB license scanner'), 'btn'],
    ['imgs', 'div[role="dialog"] img, div.fixed img', 'tags']];
  const info = [['dlg', dlg, 'tag'], ['personal', L('wizard.personal.title', 'Personal Information'), 'text'],
    ['email', 'div.fixed input[type="email"], div[role="dialog"] input[type="email"]', 'tag'],
    ['phone', 'div.fixed input[type="tel"], div[role="dialog"] input[type="tel"]', 'tag'],
    ['licence', L('wizard.license.infoTitle', 'Driver License Information'), 'text'],
    ['address', L('wizard.license.addressTitle', 'Address Information'), 'text'], ['next', next, 'btn']];
  const review = [['dlg', dlg, 'tag'], ['create', create, 'btn']];
  const list = [['row', 'Jordan', 'row'], ['add', addDriver, 'btn']];

  const plugTab = [['select', 'select', 'tag'], ['tab', L('pluginsPage.tabBooking', 'Booking Plugins'), 'btn'],
    ['menu', 'a[href="/admin/settings"]', 'tag'], ['summary', 'p.text-sm.text-gray-600', 'tag']];
  const card = [['card', 'div.border-blue-300', 'tag'], ['region', 'div.border-blue-300 select', 'tag'],
    ['tenant', 'Tenant Token', 'label'], ['user', 'User Token', 'label'], ['optional', 'Brand Id', 'label'],
    ['add', addIntegration, 'btn']];
  const saved = [['card', 'div.border-blue-200', 'tag'], ['verify', verify, 'btn'], ['sync', syncNow, 'btn'], ['remove', remove, 'btn'],
    ['notice', 'div.border-blue-200 div.bg-white.border-blue-100', 'tag'], ['ok', 'div.border-blue-200 .text-green-700, div.border-blue-200 .bg-green-50', 'tags']];
  const addHq = [pickOption('hqrental'), settle(800)];
  const fillHq = [pickOption('americas'), typeByLabel('Tenant Token', 'demo-tenant-token-0000-video'),
    typeByLabel('User Token', 'demo-user-token-0000-video')];

  return [
    { name: 'dr-01-drivers', url: '/users', steps: [], measure: drivers },
    { name: 'dr-02-scan-empty', url: '/users', steps: openWizard, measure: scan },
    { name: 'dr-03-scan-done', url: '/users', steps: [...openWizard, uploadLicence], measure: scan },
    { name: 'dr-04-info', url: '/users', steps: [...toInfo, ...fillContact], measure: info },
    { name: 'dr-05-review', url: '/users', steps: toReview, measure: review },
    { name: 'dr-06-created', url: '/users', steps: [...toReview, clickButton(`^${esc(create)}`), settle(3000)], measure: list },
    { name: 'bp-01-tab', url: '/admin/settings', steps: [settle(1000)], measure: plugTab },
    { name: 'bp-02-add', url: '/admin/settings', steps: addHq, measure: card },
    { name: 'bp-03-filled', url: '/admin/settings', steps: [...addHq, ...fillHq], measure: card },
    { name: 'bp-04-saved', url: '/admin/settings',
      steps: [...addHq, ...fillHq, clickButton(`^${esc(addIntegration)}$`), settle(2500), clickButton(`^${esc(verify)}$`), settle(2000)],
      measure: saved },
  ];
}

// ------------------------------------------------------------------ run

(async () => {
  if (!fs.existsSync(PLUGINS_FILE)) throw new Error(`missing ${PLUGINS_FILE}: the booking-plugin list of dev`);
  PLUGINS = JSON.parse(fs.readFileSync(PLUGINS_FILE, 'utf8')).filter((p) => p.family === 'fleetmgmt' || p.platformId === 'turo');

  const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${CDP_PORT}`, defaultViewport: VIEWPORT, protocolTimeout: 600000 });
  const page = await browser.newPage();
  await page.setViewport(VIEWPORT);
  page.setDefaultNavigationTimeout(60000);
  page.on('dialog', (d) => d.dismiss().catch(() => {}));

  // The SAMPLE licence, drawn.
  fs.mkdirSync(path.dirname(LIC_FRONT), { recursive: true });
  for (const [side, file] of [['front', LIC_FRONT], ['back', LIC_BACK]]) {
    await page.setViewport({ width: 1100, height: 720, deviceScaleFactor: 2 });
    await page.setContent(licenceHtml(side), { waitUntil: 'load' });
    await (await page.$('.card')).screenshot({ path: file });
  }
  await page.setViewport(VIEWPORT);

  const failures = [];
  const boxesFile = path.join(SHOTS, '_dh_boxes.json');
  const boxes = fs.existsSync(boxesFile) ? JSON.parse(fs.readFileSync(boxesFile, 'utf8')) : {};

  await page.goto(`${BASE}/dashboard`, { waitUntil: 'domcontentloaded' });
  await sleep(1500);
  const saved = await page.evaluate(() => ({ auth: localStorage.getItem('aegis-auth-storage'), app: localStorage.getItem('aegis-app-storage') }));
  if (!saved.auth || !JSON.parse(saved.auth).state?.token) throw new Error('nobody is signed in on dev-owner in this Chrome');

  let current = null;
  const answered = [];
  const blocked = [];
  await page.setRequestInterception(true);
  page.on('request', (req) => {
    const url = req.url(); const m = req.method();
    const p = url.split('?')[0];
    const json = (body, status = 200) => req.respond({ status, contentType: 'application/json', body: JSON.stringify(body) }).catch(() => {});
    const note = () => answered.push(`${m} ${p}`);
    if (current) {
      if (m === 'GET' && /\/Users\/get-owner-users\//i.test(p)) {
        const items = current.created ? [JORDAN, ...DRIVERS] : DRIVERS;
        return json({ result: { items, totalCount: items.length, page: 1, pageSize: 25 }, reason: 0 });
      }
      if (m === 'GET' && /\/Users\/get-unbooked-drivers/i.test(p)) return json({ result: { items: [], totalCount: 0, page: 1, pageSize: 25 }, reason: 0 });
      if (m === 'POST' && /\/license\/analyze-driver-license$/i.test(p)) { note(); return json({ success: true, data: LIC }); }
      if (m === 'POST' && /\/license\/parse-license-barcode$/i.test(p)) { note(); return json({ success: true, data: LIC }); }
      if (m === 'GET' && /\/license\/check-duplicate$/i.test(p)) return json({ exists: false });
      if (m === 'POST' && /\/RegistrationLinkRequest\/create-user-with-driver-license$/i.test(p)) {
        note(); current.created = true;
        return json({ result: { data: { id: JORDAN.id, email: JORDAN.email } }, reason: 0 });
      }
      if (m === 'GET' && /\/owners\/[^/]+\/booking-plugins$/i.test(p)) return json(pluginList(!!current.connected));
      if (m === 'PUT' && /\/owners\/[^/]+\/booking-plugins\/hqrental$/i.test(p)) { note(); current.connected = true; return json({ ok: true }); }
      if (m === 'POST' && /\/owners\/[^/]+\/booking-plugins\/hqrental\/verify$/i.test(p)) {
        note(); return json({ success: true, accountInfoSummary: 'HQ Rental Software: Your Company' });
      }
    }
    // Reads that happen to be POSTs: let them through.
    if (m === 'POST' && /\/api\/(Cars\/AllCarList|TollPayment\/get-successful-payments)$/i.test(p)) return req.continue().catch(() => {});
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
      current = s; s.created = false; s.connected = false;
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
        try { fs.writeFileSync(path.join(SHOTS, '_demo', `_fail-${lang}-${s.name}.png`), await page.screenshot()); } catch (e) { /* ignore */ }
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
  if (answered.length) console.log(`\nWrites answered in the browser (nothing sent):\n  ${answered.slice(0, 30).join('\n  ')}`);
  if (blocked.length) console.log(`\nWrites blocked (nothing saved):\n  ${blocked.slice(0, 20).join('\n  ')}`);
  console.log(`\nDone. ${failures.length ? 'Failures: ' + JSON.stringify(failures) : 'all captured'}`);
  await page.close().catch(() => {});
  await browser.disconnect();
})().catch((e) => { console.error('FATAL', e); process.exit(1); });
