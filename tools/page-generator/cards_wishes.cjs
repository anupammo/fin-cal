// Static sample-card images (1080x1080 WebP) for every wish page, so search engines can index a card image
// (canvas pixels are not crawlable). Renders each built page from _site and saves the first card.
// Usage (from repo root, after `npm run check` built _site):  node tools/page-generator/cards_wishes.cjs
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(__dirname, '../..'), SITE = path.join(ROOT, '_site');
const items = JSON.parse(fs.readFileSync(__dirname + '/cards_wishes.json', 'utf8'));
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]); let f = path.join(SITE, p);
  if (fs.existsSync(f + '.html')) f += '.html'; else if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(8121);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await p.route(u => !u.href.startsWith('http://localhost:8121'), r => r.abort());
  fs.mkdirSync(path.join(ROOT, 'res/wishes'), { recursive: true });
  let n = 0;
  for (const it of items) {
    await p.goto('http://localhost:8121' + it.url, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForFunction(() => { const c = document.getElementById('wcCanvas'); return c && !c.hidden; });
    await p.waitForTimeout(150);
    const data = await p.evaluate(() => { const c = document.getElementById('wcCanvas'); return c.toDataURL('image/webp', 0.8); });
    fs.writeFileSync(path.join(ROOT, it.out), Buffer.from(data.split(',')[1], 'base64')); n++;
  }
  console.log('wrote', n, 'sample cards'); await b.close(); srv.close();
})();
