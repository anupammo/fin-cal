// Share images (1200x630) for the wish pages. Items come from og_wishes.json, written by wire_wishes.py.
const { chromium } = require('playwright');
const fs = require('fs');
const font = 'file://' + require('path').resolve(__dirname, '../..') + '/assets/fonts/inter-var.woff2';
const items = JSON.parse(fs.readFileSync(__dirname + '/og_wishes.json', 'utf8'));
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [slug, t, s] of items) {
    const fs_ = t.length > 34 ? 56 : t.length > 28 ? 62 : t.length > 24 ? 72 : 80;
    await p.setContent(`<html><head><style>@font-face{font-family:Inter;src:url(${font})}
    body{margin:0;width:1200px;height:630px;font-family:Inter,sans-serif;position:relative;overflow:hidden;background:#fff}
    .a{position:absolute;left:-100px;top:-260px;width:1500px;height:470px;background:#ff9933;transform:rotate(-12deg)}
    .c{position:absolute;left:-100px;bottom:-260px;width:1500px;height:470px;background:#138808;transform:rotate(-12deg)}
    .card{position:absolute;left:70px;top:150px;width:1060px;height:385px;background:#fff;border-radius:28px;box-shadow:0 20px 50px rgba(0,0,0,.18);padding:56px 60px;box-sizing:border-box}
    .e{color:#000080;font-weight:800;font-size:28px;letter-spacing:2px}.h{color:#000080;font-weight:800;font-size:${fs_}px;margin:12px 0 18px;letter-spacing:-1px;white-space:nowrap}
    .s{color:#333;font-size:34px}.pill{display:inline-block;margin-top:30px;background:#138808;color:#fff;font-weight:700;font-size:28px;padding:12px 28px;border-radius:40px}</style></head>
    <body><div class="a"></div><div class="c"></div><div class="card"><div class="e">NIVESGURU</div><div class="h">${t}</div><div class="s">${s}</div><div class="pill">Free · nivesguru.in</div></div></body></html>`);
    await p.waitForTimeout(300);
    await p.evaluate(() => { const h = document.querySelector('.h'); let f = parseFloat(getComputedStyle(h).fontSize);
      while (h.scrollWidth > 940 && f > 40) { f -= 2; h.style.fontSize = f + 'px'; } });
    await p.screenshot({ path: `${require('path').resolve(__dirname, '../..')}/res/meta/${slug}.png` });
  }
  await b.close();
})();
