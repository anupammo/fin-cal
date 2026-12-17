/*! Nivesguru Family Money Hub — planning tools and smart nudges (no DOM). Depends on hub-core.js.
 * Emergency fund, recurring income, retirement, portfolio mix, investment pyramid, lifestyle growth and goals,
 * plus the engine that picks personalised notifications through the day.
 * Educational estimates only, not personalised investment advice. All data stays on the user's device. */
(function (root) {
    'use strict';
    var H = root.HubCore || (typeof require !== 'undefined' ? require('./hub-core.js') : null);
    var num = H.num, clamp = H.clamp, kind = H.kind;

    var NF_IN = typeof Intl !== 'undefined' && Intl.NumberFormat ? new Intl.NumberFormat('en-IN') : null; // one formatter, reused (toLocaleString builds a new one per call)
    function grp(n) { return NF_IN ? NF_IN.format(n) : String(n); }
    function inr(v) { return (v < 0 ? '−' : '') + '₹' + grp(Math.round(Math.abs(v || 0))); }
    function lakh(v) {
        v = v || 0; if (v < 0) return '−' + lakh(-v);
        return v >= 1e7 ? '₹' + (v / 1e7).toFixed(2) + ' crore' : v >= 1e5 ? '₹' + (v / 1e5).toFixed(1) + ' lakh' : inr(v);
    }
    function round(v, step) { step = step || 500; return Math.ceil(v / step) * step; }

    /* ---------- Deeper profiling: money personality ---------- */
    var JOBS = [['govt', 'Government / PSU job', 4], ['private', 'Private-sector salary', 6], ['self', 'Self-employed / professional', 9],
        ['business', 'Own business', 9], ['retired', 'Retired', 12], ['none', 'Not earning right now', 9]];
    var QUIZ = [
        { id: 'r1', q: 'If your investments fell 20% in a month, you would…', a: [['Sell everything to stop the loss', 1], ['Sell some and wait', 2], ['Do nothing and wait', 3], ['Invest more while prices are low', 4]] },
        { id: 'r2', q: 'When will you need most of this money?', a: [['Within 3 years', 1], ['In 3–5 years', 2], ['In 5–10 years', 3], ['After 10+ years', 4]] },
        { id: 'r3', q: 'Which matters more to you?', a: [['Never losing money', 1], ['Steady, FD-like growth', 2], ['A balance of growth and safety', 3], ['Highest growth, even with ups and downs', 4]] },
        { id: 'r4', q: 'How much have you invested in mutual funds or shares before?', a: [['Never', 1], ['A little, through SIPs', 2], ['For a few years', 3], ['Many years, through ups and downs', 4]] },
        { id: 'r5', q: 'How secure is your family\'s income?', a: [['Uncertain', 1], ['Varies month to month', 2], ['Stable', 3], ['Very stable with more than one earner', 4]] }
    ];
    var RISK = [
        { min: 0, id: 'conservative', name: 'Safety first', equityMax: 35, desc: 'You value safety. Keep most money in PPF, FDs and debt funds, with a small equity share for growth.' },
        { min: 9, id: 'balanced', name: 'Balanced', equityMax: 55, desc: 'You want growth without sleepless nights. A mix of index funds and safe schemes suits you.' },
        { min: 13, id: 'growth', name: 'Growth seeker', equityMax: 70, desc: 'You can ride out market falls for long-term growth. Equity can be the core of your portfolio.' },
        { min: 17, id: 'aggressive', name: 'Bold investor', equityMax: 80, desc: 'You are comfortable with big swings. Keep discipline: diversify and avoid tips and trading.' }
    ];
    function risk(s) {
        var A = s.answers || {}, answered = QUIZ.filter(function (q) { return A[q.id]; });
        if (answered.length < QUIZ.length) return { done: false, answered: answered.length, total: QUIZ.length, profile: RISK[1], score: 0 };
        var sc = QUIZ.reduce(function (t, q) { return t + num(A[q.id]); }, 0), p = RISK[0];
        RISK.forEach(function (r) { if (sc >= r.min) p = r; });
        return { done: true, answered: QUIZ.length, total: QUIZ.length, profile: p, score: sc };
    }

    /* ---------- 1. Emergency fund ---------- */
    function emergency(s, o) {
        o = o || {};
        var t = H.totals(s), A = s.answers || {};
        var job = kind(JOBS, A.job || 'private');
        var months = o.months || Math.min(12, job[2] + (t.earners <= 1 && t.dependents > 0 && job[0] !== 'retired' ? 1 : 0));
        var monthly = t.spend + t.emi + t.premiumsYear / 12;
        var target = monthly * months, have = t.liquid, gap = Math.max(0, target - have);
        var save = o.save !== undefined ? o.save : Math.max(0, round(t.surplus * 0.5, 500));
        var monthsToFill = gap ? (save ? Math.ceil(gap / save) : Infinity) : 0;
        var steps = [1, 3, months].filter(function (m, i, a) { return a.indexOf(m) === i && m <= months; })
            .map(function (m) { return { months: m, amount: monthly * m, done: have >= monthly * m }; });
        var savingsPart = Math.min(target, monthly), rest = Math.max(0, target - savingsPart);
        return {
            monthly: monthly, months: months, job: job, target: target, have: have, gap: gap, pct: target ? Math.min(1, have / target) : 0,
            covered: monthly ? have / monthly : 0, save: save, monthsToFill: monthsToFill, steps: steps,
            split: [['Savings account (instant)', savingsPart], ['Sweep-in FD (same day)', rest / 2], ['Liquid mutual fund (1 day)', rest / 2]],
            why: job[0] === 'govt' ? 'Your job is very secure, so 4 months is enough.' :
                job[0] === 'self' || job[0] === 'business' ? 'Your income can vary, so keep a bigger cushion of 9 months.' :
                    job[0] === 'retired' ? 'Retired? Keep a full year of expenses within easy reach.' : 'Six months covers a job change or a medical emergency for most salaried families.'
        };
    }

    /* ---------- 2. Recurring income ---------- */
    var FREEDOM = [[0, 'Just starting'], [0.1, 'Side income'], [0.25, 'Quarter way'], [0.5, 'Half way to freedom'], [0.75, 'Almost free'], [1, 'Financially free']];
    function income(s) {
        var t = H.totals(s), need = t.spend + t.emi;
        var streams = s.members.filter(function (m) { return num(m.income); }).map(function (m) {
            return { label: (m.name || m.relation) + '\'s income', amount: num(m.income), passive: s.answers && s.answers.job === 'retired' };
        }).concat((s.incomes || []).map(function (x) {
            var k = kind(H.INCOME_KINDS, x.kind);
            return { label: k[1] + (x.name ? ' · ' + x.name : ''), amount: num(x.amount) * (num(x.freq) || 12) / 12, passive: k[2] };
        })).filter(function (x) { return x.amount > 0; });
        var passive = streams.filter(function (x) { return x.passive; }).reduce(function (a, x) { return a + x.amount; }, 0);
        var total = streams.reduce(function (a, x) { return a + x.amount; }, 0);
        var safeDraw = t.invested * 0.04 / 12;                     // 4% a year: a cautious withdrawal rate
        var ratio = need ? passive / need : 0, stage = FREEDOM[0][1];
        FREEDOM.forEach(function (f) { if (ratio >= f[0]) stage = f[1]; });
        var top = streams.reduce(function (m, x) { return Math.max(m, x.amount); }, 0);
        var corpusForFree = Math.max(0, need - passive) * 12 / 0.04;
        return { streams: streams, total: total, passive: passive, active: total - passive, need: need, ratio: ratio, stage: stage,
            safeDraw: safeDraw, sources: streams.length, dependence: total ? top / total : 0, corpusForFree: corpusForFree };
    }

    /* ---------- 3. Portfolio mix ---------- */
    var RET = { equity: 12, debt: 7, gold: 8, realestate: 6 };
    function targetMix(s) {
        var age = H.selfAge(s) || 35, r = risk(s).profile;
        var equity = clamp(100 - age - 10, 20, r.equityMax);
        if (age >= 60) equity = Math.min(equity, 30);
        return { equity: equity, gold: 10, debt: 100 - equity - 10 };
    }
    function portfolio(s) {
        var t = H.totals(s), a = t.alloc, fin = a.equity + a.debt + a.gold, total = fin + a.realestate;
        var tgt = targetMix(s), now = { equity: 0, debt: 0, gold: 0 };
        if (fin) Object.keys(now).forEach(function (k) { now[k] = a[k] / fin * 100; });
        var moves = Object.keys(now).map(function (k) { return { k: k, now: now[k], target: tgt[k], drift: now[k] - tgt[k], amount: (tgt[k] - now[k]) / 100 * fin }; });
        var blended = total ? (a.equity * RET.equity + a.debt * RET.debt + a.gold * RET.gold + a.realestate * RET.realestate) / total : 0;
        var targetRet = (tgt.equity * RET.equity + tgt.debt * RET.debt + tgt.gold * RET.gold) / 100;
        var H2 = s.holdings || [], warn = [];
        var biggest = H2.reduce(function (m, h) { return num(h.value) > num(m.value) && h.kind !== 'house' ? h : m; }, {});
        if (total && num(biggest.value) / total > 0.5 && H2.length > 1) warn.push('More than half your money is in one investment (' + kind(H.HOLDING_KINDS, biggest.kind)[1] + '). Spread it out.');
        var crypto = H2.filter(function (h) { return h.kind === 'crypto'; }).reduce(function (x, h) { return x + num(h.value); }, 0);
        if (total && crypto / total > 0.05) warn.push('Crypto is ' + Math.round(crypto / total * 100) + '% of your investments. Keep it under 5%.');
        var endow = (s.policies || []).filter(function (p) { return p.kind === 'endowment' || p.kind === 'ulip'; });
        if (endow.length) warn.push('Endowment and ULIP policies usually earn only 4–6%. Before stopping one, compare its surrender value with term cover plus an index fund.');
        if (a.realestate > fin && fin) warn.push('Most of your wealth is in property, which is hard to sell quickly. Build your financial investments too.');
        var health = fin ? clamp(Math.round(100 - moves.reduce(function (x, m) { return x + Math.abs(m.drift); }, 0) * 0.9), 0, 100) : 0;
        return { total: total, fin: fin, alloc: a, now: now, target: tgt, moves: moves, blended: blended, targetRet: targetRet,
            warn: warn, health: health, risk: risk(s), sip: t.investMonthly };
    }

    /* ---------- 4. Retirement ---------- */
    function fvMonthly(P, sip, years, ret, stepUp) {      // lump sum P plus monthly SIP stepped up yearly
        var r = ret / 1200, v = P, m = sip;
        for (var y = 0; y < years; y++) {
            for (var k = 0; k < 12; k++) v = v * (1 + r) + m;
            m *= 1 + (stepUp || 0) / 100;
        }
        return v;
    }
    function retirement(s, o) {
        o = o || {};
        var t = H.totals(s), A = s.answers || {};
        var age = o.age || H.selfAge(s) || 30, retireAge = o.retireAge || num(A.retireAge) || 60, lifeTo = o.lifeTo || 85;
        var infl = o.inflation !== undefined ? o.inflation : 6, pre = o.ret || Math.round(portfolio(s).targetRet * 10) / 10 || 10, post = o.post || 7;
        var spendNow = o.spend !== undefined ? o.spend : t.spend;
        var years = Math.max(0, retireAge - age), yearsIn = Math.max(1, lifeTo - Math.max(age, retireAge));
        var spendThen = spendNow * Math.pow(1 + infl / 100, years);
        var real = (1 + post / 100) / (1 + infl / 100) - 1;
        var passiveThen = t.passiveIncome * Math.pow(1 + infl / 100, years);      // rent, pension and interest you will still receive
        var netThen = Math.max(0, spendThen - passiveThen);
        var need = netThen * 12 * (real ? (1 - Math.pow(1 + real, -yearsIn)) / real * (1 + real) : yearsIn);
        var pot = o.pot !== undefined ? o.pot : t.invested, sip = o.sip !== undefined ? o.sip : t.investMonthly, step = o.stepUp || 0;
        var projected = fvMonthly(pot, sip, years, pre, step);
        var gap = Math.max(0, need - projected);
        var unit = fvMonthly(0, 1, years, pre, 0), unitStep = fvMonthly(0, 1, years, pre, 10);
        // How long does the projected money last after retirement?
        var bal = projected, w = netThen * 12, lastAge = Math.max(age, retireAge);
        for (var y = 0; y < 60 && bal > 0 && w > 0; y++) { bal = (bal - w) * (1 + post / 100); w *= 1 + infl / 100; if (bal > 0) lastAge++; }
        if (w <= 0) bal = 1;
        var series = [];
        for (var a = age; a <= Math.max(age, retireAge); a++) series.push([a, fvMonthly(pot, sip, a - age, pre, step), fvMonthly(pot, sip + (years ? gap / unit : 0), a - age, pre, 0)]);
        return {
            age: age, retireAge: retireAge, lifeTo: lifeTo, years: years, infl: infl, pre: pre, post: post, spendNow: spendNow, spendThen: spendThen, passiveThen: passiveThen,
            need: need, pot: pot, sip: sip, stepUp: step, projected: projected, gap: gap, pct: need ? Math.min(1.5, projected / need) : 1,
            extraSip: years && gap ? round(gap / unit, 100) : 0, extraSipStep: years && gap ? round(gap / unitStep, 100) : 0,
            lastsTo: bal > 0 ? lifeTo + 1 : lastAge, series: series
        };
    }

    /* ---------- 5. Investment pyramid ---------- */
    function pyramid(s) {
        var t = H.totals(s), ef = emergency(s), pf = portfolio(s), age = H.selfAge(s) || 35;
        var lifeNeed = t.dependents ? t.income * 12 * 10 : 0;
        var safe = t.assets.epf + t.assets.ppf + t.assets.nps;
        var eqShare = pf.fin ? pf.alloc.equity / pf.fin * 100 : 0, goldShare = pf.fin ? pf.alloc.gold / pf.fin * 100 : 0;
        var sat = (s.holdings || []).filter(function (h) { return h.kind === 'stocks' || h.kind === 'crypto' || h.kind === 'realestate'; })
            .reduce(function (x, h) { return x + num(h.value); }, 0);
        var L = [
            { id: 'ef', name: 'Emergency fund', icon: 'umbrella', tool: 'emergency', pct: ef.pct,
                desc: ef.months + ' months of expenses you can use within a day.', act: ef.gap ? 'Add ' + lakh(ef.gap) + ' to reach ' + ef.months + ' months' : 'Done — keep it topped up' },
            { id: 'health', name: 'Health insurance', icon: 'heart', jump: 'policies', pct: Math.min(1, (t.healthOwn + t.healthEmployer * 0.5 + (t.has.policies ? 0 : t.healthCover)) / 1000000),
                desc: 'At least ₹10 lakh of family cover of your own, not only from the employer.', act: 'Buy or top up a family floater (a super top-up is cheap)' },
            { id: 'life', name: 'Term life cover', icon: 'shield', jump: 'policies', pct: lifeNeed ? Math.min(1, t.termCover / lifeNeed) : 1,
                desc: lifeNeed ? '10× yearly income, so the family is safe if an earner is gone.' : 'No one depends on your income, so not needed now.', act: lifeNeed ? 'Get term cover of about ' + lakh(lifeNeed) : '' },
            { id: 'debt', name: 'No costly debt', icon: 'receipt', jump: 'loans', pct: t.costlyDebt ? 0 : 1,
                desc: 'No credit card dues, personal loans or BNPL. Clearing 36% interest beats any investment.', act: t.costlyDebt ? 'Clear ' + lakh(t.costlyDebt) + ' of costly debt first' : '' },
            { id: 'safe', name: 'Safe long-term savings', icon: 'piggy', jump: 'holdings', pct: t.income ? (safe ? Math.max(0.2, Math.min(1, safe / (t.income * 12))) : 0) : 0,
                desc: 'EPF, PPF, NPS and Sukanya: tax-friendly, guaranteed or low-risk building blocks.', act: 'Start PPF or VPF, or open NPS for extra tax savings' },
            { id: 'growth', name: 'Core growth (equity funds)', icon: 'chart', tool: 'portfolio', pct: pf.target.equity ? Math.min(1, eqShare / pf.target.equity) * (t.investMonthly ? 1 : 0.7) : 0,
                desc: 'Index or flexi-cap fund SIPs: around ' + pf.target.equity + '% of investments at your age and comfort with risk.', act: 'Start or raise a monthly index-fund SIP' },
            { id: 'gold', name: 'Gold as a cushion', icon: 'coin', tool: 'portfolio', pct: goldShare >= 5 ? 1 : goldShare / 5,
                desc: '5–10% in gold ETFs or gold funds protects you when markets fall.', act: 'Add a gold ETF or gold fund SIP' },
            { id: 'sat', name: 'Satellite bets (optional)', icon: 'rocket', optional: true, pct: sat ? 1 : 0,
                desc: 'Direct stocks, property investing or crypto. Only after the layers below are solid, and under 10–15%.', act: '' }
        ];
        L.forEach(function (l) { l.pct = clamp(l.pct, 0, 1); l.status = l.optional ? (sat ? 'optional-on' : 'optional') : l.pct >= 0.999 ? 'done' : l.pct > 0 ? 'partial' : 'missing'; });
        var core = L.filter(function (l) { return !l.optional; });
        var firstGap = core.filter(function (l) { return l.status !== 'done'; })[0];
        var stages = { ef: 'Foundation builder', health: 'Protector', life: 'Protector', debt: 'Debt crusher', safe: 'Steady saver', growth: 'Wealth grower', gold: 'Diversifier' };
        var baseWeak = core.slice(0, 3).some(function (l) { return l.status === 'missing'; });
        var topHeavy = baseWeak && (eqShare > 0 || sat > 0);
        var tooMuchSat = pf.total && sat / pf.total > 0.25;
        return { layers: L, done: core.filter(function (l) { return l.status === 'done'; }).length, total: core.length,
            stage: firstGap ? stages[firstGap.id] : 'Optimiser', next: firstGap || null, topHeavy: topHeavy, tooMuchSat: tooMuchSat, age: age };
    }

    /* ---------- 6. Lifestyle growth & goals ---------- */
    function goalPlan(s, g, ret) {
        var k = kind(H.GOAL_KINDS, g.kind), now = new Date().getFullYear(), years = Math.max(0, num(g.year) - now);
        var future = num(g.cost) * Math.pow(1 + k[3] / 100, years);
        ret = years <= 3 ? 7 : years <= 7 ? 9 : (ret || 11);
        var savedFuture = num(g.saved) * Math.pow(1 + ret / 100, years);
        var unit = fvMonthly(0, 1, years, ret, 0);
        var sip = years ? Math.max(0, (future - savedFuture) / unit) : Math.max(0, future - num(g.saved));
        var where = years <= 3 ? 'RD / FD or a short-term debt fund' : years <= 7 ? 'Hybrid fund + PPF/RD' : 'Equity index fund SIP';
        return { goal: g, k: k, years: years, future: future, sip: years ? round(sip, 100) : sip, ret: ret, where: where,
            pct: future ? Math.min(1, savedFuture / future) : 0, on: num(g.monthly) >= sip * 0.95 };
    }
    function lifestyle(s, o) {
        o = o || {};
        var t = H.totals(s), up = o.upgrade !== undefined ? o.upgrade : 20, years = o.years || 5, raise = o.raise !== undefined ? o.raise : 8, infl = 6;
        var ret = Math.round(portfolio(s).targetRet * 10) / 10 || 10;
        var spendThen = t.spend * (1 + up / 100) * Math.pow(1 + infl / 100, years);
        var incomeThen = t.income * Math.pow(1 + raise / 100, years);
        var loanEnds = (s.loans || []).filter(function (l) { return num(l.monthsLeft) && num(l.monthsLeft) <= years * 12; }).reduce(function (x, l) { return x + num(l.emi); }, 0);
        var emiThen = Math.max(0, t.emi - loanEnds);
        var surplusThen = incomeThen - spendThen - emiThen, rateThen = incomeThen ? surplusThen / incomeThen : 0;
        var maxUp = t.spend ? Math.max(0, ((incomeThen * 0.8 - emiThen) / (t.spend * Math.pow(1 + infl / 100, years)) - 1) * 100) : 0;
        var ok = rateThen >= 0.2;
        // Net worth paths: keep SIP flat vs step it up 10% a year and invest half of every raise.
        var flat = [], smart = [], v1 = t.invested + t.liquid, v2 = v1, sip1 = t.investMonthly, sip2 = t.investMonthly, inc = t.income;
        for (var y = 0; y <= 20; y++) {
            flat.push(v1); smart.push(v2);
            var newInc = inc * (1 + raise / 100);
            for (var k = 0; k < 12; k++) { v1 = v1 * (1 + ret / 1200) + sip1; v2 = v2 * (1 + ret / 1200) + sip2; }
            sip2 = sip2 * 1.1 + Math.max(0, (newInc - inc) * 0.5); inc = newInc;
        }
        var goals = (s.goals || []).map(function (g) { return goalPlan(s, g, ret); }).sort(function (a, b) { return a.years - b.years; });
        var goalSip = goals.reduce(function (x, g) { return x + (g.years ? g.sip : 0); }, 0);
        return { up: up, years: years, raise: raise, infl: infl, ret: ret, spendNow: t.spend, spendThen: spendThen, incomeNow: t.income, incomeThen: incomeThen,
            emiThen: emiThen, loanEnds: loanEnds, surplusThen: surplusThen, rateThen: rateThen, ok: ok, maxUp: maxUp,
            flat: flat, smart: smart, goals: goals, goalSip: goalSip, surplus: t.surplus, invest: t.investMonthly };
    }

    var TOOLS = [
        { id: 'emergency', name: 'Emergency fund', icon: 'umbrella', blurb: 'How big should your safety net be, and how fast can you build it?' },
        { id: 'income', name: 'Recurring income', icon: 'coin', blurb: 'Your income streams and how close you are to money that works for you.' },
        { id: 'retirement', name: 'Retirement planner', icon: 'flame', blurb: 'The corpus you need, where you are headed, and the SIP that closes the gap.' },
        { id: 'portfolio', name: 'Portfolio check', icon: 'chart', blurb: 'Your equity–debt–gold mix against the right mix for your age and risk.' },
        { id: 'pyramid', name: 'Investment pyramid', icon: 'target', blurb: 'See which layers of a strong money pyramid you have, and which are missing.' },
        { id: 'lifestyle', name: 'Lifestyle & goals', icon: 'rocket', blurb: 'Can you upgrade your lifestyle and still reach every family goal?' }
    ];

    /* ---------- Smart nudges ---------- */
    var NUDGE_CATS = [['dues', 'Due dates (premiums, EMIs, maturities)'], ['streak', 'Daily check-in & streak'], ['budget', 'Spending & budget'],
        ['achieve', 'Achievements & rewards'], ['reco', 'Recommendations from your profile'], ['profile', 'Profile tips (earn XP)'], ['tip', 'Morning money tip']];
    function slotOf(h) { return h < 12 ? 'morning' : h < 17 ? 'afternoon' : 'evening'; }
    function nudges(s, now) {
        now = now || new Date();
        var d = H.today(now), h = now.getHours(), out = [], t = H.totals(s), lv = H.level(H.xpTotal(s)), st = H.streak(s);
        var add = function (cat, key, pri, title, body, icon, go, slots) {
            out.push({ id: cat + ':' + key + ':' + d, cat: cat, priority: pri, title: title, body: body, icon: icon, go: go, slots: slots || ['morning', 'afternoon', 'evening'] });
        };
        if (!s.members.length) return out;
        // Due dates
        H.upcoming(s, 3, d).forEach(function (e) {
            add('dues', e.kind + e.title + e.date, 95 - e.days * 5, (e.days === 0 ? 'Due today: ' : e.days === 1 ? 'Due tomorrow: ' : 'In ' + e.days + ' days: ') + e.title,
                inr(e.amount) + (e.kind === 'maturity' ? ' is coming back to you. Plan where to put it.' : ' — keep the balance ready to avoid penalties.'), e.icon, 'today', ['morning', 'afternoon']);
        });
        // Streak
        var checked = H.checkedCount(s, d);
        if (!checked) add('streak', 'checkin', st >= 3 ? 90 : 70, st ? 'Don\'t lose your ' + st + '-day streak 🔥' : 'Your 1-minute money check-in',
            'Tick today\'s habits and log what you spent' + (st ? ' to make it ' + (st + 1) + ' days.' : '.'), 'flame', 'today', ['evening']);
        else if (checked < H.HABITS.length) add('streak', 'perfect', 40, 'So close to a perfect day', (H.HABITS.length - checked) + ' habits left today for a +50 XP bonus.', 'star', 'today', ['evening']);
        // Budget
        if (t.spend) {
            var b = H.dailyBudget(s), sp = H.spentOn(s, d), month = H.spentMonth(s), day = now.getDate();
            if (sp > b && b > 0) add('budget', 'over', 75, 'Over today\'s budget by ' + inr(sp - b), 'Try a no-spend evening to get back on track.', 'wallet', 'today', ['afternoon', 'evening']);
            else add('budget', 'left', 45, 'You can spend ' + inr(b - sp) + ' more today', 'That keeps this month within your ' + inr(t.spend) + ' budget.', 'wallet', 'today', ['afternoon']);
            if (day >= 20 && month > t.spend * 0.9) add('budget', 'month', 65, 'This month\'s budget is ' + Math.round(month / t.spend * 100) + '% used', 'Ten days to go — hold back on wants until the 1st.', 'receipt', 'health', ['afternoon']);
        }
        if (now.getDate() <= 3 && t.surplus > 0) add('reco', 'payday', 80, 'Salary week: pay yourself first', 'Move ' + inr(Math.max(t.investMonthly, t.surplus * 0.5)) + ' to savings and SIPs before spending.', 'piggy', 'tools/lifestyle', ['morning']);
        // Achievements close at hand
        var toLevel = lv.to - H.xpTotal(s);
        if (toLevel <= 60) add('achieve', 'level' + lv.n, 60, toLevel + ' XP to Level ' + (lv.n + 1), 'Tick two habits and you\'ll level up today.', 'star', 'rewards');
        if (s.log.length >= 7 && s.log.length < 10 && !s.badges.logger) add('achieve', 'logger', 55, (10 - s.log.length) + ' more spends to unlock "Penny tracker"', 'Log today\'s spends to earn the badge and +50 XP.', 'receipt', 'today', ['evening']);
        if (st === 2 || st === 6 || st === 29) add('achieve', 'streak' + st, 70, 'One day from a new streak badge', 'Check in today to hit ' + (st + 1) + ' days in a row.', 'trophy', 'today', ['evening']);
        var used = Object.keys(s.toolsUsed || {}).length;
        if (used && used < TOOLS.length) add('achieve', 'tools', 35, 'Try another planning tool', (TOOLS.length - used) + ' tools left to earn the "Toolkit explorer" badge.', 'target', 'tools');
        // Recommendations from the profile (one per day, rotating through gaps)
        var py = pyramid(s), ef = emergency(s), ret = retirement(s), recos = [];
        if (py.next) recos.push([py.next.name + ': your next money layer', py.next.act + '.', py.next.icon, 'tools/pyramid']);
        if (ef.gap && ef.save) recos.push(['Emergency fund: ' + Math.round(ef.pct * 100) + '% done', 'Saving ' + inr(ef.save) + ' a month fills it in ' + ef.monthsToFill + ' months.', 'umbrella', 'tools/emergency']);
        if (ret.years && ret.gap) recos.push(['Retirement: ' + Math.round(Math.min(1, ret.pct) * 100) + '% on track', 'An extra SIP of ' + inr(ret.extraSipStep) + ' (raised 10% a year) closes the gap.', 'flame', 'tools/retirement']);
        (s.goals || []).forEach(function (g) { var gp = goalPlan(s, g); if (gp.years && !gp.on) recos.push([gp.k[1] + ' in ' + gp.years + ' years', 'Needs about ' + inr(gp.sip) + ' a month in ' + gp.where + '.', gp.k[2], 'tools/lifestyle']); });
        var pf = portfolio(s), drift = pf.moves.filter(function (m) { return Math.abs(m.drift) >= 10; })[0];
        if (pf.fin && drift) recos.push(['Your portfolio has drifted', drift.k[0].toUpperCase() + drift.k.slice(1) + ' is ' + Math.round(drift.now) + '% vs ' + drift.target + '% target. Steer new SIPs to rebalance.', 'chart', 'tools/portfolio']);
        if (recos.length) { var r = recos[Math.floor(new Date(d + 'T12:00:00').getTime() / 864e5) % recos.length]; add('reco', 'daily', 68, r[0], r[1], r[2], r[3], ['afternoon', 'morning']); }
        // Profile gaps → better recommendations
        var pr = H.profile(s).sections.filter(function (x) { return !x.done; })[0];
        if (pr) add('profile', pr.id, 50, 'Add your ' + pr.name.toLowerCase() + ' (+' + pr.xp + ' XP)', 'It sharpens your recommendations and health score.', pr.icon, pr.id === 'about' ? 'tools/quiz' : 'profile', ['morning', 'afternoon']);
        // Tip
        if (!s.tipsRead[d]) add('tip', 'tip', 30, 'Today\'s money tip', H.TIPS[H.tipOfDay(d)], 'bulb', 'today', ['morning']);
        if (now.getDay() === 0) add('reco', 'weekly', 58, 'Sunday money review', 'Check this week\'s spending and update any balances — 5 minutes, +XP.', 'heart', 'health', ['morning', 'afternoon']);
        return out.sort(function (a, b) { return b.priority - a.priority; });
    }
    function defaultNotify() { return { cats: { dues: true, streak: true, budget: true, achieve: true, reco: true, profile: true, tip: true }, max: 3, quietFrom: 22, quietTo: 8 }; }
    /* Pick the one notification to send now, or null. sent = today's sent entries as 'id|slot'. */
    function pickNotification(s, now, sent) {
        now = now || new Date(); sent = sent || [];
        var r = (s.settings || {}).reminder || {}, n = Object.assign(defaultNotify(), (s.settings || {}).notify || {});
        if (!r.enabled) return null;
        var h = now.getHours();
        if (n.quietFrom > n.quietTo ? (h >= n.quietFrom || h < n.quietTo) : (h >= n.quietFrom && h < n.quietTo)) return null;
        if (sent.length >= n.max) return null;
        var slot = slotOf(h);
        if (slot === 'evening' && h < (r.hour || 20)) slot = 'afternoon';      // evening nudges wait for the chosen reminder hour
        var ids = sent.map(function (e) { return e.split('|')[0]; });
        var pool = nudges(s, now).filter(function (x) { return n.cats[x.cat] !== false && ids.indexOf(x.id) < 0 && x.slots.indexOf(slot) >= 0; });
        var sentSlots = sent.map(function (id) { return id.split('|')[1]; });
        if (sentSlots.indexOf(slot) >= 0 && !(pool[0] && pool[0].priority >= 85)) return null;   // one per slot, unless urgent
        return pool[0] ? Object.assign({ slot: slot }, pool[0]) : null;
    }

    var TOOL_BADGES = [
        ['toolkit', 'Toolkit explorer', 'Opened all 6 planning tools', 'target', function (s) { return Object.keys(s.toolsUsed || {}).length >= TOOLS.length; }],
        ['know-yourself', 'Know yourself', 'Finished the money personality quiz', 'bulb', function (s) { return risk(s).done && !!(s.answers || {}).job; }],
        ['goal-setter', 'Goal setter', 'Added 3 family goals', 'rocket', function (s) { return (s.goals || []).length >= 3; }],
        ['strong-base', 'Strong base', 'Bottom 4 layers of the pyramid complete', 'shield', function (s) { return s.members.length && pyramid(s).layers.slice(0, 4).every(function (l) { return l.status === 'done'; }); }],
        ['pyramid-top', 'Pyramid master', 'Every core layer of the investment pyramid in place', 'trophy', function (s) { return s.members.length && pyramid(s).next === null; }],
        ['retire-ready', 'Retirement on track', 'Projected corpus covers your retirement need', 'flame', function (s) { return s.members.length && H.totals(s).spend > 0 && retirement(s).pct >= 1; }],
        ['second-income', 'Second income', 'A regular income besides salary', 'coin', function (s) { return (s.incomes || []).some(function (x) { return num(x.amount); }); }]
    ];
    TOOL_BADGES.forEach(function (b) {
        if (!H.BADGES.some(function (x) { return x.id === b[0]; })) H.BADGES.push({ id: b[0], name: b[1], desc: b[2], icon: b[3], test: b[4] });
    });

    root.HubTools = {
        JOBS: JOBS, QUIZ: QUIZ, RISK: RISK, TOOLS: TOOLS, NUDGE_CATS: NUDGE_CATS, RET: RET,
        risk: risk, emergency: emergency, income: income, portfolio: portfolio, targetMix: targetMix, retirement: retirement,
        pyramid: pyramid, lifestyle: lifestyle, goalPlan: goalPlan, fvMonthly: fvMonthly,
        nudges: nudges, pickNotification: pickNotification, defaultNotify: defaultNotify, slotOf: slotOf, inr: inr, lakh: lakh
    };
    if (typeof module !== 'undefined') module.exports = root.HubTools;
})(typeof window !== 'undefined' ? window : globalThis);
