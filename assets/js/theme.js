/*! Nivesguru UI v3: theme toggle, calculator search, language switch, slider fill. No dependencies. */
(function () {
    'use strict';
    var doc = document, root = doc.documentElement;

    /* ---------- Theme ---------- */
    function store(k, v) { try { v === undefined ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch (e) { } }
    function read(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
    var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
    function applyTheme(t) {
        root.setAttribute('data-bs-theme', t);
        var metas = doc.querySelectorAll('meta[name="theme-color"]');
        for (var i = 0; i < metas.length; i++) if (!metas[i].media) metas[i].content = t === 'dark' ? '#0a0f1e' : '#ffffff';
        var b = doc.getElementById('ngTheme');
        if (b) b.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
    }
    if (mq && mq.addEventListener) mq.addEventListener('change', function (e) { if (!read('ng-theme')) applyTheme(e.matches ? 'dark' : 'light'); });

    /* ---------- Calculator index for search ---------- */
    var CALCS = [
        ['Bank FD Calculator (SBI, HDFC, ICICI, Axis & more)', 'bank-fd-calculator', 'Bank', 'fd fixed deposit bank sbi hdfc icici axis kotak pnb punjab national bank of baroda bob bank of india boi canara union ubi idbi'],
        ['Bank RD Calculator (SBI, HDFC, ICICI, Axis & more)', 'bank-rd-calculator', 'Bank', 'rd recurring deposit bank sbi hdfc icici axis kotak pnb punjab national bank of baroda bob bank of india boi canara union ubi idbi'],
        ['Savings Account Interest Calculator (11 banks)', 'bank-savings-interest-calculator', 'Bank', 'savings account sb interest bank sbi hdfc icici axis kotak pnb punjab national bank of baroda bob bank of india boi canara union ubi idbi'],
        ['Family Money Hub – health score & daily plan', 'money-hub', 'Plan', 'family budget savings health score habits streak goals expense tracker plan'],
        ['Income Tax Calculator FY 2026-27', 'income-tax-calculator', 'Tax', 'itr new old regime slab salary'],
        ['80C Tax-Saving Planner', '80c-tax-saving-calculator', 'Tax', '80c 80d nps elss tax saving investment deduction'],
        ['NPS vs PPF vs EPF Calculator', 'nps-vs-ppf-vs-epf-calculator', 'Retirement', 'nps ppf epf vpf compare which is better pension'],
        ['Car Loan EMI Calculator', 'car-loan-emi-calculator', 'Loans', 'car loan emi auto vehicle'],
        ['Personal Loan EMI Calculator', 'personal-loan-emi-calculator', 'Loans', 'personal loan emi processing fee'],
        ['DA Calculator (63%) & 8th Pay Commission', 'da-calculator', 'Salary', 'da dearness allowance arrears 8th pay commission fitment 7th cpc'],
        ['Leave Encashment Calculator', 'leave-encashment-calculator', 'Salary', 'leave encashment 10(10aa) exemption 25 lakh'],
        ['All Tax Calculators', 'tax-calculators', 'Category', 'tax calculators'],
        ['All Loan & EMI Calculators', 'loan-emi-calculators', 'Category', 'loan emi calculators'],
        ['All Bank FD, RD & Savings Calculators', 'bank-deposit-calculators', 'Category', 'bank deposit calculators'],
        ['All Post Office & Small Savings Calculators', 'post-office-scheme-calculators', 'Category', 'post office scheme calculators'],
        ['All Retirement & Pension Calculators', 'retirement-pension-calculators', 'Category', 'retirement pension calculators'],
        ['All Salary & Allowance Calculators', 'salary-calculators', 'Category', 'salary calculators'],
        ['All SIP & Mutual Fund Calculators', 'sip-mutual-fund-calculators', 'Category', 'sip mutual fund calculators'],
        ['कार लोन EMI (हिंदी)', 'hi/car-loan-emi-calculator', 'Loans', 'car hindi'],
        ['पर्सनल लोन EMI (हिंदी)', 'hi/personal-loan-emi-calculator', 'Loans', 'personal hindi'],
        ['DA कैलकुलेटर (हिंदी)', 'hi/da-calculator', 'Salary', 'da hindi'],
        ['लीव एनकैशमेंट (हिंदी)', 'hi/leave-encashment-calculator', 'Salary', 'leave hindi'],
        ['কার লোন EMI (বাংলা)', 'bn/car-loan-emi-calculator', 'Loans', 'car bengali bangla'],
        ['পার্সোনাল লোন EMI (বাংলা)', 'bn/personal-loan-emi-calculator', 'Loans', 'personal bengali bangla'],
        ['DA ক্যালকুলেটর (বাংলা)', 'bn/da-calculator', 'Salary', 'da bengali bangla'],
        ['লিভ এনক্যাশমেন্ট (বাংলা)', 'bn/leave-encashment-calculator', 'Salary', 'leave bengali bangla'],
        ['NPS बनाम PPF बनाम EPF (हिंदी)', 'hi/nps-vs-ppf-vs-epf-calculator', 'Retirement', 'nps ppf epf hindi'],
        ['NPS বনাম PPF বনাম EPF (বাংলা)', 'bn/nps-vs-ppf-vs-epf-calculator', 'Retirement', 'nps ppf epf bengali bangla'],
        ['আয়কর ক্যালকুলেটর (বাংলা)', 'bn/income-tax-calculator', 'Tax', 'income tax bengali bangla aykar'],
        ['Old vs New Tax Regime Calculator', 'old-vs-new-tax-regime-calculator', 'Tax', 'old new regime break even which is better deduction compare'],
        ['Rent Receipt Generator', 'rent-receipt-generator', 'Tax', 'rent receipt hra proof pdf landlord pan template'],
        ['Advance Tax Calculator', 'advance-tax-calculator', 'Tax', 'advance tax due date 15 march 234b 234c interest instalment freelancer'],
        ['पुरानी बनाम नई कर व्यवस्था (हिंदी)', 'hi/old-vs-new-tax-regime-calculator', 'Tax', 'old new hindi'],
        ['किराया रसीद जनरेटर (हिंदी)', 'hi/rent-receipt-generator', 'Tax', 'rent receipt hindi'],
        ['एडवांस टैक्स कैलकुलेटर (हिंदी)', 'hi/advance-tax-calculator', 'Tax', 'advance tax hindi'],
        ['পুরনো বনাম নতুন কর ব্যবস্থা (বাংলা)', 'bn/old-vs-new-tax-regime-calculator', 'Tax', 'old new bengali bangla'],
        ['ভাড়ার রসিদ জেনারেটর (বাংলা)', 'bn/rent-receipt-generator', 'Tax', 'rent receipt bengali bangla'],
        ['অ্যাডভান্স ট্যাক্স ক্যালকুলেটর (বাংলা)', 'bn/advance-tax-calculator', 'Tax', 'advance tax bengali bangla'],
        ['इनकम टैक्स कैलकुलेटर (हिंदी)', 'hi/income-tax-calculator', 'Tax', 'income tax hindi aaykar'],
        ['80C टैक्स बचत प्लानर (हिंदी)', 'hi/80c-tax-saving-calculator', 'Tax', '80c hindi tax saving'],
        ['80C কর সাশ্রয় প্ল্যানার (বাংলা)', 'bn/80c-tax-saving-calculator', 'Tax', '80c bengali bangla tax saving'],
        ['XIRR कैलकुलेटर (हिंदी)', 'hi/xirr-calculator', 'Mutual funds', 'xirr hindi sip return'],
        ['XIRR ক্যালকুলেটর (বাংলা)', 'bn/xirr-calculator', 'Mutual funds', 'xirr bengali bangla sip return'],
        ['In-Hand Salary Calculator', 'salary-calculator', 'Salary', 'ctc take home net pay'],
        ['GST Calculator', 'gst-calculator', 'Tax', 'gst 2.0 cgst sgst igst'],
        ['HRA Calculator', 'hra-calculator', 'Salary', 'house rent allowance exemption'],
        ['EPF Calculator', 'epf-calculator', 'Retirement', 'pf provident fund'],
        ['Gratuity Calculator', 'gratuity-calculator', 'Salary', 'labour code'],
        ['TDS Calculator', 'tds-calculator', 'Tax', 'tax deducted source'],
        ['Capital Gain Tax Calculator', 'capital-gain-tax-calculator', 'Tax', 'ltcg stcg shares property'],
        ['Service Tax Calculator', 'service-tax-calculator', 'Tax', ''],
        ['VAT Calculator', 'vat-calculator', 'Tax', ''],
        ['SIP Calculator', 'systematic-investment-plan-sip-return-calculator', 'Mutual funds', 'sip return mutual fund'],
        ['Step-Up SIP Calculator', 'step-up-sip-calculator', 'Mutual funds', 'top up sip'],
        ['Lumpsum Calculator', 'lumpsum-calculator-online', 'Mutual funds', 'one time investment'],
        ['SWP Calculator', 'swp-calculator-online', 'Mutual funds', 'withdrawal plan'],
        ['CAGR Calculator', 'cagr-calculator', 'Returns', 'growth rate'],
        ['Compound Interest Calculator', 'compound-interest-calculator', 'Returns', 'interest'],
        ['Simple Interest Calculator', 'simple-interest-calculator', 'Returns', 'interest'],
        ['Inflation Calculator', 'inflation-calculator-india', 'Returns', 'future value'],
        ['EMI Calculator', 'emi-calculator-online', 'Loans', 'home loan car loan personal loan'],
        ['Home Loan EMI Calculator with Prepayment', 'home-loan-emi-calculator', 'Loans', 'housing loan prepay part payment foreclosure'],
        ['Retirement Calculator', 'retirement-calculator', 'Retirement', 'corpus pension fire early retirement'],
        ['XIRR Calculator', 'xirr-calculator', 'Mutual funds', 'sip return irr annualised'],
        ['Post Office RD Calculator', 'post-office-rd-calculator', 'Post office', 'recurring deposit india post'],
        ['PPF Calculator', 'ppf-calculator', 'Government schemes', 'public provident fund'],
        ['Sukanya Samriddhi (SSY) Calculator', 'sukanya-samriddhi-yojana-ssy-calculator', 'Government schemes', 'girl child'],
        ['NPS Calculator', 'national-pension-system-nps-calculator', 'Retirement', 'national pension system'],
        ['APY Calculator', 'apy-calculator', 'Retirement', 'atal pension yojana'],
        ['SCSS Calculator', 'senior-citizens-savings-scheme-scss-calculator', 'Post office', 'senior citizen'],
        ['SCSS Interest Rate Calculator', 'scss-interest-rate-calculator', 'Post office', 'senior citizen'],
        ['Post Office MIS Calculator', 'post-office-monthly-income-scheme-mis-calculator', 'Post office', 'monthly income scheme'],
        ['Post Office TD Calculator', 'post-office-time-deposit-td-calculator', 'Post office', 'time deposit'],
        ['MSSC Calculator', 'mahila-samman-savings-certificate-mssc-calculator', 'Post office', 'mahila samman'],
        ['KVP Calculator', 'kvp-calculator', 'Government schemes', 'kisan vikas patra'],
        ['NSC Calculator', 'national-savings-certificate-nsc-calculator', 'Government schemes', 'national savings certificate'],
        ['SGB Calculator', 'sgb-calculator', 'Government schemes', 'sovereign gold bond'],
        ['SGB Redemption Calculator', 'sgb-redemption-calculator', 'Investment', 'sgb sovereign gold bond redemption premature rbi price tax'],
        ['Festival Wishes & Cards', 'wishes', 'Wishes', 'festival wishes cards greetings calendar'],
        ['Christmas Wishes', 'christmas-wishes', 'Wishes', 'christmas wishes xmas merry bada din 25 december messages status card'],
        ['New Year Wishes', 'new-year-wishes', 'Wishes', 'new year wishes happy naya saal 1 january resolution messages status card'],
        ['Lohri Wishes', 'lohri-wishes', 'Wishes', 'lohri wishes punjabi messages status card'],
        ['Makar Sankranti Wishes', 'makar-sankranti-wishes', 'Wishes', 'makar sankranti wishes pongal uttarayan poush til gud messages status card'],
        ['Pongal Wishes', 'pongal-wishes', 'Wishes', 'pongal wishes thai bhogi mattu tamil harvest messages status card'],
        ['Netaji Jayanti and Parakram Diwas Wishes', 'netaji-jayanti-wishes', 'Wishes', 'netaji jayanti and parakram diwas wishes subhas chandra bose 23 january messages status card'],
        ['National Girl Child Day Wishes', 'national-girl-child-day-wishes', 'Wishes', 'national girl child day wishes beti 24 january messages status card'],
        ['Republic Day Wishes', 'republic-day-wishes', 'Wishes', 'republic day wishes 26 january gantantra diwas messages status card'],
        ['Saraswati Puja and Vasant Panchami Wishes', 'saraswati-puja-wishes', 'Wishes', 'saraswati puja and vasant panchami wishes basant messages status card'],
        ['Valentine\'s Day Wishes', 'valentines-day-wishes', 'Wishes', 'valentines day wishes valentine 14 february love propose messages status card'],
        ['Maha Shivratri Wishes', 'maha-shivratri-wishes', 'Wishes', 'maha shivratri wishes mahashivratri bholenath messages status card'],
        ['Women\'s Day Wishes', 'womens-day-wishes', 'Wishes', 'womens day wishes women mahila diwas 8 march messages status card'],
        ['Eid ul-Fitr Wishes: Eid Mubarak', 'eid-ul-fitr-wishes', 'Wishes', 'eid ul-fitr wishes: mubarak ramzan ramadan ul fitr wishes messages status card'],
        ['Holi Wishes', 'holi-wishes', 'Wishes', 'holi wishes dol jatra purnima rang messages status card'],
        ['Easter Wishes', 'easter-wishes', 'Wishes', 'easter wishes happy sunday good friday messages status card'],
        ['New Financial Year Wishes', 'new-financial-year-wishes', 'Wishes', 'new financial year wishes fy 1 april business messages status card'],
        ['Chaitra Navratri, Gudi Padwa and Ugadi Wishes', 'chaitra-navratri-wishes', 'Wishes', 'chaitra navratri, gudi padwa and ugadi wishes hindu new year navratri messages status card'],
        ['Baisakhi Wishes', 'baisakhi-wishes', 'Wishes', 'baisakhi wishes vaisakhi messages status card'],
        ['Ambedkar Jayanti Wishes and Messages', 'ambedkar-jayanti-wishes', 'Wishes', 'ambedkar jayanti wishes and messages babasaheb 14 april status card'],
        ['Bohag Bihu Wishes', 'bohag-bihu-wishes', 'Wishes', 'bohag bihu wishes rongali assamese new year xubhessa messages status card'],
        ['Poila Baisakh Wishes: Shubho Noboborsho', 'poila-baisakh-wishes', 'Wishes', 'poila baisakh wishes: shubho noboborsho pohela boishakh bengali new year wishes messages status card'],
        ['Ram Navami Wishes', 'ram-navami-wishes', 'Wishes', 'ram navami wishes shri messages status card'],
        ['Akshaya Tritiya Wishes', 'akshaya-tritiya-wishes', 'Wishes', 'akshaya tritiya wishes akha teej gold messages status card'],
        ['Mother\'s Day Wishes', 'mothers-day-wishes', 'Wishes', 'mothers day wishes mother maa messages status card'],
        ['Rabindra Jayanti Wishes', 'rabindra-jayanti-wishes', 'Wishes', 'rabindra jayanti wishes tagore pochise boishakh rabindranath messages status card'],
        ['Bakrid (Eid al-Adha) Wishes', 'bakrid-wishes', 'Wishes', 'bakrid (eid al-adha) wishes eid al adha bakri mubarak messages status card'],
        ['Buddha Purnima Wishes', 'buddha-purnima-wishes', 'Wishes', 'buddha purnima wishes jayanti vesak day messages status card'],
        ['Jamai Shashthi Wishes', 'jamai-shashthi-wishes', 'Wishes', 'jamai shashthi wishes sasthi shashti babu son in law messages status card'],
        ['Father\'s Day Wishes', 'fathers-day-wishes', 'Wishes', 'fathers day wishes father papa messages status card'],
        ['International Yoga Day Wishes', 'yoga-day-wishes', 'Wishes', 'international yoga day wishes 21 june messages status card'],
        ['Guru Purnima Wishes', 'guru-purnima-wishes', 'Wishes', 'guru purnima wishes teacher messages status card'],
        ['Friendship Day Wishes', 'friendship-day-wishes', 'Wishes', 'friendship day wishes dosti messages status card'],
        ['Independence Day Wishes', 'independence-day-wishes', 'Wishes', 'independence day wishes 15 august swatantrata diwas messages status card'],
        ['Raksha Bandhan Wishes', 'raksha-bandhan-wishes', 'Wishes', 'raksha bandhan wishes rakhi brother sister messages status card'],
        ['Janmashtami Wishes', 'janmashtami-wishes', 'Wishes', 'janmashtami wishes krishna messages status card'],
        ['Ganesh Chaturthi Wishes', 'ganesh-chaturthi-wishes', 'Wishes', 'ganesh chaturthi wishes ganpati vinayak messages status card'],
        ['Teachers\' Day Wishes', 'teachers-day-wishes', 'Wishes', 'teachers day wishes shikshak diwas 5 september messages status card'],
        ['Onam Wishes: Happy Onam', 'onam-wishes', 'Wishes', 'onam wishes: happy thiruvonam onashamsakal kerala sadya wishes messages status card'],
        ['Mahalaya Wishes', 'mahalaya-wishes', 'Wishes', 'mahalaya wishes devi paksha messages status card'],
        ['Navratri Wishes', 'navratri-wishes', 'Wishes', 'navratri wishes garba dandiya durga messages status card'],
        ['Gandhi Jayanti Wishes and Messages', 'gandhi-jayanti-wishes', 'Wishes', 'gandhi jayanti wishes and messages bapu 2 october status card'],
        ['Durga Puja Wishes', 'durga-puja-wishes', 'Wishes', 'durga puja wishes pujo sharodiya messages status card'],
        ['Happy Dussehra Wishes', 'dussehra-wishes', 'Wishes', 'happy dussehra wishes dasara vijayadashami bijoya messages status card'],
        ['Kojagari Lakshmi Puja Wishes', 'lakshmi-puja-wishes', 'Wishes', 'kojagari lakshmi puja wishes lokkhi laxmi bengali messages status card'],
        ['Karva Chauth Wishes', 'karva-chauth-wishes', 'Wishes', 'karva chauth wishes karwa messages status card'],
        ['Dhanteras Wishes and What to Buy', 'dhanteras-wishes', 'Wishes', 'dhanteras wishes and what to buy dhantrayodashi gold messages status card'],
        ['Diwali Wishes', 'diwali-wishes', 'Wishes', 'diwali wishes deepavali kali puja messages status card'],
        ['World Savings Day Wishes and Messages', 'world-savings-day-wishes', 'Wishes', 'world savings day wishes and messages thrift status card'],
        ['Bhai Dooj Wishes for Brother and Sister', 'bhai-dooj-wishes', 'Wishes', 'bhai dooj wishes for brother and sister phonta bhaiya messages status card'],
        ['Chhath Puja Wishes', 'chhath-puja-wishes', 'Wishes', 'chhath puja wishes messages status card'],
        ['Children\'s Day Wishes', 'childrens-day-wishes', 'Wishes', 'childrens day wishes children bal diwas 14 november messages status card'],
        ['Guru Nanak Jayanti Wishes: Happy Gurpurab', 'guru-nanak-jayanti-wishes', 'Wishes', 'guru nanak jayanti wishes: happy gurpurab prakash parv dev wishes messages status card'],
        ['Birthday Wishes', 'birthday-wishes', 'Wishes', 'birthday wishes happy bday janmdin mubarak shubho jonmodin hbd messages status card'],
        ['Anniversary Wishes', 'anniversary-wishes', 'Wishes', 'anniversary wishes happy wedding marriage salgirah bibaho barshiki work messages status card'],
        ['PMJJBY Calculator', 'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator', 'Insurance', 'jeevan jyoti bima'],
        ['PMSBY Calculator', 'pradhan-mantri-suraksha-bima-yojana-pmsby-calculator', 'Insurance', 'suraksha bima'],
        ['FD Calculator', 'fixed-deposit-fd-calculator', 'Bank deposits', 'fixed deposit'],
        ['RD Calculator', 'rd-calculator', 'Bank deposits', 'recurring deposit'],
        ['Savings Account Interest Calculator', 'sb-calculator', 'Bank deposits', 'sb savings'],
        ['SBI FD Calculator', 'sbi-fd-calculator', 'Bank deposits', 'state bank'],
        ['SBI RD Calculator', 'sbi-rd-calculator', 'Bank deposits', 'state bank'],
        ['SBI Savings Calculator', 'sbi-sb-calculator', 'Bank deposits', 'state bank'],
        ['PNB FD Calculator', 'pnb-fd-calculator', 'Bank deposits', 'punjab national bank'],
        ['PNB RD Calculator', 'pnb-rd-calculator', 'Bank deposits', 'punjab national bank'],
        ['PNB Savings Calculator', 'pnb-sb-calculator', 'Bank deposits', 'punjab national bank'],
        ['BOB FD Calculator', 'bob-fd-calculator', 'Bank deposits', 'bank of baroda'],
        ['BOB RD Calculator', 'bob-rd-calculator', 'Bank deposits', 'bank of baroda'],
        ['BOB Savings Calculator', 'bob-sb-calculator', 'Bank deposits', 'bank of baroda'],
        ['BOI FD Calculator', 'boi-fd-calculator', 'Bank deposits', 'bank of india'],
        ['BOI RD Calculator', 'boi-rd-calculator', 'Bank deposits', 'bank of india'],
        ['BOI Savings Calculator', 'boi-sb-calculator', 'Bank deposits', 'bank of india'],
        ['UBI FD Calculator', 'ubi-fd-calculator', 'Bank deposits', 'union bank of india'],
        ['UBI RD Calculator', 'ubi-rd-calculator', 'Bank deposits', 'union bank of india'],
        ['UBI Savings Calculator', 'ubi-sb-calculator', 'Bank deposits', 'union bank of india'],
        ['Bank Balance Check', 'bank-balance-check', 'Tools', 'missed call balance enquiry']
    ];

    var ICON_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';

    function score(item, q) {
        if (!q) return 1;
        var hay = (item[0] + ' ' + item[2] + ' ' + item[3]).toLowerCase(), s = 0, words = q.toLowerCase().split(/\s+/);
        for (var i = 0; i < words.length; i++) {
            var w = words[i]; if (!w) continue;
            var idx = hay.indexOf(w);
            if (idx < 0) return 0;
            s += item[0].toLowerCase().indexOf(w) === 0 ? 10 : (idx < item[0].length ? 5 : 1);
        }
        return s;
    }

    var pal, input, list, active = 0, results = [], lastFocus;
    function buildPalette() {
        pal = doc.createElement('div');
        pal.className = 'ng-cmdk';
        pal.setAttribute('role', 'dialog');
        pal.setAttribute('aria-modal', 'true');
        pal.setAttribute('aria-label', 'Search calculators');
        pal.innerHTML = '<div class="ng-cmdk-box"><div class="ng-cmdk-head">' + ICON_SEARCH +
            '<input type="search" placeholder="Search 50+ calculators… e.g. tax, PPF, EMI" aria-label="Search calculators" autocomplete="off" role="combobox" aria-expanded="true" aria-controls="ngCmdkList">' +
            '<button type="button" class="ng-icon-btn" data-close aria-label="Close search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div>' +
            '<ul class="ng-cmdk-list" id="ngCmdkList" role="listbox"></ul>' +
            '<div class="ng-cmdk-foot"><span>↑↓ to move</span><span>Enter to open</span><span>Esc to close</span></div></div>';
        doc.body.appendChild(pal);
        input = pal.querySelector('input');
        list = pal.querySelector('ul');
        input.addEventListener('input', render);
        pal.addEventListener('click', function (e) { if (e.target === pal || e.target.closest('[data-close]')) closePalette(); });
        pal.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') { e.preventDefault(); closePalette(); }
            else if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }
            else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
            else if (e.key === 'Enter' && results[active]) { e.preventDefault(); location.href = href(results[active][1]); }
            else if (e.key === 'Tab') { e.preventDefault(); input.focus(); }
        });
    }
    function href(slug) { return '/' + slug; }
    function render() {
        var q = input.value.trim();
        results = CALCS.map(function (c) { return [c, score(c, q)]; })
            .filter(function (x) { return x[1] > 0; })
            .sort(function (a, b) { return b[1] - a[1]; })
            .map(function (x) { return x[0]; }).slice(0, q ? 12 : 10);
        active = 0;
        list.innerHTML = results.length ? results.map(function (c, i) {
            return '<li role="presentation"><a role="option" id="ngOpt' + i + '" href="' + href(c[1]) + '"' + (i === 0 ? ' aria-selected="true"' : '') +
                '><span>' + c[0] + '</span><small>' + c[2] + '</small></a></li>';
        }).join('') : '<li class="ng-cmdk-empty">No calculator found. Try “tax”, “FD” or “pension”.</li>';
        input.setAttribute('aria-activedescendant', results.length ? 'ngOpt0' : '');
    }
    function move(d) {
        if (!results.length) return;
        var opts = list.querySelectorAll('a');
        opts[active].removeAttribute('aria-selected');
        active = (active + d + results.length) % results.length;
        opts[active].setAttribute('aria-selected', 'true');
        opts[active].scrollIntoView({ block: 'nearest' });
        input.setAttribute('aria-activedescendant', 'ngOpt' + active);
    }
    function openPalette(q) {
        if (!pal) buildPalette();
        lastFocus = doc.activeElement;
        input.value = q || '';
        render();
        pal.classList.add('open');
        doc.body.style.overflow = 'hidden';
        input.focus();
        try { input.setSelectionRange(input.value.length, input.value.length); } catch (e) { }
    }
    function closePalette() {
        pal.classList.remove('open');
        doc.body.style.overflow = '';
        if (lastFocus && lastFocus.focus && lastFocus.id !== 'ngHeroSearch') lastFocus.focus();
    }

    /* ---------- Language switch (uses the page's hreflang links) ---------- */
    function buildLang() {
        var holder = doc.getElementById('ngLang');
        if (!holder) return;
        var alts = doc.querySelectorAll('link[rel="alternate"][hreflang]'), map = {}, names = { en: 'English', hi: 'हिंदी', bn: 'বাংলা' };
        for (var i = 0; i < alts.length; i++) {
            var l = alts[i].getAttribute('hreflang').slice(0, 2);
            if (names[l] && !map[l]) map[l] = alts[i].href;
        }
        // Pages with no translations of their own (the 404 page) offer the three homepages
        if (!alts.length && holder.hasAttribute('data-ng-home-langs')) map = { en: '/', hi: '/hi/', bn: '/bn/' };
        var langs = ['en', 'hi', 'bn'].filter(function (l) { return map[l]; });
        if (langs.length < 2) return;
        var cur = (root.getAttribute('lang') || 'en').slice(0, 2);
        var sel = doc.createElement('select');
        sel.className = 'form-select ng-lang';
        sel.setAttribute('aria-label', 'Language');
        sel.innerHTML = langs.map(function (l) { return '<option value="' + map[l] + '"' + (l === cur ? ' selected' : '') + '>' + names[l] + '</option>'; }).join('');
        sel.addEventListener('change', function () { location.href = sel.value; });
        // Phones: a compact pill showing the current language; the native picker opens on tap
        var shortNames = { en: 'EN', hi: 'हिं', bn: 'বাং' }, pill = doc.createElement('span');
        pill.className = 'ng-lang-pill';
        pill.setAttribute('aria-hidden', 'true');
        pill.innerHTML = '<svg viewBox="0 0 16 16" fill="currentColor"><path d="M4.545 6.714 4.11 8H3l1.862-5h1.284L8 8H6.833l-.435-1.286zm1.634-.736L5.5 3.956h-.049l-.679 2.022z"/><path d="M0 2a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v3h3a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-3H2a2 2 0 0 1-2-2zm2-1a1 1 0 0 0-1 1v7a1 1 0 0 0 1 1h7a1 1 0 0 0 1-1V2a1 1 0 0 0-1-1zm7.138 9.995q.289.451.63.846c-.748.575-1.673 1.001-2.768 1.292.178.217.451.635.555.867 1.125-.359 2.08-.844 2.886-1.494.777.665 1.739 1.165 2.93 1.472.133-.254.414-.673.629-.89-1.125-.253-2.057-.694-2.82-1.284.681-.747 1.222-1.651 1.621-2.757H14V8h-3v1.047h.765c-.318.844-.74 1.546-1.272 2.13a6 6 0 0 1-.415-.492 2 2 0 0 1-.94.31"/></svg>' + (shortNames[cur] || 'EN');
        holder.appendChild(pill);
        holder.appendChild(sel);
        holder.classList.remove('d-none', 'd-sm-inline-flex');
        holder.classList.add('ng-lang-wrap');
    }

    /* ---------- Range slider fill ---------- */
    function fill(el) {
        var min = parseFloat(el.min) || 0, max = parseFloat(el.max) || 100, v = parseFloat(el.value) || 0;
        el.style.setProperty('--ng-fill', (max > min ? (v - min) / (max - min) * 100 : 0) + '%');
    }

    /* ---------- Accessibility repairs for legacy markup ---------- */
    function a11y() {
        // Sliders whose visible label is not wired to them: borrow the nearest preceding .form-label text
        var r = doc.querySelectorAll('input[type="range"], input.form-control, select.form-select');
        for (var i = 0; i < r.length; i++) {
            var el = r[i];
            if (el.labels && el.labels.length || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.closest('.ng-nav')) continue;
            var box = el.closest('.mb-3, .mb-4, .col, .form-group, div'), lab = box && box.querySelector('.form-label, label');
            var txt = lab && lab.textContent.replace(/\s+/g, ' ').trim();
            if (txt) el.setAttribute('aria-label', txt);
        }
        // Scrollable tables must be reachable by keyboard
        var t = doc.querySelectorAll('.table-responsive'), seen = {};
        for (var j = 0; j < t.length; j++) {
            if (t[j].hasAttribute('tabindex')) continue;
            t[j].setAttribute('tabindex', '0'); t[j].setAttribute('role', 'region');
            var cap = t[j].querySelector('caption, th');
            var nm = cap ? cap.textContent.trim().slice(0, 60) : 'Table', base = nm, k = 2;
            while (seen[nm]) nm = base + ' (' + (k++) + ')';
            seen[nm] = 1; t[j].setAttribute('aria-label', nm);
        }
    }
    /* ---------- Gentle reveal of content cards as they scroll in ---------- */
    function reveal() {
        if (!('IntersectionObserver' in window) || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
        var els = doc.querySelectorAll('main section .card, section.container .card, .ng-content h2');
        var io = new IntersectionObserver(function (en) {
            en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('ng-in'); io.unobserve(e.target); } });
        }, { rootMargin: '0px 0px -6% 0px' });
        var vh = window.innerHeight;
        for (var i = 0; i < els.length; i++) {
            if (els[i].getBoundingClientRect().top < vh) continue;   // already on screen: never animate, never shift
            els[i].classList.add('ng-reveal'); io.observe(els[i]);
        }
    }

    /* ---------- Install the app (PWA) ----------
     * Chrome/Edge/Samsung: catch beforeinstallprompt and offer our own button + card.
     * iPhone/iPad Safari, Firefox and in-app browsers (no prompt API): the card shows short steps instead.
     * Shown once the visitor has engaged (2nd page or 25 s), never when already installed,
     * and not again for 21 days after "Not now". */
    var NGI = {
        en: { t: 'Install the Nivesguru app', d: 'Free · works offline · opens from your home screen, no app store needed.', go: 'Install', no: 'Not now', btn: 'Install app', how: 'How to install',
              ios: 'Tap the <b>Share</b> button <span aria-hidden="true">⎋</span> at the bottom of Safari, then <b>Add to Home Screen</b>.',
              inapp: 'You are inside another app\'s browser. Tap <b>⋮</b> or <b>…</b> and choose <b>Open in Chrome</b> (or your browser), then install from there.',
              other: 'Open your browser menu <b>⋮</b> and choose <b>Install app</b> or <b>Add to Home screen</b>.', done: 'Installed. Find Nivesguru on your home screen.' },
        hi: { t: 'Nivesguru ऐप इंस्टॉल करें', d: 'मुफ़्त · ऑफ़लाइन भी चलता है · होम स्क्रीन से खुलता है, ऐप स्टोर की ज़रूरत नहीं।', go: 'इंस्टॉल करें', no: 'अभी नहीं', btn: 'ऐप इंस्टॉल करें', how: 'कैसे इंस्टॉल करें',
              ios: 'Safari में नीचे <b>Share</b> बटन <span aria-hidden="true">⎋</span> दबाएँ, फिर <b>Add to Home Screen</b> चुनें।',
              inapp: 'आप किसी दूसरे ऐप के ब्राउज़र में हैं। <b>⋮</b> या <b>…</b> दबाकर <b>Open in Chrome</b> चुनें, फिर वहाँ से इंस्टॉल करें।',
              other: 'ब्राउज़र मेन्यू <b>⋮</b> खोलें और <b>Install app</b> या <b>Add to Home screen</b> चुनें।', done: 'इंस्टॉल हो गया। Nivesguru आपकी होम स्क्रीन पर है।' },
        bn: { t: 'Nivesguru অ্যাপ ইনস্টল করুন', d: 'বিনামূল্যে · অফলাইনেও চলে · হোম স্ক্রিন থেকে খোলে, অ্যাপ স্টোর লাগে না।', go: 'ইনস্টল করুন', no: 'এখন নয়', btn: 'অ্যাপ ইনস্টল', how: 'কীভাবে ইনস্টল করবেন',
              ios: 'Safari-র নিচে <b>Share</b> বোতাম <span aria-hidden="true">⎋</span> টিপুন, তারপর <b>Add to Home Screen</b> বেছে নিন।',
              inapp: 'আপনি অন্য একটি অ্যাপের ব্রাউজারে আছেন। <b>⋮</b> বা <b>…</b> টিপে <b>Open in Chrome</b> বেছে নিন, তারপর সেখান থেকে ইনস্টল করুন।',
              other: 'ব্রাউজারের মেনু <b>⋮</b> খুলে <b>Install app</b> বা <b>Add to Home screen</b> বেছে নিন।', done: 'ইনস্টল হয়ে গেছে। Nivesguru আপনার হোম স্ক্রিনে আছে।' }
    };
    function track(name, extra) { try { if (window.gtag) gtag('event', name, extra || {}); } catch (e) { } }
    function installApp() {
        var L = NGI[(root.getAttribute('lang') || 'en').slice(0, 2)] || NGI.en;
        var ua = navigator.userAgent || '';
        var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
        if (standalone) { if (!read('ng-pwa-installed')) { store('ng-pwa-installed', '1'); track('pwa_launch_installed'); } return; }
        var ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
        var inapp = /FBAN|FBAV|Instagram|Line\/|GSA\/|; wv\)|WhatsApp|Snapchat|LinkedInApp|Twitter/i.test(ua);
        var mobile = /Android|iPhone|iPad|iPod|Mobile/i.test(ua) || (navigator.maxTouchPoints > 1 && innerWidth < 900);
        var deferred = null, card = null, btn = null;

        var views = (+read('ng-pwa-views') || 0) + 1; store('ng-pwa-views', String(views));
        var snooze = +read('ng-pwa-snooze') || 0, snoozed = Date.now() < snooze;

        function makeBtn() {
            if (btn) return;
            var host = doc.querySelector('.ng-actions');
            if (!host) return;
            btn = doc.createElement('button');
            btn.type = 'button'; btn.className = 'ng-icon-btn ng-install-btn';
            btn.setAttribute('aria-label', L.btn); btn.title = L.btn;
            btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg><span class="ng-install-label">' + L.btn + '</span>';
            btn.addEventListener('click', function () { track('pwa_install_click', { place: 'navbar' }); deferred ? prompt() : showCard(true); });
            host.insertBefore(btn, host.firstChild);
        }
        function prompt() {
            if (!deferred) return;
            var ev = deferred; deferred = null;
            ev.prompt();
            ev.userChoice.then(function (r) {
                track('pwa_prompt_result', { outcome: r && r.outcome });
                if (r && r.outcome === 'accepted') hideCard(); else store('ng-pwa-snooze', String(Date.now() + 21 * 864e5));
            }).catch(function () { });
        }
        function hideCard() { if (card) { card.classList.remove('ng-in'); var c = card; card = null; setTimeout(function () { c.remove(); }, 250); } }
        function showCard(force) {
            if (card || (!force && snoozed)) return;
            var mode = deferred ? 'prompt' : ios ? 'ios' : inapp ? 'inapp' : 'other';
            if (!force && mode !== 'prompt' && !mobile) return;   // desktop without the API: the navbar button is enough
            card = doc.createElement('div');
            card.className = 'ng-install'; card.setAttribute('role', 'dialog'); card.setAttribute('aria-labelledby', 'ngInstT');
            var body = mode === 'prompt' ? '<p class="ng-install-d">' + L.d + '</p>'
                : '<p class="ng-install-d">' + L.d + '</p><p class="ng-install-how"><b>' + L.how + ':</b> ' + L[mode] + '</p>';
            card.innerHTML = '<img src="/maskable_icon_x96.png" width="48" height="48" alt="" class="ng-install-icon">'
                + '<div class="ng-install-txt"><p class="ng-install-t" id="ngInstT">' + L.t + '</p>' + body
                + '<div class="ng-install-acts">' + (mode === 'prompt' ? '<button type="button" class="btn btn-primary btn-sm" data-act="go">' + L.go + '</button>' : '')
                + '<button type="button" class="btn btn-link btn-sm" data-act="no">' + L.no + '</button></div></div>'
                + '<button type="button" class="ng-install-x" data-act="no" aria-label="' + L.no + '">×</button>';
            card.addEventListener('click', function (e) {
                var a = e.target.closest('[data-act]'); if (!a) return;
                if (a.getAttribute('data-act') === 'go') { track('pwa_install_click', { place: 'card' }); prompt(); }
                else { store('ng-pwa-snooze', String(Date.now() + 21 * 864e5)); snoozed = true; track('pwa_card_dismiss', { mode: mode }); hideCard(); }
            });
            doc.body.appendChild(card);
            requestAnimationFrame(function () { requestAnimationFrame(function () { if (card) card.classList.add('ng-in'); }); });
            track('pwa_card_shown', { mode: mode });
        }
        function whenEngaged(fn) {
            if (views >= 2) return setTimeout(fn, 4000);
            var done = false, go = function () { if (!done) { done = true; fn(); } };
            setTimeout(go, 25000);
            addEventListener('scroll', function sc() { if (scrollY > innerHeight * 1.5) { removeEventListener('scroll', sc); setTimeout(go, 3000); } }, { passive: true });
        }

        addEventListener('beforeinstallprompt', function (e) {
            e.preventDefault(); deferred = e; makeBtn();
            if (!snoozed) whenEngaged(function () { showCard(false); });
        });
        addEventListener('appinstalled', function () {
            deferred = null; store('ng-pwa-installed', '1'); track('pwa_installed');
            if (btn) { btn.remove(); btn = null; }
            if (card) { card.querySelector('.ng-install-txt').innerHTML = '<p class="ng-install-t">' + L.done + '</p>'; setTimeout(hideCard, 3500); }
        });
        // Browsers with no install prompt API: offer steps on phones
        if (ios || inapp || (mobile && !('onbeforeinstallprompt' in window))) {
            if (ios || inapp) makeBtn();
            if (!snoozed && !read('ng-pwa-installed')) whenEngaged(function () { if (!deferred) showCard(false); });
        }
    }

    /* ---------- Init ---------- */
    function init() {
        applyTheme(root.getAttribute('data-bs-theme') || 'light');
        var tb = doc.getElementById('ngTheme');
        if (tb) tb.addEventListener('click', function () {
            var t = root.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark';
            applyTheme(t); store('ng-theme', t);
        });
        var sb = doc.querySelectorAll('[data-ng-search]');
        for (var i = 0; i < sb.length; i++) sb[i].addEventListener('click', function (e) { e.preventDefault(); openPalette(''); });
        var hero = doc.getElementById('ngHeroSearch');
        if (hero) {
            // The hero box is a launcher: focusing it opens the full search, so typing never gets lost.
            hero.addEventListener('focus', function () { var v = hero.value; hero.value = ''; hero.blur(); openPalette(v); });
            var hb = doc.getElementById('ngHeroBtn');
            if (hb) hb.addEventListener('click', function () { openPalette(hero.value); });
        }
        doc.addEventListener('keydown', function (e) {
            var t = e.target, typing = t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable);
            if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) { e.preventDefault(); openPalette(''); }
            else if (e.key === '/' && !typing) { e.preventDefault(); openPalette(''); }
        });
        buildLang();
        installApp();
        a11y();
        reveal();
        var ranges = doc.querySelectorAll('input[type="range"]');
        for (var j = 0; j < ranges.length; j++) {
            fill(ranges[j]);
            ranges[j].addEventListener('input', function () { fill(this); });
            ranges[j].addEventListener('change', function () { fill(this); });
        }
        // Keep fills right when page scripts change slider values programmatically
        setInterval(function () { for (var k = 0; k < ranges.length; k++) fill(ranges[k]); }, 800);
        // Highlight the current page in the menu
        var path = location.pathname.replace(/\.html$/, '').replace(/\/$/, '');
        var links = doc.querySelectorAll('.ng-nav .dropdown-item');
        for (var m = 0; m < links.length; m++) {
            var p = links[m].pathname.replace(/\.html$/, '').replace(/\/$/, '');
            if (p && p === path) links[m].setAttribute('aria-current', 'page');
        }
    }
    if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', init); else init();
})();

/* ---------- Legacy harmonisation: Chart.js palette (v3) ----------
 * Older calculators draw Chart.js 2.5 pies in the Material palette (#03a9f4/#f50057…).
 * Map those to the theme's --ng-chart-* colours, match fonts and slice borders to the
 * card surface, and redraw when the theme changes. No-op on pages without Chart.js. */
(function () {
    if (!window.Chart || !Chart.defaults || !Chart.plugins) return;
    var root = document.documentElement, MAP = {
        '#03a9f4': 1, '#2848d6': 1, '#0071e3': 1, '#00c853': 2, '#138808': 2, '#1d7a37': 2,
        '#f50057': 3, '#dc3545': 3, '#ff9933': 4, '#ffca2c': 4, '#6c757d': 5
    };
    function tok(n) { return getComputedStyle(root).getPropertyValue(n).trim(); }
    function defaults() {
        var g = Chart.defaults.global;
        g.defaultFontFamily = tok('--ng-font') || g.defaultFontFamily;
        g.defaultFontColor = tok('--ng-muted') || g.defaultFontColor;
    }
    function paint(chart) {
        var surface = tok('--ng-surface') || '#fff';
        defaults();
        [chart.options.legend, chart.legend && chart.legend.options].forEach(function (l) { if (l && l.labels) l.labels.boxWidth = 12; });
        (chart.data.datasets || []).forEach(function (d) {
            if (!d._ngBg) d._ngBg = [].concat(d.backgroundColor || []);
            var out = d._ngBg.map(function (c) { var k = MAP[String(c).toLowerCase()]; return k ? tok('--ng-chart-' + k) || c : c; });
            d.backgroundColor = Array.isArray(d.backgroundColor) || out.length > 1 ? out : out[0];
            if (/pie|doughnut/.test(chart.config.type)) { d.borderColor = surface; d.borderWidth = 2; }
        });
    }
    Chart.plugins.register({ beforeUpdate: paint });
    function all() { defaults(); for (var id in Chart.instances) { try { paint(Chart.instances[id]); Chart.instances[id].update(0); } catch (e) { } } }
    all();
    if (window.MutationObserver) new MutationObserver(all).observe(root, { attributes: true, attributeFilter: ['data-bs-theme'] });
})();
