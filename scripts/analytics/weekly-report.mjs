#!/usr/bin/env node
// Weekly growth data for nivesguru.in: pulls Google Analytics 4 and Search Console, writes a report and a KPI row.
//
// The weekly automatic run is the Google Apps Script version in tools/analytics-apps-script/ (no GitHub Actions needed;
// see docs/ANALYTICS-AUTOMATION.md). This Node version gives the same report from any computer with a service-account
// key. Never commit its output to fin-cal: the repo is public. It prints only counts.
//
// Environment:
//   GOOGLE_SA_KEY    service-account JSON key (Viewer on the GA4 property, user on the Search Console property)
//   GA4_PROPERTY_ID  numeric GA4 property id (Admin → Property details), not the G-XXXX measurement id
//   GSC_SITE         Search Console property, default "sc-domain:nivesguru.in" (use "https://nivesguru.in/" for a URL-prefix property)
//   DATA_DIR         where to write, default ./analytics-data
//   REPORT_DATE      optional YYYY-MM-DD to treat as "today" (for re-runs)
// Output in DATA_DIR: reports/<date>.md, raw/<date>.json, latest.md, kpi-log.csv (one row appended per run).
//
// No npm dependencies: the OAuth token is a service-account JWT signed with node:crypto.

import { createSign } from 'node:crypto';
import { mkdirSync, writeFileSync, existsSync, appendFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const TARGET_VISITS_PER_DAY = 8500;
const OAUTH = process.env.OAUTH_URL || 'https://oauth2.googleapis.com/token';
const GA = process.env.GA_API || 'https://analyticsdata.googleapis.com';
const SC = process.env.GSC_API || 'https://www.googleapis.com';
const DATA_DIR = process.env.DATA_DIR || 'analytics-data';
const SITE = process.env.GSC_SITE || 'sc-domain:nivesguru.in';
const PROP = (process.env.GA4_PROPERTY_ID || '').trim();

function fail(msg) { console.error('analytics: ' + msg); process.exit(1); }
if (!process.env.GOOGLE_SA_KEY) fail('GOOGLE_SA_KEY is not set (add the service-account JSON as a repository secret).');
if (!/^\d+$/.test(PROP)) fail('GA4_PROPERTY_ID must be the numeric property id, e.g. 123456789.');
let SA; try { SA = JSON.parse(process.env.GOOGLE_SA_KEY); } catch (e) { fail('GOOGLE_SA_KEY is not valid JSON.'); }

// ---------- dates ----------
const DAY = 864e5;
const today = process.env.REPORT_DATE ? new Date(process.env.REPORT_DATE + 'T00:00:00Z') : new Date(new Date().toISOString().slice(0, 10) + 'T00:00:00Z');
const iso = d => d.toISOString().slice(0, 10);
const back = n => iso(new Date(today - n * DAY));
// Search Console data settles after ~3 days; GA4 after ~1. Use the same 7-day windows for both so they line up.
const W = { end: back(3), start: back(9), prevEnd: back(10), prevStart: back(16), trendStart: back(58) };

// ---------- auth ----------
const b64u = s => Buffer.from(s).toString('base64url');
async function token() {
  const now = Math.floor(Date.now() / 1000);
  const head = b64u(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const claim = b64u(JSON.stringify({ iss: SA.client_email, scope: 'https://www.googleapis.com/auth/analytics.readonly https://www.googleapis.com/auth/webmasters.readonly',
    aud: OAUTH, iat: now, exp: now + 3600 }));
  const sig = createSign('RSA-SHA256').update(head + '.' + claim).sign(SA.private_key, 'base64url');
  const r = await fetch(OAUTH, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: head + '.' + claim + '.' + sig }) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok || !j.access_token) fail('Google sign-in failed (' + r.status + ' ' + (j.error || '') + '). Check the key in GOOGLE_SA_KEY.');
  return j.access_token;
}
let AT;
async function post(url, body, what) {
  const r = await fetch(url, { method: 'POST', headers: { authorization: 'Bearer ' + AT, 'content-type': 'application/json' }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) {
    const m = (j.error && (j.error.status || j.error.message)) || r.status;
    const hint = r.status === 403 ? ' The service account needs access: GA4 Admin → Property access management (Viewer), or Search Console → Settings → Users and permissions.' : '';
    fail(what + ' request failed: ' + m + '.' + hint);
  }
  return j;
}

// ---------- GA4 ----------
const ga = body => post(`${GA}/v1beta/properties/${PROP}:runReport`, body, 'GA4');
const rows = (rep, nd) => (rep.rows || []).map(r => ({ d: r.dimensionValues.map(x => x.value).slice(0, nd), m: r.metricValues.map(x => +x.value) }));
const range = (a, b) => ({ startDate: a, endDate: b });
async function ga4() {
  const daily = await ga({ dateRanges: [range(W.trendStart, W.end)], dimensions: [{ name: 'date' }],
    metrics: [{ name: 'sessions' }, { name: 'activeUsers' }, { name: 'screenPageViews' }, { name: 'engagementRate' }], orderBys: [{ dimension: { dimensionName: 'date' } }], limit: 100 });
  const page = (a, b) => ga({ dateRanges: [range(a, b)], dimensions: [{ name: 'pagePath' }], metrics: [{ name: 'sessions' }, { name: 'screenPageViews' }],
    orderBys: [{ metric: { metricName: 'screenPageViews' }, desc: true }], limit: 500 });
  const [pNow, pPrev] = await Promise.all([page(W.start, W.end), page(W.prevStart, W.prevEnd)]);
  const chan = await ga({ dateRanges: [range(W.start, W.end), range(W.prevStart, W.prevEnd)], dimensions: [{ name: 'sessionDefaultChannelGroup' }], metrics: [{ name: 'sessions' }], limit: 20 });
  const dev = await ga({ dateRanges: [range(W.start, W.end)], dimensions: [{ name: 'deviceCategory' }], metrics: [{ name: 'sessions' }] });
  const ev = await ga({ dateRanges: [range(W.start, W.end), range(W.prevStart, W.prevEnd)], dimensions: [{ name: 'eventName' }], metrics: [{ name: 'eventCount' }, { name: 'totalUsers' }],
    dimensionFilter: { filter: { fieldName: 'eventName', stringFilter: { matchType: 'BEGINS_WITH', value: 'hub_' } } }, limit: 50 });
  return { daily: rows(daily, 1), pagesNow: rows(pNow, 1), pagesPrev: rows(pPrev, 1), channels: rows(chan, 2), devices: rows(dev, 1), hubEvents: rows(ev, 2) };
}

// ---------- Search Console ----------
const sc = body => post(`${SC}/webmasters/v3/sites/${encodeURIComponent(SITE)}/searchAnalytics/query`, body, 'Search Console');
async function gsc() {
  const q = (a, b, dims, limit) => sc({ startDate: a, endDate: b, dimensions: dims, rowLimit: limit, dataState: 'final' }).then(j => (j.rows || []).map(r => ({ k: r.keys, c: r.clicks, i: r.impressions, ctr: r.ctr, pos: r.position })));
  const [daily, qNow, qPrev, pNow, pPrev] = await Promise.all([
    q(W.trendStart, W.end, ['date'], 100), q(W.start, W.end, ['query'], 1000), q(W.prevStart, W.prevEnd, ['query'], 1000),
    q(W.start, W.end, ['page'], 1000), q(W.prevStart, W.prevEnd, ['page'], 1000)]);
  return { daily, queriesNow: qNow, queriesPrev: qPrev, pagesNow: pNow, pagesPrev: pPrev };
}

// ---------- analysis ----------
const sum = (a, f) => a.reduce((s, x) => s + f(x), 0);
const inWin = (d, a, b) => d >= a && d <= b;
const gaDate = s => s.slice(0, 4) + '-' + s.slice(4, 6) + '-' + s.slice(6, 8);
const pct = (a, b) => b ? ((a - b) / b * 100) : (a ? 100 : 0);
const sign = x => (x > 0 ? '+' : '') + x.toFixed(1) + '%';
const n0 = x => Math.round(x).toLocaleString('en-IN');
const path = u => u.replace(/^https?:\/\/(www\.)?nivesguru\.in/, '') || '/';
const lang = p => p.startsWith('/hi/') || p === '/hi' ? 'hi' : p.startsWith('/bn/') || p === '/bn' ? 'bn' : 'en';
// Rough organic CTR by position (desktop+mobile blend); only used to spot titles that under-perform their rank.
const expCtr = p => p < 1.5 ? .28 : p < 2.5 ? .15 : p < 3.5 ? .10 : p < 4.5 ? .07 : p < 5.5 ? .05 : p < 10.5 ? .03 : .01;

function analyse(g, s) {
  const week = (arr, a, b) => arr.filter(r => inWin(gaDate(r.d[0]), a, b));
  const gNow = week(g.daily, W.start, W.end), gPrev = week(g.daily, W.prevStart, W.prevEnd);
  const sNow = s.daily.filter(r => inWin(r.k[0], W.start, W.end)), sPrev = s.daily.filter(r => inWin(r.k[0], W.prevStart, W.prevEnd));
  const k = (arr, f) => sum(arr, f) / 7;
  const kpi = {
    sessions: [k(gNow, r => r.m[0]), k(gPrev, r => r.m[0])], users: [k(gNow, r => r.m[1]), k(gPrev, r => r.m[1])], views: [k(gNow, r => r.m[2]), k(gPrev, r => r.m[2])],
    clicks: [k(sNow, r => r.c), k(sPrev, r => r.c)], impr: [k(sNow, r => r.i), k(sPrev, r => r.i)]
  };
  const ctrW = a => sum(a, r => r.c) / Math.max(1, sum(a, r => r.i)) * 100, posW = a => sum(a, r => r.pos * r.i) / Math.max(1, sum(a, r => r.i));
  kpi.ctr = [ctrW(sNow), ctrW(sPrev)]; kpi.pos = [posW(sNow), posW(sPrev)];

  const map = (a, key) => new Map(a.map(r => [key(r), r]));
  const qPrev = map(s.queriesPrev, r => r.k[0]), pPrevSC = map(s.pagesPrev, r => path(r.k[0]));
  const striking = s.queriesNow.filter(r => r.pos >= 4 && r.pos <= 15 && r.i >= 30).sort((a, b) => b.i - a.i).slice(0, 25);
  const lowCtr = s.pagesNow.filter(r => r.i >= 150 && r.pos <= 12 && r.ctr < expCtr(r.pos) * 0.5).sort((a, b) => b.i - a.i).slice(0, 15);
  const movers = s.pagesNow.map(r => { const p = pPrevSC.get(path(r.k[0])); return { page: path(r.k[0]), c: r.c, d: r.c - (p ? p.c : 0), pos: r.pos, pp: p ? p.pos : null }; });
  const prevOnly = s.pagesPrev.filter(r => !s.pagesNow.some(x => x.k[0] === r.k[0])).map(r => ({ page: path(r.k[0]), c: 0, d: -r.c, pos: null, pp: r.pos }));
  const all = movers.concat(prevOnly);
  const up = all.filter(x => x.d > 0).sort((a, b) => b.d - a.d).slice(0, 10), down = all.filter(x => x.d < 0).sort((a, b) => a.d - b.d).slice(0, 10);
  const newQ = s.queriesNow.filter(r => !qPrev.has(r.k[0]) && r.i >= 20).sort((a, b) => b.i - a.i).slice(0, 15);
  const langs = { en: 0, hi: 0, bn: 0 }; g.pagesNow.forEach(r => { langs[lang(r.d[0])] += r.m[0]; });
  const gpPrev = map(g.pagesPrev, r => r.d[0]);
  const topPages = g.pagesNow.slice(0, 15).map(r => ({ page: r.d[0], views: r.m[1], d: r.m[1] - (gpPrev.get(r.d[0]) ? gpPrev.get(r.d[0]).m[1] : 0) }));
  const chan = {}; g.channels.forEach(r => { const c = chan[r.d[0]] = chan[r.d[0]] || [0, 0]; c[r.d[1] === 'date_range_0' ? 0 : 1] += r.m[0]; });
  const hub = {}; g.hubEvents.forEach(r => { const e = hub[r.d[0]] = hub[r.d[0]] || { now: 0, prev: 0, users: 0 }; if (r.d[1] === 'date_range_0') { e.now += r.m[0]; e.users += r.m[1]; } else e.prev += r.m[0]; });
  return { kpi, striking, lowCtr, up, down, newQ, langs, topPages, chan, hub, devices: g.devices };
}

function report(a) {
  const K = a.kpi, L = [];
  const row = (name, v, f = n0) => `| ${name} | ${f(v[0])} | ${f(v[1])} | ${sign(pct(v[0], v[1]))} |`;
  const gap = TARGET_VISITS_PER_DAY - K.sessions[0], wow = K.sessions[0] - K.sessions[1];
  L.push(`# Nivesguru weekly growth data: ${W.start} to ${W.end}`, '',
    `Compared with ${W.prevStart} to ${W.prevEnd}. Search Console data lags about 3 days, so both sources use the same closed week.`, '',
    '## Headline numbers (per day)', '', '| Metric | This week | Last week | Change |', '|---|---:|---:|---:|',
    row('Visits (GA4 sessions)', K.sessions), row('Users', K.users), row('Page views', K.views),
    row('Google clicks', K.clicks), row('Google impressions', K.impr),
    `| Google CTR | ${K.ctr[0].toFixed(2)}% | ${K.ctr[1].toFixed(2)}% | ${(K.ctr[0] - K.ctr[1] >= 0 ? '+' : '') + (K.ctr[0] - K.ctr[1]).toFixed(2)} pts |`,
    `| Average position | ${K.pos[0].toFixed(1)} | ${K.pos[1].toFixed(1)} | ${(K.pos[1] - K.pos[0] >= 0 ? 'better by ' : 'worse by ') + Math.abs(K.pos[1] - K.pos[0]).toFixed(1)} |`, '',
    `**Target:** ${n0(TARGET_VISITS_PER_DAY)} visits a day. Now ${n0(K.sessions[0])} (${(K.sessions[0] / TARGET_VISITS_PER_DAY * 100).toFixed(0)}% of target).` +
    (gap > 0 ? ` At this week's change of ${wow >= 0 ? '+' : ''}${n0(wow)} a day per week, the target is ${wow > 0 ? 'about ' + Math.ceil(gap / wow) + ' weeks away' : 'not getting closer'}.` : ' Target reached.'), '');
  const lt = a.langs.en + a.langs.hi + a.langs.bn || 1;
  L.push('## Visits by language', '', `English ${(a.langs.en / lt * 100).toFixed(0)}% · Hindi ${(a.langs.hi / lt * 100).toFixed(0)}% · Bengali ${(a.langs.bn / lt * 100).toFixed(0)}%`, '');
  L.push('## Traffic sources (sessions this week vs last)', '', '| Channel | This week | Last week |', '|---|---:|---:|',
    ...Object.entries(a.chan).sort((x, y) => y[1][0] - x[1][0]).map(([c, v]) => `| ${c} | ${n0(v[0])} | ${n0(v[1])} |`), '');
  L.push('## Money Hub engagement', '', '| Event | This week | Last week | People |', '|---|---:|---:|---:|',
    ...(Object.keys(a.hub).length ? Object.entries(a.hub).sort((x, y) => y[1].now - x[1].now).map(([e, v]) => `| ${e} | ${n0(v.now)} | ${n0(v.prev)} | ${n0(v.users)} |`) : ['| (no hub events yet) | | | |']), '');
  L.push('## Top pages (GA4 page views this week)', '', '| Page | Views | Change |', '|---|---:|---:|', ...a.topPages.map(p => `| ${p.page} | ${n0(p.views)} | ${p.d >= 0 ? '+' : ''}${n0(p.d)} |`), '');
  L.push('## Opportunities', '', '### Striking distance: queries at positions 4–15', 'Better titles, a clearer answer near the top and internal links can move these onto page 1 or the top 3.', '',
    '| Query | Impressions | Clicks | Position |', '|---|---:|---:|---:|', ...a.striking.map(r => `| ${r.k[0]} | ${n0(r.i)} | ${n0(r.c)} | ${r.pos.toFixed(1)} |`), '');
  L.push('### Pages whose click rate is low for their position', 'Usually the title or description does not match what people searched. Rewrite them, keeping the URL.', '',
    '| Page | Impressions | CTR | Expected | Position |', '|---|---:|---:|---:|---:|', ...a.lowCtr.map(r => `| ${path(r.k[0])} | ${n0(r.i)} | ${(r.ctr * 100).toFixed(1)}% | ~${(expCtr(r.pos) * 100).toFixed(0)}% | ${r.pos.toFixed(1)} |`), '');
  L.push('### New queries this week (not seen last week)', '', '| Query | Impressions | Position |', '|---|---:|---:|', ...a.newQ.map(r => `| ${r.k[0]} | ${n0(r.i)} | ${r.pos.toFixed(1)} |`), '');
  const mv = x => `| ${x.page} | ${x.d >= 0 ? '+' : ''}${n0(x.d)} | ${x.pp == null ? '–' : x.pp.toFixed(1)} → ${x.pos == null ? 'gone' : x.pos.toFixed(1)} |`;
  L.push('## Biggest movers in Google clicks', '', '| Page | Clicks change | Position |', '|---|---:|---|', ...a.up.map(mv), ...a.down.map(mv), '');
  return L.join('\n') + '\n';
}

// ---------- run ----------
AT = await token();
const [g, s] = await Promise.all([ga4(), gsc()]);
const a = analyse(g, s);
mkdirSync(join(DATA_DIR, 'reports'), { recursive: true }); mkdirSync(join(DATA_DIR, 'raw'), { recursive: true });
const md = report(a);
writeFileSync(join(DATA_DIR, 'reports', W.end + '.md'), md); writeFileSync(join(DATA_DIR, 'latest.md'), md);
writeFileSync(join(DATA_DIR, 'raw', W.end + '.json'), JSON.stringify({ window: W, site: SITE, ga4: g, gsc: s }, null, 1));
const log = join(DATA_DIR, 'kpi-log.csv'), HEAD = 'week_ending,clicks_per_day,impr_per_day,ctr_pct,avg_position,visits_per_day,adsense_inr_week,notes\n';
if (!existsSync(log)) writeFileSync(log, HEAD);
const already = readFileSync(log, 'utf8').split('\n').some(l => l.startsWith(W.end + ','));
const K = a.kpi;
if (!already) appendFileSync(log, [W.end, K.clicks[0].toFixed(1), K.impr[0].toFixed(1), K.ctr[0].toFixed(2), K.pos[0].toFixed(1), K.sessions[0].toFixed(0), '', 'auto'].join(',') + '\n');
// Counts only: the Actions log of a public repo is public.
console.log(`analytics: week ending ${W.end} written (${g.daily.length} GA4 days, ${s.queriesNow.length} queries, ${s.pagesNow.length} pages)${already ? '; KPI row already present' : ''}.`);
