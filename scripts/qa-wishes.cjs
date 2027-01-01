// Pre-publish QA gate for the wish system (stands in for CI while GitHub Actions is unavailable).
// Usage: npm run check && node scripts/qa-wishes.cjs   → exits 1 on any failure.
// Checks every wish page at 390px and 1280px: no JS errors, site header, no horizontal scroll, >=15 wishes,
// WhatsApp links carry UTM tags, poster image exists, calendar file exists and parses; then functional tests:
// personalised link (?to=&from=), noindex on it, countdown, copy link, seasonal home banner, hub ItemList.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '..'), SITE = path.join(ROOT, '_site');
const T = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.ics': 'text/calendar', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  let f = path.join(SITE, decodeURIComponent(q.url.split('?')[0]));
  if (fs.existsSync(f + '.html')) f += '.html'; else if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(+process.env.QA_PORT || 8122);
const B = 'http://localhost:' + (+process.env.QA_PORT || 8122);
const fails = []; const bad = (m) => { fails.push(m); };
const pages = [];
for (const l of ['', 'hi/', 'bn/']) for (const f of fs.readdirSync(path.join(SITE, l || '.')))
  if (/-wishes\.html$/.test(f)) pages.push('/' + l + f.replace('.html', ''));
(async () => {
  const b = await chromium.launch();
  for (const w of [390, 1280]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.route(u => !u.href.startsWith(B), r => r.abort());
    let errs = []; p.on('pageerror', e => errs.push(e.message));
    for (const u of pages) {
      errs = [];
      await p.goto(B + u, { waitUntil: 'load' });
      const r = await p.evaluate(() => ({
        hdr: !!document.querySelector('header, .navbar'), sw: document.documentElement.scrollWidth, vw: innerWidth,
        wishes: document.querySelectorAll('.ng-wish').length, wa: document.querySelectorAll('.ng-wa').length,
        utm: [...document.querySelectorAll('.ng-wa')].every(a => a.href.includes('utm_source%3Dwhatsapp')),
        ics: (document.querySelector('.wp-ics') || {}).getAttribute ? document.querySelector('.wp-ics').getAttribute('href') : null,
        drawn: !document.getElementById('wcCanvas').hidden }));
      const tag = `${u} @${w}`;
      if (errs.length) bad(`${tag}: JS errors ${errs.join(' | ')}`);
      if (!r.hdr) bad(`${tag}: site header missing (theme pipeline skipped?)`);
      if (r.sw > r.vw + 1) bad(`${tag}: horizontal scroll ${r.sw}>${r.vw}`);
      if (r.wishes < 15 || r.wa !== r.wishes) bad(`${tag}: wishes ${r.wishes}, WhatsApp links ${r.wa}`);
      if (!r.utm) bad(`${tag}: WhatsApp link without UTM`);
      if (!r.drawn) bad(`${tag}: card canvas never drawn`);
      if (w === 390) {
        const html = fs.readFileSync(path.join(SITE, u + '.html'), 'utf8'); const pm = html.match(/id="wcPoster"[^>]*src="([^"]+)"|src="([^"]+)"[^>]*id="wcPoster"/);
        r.poster = pm && (pm[1] || pm[2]);
        // Analytics + strategic internal links on every wish page
        if (!/googletagmanager\.com\/gtag\/js\?id=G-YHX88MXWW4/.test(html) || !/gtag\('config', *'G-YHX88MXWW4'/.test(html)) bad(`${tag}: GA4 tag missing`);
        const body = html.slice(html.indexOf('<h1'), html.indexOf('<footer'));
        const calc = new Set((body.match(/href="\/[^"#?]*"/g) || []).map(x => x.slice(6, -1)).filter(x => !/-wishes$|\/wishes$|^\/(hi\/|bn\/)?$|^\/res\/|editorial/.test(x)));
        if (calc.size < 6) bad(`${tag}: only ${calc.size} calculator links`);
        if (!/class="wp-tools"/.test(html) || !/class="wp-occtip"/.test(html) || !/id="wcNext"/.test(html)) bad(`${tag}: calculator blocks missing`);
        // Occasion money tip: after the card maker (never above it or inside it), before the first wish section, 1-2 same-language links that exist
        const ot = html.indexOf('class="wp-occtip"'), otEnd = html.indexOf('</aside>', ot), lp = (u.match(/^\/(hi|bn)\//) || [, ''])[1];
        if (!(ot > html.indexOf('id="ng-wish-cfg"') && ot < html.indexOf('id="w1"'))) bad(`${tag}: money tip card not right after the card maker`);
        const otl = (html.slice(ot, otEnd).match(/href="([^"]+)"/g) || []).map(x => x.slice(6, -1));
        if (otl.length < 1 || otl.length > 2) bad(`${tag}: money tip card has ${otl.length} links`);
        for (const l of otl) if ((lp ? !l.startsWith('/' + lp + '/') : /^\/(hi|bn)\//.test(l)) || !fs.existsSync(path.join(SITE, l.slice(1) + '.html'))) bad(`${tag}: money tip link ${l} missing or wrong language`);
        if (!r.poster || !fs.existsSync(path.join(SITE, r.poster))) bad(`${tag}: sample card image missing ${r.poster}`);
        const ics = r.ics && path.join(SITE, r.ics);
        const evergreen = /\/(birthday|anniversary)-wishes$/.test(u) || !/wcCount/.test(html);
        if (evergreen) { if (r.ics) bad(`${tag}: evergreen page should not offer a calendar file`); }
        else if (!ics || !fs.existsSync(ics)) bad(`${tag}: calendar file missing`);
        else { const t = fs.readFileSync(ics, 'utf8'); if (!/^BEGIN:VCALENDAR\r\n[\s\S]*BEGIN:VEVENT[\s\S]*END:VCALENDAR\r\n$/.test(t) || t.split('\r\n').some(x => Buffer.byteLength(x) > 75)) bad(`${tag}: calendar file malformed`); }
      }
    }
    await p.close();
  }
  // Functional tests
  const ctx = await b.newContext({ viewport: { width: 390, height: 900 } });
  await ctx.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: B });
  const p = await ctx.newPage(); await p.route(u => !u.href.startsWith(B), r => r.abort());
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(B + '/hi/diwali-wishes?to=%3Cb%3ERiya&from=Amit&w=2', { waitUntil: 'load' });
  const g = await p.evaluate(() => ({ greet: document.getElementById('wcGreet').hidden ? null : document.querySelector('#wcGreet b').textContent,
    robots: document.querySelector('meta[name=robots]').content, canon: document.querySelector('link[rel=canonical]').href,
    name: document.getElementById('wcName').value, to: document.getElementById('wcTo').value, wish: document.getElementById('wcWish').value,
    injected: !!document.querySelector('#wcGreet b *') }));
  if (!g.greet || !g.greet.includes('Riya') || !g.greet.includes('Amit')) bad('personal link: greeting not shown ' + JSON.stringify(g));
  if (g.injected) bad('personal link: HTML injected into greeting');
  if (!/noindex/.test(g.robots)) bad('personal link: not noindex');
  if (/\?/.test(g.canon)) bad('personal link: canonical has query');
  if (g.name !== 'Amit' || g.to !== 'bRiya' && g.to !== 'Riya' && !g.to.includes('Riya') || g.wish !== '2') bad('personal link: form not prefilled ' + JSON.stringify(g));
  // Navigation: picker has every wish, sticky chips, use-on-card focus + back, phone dock
  await p.goto(B + '/bn/durga-puja-wishes', { waitUntil: 'load' });
  const nv = await p.evaluate(() => ({ opts: document.querySelectorAll('#wcWish option').length, wishes: document.querySelectorAll('.ng-wish').length,
    sticky: getComputedStyle(document.querySelector('.wp-jump')).position }));
  if (nv.opts !== nv.wishes) bad(`nav: picker has ${nv.opts} options for ${nv.wishes} wishes`);
  if (nv.sticky !== 'sticky') bad('nav: chip bar is not sticky');
  await p.locator('.ng-wish').nth(15).locator('.ng-use').click(); await p.waitForTimeout(1500);
  const uc = await p.evaluate(() => ({ focus: document.activeElement.id, back: !document.getElementById('wcBack').hidden, live: document.getElementById('wcLive').textContent }));
  if (uc.focus !== 'wcCanvas' || !uc.back || !uc.live) bad('nav: use-on-card focus/back/announce ' + JSON.stringify(uc));
  await p.click('#wcBack'); await p.waitForTimeout(1200);
  if (!(await p.evaluate(() => document.activeElement.classList.contains('ng-use')))) bad('nav: back-to-wish did not restore focus');
  await p.locator('#wcStyles').scrollIntoViewIfNeeded(); await p.waitForTimeout(500);
  if (!(await p.evaluate(() => document.getElementById('wcDock').classList.contains('is-on')))) bad('nav: phone dock not shown while editing');
  await p.locator('.wp-stage').scrollIntoViewIfNeeded(); await p.waitForTimeout(500);
  if (await p.evaluate(() => document.getElementById('wcDock').classList.contains('is-on'))) bad('nav: dock still shown with preview visible');
  await p.goto(B + '/diwali-wishes', { waitUntil: 'load' });
  const cd = await p.evaluate(() => { const c = document.getElementById('wcCount'); return c.hidden ? null : c.textContent; });
  if (!cd) bad('countdown chip not shown on /diwali-wishes');
  await p.locator('.ng-copy').first().click(); await p.waitForTimeout(200);
  const clip = await p.evaluate(() => navigator.clipboard.readText());
  if (!/utm_source=copy/.test(clip)) bad('copy text missing tracked link');
  for (const h of ['/', '/hi/', '/bn/']) {
    await p.goto(B + h, { waitUntil: 'load' });
    const s = await p.evaluate(() => { const a = document.getElementById('ngSeason'); return a && a.getAttribute('href'); });
    if (!s || !/wishes/.test(s)) bad(`home ${h}: seasonal banner missing`);
  }
  await p.goto(B + '/wishes', { waitUntil: 'load' });
  const il = await p.evaluate(() => [...document.querySelectorAll('script[type="application/ld+json"]')].some(s => /"ItemList"/.test(s.textContent)));
  if (!il) bad('hub: ItemList schema missing');
  if (errs.length) bad('functional pages JS errors: ' + errs.join(' | '));
  await b.close(); srv.close();
  console.log(`qa-wishes: ${pages.length} pages × 2 widths + functional tests: ${fails.length ? fails.length + ' FAILED' : 'all passed'}`);
  fails.slice(0, 40).forEach(f => console.log('  ✗ ' + f));
  process.exit(fails.length ? 1 : 0);
})();
