/*! Nivesguru Family Money Hub — UI. Depends on hub-core.js and hub-icons.js. Local-first: no data leaves the device. */
(function () {
    'use strict';
    var H = window.HubCore, I = window.NGIcon, root = document.getElementById('hub');
    if (!H || !I || !root) return;
    var s = H.load(), view = (location.hash || '#today').slice(1), wiz = null;
    var VIEWS = [['today', 'Today', 'check'], ['plan', 'Plan', 'target'], ['health', 'Health', 'heart'], ['family', 'Family', 'family'], ['rewards', 'Rewards', 'trophy']];
    if (!VIEWS.some(function (v) { return v[0] === view; })) view = 'today';

    /* ---------- helpers ---------- */
    function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
    function inr(v) { return '₹' + Math.round(v || 0).toLocaleString('en-IN'); }
    function lakh(v) { v = v || 0; return v >= 1e7 ? '₹' + (v / 1e7).toFixed(2) + ' Cr' : v >= 1e5 ? '₹' + (v / 1e5).toFixed(1) + ' L' : inr(v); }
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
        var cv = document.createElement('canvas'), ctx = cv.getContext('2d'), W = cv.width = innerWidth, Hh = cv.height = innerHeight;
        cv.className = 'hub-confetti'; document.body.appendChild(cv);
        var cols = ['#2848d6', '#ff8c1a', '#12a150', '#e5397a', '#f2a50c', '#7d97ff'], ps = [];
        for (var i = 0; i < 140; i++) ps.push({ x: W / 2, y: Hh * 0.35, vx: (Math.random() - 0.5) * 14, vy: Math.random() * -14 - 4, s: 4 + Math.random() * 6, c: cols[i % cols.length], r: Math.random() * 6, vr: (Math.random() - 0.5) * 0.4 });
        var t0 = performance.now();
        (function frame(t) {
            ctx.clearRect(0, 0, W, Hh);
            ps.forEach(function (p) { p.vy += 0.35; p.x += p.vx; p.y += p.vy; p.r += p.vr; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c; ctx.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2); ctx.restore(); });
            if (t - t0 < 2200) requestAnimationFrame(frame); else cv.remove();
        })(t0);
    }

    /* ---------- state changes ---------- */
    function commit(opts) {
        var before = H.level(H.xpTotal(s)).n;
        var fresh = H.evaluateBadges(s);
        H.save(s);
        syncReminder();
        render();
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
        return '<div class="hub-grid">' +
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

            '<section class="card hub-card hub-tip"><div class="hub-card-h">' + I('bulb', 48) + '<div><h2>Money tip of the day</h2></div></div>' +
            '<p class="hub-tip-text">' + esc(H.TIPS[tipIdx]) + '</p>' +
            (s.tipsRead[d] ? '<p class="hub-muted">✓ Read today · ' + Object.keys(s.tipsRead).length + ' tips so far</p>' : '<button class="btn btn-outline-primary rounded-pill" data-action="tip">Got it (+10 XP)</button>') + '</section>' +

            (next ? '<section class="card hub-card"><div class="hub-card-h">' + I(next.icon, 48) + '<div><small class="hub-muted">Your next step</small><h2>' + esc(next.title) + '</h2></div></div>' +
                bar(next.progress) + '<button class="btn btn-primary rounded-pill mt-3" data-go="plan">See how (+' + next.xp + ' XP)</button></section>' : '') +
            '</div>';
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
            '<button class="btn btn-outline-primary btn-sm rounded-pill" data-action="edit">Update my numbers</button></div></section>' +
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

    function vFamily() {
        var t = H.totals(s), steps = H.plan(s);
        return '<div class="hub-grid">' + s.members.map(function (m) {
            var mine = steps.filter(function (x) { return x.id.indexOf('-' + m.id) > 0; });
            var ic = { Self: 'wallet', Spouse: 'heart', Son: 'cap', Daughter: 'cap', Father: 'shield', Mother: 'shield' }[m.relation] || 'star';
            return '<section class="card hub-card hub-member"><div class="hub-card-h">' + I(ic, 52) + '<div><h3>' + esc(m.name || m.relation) + '</h3>' +
                '<p class="hub-muted">' + esc(m.relation) + (m.age ? ' · ' + esc(m.age) + ' yrs' : '') + (H.num(m.income) ? ' · earns ' + inr(m.income) + '/month' : '') + '</p></div></div>' +
                (mine.length ? '<ul class="hub-mini">' + mine.map(function (x) { return '<li>' + (x.done ? '✓ ' : '→ ') + esc(x.title) + '</li>'; }).join('') + '</ul>' : '') + '</section>';
        }).join('') +
            '<section class="card hub-card"><div class="hub-card-h">' + I('chart', 52) + '<div><h3>Family wealth</h3><p class="hub-muted">Net worth ' + lakh(t.netWorth) + '</p></div></div>' +
            '<ul class="hub-mini">' + H.ASSETS.filter(function (a) { return H.num(s.assets[a[0]]); }).map(function (a) { return '<li>' + esc(a[1]) + ': <b>' + lakh(s.assets[a[0]]) + '</b></li>'; }).join('') +
            '<li>Easy-access savings: <b>' + lakh(t.liquid) + '</b></li></ul>' +
            '<button class="btn btn-outline-primary btn-sm rounded-pill mt-2" data-action="edit-members">Add or edit family members</button></section></div>';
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
            '<section class="card hub-card"><div class="hub-card-h">' + I('bell', 48) + '<div><h2 class="h5">Daily reminder</h2><p class="hub-muted">A nudge to check in, log spends and keep your streak.</p></div></div>' +
            '<div class="form-check form-switch mb-2"><input class="form-check-input" type="checkbox" role="switch" id="hubRem"' + (r.enabled ? ' checked' : '') + '><label class="form-check-label" for="hubRem">Remind me every day at</label></div>' +
            '<select class="form-select hub-hour" id="hubHour" aria-label="Reminder time">' + [7, 8, 9, 12, 13, 18, 19, 20, 21, 22].map(function (h) { return '<option value="' + h + '"' + (h === r.hour ? ' selected' : '') + '>' + (h % 12 || 12) + ':00 ' + (h < 12 ? 'AM' : 'PM') + '</option>'; }).join('') + '</select>' +
            '<p class="small hub-muted mt-2" id="hubRemNote">' + reminderNote() + '</p></section>' +
            '<section class="card hub-card"><div class="hub-card-h">' + I('shield', 48) + '<div><h2 class="h5">Your data, your device</h2><p class="hub-muted">Everything you enter is stored only in this browser. Nothing is sent to Nivesguru.</p></div></div>' +
            '<div class="hub-step-actions"><button class="btn btn-outline-primary btn-sm rounded-pill" data-action="export">Download backup</button>' +
            '<label class="btn btn-outline-secondary btn-sm rounded-pill mb-0">Restore backup<input type="file" accept="application/json" id="hubImport" hidden></label>' +
            '<button class="btn btn-outline-danger btn-sm rounded-pill" data-action="reset">Delete all data</button></div></section></div>';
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
    function vWizard() {
        var d = wiz.d, k = wiz.step, body = '';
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
            fld('emi', 'Total loan EMIs', d.emi, 'Home, car, personal loans') + fld('costlyDebt', 'Credit card / personal loan outstanding', d.costlyDebt, 'High-interest debt still to repay') + '</div>';
        if (k === 3) body = '<h2 class="h4">Savings & investments</h2><div class="hub-2col">' +
            fld('liquid', 'Easy-access savings', d.liquid, 'Savings account, sweep FD, liquid fund') + fld('investMonthly', 'Invested every month', d.investMonthly, 'SIPs, PPF, RD, VPF') +
            H.ASSETS.map(function (a) { return fld('a_' + a[0], a[1] + ' (current value)', d.assets[a[0]]); }).join('') + '</div>';
        if (k === 4) body = '<h2 class="h4">Protection</h2><p class="hub-muted">Insurance keeps one bad event from undoing your plan.</p>' +
            fld('termCover', 'Total term life cover', d.termCover, 'Sum assured of pure term plans (not LIC endowment value)') + fld('healthCover', 'Family health insurance cover', d.healthCover, 'Base + top-up, excluding employer cover if you might change jobs');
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
        if (wiz.step === 2) { H.EXPENSE_CATS.forEach(function (c) { d.expenses[c[0]] = H.num(v('e_' + c[0])); }); d.emi = H.num(v('emi')); d.costlyDebt = H.num(v('costlyDebt')); }
        if (wiz.step === 3) { d.liquid = H.num(v('liquid')); d.investMonthly = H.num(v('investMonthly')); H.ASSETS.forEach(function (a) { d.assets[a[0]] = H.num(v('a_' + a[0])); }); }
        if (wiz.step === 4) { d.termCover = H.num(v('termCover')); d.healthCover = H.num(v('healthCover')); }
    }
    function finishWizard() {
        var first = !s.members.length;
        ['family', 'members', 'expenses', 'emi', 'costlyDebt', 'liquid', 'investMonthly', 'assets', 'termCover', 'healthCover'].forEach(function (k) { s[k] = wiz.d[k]; });
        wiz = null;
        if (first) { H.award(s, 'onboarded', 200); view = 'health'; history.replaceState(null, '', '#health'); }
        commit({ celebrate: first });
        if (first) setTimeout(function () { toast('<b>Profile complete! +200 XP</b><br><small>Here is your family money health score.</small>', 'trophy'); }, 400);
        window.scrollTo({ top: root.offsetTop - 80, behavior: 'smooth' });
    }

    /* ---------- render ---------- */
    function render() {
        if (!s.members.length && !wiz) startWizardSilently();
        if (wiz) { root.innerHTML = vWizard(); return; }
        var v = { today: vToday, plan: vPlan, health: vHealth, family: vFamily, rewards: vRewards }[view];
        root.innerHTML = header() + tabs() + '<div class="hub-view" id="hubView">' + v() + '</div>';
    }
    function startWizardSilently() { wiz = { step: 0, d: JSON.parse(JSON.stringify(s)) }; wiz.d.members = [{ id: H.uid(), name: '', relation: 'Self', age: '', income: '' }]; }

    /* ---------- events ---------- */
    root.addEventListener('click', function (e) {
        var b = e.target.closest('button, [data-go]'); if (!b || !root.contains(b)) return;
        if (b.dataset.go) { view = b.dataset.go; history.replaceState(null, '', '#' + view); render(); var tv = root.querySelector('.hub-tabs'); if (tv && tv.getBoundingClientRect().top < 0) tv.scrollIntoView({ block: 'start' }); return; }
        if (b.dataset.habit) {
            toggleHabit(b.dataset.habit);
            if (b.dataset.habit === 'tip' && s.checks[H.today()].tip) s.tipsRead[H.today()] = true;
            commit(); return;
        }
        if (b.dataset.del) { s.log = s.log.filter(function (x) { return x.id !== b.dataset.del; }); commit(); return; }
        if (b.dataset.step) {
            var id = b.dataset.step;
            if (s.done[id]) { delete s.done[id]; H.revoke(s, 'step:' + id); }
            else { s.done[id] = H.today(); H.award(s, 'step:' + id, +b.dataset.xp); toggleHabit('goal', true); toast('<b>Step done! +' + b.dataset.xp + ' XP</b>', 'check'); }
            commit({ celebrate: !!s.done[id] }); return;
        }
        if (b.dataset.wdel !== undefined) { readWizard(); wiz.d.members.splice(+b.dataset.wdel, 1); render(); return; }
        var a = b.dataset.action;
        if (a === 'tip') { s.tipsRead[H.today()] = true; toggleHabit('tip', true); commit(); }
        else if (a === 'edit') startWizard(2);
        else if (a === 'edit-members') startWizard(1);
        else if (a === 'w-add') { readWizard(); wiz.d.members.push({ id: H.uid(), name: '', relation: 'Spouse', age: '', income: '' }); render(); var rows = root.querySelectorAll('.hub-mrow input[name=m_name]'); rows[rows.length - 1].focus(); }
        else if (a === 'w-back') { readWizard(); wiz.step--; render(); }
        else if (a === 'w-cancel') { wiz = null; render(); }
        else if (a === 'export') exportData();
        else if (a === 'reset' && confirm('Delete all your Money Hub data from this device? This cannot be undone.')) { s = H.blank(); H.save(s); syncReminder(); view = 'today'; render(); }
    });
    root.addEventListener('submit', function (e) {
        e.preventDefault();
        var f = e.target;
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
    root.addEventListener('change', function (e) {
        if (e.target.id === 'hubRem') setReminder(e.target.checked);
        if (e.target.id === 'hubHour') { s.settings.reminder.hour = +e.target.value; H.save(s); syncReminder(); }
        if (e.target.id === 'hubImport') importData(e.target.files[0]);
    });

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

    /* ---------- reminders (service worker + periodic background sync where supported) ---------- */
    function reminderNote() {
        if (!('Notification' in window)) return 'Notifications are not supported in this browser.';
        if (Notification.permission === 'denied') return 'Notifications are blocked for this site. Allow them in your browser settings to get reminders.';
        return 'Works best when Nivesguru is installed as an app (browser menu → Install app / Add to Home Screen). Reminders show when your browser is running.';
    }
    function setReminder(on) {
        if (on && 'Notification' in window && Notification.permission !== 'granted') {
            Notification.requestPermission().then(function (p) {
                s.settings.reminder.enabled = p === 'granted'; H.save(s); syncReminder(); render();
                if (p === 'granted') { notify('Reminders are on', 'We\'ll nudge you daily to keep your money streak going.'); registerPeriodic(); }
            });
            return;
        }
        s.settings.reminder.enabled = !!on; H.save(s); syncReminder(); if (on) registerPeriodic(); render();
    }
    function notify(title, body) {
        if (!('serviceWorker' in navigator) || Notification.permission !== 'granted') return;
        navigator.serviceWorker.ready.then(function (reg) {
            reg.showNotification(title, { body: body, icon: '/android-icon-192x192.png', badge: '/maskable_icon_x96.png', tag: 'ng-daily', data: { url: '/money-hub#today' } });
        });
    }
    function registerPeriodic() {
        if (!('serviceWorker' in navigator)) return;
        navigator.serviceWorker.ready.then(function (reg) {
            if (!reg.periodicSync) return;
            navigator.permissions.query({ name: 'periodic-background-sync' }).then(function (st) {
                if (st.state === 'granted') reg.periodicSync.register('ng-daily', { minInterval: 6 * 60 * 60 * 1000 }).catch(function () { });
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
        idb(function (st) { st.put({ enabled: !!r.enabled, hour: r.hour, checkedToday: H.checkedCount(s, d) > 0 ? d : '', streak: H.streak(s) }, 'reminder'); });
    }
    var lastNotified = '';
    setInterval(function () {        // while the page is open: fire the daily nudge at the chosen hour
        var r = s.settings.reminder, d = H.today();
        if (!r.enabled || lastNotified === d || new Date().getHours() < r.hour || H.checkedCount(s, d)) return;
        lastNotified = d;
        var st = H.streak(s);
        notify(st ? 'Keep your ' + st + '-day streak!' : 'Your daily money check-in', 'Tick today\'s habits and log your spends — it takes a minute.');
    }, 60000);

    window.addEventListener('hashchange', function () {
        var h = location.hash.slice(1); if (VIEWS.some(function (v) { return v[0] === h; }) && h !== view) { view = h; render(); }
    });
    render();
    syncReminder();
    window.NGHub = { state: function () { return s; } };   // for debugging and tests
})();
