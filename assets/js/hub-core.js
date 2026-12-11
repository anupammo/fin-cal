/*! Nivesguru Family Money Hub — core logic (no DOM). Finance model, health score, action plan, gamification.
 * All data stays on the user's device. Educational guidance only, not personalised investment advice. */
(function (root) {
    'use strict';

    var KEY = 'ng-hub-v1';
    var EXPENSE_CATS = [
        ['housing', 'Rent / home', 'home'], ['food', 'Food & groceries', 'gift'], ['transport', 'Transport', 'rocket'],
        ['bills', 'Bills & utilities', 'bulb'], ['education', 'Education', 'cap'], ['health', 'Health', 'heart'],
        ['shopping', 'Shopping', 'wallet'], ['fun', 'Entertainment', 'star'], ['other', 'Other', 'receipt']
    ];
    var ASSETS = [['epf', 'EPF / VPF'], ['ppf', 'PPF / SSY'], ['mf', 'Mutual funds & stocks'], ['fd', 'FDs & RDs (locked)'],
        ['gold', 'Gold & SGB'], ['nps', 'NPS'], ['other', 'Other investments']];
    var RELATIONS = ['Self', 'Spouse', 'Son', 'Daughter', 'Father', 'Mother', 'Other'];

    function today(d) {
        d = d || new Date();
        return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    }
    function addDays(iso, k) { var d = new Date(iso + 'T12:00:00'); d.setDate(d.getDate() + k); return today(d); }
    function num(v) { v = parseFloat(v); return isFinite(v) && v > 0 ? v : 0; }
    function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
    function lerp(x, pts) {             // piecewise-linear score from [[x, score], ...] sorted by x
        if (x <= pts[0][0]) return pts[0][1];
        for (var i = 1; i < pts.length; i++) {
            if (x <= pts[i][0]) {
                var a = pts[i - 1], b = pts[i];
                return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]);
            }
        }
        return pts[pts.length - 1][1];
    }
    function uid() { return Math.random().toString(36).slice(2, 9); }

    function blank() {
        return {
            v: 1, createdAt: today(), family: { name: '' }, members: [],
            expenses: {}, emi: 0, costlyDebt: 0, liquid: 0, investMonthly: 0, assets: {},
            termCover: 0, healthCover: 0,
            log: [], checks: {}, xp: {}, badges: {}, done: {}, tipsRead: {},
            settings: { reminder: { enabled: false, hour: 20 } }
        };
    }
    function load() {
        try {
            var s = JSON.parse(localStorage.getItem(KEY));
            if (s && s.v === 1) return Object.assign(blank(), s);
        } catch (e) { }
        return blank();
    }
    function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); return true; } catch (e) { return false; } }

    /* ---------- Finance model ---------- */
    function totals(s) {
        var income = s.members.reduce(function (t, m) { return t + num(m.income); }, 0);
        var spend = EXPENSE_CATS.reduce(function (t, c) { return t + num(s.expenses[c[0]]); }, 0);
        var emi = num(s.emi);
        var surplus = income - spend - emi;
        var invested = ASSETS.reduce(function (t, a) { return t + num(s.assets[a[0]]); }, 0);
        var earners = s.members.filter(function (m) { return num(m.income) > 0; }).length;
        var dependents = s.members.filter(function (m) { return !num(m.income); }).length;
        return {
            income: income, spend: spend, emi: emi, surplus: surplus, invested: invested, liquid: num(s.liquid),
            netWorth: invested + num(s.liquid) - num(s.costlyDebt), investMonthly: num(s.investMonthly),
            savingsRate: income ? surplus / income : 0, earners: earners, dependents: dependents,
            efMonths: (spend + emi) ? num(s.liquid) / (spend + emi) : 0,
            debtRatio: income ? emi / income : 0
        };
    }

    var PILLARS = [
        { id: 'save', name: 'Savings rate', weight: 20, icon: 'piggy' },
        { id: 'ef', name: 'Emergency fund', weight: 20, icon: 'umbrella' },
        { id: 'debt', name: 'Debt load', weight: 15, icon: 'receipt' },
        { id: 'life', name: 'Life cover', weight: 15, icon: 'shield' },
        { id: 'health', name: 'Health cover', weight: 15, icon: 'heart' },
        { id: 'invest', name: 'Investing habit', weight: 15, icon: 'chart' }
    ];
    function score(s) {
        var t = totals(s);
        var annualIncome = t.income * 12;
        var needLife = t.dependents > 0 ? annualIncome * 10 : 0;
        var p = {
            save: { v: lerp(t.savingsRate * 100, [[0, 0], [10, 50], [20, 80], [30, 100]]), detail: Math.round(t.savingsRate * 100) + '% of income left after spending and EMIs', target: '20–30%' },
            ef: { v: lerp(t.efMonths, [[0, 0], [3, 60], [6, 100]]), detail: t.efMonths.toFixed(1) + ' months of expenses in easy-access savings', target: '6 months' },
            debt: { v: lerp(t.debtRatio * 100, [[10, 100], [30, 60], [50, 0]]) - (num(s.costlyDebt) > 0 ? 20 : 0), detail: Math.round(t.debtRatio * 100) + '% of income goes to EMIs' + (num(s.costlyDebt) ? ' · costly debt outstanding' : ''), target: 'under 30%, no card debt' },
            life: { v: needLife ? lerp(num(s.termCover) / needLife, [[0, 0], [0.5, 50], [1, 100]]) : 100, detail: needLife ? 'Term cover is ' + Math.round(num(s.termCover) / needLife * 100) + '% of 10× family income' : 'No dependants listed', target: '10× yearly income' },
            health: { v: lerp(num(s.healthCover), [[0, 0], [300000, 40], [500000, 70], [1000000, 100]]), detail: 'Family health cover of ₹' + Math.round(num(s.healthCover) / 100000) + ' lakh', target: '₹10 lakh+' },
            invest: { v: lerp(t.income ? t.investMonthly / t.income * 100 : 0, [[0, 0], [10, 70], [20, 100]]), detail: (t.income ? Math.round(t.investMonthly / t.income * 100) : 0) + '% of income invested every month', target: '15–20%' }
        };
        var total = 0;
        PILLARS.forEach(function (x) { p[x.id].v = clamp(Math.round(p[x.id].v), 0, 100); total += p[x.id].v * x.weight / 100; });
        total = Math.round(total);
        var label = total >= 80 ? 'Excellent' : total >= 60 ? 'Good' : total >= 40 ? 'Fair' : 'Needs care';
        return { total: total, label: label, pillars: p, t: t };
    }

    /* ---------- Action plan (ordered by priority) ---------- */
    function plan(s) {
        var t = totals(s), steps = [];
        var monthlyNeed = t.spend + t.emi;
        var lakh = function (v) { return '₹' + (Math.round(v / 10000) / 10).toLocaleString('en-IN') + ' lakh'; };
        var inr = function (v) { return '₹' + Math.round(v).toLocaleString('en-IN'); };
        if (num(s.healthCover) < 500000) steps.push({ id: 'health-cover', icon: 'heart', xp: 200, title: 'Get family health insurance of at least ₹5–10 lakh',
            why: 'One hospital stay can wipe out years of savings. Premiums also qualify for Section 80D (old regime).',
            how: ['Compare family floater plans with no room-rent cap', 'Add a ₹10–25 lakh super top-up for low extra cost', 'Cover parents separately if they are 60+'],
            progress: num(s.healthCover) / 1000000, link: ['/80c-tax-saving-calculator', '80C & 80D planner'] });
        if (t.efMonths < 6) {
            var gap = Math.max(0, monthlyNeed * 6 - t.liquid), perMonth = Math.max(1000, Math.round(Math.max(t.surplus, 0) * 0.5 / 500) * 500);
            steps.push({ id: 'emergency-fund', icon: 'umbrella', xp: 300, title: 'Build a 6-month emergency fund (' + lakh(monthlyNeed * 6) + ')',
                why: 'It keeps a job loss or medical bill from turning into debt.',
                how: ['Keep it in a savings account, sweep FD or liquid fund', 'Set an automatic transfer of ' + inr(perMonth) + ' on salary day', 'You need ' + inr(gap) + ' more — about ' + Math.ceil(gap / perMonth) + ' months at that pace'],
                progress: t.liquid / (monthlyNeed * 6 || 1), link: ['/post-office-rd-calculator', 'RD calculator'] });
        }
        if (t.dependents > 0 && num(s.termCover) < t.income * 120) steps.push({ id: 'term-cover', icon: 'shield', xp: 250,
            title: 'Take term life cover of about ' + lakh(t.income * 120),
            why: 'If an earning member is gone, the family should be able to live on the payout.',
            how: ['Choose pure term insurance, not investment-linked plans', 'Cover until the earner turns 60–65', 'Disclose health details honestly so claims are paid'],
            progress: num(s.termCover) / (t.income * 120 || 1) });
        if (num(s.costlyDebt) > 0) steps.push({ id: 'costly-debt', icon: 'receipt', xp: 250, title: 'Clear credit card / personal loan debt (' + inr(s.costlyDebt) + ')',
            why: 'Card debt costs 36–42% a year — no investment beats paying it off.',
            how: ['Pay the costliest debt first, minimums on the rest', 'Pause new card spends until it is cleared', 'Consider a cheaper loan to repay card dues'],
            link: ['/home-loan-emi-calculator', 'Loan prepayment calculator'] });
        if (t.income && t.savingsRate < 0.2) {
            var biggest = EXPENSE_CATS.slice().sort(function (a, b) { return num(s.expenses[b[0]]) - num(s.expenses[a[0]]); })[0];
            steps.push({ id: 'savings-rate', icon: 'piggy', xp: 150, title: 'Raise your savings rate to 20%',
                why: 'You keep ' + Math.round(t.savingsRate * 100) + '% of income today. 20% is a healthy baseline for Indian families.',
                how: ['Your biggest spend is ' + biggest[1].toLowerCase() + ' (' + inr(num(s.expenses[biggest[0]])) + ' a month) — trim 10% there first', 'Log daily spends here for 30 days to find leaks', 'Save first: move money out on salary day, spend the rest'],
                progress: t.savingsRate / 0.2 });
        }
        if (t.income && t.investMonthly < t.income * 0.15) steps.push({ id: 'start-sip', icon: 'chart', xp: 200, title: 'Invest 15% of income every month (' + inr(t.income * 0.15) + ')',
            why: 'Regular investing in diversified funds is how long-term wealth is built.',
            how: ['Start or raise a SIP in a low-cost index fund', 'Step it up 10% every year with your salary', 'Keep goals under 5 years in safer options (RD, PPF, debt funds)'],
            progress: t.investMonthly / (t.income * 0.15 || 1), link: ['/step-up-sip-calculator', 'Step-up SIP calculator'] });
        steps.push({ id: 'tax-check', icon: 'receipt', xp: 100, title: 'Check old vs new tax regime before 31 March',
            why: 'Most salaried families save more in the new regime — but big HRA or home-loan deductions can flip it.',
            how: ['Run your numbers in the income tax calculator', 'Only invest in 80C if it actually saves tax', 'Submit proofs to your employer in Jan–Feb'],
            link: ['/80c-tax-saving-calculator', '80C tax-saving planner'] });
        s.members.forEach(function (m) {
            var age = num(m.age);
            if (m.relation === 'Daughter' && age < 10) steps.push({ id: 'ssy-' + m.id, icon: 'cap', xp: 150, title: 'Open Sukanya Samriddhi for ' + (m.name || 'your daughter'),
                why: '8.2% tax-free, for girls under 10 — great for education and marriage goals.',
                how: ['Open at a post office or bank with her birth certificate', 'Deposit ₹250 to ₹1.5 lakh a year for 15 years', 'Matures when she turns 21'], link: ['/sukanya-samriddhi-yojana-ssy-calculator', 'SSY calculator'] });
            if ((m.relation === 'Son' || m.relation === 'Daughter') && age < 18) steps.push({ id: 'edu-' + m.id, icon: 'cap', xp: 100, title: 'Start an education fund for ' + (m.name || 'your child'),
                why: 'College costs rise faster than general inflation.',
                how: ['Estimate the cost in today\'s money and inflate it at 8–10%', 'Use an equity SIP if the goal is 7+ years away', 'Shift to safer funds 3 years before'], link: ['/systematic-investment-plan-sip-return-calculator', 'SIP calculator'] });
            if ((m.relation === 'Father' || m.relation === 'Mother') && age >= 60) steps.push({ id: 'senior-' + m.id, icon: 'heart', xp: 100, title: 'Secure regular income for ' + (m.name || 'parents'),
                why: 'SCSS pays 8.2% every quarter for senior citizens.',
                how: ['Consider SCSS (up to ₹30 lakh) and POMIS for monthly income', 'Make sure they have their own health cover', 'Use Form 15H to avoid TDS if income is below taxable limit'], link: ['/senior-citizens-savings-scheme-scss-calculator', 'SCSS calculator'] });
        });
        steps.push({ id: 'retirement', icon: 'rocket', xp: 150, title: 'Set a retirement target',
            why: 'Knowing your number makes every SIP feel purposeful.',
            how: ['Work out your corpus in the retirement calculator', 'Count EPF, PPF and NPS towards it', 'Review once a year'], link: ['/retirement-calculator', 'Retirement calculator'] });
        steps.forEach(function (x) { x.done = !!s.done[x.id]; x.progress = clamp(x.progress || 0, 0, 1); });
        return steps;
    }

    /* ---------- Gamification ---------- */
    var HABITS = [
        { id: 'log', text: 'Log today\'s spending', xp: 15, icon: 'receipt' },
        { id: 'budget', text: 'Stay within today\'s budget', xp: 15, icon: 'wallet' },
        { id: 'noimpulse', text: 'No impulse buys today', xp: 10, icon: 'shield' },
        { id: 'tip', text: 'Read today\'s money tip', xp: 10, icon: 'bulb' },
        { id: 'goal', text: 'Move one plan step forward', xp: 20, icon: 'target' },
        { id: 'family', text: 'Talk money with the family (5 min)', xp: 15, icon: 'family' }
    ];
    var LEVELS = ['Saver Seed', 'Smart Saver', 'Budget Boss', 'Planner Pro', 'Investor', 'Wealth Builder', 'Money Guru', 'Legend'];
    function xpTotal(s) { return Object.keys(s.xp).reduce(function (t, k) { return t + s.xp[k]; }, 0); }
    function level(xp) {
        var n = 1; while (100 * n * (n + 1) / 2 <= xp) n++;
        var from = 100 * (n - 1) * n / 2, to = 100 * n * (n + 1) / 2;
        return { n: n, name: LEVELS[Math.min(n, LEVELS.length) - 1], from: from, to: to, pct: (xp - from) / (to - from) };
    }
    function award(s, id, xp) { if (s.xp[id] === undefined) { s.xp[id] = xp; return true; } return false; }
    function revoke(s, id) { delete s.xp[id]; }
    function checkedCount(s, d) { var c = s.checks[d] || {}; return Object.keys(c).filter(function (k) { return c[k]; }).length; }
    function streak(s) {
        var d = today(), n = 0;
        if (!checkedCount(s, d)) d = addDays(d, -1);        // today not done yet: count up to yesterday
        while (checkedCount(s, d)) { n++; d = addDays(d, -1); }
        return n;
    }
    function bestStreak(s) {
        var days = Object.keys(s.checks).filter(function (d) { return checkedCount(s, d); }).sort(), best = 0, run = 0, prev = null;
        days.forEach(function (d) { run = (prev && addDays(prev, 1) === d) ? run + 1 : 1; best = Math.max(best, run); prev = d; });
        return best;
    }
    function spentOn(s, d) { return s.log.filter(function (e) { return e.date === d; }).reduce(function (t, e) { return t + num(e.amount); }, 0); }
    function spentMonth(s, d) {
        var m = (d || today()).slice(0, 7);
        return s.log.filter(function (e) { return e.date.slice(0, 7) === m; }).reduce(function (t, e) { return t + num(e.amount); }, 0);
    }
    function dailyBudget(s) {
        var t = totals(s), d = new Date(), last = new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate();
        var left = t.spend - (spentMonth(s) - spentOn(s, today()));
        return Math.max(0, left / (last - d.getDate() + 1));
    }

    var BADGES = [
        ['first-step', 'First step', 'Completed your family money profile', 'check', function (s) { return s.members.length > 0; }],
        ['family-2', 'Family team', 'Added 2 or more family members', 'family', function (s) { return s.members.length >= 2; }],
        ['first-checkin', 'Checked in', 'Ticked your first daily habit', 'bell', function (s) { return Object.keys(s.checks).some(function (d) { return checkedCount(s, d); }); }],
        ['perfect-day', 'Perfect day', 'Completed every habit in a day', 'star', function (s) { return Object.keys(s.checks).some(function (d) { return checkedCount(s, d) >= HABITS.length; }); }],
        ['streak-3', 'On fire', '3-day check-in streak', 'flame', function (s) { return bestStreak(s) >= 3; }],
        ['streak-7', 'Week warrior', '7-day check-in streak', 'flame', function (s) { return bestStreak(s) >= 7; }],
        ['streak-30', 'Habit hero', '30-day check-in streak', 'trophy', function (s) { return bestStreak(s) >= 30; }],
        ['logger', 'Penny tracker', 'Logged 10 expenses', 'receipt', function (s) { return s.log.length >= 10; }],
        ['plan-1', 'Planner', 'Completed your first plan step', 'target', function (s) { return Object.keys(s.done).length >= 1; }],
        ['plan-5', 'Goal getter', 'Completed 5 plan steps', 'rocket', function (s) { return Object.keys(s.done).length >= 5; }],
        ['ef-3', 'Safety net', '3 months of emergency savings', 'umbrella', function (s) { return s.members.length && totals(s).efMonths >= 3; }],
        ['insured', 'Protected family', 'Health and life cover in place', 'shield', function (s) { return score(s).pillars.health.v >= 70 && score(s).pillars.life.v >= 100; }],
        ['score-60', 'Healthy finances', 'Money health score of 60+', 'heart', function (s) { return s.members.length && score(s).total >= 60; }],
        ['score-80', 'Excellent finances', 'Money health score of 80+', 'trophy', function (s) { return s.members.length && score(s).total >= 80; }],
        ['tips-7', 'Curious mind', 'Read 7 money tips', 'bulb', function (s) { return Object.keys(s.tipsRead).length >= 7; }],
        ['level-5', 'Investor rank', 'Reached level 5', 'star', function (s) { return level(xpTotal(s)).n >= 5; }]
    ].map(function (b) { return { id: b[0], name: b[1], desc: b[2], icon: b[3], test: b[4] }; });
    function evaluateBadges(s) {
        var fresh = [];
        BADGES.forEach(function (b) {
            if (!s.badges[b.id] && b.test(s)) { s.badges[b.id] = today(); award(s, 'badge:' + b.id, 50); fresh.push(b); }
        });
        return fresh;
    }

    var TIPS = [
        'Pay yourself first: move savings out on salary day, then spend what is left.',
        'Keep 6 months of expenses in an easy-access account before investing aggressively.',
        'Buy term insurance for protection and invest separately — avoid mixing the two.',
        'A ₹5,000 monthly SIP at 12% grows to about ₹50 lakh in 20 years.',
        'Credit card interest is 36–42% a year. Always pay the full bill, not the minimum.',
        'Check your free credit report once a year and fix errors early.',
        'Step up your SIP by 10% every year — it can raise your final corpus by 70% or more.',
        'Health insurance with no room-rent cap saves big on hospital bills.',
        'Review old vs new tax regime every year; most salaried people save more in the new one.',
        'Use the 50-30-20 rule as a start: needs, wants, savings.',
        'Name a nominee on every bank account, FD, demat and insurance policy.',
        'Inflation of 6% halves the value of money in about 12 years.',
        'Teach kids with three jars: spend, save, share.',
        'Index funds have low costs and beat most active funds over the long run.',
        'Do not stop SIPs when markets fall — you buy more units cheaply.',
        'Keep financial documents in one shared family folder, physical and digital.',
        'Prepaying a home loan early in its tenure saves the most interest.',
        'PPF earns 7.1% tax-free and is ideal for safe long-term savings.',
        'Senior citizens can get 8.2% quarterly income from SCSS.',
        'A no-spend day each week builds awareness of small leaks.',
        'Automate bill payments to avoid late fees.',
        'Write down 3 money goals with a date and amount — it doubles follow-through.',
        'Gold is a hedge, not a growth engine: keep it to 5–10% of investments.',
        'Never share OTPs or click payment links from unknown messages.',
        'Track net worth every quarter, not daily market swings.',
        'Employer NPS contribution reduces tax even in the new regime.',
        'Before any big purchase, wait 48 hours to beat impulse.',
        'Insure parents early — health premiums rise steeply after 60.',
        'Your EPF earns 8.25%; check your passbook on the EPFO portal.',
        'Small daily savings of ₹100 become ₹36,500 a year.'
    ];
    function tipOfDay(d) { var x = new Date((d || today()) + 'T12:00:00'); var day = Math.floor((x - new Date(x.getFullYear(), 0, 0)) / 864e5); return day % TIPS.length; }

    root.HubCore = {
        KEY: KEY, EXPENSE_CATS: EXPENSE_CATS, ASSETS: ASSETS, RELATIONS: RELATIONS, PILLARS: PILLARS, HABITS: HABITS,
        BADGES: BADGES, TIPS: TIPS, LEVELS: LEVELS,
        today: today, addDays: addDays, num: num, uid: uid, blank: blank, load: load, save: save,
        totals: totals, score: score, plan: plan, xpTotal: xpTotal, level: level, award: award, revoke: revoke,
        checkedCount: checkedCount, streak: streak, bestStreak: bestStreak, spentOn: spentOn, spentMonth: spentMonth,
        dailyBudget: dailyBudget, evaluateBadges: evaluateBadges, tipOfDay: tipOfDay
    };
    if (typeof module !== 'undefined') module.exports = root.HubCore;
})(typeof window !== 'undefined' ? window : globalThis);
