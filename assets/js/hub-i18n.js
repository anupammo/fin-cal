/*! Nivesguru Family Money Hub — interface language layer.
 * The hub is written in English. On /hi/ and /bn/ pages this file swaps every piece of text the hub
 * renders (text, labels, placeholders, toasts, confirm boxes, notifications) for the Hindi or Bengali
 * wording in hub-i18n-hi.js / hub-i18n-bn.js. App logic and saved data never change, so a family can
 * switch language at any time and keep their data. Also loaded by the service worker for notifications.
 */
(function (g) {
    'use strict';
    var L = g.HubL = g.HubL || {};
    L.dicts = L.dicts || {};
    L.lang = L.lang || (g.document && /^(hi|bn)$/.test(g.document.documentElement.lang) ? g.document.documentElement.lang : 'en');
    var MON = {
        hi: { Jan: 'जन॰', Feb: 'फ़र॰', Mar: 'मार्च', Apr: 'अप्रैल', May: 'मई', Jun: 'जून', Jul: 'जुला॰', Aug: 'अग॰', Sep: 'सित॰', Oct: 'अक्टू॰', Nov: 'नव॰', Dec: 'दिस॰' },
        bn: { Jan: 'জানু', Feb: 'ফেব্রু', Mar: 'মার্চ', Apr: 'এপ্রিল', May: 'মে', Jun: 'জুন', Jul: 'জুলাই', Aug: 'আগ', Sep: 'সেপ্টে', Oct: 'অক্টো', Nov: 'নভে', Dec: 'ডিসে' }
    };
    var UNITS = { hi: { L: 'लाख', Cr: 'करोड़' }, bn: { L: 'লাখ', Cr: 'কোটি' } };
    var compiled = {};
    function pats(lang) {
        if (compiled[lang]) return compiled[lang];
        var d = L.dicts[lang] || {}, out = [];
        (d.patterns || []).forEach(function (p) { out.push([new RegExp('^' + p[0] + '$'), p[1]]); });
        return (compiled[lang] = out);
    }
    function post(t, lang) {
        var m = MON[lang], u = UNITS[lang];
        t = t.replace(/\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b/g, function (x) { return m[x]; });
        return t.replace(/(₹[\d.,]+) (L|Cr)\b/g, function (x, a, b) { return a + ' ' + u[b]; });
    }
    /* Translate one string. Exact phrase first, then patterns whose %1..%9 are translated again
     * (so "Covers %1" can reuse the word for "Whole family") and $1..$9 are copied as they are. */
    /* Screens re-render often and repeat the same strings, so finished translations are remembered. */
    var memo = {}, memoN = 0;
    function tr(text, lang, depth) {
        lang = lang || L.lang;
        if (lang === 'en' || text == null) return text;
        var d = L.dicts[lang]; if (!d) return text;
        if (!depth) {
            var mk = lang + '\u0001' + text, mv = memo[mk];
            if (mv !== undefined) return mv;
            mv = trOnce(text, lang, 0);
            if (++memoN > 5000) { memo = {}; memoN = 1; }   // amounts change, so keep the cache bounded
            memo[mk] = mv;
            return mv;
        }
        return trOnce(text, lang, depth);
    }
    function trOnce(text, lang, depth) {
        var d = L.dicts[lang];
        var s = String(text), lead = s.match(/^\s*/)[0], tail = s.match(/\s*$/)[0], core = s.trim();
        if (!core || !/[A-Za-z]/.test(core)) return s;
        var hit = d.exact[core];
        if (hit === undefined && (depth || 0) < 4) {
            var P = pats(lang);
            for (var i = 0; i < P.length; i++) {
                var m = core.match(P[i][0]);
                if (m) {
                    hit = P[i][1].replace(/([%$])(\d)/g, function (x, k, n) { var v = m[+n] || ''; return k === '%' ? tr(v, lang, (depth || 0) + 1) : v; });
                    break;
                }
            }
        }
        if (hit === undefined) {
            if (!d.lower) { d.lower = {}; for (var k in d.exact) d.lower[k.toLowerCase()] = d.exact[k]; }
            hit = d.lower[core.toLowerCase()];
        }
        if (hit === undefined && core.indexOf(' · ') > 0) {           // "Ravi · ₹2,000/month · 7.1%": each part on its own
            hit = core.split(' · ').map(function (x) { return tr(x, lang, (depth || 0) + 1); }).join(' · ');
        }
        if (hit === undefined && /^·\s|\s·$/.test(core)) hit = core.replace(/^(·\s*)?(.*?)(\s*·)?$/, function (x, a, b, c) { return (a || '') + tr(b, lang, (depth || 0) + 1) + (c || ''); });
        if (hit === undefined) { if (L.debug) (L.missing = L.missing || {})[core] = 1; hit = core; }
        return lead + post(hit, lang) + tail;
    }
    L.tr = tr;
    /* Point a hub link at the same page in this language when that page exists. */
    L.href = function (h, lang) {
        lang = lang || L.lang; var d = L.dicts[lang];
        if (!d || !h || h.charAt(0) !== '/' || /^\/(hi|bn)\//.test(h)) return h;
        var path = h.split('#')[0].split('?')[0].replace(/^\//, '').replace(/\.html$/, '');
        return d.pages && d.pages.indexOf(path) >= 0 ? '/' + lang + h : h;
    };

    /* Let the service worker know which language to use for background notifications. */
    if (g.document && g.indexedDB) try {
        var rq = indexedDB.open('ng-hub', 1);
        rq.onupgradeneeded = function () { rq.result.createObjectStore('kv'); };
        rq.onsuccess = function () { try { rq.result.transaction('kv', 'readwrite').objectStore('kv').put(L.lang, 'lang'); } catch (e) { } };
    } catch (e) { }

    if (L.lang === 'en' || !g.document) return;
    var ATTRS = ['placeholder', 'aria-label', 'title', 'alt'];
    var ORIG = '__ngEn', DONE = '__ngTr';
    function textNode(n) {
        var v = n.nodeValue;
        if (n[DONE] === v) return;                       // our own output: leave it
        if (!/[A-Za-z]/.test(v)) return;
        var p = n.parentNode;
        if (p && (p.nodeName === 'SCRIPT' || p.nodeName === 'STYLE')) return;
        if (p && p.nodeName === 'OPTION' && !p.hasAttribute('value')) p.setAttribute('value', p.textContent);  // keep the saved value English
        n[ORIG] = v;
        var t = tr(v);
        n[DONE] = t;
        if (t !== v) n.nodeValue = t;
    }
    function el(e) {
        for (var i = 0; i < ATTRS.length; i++) {
            var a = ATTRS[i], v = e.getAttribute(a);
            if (v && /[A-Za-z]/.test(v) && e['__ngA' + a] !== v) { var t = tr(v); e['__ngA' + a] = t; if (t !== v) e.setAttribute(a, t); }
        }
        if (e.nodeName === 'A') { var h = e.getAttribute('href'), nh = L.href(h); if (nh !== h) e.setAttribute('href', nh); }
    }
    /* A sentence with bold parts ("Saving <b>₹5,000/month</b> closes the gap in <b>8 months</b>") is matched whole,
     * so Hindi and Bengali can put the bold parts where their word order needs them. */
    function blockKey(e) {
        var key = '', txt = 0, bold = 0;
        for (var c = e.firstChild; c; c = c.nextSibling) {
            if (c.nodeType === 3) { key += c.nodeValue; if (c.nodeValue.trim()) txt++; }
            else if (c.nodeType === 1 && (c.nodeName === 'B' || c.nodeName === 'STRONG') && c.children.length === 0) { key += '«' + c.textContent + '»'; bold++; }
            else return null;
        }
        return txt && bold ? key.replace(/\s+/g, ' ').trim() : null;
    }
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    function block(e) {
        var d = L.dicts[L.lang], key; if (!d || !d.blocks || e.__ngBlk) return false;
        if (!(key = blockKey(e)) || /[\u0900-\u09FF]/.test(key)) return false;   // none, or already in Hindi/Bengali
        if (!d.__blk) d.__blk = d.blocks.map(function (p) { return [new RegExp('^' + p[0] + '$'), p[1]]; });
        for (var i = 0; i < d.__blk.length; i++) {
            var m = key.match(d.__blk[i][0]); if (!m) continue;
            var out = d.__blk[i][1].replace(/([%$])(\d)/g, function (x, k, n) { var v = m[+n] || ''; return k === '%' ? tr(v) : post(v, L.lang); });
            e.__ngBlk = 1;
            e.innerHTML = esc(out).replace(/«(.*?)»/g, '<b>$1</b>');
            (function mark(n) { for (var c = n.firstChild; c; c = c.nextSibling) { if (c.nodeType === 3) c[DONE] = c.nodeValue; else mark(c); } })(e);
            return true;
        }
        if (L.debug) (L.missing = L.missing || {})['= ' + key] = 1;
        return false;
    }
    function walk(n) {
        if (n.nodeType === 3) return textNode(n);
        if (n.nodeType !== 1) return;
        el(n);
        if (block(n)) return;
        if (n.nodeName === 'SCRIPT' || n.nodeName === 'STYLE') return;
        for (var c = n.firstChild; c; c = c.nextSibling) walk(c);
    }
    function inHub(n) { var e = n.nodeType === 1 ? n : n.parentNode; return !!(e && e.closest && e.closest('#hub, .hub-toasts')); }
    L.apply = function (root) { walk(root || g.document.body); };
    var mo = new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) {
            var m = ms[i];
            if (m.type === 'childList') { for (var j = 0; j < m.addedNodes.length; j++) if (inHub(m.addedNodes[j])) walk(m.addedNodes[j]); }
            else if (inHub(m.target)) { if (m.type === 'characterData') textNode(m.target); else el(m.target); }
        }
    });
    mo.observe(g.document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS.concat(['href']) });
    var oc = g.confirm; g.confirm = function (msg) { return oc.call(g, tr(msg)); };
    /* Notifications sent from the page: translate and open the page in this language. */
    if (g.ServiceWorkerRegistration && ServiceWorkerRegistration.prototype.showNotification) {
        var sn = ServiceWorkerRegistration.prototype.showNotification;
        ServiceWorkerRegistration.prototype.showNotification = function (title, o) {
            o = o || {};
            if (o.body) o.body = tr(o.body);
            if (o.data && o.data.url) o.data.url = o.data.url.replace(/^\/money-hub/, '/' + L.lang + '/money-hub');
            return sn.call(this, tr(title), o);
        };
    }
})(typeof self !== 'undefined' ? self : this);
