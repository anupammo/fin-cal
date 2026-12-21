/**
 * Nivesguru weekly growth data: Google Analytics 4 + Search Console -> this Google Sheet (+ an email).
 *
 * Runs free inside your own Google account (Apps Script), every Monday morning. No GitHub, no service account,
 * no server. Paste this file and appsscript.json into Extensions -> Apps Script of a Google Sheet, set the two
 * values below, then run setup() once. Full steps: docs/ANALYTICS-AUTOMATION.md in the fin-cal repo.
 *
 * Writes to the sheet it is attached to:
 *   "Latest"       the weekly report as Markdown in cell A1 (what the weekly Claude plan reads)
 *   "KPI log"      one row per week: clicks, impressions, CTR, position, visits a day (+ AdSense column for you)
 *   "Queries"      this week's Search Console queries with last week's position, for deeper questions
 *   "Pages"        this week's Search Console pages with last week's clicks and position
 *   "Report <date>" a copy of each week's report
 */

// ---- set these two ----
var GA4_PROPERTY_ID = '358075930';                     // Admin -> Property details: a number like 123456789 (not G-YHX88MXWW4)
var GSC_SITE = 'sc-domain:nivesguru.in';        // or 'https://nivesguru.in/' if your Search Console property is a URL prefix
// ---- optional ----
var EMAIL_REPORT = true;                        // also email the report to you
var TARGET_VISITS_PER_DAY = 8500;

/** Run once: checks access, then schedules weeklyReport() for Mondays about 07:00 (the script's time zone). */
function setup() {
  checkConfig_();
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'weeklyReport') ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('weeklyReport').timeBased().onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(7).create();
  weeklyReport();
  SpreadsheetApp.getActive().toast('Done. The report runs every Monday at about 7 am.', 'Nivesguru analytics', 10);
}

// ---------- dates ----------
var DAY = 864e5;
function windows_() {
  var t = new Date(); t = new Date(Date.UTC(t.getFullYear(), t.getMonth(), t.getDate()));
  var back = function (n) { return Utilities.formatDate(new Date(t - n * DAY), 'UTC', 'yyyy-MM-dd'); };
  // Search Console settles after ~3 days; use the same closed week for both sources.
  return { end: back(3), start: back(9), prevEnd: back(10), prevStart: back(16), trendStart: back(58) };
}

// ---------- API calls (your own sign-in; read-only scopes in appsscript.json) ----------
function post_(url, body, what) {
  var r = UrlFetchApp.fetch(url, { method: 'post', contentType: 'application/json', payload: JSON.stringify(body), muteHttpExceptions: true,
    headers: { Authorization: 'Bearer ' + ScriptApp.getOAuthToken() } });
  var code = r.getResponseCode(), j = {};
  try { j = JSON.parse(r.getContentText()); } catch (e) { }
  if (code >= 300) {
    var m = (j.error && j.error.message) || ('HTTP ' + code);
    if (/has not been used|is disabled|SERVICE_DISABLED/.test(m)) m += '\n\nTurn the API on for this script: see "If the API is not enabled" in docs/ANALYTICS-AUTOMATION.md.';
    if (code === 403 && !/enabled|used in project/.test(m)) m += '\n\nThe Google account running this script needs access to the ' + what + ' property.';
    throw new Error(what + ' request failed: ' + m);
  }
  return j;
}
function ga_(body) { return post_('https://analyticsdata.googleapis.com/v1beta/properties/' + GA4_PROPERTY_ID + ':runReport', body, 'GA4'); }
function sc_(body) { return post_('https://www.googleapis.com/webmasters/v3/sites/' + encodeURIComponent(GSC_SITE) + '/searchAnalytics/query', body, 'Search Console'); }
function rows_(rep, nd) { return (rep.rows || []).map(function (r) { return { d: r.dimensionValues.map(function (x) { return x.value; }).slice(0, nd), m: r.metricValues.map(function (x) { return +x.value; }) }; }); }
function range_(a, b) { return { startDate: a, endDate: b }; }

function ga4_(W) {
  var daily = ga_({ dateRanges: [range_(W.trendStart, W.end)], dimensions: [{ name: 'date' }],
    metrics: [{ name: 'sessions' }, { name: 'activeUsers' }, { name: 'screenPageViews' }], orderBys: [{ dimension: { dimensionName: 'date' } }], limit: 100 });
  var page = function (a, b) { return ga_({ dateRanges: [range_(a, b)], dimensions: [{ name: 'pagePath' }], metrics: [{ name: 'sessions' }, { name: 'screenPageViews' }],
    orderBys: [{ metric: { metricName: 'screenPageViews' }, desc: true }], limit: 500 }); };
  var chan = ga_({ dateRanges: [range_(W.start, W.end), range_(W.prevStart, W.prevEnd)], dimensions: [{ name: 'sessionDefaultChannelGroup' }], metrics: [{ name: 'sessions' }], limit: 20 });
  var ev = ga_({ dateRanges: [range_(W.start, W.end), range_(W.prevStart, W.prevEnd)], dimensions: [{ name: 'eventName' }], metrics: [{ name: 'eventCount' }, { name: 'totalUsers' }],
    dimensionFilter: { filter: { fieldName: 'eventName', stringFilter: { matchType: 'BEGINS_WITH', value: 'hub_' } } }, limit: 50 });
  return { daily: rows_(daily, 1), pagesNow: rows_(page(W.start, W.end), 1), pagesPrev: rows_(page(W.prevStart, W.prevEnd), 1), channels: rows_(chan, 2), hubEvents: rows_(ev, 2) };
}
function gsc_(W) {
  var q = function (a, b, dims, limit) {
    return (sc_({ startDate: a, endDate: b, dimensions: dims, rowLimit: limit, dataState: 'final' }).rows || [])
      .map(function (r) { return { k: r.keys, c: r.clicks, i: r.impressions, ctr: r.ctr, pos: r.position }; });
  };
  return { daily: q(W.trendStart, W.end, ['date'], 100), queriesNow: q(W.start, W.end, ['query'], 1000), queriesPrev: q(W.prevStart, W.prevEnd, ['query'], 1000),
    pagesNow: q(W.start, W.end, ['page'], 1000), pagesPrev: q(W.prevStart, W.prevEnd, ['page'], 1000) };
}

// ---------- analysis (same rules as scripts/analytics/weekly-report.mjs) ----------
function sum_(a, f) { return a.reduce(function (s, x) { return s + f(x); }, 0); }
function pct_(a, b) { return b ? (a - b) / b * 100 : (a ? 100 : 0); }
function sign_(x) { return (x > 0 ? '+' : '') + x.toFixed(1) + '%'; }
function n0_(x) { return Math.round(x).toLocaleString('en-IN'); }
function path_(u) { return u.replace(/^https?:\/\/(www\.)?nivesguru\.in/, '') || '/'; }
function lang_(p) { return /^\/hi(\/|$)/.test(p) ? 'hi' : /^\/bn(\/|$)/.test(p) ? 'bn' : 'en'; }
function expCtr_(p) { return p < 1.5 ? .28 : p < 2.5 ? .15 : p < 3.5 ? .10 : p < 4.5 ? .07 : p < 5.5 ? .05 : p < 10.5 ? .03 : .01; }
function gaDate_(s) { return s.slice(0, 4) + '-' + s.slice(4, 6) + '-' + s.slice(6, 8); }

function analyse_(W, g, s) {
  var inW = function (d, a, b) { return d >= a && d <= b; };
  var gNow = g.daily.filter(function (r) { return inW(gaDate_(r.d[0]), W.start, W.end); }), gPrev = g.daily.filter(function (r) { return inW(gaDate_(r.d[0]), W.prevStart, W.prevEnd); });
  var sNow = s.daily.filter(function (r) { return inW(r.k[0], W.start, W.end); }), sPrev = s.daily.filter(function (r) { return inW(r.k[0], W.prevStart, W.prevEnd); });
  var k = function (arr, f) { return sum_(arr, f) / 7; };
  var ctrW = function (a) { return sum_(a, function (r) { return r.c; }) / Math.max(1, sum_(a, function (r) { return r.i; })) * 100; };
  var posW = function (a) { return sum_(a, function (r) { return r.pos * r.i; }) / Math.max(1, sum_(a, function (r) { return r.i; })); };
  var K = {
    sessions: [k(gNow, function (r) { return r.m[0]; }), k(gPrev, function (r) { return r.m[0]; })],
    users: [k(gNow, function (r) { return r.m[1]; }), k(gPrev, function (r) { return r.m[1]; })],
    views: [k(gNow, function (r) { return r.m[2]; }), k(gPrev, function (r) { return r.m[2]; })],
    clicks: [k(sNow, function (r) { return r.c; }), k(sPrev, function (r) { return r.c; })],
    impr: [k(sNow, function (r) { return r.i; }), k(sPrev, function (r) { return r.i; })],
    ctr: [ctrW(sNow), ctrW(sPrev)], pos: [posW(sNow), posW(sPrev)]
  };
  var qPrev = {}; s.queriesPrev.forEach(function (r) { qPrev[r.k[0]] = r; });
  var pPrev = {}; s.pagesPrev.forEach(function (r) { pPrev[path_(r.k[0])] = r; });
  var nowPages = {}; s.pagesNow.forEach(function (r) { nowPages[path_(r.k[0])] = 1; });
  var striking = s.queriesNow.filter(function (r) { return r.pos >= 4 && r.pos <= 15 && r.i >= 30; }).sort(function (a, b) { return b.i - a.i; }).slice(0, 25);
  var lowCtr = s.pagesNow.filter(function (r) { return r.i >= 150 && r.pos <= 12 && r.ctr < expCtr_(r.pos) * 0.5; }).sort(function (a, b) { return b.i - a.i; }).slice(0, 15);
  var moves = s.pagesNow.map(function (r) { var p = pPrev[path_(r.k[0])]; return { page: path_(r.k[0]), d: r.c - (p ? p.c : 0), pos: r.pos, pp: p ? p.pos : null }; })
    .concat(s.pagesPrev.filter(function (r) { return !nowPages[path_(r.k[0])]; }).map(function (r) { return { page: path_(r.k[0]), d: -r.c, pos: null, pp: r.pos }; }));
  var up = moves.filter(function (x) { return x.d > 0; }).sort(function (a, b) { return b.d - a.d; }).slice(0, 10);
  var down = moves.filter(function (x) { return x.d < 0; }).sort(function (a, b) { return a.d - b.d; }).slice(0, 10);
  var newQ = s.queriesNow.filter(function (r) { return !qPrev[r.k[0]] && r.i >= 20; }).sort(function (a, b) { return b.i - a.i; }).slice(0, 15);
  var langs = { en: 0, hi: 0, bn: 0 }; g.pagesNow.forEach(function (r) { langs[lang_(r.d[0])] += r.m[0]; });
  var gp = {}; g.pagesPrev.forEach(function (r) { gp[r.d[0]] = r; });
  var top = g.pagesNow.slice(0, 15).map(function (r) { return { page: r.d[0], views: r.m[1], d: r.m[1] - (gp[r.d[0]] ? gp[r.d[0]].m[1] : 0) }; });
  var chan = {}; g.channels.forEach(function (r) { var c = chan[r.d[0]] = chan[r.d[0]] || [0, 0]; c[r.d[1] === 'date_range_0' ? 0 : 1] += r.m[0]; });
  var hub = {}; g.hubEvents.forEach(function (r) { var e = hub[r.d[0]] = hub[r.d[0]] || { now: 0, prev: 0, users: 0 }; if (r.d[1] === 'date_range_0') { e.now += r.m[0]; e.users += r.m[1]; } else e.prev += r.m[0]; });
  return { K: K, striking: striking, lowCtr: lowCtr, up: up, down: down, newQ: newQ, langs: langs, top: top, chan: chan, hub: hub, qPrev: qPrev, pPrev: pPrev };
}

function report_(W, a) {
  var K = a.K, L = [];
  var row = function (name, v) { return '| ' + name + ' | ' + n0_(v[0]) + ' | ' + n0_(v[1]) + ' | ' + sign_(pct_(v[0], v[1])) + ' |'; };
  var gap = TARGET_VISITS_PER_DAY - K.sessions[0], wow = K.sessions[0] - K.sessions[1], dpos = K.pos[1] - K.pos[0], dctr = K.ctr[0] - K.ctr[1];
  L.push('# Nivesguru weekly growth data: ' + W.start + ' to ' + W.end, '',
    'Compared with ' + W.prevStart + ' to ' + W.prevEnd + '. Search Console data lags about 3 days, so both sources use the same closed week.', '',
    '## Headline numbers (per day)', '', '| Metric | This week | Last week | Change |', '|---|---:|---:|---:|',
    row('Visits (GA4 sessions)', K.sessions), row('Users', K.users), row('Page views', K.views), row('Google clicks', K.clicks), row('Google impressions', K.impr),
    '| Google CTR | ' + K.ctr[0].toFixed(2) + '% | ' + K.ctr[1].toFixed(2) + '% | ' + (dctr >= 0 ? '+' : '') + dctr.toFixed(2) + ' pts |',
    '| Average position | ' + K.pos[0].toFixed(1) + ' | ' + K.pos[1].toFixed(1) + ' | ' + (dpos >= 0 ? 'better by ' : 'worse by ') + Math.abs(dpos).toFixed(1) + ' |', '',
    '**Target:** ' + n0_(TARGET_VISITS_PER_DAY) + ' visits a day. Now ' + n0_(K.sessions[0]) + ' (' + (K.sessions[0] / TARGET_VISITS_PER_DAY * 100).toFixed(0) + '% of target).' +
    (gap > 0 ? ' At this week\'s change of ' + (wow >= 0 ? '+' : '') + n0_(wow) + ' a day per week, the target is ' + (wow > 0 ? 'about ' + Math.ceil(gap / wow) + ' weeks away.' : 'not getting closer.') : ' Target reached.'), '');
  var lt = (a.langs.en + a.langs.hi + a.langs.bn) || 1;
  L.push('## Visits by language', '', 'English ' + (a.langs.en / lt * 100).toFixed(0) + '% · Hindi ' + (a.langs.hi / lt * 100).toFixed(0) + '% · Bengali ' + (a.langs.bn / lt * 100).toFixed(0) + '%', '');
  L.push('## Traffic sources (sessions this week vs last)', '', '| Channel | This week | Last week |', '|---|---:|---:|');
  Object.keys(a.chan).sort(function (x, y) { return a.chan[y][0] - a.chan[x][0]; }).forEach(function (c) { L.push('| ' + c + ' | ' + n0_(a.chan[c][0]) + ' | ' + n0_(a.chan[c][1]) + ' |'); });
  L.push('', '## Money Hub engagement', '', '| Event | This week | Last week | People |', '|---|---:|---:|---:|');
  var hk = Object.keys(a.hub).sort(function (x, y) { return a.hub[y].now - a.hub[x].now; });
  if (!hk.length) L.push('| (no hub events yet) | | | |');
  hk.forEach(function (e) { var v = a.hub[e]; L.push('| ' + e + ' | ' + n0_(v.now) + ' | ' + n0_(v.prev) + ' | ' + n0_(v.users) + ' |'); });
  L.push('', '## Top pages (GA4 page views this week)', '', '| Page | Views | Change |', '|---|---:|---:|');
  a.top.forEach(function (p) { L.push('| ' + p.page + ' | ' + n0_(p.views) + ' | ' + (p.d >= 0 ? '+' : '') + n0_(p.d) + ' |'); });
  L.push('', '## Opportunities', '', '### Striking distance: queries at positions 4–15', 'Better titles, a clearer answer near the top and internal links can move these onto page 1 or the top 3.', '',
    '| Query | Impressions | Clicks | Position |', '|---|---:|---:|---:|');
  a.striking.forEach(function (r) { L.push('| ' + r.k[0] + ' | ' + n0_(r.i) + ' | ' + n0_(r.c) + ' | ' + r.pos.toFixed(1) + ' |'); });
  L.push('', '### Pages whose click rate is low for their position', 'Usually the title or description does not match what people searched. Rewrite them, keeping the URL.', '',
    '| Page | Impressions | CTR | Expected | Position |', '|---|---:|---:|---:|---:|');
  a.lowCtr.forEach(function (r) { L.push('| ' + path_(r.k[0]) + ' | ' + n0_(r.i) + ' | ' + (r.ctr * 100).toFixed(1) + '% | ~' + (expCtr_(r.pos) * 100).toFixed(0) + '% | ' + r.pos.toFixed(1) + ' |'); });
  L.push('', '### New queries this week (not seen last week)', '', '| Query | Impressions | Position |', '|---|---:|---:|');
  a.newQ.forEach(function (r) { L.push('| ' + r.k[0] + ' | ' + n0_(r.i) + ' | ' + r.pos.toFixed(1) + ' |'); });
  L.push('', '## Biggest movers in Google clicks', '', '| Page | Clicks change | Position |', '|---|---:|---|');
  a.up.concat(a.down).forEach(function (x) { L.push('| ' + x.page + ' | ' + (x.d >= 0 ? '+' : '') + n0_(x.d) + ' | ' + (x.pp == null ? '–' : x.pp.toFixed(1)) + ' → ' + (x.pos == null ? 'gone' : x.pos.toFixed(1)) + ' |'); });
  return L.join('\n') + '\n';
}

// ---------- sheet output ----------
function sheet_(name, clear) {
  var ss = SpreadsheetApp.getActive(), sh = ss.getSheetByName(name) || ss.insertSheet(name);
  if (clear) sh.clear();
  return sh;
}
function table_(name, header, data) {
  var sh = sheet_(name, true);
  sh.getRange(1, 1, 1, header.length).setValues([header]).setFontWeight('bold');
  if (data.length) sh.getRange(2, 1, data.length, header.length).setValues(data);
  sh.setFrozenRows(1);
}

function checkConfig_() {
  if (!/^\d+$/.test(String(GA4_PROPERTY_ID).trim())) throw new Error('Set GA4_PROPERTY_ID at the top of Code.gs to the numeric GA4 property id (Admin -> Property details).');
}

/** The weekly job (scheduled by setup()). Safe to run by hand at any time. */
function weeklyReport() {
  checkConfig_();
  var W = windows_(), g = ga4_(W), s = gsc_(W), a = analyse_(W, g, s), md = report_(W, a), K = a.K;
  var latest = sheet_('Latest', true); latest.getRange('A1').setValue(md).setWrap(true); latest.setColumnWidth(1, 900);
  var arch = sheet_('Report ' + W.end, true); arch.getRange('A1').setValue(md).setWrap(true); arch.setColumnWidth(1, 900);
  var log = sheet_('KPI log', false);
  if (log.getLastRow() === 0) log.appendRow(['week_ending', 'clicks_per_day', 'impr_per_day', 'ctr_pct', 'avg_position', 'visits_per_day', 'adsense_inr_week', 'notes']);
  var have = log.getLastRow() > 1 ? log.getRange(2, 1, log.getLastRow() - 1, 1).getDisplayValues().map(function (r) { return r[0]; }) : [];
  if (have.indexOf(W.end) < 0) log.appendRow([W.end, +K.clicks[0].toFixed(1), +K.impr[0].toFixed(1), +K.ctr[0].toFixed(2), +K.pos[0].toFixed(1), Math.round(K.sessions[0]), '', 'auto']);
  table_('Queries', ['query', 'clicks', 'impressions', 'ctr_pct', 'position', 'last_week_position'], s.queriesNow.map(function (r) {
    var p = a.qPrev[r.k[0]]; return [r.k[0], r.c, r.i, +(r.ctr * 100).toFixed(2), +r.pos.toFixed(1), p ? +p.pos.toFixed(1) : ''];
  }));
  table_('Pages', ['page', 'clicks', 'impressions', 'ctr_pct', 'position', 'last_week_clicks', 'last_week_position'], s.pagesNow.map(function (r) {
    var p = a.pPrev[path_(r.k[0])]; return [path_(r.k[0]), r.c, r.i, +(r.ctr * 100).toFixed(2), +r.pos.toFixed(1), p ? p.c : '', p ? +p.pos.toFixed(1) : ''];
  }));
  SpreadsheetApp.getActive().setActiveSheet(latest);
  if (EMAIL_REPORT) MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'Nivesguru weekly report: ' + W.start + ' to ' + W.end,
    md + '\nSheet: ' + SpreadsheetApp.getActive().getUrl() + '\n');
  return md;
}
