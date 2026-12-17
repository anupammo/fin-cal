/*! Nivesguru Family Money Hub — core logic (no DOM). Finance model, health score, action plan, gamification.
 * All data stays on the user's device. Educational guidance only, not personalised investment advice. */
(function (root) {
    'use strict';

    var NF_IN = typeof Intl !== 'undefined' && Intl.NumberFormat ? new Intl.NumberFormat('en-IN') : null; // one formatter, reused (toLocaleString builds a new one per call)
    function grp(n) { return NF_IN ? NF_IN.format(n) : String(n); }
    var KEY = 'ng-hub-v1';
    var EXPENSE_CATS = [
        ['housing', 'Rent / home', 'home'], ['food', 'Food & groceries', 'gift'], ['transport', 'Transport', 'rocket'],
        ['bills', 'Bills & utilities', 'bulb'], ['education', 'Education', 'cap'], ['health', 'Health', 'heart'],
        ['shopping', 'Shopping', 'wallet'], ['fun', 'Entertainment', 'star'], ['other', 'Other', 'receipt']
    ];
    var ASSETS = [['epf', 'EPF / VPF'], ['ppf', 'PPF / SSY'], ['mf', 'Mutual funds & stocks'], ['fd', 'FDs & RDs (locked)'],
        ['gold', 'Gold & SGB'], ['nps', 'NPS'], ['other', 'Other investments']];
    var RELATIONS = ['Self', 'Spouse', 'Son', 'Daughter', 'Father', 'Mother', 'Other'];

    /* Detailed profile catalogues. Never store account numbers, policy numbers, passwords or PINs. */
    var ACCOUNT_KINDS = [            // [id, label, counts as emergency fund by default]
        ['savings', 'Savings account', true], ['salary', 'Salary account', true], ['current', 'Current account', true],
        ['sweep', 'Sweep-in / auto FD', true], ['fd', 'Fixed deposit', false], ['rd', 'Recurring deposit', false],
        ['cash', 'Cash at home', true], ['wallet', 'Wallet / UPI balance', true]
    ];
    var POLICY_KINDS = [             // [id, label, icon, group]
        ['health', 'Health insurance', 'heart', 'health'], ['topup', 'Super top-up (health)', 'heart', 'health'],
        ['term', 'Term life insurance', 'shield', 'life'], ['endowment', 'Endowment / money-back', 'shield', 'life'],
        ['ulip', 'ULIP', 'chart', 'life'], ['accident', 'Personal accident', 'shield', 'other'],
        ['critical', 'Critical illness', 'heart', 'other'], ['vehicle', 'Vehicle insurance', 'rocket', 'other'],
        ['home', 'Home insurance', 'home', 'other']
    ];
    var LOAN_KINDS = [               // [id, label, typical rate %]
        ['home', 'Home loan', 8.5], ['car', 'Car / two-wheeler loan', 9.5], ['education', 'Education loan', 10],
        ['personal', 'Personal loan', 14], ['card', 'Credit card dues', 40], ['gold', 'Gold loan', 10],
        ['business', 'Business loan', 13], ['bnpl', 'Buy now, pay later', 30], ['other', 'Other loan', 12]
    ];
    var HOLDING_KINDS = [            // [id, label, ASSETS bucket, risk class]
        ['mf_equity', 'Equity mutual fund / SIP', 'mf', 'equity'], ['mf_debt', 'Debt / liquid fund', 'mf', 'debt'],
        ['stocks', 'Direct stocks', 'mf', 'equity'], ['epf', 'EPF / VPF', 'epf', 'debt'], ['ppf', 'PPF', 'ppf', 'debt'],
        ['ssy', 'Sukanya Samriddhi', 'ppf', 'debt'], ['nps', 'NPS', 'nps', 'mixed'], ['gold', 'Gold / SGB / gold ETF', 'gold', 'gold'],
        ['postoffice', 'Post office scheme (NSC, KVP, SCSS, MIS)', 'fd', 'debt'], ['bonds', 'Bonds', 'fd', 'debt'],
        ['realestate', 'Property (other than your home)', 'other', 'realestate'], ['house', 'Your own home (market value)', 'other', 'home'],
        ['crypto', 'Crypto', 'other', 'equity'], ['other', 'Other investment', 'other', 'debt']
    ];
    var INCOME_KINDS = [             // [id, label, passive?]
        ['rent', 'Rent from property', true], ['pension', 'Pension / annuity', true], ['interest', 'Interest payouts (FD, MIS, SCSS)', true],
        ['dividend', 'Dividends / SWP', true], ['business', 'Business income', false], ['freelance', 'Freelance / side work', false],
        ['other', 'Other regular income', false]
    ];
    var GOAL_KINDS = [               // [id, label, icon, inflation %]
        ['education', 'Child\'s education', 'cap', 10], ['wedding', 'Wedding', 'gift', 7], ['house', 'Buy a home', 'home', 7],
        ['car', 'Car / bike', 'rocket', 5], ['travel', 'Family trip', 'star', 7], ['emergency', 'Big medical reserve', 'heart', 10],
        ['early', 'Retire early', 'flame', 6], ['other', 'Other goal', 'target', 6]
    ];
    var FREQS = [[12, 'Monthly'], [4, 'Quarterly'], [2, 'Half-yearly'], [1, 'Yearly']];
    function kind(list, id) { return list.filter(function (k) { return k[0] === id; })[0] || list[list.length - 1]; }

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
            accounts: [], policies: [], loans: [], holdings: [], incomes: [], goals: [], answers: {}, flags: {}, toolsUsed: {}, nudgeRead: {},
            log: [], checks: {}, xp: {}, badges: {}, done: {}, tipsRead: {},
            settings: { reminder: { enabled: false, hour: 20 } }
        };
    }
    function load() {
        try {
            var s = JSON.parse(localStorage.getItem(KEY));
            if (s && s.v === 1) { s = Object.assign(blank(), s); s.flags = s.flags || {}; return s; }
        } catch (e) { }
        return blank();
    }
    function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); return true; } catch (e) { return false; } }

    /* ---------- Finance model ---------- */
    function sum(list, f) { return list.reduce(function (t, x) { return t + num(typeof f === 'function' ? f(x) : x[f]); }, 0); }
    function isCostly(l) { return l.kind === 'card' || l.kind === 'personal' || l.kind === 'bnpl' || num(l.rate) >= 14; }
    function covers(p, memberId) { return p.covered === 'family' || p.covered === memberId; }

    /* Totals come from the detailed lists when the user has filled them in, otherwise from the quick estimates. */
    function totals(s) {
        var A = s.accounts || [], P = s.policies || [], L = s.loans || [], Hd = s.holdings || [], F = s.flags || {};
        var has = { accounts: A.length > 0, policies: P.length > 0, loans: L.length > 0, holdings: Hd.length > 0 };
        var salary = s.members.reduce(function (t, m) { return t + num(m.income); }, 0);
        var monthlyOf = function (x) { return num(x.amount) * (num(x.freq) || 12) / 12; };
        var IN = s.incomes || [];
        var otherIncome = sum(IN, monthlyOf);
        var passiveIncome = sum(IN.filter(function (x) { return kind(INCOME_KINDS, x.kind)[2]; }), monthlyOf);
        var income = salary + otherIncome;
        var spend = EXPENSE_CATS.reduce(function (t, c) { return t + num(s.expenses[c[0]]); }, 0);

        var liquidAcc = sum(A.filter(function (a) { return a.emergency; }), 'balance');
        var liquidFunds = sum(Hd.filter(function (h) { return h.kind === 'mf_debt' && h.emergency; }), 'value');
        var liquid = has.accounts ? liquidAcc + liquidFunds : num(s.liquid) + liquidFunds;

        var assets = {};
        ASSETS.forEach(function (a) { assets[a[0]] = has.holdings ? 0 : num(s.assets[a[0]]); });
        var home = 0, alloc = { equity: 0, debt: 0, gold: 0, realestate: 0 };
        Hd.forEach(function (h) {
            var k = kind(HOLDING_KINDS, h.kind), v = num(h.value);
            if (k[3] === 'home') { home += v; return; }
            if (h.kind === 'mf_debt' && h.emergency) return;           // already counted as emergency fund
            assets[k[2]] += v;
            if (k[3] === 'mixed') { alloc.equity += v / 2; alloc.debt += v / 2; } else alloc[k[3]] += v;
        });
        var lockedAcc = sum(A.filter(function (a) { return !a.emergency; }), 'balance');
        if (has.accounts) { assets.fd = (has.holdings ? assets.fd : 0) + lockedAcc; alloc.debt += lockedAcc; }
        var invested = ASSETS.reduce(function (t, a) { return t + assets[a[0]]; }, 0);
        var rdMonthly = sum(A.filter(function (a) { return a.kind === 'rd'; }), 'monthly');
        var investMonthly = has.holdings ? sum(Hd, 'monthly') + rdMonthly : num(s.investMonthly);

        var emi = has.loans ? sum(L, 'emi') : (F.noLoans ? 0 : num(s.emi));
        var costlyDebt = has.loans ? sum(L.filter(isCostly), 'outstanding') : (F.noLoans ? 0 : num(s.costlyDebt));
        var loanTotal = has.loans ? sum(L, 'outstanding') : costlyDebt;

        var life = P.filter(function (p) { return kind(POLICY_KINDS, p.kind)[3] === 'life'; });
        var health = P.filter(function (p) { return kind(POLICY_KINDS, p.kind)[3] === 'health'; });
        var termCover = has.policies ? sum(life, 'cover') : (F.noPolicies ? 0 : num(s.termCover));
        var healthOwn = sum(health.filter(function (p) { return !p.employer; }), 'cover');
        var healthEmployer = sum(health.filter(function (p) { return p.employer; }), 'cover');
        var healthCover = has.policies ? healthOwn + healthEmployer : (F.noPolicies ? 0 : num(s.healthCover));
        var premiumsYear = sum(P, function (p) { return num(p.premium) * (num(p.freq) || 1); });

        var surplus = income - spend - emi;
        var earners = s.members.filter(function (m) { return num(m.income) > 0; }).length;
        var dependents = s.members.filter(function (m) { return !num(m.income); }).length;
        return {
            has: has, income: income, salary: salary, otherIncome: otherIncome, passiveIncome: passiveIncome, spend: spend, emi: emi, surplus: surplus, invested: invested, assets: assets, alloc: alloc,
            liquid: liquid, home: home, loanTotal: loanTotal, costlyDebt: costlyDebt,
            netWorth: invested + liquid + home - loanTotal, investMonthly: investMonthly,
            termCover: termCover, healthCover: healthCover, healthOwn: healthOwn, healthEmployer: healthEmployer,
            premiumsYear: premiumsYear, bankTotal: sum(A, 'balance'), lockedAcc: has.accounts ? lockedAcc : 0,
            savingsRate: income ? surplus / income : 0, earners: earners, dependents: dependents,
            efMonths: (spend + emi) ? liquid / (spend + emi) : 0,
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
            debt: { v: lerp(t.debtRatio * 100, [[10, 100], [30, 60], [50, 0]]) - (t.costlyDebt > 0 ? 20 : 0), detail: Math.round(t.debtRatio * 100) + '% of income goes to EMIs' + (t.costlyDebt ? ' · costly debt outstanding' : ''), target: 'under 30%, no card debt' },
            life: { v: needLife ? lerp(t.termCover / needLife, [[0, 0], [0.5, 50], [1, 100]]) : 100, detail: needLife ? 'Life cover is ' + Math.round(t.termCover / needLife * 100) + '% of 10× family income' : 'No dependants listed', target: '10× yearly income' },
            health: { v: lerp(t.healthOwn + t.healthEmployer * 0.5 + (t.has.policies ? 0 : t.healthCover), [[0, 0], [300000, 40], [500000, 70], [1000000, 100]]),
                detail: 'Family health cover of ₹' + Math.round(t.healthCover / 100000) + ' lakh' + (t.healthEmployer ? ' (₹' + Math.round(t.healthEmployer / 100000) + ' lakh from employer, counted at half)' : ''), target: '₹10 lakh+ of your own' },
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
        var lakh = function (v) { return v >= 1e7 ? '₹' + grp(Math.round(v / 1e5) / 100) + ' crore' : '₹' + grp(Math.round(v / 10000) / 10) + ' lakh'; };
        var inr = function (v) { return '₹' + grp(Math.round(v)); };
        if (t.healthCover < 500000) steps.push({ id: 'health-cover', icon: 'heart', xp: 200, title: 'Get family health insurance of at least ₹5–10 lakh',
            why: 'One hospital stay can wipe out years of savings. Premiums also qualify for Section 80D (old regime).',
            how: ['Compare family floater plans with no room-rent cap', 'Add a ₹10–25 lakh super top-up for low extra cost', 'Cover parents separately if they are 60+'],
            progress: t.healthCover / 1000000, link: ['/80c-tax-saving-calculator', '80C & 80D planner'] });
        if (t.efMonths < 6) {
            var gap = Math.max(0, monthlyNeed * 6 - t.liquid), perMonth = Math.max(1000, Math.round(Math.max(t.surplus, 0) * 0.5 / 500) * 500);
            steps.push({ id: 'emergency-fund', icon: 'umbrella', xp: 300, title: 'Build a 6-month emergency fund (' + lakh(monthlyNeed * 6) + ')',
                why: 'It keeps a job loss or medical bill from turning into debt.',
                how: ['Keep it in a savings account, sweep FD or liquid fund', 'Set an automatic transfer of ' + inr(perMonth) + ' on salary day', 'You need ' + inr(gap) + ' more — about ' + Math.ceil(gap / perMonth) + ' months at that pace'],
                progress: t.liquid / (monthlyNeed * 6 || 1), link: ['/post-office-rd-calculator', 'RD calculator'] });
        }
        if (t.dependents > 0 && t.termCover < t.income * 120) steps.push({ id: 'term-cover', icon: 'shield', xp: 250,
            title: (t.termCover ? 'Raise life cover to about ' : 'Take term life cover of about ') + lakh(t.income * 120),
            why: 'If an earning member is gone, the family should be able to live on the payout.',
            how: ['Choose pure term insurance, not investment-linked plans', 'Cover until the earner turns 60–65', 'Disclose health details honestly so claims are paid'],
            progress: t.termCover / (t.income * 120 || 1) });
        if (t.costlyDebt > 0) steps.push({ id: 'costly-debt', icon: 'receipt', xp: 250, title: 'Clear credit card / personal loan debt (' + inr(t.costlyDebt) + ')',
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
        detailSteps(s, t, steps, lakh, inr);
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

    /* ---------- Recommendations from the detailed profile ---------- */
    function memberLabel(s, id) {
        if (id === 'family') return 'the whole family';
        var m = s.members.filter(function (x) { return x.id === id; })[0];
        return m ? (m.name || m.relation) : 'family member';
    }
    function selfAge(s) {
        var m = s.members.filter(function (x) { return x.relation === 'Self'; })[0] || s.members[0];
        return m ? num(m.age) : 0;
    }
    function nomineeItems(s) {
        return (s.accounts || []).filter(function (a) { return a.kind !== 'cash' && a.kind !== 'wallet'; })
            .concat((s.policies || []).filter(function (p) { return kind(POLICY_KINDS, p.kind)[3] === 'life'; }))
            .concat((s.holdings || []).filter(function (h) { return h.kind !== 'house'; }));
    }
    function detailSteps(s, t, steps, lakh, inr) {
        var P = s.policies || [], L = s.loans || [], A = s.accounts || [], need = t.spend + t.emi;
        if (t.has.policies) {
            var health = P.filter(function (p) { return kind(POLICY_KINDS, p.kind)[3] === 'health'; });
            var familyFloater = health.some(function (p) { return p.covered === 'family'; });
            if (!familyFloater) s.members.forEach(function (m) {
                if (!health.some(function (p) { return covers(p, m.id); })) steps.push({ id: 'health-' + m.id, icon: 'heart', xp: 100,
                    title: 'Add health cover for ' + (m.name || m.relation),
                    why: (m.name || m.relation) + ' is not covered by any health policy you added.' + (num(m.age) >= 60 ? ' Premiums rise steeply with age, so act soon.' : ''),
                    how: [num(m.age) >= 60 ? 'Look at senior-citizen plans with low co-pay and short waiting periods' : 'Adding them to a family floater is usually cheapest',
                        'Check waiting periods for existing illnesses', 'Keep the policy document in the family folder'] });
            });
            if (t.healthEmployer > 0 && t.healthOwn === 0 && t.healthCover >= 500000) steps.push({ id: 'own-health', icon: 'heart', xp: 150,
                title: 'Buy a health policy of your own, not only the employer cover',
                why: 'Employer cover ends when you change or lose your job — exactly when you can least afford a gap.',
                how: ['Buy a ₹5–10 lakh family floater while you are healthy', 'Add a super top-up above the employer cover', 'Port the policy if you switch insurers; never let it lapse'] });
            P.filter(function (p) { return (p.kind === 'endowment' || p.kind === 'ulip') && num(p.premium) && num(p.cover) < 10 * num(p.premium) * (num(p.freq) || 1); })
                .forEach(function (p) {
                    var yearly = num(p.premium) * (num(p.freq) || 1);
                    steps.push({ id: 'review-' + p.id, icon: 'shield', xp: 100,
                        title: 'Review low-cover policy' + (p.insurer ? ' (' + p.insurer + ')' : '') + ': ' + inr(yearly) + ' a year for ' + lakh(num(p.cover)) + ' cover',
                        why: 'Investment-cum-insurance plans give little cover and usually 4–6% returns. A term plan gives far more cover for the same premium.',
                        how: ['Check the surrender and paid-up value with the insurer first — do not stop paying in a hurry', 'Buy adequate term cover before changing anything', p.kind === 'ulip' ? 'ULIPs have a 5-year lock-in; review charges after it ends' : 'If the policy is near maturity, it may be best to continue'] });
                });
            if (t.income && t.premiumsYear > t.income * 12 * 0.1) steps.push({ id: 'premium-load', icon: 'receipt', xp: 100,
                title: 'Insurance premiums are ' + Math.round(t.premiumsYear / (t.income * 12) * 100) + '% of income — review them',
                why: 'Over 10% of income on premiums usually means expensive investment-linked policies.',
                how: ['List each policy\'s cover versus premium', 'Keep term + health; question the rest', 'Redirect savings into PPF or SIPs'] });
        }
        if (t.has.loans) {
            var dear = L.filter(function (l) { return num(l.outstanding) && num(l.rate) >= 11; }).sort(function (a, b) { return num(b.rate) - num(a.rate); });
            if (dear.length) steps.push({ id: 'prepay-' + dear[0].id, icon: 'receipt', xp: 150,
                title: 'Prepay your ' + kind(LOAN_KINDS, dear[0].kind)[1].toLowerCase() + ' at ' + num(dear[0].rate) + '% first',
                why: 'Paying off the costliest loan first (the "avalanche" method) saves the most interest.',
                how: dear.map(function (l) { return kind(LOAN_KINDS, l.kind)[1] + (l.lender ? ' – ' + l.lender : '') + ': ' + inr(num(l.outstanding)) + ' at ' + num(l.rate) + '%'; })
                    .concat(['Pay minimum EMIs on the others and put every spare rupee into #1']),
                link: ['/home-loan-emi-calculator', 'Prepayment calculator'] });
            if (t.debtRatio > 0.4) steps.push({ id: 'emi-load', icon: 'receipt', xp: 150,
                title: 'Bring EMIs under 40% of income (now ' + Math.round(t.debtRatio * 100) + '%)',
                why: 'High EMIs leave no room for savings and make lenders refuse new credit.',
                how: ['Take no new loans or BNPL until the ratio falls', 'Close the smallest loan first for quick relief', 'Ask your bank about lowering the rate or balance transfer on your home loan'] });
        }
        if (need && t.liquid > need * 9) {
            var idle = t.liquid - need * 6;
            steps.push({ id: 'idle-cash', icon: 'coin', xp: 100, title: 'Put ' + inr(idle) + ' of idle cash to work',
                why: 'You hold ' + (t.liquid / need).toFixed(1) + ' months of expenses in easy-access money. Above 6 months, inflation eats it.',
                how: ['Goals within 1–3 years: FD ladder or short-term debt fund', 'Goals 5+ years away: equity SIP or index fund', 'Keep the 6-month emergency fund where it is'],
                link: ['/fixed-deposit-fd-calculator', 'FD calculator'] });
        }
        var banks = A.filter(function (a) { return a.kind === 'savings' || a.kind === 'salary' || a.kind === 'current'; });
        if (banks.length > 3) steps.push({ id: 'consolidate', icon: 'wallet', xp: 50, title: 'Close dormant bank accounts (' + banks.length + ' open)',
            why: 'Unused accounts charge minimum-balance fees and are easy to forget in a crisis.',
            how: ['Keep one salary account, one for savings, and a joint account if needed', 'Move standing instructions before closing', 'Update the account in EPF, insurance and tax records'] });
        var invest = t.alloc.equity + t.alloc.debt + t.alloc.gold + t.alloc.realestate;
        if (t.has.holdings && invest >= 100000) {
            var age = selfAge(s), target = clamp(100 - (age || 35) - 10, 30, 70), eq = t.alloc.equity / invest * 100;
            if (eq < target - 15) steps.push({ id: 'equity-low', icon: 'chart', xp: 100,
                title: 'Add growth: equity is ' + Math.round(eq) + '% of investments (guide ~' + target + '%)',
                why: 'For long goals, too little equity means your money may not beat inflation.',
                how: ['Put new SIPs into a Nifty 50 or flexi-cap index fund', 'Keep FDs/PPF for goals under 5 years', 'Increase equity gradually, not in one go'], link: ['/systematic-investment-plan-sip-return-calculator', 'SIP calculator'] });
            if (eq > target + 15) steps.push({ id: 'equity-high', icon: 'shield', xp: 100,
                title: 'Lower risk: equity is ' + Math.round(eq) + '% of investments (guide ~' + target + '%)',
                why: 'A market fall of 30–40% would hit your plan hard, especially near a goal.',
                how: ['Direct new money to PPF, EPF/VPF or debt funds', 'Move money for goals within 3 years out of equity', 'Rebalance once a year'] });
            if (t.alloc.gold / invest > 0.15) steps.push({ id: 'gold-high', icon: 'coin', xp: 50,
                title: 'Gold is ' + Math.round(t.alloc.gold / invest * 100) + '% of investments — keep it near 10%',
                why: 'Gold protects in a crisis but grows slower than equity over the long run.',
                how: ['Pause new gold buying', 'Prefer gold ETFs or gold funds over jewellery for investing'] });
        }
        var items = nomineeItems(s), missing = items.filter(function (x) { return !x.nominee; });
        if (items.length && missing.length) steps.push({ id: 'nominees', icon: 'family', xp: 100,
            title: 'Add nominees to ' + missing.length + ' account' + (missing.length > 1 ? 's and policies' : ' or policy'),
            why: 'Without a nominee, your family may need court papers and months of work to claim the money.',
            how: missing.slice(0, 4).map(function (x) { return 'Add a nominee: ' + (x.bank || x.insurer || x.name || kind(ACCOUNT_KINDS.concat(POLICY_KINDS, HOLDING_KINDS), x.kind)[1]); })
                .concat(['Then tick "Nominee added" in your Profile']),
            progress: (items.length - missing.length) / items.length });
    }

    /* ---------- Profile completeness (each section earns XP once) ---------- */
    function profile(s) {
        var F = s.flags || {}, items = nomineeItems(s);
        var sections = [
            { id: 'members', name: 'Family members', icon: 'family', xp: 50, done: s.members.length > 0 && s.members.every(function (m) { return num(m.age); }) },
            { id: 'budget', name: 'Monthly budget', icon: 'wallet', xp: 50, done: EXPENSE_CATS.some(function (c) { return num(s.expenses[c[0]]); }) },
            { id: 'accounts', name: 'Bank & savings', icon: 'piggy', xp: 75, done: (s.accounts || []).length > 0 },
            { id: 'policies', name: 'Insurance', icon: 'shield', xp: 75, done: (s.policies || []).length > 0 || !!F.noPolicies },
            { id: 'loans', name: 'Loans & EMIs', icon: 'receipt', xp: 75, done: (s.loans || []).length > 0 || !!F.noLoans },
            { id: 'holdings', name: 'Investments', icon: 'chart', xp: 75, done: (s.holdings || []).length > 0 || !!F.noHoldings },
            { id: 'nominees', name: 'Nominees', icon: 'check', xp: 100, done: items.length >= 3 && items.every(function (x) { return x.nominee; }) },
            { id: 'about', name: 'Money personality', icon: 'bulb', xp: 75, done: !!(s.answers && s.answers.job && s.answers.r5 && s.answers.retireAge) },
            { id: 'incomes', name: 'Other income', icon: 'coin', xp: 50, done: (s.incomes || []).length > 0 || !!F.noIncomes },
            { id: 'goals', name: 'Family goals', icon: 'target', xp: 75, done: (s.goals || []).length > 0 }
        ];
        var done = sections.filter(function (x) { return x.done; }).length;
        return { sections: sections, done: done, pct: done / sections.length };
    }

    /* ---------- Upcoming dates: premiums, EMIs, maturities ---------- */
    function addMonths(iso, k) { var d = new Date(iso + 'T12:00:00'), day = d.getDate(); d.setDate(1); d.setMonth(d.getMonth() + k); d.setDate(Math.min(day, new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); return today(d); }
    function daysBetween(a, b) { return Math.round((new Date(b + 'T12:00:00') - new Date(a + 'T12:00:00')) / 864e5); }
    function upcoming(s, within, from) {
        from = from || today(); within = within || 30;
        var out = [];
        (s.policies || []).forEach(function (p) {
            if (!p.renewal || !/^\d{4}-\d\d-\d\d$/.test(p.renewal)) return;
            var d = p.renewal, step = 12 / (num(p.freq) || 1), guard = 0;
            while (d < from && guard++ < 400) d = addMonths(d, step);
            out.push({ date: d, icon: kind(POLICY_KINDS, p.kind)[2], amount: num(p.premium), kind: 'premium',
                title: kind(POLICY_KINDS, p.kind)[1] + ' premium' + (p.insurer ? ' – ' + p.insurer : '') });
        });
        (s.loans || []).forEach(function (l) {
            var day = Math.round(num(l.dueDay)); if (!day || day > 31 || !num(l.emi)) return;
            var f = new Date(from + 'T12:00:00'), d = new Date(f.getFullYear(), f.getMonth(), Math.min(day, new Date(f.getFullYear(), f.getMonth() + 1, 0).getDate()), 12);
            if (today(d) < from) d = new Date(f.getFullYear(), f.getMonth() + 1, Math.min(day, new Date(f.getFullYear(), f.getMonth() + 2, 0).getDate()), 12);
            out.push({ date: today(d), icon: 'receipt', amount: num(l.emi), kind: 'emi', title: kind(LOAN_KINDS, l.kind)[1] + ' EMI' + (l.lender ? ' – ' + l.lender : '') });
        });
        (s.accounts || []).forEach(function (a) {
            if (a.maturity && a.maturity >= from) out.push({ date: a.maturity, icon: 'coin', amount: num(a.balance), kind: 'maturity', title: kind(ACCOUNT_KINDS, a.kind)[1] + ' matures' + (a.bank ? ' – ' + a.bank : '') });
        });
        return out.map(function (e) { e.days = daysBetween(from, e.date); return e; })
            .filter(function (e) { return e.days >= 0 && e.days <= within; })
            .sort(function (a, b) { return a.days - b.days; });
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
        ['level-5', 'Investor rank', 'Reached level 5', 'star', function (s) { return level(xpTotal(s)).n >= 5; }],
        ['open-book', 'Open book', 'Completed every section of your profile', 'trophy', function (s) { return profile(s).pct === 1; }],
        ['nominee-ninja', 'Family safeguard', 'Nominees on every account and policy', 'family', function (s) { var i = nomineeItems(s); return i.length >= 3 && i.every(function (x) { return x.nominee; }); }],
        ['debt-free', 'Costly-debt free', 'No credit card or personal loan debt', 'gift', function (s) { return profile(s).sections.slice(0, 6).every(function (x) { return x.done; }) && totals(s).costlyDebt === 0; }],
        ['policy-pro', 'Policy pro', 'Every policy has its renewal date', 'shield', function (s) { var P = s.policies || []; return P.length >= 2 && P.every(function (p) { return p.renewal; }); }],
        ['diversified', 'Diversified', 'Investments in 4 or more asset types', 'chart', function (s) { var k = {}; (s.holdings || []).forEach(function (h) { k[kind(HOLDING_KINDS, h.kind)[2]] = 1; }); return Object.keys(k).length >= 4; }]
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
        INCOME_KINDS: INCOME_KINDS, GOAL_KINDS: GOAL_KINDS, selfAge: selfAge, lerp: lerp, clamp: clamp,
        ACCOUNT_KINDS: ACCOUNT_KINDS, POLICY_KINDS: POLICY_KINDS, LOAN_KINDS: LOAN_KINDS, HOLDING_KINDS: HOLDING_KINDS, FREQS: FREQS,
        kind: kind, covers: covers, isCostly: isCostly, profile: profile, upcoming: upcoming, addMonths: addMonths, memberLabel: memberLabel,
        BADGES: BADGES, TIPS: TIPS, LEVELS: LEVELS,
        today: today, addDays: addDays, num: num, uid: uid, blank: blank, load: load, save: save,
        totals: totals, score: score, plan: plan, xpTotal: xpTotal, level: level, award: award, revoke: revoke,
        checkedCount: checkedCount, streak: streak, bestStreak: bestStreak, spentOn: spentOn, spentMonth: spentMonth,
        dailyBudget: dailyBudget, evaluateBadges: evaluateBadges, tipOfDay: tipOfDay
    };
    if (typeof module !== 'undefined') module.exports = root.HubCore;
})(typeof window !== 'undefined' ? window : globalThis);
