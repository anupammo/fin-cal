/*! Nivesguru Family Money Hub — UI. Depends on hub-core.js and hub-icons.js. Local-first: no data leaves the device. */
(function () {
    'use strict';
    var H = window.HubCore, T = window.HubTools, I = window.NGIcon, root = document.getElementById('hub');
    if (!H || !T || !I || !root) return;
    var s = H.load(), view = 'today', tool = '', wiz = null;
    var VIEWS = [['today', 'Today', 'check'], ['plan', 'Plan', 'target'], ['tools', 'Tools', 'rocket'], ['health', 'Health', 'heart'], ['profile', 'Profile', 'family'], ['rewards', 'Rewards', 'trophy']];
    function route(h) {                // '#tools/retirement' -> view 'tools', tool 'retirement'
        var parts = String(h || '').replace(/^#/, '').split('/'), v = parts[0] === 'family' ? 'profile' : parts[0];
        if (!VIEWS.some(function (x) { return x[0] === v; })) return ['today', ''];
        return [v, v === 'tools' ? (parts[1] || '') : ''];
    }
    (function () { var r = route(location.hash); view = r[0]; tool = r[1]; })();
    function go(h) {
        var r = route(h); view = r[0]; tool = r[1];
        history.replaceState(null, '', '#' + view + (tool ? '/' + tool : ''));
        if (tool) useTool(tool);
        render();
        var tv = root.querySelector('.hub-tabs'); if (tv && tv.getBoundingClientRect().top < 0) tv.scrollIntoView({ block: 'start' });
        if (tool) { var c = root.querySelector('.hub-view'); if (c) c.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
    }

    /* ---------- helpers ---------- */
    var NF_IN = typeof Intl !== 'undefined' && Intl.NumberFormat ? new Intl.NumberFormat('en-IN') : null; // one formatter, reused (toLocaleString builds a new one per call)
    function grp(n) { return NF_IN ? NF_IN.format(n) : String(n); }
    function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
    function inr(v) { return '₹' + grp(Math.round(v || 0)); }
    function lakh(v) { v = v || 0; if (v < 0) return '−' + lakh(-v); return v >= 1e7 ? '₹' + (v / 1e7).toFixed(2) + ' Cr' : v >= 1e5 ? '₹' + (v / 1e5).toFixed(1) + ' L' : inr(v); }
    function pct(x) { return Math.round(Math.max(0, Math.min(1, x)) * 100); }
    function bar(p, color) { return '<div class="hub-bar"><span style="width:' + pct(p) + '%;' + (color ? 'background:' + color : '') + '"></span></div>'; }
    function ring(value, size, stroke, color, inner) {
        var r = (size - stroke) / 2, c = 2 * Math.PI * r, off = c * (1 - Math.max(0, Math.min(1, value)));
        return '<svg class="hub-ring" width="' + size + '" height="' + size + '" viewBox="0 0 ' + size + ' ' + size + '" aria-hidden="true">' +
            '<circle cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" stroke-width="' + stroke + '" class="hub-ring-bg"/>' +
            '<circle cx="' + size / 2 + '" cy="' + size / 2 + '" r="' + r + '" stroke-width="' + stroke + '" stroke="' + color + '" stroke-linecap="round" fill="none" ' +
            'stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' + off.toFixed(1) + '" transform="rotate(-90 ' + size / 2 + ' ' + size / 2 + ')" class="hub-ring-fg"/>' +
            (inner ? '<text x="50%" y="50%" text-anchor="middle" dominant-baseline="central" class="hub-ring-text">' + inner + '</text>' : '') + '</svg>';
    }
    function scoreColor(v) { return v >= 80 ? '#12a150' : v >= 60 ? '#2848d6' : v >= 40 ? '#f59e0b' : '#e5397a'; }
    function memberName(id) { var m = s.members.filter(function (x) { return x.id === id; })[0]; return m ? m.name : ''; }

    /* ---------- feedback: toast + confetti ---------- */
    var toastBox = document.createElement('div');
    toastBox.className = 'hub-toasts'; toastBox.setAttribute('aria-live', 'polite');
    document.body.appendChild(toastBox);
    function toast(html, icon) {
        var t = document.createElement('div');
        t.className = 'hub-toast';
        t.innerHTML = (icon ? I(icon, 36) : '') + '<div>' + html + '</div>';
        toastBox.appendChild(t);
        while (toastBox.children.length > 3) toastBox.firstChild.remove();
        setTimeout(function () { t.classList.add('out'); }, 3200);
        setTimeout(function () { t.remove(); }, 3700);
    }
    function confetti() {
        if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
        setTimeout(burst, 60);          // let the tapped screen paint first; the celebration follows
    }
    function burst() {
        var low = (navigator.deviceMemory && navigator.deviceMemory <= 2) || (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 4);
        var cv = document.createElement('canvas'), ctx = cv.getContext('2d'), W = cv.width = innerWidth, Hh = cv.height = innerHeight;
        cv.className = 'hub-confetti'; document.body.appendChild(cv);
        var cols = ['#2848d6', '#ff8c1a', '#12a150', '#e5397a', '#f2a50c', '#7d97ff'], ps = [];
        for (var i = 0, n = low ? 60 : 140; i < n; i++) ps.push({ x: W / 2, y: Hh * 0.35, vx: (Math.random() - 0.5) * 14, vy: Math.random() * -14 - 4, s: 4 + Math.random() * 6, c: cols[i % cols.length], r: Math.random() * 6, vr: (Math.random() - 0.5) * 0.4 });
        var t0 = performance.now();
        (function frame(t) {
            ctx.clearRect(0, 0, W, Hh);
            ps.forEach(function (p) { p.vy += 0.35; p.x += p.vx; p.y += p.vy; p.r += p.vr; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c; ctx.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2); ctx.restore(); });
            if (t - t0 < 2200) requestAnimationFrame(frame); else cv.remove();
        })(t0);
    }

    /* ---------- analytics: counts and choices only, never amounts, names or answers ---------- */
    function stepKind(id) {             // 'ssy-k3f9a2b' -> 'ssy': drop member/policy ids so nothing personal is sent
        var ids = (s.members || []).concat(s.policies || []).map(function (x) { return x.id; }), p = id.split('-');
        return p.length > 1 && ids.indexOf(p[p.length - 1]) >= 0 ? p.slice(0, -1).join('-') : id;
    }
    function track(name, params) { try { if (typeof window.gtag === 'function') window.gtag('event', name, params || {}); } catch (e) { } }

    /* ---------- state changes ---------- */
    function commit(opts) {
        var before = H.level(H.xpTotal(s)).n;
        var secs = s.members.length ? H.profile(s).sections.filter(function (x) { return x.done && H.award(s, 'profile:' + x.id, x.xp); }) : [];
        var fresh = H.evaluateBadges(s);
        logScore();
        H.save(s);
        syncReminder();
        render();
        secs.forEach(function (x, k) { setTimeout(function () { toast('<b>Profile section complete: ' + esc(x.name) + '</b><br><small>+' + x.xp + ' XP</small>', x.icon); }, 150 + k * 500); });
        fresh.forEach(function (b, k) { setTimeout(function () { toast('<b>Badge unlocked: ' + esc(b.name) + '</b><br><small>' + esc(b.desc) + ' · +50 XP</small>', b.icon); }, 300 + k * 600); });
        var after = H.level(H.xpTotal(s));
        if (after.n > before) setTimeout(function () { toast('<b>Level up! You are now a ' + esc(after.name) + '</b>', 'star'); confetti(); }, 200);
        else if (fresh.length || (opts && opts.celebrate)) confetti();
    }
    function toggleHabit(id, on) {
        var d = H.today(); s.checks[d] = s.checks[d] || {};
        var was = !!s.checks[d][id];
        on = on === undefined ? !was : on;
        if (on === was) return;
        s.checks[d][id] = on;
        var habit = H.HABITS.filter(function (h) { return h.id === id; })[0];
        if (on) H.award(s, 'habit:' + d + ':' + id, habit.xp); else H.revoke(s, 'habit:' + d + ':' + id);
        if (on && H.checkedCount(s, d) === 1 && s.flags.gaCheckin !== d) {
            s.flags.gaCheckin = d;
            var st = H.streak(s);
            track('hub_daily_checkin', { streak_days: st });
            if ([3, 7, 14, 30, 60, 100].indexOf(st) >= 0) track('hub_streak_milestone', { streak_days: st });
        }
        if (H.checkedCount(s, d) === H.HABITS.length && H.award(s, 'perfect:' + d, 50)) setTimeout(function () { toast('<b>Perfect day!</b> +50 bonus XP', 'trophy'); }, 150);
        if (!on && H.checkedCount(s, d) < H.HABITS.length) H.revoke(s, 'perfect:' + d);
    }

    /* ---------- header + tabs ---------- */
    function header() {
        var xp = H.xpTotal(s), lv = H.level(xp), st = H.streak(s), sc = H.score(s);
        return '<div class="hub-head card">' +
            '<div class="hub-head-main"><div class="hub-avatar">' + I('family', 52) + '</div><div>' +
            '<div class="hub-hello">Namaste' + (s.family.name ? ', ' + esc(s.family.name) + ' family' : '') + '</div>' +
            '<div class="hub-sub">Level ' + lv.n + ' · ' + esc(lv.name) + ' · ' + xp + ' XP</div>' + bar(lv.pct, 'linear-gradient(90deg,#f2a50c,#ff7a1a)') + '</div></div>' +
            '<div class="hub-head-stats">' +
            '<button class="hub-stat hub-bell" data-action="inbox" aria-label="Notifications, ' + unread() + ' new">' + I('bell', 34) + (unread() ? '<i class="hub-dot">' + unread() + '</i>' : '') + '<small>alerts</small></button>' +
            '<button class="hub-stat" data-go="rewards" aria-label="Streak ' + st + ' days">' + I('flame', 34) + '<b>' + st + '</b><small>day streak</small></button>' +
            '<button class="hub-stat" data-go="health" aria-label="Money health score ' + sc.total + '">' + ring(sc.total / 100, 44, 6, scoreColor(sc.total), sc.total) + '<small>health</small></button>' +
            '</div></div>';
    }
    function tabs() {
        return '<nav class="hub-tabs" aria-label="Money Hub sections">' + VIEWS.map(function (v) {
            return '<button class="hub-tab' + (v[0] === view ? ' active' : '') + '" data-go="' + v[0] + '"' + (v[0] === view ? ' aria-current="page"' : '') + '>' + I(v[2], 26) + '<span>' + v[1] + '</span></button>';
        }).join('') + '</nav>';
    }

    /* ---------- views ---------- */
    function vToday() {
        var d = H.today(), checks = s.checks[d] || {}, done = H.checkedCount(s, d), n = H.HABITS.length;
        var budget = H.dailyBudget(s), spent = H.spentOn(s, d), month = H.spentMonth(s), plannedMonth = H.totals(s).spend;
        var tipIdx = H.tipOfDay(d), next = H.plan(s).filter(function (x) { return !x.done; })[0];
        var todays = s.log.filter(function (e) { return e.date === d; });
        return '<div class="hub-grid">' + forYou() +
            '<section class="card hub-card"><div class="hub-card-h">' + ring(done / n, 56, 7, '#12a150', done + '/' + n) +
            '<div><h2>Today\'s money habits</h2><p class="hub-muted">Tick them off for XP. Keep your streak alive!</p></div></div>' +
            '<ul class="hub-habits">' + H.HABITS.map(function (h) {
                var on = !!checks[h.id];
                return '<li><button class="hub-habit' + (on ? ' on' : '') + '" data-habit="' + h.id + '" aria-pressed="' + on + '">' + I(h.icon, 36) +
                    '<span class="hub-habit-t">' + esc(h.text) + '</span><span class="hub-xp">+' + h.xp + '</span><span class="hub-tick" aria-hidden="true">✓</span></button></li>';
            }).join('') + '</ul></section>' +

            '<section class="card hub-card"><div class="hub-card-h">' + I('wallet', 48) + '<div><h2>Spending today</h2><p class="hub-muted">' +
            (plannedMonth ? 'You can spend about <b>' + inr(budget) + '</b> today to stay on budget.' : 'Add your monthly budget in the Health tab to get a daily limit.') + '</p></div></div>' +
            '<div class="hub-kpis"><div><small>Spent today</small><b class="' + (plannedMonth && spent > budget ? 'hub-bad' : '') + '">' + inr(spent) + '</b></div><div><small>This month</small><b>' + inr(month) + '</b>' +
            (plannedMonth ? bar(month / plannedMonth, month > plannedMonth ? '#e5397a' : '') + '<small>of ' + inr(plannedMonth) + ' budget</small>' : '') + '</div></div>' +
            '<form class="hub-add" data-form="spend"><label class="visually-hidden" for="hubAmt">Amount</label>' +
            '<div class="input-group"><span class="input-group-text">₹</span><input id="hubAmt" class="form-control" type="number" inputmode="decimal" min="1" step="any" placeholder="Amount" required></div>' +
            '<div class="hub-chips" role="radiogroup" aria-label="Category">' + H.EXPENSE_CATS.map(function (c, k) {
                return '<label class="hub-chip"><input type="radio" name="cat" value="' + c[0] + '"' + (k === 1 ? ' checked' : '') + '><span>' + I(c[2], 20) + esc(c[1]) + '</span></label>';
            }).join('') + '</div>' +
            '<div class="hub-add-row">' + (s.members.length > 1 ? '<select class="form-select" name="member" aria-label="Who spent">' + s.members.map(function (m) { return '<option value="' + m.id + '">' + esc(m.name || m.relation) + '</option>'; }).join('') + '</select>' : '') +
            '<input class="form-control" name="note" maxlength="60" placeholder="Note (optional)" aria-label="Note"><button class="btn btn-primary rounded-pill px-4" type="submit">Add</button></div></form>' +
            (todays.length ? '<ul class="hub-log">' + todays.slice().reverse().map(function (e) {
                var c = H.EXPENSE_CATS.filter(function (x) { return x[0] === e.cat; })[0] || H.EXPENSE_CATS[8];
                return '<li>' + I(c[2], 28) + '<span>' + esc(c[1]) + (e.note ? ' · ' + esc(e.note) : '') + (e.member && s.members.length > 1 ? ' <small class="hub-muted">(' + esc(memberName(e.member)) + ')</small>' : '') + '</span><b>' + inr(e.amount) + '</b>' +
                    '<button class="hub-x" data-del="' + e.id + '" aria-label="Delete entry">×</button></li>';
            }).join('') + '</ul>' : '') + '</section>' +

            upcomingCard() + profileNudge() +
            '<section class="card hub-card hub-tip"><div class="hub-card-h">' + I('bulb', 48) + '<div><h2>Money tip of the day</h2></div></div>' +
            '<p class="hub-tip-text">' + esc(H.TIPS[tipIdx]) + '</p>' +
            (s.tipsRead[d] ? '<p class="hub-muted">✓ Read today · ' + Object.keys(s.tipsRead).length + ' tips so far</p>' : '<button class="btn btn-outline-primary rounded-pill" data-action="tip">Got it (+10 XP)</button>') + '</section>' +

            (next ? '<section class="card hub-card"><div class="hub-card-h">' + I(next.icon, 48) + '<div><small class="hub-muted">Your next step</small><h2>' + esc(next.title) + '</h2></div></div>' +
                bar(next.progress) + '<button class="btn btn-primary rounded-pill mt-3" data-go="plan">See how (+' + next.xp + ' XP)</button></section>' : '') +
            '</div>';
    }

    function upcomingCard() {
        var ev = H.upcoming(s, 30); if (!ev.length) return '';
        return '<section class="card hub-card"><div class="hub-card-h">' + I('bell', 48) + '<div><h2>Coming up</h2><p class="hub-muted">Premiums, EMIs and maturities in the next 30 days</p></div></div>' +
            '<ul class="hub-events">' + ev.slice(0, 6).map(function (e) {
                return '<li class="' + (e.days <= 3 ? 'soon' : '') + '">' + I(e.icon, 30) + '<span><b>' + esc(e.title) + '</b><small>' + (e.days === 0 ? 'Today' : e.days === 1 ? 'Tomorrow' : 'In ' + e.days + ' days') + ' · ' + fmtDate(e.date) + '</small></span><b>' + inr(e.amount) + '</b></li>';
            }).join('') + '</ul></section>';
    }
    function profileNudge() {
        var pr = H.profile(s), next = pr.sections.filter(function (x) { return !x.done; })[0];
        if (!next) return '';
        var target = { members: 'data-action="edit-members"', budget: 'data-action="edit"', about: 'data-go="tools/quiz"' }[next.id] || 'data-jump="' + next.id + '"';
        return '<section class="card hub-card hub-nudge"><div class="hub-card-h">' + ring(pr.pct, 56, 7, '#2848d6', Math.round(pr.pct * 100) + '%') +
            '<div><small class="hub-muted">Complete your profile</small><h2>Add your ' + next.name.toLowerCase() + '</h2><p class="hub-muted">Unlocks personalised recommendations · +' + next.xp + ' XP</p></div></div>' +
            '<button class="btn btn-primary rounded-pill" ' + target + '>Add now</button></section>';
    }
    function vPlan() {
        var steps = H.plan(s), done = steps.filter(function (x) { return x.done; }).length;
        return '<section class="card hub-card"><div class="hub-card-h">' + I('target', 56) + '<div><h2>Your step-by-step plan</h2>' +
            '<p class="hub-muted">' + done + ' of ' + steps.length + ' steps done. Each step earns XP and moves your health score.</p></div></div>' +
            '<div class="hub-milestones">' + steps.map(function (x, k) { return '<span class="' + (x.done ? 'on' : '') + '" title="' + esc(x.title) + '">' + (k + 1) + '</span>'; }).join('') + '</div></section>' +
            steps.map(function (x) {
                return '<section class="card hub-card hub-step' + (x.done ? ' done' : '') + '"><div class="hub-card-h">' + I(x.done ? 'check' : x.icon, 48) +
                    '<div><h3>' + esc(x.title) + '</h3><p class="hub-muted">' + esc(x.why) + '</p></div></div>' +
                    (x.progress > 0 && !x.done ? bar(x.progress) + '<small class="hub-muted">' + pct(x.progress) + '% there</small>' : '') +
                    '<ol class="hub-how">' + x.how.map(function (h) { return '<li>' + esc(h) + '</li>'; }).join('') + '</ol>' +
                    '<div class="hub-step-actions">' + (x.link ? '<a class="btn btn-outline-primary btn-sm rounded-pill" href="' + x.link[0] + '">' + esc(x.link[1]) + '</a>' : '') +
                    '<button class="btn btn-sm rounded-pill ' + (x.done ? 'btn-light' : 'btn-success') + '" data-step="' + x.id + '" data-xp="' + x.xp + '">' + (x.done ? 'Undo' : 'Mark done · +' + x.xp + ' XP') + '</button></div></section>';
            }).join('');
    }

    function donut(items, total) {
        var R = 60, C = 2 * Math.PI * R, acc = 0, cols = ['#2848d6', '#12a150', '#ff8c1a', '#e5397a', '#7d97ff', '#f2a50c', '#0d9488', '#6b4ce6', '#94a3b8'];
        var arcs = items.map(function (it, k) {
            var len = C * it[1] / total, a = '<circle r="' + R + '" cx="80" cy="80" fill="none" stroke="' + cols[k % cols.length] + '" stroke-width="26" stroke-dasharray="' + len.toFixed(2) + ' ' + (C - len).toFixed(2) + '" stroke-dashoffset="' + (-acc).toFixed(2) + '" transform="rotate(-90 80 80)"/>';
            acc += len; return a;
        }).join('');
        var legend = items.map(function (it, k) { return '<li><span style="background:' + cols[k % cols.length] + '"></span>' + esc(it[0]) + '<b>' + inr(it[1]) + '</b></li>'; }).join('');
        return '<div class="hub-donut"><svg viewBox="0 0 160 160" width="160" height="160" role="img" aria-label="Spending by category">' + arcs +
            '<text x="80" y="76" text-anchor="middle" class="hub-donut-small">per month</text><text x="80" y="96" text-anchor="middle" class="hub-donut-big">' + lakh(total) + '</text></svg><ul>' + legend + '</ul></div>';
    }
    function vHealth() {
        var sc = H.score(s), t = sc.t;
        var items = H.EXPENSE_CATS.map(function (c) { return [c[1], H.num(s.expenses[c[0]])]; }).filter(function (x) { return x[1] > 0; });
        if (t.emi) items.push(['EMIs', t.emi]);
        var total = items.reduce(function (a, x) { return a + x[1]; }, 0);
        return '<section class="card hub-card hub-score"><div class="hub-score-ring">' + ring(sc.total / 100, 150, 14, scoreColor(sc.total), sc.total) + '</div>' +
            '<div><small class="hub-muted">Family money health score</small><h2 style="color:' + scoreColor(sc.total) + '">' + sc.label + '</h2>' +
            '<p class="hub-muted">Based on six pillars that financial planners check first. Improve the weakest one to gain the most points.</p>' +
            '<div class="hub-step-actions"><button class="btn btn-outline-primary btn-sm rounded-pill" data-action="edit">Update my numbers</button>' +
            '<button class="btn btn-primary btn-sm rounded-pill" data-action="report">Share monthly report card</button></div></div></section>' +
            '<div class="hub-grid">' +
            '<section class="card hub-card"><h2 class="h5">Six pillars</h2><ul class="hub-pillars">' + H.PILLARS.map(function (p) {
                var v = sc.pillars[p.id];
                return '<li>' + I(p.icon, 40) + '<div><div class="hub-pillar-h"><b>' + p.name + '</b><span style="color:' + scoreColor(v.v) + '">' + v.v + '/100</span></div>' +
                    bar(v.v / 100, scoreColor(v.v)) + '<small class="hub-muted">' + esc(v.detail) + ' · target ' + esc(v.target) + '</small></div></li>';
            }).join('') + '</ul></section>' +
            '<section class="card hub-card"><h2 class="h5">Monthly picture</h2><div class="hub-kpis hub-kpis-4">' +
            '<div><small>Family income</small><b>' + inr(t.income) + '</b></div><div><small>Spending + EMIs</small><b>' + inr(t.spend + t.emi) + '</b></div>' +
            '<div><small>Left over</small><b class="' + (t.surplus < 0 ? 'hub-bad' : 'hub-good') + '">' + inr(t.surplus) + '</b></div><div><small>Net worth</small><b>' + lakh(t.netWorth) + '</b></div></div>' +
            (total ? donut(items, total) : '<p class="hub-muted">Add your monthly spending to see the breakdown.</p>') + '</section></div>' +
            '<p class="small hub-muted mt-2">Educational guidance only — not personalised investment advice. Check product details before you invest.</p>';
    }

    /* ---------- Profile: detailed family finances ---------- */
    var edit = null;   // { sec, item, isNew }
    var NOMINEE = {
        accounts: function (x) { return x.kind !== 'cash' && x.kind !== 'wallet'; },
        policies: function (x) { return H.kind(H.POLICY_KINDS, x.kind)[3] === 'life'; },
        holdings: function (x) { return x.kind !== 'house'; },
        loans: function () { return false; }, incomes: function () { return false; }, goals: function () { return false; }
    };
    var SECTIONS = {
        accounts: { title: 'Bank & savings', icon: 'piggy', noun: 'account or deposit', kinds: H.ACCOUNT_KINDS,
            intro: 'Savings and salary accounts, FDs, RDs and cash. Bank name and balance are enough.',
            fields: [
                { k: 'kind', label: 'Type', type: 'kind' },
                { k: 'bank', label: 'Bank / post office', type: 'text', ph: 'e.g. SBI', show: function (x) { return x.kind !== 'cash'; } },
                { k: 'member', label: 'Whose account', type: 'member' },
                { k: 'balance', label: 'Balance / amount today', type: 'money' },
                { k: 'monthly', label: 'Monthly deposit', type: 'money', show: function (x) { return x.kind === 'rd'; } },
                { k: 'rate', label: 'Interest rate', type: 'num', suffix: '%', show: function (x) { return x.kind === 'fd' || x.kind === 'rd' || x.kind === 'sweep'; } },
                { k: 'maturity', label: 'Maturity date', type: 'date', show: function (x) { return x.kind === 'fd' || x.kind === 'rd'; } },
                { k: 'emergency', label: 'Count this as emergency fund (I can use it within a day)', type: 'check' },
                { k: 'nominee', label: 'Nominee added', type: 'check', show: NOMINEE.accounts }
            ] },
        policies: { title: 'Insurance', icon: 'shield', noun: 'policy', kinds: H.POLICY_KINDS, none: 'noPolicies', noneText: 'We have no insurance',
            intro: 'Health, term life, LIC/endowment, ULIP and other policies, with premiums and renewal dates.',
            fields: [
                { k: 'kind', label: 'Type', type: 'kind' },
                { k: 'insurer', label: 'Insurer', type: 'text', ph: 'e.g. LIC, Star Health' },
                { k: 'covered', label: 'Who is covered', type: 'member', family: true },
                { k: 'cover', label: 'Cover / sum assured', type: 'money' },
                { k: 'premium', label: 'Premium amount', type: 'money' },
                { k: 'freq', label: 'Paid', type: 'freq' },
                { k: 'renewal', label: 'Next premium / renewal date', type: 'date' },
                { k: 'employer', label: 'Provided by my employer', type: 'check', show: function (x) { return H.kind(H.POLICY_KINDS, x.kind)[3] === 'health'; } },
                { k: 'nominee', label: 'Nominee added', type: 'check', show: NOMINEE.policies }
            ] },
        loans: { title: 'Loans & EMIs', icon: 'receipt', noun: 'loan', kinds: H.LOAN_KINDS, none: 'noLoans', noneText: 'We have no loans',
            intro: 'Home, car, personal and education loans, credit card dues and BNPL.',
            fields: [
                { k: 'kind', label: 'Type', type: 'kind' },
                { k: 'lender', label: 'Lender', type: 'text', ph: 'e.g. HDFC Bank' },
                { k: 'member', label: 'Borrower', type: 'member' },
                { k: 'outstanding', label: 'Amount still to repay', type: 'money' },
                { k: 'emi', label: 'EMI / monthly payment', type: 'money' },
                { k: 'rate', label: 'Interest rate', type: 'num', suffix: '% a year' },
                { k: 'monthsLeft', label: 'Months left', type: 'num', show: function (x) { return x.kind !== 'card'; } },
                { k: 'dueDay', label: 'EMI date (day of month)', type: 'num', min: 1, max: 31 }
            ] },
        holdings: { title: 'Investments', icon: 'chart', noun: 'investment', kinds: H.HOLDING_KINDS, none: 'noHoldings', noneText: 'We have no investments yet',
            intro: 'Mutual funds, stocks, EPF, PPF, NPS, gold, post office schemes and property.',
            fields: [
                { k: 'kind', label: 'Type', type: 'kind' },
                { k: 'name', label: 'Fund / scheme name (optional)', type: 'text', ph: 'e.g. Nifty 50 index fund' },
                { k: 'member', label: 'Whose investment', type: 'member' },
                { k: 'value', label: 'Current value', type: 'money' },
                { k: 'monthly', label: 'Monthly SIP / contribution', type: 'money', show: function (x) { return x.kind !== 'house' && x.kind !== 'realestate'; } },
                { k: 'emergency', label: 'Count this as emergency fund (liquid fund)', type: 'check', show: function (x) { return x.kind === 'mf_debt'; } },
                { k: 'nominee', label: 'Nominee added', type: 'check', show: NOMINEE.holdings }
            ] },
        incomes: { title: 'Other regular income', icon: 'coin', noun: 'income', kinds: H.INCOME_KINDS, none: 'noIncomes', noneText: 'No other income',
            intro: 'Rent, pension, interest payouts, dividends or side work — anything not in the take-home pay above.',
            fields: [
                { k: 'kind', label: 'Type', type: 'kind' },
                { k: 'name', label: 'Source (optional)', type: 'text', ph: 'e.g. Flat in Pune, SCSS' },
                { k: 'member', label: 'Who receives it', type: 'member' },
                { k: 'amount', label: 'Amount', type: 'money' },
                { k: 'freq', label: 'Received', type: 'freq' }
            ] },
        goals: { title: 'Family goals', icon: 'target', noun: 'goal', kinds: H.GOAL_KINDS,
            intro: 'Education, a home, a car, a wedding or a family trip — with a year and today\'s cost.',
            fields: [
                { k: 'kind', label: 'Goal', type: 'kind' },
                { k: 'name', label: 'Name it (optional)', type: 'text', ph: 'e.g. Anu\'s engineering' },
                { k: 'cost', label: 'Cost in today\'s money', type: 'money' },
                { k: 'year', label: 'Target year', type: 'num', min: 2026, max: 2090 },
                { k: 'saved', label: 'Already saved for it', type: 'money' },
                { k: 'monthly', label: 'Monthly SIP / saving towards it', type: 'money' }
            ] }
    };
    var SEC_ORDER = ['accounts', 'policies', 'loans', 'holdings', 'incomes', 'goals'];
    var FREQ_SHORT = { 12: '/month', 4: '/quarter', 2: '/half-year', 1: '/year' };
    function fmtDate(iso) { if (!iso) return ''; var d = new Date(iso + 'T12:00:00'); return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }); }
    function defaults(sec, x) {
        if (sec === 'accounts' && x.emergency === undefined) x.emergency = H.kind(H.ACCOUNT_KINDS, x.kind)[2];
        if (sec === 'loans' && !H.num(x.rate)) x.rate = H.kind(H.LOAN_KINDS, x.kind)[2];
        if (sec === 'policies' && !x.freq) x.freq = 1;
        if (sec === 'incomes' && !x.freq) x.freq = 12;
        if (sec === 'goals' && !H.num(x.year)) x.year = new Date().getFullYear() + 5;
        if (sec === 'policies' && !x.covered) x.covered = (s.members[0] || {}).id;
        if (x.member === undefined && sec !== 'policies' && sec !== 'goals') x.member = (s.members[0] || {}).id;
        return x;
    }
    function itemTitle(sec, x) {
        var k = H.kind(SECTIONS[sec].kinds, x.kind)[1], extra = x.bank || x.insurer || x.lender || x.name;
        return esc(k) + (extra ? ' <span class="hub-muted">· ' + esc(extra) + '</span>' : '');
    }
    function chip(text, cls) { return '<span class="hub-tag ' + (cls || '') + '">' + text + '</span>'; }
    function itemMeta(sec, x) {
        var bits = [], who = sec === 'policies' ? 'Covers ' + H.memberLabel(s, x.covered) : (s.members.length > 1 && x.member ? memberName(x.member) : '');
        if (who) bits.push(esc(who));
        if (sec === 'accounts') {
            if (H.num(x.monthly)) bits.push(inr(x.monthly) + '/month');
            if (H.num(x.rate)) bits.push(H.num(x.rate) + '%');
            if (x.maturity) bits.push('matures ' + fmtDate(x.maturity));
            if (x.emergency) bits.push(chip('Emergency fund', 'good'));
        }
        if (sec === 'policies') {
            if (H.num(x.premium)) bits.push(inr(x.premium) + (FREQ_SHORT[x.freq] || '/year'));
            if (x.renewal) bits.push('next ' + fmtDate(x.renewal));
            if (x.employer) bits.push(chip('Employer', 'warn'));
        }
        if (sec === 'loans') {
            if (H.num(x.emi)) bits.push('EMI ' + inr(x.emi));
            if (H.num(x.rate)) bits.push(H.num(x.rate) + '%');
            if (H.num(x.monthsLeft)) bits.push(H.num(x.monthsLeft) + ' months left');
            if (H.isCostly(x)) bits.push(chip('Costly', 'bad'));
        }
        if (sec === 'holdings') {
            if (H.num(x.monthly)) bits.push('SIP ' + inr(x.monthly) + '/month');
            if (x.emergency) bits.push(chip('Emergency fund', 'good'));
        }
        if (sec === 'incomes') { if (H.num(x.amount)) bits.push(inr(x.amount) + (FREQ_SHORT[x.freq] || '/month')); if (H.kind(H.INCOME_KINDS, x.kind)[2]) bits.push(chip('Passive', 'good')); }
        if (sec === 'goals') { bits.push('by ' + (H.num(x.year) || '')); if (H.num(x.saved)) bits.push(lakh(x.saved) + ' saved'); var gp = T.goalPlan(s, x); if (gp.years) bits.push(chip('Needs ' + inr(gp.sip) + '/mo', gp.on ? 'good' : 'warn')); }
        if (NOMINEE[sec](x)) bits.push(x.nominee ? chip('Nominee ✓', 'good') : chip('No nominee', 'warn'));
        return bits.join(' · ');
    }
    function itemAmount(sec, x) {
        if (sec === 'accounts') return [x.balance, 'balance'];
        if (sec === 'policies') return [x.cover, 'cover'];
        if (sec === 'loans') return [x.outstanding, 'to repay'];
        if (sec === 'incomes') return [H.num(x.amount) * (H.num(x.freq) || 12) / 12, 'a month'];
        if (sec === 'goals') return [x.cost, 'today\'s cost'];
        return [x.value, 'value'];
    }
    function sectionCard(sec) {
        var S = SECTIONS[sec], list = s[sec] || [], none = S.none && s.flags[S.none];
        var total = list.reduce(function (t, x) { return t + H.num(itemAmount(sec, x)[0]); }, 0);
        return '<section class="card hub-card hub-sec" id="sec-' + sec + '"><div class="hub-card-h">' + I(S.icon, 48) +
            '<div class="flex-grow-1"><h2>' + S.title + '</h2><p class="hub-muted">' + (list.length ? list.length + ' added · ' + lakh(total) : esc(S.intro)) + '</p></div>' +
            '<button class="btn btn-primary btn-sm rounded-pill" data-add="' + sec + '">+ Add</button></div>' +
            (list.length ? '<ul class="hub-items">' + list.map(function (x) {
                var amt = itemAmount(sec, x);
                return '<li><button class="hub-item" data-edit="' + sec + ':' + x.id + '" aria-label="Edit ' + esc(H.kind(S.kinds, x.kind)[1]) + '">' +
                    I(sec === 'policies' ? H.kind(H.POLICY_KINDS, x.kind)[2] : sec === 'goals' ? H.kind(H.GOAL_KINDS, x.kind)[2] : S.icon, 34) +
                    '<span class="hub-item-t"><b>' + itemTitle(sec, x) + '</b><small>' + itemMeta(sec, x) + '</small></span>' +
                    '<span class="hub-item-a"><b>' + lakh(H.num(amt[0])) + '</b><small>' + amt[1] + '</small></span></button></li>';
            }).join('') + '</ul>' :
                (none ? '<p class="hub-muted">✓ Marked as none. <button class="btn btn-link btn-sm p-0 align-baseline" data-none="' + sec + '">Undo</button></p>' :
                    (S.none ? '<button class="btn btn-outline-secondary btn-sm rounded-pill" data-none="' + sec + '">' + S.noneText + '</button>' : ''))) +
            '</section>';
    }
    function memberCard(m, t, steps) {
        var mine = steps.filter(function (x) { return x.id.indexOf('-' + m.id) > 0; });
        var ic = { Self: 'wallet', Spouse: 'heart', Son: 'cap', Daughter: 'cap', Father: 'shield', Mother: 'shield' }[m.relation] || 'star';
        var P = s.policies || [];
        var hasHealth = P.some(function (p) { return H.kind(H.POLICY_KINDS, p.kind)[3] === 'health' && H.covers(p, m.id); });
        var life = P.filter(function (p) { return H.kind(H.POLICY_KINDS, p.kind)[3] === 'life' && p.covered === m.id; }).reduce(function (a, p) { return a + H.num(p.cover); }, 0);
        var own = function (list, f) { return (s[list] || []).filter(function (x) { return x.member === m.id; }).reduce(function (a, x) { return a + H.num(x[f]); }, 0); };
        var saved = own('accounts', 'balance') + own('holdings', 'value'), owed = own('loans', 'outstanding');
        return '<section class="card hub-card hub-member"><div class="hub-card-h">' + I(ic, 52) + '<div><h3>' + esc(m.name || m.relation) + '</h3>' +
            '<p class="hub-muted">' + esc(m.relation) + (m.age ? ' · ' + esc(m.age) + ' yrs' : '') + (H.num(m.income) ? ' · earns ' + inr(m.income) + '/month' : '') + '</p></div></div>' +
            (t.has.policies || t.has.accounts || t.has.holdings || t.has.loans ? '<div class="hub-mtags">' +
                (t.has.policies ? chip(hasHealth ? 'Health cover ✓' : 'No health cover', hasHealth ? 'good' : 'bad') : '') +
                (t.has.policies && H.num(m.income) ? chip(life ? 'Life cover ' + lakh(life) : 'No life cover', life ? 'good' : 'bad') : '') +
                (saved ? chip('Savings ' + lakh(saved)) : '') + (owed ? chip('Loans ' + lakh(owed), 'warn') : '') + '</div>' : '') +
            (mine.length ? '<ul class="hub-mini mt-2">' + mine.map(function (x) { return '<li>' + (x.done ? '✓ ' : '→ ') + esc(x.title) + '</li>'; }).join('') + '</ul>' : '') + '</section>';
    }
    function vProfile() {
        var t = H.totals(s), pr = H.profile(s), steps = H.plan(s);
        var nextSec = pr.sections.filter(function (x) { return !x.done; })[0];
        var alloc = t.alloc, aTot = alloc.equity + alloc.debt + alloc.gold + alloc.realestate;
        var seg = function (v, c, l) { return v ? '<span style="width:' + (v / aTot * 100).toFixed(1) + '%;background:' + c + '" title="' + l + ' ' + Math.round(v / aTot * 100) + '%"></span>' : ''; };
        var leg = function (v, c, l) { return v ? '<li><i style="background:' + c + '"></i>' + l + ' <b>' + Math.round(v / aTot * 100) + '%</b></li>' : ''; };
        var banks = {};
        (s.accounts || []).forEach(function (a) { var k = H.kind(H.ACCOUNT_KINDS, a.kind)[1]; banks[k] = (banks[k] || 0) + H.num(a.balance); });
        return '<section class="card hub-card hub-prof"><div class="hub-card-h">' + ring(pr.pct, 64, 8, '#2848d6', Math.round(pr.pct * 100) + '%') +
            '<div><h2>Your family money profile</h2><p class="hub-muted">' + (pr.pct < 1 ? 'Complete each section to earn XP and unlock personalised recommendations.' : 'Profile complete! Keep it updated when anything changes.') + '</p></div></div>' +
            '<div class="hub-secchips">' + pr.sections.map(function (x) {
                var target = { members: 'edit-members', budget: 'edit' }[x.id];
                return '<button class="hub-secchip' + (x.done ? ' on' : '') + '" ' + (x.id === 'about' ? 'data-go="tools/quiz"' : target ? 'data-action="' + target + '"' : 'data-jump="' + x.id + '"') + '>' + I(x.done ? 'check' : x.icon, 24) +
                    '<span>' + x.name + '</span><em>' + (x.done ? '✓' : '+' + x.xp + ' XP') + '</em></button>';
            }).join('') + '</div>' +
            (nextSec ? '<p class="hub-muted mt-2 mb-0">Next: <b>' + nextSec.name + '</b> · +' + nextSec.xp + ' XP</p>' : '') + '</section>' +

            '<div class="hub-grid mt-3">' +
            '<section class="card hub-card"><h2 class="h5">Economic snapshot</h2><div class="hub-kpis">' +
            '<div><small>Savings & deposits</small><b>' + lakh(t.has.accounts ? t.bankTotal : t.liquid) + '</b></div>' +
            '<div><small>Investments</small><b>' + lakh(t.invested - t.lockedAcc) + '</b></div>' +
            '<div><small>Loans to repay</small><b class="' + (t.loanTotal ? 'hub-bad' : '') + '">' + lakh(t.loanTotal) + '</b></div>' +
            '<div><small>Net worth</small><b>' + lakh(t.netWorth) + '</b></div></div>' +
            '<ul class="hub-break">' +
            '<li>' + I('umbrella', 26) + '<span>Emergency fund</span><b>' + lakh(t.liquid) + '</b><small>' + t.efMonths.toFixed(1) + ' months</small></li>' +
            Object.keys(banks).map(function (k) { return '<li>' + I('piggy', 26) + '<span>' + esc(k) + '</span><b>' + lakh(banks[k]) + '</b></li>'; }).join('') +
            '<li>' + I('shield', 26) + '<span>Life cover</span><b>' + lakh(t.termCover) + '</b></li>' +
            '<li>' + I('heart', 26) + '<span>Health cover</span><b>' + lakh(t.healthCover) + '</b>' + (t.healthEmployer ? '<small>' + lakh(t.healthEmployer) + ' employer</small>' : '') + '</li>' +
            (t.premiumsYear ? '<li>' + I('receipt', 26) + '<span>Premiums</span><b>' + inr(t.premiumsYear) + '</b><small>a year</small></li>' : '') +
            (t.emi ? '<li>' + I('receipt', 26) + '<span>EMIs</span><b>' + inr(t.emi) + '</b><small>a month · ' + Math.round(t.debtRatio * 100) + '% of income</small></li>' : '') +
            (t.home ? '<li>' + I('home', 26) + '<span>Your home</span><b>' + lakh(t.home) + '</b></li>' : '') +
            '</ul>' +
            (!t.home && (s.loans || []).some(function (l) { return l.kind === 'home'; }) ? '<p class="small hub-muted mt-2 mb-0">You have a home loan: <button class="btn btn-link btn-sm p-0 align-baseline" data-add="holdings" data-kind="house">add your home\'s value</button> to see your true net worth.</p>' : '') +
            (aTot ? '<h3 class="h6 mt-3 mb-2">Investment mix</h3><div class="hub-stack">' + seg(alloc.equity, '#2848d6', 'Equity') + seg(alloc.debt, '#12a150', 'Debt / fixed income') + seg(alloc.gold, '#f2a50c', 'Gold') + seg(alloc.realestate, '#e5397a', 'Property') + '</div>' +
                '<ul class="hub-legend">' + leg(alloc.equity, '#2848d6', 'Equity') + leg(alloc.debt, '#12a150', 'Debt') + leg(alloc.gold, '#f2a50c', 'Gold') + leg(alloc.realestate, '#e5397a', 'Property') + '</ul>' : '') +
            '</section>' +
            '<section class="card hub-card hub-privacy"><div class="hub-card-h">' + I('shield', 44) + '<div><h2 class="h6 mb-1">Stay safe</h2>' +
            '<p class="hub-muted mb-0">Never enter account numbers, policy numbers, card numbers, passwords, PINs or OTPs. Bank names and amounts are all the Money Hub needs, and they stay on this device.</p></div></div></section>' +
            '</div>' +

            '<h2 class="hub-h">Family members</h2><div class="hub-grid">' + s.members.map(function (m) { return memberCard(m, t, steps); }).join('') +
            '<section class="card hub-card hub-addcard"><button class="btn btn-outline-primary rounded-pill" data-action="edit-members">+ Add or edit family members</button></section></div>' +
            '<h2 class="hub-h">Money details</h2><div class="hub-grid">' + SEC_ORDER.map(sectionCard).join('') + '</div>';
    }

    /* ---------- item editor (bottom sheet) ---------- */
    function openEditor(sec, id, kindId) {
        var src = id ? (s[sec] || []).filter(function (x) { return x.id === id; })[0] : null;
        edit = { sec: sec, isNew: !src, item: defaults(sec, src ? JSON.parse(JSON.stringify(src)) : { id: H.uid(), kind: kindId || SECTIONS[sec].kinds[0][0] }) };
        render();
        var f = document.querySelector('.hub-sheet select, .hub-sheet input'); if (f) f.focus();
    }
    function fieldHtml(f, x) {
        var id = 'it_' + f.k, v = x[f.k], lab = '<label class="form-label" for="' + id + '">' + f.label + '</label>';
        if (f.type === 'check') return '<div class="form-check mb-2"><input class="form-check-input" type="checkbox" id="' + id + '" name="' + f.k + '"' + (v ? ' checked' : '') + '><label class="form-check-label" for="' + id + '">' + f.label + '</label></div>';
        if (f.type === 'kind') return '<div class="mb-3">' + lab + '<select class="form-select" id="' + id + '" name="kind">' + SECTIONS[edit.sec].kinds.map(function (k) { return '<option value="' + k[0] + '"' + (k[0] === v ? ' selected' : '') + '>' + esc(k[1]) + '</option>'; }).join('') + '</select></div>';
        if (f.type === 'member') return '<div class="mb-3">' + lab + '<select class="form-select" id="' + id + '" name="' + f.k + '">' + (f.family ? '<option value="family"' + (v === 'family' ? ' selected' : '') + '>Whole family (floater)</option>' : '') +
            s.members.map(function (m) { return '<option value="' + m.id + '"' + (m.id === v ? ' selected' : '') + '>' + esc(m.name || m.relation) + '</option>'; }).join('') + '</select></div>';
        if (f.type === 'freq') return '<div class="mb-3">' + lab + '<select class="form-select" id="' + id + '" name="freq">' + H.FREQS.map(function (q) { return '<option value="' + q[0] + '"' + (+v === q[0] ? ' selected' : '') + '>' + q[1] + '</option>'; }).join('') + '</select></div>';
        if (f.type === 'money') return '<div class="mb-3">' + lab + '<div class="input-group"><span class="input-group-text">₹</span><input class="form-control" id="' + id + '" name="' + f.k + '" type="number" inputmode="decimal" min="0" step="any" value="' + (H.num(v) || '') + '" placeholder="0"></div></div>';
        if (f.type === 'num') return '<div class="mb-3">' + lab + '<div class="input-group"><input class="form-control" id="' + id + '" name="' + f.k + '" type="number" inputmode="decimal" min="' + (f.min || 0) + '"' + (f.max ? ' max="' + f.max + '"' : '') + ' step="any" value="' + (H.num(v) || '') + '">' + (f.suffix ? '<span class="input-group-text">' + f.suffix + '</span>' : '') + '</div></div>';
        if (f.type === 'date') return '<div class="mb-3">' + lab + '<input class="form-control" id="' + id + '" name="' + f.k + '" type="date" value="' + esc(v || '') + '"></div>';
        return '<div class="mb-3">' + lab + '<input class="form-control" id="' + id + '" name="' + f.k + '" maxlength="40" autocomplete="off" placeholder="' + esc(f.ph || '') + '" value="' + esc(v || '') + '"></div>';
    }
    function vSheet() {
        var S = SECTIONS[edit.sec], x = edit.item;
        return '<div class="hub-sheet" role="dialog" aria-modal="true" aria-labelledby="hubSheetT"><div class="hub-sheet-bg" data-action="sheet-close"></div>' +
            '<form class="hub-sheet-card" data-form="item"><div class="hub-card-h">' + I(S.icon, 44) + '<div><h2 id="hubSheetT">' + (edit.isNew ? 'Add ' : 'Edit ') + S.noun + '</h2>' +
            '<p class="hub-muted">' + esc(S.title) + (edit.isNew ? ' · earns XP when the section is complete' : '') + '</p></div>' +
            '<button type="button" class="hub-x ms-auto" data-action="sheet-close" aria-label="Close">×</button></div>' +
            '<div class="hub-2col">' + S.fields.filter(function (f) { return !f.show || f.show(x); }).map(function (f) { return fieldHtml(f, x); }).join('') + '</div>' +
            '<p class="small hub-muted">Do not enter account, policy or card numbers.</p>' +
            '<div class="hub-wiz-nav">' + (edit.isNew ? '<span></span>' : '<button type="button" class="btn btn-outline-danger rounded-pill" data-action="item-delete">Delete</button>') +
            '<button class="btn btn-primary rounded-pill px-4" type="submit">Save</button></div></form></div>';
    }
    function readSheet() {
        var f = document.querySelector('[data-form="item"]'), x = edit.item; if (!f) return;
        SECTIONS[edit.sec].fields.forEach(function (fd) {
            var e = f.elements[fd.k]; if (!e) return;
            if (fd.type === 'check') x[fd.k] = e.checked;
            else if (fd.type === 'money' || fd.type === 'num' || fd.type === 'freq') x[fd.k] = H.num(e.value);
            else x[fd.k] = e.value.trim();
        });
    }
    function saveSheet() {
        readSheet();
        var sec = edit.sec, x = edit.item, list = s[sec] = s[sec] || [];
        var i = list.map(function (y) { return y.id; }).indexOf(x.id);
        if (i >= 0) list[i] = x; else list.push(x);
        if (SECTIONS[sec].none) delete s.flags[SECTIONS[sec].none];
        var wasNew = edit.isNew; edit = null;
        commit();
        toast('<b>' + (wasNew ? 'Added' : 'Saved') + '</b> · your score and plan are updated', 'check');
    }

    function vRewards() {
        var xp = H.xpTotal(s), lv = H.level(xp), st = H.streak(s), best = H.bestStreak(s), r = s.settings.reminder;
        var got = H.BADGES.filter(function (b) { return s.badges[b.id]; }).length;
        return '<div class="hub-grid">' +
            '<section class="card hub-card hub-level"><div class="hub-card-h">' + I('star', 64) + '<div><small class="hub-muted">Level ' + lv.n + '</small><h2>' + esc(lv.name) + '</h2>' +
            '<p class="hub-muted">' + xp + ' XP · ' + (lv.to - xp) + ' XP to level ' + (lv.n + 1) + '</p></div></div>' + bar(lv.pct, 'linear-gradient(90deg,#f2a50c,#ff7a1a)') +
            '<div class="hub-kpis mt-3"><div>' + I('flame', 30) + '<small>Current streak</small><b>' + st + (st === 1 ? ' day' : ' days') + '</b></div><div>' + I('trophy', 30) + '<small>Best streak</small><b>' + best + (best === 1 ? ' day' : ' days') + '</b></div></div></section>' +
            '<section class="card hub-card"><h2 class="h5">Badges · ' + got + '/' + H.BADGES.length + '</h2><ul class="hub-badges">' + H.BADGES.map(function (b) {
                var on = !!s.badges[b.id];
                return '<li class="' + (on ? 'on' : '') + '" title="' + esc(b.desc) + '">' + I(b.icon, 46, on ? b.name : '') + '<b>' + esc(b.name) + '</b><small>' + esc(on ? 'Earned ' + s.badges[b.id] : b.desc) + '</small></li>';
            }).join('') + '</ul></section>' +
            notifyCard() +
            '<section class="card hub-card"><div class="hub-card-h">' + I('shield', 48) + '<div><h2 class="h5">Your data, your device</h2><p class="hub-muted">Everything you enter is stored only in this browser. Nothing is sent to Nivesguru.</p></div></div>' +
            '<div class="hub-step-actions"><button class="btn btn-outline-primary btn-sm rounded-pill" data-action="export">Download backup</button>' +
            '<label class="btn btn-outline-secondary btn-sm rounded-pill mb-0">Restore backup<input type="file" accept="application/json" id="hubImport" hidden></label>' +
            '<button class="btn btn-outline-danger btn-sm rounded-pill" data-action="reset">Delete all data</button></div></section></div>';
    }

    /* ---------- Planning tools ---------- */
    var toolOpts = {};
    function opt(id, k, def) { var o = toolOpts[id] = toolOpts[id] || {}; return o[k] !== undefined ? o[k] : def; }
    function monthYear(months) { var d = new Date(); d.setMonth(d.getMonth() + months); return d.toLocaleDateString('en-IN', { month: 'short', year: 'numeric' }); }
    function slider(tool, k, label, val, min, max, step, fmt) {
        return '<div class="hub-sl"><label for="op_' + k + '">' + label + ' <b data-v="' + k + '">' + fmt(val) + '</b></label>' +
            '<input type="range" class="form-range" id="op_' + k + '" data-opt="' + k + '" data-fmt="' + (fmt === inr ? 'inr' : fmt === pctFmt ? 'pct' : fmt === yrs ? 'yrs' : 'n') + '" min="' + min + '" max="' + max + '" step="' + step + '" value="' + val + '"></div>';
    }
    function pctFmt(v) { return v + '%'; }
    function yrs(v) { return v + (+v === 1 ? ' year' : ' years'); }
    function plain(v) { return String(v); }
    var FMT = { inr: inr, pct: pctFmt, yrs: yrs, n: plain };
    function insight(icon, html, cls) { return '<div class="hub-insight ' + (cls || '') + '">' + I(icon, 30) + '<p>' + html + '</p></div>'; }
    function lineChart(lines, xLabels, opts) {
        opts = opts || {};
        var W = 640, Hh = 220, P = { l: 8, r: 8, t: 14, b: 26 }, all = [];
        lines.forEach(function (l) { all = all.concat(l.data); });
        var max = Math.max.apply(null, all.concat(opts.hline || 0, 1)) * 1.08, n = lines[0].data.length;
        var x = function (i) { return P.l + (W - P.l - P.r) * (n > 1 ? i / (n - 1) : 0); }, y = function (v) { return P.t + (Hh - P.t - P.b) * (1 - v / max); };
        var paths = lines.map(function (l) {
            var d = l.data.map(function (v, i) { return (i ? 'L' : 'M') + x(i).toFixed(1) + ' ' + y(v).toFixed(1); }).join(' ');
            var area = l.fill ? '<path d="' + d + ' L' + x(n - 1).toFixed(1) + ' ' + y(0) + ' L' + x(0) + ' ' + y(0) + 'Z" fill="' + l.color + '" opacity=".12"/>' : '';
            return area + '<path d="' + d + '" fill="none" stroke="' + l.color + '" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"' + (l.dash ? ' stroke-dasharray="6 6"' : '') + '/>';
        }).join('');
        var hl = opts.hline ? '<line x1="' + P.l + '" x2="' + (W - P.r) + '" y1="' + y(opts.hline) + '" y2="' + y(opts.hline) + '" stroke="#e5397a" stroke-width="2" stroke-dasharray="4 5"/><text x="' + (W - P.r) + '" y="' + (y(opts.hline) - 6) + '" text-anchor="end" class="hub-ch-t" fill="#e5397a">' + esc(opts.hlabel || '') + '</text>' : '';
        var ticks = xLabels.map(function (t, i) { return t === '' ? '' : '<text x="' + x(i) + '" y="' + (Hh - 6) + '" text-anchor="' + (i === 0 ? 'start' : i === n - 1 ? 'end' : 'middle') + '" class="hub-ch-t">' + esc(t) + '</text>'; }).join('');
        var leg = '<ul class="hub-legend">' + lines.map(function (l) { return '<li><i style="background:' + l.color + '"></i>' + esc(l.name) + '</li>'; }).join('') + '</ul>';
        return '<svg class="hub-chart" viewBox="0 0 ' + W + ' ' + Hh + '" role="img" aria-label="' + esc(opts.label || 'Chart') + '"><line x1="' + P.l + '" x2="' + (W - P.r) + '" y1="' + y(0) + '" y2="' + y(0) + '" class="hub-ch-axis"/>' + hl + paths + ticks + '</svg>' + leg;
    }
    function pyramidSvg(py) {
        var L = py.layers, n = L.length, W = 340, rowH = 34, gap = 4, Hh = n * (rowH + gap);
        var col = { done: '#12a150', partial: '#f2a50c', missing: 'var(--ng-surface-3)', optional: 'var(--ng-surface-2)', 'optional-on': '#8b5cf6' };
        var txt = { done: '#fff', partial: '#3b2a00', missing: 'var(--ng-muted)', optional: 'var(--ng-muted)', 'optional-on': '#fff' };
        var short = { ef: 'Emergency fund', health: 'Health insurance', life: 'Term life cover', debt: 'No costly debt', safe: 'EPF · PPF · NPS', growth: 'Equity SIPs', gold: 'Gold', sat: 'Satellite' };
        var out = L.map(function (l, i) {          // i = 0 is the base
            var yTop = Hh - (i + 1) * (rowH + gap), w0 = W - i * (W - 70) / n, w1 = W - (i + 1) * (W - 70) / n;
            var x0 = (W - w0) / 2, x1 = (W - w1) / 2;
            var pts = [x0, yTop + rowH, W - x0, yTop + rowH, W - x1, yTop, x1, yTop].map(function (v) { return v.toFixed(1); });
            var fillW = l.status === 'partial' ? '<clipPath id="pc' + i + '"><rect x="' + x0 + '" y="' + yTop + '" width="' + ((W - 2 * x0) * l.pct).toFixed(1) + '" height="' + rowH + '"/></clipPath><polygon clip-path="url(#pc' + i + ')" points="' + pts.join(' ') + '" fill="#f2a50c"/>' : '';
            return '<g class="hub-py-l" data-layer="' + l.id + '"><polygon points="' + pts.join(' ') + '" fill="' + (l.status === 'partial' ? 'var(--ng-surface-3)' : col[l.status]) + '"' + (l.status === 'missing' || l.status === 'optional' ? ' stroke="var(--ng-border)" stroke-dasharray="4 3"' : '') + '/>' + fillW +
                '<text x="' + W / 2 + '" y="' + (yTop + rowH / 2) + '" text-anchor="middle" dominant-baseline="central" fill="' + (l.status === 'partial' ? 'var(--ng-heading)' : txt[l.status]) + '" class="hub-py-t">' + (l.status === 'done' ? '✓ ' : '') + short[l.id] + '</text></g>';
        }).join('');
        return '<svg class="hub-pyramid" viewBox="0 0 ' + W + ' ' + Hh + '" role="img" aria-label="Investment pyramid: ' + py.done + ' of ' + py.total + ' layers complete">' + out + '</svg>';
    }

    var TOOLV = {
        emergency: {
            inputs: function () {
                var e = T.emergency(s);
                return slider('emergency', 'months', 'Target', opt('emergency', 'months', e.months), 3, 12, 1, function (v) { return v + ' months'; }) +
                    slider('emergency', 'save', 'I can set aside', opt('emergency', 'save', e.save), 0, Math.max(50000, round500(H.totals(s).surplus)), 500, inr) + '<small class="hub-muted">per month</small>';
            },
            out: function () {
                var e = T.emergency(s, { months: opt('emergency', 'months'), save: opt('emergency', 'save') });
                var splitTot = e.split.reduce(function (a, x) { return a + x[1]; }, 0) || 1, cols = ['#2848d6', '#12a150', '#f2a50c'];
                return '<div class="hub-tool-hero">' + ring(e.pct, 120, 12, e.pct >= 1 ? '#12a150' : '#2848d6', Math.round(e.pct * 100) + '%') +
                    '<div><small class="hub-muted">You have</small><div class="hub-bigv">' + lakh(e.have) + '</div><p class="hub-muted mb-1">' + e.covered.toFixed(1) + ' months of expenses (' + inr(e.monthly) + '/month incl. EMIs and premiums)</p>' +
                    '<p class="mb-0">Target: <b>' + lakh(e.target) + '</b> · ' + e.months + ' months</p></div></div>' +
                    (e.gap ? insight('target', e.save ? 'Saving <b>' + inr(e.save) + '/month</b> closes the ' + lakh(e.gap) + ' gap in <b>' + e.monthsToFill + ' months</b> — by ' + monthYear(e.monthsToFill) + '.' : 'Set an amount above to see when your fund will be ready.') :
                        insight('check', '<b>Your safety net is complete.</b> Top it up whenever your expenses go up.', 'good')) +
                    '<h3 class="h6 mt-3">Milestones</h3><ul class="hub-ms">' + e.steps.map(function (st) {
                        return '<li class="' + (st.done ? 'on' : '') + '"><span>' + (st.done ? '✓' : st.months) + '</span><b>' + st.months + (st.months === 1 ? ' month' : ' months') + '</b><small>' + lakh(st.amount) + '</small></li>';
                    }).join('') + '</ul>' +
                    '<h3 class="h6 mt-3">Where to keep it</h3><div class="hub-stack">' + e.split.map(function (x, k) { return x[1] ? '<span style="width:' + (x[1] / splitTot * 100).toFixed(1) + '%;background:' + cols[k] + '"></span>' : ''; }).join('') + '</div>' +
                    '<ul class="hub-legend">' + e.split.map(function (x, k) { return x[1] ? '<li><i style="background:' + cols[k] + '"></i>' + x[0] + ' <b>' + lakh(x[1]) + '</b></li>' : ''; }).join('') + '</ul>' +
                    insight('bulb', esc(e.why) + (s.answers.job ? '' : ' <button class="btn btn-link btn-sm p-0 align-baseline" data-go="tools/quiz">Tell us your job type</button> for a sharper target.')) +
                    '<div class="hub-step-actions"><button class="btn btn-outline-primary btn-sm rounded-pill" data-add="accounts" data-kind="savings">+ Add a savings account</button><button class="btn btn-outline-primary btn-sm rounded-pill" data-add="accounts" data-kind="sweep">+ Add a sweep-in FD</button></div>';
            }
        },
        income: {
            out: function () {
                var x = T.income(s), cols = ['#2848d6', '#12a150', '#f2a50c', '#e5397a', '#8b5cf6', '#06b6d4', '#64748b'];
                return '<div class="hub-tool-hero">' + ring(Math.min(1, x.ratio), 120, 12, '#12a150', Math.round(x.ratio * 100) + '%') +
                    '<div><small class="hub-muted">Money that comes without working</small><div class="hub-bigv">' + inr(x.passive) + '<small>/month</small></div>' +
                    '<p class="hub-muted mb-1">covers ' + Math.round(x.ratio * 100) + '% of your ' + inr(x.need) + ' monthly needs</p><span class="hub-tag good">' + esc(x.stage) + '</span></div></div>' +
                    '<h3 class="h6 mt-3">Your income streams · ' + inr(x.total) + '/month</h3>' +
                    (x.streams.length ? '<div class="hub-stack">' + x.streams.map(function (st, k) { return '<span style="width:' + (st.amount / x.total * 100).toFixed(1) + '%;background:' + cols[k % cols.length] + '"></span>'; }).join('') + '</div>' +
                        '<ul class="hub-legend">' + x.streams.map(function (st, k) { return '<li><i style="background:' + cols[k % cols.length] + '"></i>' + esc(st.label) + ' <b>' + inr(st.amount) + '</b>' + (st.passive ? ' <span class="hub-tag good">passive</span>' : '') + '</li>'; }).join('') + '</ul>' : '<p class="hub-muted">Add family members\' income to see your streams.</p>') +
                    (x.sources <= 1 ? insight('shield', '<b>One income pays for everything.</b> A second stream — rent, interest from SCSS/MIS, or freelance work — protects the family if that income stops.', 'warn') :
                        x.dependence > 0.8 ? insight('shield', 'One source brings in ' + Math.round(x.dependence * 100) + '% of income. Grow the others to spread the risk.', 'warn') : '') +
                    insight('coin', 'Your investments of ' + lakh(H.totals(s).invested) + ' could pay about <b>' + inr(x.safeDraw) + '/month</b> at a cautious 4% withdrawal rate.') +
                    (x.corpusForFree ? insight('flame', 'To cover all expenses from investments you would need about <b>' + lakh(x.corpusForFree) + '</b> (today\'s money). Every SIP moves this meter.') : '') +
                    '<div class="hub-step-actions"><button class="btn btn-primary btn-sm rounded-pill" data-add="incomes">+ Add rent, pension or other income</button><a class="btn btn-outline-primary btn-sm rounded-pill" href="/post-office-monthly-income-scheme-mis-calculator">MIS income calculator</a></div>';
            }
        },
        retirement: {
            inputs: function () {
                var r = T.retirement(s);
                return slider('retirement', 'retireAge', 'Retire at age', opt('retirement', 'retireAge', r.retireAge), Math.max(40, r.age + 1), 70, 1, plain) +
                    slider('retirement', 'spend', 'Monthly expenses (today\'s money)', opt('retirement', 'spend', Math.round(r.spendNow / 1000) * 1000), 5000, Math.max(300000, round500(r.spendNow * 2)), 1000, inr) +
                    slider('retirement', 'stepUp', 'Raise my SIP every year by', opt('retirement', 'stepUp', 0), 0, 20, 1, pctFmt) +
                    '<details class="hub-more"><summary>Assumptions</summary>' +
                    slider('retirement', 'inflation', 'Inflation', opt('retirement', 'inflation', 6), 3, 9, 0.5, pctFmt) +
                    slider('retirement', 'ret', 'Return before retirement', opt('retirement', 'ret', r.pre), 6, 14, 0.5, pctFmt) +
                    slider('retirement', 'lifeTo', 'Plan money until age', opt('retirement', 'lifeTo', 85), 75, 100, 1, plain) + '</details>';
            },
            out: function () {
                var o = toolOpts.retirement || {}, r = T.retirement(s, o), ok = r.pct >= 1;
                var step = Math.max(1, Math.ceil(r.series.length / 6));
                return '<div class="hub-tool-hero">' + ring(Math.min(1, r.pct), 120, 12, ok ? '#12a150' : r.pct >= 0.6 ? '#f2a50c' : '#e5397a', Math.round(Math.min(1, r.pct) * 100) + '%') +
                    '<div><small class="hub-muted">' + (r.years ? 'At ' + r.retireAge + ', in ' + r.years + ' years' : 'You are retired') + '</small><div class="hub-bigv">' + lakh(r.projected) + '</div>' +
                    '<p class="hub-muted mb-1">projected vs <b>' + lakh(r.need) + '</b> needed</p>' +
                    '<span class="hub-tag ' + (ok ? 'good' : 'warn') + '">' + (ok ? 'On track' : Math.round(r.pct * 100) + '% on track') + '</span></div></div>' +
                    (r.years ? lineChart([{ name: 'Your path', data: r.series.map(function (p) { return p[1]; }), color: '#2848d6', fill: true }].concat(r.gap ? [{ name: 'With the extra SIP', data: r.series.map(function (p) { return p[2]; }), color: '#12a150', dash: true }] : []),
                        r.series.map(function (p, i) { return i % step === 0 || i === r.series.length - 1 ? 'Age ' + p[0] : ''; }), { hline: r.need, hlabel: 'Needed ' + lakh(r.need), label: 'Retirement corpus projection' }) : '') +
                    '<div class="hub-kpis mt-2"><div><small>Expenses at ' + r.retireAge + '</small><b>' + inr(r.spendThen) + '/mo</b><small>' + inr(r.spendNow) + ' today, ' + r.infl + '% inflation</small></div>' +
                    '<div><small>Money lasts until</small><b class="' + (r.lastsTo > r.lifeTo ? 'hub-good' : 'hub-bad') + '">' + (r.lastsTo > r.lifeTo ? 'Age ' + r.lifeTo + '+' : 'Age ' + r.lastsTo) + '</b><small>at ' + r.post + '% after retiring</small></div></div>' +
                    (r.gap && r.years ? insight('target', 'Close the gap with an extra SIP of <b>' + inr(r.extraSip) + '/month</b> — or start with <b>' + inr(r.extraSipStep) + '</b> and raise it 10% every year.') : '') +
                    (r.passiveThen ? insight('coin', 'Your rent/pension income (' + inr(r.passiveThen) + '/month by then) is already counted.', 'good') : '') +
                    insight('bulb', 'Counts all your investments (' + lakh(r.pot) + ') and current SIPs (' + inr(r.sip) + '/month). EPF, PPF and NPS are the safest base; equity index funds do the heavy lifting over 10+ years.') +
                    '<div class="hub-step-actions"><a class="btn btn-outline-primary btn-sm rounded-pill" href="/retirement-calculator">Detailed retirement calculator</a><a class="btn btn-outline-primary btn-sm rounded-pill" href="/step-up-sip-calculator">Step-up SIP calculator</a></div>';
            }
        },
        portfolio: {
            out: function () {
                var p = T.portfolio(s), names = { equity: 'Equity', debt: 'Debt / fixed income', gold: 'Gold' }, cols = { equity: '#2848d6', debt: '#12a150', gold: '#f2a50c' };
                if (!p.fin) return insight('chart', 'Add your investments (mutual funds, EPF, PPF, gold…) in your profile to check your mix.') +
                    '<div class="hub-step-actions"><button class="btn btn-primary btn-sm rounded-pill" data-add="holdings">+ Add an investment</button></div>';
                return '<div class="hub-tool-hero">' + ring(p.health / 100, 120, 12, scoreColor(p.health), p.health) +
                    '<div><small class="hub-muted">Mix score</small><div class="hub-bigv">' + lakh(p.fin) + '</div><p class="hub-muted mb-1">in financial investments' + (p.alloc.realestate ? ' + ' + lakh(p.alloc.realestate) + ' property' : '') + '</p>' +
                    '<button class="hub-tag" data-go="tools/quiz">' + (p.risk.done ? 'Risk profile: ' + esc(p.risk.profile.name) : 'Take the risk quiz →') + '</button></div></div>' +
                    '<h3 class="h6 mt-3">Now vs the right mix for you</h3><ul class="hub-mix">' + p.moves.map(function (m) {
                        return '<li><span>' + names[m.k] + '</span><div class="hub-mixbar"><i style="width:' + Math.min(100, m.now).toFixed(1) + '%;background:' + cols[m.k] + '"></i><em style="left:' + m.target + '%" title="Target ' + m.target + '%"></em></div><b>' + Math.round(m.now) + '%</b><small>target ' + m.target + '%</small></li>';
                    }).join('') + '</ul>' +
                    p.moves.filter(function (m) { return Math.abs(m.drift) >= 5; }).map(function (m) {
                        return insight(m.amount > 0 ? 'rocket' : 'shield', (m.amount > 0 ? 'Add about <b>' + lakh(m.amount) + '</b> to ' : 'You have about <b>' + lakh(-m.amount) + '</b> more than needed in ') + names[m.k].toLowerCase() + '. ' +
                            (m.amount > 0 ? 'Point new SIPs here first — no need to sell anything.' : 'Pause new money here and let other parts catch up.'));
                    }).join('') +
                    '<div class="hub-kpis mt-2"><div><small>Expected return now</small><b>' + p.blended.toFixed(1) + '%</b><small>a year, long term</small></div><div><small>With the target mix</small><b class="hub-good">' + p.targetRet.toFixed(1) + '%</b><small>a year, long term</small></div></div>' +
                    p.warn.map(function (w) { return insight('receipt', esc(w), 'warn'); }).join('') +
                    insight('bulb', 'Target: equity ' + p.target.equity + '% (age and risk based), gold 10%, rest in debt (EPF, PPF, FDs, debt funds). Rebalance once a year, not every month.');
            }
        },
        pyramid: {
            out: function () {
                var py = T.pyramid(s);
                return '<div class="hub-tool-hero hub-py-hero"><div><small class="hub-muted">Your investor stage</small><div class="hub-bigv">' + esc(py.stage) + '</div><p class="hub-muted mb-0">' + py.done + ' of ' + py.total + ' core layers in place</p></div></div>' +
                    pyramidSvg(py) +
                    (py.topHeavy ? insight('receipt', '<b>Upside-down pyramid:</b> you have market investments but the safety layers at the bottom are missing. One emergency could force you to sell at a loss — build the base first.', 'bad') : '') +
                    (py.tooMuchSat ? insight('receipt', 'Satellite bets are over 25% of your investments. Keep them to 10–15%.', 'warn') : '') +
                    '<ol class="hub-layers">' + py.layers.slice().reverse().map(function (l) {
                        var btn = l.status === 'done' || !l.act ? '' : l.tool ? '<button class="btn btn-link btn-sm p-0" data-go="tools/' + l.tool + '">' + esc(l.act) + ' →</button>' : '<button class="btn btn-link btn-sm p-0" data-jump="' + l.jump + '">' + esc(l.act) + ' →</button>';
                        return '<li class="' + l.status + '">' + I(l.status === 'done' ? 'check' : l.icon, 34) + '<div><b>' + esc(l.name) + '</b>' + (l.optional ? '' : '<span class="hub-tag ' + (l.status === 'done' ? 'good' : l.status === 'partial' ? 'warn' : 'bad') + '">' + (l.status === 'done' ? 'Done' : l.status === 'partial' ? Math.round(l.pct * 100) + '%' : 'Missing') + '</span>') +
                            '<small>' + esc(l.desc) + '</small>' + btn + '</div></li>';
                    }).join('') + '</ol>' +
                    insight('bulb', 'Build from the bottom up: each layer protects the ones above it. Satellite bets are optional — many wealthy families never need them.');
            }
        },
        lifestyle: {
            inputs: function () {
                return slider('lifestyle', 'upgrade', 'Upgrade my lifestyle by', opt('lifestyle', 'upgrade', 20), 0, 100, 5, pctFmt) +
                    slider('lifestyle', 'years', 'In', opt('lifestyle', 'years', 5), 1, 15, 1, yrs) +
                    slider('lifestyle', 'raise', 'Expected yearly income growth', opt('lifestyle', 'raise', 8), 0, 20, 1, pctFmt);
            },
            out: function () {
                var o = toolOpts.lifestyle || {}, x = T.lifestyle(s, o), at = function (a, y) { return a[Math.min(y, a.length - 1)]; };
                return '<div class="hub-tool-hero">' + ring(Math.max(0, Math.min(1, x.rateThen / 0.3)), 120, 12, x.ok ? '#12a150' : x.rateThen > 0 ? '#f2a50c' : '#e5397a', Math.round(x.rateThen * 100) + '%') +
                    '<div><small class="hub-muted">Savings rate in ' + x.years + ' years</small><div class="hub-bigv">' + (x.ok ? 'Affordable ✓' : x.rateThen > 0 ? 'Tight' : 'Not affordable') + '</div>' +
                    '<p class="hub-muted mb-0">Spending ' + inr(x.spendThen) + '/mo vs income ' + inr(x.incomeThen) + '/mo' + (x.emiThen ? ' and EMIs ' + inr(x.emiThen) : '') + '</p></div></div>' +
                    insight(x.ok ? 'check' : 'shield', x.ok ? 'You can afford a <b>' + x.up + '% better lifestyle</b> and still save ' + Math.round(x.rateThen * 100) + '% of income. You could go up to about <b>' + Math.round(x.maxUp) + '%</b> while keeping a 20% savings rate.' :
                        'This upgrade would leave only ' + Math.round(x.rateThen * 100) + '% for savings. Keep it to about <b>' + Math.round(x.maxUp) + '%</b> to protect a 20% savings rate.', x.ok ? 'good' : 'warn') +
                    (x.loanEnds ? insight('gift', 'Loans with EMIs of ' + inr(x.loanEnds) + '/month end within this time — that money can fund the upgrade or your SIPs.') : '') +
                    '<h3 class="h6 mt-3">Net worth in 20 years</h3>' +
                    lineChart([{ name: 'Keep SIPs as they are', data: x.flat, color: '#94a3b8' }, { name: 'Step up 10% a year + invest half of every raise', data: x.smart, color: '#12a150', fill: true }],
                        x.flat.map(function (v, i) { return i % 5 === 0 ? (i ? i + ' yrs' : 'Now') : ''; }), { label: 'Net worth projection' }) +
                    '<div class="hub-kpis hub-kpis-4 mt-2">' + [5, 10, 20].map(function (y) { return '<div><small>In ' + y + ' years</small><b>' + lakh(at(x.smart, y)) + '</b><small>vs ' + lakh(at(x.flat, y)) + '</small></div>'; }).join('') + '</div>' +
                    insight('bulb', '<b>The 50% raise rule:</b> every time income goes up, put half the raise into SIPs and enjoy the other half. Your lifestyle still improves — and wealth grows ' + (at(x.flat, 20) ? (at(x.smart, 20) / at(x.flat, 20)).toFixed(1) + '×' : 'much') + ' faster.') +
                    '<h3 class="h6 mt-4">Family goals</h3>' +
                    (x.goals.length ? '<ul class="hub-goals">' + x.goals.map(function (g) {
                        return '<li><button class="hub-item" data-edit="goals:' + g.goal.id + '">' + I(g.k[2], 34) + '<span class="hub-item-t"><b>' + esc(g.goal.name || g.k[1]) + '</b><small>' + (g.years ? 'In ' + g.years + ' years · ' : 'This year · ') + lakh(g.future) + ' with inflation · ' + esc(g.where) + '</small>' + bar(g.pct, '#12a150') + '</span>' +
                            '<span class="hub-item-a"><b>' + inr(g.sip) + '</b><small>' + (g.years ? '/month' : 'needed now') + '</small></span></button>' +
                            (g.years ? '<a class="hub-goal-calc small" href="/goal-sip-calculator?target=' + Math.round(H.num(g.goal.cost)) + '&years=' + g.years + '&infl=' + g.k[3] + '&ret=' + g.ret + '&have=' + Math.round(H.num(g.goal.saved)) + '&step=0">Try other numbers in the goal SIP calculator</a>' : '') + '</li>';
                    }).join('') + '</ul>' + (x.goalSip ? insight(x.goalSip <= Math.max(0, x.surplus - x.invest) ? 'check' : 'shield', 'All goals together need about <b>' + inr(x.goalSip) + '/month</b>. You have ' + inr(Math.max(0, x.surplus - x.invest)) + '/month left after current SIPs.' + (x.goalSip > Math.max(0, x.surplus - x.invest) ? ' Push a goal back a year or two, or trim the cost.' : ''), x.goalSip <= Math.max(0, x.surplus - x.invest) ? 'good' : 'warn') : '') :
                        '<p class="hub-muted">Add goals like your child\'s education, a home or a family trip to see the monthly SIP each one needs.</p>') +
                    '<div class="hub-step-actions"><button class="btn btn-primary btn-sm rounded-pill" data-add="goals">+ Add a goal</button></div>';
            }
        }
    };
    function round500(v) { return Math.max(0, Math.ceil(v / 500) * 500); }
    function toolStat(id) {
        try {
            if (id === 'emergency') { var e = T.emergency(s); return [e.pct, Math.round(e.pct * 100) + '% · ' + e.covered.toFixed(1) + ' of ' + e.months + ' months']; }
            if (id === 'income') { var x = T.income(s); return [Math.min(1, x.ratio), x.stage + ' · ' + Math.round(x.ratio * 100) + '% passive']; }
            if (id === 'retirement') { var r = T.retirement(s); return [Math.min(1, r.pct), Math.round(Math.min(1, r.pct) * 100) + '% on track for age ' + r.retireAge]; }
            if (id === 'portfolio') { var p = T.portfolio(s); return p.fin ? [p.health / 100, 'Mix score ' + p.health + '/100'] : [0, 'Add investments to check']; }
            if (id === 'pyramid') { var py = T.pyramid(s); return [py.done / py.total, py.done + '/' + py.total + ' layers · ' + py.stage]; }
            if (id === 'lifestyle') { var g = (s.goals || []).length; return [Math.min(1, g / 3), g ? g + (g === 1 ? ' goal' : ' goals') + ' planned' : 'Plan upgrades and goals']; }
        } catch (err) { }
        return [0, ''];
    }
    function vTools() {
        if (tool === 'quiz') return vQuiz();
        if (tool && TOOLV[tool]) {
            var meta = T.TOOLS.filter(function (x) { return x.id === tool; })[0], tv = TOOLV[tool];
            return '<button class="btn btn-link px-0 mb-2" data-go="tools">← All tools</button>' +
                '<section class="card hub-card hub-tool"><div class="hub-card-h">' + I(meta.icon, 56) + '<div><h2>' + esc(meta.name) + '</h2><p class="hub-muted">' + esc(meta.blurb) + '</p></div></div>' +
                (tv.inputs ? '<div class="hub-tool-in">' + tv.inputs() + '</div>' : '') +
                '<div id="toolOut" aria-live="polite">' + tv.out() + '</div></section>' +
                '<p class="small hub-muted mt-2">Estimates for planning and learning — not personalised investment advice. Returns are not guaranteed.</p>';
        }
        var rk = T.risk(s), used = s.toolsUsed || {};
        return '<section class="card hub-card hub-quizcard"><div class="hub-card-h">' + I('bulb', 56) + '<div>' +
            (rk.done && s.answers.job ? '<small class="hub-muted">Your money personality</small><h2>' + esc(rk.profile.name) + '</h2><p class="hub-muted mb-0">' + esc(rk.profile.desc) + '</p>' :
                '<small class="hub-muted">2 minutes · +75 XP</small><h2>What kind of investor are you?</h2><p class="hub-muted mb-0">Answer 7 quick questions so every tool and notification fits your family.</p>') + '</div></div>' +
            '<button class="btn ' + (rk.done ? 'btn-outline-primary' : 'btn-primary') + ' rounded-pill mt-2" data-go="tools/quiz">' + (rk.done ? 'Retake quiz' : 'Start the quiz') + '</button></section>' +
            '<div class="hub-tools">' + T.TOOLS.map(function (x) {
                var st = toolStat(x.id);
                return '<button class="card hub-card hub-toolcard" data-go="tools/' + x.id + '">' + (used[x.id] ? '' : '<span class="hub-new">NEW · +30 XP</span>') + I(x.icon, 52) +
                    '<b>' + esc(x.name) + '</b><small>' + esc(x.blurb) + '</small>' + bar(st[0], st[0] >= 0.999 ? '#12a150' : '') + '<em>' + esc(st[1]) + '</em></button>';
            }).join('') + '</div>' +
            '<p class="small hub-muted mt-2">Tools use the details in your profile. The more you add, the sharper they get.</p>';
    }
    function vQuiz() {
        var A = s.answers, n = T.QUIZ.filter(function (q) { return A[q.id]; }).length + (A.job ? 1 : 0) + (A.retireAge ? 1 : 0), tot = T.QUIZ.length + 2;
        var ages = []; for (var a = 45; a <= 70; a++) ages.push(a);
        return '<button class="btn btn-link px-0 mb-2" data-go="tools">← All tools</button>' +
            '<section class="card hub-card hub-quiz"><div class="hub-card-h">' + ring(n / tot, 56, 7, '#2848d6', n + '/' + tot) + '<div><h2>Your money personality</h2><p class="hub-muted">No right or wrong answers. This only changes the advice you see.</p></div></div>' +
            '<fieldset class="hub-q"><legend>1. What best describes your work?</legend><div class="hub-opts">' + T.JOBS.map(function (j) {
                return '<label class="hub-opt"><input type="radio" name="job" value="' + j[0] + '" data-ans="job"' + (A.job === j[0] ? ' checked' : '') + '><span>' + esc(j[1]) + '</span></label>';
            }).join('') + '</div></fieldset>' +
            T.QUIZ.map(function (q, i) {
                return '<fieldset class="hub-q"><legend>' + (i + 2) + '. ' + esc(q.q) + '</legend><div class="hub-opts">' + q.a.map(function (o) {
                    return '<label class="hub-opt"><input type="radio" name="' + q.id + '" value="' + o[1] + '" data-ans="' + q.id + '"' + (+A[q.id] === o[1] ? ' checked' : '') + '><span>' + esc(o[0]) + '</span></label>';
                }).join('') + '</div></fieldset>';
            }).join('') +
            '<fieldset class="hub-q"><legend>' + (T.QUIZ.length + 2) + '. At what age would you like to stop working?</legend><select class="form-select hub-hour" data-ans="retireAge" aria-label="Retirement age"><option value="">Choose</option>' +
            ages.map(function (a) { return '<option' + (+A.retireAge === a ? ' selected' : '') + '>' + a + '</option>'; }).join('') + '</select></fieldset>' +
            (T.risk(s).done ? '<div class="hub-result">' + I('star', 48) + '<div><small class="hub-muted">You are a</small><h3>' + esc(T.risk(s).profile.name) + '</h3><p class="mb-0">' + esc(T.risk(s).profile.desc) + '</p></div></div>' : '') +
            '</section>';
    }
    function useTool(id) {
        if (!TOOLV[id]) return;
        s.toolsUsed = s.toolsUsed || {};
        if (!s.toolsUsed[id]) { s.toolsUsed[id] = H.today(); if (H.award(s, 'tool:' + id, 30)) setTimeout(function () { toast('<b>New tool explored! +30 XP</b>', 'target'); }, 250); commit(); }
    }

    /* ---------- Notifications inbox ---------- */
    var inbox = false;
    function myNudges() { return s.members.length ? T.nudges(s) : []; }
    function unread() { return myNudges().filter(function (n) { return !s.nudgeRead[n.id]; }).length; }
    function nudgeItem(n) {
        return '<li class="' + (s.nudgeRead[n.id] ? '' : 'new') + '"><button class="hub-nudge-i" data-nudge="' + esc(n.id) + '" data-go="' + esc(n.go) + '">' + I(n.icon, 36) +
            '<span><b>' + esc(n.title) + '</b><small>' + esc(n.body) + '</small></span></button></li>';
    }
    function forYou() {
        var list = myNudges().slice(0, 3); if (!list.length) return '';
        return '<section class="card hub-card hub-foryou"><div class="hub-card-h">' + I('bell', 48) + '<div><h2>For you today</h2><p class="hub-muted">Picked from your profile, goals and due dates</p></div></div>' +
            '<ul class="hub-nudges">' + list.map(nudgeItem).join('') + '</ul></section>';
    }
    function vInbox() {
        var list = myNudges();
        return '<div class="hub-sheet" role="dialog" aria-modal="true" aria-labelledby="hubInboxT"><div class="hub-sheet-bg" data-action="inbox-close"></div>' +
            '<div class="hub-sheet-card"><div class="hub-card-h">' + I('bell', 44) + '<div><h2 id="hubInboxT">Notifications</h2><p class="hub-muted">' + (list.length ? list.length + ' for today' : 'All caught up') + '</p></div>' +
            '<button type="button" class="hub-x ms-auto" data-action="inbox-close" aria-label="Close">×</button></div>' +
            (list.length ? '<ul class="hub-nudges">' + list.map(nudgeItem).join('') + '</ul>' : '<p class="hub-muted">Nothing new. Come back this evening for your check-in.</p>') +
            '<div class="hub-wiz-nav"><button class="btn btn-link btn-sm" data-go="rewards" data-action="inbox-close">Notification settings</button>' +
            (list.length ? '<button class="btn btn-outline-primary btn-sm rounded-pill" data-action="inbox-read">Mark all read</button>' : '') + '</div></div></div>';
    }

    /* ---------- onboarding / edit wizard ---------- */
    var STEPS = ['Welcome', 'Family', 'Spending', 'Savings', 'Protection'];
    function startWizard(step) {
        wiz = { step: step || 0, d: JSON.parse(JSON.stringify(s)) };
        if (!wiz.d.members.length) wiz.d.members = [{ id: H.uid(), name: '', relation: 'Self', age: '', income: '' }];
        render();
        var f = root.querySelector('.hub-wiz input, .hub-wiz select'); if (f) f.focus();
    }
    function fld(name, label, val, help) {
        return '<div class="mb-3"><label class="form-label" for="w_' + name + '">' + label + '</label><div class="input-group"><span class="input-group-text">₹</span>' +
            '<input class="form-control" id="w_' + name + '" name="' + name + '" type="number" inputmode="decimal" min="0" step="any" value="' + (H.num(val) || '') + '" placeholder="0"></div>' +
            (help ? '<div class="form-text">' + help + '</div>' : '') + '</div>';
    }
    function fromProfile(name, summary) {
        return '<div class="hub-fromprof">' + I('check', 28) + '<div><b>' + name + ' come from your Profile</b><small>' + summary + ' · edit them in the Profile tab</small></div></div>';
    }
    function vWizard() {
        var d = wiz.d, k = wiz.step, body = '', tt = H.totals(s);
        if (k === 0) body = '<div class="text-center">' + I('piggy', 96) + '<h2 class="mt-2">Your Family Money Hub</h2>' +
            '<p class="hub-muted">Answer a few questions (about 2 minutes) to get your family\'s money health score, a step-by-step plan and daily habits with rewards.</p>' +
            '<div class="hub-feats">' + [['shield', 'Private: stays on this device'], ['target', 'Personal step-by-step plan'], ['flame', 'Daily habits, streaks & badges']].map(function (f) { return '<div>' + I(f[0], 40) + '<span>' + f[1] + '</span></div>'; }).join('') + '</div>' +
            '<div class="mb-3 text-start"><label class="form-label" for="w_fam">Family name (optional)</label><input class="form-control" id="w_fam" name="family" maxlength="30" value="' + esc(d.family.name) + '" placeholder="e.g. Sharma"></div></div>';
        if (k === 1) body = '<h2 class="h4">Who is in your family?</h2><p class="hub-muted">Add everyone you plan for. Income = monthly take-home pay (leave 0 for non-earners).</p>' +
            d.members.map(function (m, i) {
                return '<div class="hub-mrow" data-i="' + i + '"><input class="form-control" name="m_name" maxlength="24" placeholder="Name" aria-label="Name" value="' + esc(m.name) + '">' +
                    '<select class="form-select" name="m_rel" aria-label="Relation">' + H.RELATIONS.map(function (r) { return '<option' + (r === m.relation ? ' selected' : '') + '>' + r + '</option>'; }).join('') + '</select>' +
                    '<input class="form-control" name="m_age" type="number" min="0" max="110" placeholder="Age" aria-label="Age" value="' + esc(m.age) + '">' +
                    '<div class="input-group"><span class="input-group-text">₹</span><input class="form-control" name="m_inc" type="number" min="0" step="any" placeholder="Income/month" aria-label="Monthly income" value="' + (H.num(m.income) || '') + '"></div>' +
                    (d.members.length > 1 ? '<button type="button" class="hub-x" data-wdel="' + i + '" aria-label="Remove member">×</button>' : '') + '</div>';
            }).join('') + '<button type="button" class="btn btn-outline-primary btn-sm rounded-pill" data-action="w-add">+ Add member</button>';
        if (k === 2) body = '<h2 class="h4">Monthly spending</h2><p class="hub-muted">Rough numbers are fine — you can refine them later.</p><div class="hub-2col">' +
            H.EXPENSE_CATS.map(function (c) { return fld('e_' + c[0], c[1], d.expenses[c[0]]); }).join('') +
            (tt.has.loans ? '</div>' + fromProfile('Loans and EMIs', inr(tt.emi) + ' EMI a month') : fld('emi', 'Total loan EMIs', d.emi, 'Home, car, personal loans') + fld('costlyDebt', 'Credit card / personal loan outstanding', d.costlyDebt, 'High-interest debt still to repay') + '</div>');
        if (k === 3) body = '<h2 class="h4">Savings & investments</h2><div class="hub-2col">' +
            (tt.has.accounts ? '' : fld('liquid', 'Easy-access savings', d.liquid, 'Savings account, sweep FD, liquid fund')) +
            (tt.has.holdings ? '' : fld('investMonthly', 'Invested every month', d.investMonthly, 'SIPs, PPF, RD, VPF') + H.ASSETS.map(function (a) { return fld('a_' + a[0], a[1] + ' (current value)', d.assets[a[0]]); }).join('')) + '</div>' +
            (tt.has.accounts ? fromProfile('Bank & savings', lakh(tt.liquid) + ' emergency fund') : '') + (tt.has.holdings ? fromProfile('Investments', lakh(tt.invested - tt.lockedAcc) + ' invested') : '') +
            (tt.has.accounts && tt.has.holdings ? '' : '<p class="small hub-muted">Tip: add each account and investment in the Profile tab for a detailed breakdown and better recommendations.</p>');
        if (k === 4) body = '<h2 class="h4">Protection</h2><p class="hub-muted">Insurance keeps one bad event from undoing your plan.</p>' +
            (tt.has.policies ? fromProfile('Insurance', lakh(tt.termCover) + ' life cover · ' + lakh(tt.healthCover) + ' health cover') :
                fld('termCover', 'Total term life cover', d.termCover, 'Sum assured of pure term plans (not LIC endowment value)') + fld('healthCover', 'Family health insurance cover', d.healthCover, 'Base + top-up, excluding employer cover if you might change jobs') +
                '<p class="small hub-muted">Tip: add each policy with its premium and renewal date in the Profile tab to get renewal reminders.</p>');
        return '<section class="card hub-card hub-wiz"><div class="hub-wiz-steps">' + STEPS.map(function (t, i) { return '<span class="' + (i <= k ? 'on' : '') + '">' + t + '</span>'; }).join('') + '</div>' +
            '<form data-form="wiz">' + body + '<div class="hub-wiz-nav">' + (k > 0 ? '<button type="button" class="btn btn-light rounded-pill" data-action="w-back">Back</button>' : '<span></span>') +
            '<button class="btn btn-primary rounded-pill px-4" type="submit">' + (k < STEPS.length - 1 ? 'Next' : (s.members.length ? 'Save' : 'See my score')) + '</button></div></form>' +
            (s.members.length ? '<button class="btn btn-link btn-sm" data-action="w-cancel">Cancel</button>' : '') + '</section>';
    }
    function readWizard() {
        var f = root.querySelector('[data-form="wiz"]'), d = wiz.d; if (!f) return;
        var v = function (n) { var e = f.elements[n]; return e ? e.value : undefined; };
        if (wiz.step === 0) d.family.name = (v('family') || '').trim();
        if (wiz.step === 1) d.members = Array.prototype.map.call(f.querySelectorAll('.hub-mrow'), function (row, i) {
            return { id: d.members[i].id, name: row.querySelector('[name=m_name]').value.trim(), relation: row.querySelector('[name=m_rel]').value,
                age: row.querySelector('[name=m_age]').value, income: H.num(row.querySelector('[name=m_inc]').value) };
        });
        var set = function (obj, key, name) { var x = v(name); if (x !== undefined) obj[key] = H.num(x); };
        if (wiz.step === 2) { H.EXPENSE_CATS.forEach(function (c) { set(d.expenses, c[0], 'e_' + c[0]); }); set(d, 'emi', 'emi'); set(d, 'costlyDebt', 'costlyDebt'); }
        if (wiz.step === 3) { set(d, 'liquid', 'liquid'); set(d, 'investMonthly', 'investMonthly'); H.ASSETS.forEach(function (a) { set(d.assets, a[0], 'a_' + a[0]); }); }
        if (wiz.step === 4) { set(d, 'termCover', 'termCover'); set(d, 'healthCover', 'healthCover'); }
    }
    function finishWizard() {
        var first = !s.members.length;
        ['family', 'members', 'expenses', 'emi', 'costlyDebt', 'liquid', 'investMonthly', 'assets', 'termCover', 'healthCover'].forEach(function (k) { s[k] = wiz.d[k]; });
        wiz = null;
        if (first) { H.award(s, 'onboarded', 200); view = 'health'; history.replaceState(null, '', '#health'); track('hub_onboarding_complete', { family_members: s.members.length }); }
        commit({ celebrate: first });
        if (first) setTimeout(function () { toast('<b>Profile complete! +200 XP</b><br><small>Here is your family money health score.</small>', 'trophy'); }, 400);
        window.scrollTo({ top: root.offsetTop - 80, behavior: 'smooth' });
    }

    /* ---------- render ---------- */
    function render() {
        if (!s.members.length && !wiz) startWizardSilently();
        if (wiz) { root.innerHTML = vWizard(); return; }
        var v = { today: vToday, plan: vPlan, tools: vTools, health: vHealth, profile: vProfile, rewards: vRewards }[view];
        root.innerHTML = header() + tabs() + '<div class="hub-view" id="hubView">' + v() + '</div>' + (edit ? vSheet() : inbox ? vInbox() : '');
        document.documentElement.classList.toggle('hub-sheet-open', !!(edit || inbox));
    }
    function startWizardSilently() { wiz = { step: 0, d: JSON.parse(JSON.stringify(s)) }; wiz.d.members = [{ id: H.uid(), name: '', relation: 'Self', age: '', income: '' }]; }

    /* ---------- events ---------- */
    root.addEventListener('click', function (e) {
        var b = e.target.closest('button, [data-go], .hub-sheet-bg'); if (!b || !root.contains(b)) return;
        if (b.dataset.nudge) { s.nudgeRead[b.dataset.nudge] = H.today(); inbox = false; H.save(s); }
        if (b.dataset.action === 'inbox-close') inbox = false;
        if (b.dataset.go) { go(b.dataset.go); return; }
        if (b.dataset.habit) {
            toggleHabit(b.dataset.habit);
            if (b.dataset.habit === 'tip' && s.checks[H.today()].tip) s.tipsRead[H.today()] = true;
            commit(); return;
        }
        if (b.dataset.del) { s.log = s.log.filter(function (x) { return x.id !== b.dataset.del; }); commit(); return; }
        if (b.dataset.step) {
            var id = b.dataset.step;
            if (s.done[id]) { delete s.done[id]; H.revoke(s, 'step:' + id); }
            else { s.done[id] = H.today(); H.award(s, 'step:' + id, +b.dataset.xp); toggleHabit('goal', true); toast('<b>Step done! +' + b.dataset.xp + ' XP</b>', 'check'); track('hub_plan_step_done', { step: stepKind(id), steps_done: Object.keys(s.done).length }); }
            commit({ celebrate: !!s.done[id] }); return;
        }
        if (b.dataset.add) { openEditor(b.dataset.add, null, b.dataset.kind); return; }
        if (b.dataset.edit) { var pe = b.dataset.edit.split(':'); openEditor(pe[0], pe[1]); return; }
        if (b.dataset.none) { var nf = SECTIONS[b.dataset.none].none; if (s.flags[nf]) delete s.flags[nf]; else s.flags[nf] = true; commit(); return; }
        if (b.dataset.jump) {
            if (view !== 'profile') { go('profile'); }
            var js = b.dataset.jump === 'nominees' ? 'accounts' : b.dataset.jump, el = document.getElementById('sec-' + js);
            if (el) { el.scrollIntoView({ behavior: 'smooth', block: 'center' }); el.classList.add('hub-flash'); setTimeout(function () { el.classList.remove('hub-flash'); }, 1600); }
            return;
        }
        if (b.dataset.wdel !== undefined) { readWizard(); wiz.d.members.splice(+b.dataset.wdel, 1); render(); return; }
        var a = b.dataset.action;
        if (a === 'inbox') { inbox = true; render(); var ib = document.querySelector('.hub-sheet .hub-x'); if (ib) ib.focus(); }
        else if (a === 'inbox-close') render();
        else if (a === 'inbox-read') { myNudges().forEach(function (n) { s.nudgeRead[n.id] = H.today(); }); inbox = false; H.save(s); render(); }
        else if (a === 'tip') { s.tipsRead[H.today()] = true; toggleHabit('tip', true); commit(); }
        else if (a === 'edit') startWizard(2);
        else if (a === 'edit-members') startWizard(1);
        else if (a === 'w-add') { readWizard(); wiz.d.members.push({ id: H.uid(), name: '', relation: 'Spouse', age: '', income: '' }); render(); var rows = root.querySelectorAll('.hub-mrow input[name=m_name]'); rows[rows.length - 1].focus(); }
        else if (a === 'w-back') { readWizard(); wiz.step--; render(); }
        else if (a === 'w-cancel') { wiz = null; render(); }
        else if (a === 'sheet-close') { edit = null; render(); }
        else if (a === 'item-delete' && confirm('Delete this item?')) { var ds = edit.sec, did = edit.item.id; s[ds] = (s[ds] || []).filter(function (x) { return x.id !== did; }); edit = null; commit(); }
        else if (a === 'export') { exportData(); track('hub_backup_download'); }
        else if (a === 'report') shareReport();
        else if (a === 'notify-test') { var tn = myNudges()[0]; if ('Notification' in window && Notification.permission === 'granted') notify(tn ? tn.title : 'Nivesguru Money Hub', tn ? tn.body : 'Notifications are working.', tn ? tn.go : 'today'); else toast('Allow notifications in your browser first.', 'bell'); }
        else if (a === 'reset' && confirm('Delete all your Money Hub data from this device? This cannot be undone.')) { s = H.blank(); H.save(s); syncReminder(); view = 'today'; render(); }
    });
    root.addEventListener('submit', function (e) {
        e.preventDefault();
        var f = e.target;
        if (f.dataset.form === 'item') { saveSheet(); return; }
        if (f.dataset.form === 'wiz') { readWizard(); if (wiz.step < STEPS.length - 1) { wiz.step++; render(); var x = root.querySelector('.hub-wiz input, .hub-wiz select'); if (x) x.focus(); } else finishWizard(); return; }
        if (f.dataset.form === 'spend') {
            var amt = H.num(f.querySelector('#hubAmt').value); if (!amt) return;
            var cat = (f.querySelector('input[name=cat]:checked') || {}).value || 'other';
            s.log.push({ id: H.uid(), date: H.today(), amount: amt, cat: cat, member: f.elements.member ? f.elements.member.value : (s.members[0] || {}).id, note: f.elements.note.value.trim() });
            if (s.log.length > 1000) s.log = s.log.slice(-1000);
            toggleHabit('log', true);
            var bud = H.dailyBudget(s); if (H.totals(s).spend && H.spentOn(s, H.today()) > bud) toast('Heads up: you are ' + inr(H.spentOn(s, H.today()) - bud) + ' over today\'s budget.', 'wallet');
            commit(); var n = root.querySelector('#hubAmt'); if (n) n.focus();
        }
    });
    root.addEventListener('input', function (e) {
        var el = e.target; if (!el.dataset || !el.dataset.opt || !TOOLV[tool]) return;
        (toolOpts[tool] = toolOpts[tool] || {})[el.dataset.opt] = +el.value;
        var lab = root.querySelector('[data-v="' + el.dataset.opt + '"]');
        if (lab) lab.textContent = el.dataset.opt === 'months' ? el.value + ' months' : FMT[el.dataset.fmt](+el.value);
        var out = document.getElementById('toolOut'); if (out) out.innerHTML = TOOLV[tool].out();
    });
    root.addEventListener('change', function (e) {
        if (e.target.dataset && e.target.dataset.ans) {
            var k = e.target.dataset.ans; s.answers[k] = k === 'job' ? e.target.value : H.num(e.target.value);
            var y = window.scrollY; commit(); window.scrollTo(0, y); return;
        }
        if (e.target.dataset && e.target.dataset.ncat) { notifySettings().cats[e.target.dataset.ncat] = e.target.checked; H.save(s); syncReminder(); return; }
        if (e.target.id === 'hubMax' || e.target.id === 'hubQf' || e.target.id === 'hubQt') {
            var ns = notifySettings(); ns[{ hubMax: 'max', hubQf: 'quietFrom', hubQt: 'quietTo' }[e.target.id]] = +e.target.value; H.save(s); syncReminder(); return;
        }
        if (edit && e.target.id === 'it_kind') {
            readSheet(); var it = edit.item;
            if (edit.sec === 'accounts') it.emergency = H.kind(H.ACCOUNT_KINDS, it.kind)[2];
            if (edit.sec === 'loans') it.rate = H.kind(H.LOAN_KINDS, it.kind)[2];
            render(); var ks = document.getElementById('it_kind'); if (ks) ks.focus(); return;
        }
        if (e.target.id === 'hubRem') setReminder(e.target.checked);
        if (e.target.id === 'hubHour') { s.settings.reminder.hour = +e.target.value; H.save(s); syncReminder(); }
        if (e.target.id === 'hubImport') importData(e.target.files[0]);
    });

    /* ---------- monthly report card (an image to share on WhatsApp) ---------- */
    /* Keep one score per month so the card can show the trend. Only the score is kept, no amounts. */
    function logScore() {
        if (!s.members.length) return;
        var m = H.today().slice(0, 7), v = H.score(s).total; s.scoreLog = s.scoreLog || {};
        if (s.scoreLog[m] !== v) { s.scoreLog[m] = v; H.save(s); }
    }
    function tx(t) { return window.HubL && HubL.lang !== 'en' ? HubL.tr(t) : t; }
    function reportCard() {
        var W = 1080, Hh = 1350, c = document.createElement('canvas'); c.width = W; c.height = Hh;
        var g = c.getContext('2d'), sc = H.score(s), t = sc.t, lang = (window.HubL && HubL.lang) || 'en';
        var font = function (w, px) { return w + ' ' + px + 'px "Inter", "Noto Sans Devanagari", "Noto Sans Bengali", system-ui, sans-serif'; };
        var month = new Date().toLocaleDateString((lang === 'en' ? 'en' : lang) + '-IN-u-nu-latn', { month: 'long', year: 'numeric' });
        var bg = g.createLinearGradient(0, 0, 0, Hh); bg.addColorStop(0, '#0b3d2e'); bg.addColorStop(1, '#0f5c45');
        g.fillStyle = bg; g.fillRect(0, 0, W, Hh);
        g.fillStyle = '#ffffff'; g.textBaseline = 'alphabetic';
        g.font = font('600', 40); g.fillText('Nivesguru', 72, 110);
        g.font = font('700', 58); g.fillText(tx('Family money report'), 72, 190);
        g.font = font('400', 38); g.fillStyle = '#bfe8d6'; g.fillText(month, 72, 245);
        // score ring
        var cx = 250, cy = 470, R = 150, col = scoreColor(sc.total);
        g.lineWidth = 30; g.strokeStyle = 'rgba(255,255,255,.15)'; g.beginPath(); g.arc(cx, cy, R, 0, Math.PI * 2); g.stroke();
        g.strokeStyle = col; g.lineCap = 'round'; g.beginPath(); g.arc(cx, cy, R, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * sc.total / 100); g.stroke();
        g.fillStyle = '#ffffff'; g.textAlign = 'center'; g.font = font('800', 110); g.fillText(String(sc.total), cx, cy + 30);
        g.font = font('400', 30); g.fillText('/100', cx, cy + 80); g.textAlign = 'left';
        g.font = font('400', 34); g.fillStyle = '#bfe8d6'; g.fillText(tx('Money health score'), 460, 400);
        g.font = font('700', 64); g.fillStyle = '#ffffff'; g.fillText(tx(sc.label), 460, 475);
        // trend: last six months
        var log = s.scoreLog || {}, months = [], d = new Date();
        for (var k = 5; k >= 0; k--) { var x = new Date(d.getFullYear(), d.getMonth() - k, 1); months.push([x.getFullYear() + '-' + String(x.getMonth() + 1).padStart(2, '0'), x]); }
        g.font = font('600', 34); g.fillText(tx('Score trend'), 72, 720);
        months.forEach(function (m, n) {
            var v = log[m[0]], bx = 72 + n * 156, bh = v ? v * 2.2 : 6, by = 960 - bh;
            g.fillStyle = v ? scoreColor(v) : 'rgba(255,255,255,.2)'; g.fillRect(bx, by, 110, bh);
            g.fillStyle = '#ffffff'; g.font = font('700', 30); g.textAlign = 'center'; if (v) g.fillText(String(v), bx + 55, by - 12);
            g.font = font('400', 26); g.fillStyle = '#bfe8d6';
            g.fillText(m[1].toLocaleDateString((lang === 'en' ? 'en' : lang) + '-IN-u-nu-latn', { month: 'short' }), bx + 55, 1000); g.textAlign = 'left';
        });
        // spend vs budget, as a share (no rupee amounts on a card that gets shared)
        var spent = H.spentMonth(s), pct = t.spend ? Math.round(spent / t.spend * 100) : 0;
        g.font = font('600', 34); g.fillStyle = '#ffffff'; g.fillText(tx('Spent this month'), 72, 1080);
        g.fillStyle = 'rgba(255,255,255,.15)'; g.fillRect(72, 1100, 936, 26);
        g.fillStyle = pct > 100 ? '#ff8a80' : '#7be0a8'; g.fillRect(72, 1100, 936 * Math.min(1, pct / 100), 26);
        g.font = font('400', 30); g.fillStyle = '#bfe8d6';
        g.fillText(spent && t.spend ? tx(pct + '% of the monthly budget') : tx('No spends logged this month'), 72, 1170);
        // streak, level, badges
        var lv = H.level(H.xpTotal(s)), stats = [[String(H.streak(s)), tx('Day streak')], [tx(lv.name), tx('Level')], [String(Object.keys(s.badges || {}).length), tx('Badges')]];
        stats.forEach(function (x, n) {
            var sx = 72 + n * 330; g.fillStyle = '#ffffff'; g.font = font('700', 40); g.fillText(x[0], sx, 1240, 300);
            g.font = font('400', 26); g.fillStyle = '#bfe8d6'; g.fillText(x[1], sx, 1278);
        });
        g.fillStyle = '#ffffff'; g.font = font('600', 26);
        g.fillText(tx('Make your family\'s free money plan:') + ' nivesguru.in' + (lang === 'en' ? '' : '/' + lang) + '/money-hub', 72, 1325, 936);
        return c;
    }
    function shareReport() {
        logScore();
        var c = reportCard(), name = 'nivesguru-report-' + H.today().slice(0, 7) + '.png', text = tx('My family money report card from Nivesguru');
        c.toBlob(function (blob) {
            if (!blob) return;
            var file = typeof File === 'function' ? new File([blob], name, { type: 'image/png' }) : null;
            if (file && navigator.canShare && navigator.canShare({ files: [file] })) {
                navigator.share({ files: [file], text: text }).then(function () { track('hub_report_share', { method: 'share' }); }).catch(function () { });
                return;
            }
            var a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click();
            setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
            toast('Saved the image. Attach it in WhatsApp or any chat.', 'trophy'); track('hub_report_share', { method: 'download' });
        }, 'image/png');
    }

    /* ---------- backup ---------- */
    function exportData() {
        var blob = new Blob([JSON.stringify(s, null, 2)], { type: 'application/json' }), a = document.createElement('a');
        a.href = URL.createObjectURL(blob); a.download = 'nivesguru-money-hub-' + H.today() + '.json'; document.body.appendChild(a); a.click();
        setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
    }
    function importData(file) {
        if (!file) return;
        var rd = new FileReader();
        rd.onload = function () {
            try {
                var d = JSON.parse(rd.result);
                if (!d || d.v !== 1 || !Array.isArray(d.members)) throw new Error('bad');
                s = Object.assign(H.blank(), d); commit(); toast('<b>Backup restored</b>', 'check');
            } catch (err) { toast('That file is not a Money Hub backup.', 'receipt'); }
        };
        rd.readAsText(file);
    }

    /* ---------- smart notifications (service worker + periodic background sync where supported) ---------- */
    function notifySettings() { s.settings.notify = Object.assign(T.defaultNotify(), s.settings.notify || {}); return s.settings.notify; }
    function hourOpt(h, sel) { return '<option value="' + h + '"' + (h === sel ? ' selected' : '') + '>' + (h % 12 || 12) + ':00 ' + (h < 12 ? 'AM' : 'PM') + '</option>'; }
    function notifyCard() {
        var r = s.settings.reminder, n = notifySettings(), hrs = [];
        for (var h = 5; h <= 23; h++) hrs.push(h);
        return '<section class="card hub-card hub-notify"><div class="hub-card-h">' + I('bell', 48) + '<div><h2 class="h5">Smart notifications</h2><p class="hub-muted">A few helpful nudges through the day — due dates, your streak, budget, rewards within reach and advice from your profile.</p></div></div>' +
            '<div class="form-check form-switch mb-2"><input class="form-check-input" type="checkbox" role="switch" id="hubRem"' + (r.enabled ? ' checked' : '') + '><label class="form-check-label" for="hubRem">Turn on notifications</label></div>' +
            '<div class="hub-nset' + (r.enabled ? '' : ' off') + '">' +
            '<div class="hub-2col"><label class="small">Evening check-in at<select class="form-select" id="hubHour">' + [17, 18, 19, 20, 21, 22].map(function (h) { return hourOpt(h, r.hour); }).join('') + '</select></label>' +
            '<label class="small">At most, per day<select class="form-select" id="hubMax">' + [1, 2, 3, 4, 5].map(function (k) { return '<option' + (k === n.max ? ' selected' : '') + '>' + k + '</option>'; }).join('') + '</select></label>' +
            '<label class="small">Quiet from<select class="form-select" id="hubQf">' + hrs.map(function (h) { return hourOpt(h, n.quietFrom); }).join('') + '</select></label>' +
            '<label class="small">Quiet until<select class="form-select" id="hubQt">' + hrs.map(function (h) { return hourOpt(h, n.quietTo); }).join('') + '</select></label></div>' +
            '<p class="small fw-semibold mt-3 mb-1">Notify me about</p><div class="hub-ncats">' + T.NUDGE_CATS.map(function (c) {
                return '<label class="form-check"><input class="form-check-input" type="checkbox" data-ncat="' + c[0] + '"' + (n.cats[c[0]] !== false ? ' checked' : '') + '><span class="form-check-label">' + esc(c[1]) + '</span></label>';
            }).join('') + '</div>' +
            '<button class="btn btn-outline-primary btn-sm rounded-pill mt-2" data-action="notify-test">Send a test notification</button></div>' +
            '<p class="small hub-muted mt-2" id="hubRemNote">' + reminderNote() + '</p></section>';
    }
    /* ---------- reminders (service worker + periodic background sync where supported) ---------- */
    function reminderNote() {
        if (!('Notification' in window)) return 'Notifications are not supported in this browser.';
        if (Notification.permission === 'denied') return 'Notifications are blocked for this site. Allow them in your browser settings to get reminders.';
        return 'Works best when Nivesguru is installed as an app (browser menu → Install app / Add to Home Screen). Your phone decides how often the app may wake in the background; everything also appears under the bell in the app.';
    }
    function setReminder(on) {
        if (on && 'Notification' in window && Notification.permission !== 'granted') {
            Notification.requestPermission().then(function (p) {
                s.settings.reminder.enabled = p === 'granted'; H.save(s); syncReminder(); render();
                track('hub_reminder_optin', { granted: p === 'granted' ? 'yes' : 'no' });
                if (p === 'granted') { notify('Reminders are on', 'We\'ll nudge you daily to keep your money streak going.'); registerPeriodic(); }
            });
            return;
        }
        s.settings.reminder.enabled = !!on; H.save(s); syncReminder(); if (on) registerPeriodic(); render();
        track(on ? 'hub_reminder_optin' : 'hub_reminder_off', on ? { granted: 'yes' } : {});
    }
    function notify(title, body, go) {
        if (!('serviceWorker' in navigator) || !('Notification' in window) || Notification.permission !== 'granted') return;
        navigator.serviceWorker.ready.then(function (reg) {
            reg.showNotification(title, { body: body, icon: '/android-icon-192x192.png', badge: '/maskable_icon_x96.png', tag: 'ng-nudge', data: { url: '/money-hub#' + (go || 'today') } });
        });
    }
    function registerPeriodic() {
        if (!('serviceWorker' in navigator)) return;
        navigator.serviceWorker.ready.then(function (reg) {
            if (!reg.periodicSync) return;
            navigator.permissions.query({ name: 'periodic-background-sync' }).then(function (st) {
                if (st.state === 'granted') reg.periodicSync.register('ng-daily', { minInterval: 3 * 60 * 60 * 1000 }).catch(function () { });
            }).catch(function () { });
        });
    }
    function idb(fn) {
        if (!('indexedDB' in window)) return;
        var rq = indexedDB.open('ng-hub', 1);
        rq.onupgradeneeded = function () { rq.result.createObjectStore('kv'); };
        rq.onsuccess = function () { try { fn(rq.result.transaction('kv', 'readwrite').objectStore('kv')); } catch (e) { } };
    }
    function syncReminder() {
        var r = s.settings.reminder, d = H.today();
        idb(function (st) {
            st.put({ enabled: !!r.enabled, hour: r.hour, checkedToday: H.checkedCount(s, d) > 0 ? d : '', streak: H.streak(s) }, 'reminder');
            st.put(JSON.parse(JSON.stringify(s)), 'state');            // snapshot for the service worker's smart nudges
        });
    }
    /* Today's sent notifications are shared with the service worker, so nothing is sent twice. */
    function withSent(fn) {
        idb(function (st) {
            var g = st.get('sent');
            g.onsuccess = function () {
                var d = H.today(), v = g.result && g.result.date === d ? g.result : { date: d, list: [] };
                if (fn(v.list)) idb(function (st2) { st2.put(v, 'sent'); });
            };
        });
    }
    function tick() {                   // while the page is open: send at most one nudge per time slot
        if (!s.members.length || !s.settings.reminder.enabled) return;
        withSent(function (list) {
            var n = T.pickNotification(s, new Date(), list); if (!n) return false;
            list.push(n.id + '|' + n.slot);
            if (document.visibilityState === 'visible') toast('<b>' + esc(n.title) + '</b><br><small>' + esc(n.body) + '</small>', n.icon);
            else notify(n.title, n.body, n.go);
            return true;
        });
    }
    setInterval(tick, 60000); setTimeout(tick, 4000);

    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && (edit || inbox)) { edit = null; inbox = false; render(); } });
    window.addEventListener('hashchange', function () {
        var r = route(location.hash); if (r[0] !== view || r[1] !== tool) { view = r[0]; tool = r[1]; if (tool) useTool(tool); render(); }
    });
    if (tool) setTimeout(function () { useTool(tool); }, 0);
    render();
    syncReminder();
    window.NGHub = { state: function () { return s; } };   // for debugging and tests
})();
