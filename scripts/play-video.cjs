// Play Store / social demo video (checklist g4, d5): ~30 s, 1080x1920, one per language, captions burned in.
// Records the real Money Hub with a made-up family (no real data), following the storyboard in docs/PLAY-STORE.md.
// Run from the repo root with the site served locally:  npx serve -l 8098 -n .   then   node scripts/play-video.cjs [en|hi|bn ...]
// Needs ffmpeg. Output: docs/video/demo-<lang>.mp4 (silent; add the voice-over from docs/LAUNCH-COMMS.md if wanted).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const BASE = process.env.BASE || 'http://localhost:8098';
const OUT = path.join(__dirname, '../docs/video/');
const TMP = path.join(require('os').tmpdir(), 'ng-video');
fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(TMP, { recursive: true });

const CAP = {
  en: ["How healthy is your family's money?", 'Answer a few questions. Get your score out of 100.', 'Follow the plan, one step at a time.',
    'See the SIP every goal needs.', 'Share progress with family, never your amounts.', 'Nivesguru. Free and private.'],
  hi: ['आपके परिवार के पैसों की सेहत कैसी है?', 'कुछ सवालों के जवाब दें, 100 में से स्कोर पाएँ।', 'प्लान के हिसाब से, एक-एक कदम।',
    'हर लक्ष्य के लिए कितनी SIP चाहिए, देखें।', 'परिवार के साथ प्रगति शेयर करें, रकम कभी नहीं।', 'Nivesguru: मुफ़्त और प्राइवेट।'],
  bn: ['আপনার পরিবারের টাকাপয়সার স্বাস্থ্য কেমন?', 'কয়েকটা প্রশ্নের উত্তর দিন, 100-র মধ্যে স্কোর পান।', 'প্ল্যান মেনে, এক এক ধাপ করে।',
    'প্রতিটা লক্ষ্যের জন্য কত SIP লাগবে, দেখুন।', 'পরিবারের সঙ্গে অগ্রগতি শেয়ার করুন, টাকার অঙ্ক কখনও নয়।', 'Nivesguru: বিনামূল্যে, আর একান্ত আপনার।']
};
const NAMES = { en: ['Ravi', 'Priya', 'Anu'], hi: ['रवि', 'प्रिया', 'अनु'], bn: ['রবি', 'প্রিয়া', 'অনু'] };
const FAMILY = { en: 'Sharma', hi: 'शर्मा', bn: 'শর্মা' };
const TAG = 'Free · Private · English · हिंदी · বাংলা';

// Caption bar drawn inside the page so Hindi and Bengali use the browser's fonts.
const CAPTION_JS = () => {
  const mk = () => {
    if (document.getElementById('ng-cap')) return;
    const d = document.createElement('div'); d.id = 'ng-cap';
    d.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:2147483647;padding:14px 16px 18px;background:rgba(0,59,122,.94);color:#fff;' +
      'font:700 19px/1.35 -apple-system,"Segoe UI",Roboto,"Noto Sans","Noto Sans Devanagari","Noto Sans Bengali",sans-serif;text-align:center;pointer-events:none';
    d.textContent = sessionStorage.getItem('ng-cap') || ''; document.body.appendChild(d);
    const st = document.createElement('style'); st.textContent = 'body{padding-bottom:120px!important}.hub-toasts{display:none!important}'; document.head.appendChild(st);
  };
  if (document.body) mk(); else document.addEventListener('DOMContentLoaded', mk);
};

async function one(b, L) {
  const pre = L === 'en' ? '' : L + '/';
  const ctx = await b.newContext({ viewport: { width: 360, height: 640 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, acceptDownloads: true });
  await ctx.route(/googletagmanager|googlesyndication|google-analytics|doubleclick|fundingchoices|pexels/, r => r.abort());
  await ctx.addInitScript(() => { try { localStorage.setItem('ng-theme', 'light'); } catch (e) { } });
  await ctx.addInitScript(CAPTION_JS);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  // Capture real device-pixel frames (1080x1920) with the DevTools screencast; Playwright's own video is only 360 px wide.
  const cdp = await ctx.newCDPSession(p), frames = [];
  cdp.on('Page.screencastFrame', f => { frames.push({ t: f.metadata.timestamp * 1000, data: f.data }); cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => { }); });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 92, maxWidth: 1080, maxHeight: 1920, everyNthFrame: 1 });
  const t0 = Date.now();
  const cap = async (i) => p.evaluate(t => { sessionStorage.setItem('ng-cap', t); const d = document.getElementById('ng-cap'); if (d) d.textContent = t; }, CAP[L][i]);
  const w = ms => p.waitForTimeout(ms);
  const top = async (sel) => p.evaluate(s => { const e = document.querySelector(s); if (!e) return; const nav = document.querySelector('.navbar'); scrollTo({ top: e.getBoundingClientRect().top + scrollY - (nav ? nav.offsetHeight + 8 : 8), behavior: 'smooth' }); }, sel);
  const next = () => p.click('.hub-wiz button[type=submit]');

  // 0–4 s: the wizard
  await p.goto(`${BASE}/${pre}money-hub`, { waitUntil: 'load' }); await cap(0);
  await p.waitForSelector('.hub-wiz'); const tStart = Date.now() - t0; await top('.hub-wiz'); await w(700);
  await p.type('#w_fam', FAMILY[L], { delay: 120 }); await w(900); await next();
  // 4–10 s: family, spends, savings, cover -> score
  await cap(1); await p.waitForSelector('.hub-mrow'); await top('.hub-wiz');
  const row = async (i, name, rel, age, inc) => {
    const r = p.locator('.hub-mrow').nth(i);
    await r.locator('[name=m_name]').fill(name); await r.locator('[name=m_rel]').selectOption({ index: rel });
    await r.locator('[name=m_age]').fill(String(age)); if (inc) await r.locator('[name=m_inc]').fill(String(inc));
  };
  await row(0, NAMES[L][0], 0, 34, 90000); await w(350); await p.click('[data-action=w-add]');
  await row(1, NAMES[L][1], 1, 31, 40000); await w(350); await p.click('[data-action=w-add]');
  await row(2, NAMES[L][2], 3, 4, 0); await w(700); await next();
  await p.waitForSelector('#w_e_housing'); await top('.hub-wiz');
  for (const [k, v] of [['housing', 25000], ['food', 15000], ['transport', 6000], ['bills', 5000]]) { const f = p.locator('#w_e_' + k); if (await f.count()) await f.fill(String(v)); }
  await w(500); await next();
  await p.waitForSelector('#w_liquid'); await p.fill('#w_liquid', '200000'); await p.fill('#w_investMonthly', '15000'); await w(400); await next();
  await p.waitForSelector('#w_termCover'); await p.fill('#w_termCover', '10000000'); await p.fill('#w_healthCover', '500000'); await w(400); await next();
  await p.waitForSelector('.hub-head'); await w(2300);
  // 10–16 s: plan, tick a step
  await cap(2); await p.click('[data-go=plan]'); await p.waitForSelector('[data-step]'); await top('.hub-view'); await w(1200);
  await top('[data-step]'); await w(700); await p.locator('[data-step]').first().click(); await w(2600);
  // 16–22 s: goal SIP calculator, ₹1 crore preset
  await cap(3); await p.goto(`${BASE}/${pre}goal-sip-calculator`, { waitUntil: 'load' }); await top('form, .ng-calc, main'); await w(900);
  const pr = p.locator('[data-preset]').first(); if (await pr.count()) { await pr.click(); }
  await w(900); await top('#result, .result, [aria-live]'); await w(2600);
  // 22–27 s: report card image
  await cap(4); await p.goto(`${BASE}/${pre}money-hub#health`, { waitUntil: 'load' }); await p.waitForSelector('[data-action=report]');
  await top('[data-action=report]'); await w(800);
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('[data-action=report]')]);
  const img = fs.readFileSync(await dl.path()).toString('base64');
  await p.setContent(`<body style="margin:0;background:#e9eef5;display:grid;place-items:center;min-height:100vh">
    <img src="data:image/png;base64,${img}" style="width:86%;border-radius:14px;box-shadow:0 12px 40px rgba(0,0,0,.25)"></body>`);
  await p.evaluate(CAPTION_JS); await cap(4); await w(3600);
  // 27–30 s: end card
  const icon = fs.readFileSync(path.join(__dirname, '../maskable_icon_x512.png')).toString('base64');
  await p.setContent(`<body style="margin:0;background:#0071e3;color:#fff;display:grid;place-items:center;min-height:100vh;text-align:center;
    font-family:-apple-system,'Segoe UI',Roboto,'Noto Sans','Noto Sans Devanagari','Noto Sans Bengali',sans-serif">
    <div><img src="data:image/png;base64,${icon}" style="width:128px;height:128px;border-radius:30px"><h1 style="font-size:38px;margin:18px 0 6px">Nivesguru</h1>
    <p style="font-size:18px;margin:0 0 4px">nivesguru.in/${pre}money-hub</p><p style="font-size:15px;opacity:.9">${TAG}</p></div></body>`);
  await p.evaluate(CAPTION_JS); await cap(5); await w(3300);
  const tEnd = Date.now() - t0;
  await cdp.send('Page.stopScreencast').catch(() => { }); await ctx.close();
  // Frames arrive only when the screen changes: hold each one until the next (concat demuxer durations).
  const start = t0 + tStart - 200, end = t0 + tEnd, dir = path.join(TMP, L); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
  const keep = frames.filter((f, i) => f.t >= start || (frames[i + 1] && frames[i + 1].t > start));
  let list = '';
  keep.forEach((f, i) => {
    const fn = path.join(dir, String(i).padStart(5, '0') + '.jpg'); fs.writeFileSync(fn, Buffer.from(f.data, 'base64'));
    const a = Math.max(f.t, start), z = keep[i + 1] ? keep[i + 1].t : end;
    list += `file '${fn}'\nduration ${Math.max(0.001, (z - a) / 1000).toFixed(3)}\n`;
  });
  list += `file '${path.join(dir, String(keep.length - 1).padStart(5, '0') + '.jpg')}'\n`;
  fs.writeFileSync(path.join(dir, 'list.txt'), list);
  const out = path.join(OUT, `demo-${L}.mp4`), dur = ((end - start) / 1000).toFixed(2);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(dir, 'list.txt'),
    '-vf', 'scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:white,fps=30', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20',
    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', out]);
  fs.rmSync(dir, { recursive: true, force: true });
  console.log(L, 'saved', out, dur + ' s', errs.length ? 'JS errors: ' + errs.join(' | ') : 'no JS errors');
}

(async () => {
  const langs = process.argv.slice(2).length ? process.argv.slice(2) : ['en', 'hi', 'bn'];
  const b = await chromium.launch();
  for (const L of langs) await one(b, L);
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
