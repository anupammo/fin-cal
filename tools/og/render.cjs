// Render Nivesguru share images (1200x630 PNG) from tools/og/template.html.
//   node tools/og/render.cjs jobs.json
// jobs.json: [{ "out": "/abs/path.png", "spec": {...} }, ...]  (written by tools/page-generator/og_images.py)
// Prints one JSON line per job: {"out":..., "ok":true, "title":..., "support":..., "fs":...}
// One browser, one page, many renders. Uses the pre-installed Playwright Chromium; no server, no network.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
    await page.goto('file://' + path.join(__dirname, 'template.html'));
    // Load every face before the first measurement, so text fitting never runs on a fallback font.
    await page.evaluate(async () => {
      const faces = [];
      for (const w of [500, 650, 700, 800]) {
        faces.push(document.fonts.load(`${w} 40px Inter`, 'Nivesguru 123'));
        faces.push(document.fonts.load(`${w} 40px NotoDeva`, 'कैलकुलेटर'));
        faces.push(document.fonts.load(`${w} 40px NotoBeng`, 'ক্যালকুলেটর'));
      }
      await Promise.all(faces);
      await document.fonts.ready;
    });
    let failed = 0;
    for (const job of jobs) {
      const res = await page.evaluate(spec => window.ngRender(spec), job.spec);
      await page.evaluate(async () => {
        await document.fonts.ready;
        await Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));
      });
      if (!res.ok) failed++;
      fs.mkdirSync(path.dirname(job.out), { recursive: true });
      await page.screenshot({ path: job.out, type: 'png', clip: { x: 0, y: 0, width: 1200, height: 630 } });
      process.stdout.write(JSON.stringify({ out: job.out, ...res }) + '\n');
    }
    if (failed) process.exitCode = 3;
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exit(1); });
