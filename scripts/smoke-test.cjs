#!/usr/bin/env node
/* Launch-day smoke test (checklist d3 + d4). Run against the live site or a local copy:
 *   node scripts/smoke-test.cjs https://nivesguru.in
 *   node scripts/smoke-test.cjs http://localhost:8098        (after: npx serve -l 8098 -n .)
 * Checks: key pages in 3 languages, clean URLs and redirects, 404, ads.txt/robots/sitemap, cache headers,
 * Money Hub onboarding end to end, five calculators recalculate, and a returning visitor's service worker
 * updates to the version in serviceWorker.js. Exits 1 if anything fails. Needs Playwright (Chromium).
 */
const { chromium } = require('playwright');
const BASE = (process.argv[2] || 'https://nivesguru.in').replace(/\/$/, '');
const live = /^https:\/\/(www\.)?nivesguru\.in$/.test(BASE);
const results = [];
const ok = (name, pass, info) => { results.push({ name, pass, info }); console.log((pass ? '  ✓ ' : '  ✗ ') + name + (info ? '  — ' + info : '')); };

async function head(url, opts) {
  const r = await fetch(url, Object.assign({ redirect: 'manual' }, opts || {}));
  return { status: r.status, loc: r.headers.get('location'), cc: r.headers.get('cache-control') || '', type: r.headers.get('content-type') || '', text: opts && opts.body === false ? '' : await r.text() };
}

(async () => {
  console.log('Smoke test: ' + BASE + '\n\nPages and files');
  const pages = ['/', '/hi/', '/bn/', '/money-hub', '/hi/money-hub', '/bn/money-hub', '/income-tax-calculator', '/hi/income-tax-calculator',
    '/ppf-calculator', '/bn/ppf-calculator', '/systematic-investment-plan-sip-return-calculator', '/goal-sip-calculator', '/hi/goal-sip-calculator',
    '/fixed-deposit-fd-calculator', '/privacy-policy', '/offline'];
  for (const p of pages) {
    const r = await head(BASE + p);
    const title = (r.text.match(/<title>([^<]*)/) || [])[1] || '';
    ok('GET ' + p, r.status === 200 && /nivesguru/i.test(title + r.text.slice(0, 4000)), r.status + ' ' + title.slice(0, 60));
  }
  const nf = await head(BASE + '/no-such-page-' + Date.now());
  ok('Unknown URL gives the 404 page', nf.status === 404 && /404/.test(nf.text), String(nf.status));
  const htm = await head(BASE + '/ppf-calculator.html');
  // Vercel redirects .html to the clean URL; GitHub Pages serves the page, whose canonical tag names the clean URL.
  ok('/ppf-calculator.html points to the clean URL',
    ([301, 308].includes(htm.status) && /\/ppf-calculator$/.test(htm.loc || '')) ||
    (htm.status === 200 && /<link rel="canonical" href="https:\/\/nivesguru\.in\/ppf-calculator">/.test(htm.text)),
    htm.status + (htm.loc ? ' → ' + htm.loc : ' (canonical checked)'));
  if (live) {
    const www = await head('https://www.nivesguru.in/ppf-calculator');
    ok('www redirects to nivesguru.in', [301, 307, 308].includes(www.status) && /^https:\/\/nivesguru\.in\/ppf-calculator/.test(www.loc || ''), www.status + ' → ' + www.loc);
    // Some sandboxes proxy HTTPS only; skip rather than fail when plain http can't be reached from here.
    const http = await head('http://nivesguru.in/').catch(() => null);
    if (http) ok('http redirects to https', [301, 307, 308].includes(http.status) && /^https:/.test(http.loc || ''), http.status + ' → ' + http.loc);
    else console.log('  - http redirects to https  — skipped (plain http not reachable from this network)');
  }
  const ads = await head(BASE + '/ads.txt');
  ok('ads.txt has the AdSense line', ads.status === 200 && /google\.com, pub-1195438021979002, DIRECT, f08c47fec0942fa0/.test(ads.text));
  const robots = await head(BASE + '/robots.txt');
  ok('robots.txt allows crawling and names the sitemap', robots.status === 200 && /Sitemap:\s*https:\/\/nivesguru\.in\/sitemap\.xml/i.test(robots.text) && !/Disallow:\s*\/\s*$/m.test(robots.text));
  const sm = await head(BASE + '/sitemap.xml');
  const n = (sm.text.match(/<loc>/g) || []).length;
  ok('sitemap.xml lists the site', sm.status === 200 && n >= 180, n + ' URLs');
  const sw = await head(BASE + '/serviceWorker.js');
  const swVersion = (sw.text.match(/const VERSION = '([^']+)'/) || [])[1];
  // GitHub Pages sends max-age=600 for every file; browsers fetch the service worker script past the HTTP cache anyway.
  const swMaxAge = Number((sw.cc.match(/max-age=(\d+)/) || [])[1] || 0);
  ok('serviceWorker.js is cached for 10 minutes at most', sw.status === 200 && (!live || /no-cache/.test(sw.cc) || swMaxAge <= 600), (swVersion || '?') + ', cache-control: ' + (sw.cc || 'none (fine on a local server)'));
  const mf = await head(BASE + '/manifest.json');
  ok('manifest.json is served as JSON', mf.status === 200 && (() => { try { return JSON.parse(mf.text).start_url === '/'; } catch (e) { return false; } })());

  console.log('\nIn a browser');
  const b = await chromium.launch();
  const errors = [];
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const page = await ctx.newPage();
  page.on('pageerror', e => errors.push(page.url() + ': ' + e.message));

  // Money Hub onboarding, first visit
  await page.goto(BASE + '/money-hub', { waitUntil: 'domcontentloaded' });
  await page.waitForSelector('.hub-wiz', { timeout: 20000 });
  await page.fill('#w_fam', 'Smoke');
  await page.click('.hub-wiz button[type=submit]');
  await page.fill('.hub-mrow [name=m_name]', 'Test'); await page.fill('.hub-mrow [name=m_age]', '35'); await page.fill('.hub-mrow [name=m_inc]', '60000');
  for (let i = 0; i < 4; i++) await page.click('.hub-wiz button[type=submit]');
  const scored = await page.waitForSelector('.hub-score', { timeout: 15000 }).then(() => true, () => false);
  ok('Money Hub onboarding reaches the health score', scored);
  await page.reload({ waitUntil: 'domcontentloaded' });
  const kept = await page.waitForSelector('.hub-head', { timeout: 15000 }).then(() => true, () => false);
  ok('Money Hub keeps the family after a reload', kept);

  // five calculators: change an input, the result changes
  for (const p of ['/ppf-calculator', '/income-tax-calculator', '/systematic-investment-plan-sip-return-calculator', '/goal-sip-calculator', '/hi/fixed-deposit-fd-calculator']) {
    await page.goto(BASE + p, { waitUntil: 'load' });
    const changed = await page.evaluate(async () => {
      const inp = [...document.querySelectorAll('input[type=number], input[type=range]')].find(e => e.offsetParent);
      if (!inp) return 'no input';
      const main = document.querySelector('main') || document.body, before = main.innerText;
      const v = Number(inp.value || 0), mx = inp.max === '' ? Infinity : Number(inp.max);
      inp.value = String(!v ? 50000 : v * 1.25 > mx ? Math.round(v * 0.8) : Math.round(v * 1.25));   // step down when already at the maximum
      inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true }));
      await new Promise(r => setTimeout(r, 300));
      if (main.innerText === before) {          // calculators with a Calculate button
        const box = inp.closest('form, .card, section') || document;
        const btn = [...box.querySelectorAll('button, [type=submit]')].find(x => x.offsetParent && /calc|गणना|হিসাব|submit/i.test((x.textContent || '') + (x.getAttribute('onclick') || '') + x.type));
        if (btn) btn.click();
      }
      await new Promise(r => setTimeout(r, 400));
      return main.innerText !== before ? 'yes' : 'no';
    });
    ok('Calculator recalculates: ' + p, changed === 'yes', changed);
  }

  // returning visitor: the installed service worker must be the current one
  await page.goto(BASE + '/', { waitUntil: 'load' });
  const active = await page.evaluate(async () => {
    if (!('serviceWorker' in navigator)) return null;
    const reg = await navigator.serviceWorker.ready;
    await reg.update().catch(() => { });
    await new Promise(r => setTimeout(r, 1500));
    const keys = await caches.keys();
    return keys.join(',');
  });
  ok('Service worker installs and uses the current cache', !!active && !!swVersion && active.includes(swVersion), active || 'no service worker');
  ok('No JavaScript errors on the pages above', errors.length === 0, errors.slice(0, 3).join(' | '));
  await b.close();

  const failed = results.filter(r => !r.pass);
  console.log('\n' + (results.length - failed.length) + ' passed, ' + failed.length + ' failed');
  if (live) console.log('Returning visitors: open the site on a phone that visited before; it should show the new version on the second load at the latest.');
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
