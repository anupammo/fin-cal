// Play Store screenshots (checklist g4): 8 screens x 3 languages, 1080x1920, caption band on top.
// Run from the repo root with the site served locally: npx serve -l 8098 -n .  then  node scripts/play-screenshots.cjs
// Uses a made-up demo family (no real data). Output: docs/screenshots/play/<lang>-<n>.png
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = 'http://localhost:8098';
const OUT = require('path').join(__dirname, '../docs/screenshots/play/');
fs.mkdirSync(OUT, { recursive: true });
const today = new Date(); const ym = (k) => { const d = new Date(today.getFullYear(), today.getMonth() - k, 1); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0'); };
const day = today.toISOString().slice(0, 10);
const back = (n) => { const d = new Date(today); d.setDate(d.getDate() - n); return d.toISOString().slice(0, 10); };
const checks = {}; for (let i = 0; i < 9; i++) checks[back(i)] = { log: true, budget: true, noimpulse: true };
const state = {
  v: 1, createdAt: back(40), family: { name: 'Sharma' },
  members: [{ id: 'a', name: 'Ravi', relation: 'Self', age: 34, income: 90000 }, { id: 'b', name: 'Priya', relation: 'Spouse', age: 31, income: 40000 }, { id: 'c', name: 'Anu', relation: 'Daughter', age: 4, income: 0 }],
  expenses: { housing: 25000, food: 15000, transport: 6000, bills: 5000, education: 4000, shopping: 6000, other: 4000 }, emi: 12000, costlyDebt: 0,
  liquid: 200000, investMonthly: 15000, assets: { epf: 600000, ppf: 150000, mf: 300000, fd: 100000 }, termCover: 10000000, healthCover: 500000,
  accounts: [], policies: [], loans: [], holdings: [], incomes: [], answers: {}, flags: {}, toolsUsed: {}, nudgeRead: {},
  goals: [{ id: 'g1', kind: 'education', name: "Anu's college", cost: 2500000, year: today.getFullYear() + 14, saved: 100000, monthly: 0 },
          { id: 'g2', kind: 'home', name: 'Home down payment', cost: 1500000, year: today.getFullYear() + 5, saved: 300000, monthly: 0 }],
  log: [{ id: 'l1', date: day, amount: 450, cat: 'food', member: 'b', note: 'Vegetables' }, { id: 'l2', date: day, amount: 1200, cat: 'transport', member: 'a', note: 'Fuel' }],
  checks, xp: { onboarded: 200 }, badges: { first: back(30), streak7: back(2) }, done: {}, tipsRead: {},
  scoreLog: { [ym(5)]: 38, [ym(4)]: 44, [ym(3)]: 49, [ym(2)]: 55, [ym(1)]: 61 },
  settings: { reminder: { enabled: true, hour: 20 } }
};
const CAP = {
  en: ["Know your family's money health in 2 minutes", 'A step-by-step plan in the right order', 'Will your money last? See the gap and the fix',
    'The SIP every family goal needs', 'Small daily habits, real rewards', 'Share your progress, not your numbers', 'New vs old tax regime in seconds', 'How much SIP for ₹1 crore?'],
  hi: ['2 मिनट में जानें, परिवार के पैसों की सेहत कैसी है', 'सही क्रम में, कदम-दर-कदम प्लान', 'रिटायरमेंट तक पैसा चलेगा? कमी और उसका हल देखें',
    'हर पारिवारिक लक्ष्य के लिए कितनी SIP', 'रोज़ की छोटी आदतें, असली इनाम', 'प्रगति शेयर करें, अपनी रकम नहीं', 'नई या पुरानी टैक्स व्यवस्था, सेकंडों में', '₹1 करोड़ के लिए कितनी SIP?'],
  bn: ['2 মিনিটে জানুন পরিবারের টাকাপয়সার স্বাস্থ্য', 'ঠিক ক্রমে, ধাপে ধাপে প্ল্যান', 'অবসরে টাকা টিকবে তো? ঘাটতি আর সমাধান দেখুন',
    'প্রতিটা পারিবারিক লক্ষ্যের জন্য কত SIP', 'রোজের ছোট অভ্যাস, সত্যিকারের পুরস্কার', 'অগ্রগতি শেয়ার করুন, টাকার অঙ্ক নয়', 'PPF, FD, SSY: সব হিসাব বাংলায়', '₹1 কোটির জন্য কত SIP?']
};
(async () => {
  const b = await chromium.launch(); const errs = [];
  for (const L of ['en', 'hi', 'bn']) {
    const pre = L === 'en' ? '' : L + '/';
    const ctx = await b.newContext({ viewport: { width: 360, height: 680 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, acceptDownloads: true, reducedMotion: 'reduce' });
    await ctx.route(/googletagmanager|googlesyndication|google-analytics|doubleclick|fundingchoices|pexels/, r => r.abort());
    await ctx.addInitScript(s => { localStorage.setItem('ng-hub-v1', s); localStorage.setItem('ng-theme', 'light');
      document.addEventListener('DOMContentLoaded', () => { const st = document.createElement('style'); st.textContent = '.hub-toasts{display:none!important}'; document.head.appendChild(st); }); }, JSON.stringify(state));
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(L + ' ' + e.message));
    const raw = [];
    const hub = async (hash, scrollSel) => {
      await p.goto(`${BASE}/${pre}money-hub#${hash}`, { waitUntil: 'load' }); await p.waitForSelector('.hub-head'); await p.waitForTimeout(900);
      await p.evaluate((sel) => { const e = sel && document.querySelector(sel); const nav = document.querySelector('.navbar.sticky-top, header .navbar, .navbar'); const off = nav && getComputedStyle(nav).position.match(/sticky|fixed/) ? nav.offsetHeight + 10 : 10; const top = (e || document.querySelector('#hub')).getBoundingClientRect().top + scrollY - off; scrollTo(0, top); }, scrollSel || null);
      await p.waitForTimeout(500); raw.push(await p.screenshot());
    };
    await hub('health', '.hub-view'); await hub('plan', '.hub-view'); await hub('tools/retirement', '.hub-tool-hero'); await hub('tools/lifestyle', '.hub-goals') ;
    await hub('today', '.hub-view');
    // 6: the report card image the hub makes
    await p.goto(`${BASE}/${pre}money-hub#health`); await p.waitForSelector('[data-action=report]');
    const [dl] = await Promise.all([p.waitForEvent('download'), p.click('[data-action=report]')]);
    const rp = OUT + '.report-' + L + '.png'; await dl.saveAs(rp); raw.push(fs.readFileSync(rp)); fs.unlinkSync(rp);
    // 7: income tax result
    if (L === 'bn') {   // no Bengali income tax page yet: show the Bengali PPF calculator instead
      await p.goto(`${BASE}/bn/ppf-calculator`, { waitUntil: 'load' }); await p.waitForTimeout(600);
      await p.evaluate(() => { const f0 = document.querySelector('form.ng-calc'); const e = (f0 && (f0.closest('.card') || f0)) || document.querySelector('main'); const nav = document.querySelector('.navbar'); scrollTo(0, e.getBoundingClientRect().top + scrollY - (nav ? nav.offsetHeight + 10 : 10)); });
    } else {
    await p.goto(`${BASE}/${pre}income-tax-calculator`, { waitUntil: 'load' }); await p.waitForTimeout(600);
    await p.evaluate(() => { const g = document.getElementById('gross'); if (g) { g.value = '1500000'; g.dispatchEvent(new Event('input', { bubbles: true })); } });
    await p.waitForTimeout(400); await p.evaluate(() => { const e = document.getElementById('boxNew'); scrollTo(0, e.getBoundingClientRect().top + scrollY - 140); });
    }
    await p.waitForTimeout(300); raw.push(await p.screenshot());
    // 8: goal SIP with the 1 crore preset
    await p.goto(`${BASE}/${pre}goal-sip-calculator`, { waitUntil: 'load' }); await p.waitForTimeout(400);
    const preset = await p.$('[data-preset="p1"], [data-p="p1"], #p1, button[data-preset]'); if (preset) await preset.click();
    await p.waitForTimeout(400); await p.evaluate(() => { const r = document.getElementById('sip'); const e = (r.closest('.card, .ng-result, .ng-kpi') || r); const nav = document.querySelector('.navbar'); scrollTo(0, e.getBoundingClientRect().top + scrollY - (nav ? nav.offsetHeight : 0) - 230); });
    await p.waitForTimeout(300); raw.push(await p.screenshot());
    await ctx.close();
    // compose: caption band + screenshot in a phone-like card, 360x640 CSS px at 3x = 1080x1920
    const cctx = await b.newContext({ viewport: { width: 360, height: 640 }, deviceScaleFactor: 3 });
    const cp = await cctx.newPage();
    for (let i = 0; i < raw.length; i++) {
      const img = 'data:image/png;base64,' + raw[i].toString('base64');
      const isCard = i === 5;
      await cp.setContent(`<!doctype html><html lang="${L}"><head><meta charset="utf-8"><style>
        body{margin:0;width:360px;height:640px;overflow:hidden;font-family:"Inter","Noto Sans Devanagari","Noto Sans Bengali","Noto Sans",system-ui,sans-serif;
          background:linear-gradient(160deg,#2848d6 0%,#3f51b5 55%,#5b6ee8 100%);color:#fff;display:flex;flex-direction:column;align-items:center}
        h1{font-size:${L === 'en' ? 25 : 24}px;line-height:1.3;font-weight:800;text-align:center;margin:26px 22px 18px;letter-spacing:-.01em}
        .ph{width:300px;flex:1;border-radius:26px 26px 0 0;overflow:hidden;background:#fff;box-shadow:0 18px 40px rgba(0,0,0,.35);border:6px solid #111;border-bottom:0}
        .ph img{width:100%;display:block}
        .card{width:300px;margin-top:6px;border-radius:18px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.35)} .card img{width:100%;display:block}
      </style></head><body><h1>${CAP[L][i]}</h1>${isCard ? `<div class="card"><img src="${img}"></div>` : `<div class="ph"><img src="${img}"></div>`}</body></html>`);
      await cp.waitForTimeout(150);
      await cp.screenshot({ path: OUT + `${L}-${i + 1}.jpg`, type: 'jpeg', quality: 90 });
    }
    await cctx.close();
    console.log(L, raw.length, 'screens');
  }
  console.log('errors', errs);
  await b.close();
})();
