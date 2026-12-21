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
        ['Section 80D Health Insurance Calculator', 'health-insurance-80d-calculator', 'Tax', '80d health insurance mediclaim premium parents senior citizen check-up deduction'],
        ['धारा 80D हेल्थ इंश्योरेंस (हिंदी)', 'hi/health-insurance-80d-calculator', 'Tax', '80d health insurance hindi'],
        ['ধারা 80D স্বাস্থ্য বিমা (বাংলা)', 'bn/health-insurance-80d-calculator', 'Tax', '80d health insurance bengali bangla'],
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
        ['EPS Pension Calculator', 'pension-calculator', 'Retirement', 'pension eps 95 epfo monthly pension'],
        ['TDS Calculator', 'tds-calculator', 'Tax', 'tax deducted source'],
        ['Capital Gain Tax Calculator', 'capital-gain-tax-calculator', 'Tax', 'ltcg stcg shares property'],
        ['Service Tax Calculator', 'service-tax-calculator', 'Tax', ''],
        ['VAT Calculator', 'vat-calculator', 'Tax', ''],
        ['SIP Calculator', 'systematic-investment-plan-sip-return-calculator', 'Mutual funds', 'sip return mutual fund'],
        ['Step-Up SIP Calculator', 'step-up-sip-calculator', 'Mutual funds', 'top up sip'],
        ['ELSS Calculator (80C tax saver)', 'elss-calculator', 'Tax', 'elss tax saver mutual fund sip 80c lock-in ltcg'],
        ['ELSS कैलकुलेटर (हिंदी)', 'hi/elss-calculator', 'Tax', 'elss hindi tax saver 80c'],
        ['ELSS ক্যালকুলেটর (বাংলা)', 'bn/elss-calculator', 'Tax', 'elss bengali bangla tax saver 80c'],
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
        ['पोस्ट ऑफिस RD कैलकुलेटर (हिंदी)', 'hi/post-office-rd-calculator', 'Post office', 'post office rd hindi recurring deposit'],
        ['পোস্ট অফিস RD ক্যালকুলেটর (বাংলা)', 'bn/post-office-rd-calculator', 'Post office', 'post office rd bengali bangla recurring deposit'],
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
        ['Government Schemes Guide (APY, PMSBY, PMJJBY, SSY)', 'government-schemes', 'Government schemes', 'government schemes sarkari yojana welfare apply eligibility documents official'],
        ['Government Scheme Finder', 'scheme-finder', 'Government schemes', 'scheme finder eligibility which schemes sarkari yojana'],
        ['सरकारी योजनाएँ (हिंदी)', 'hi/government-schemes', 'Government schemes', 'sarkari yojana government schemes hindi'],
        ['सरकारी योजना खोजक (हिंदी)', 'hi/scheme-finder', 'Government schemes', 'yojana khojak scheme finder hindi'],
        ['সরকারি প্রকল্প (বাংলা)', 'bn/government-schemes', 'Government schemes', 'sarkari prakalpa government schemes bengali bangla'],
        ['সরকারি প্রকল্প খোঁজার টুল (বাংলা)', 'bn/scheme-finder', 'Government schemes', 'scheme finder bengali bangla'],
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

    /* ---------- Share (every page): floating button + bottom sheet + end-of-page block ----------
       WhatsApp first (most Indian sharing), native share sheet on phones, result-aware text,
       UTM-tagged links for GA4, no layout shift (floating UI and a block below the fold). */
    var NGS = {
        en: { share: 'Share', shareRes: 'Share result', title: 'Share this page', wa: 'Share on WhatsApp', more: 'More apps', copy: 'Copy link', copied: 'Link copied', close: 'Close',
              block: 'Found this useful? Share it with family and friends', blockSub: 'One tap sends this calculator, with your result, to the people who need it.',
              mine: 'My estimate', yours: 'Work out yours free:', free: 'free on Nivesguru:' },
        hi: { share: 'शेयर', shareRes: 'नतीजा शेयर करें', title: 'यह पेज शेयर करें', wa: 'WhatsApp पर भेजें', more: 'और ऐप', copy: 'लिंक कॉपी करें', copied: 'लिंक कॉपी हो गया', close: 'बंद करें',
              block: 'काम का लगा? परिवार और दोस्तों को भेजें', blockSub: 'एक टैप में यह कैलकुलेटर, आपके नतीजे के साथ, उन तक पहुंचाएं जिन्हें इसकी ज़रूरत है।',
              mine: 'मेरा अनुमान', yours: 'अपना हिसाब मुफ़्त में लगाएं:', free: 'Nivesguru पर मुफ़्त:' },
        bn: { share: 'শেয়ার', shareRes: 'ফল শেয়ার করুন', title: 'এই পাতা শেয়ার করুন', wa: 'WhatsApp-এ পাঠান', more: 'অন্য অ্যাপ', copy: 'লিংক কপি করুন', copied: 'লিংক কপি হয়েছে', close: 'বন্ধ করুন',
              block: 'কাজে লাগল? পরিবার আর বন্ধুদের পাঠান', blockSub: 'এক ট্যাপে এই ক্যালকুলেটর, আপনার ফল সহ, যাঁদের দরকার তাঁদের কাছে পৌঁছে দিন।',
              mine: 'আমার আনুমানিক হিসেব', yours: 'নিজের হিসেব বিনামূল্যে করুন:', free: 'Nivesguru-তে বিনামূল্যে:' }
    };
    function shareKit() {
        if (doc.querySelector('script[src*="wish-card"], link[href*="money-hub.css"], [data-ng-noshare], [data-ng-home-langs]')) return;  // wish pages and Money Hub share their own way; 404
        var foot = doc.querySelector('footer');
        if (!foot || !doc.querySelector('h1')) return;
        var ICO = {"wa": "<path d=\"M13.601 2.326A7.85 7.85 0 0 0 7.994 0C3.627 0 .068 3.558.064 7.926c0 1.399.366 2.76 1.057 3.965L0 16l4.204-1.102a7.9 7.9 0 0 0 3.79.965h.004c4.368 0 7.926-3.558 7.93-7.93A7.9 7.9 0 0 0 13.6 2.326zM7.994 14.521a6.6 6.6 0 0 1-3.356-.92l-.24-.144-2.494.654.666-2.433-.156-.251a6.56 6.56 0 0 1-1.007-3.505c0-3.626 2.957-6.584 6.591-6.584a6.56 6.56 0 0 1 4.66 1.931 6.56 6.56 0 0 1 1.928 4.66c-.004 3.639-2.961 6.592-6.592 6.592m3.615-4.934c-.197-.099-1.17-.578-1.353-.646-.182-.065-.315-.099-.445.099-.133.197-.513.646-.627.775-.114.133-.232.148-.43.05-.197-.1-.836-.308-1.592-.985-.59-.525-.985-1.175-1.103-1.372-.114-.198-.011-.304.088-.403.087-.088.197-.232.296-.346.1-.114.133-.198.198-.33.065-.134.034-.248-.015-.347-.05-.099-.445-1.076-.612-1.47-.16-.389-.323-.335-.445-.34-.114-.007-.247-.007-.38-.007a.73.73 0 0 0-.529.247c-.182.198-.691.677-.691 1.654s.71 1.916.81 2.049c.098.133 1.394 2.132 3.383 2.992.47.205.84.326 1.129.418.475.152.904.129 1.246.08.38-.058 1.171-.48 1.338-.943.164-.464.164-.86.114-.943-.049-.084-.182-.133-.38-.232\"/>", "tg": "<path d=\"M16 8A8 8 0 1 1 0 8a8 8 0 0 1 16 0M8.287 5.906q-1.168.486-4.666 2.01-.567.225-.595.442c-.03.243.275.339.69.47l.175.055c.408.133.958.288 1.243.294q.39.01.868-.32 3.269-2.206 3.374-2.23c.05-.012.12-.026.166.016s.042.12.037.141c-.03.129-1.227 1.241-1.846 1.817-.193.18-.33.307-.358.336a8 8 0 0 1-.188.186c-.38.366-.664.64.015 1.088.327.216.589.393.85.571.284.194.568.387.936.629q.14.092.27.187c.331.236.63.448.997.414.214-.02.435-.22.547-.82.265-1.417.786-4.486.906-5.751a1.4 1.4 0 0 0-.013-.315.34.34 0 0 0-.114-.217.53.53 0 0 0-.31-.093c-.3.005-.763.166-2.984 1.09\"/>", "fb": "<path d=\"M16 8.049c0-4.446-3.582-8.05-8-8.05C3.58 0-.002 3.603-.002 8.05c0 4.017 2.926 7.347 6.75 7.951v-5.625h-2.03V8.05H6.75V6.275c0-2.017 1.195-3.131 3.022-3.131.876 0 1.791.157 1.791.157v1.98h-1.009c-.993 0-1.303.621-1.303 1.258v1.51h2.218l-.354 2.326H9.25V16c3.824-.604 6.75-3.934 6.75-7.951\"/>", "x": "<path d=\"M12.6.75h2.454l-5.36 6.142L16 15.25h-4.937l-3.867-5.07-4.425 5.07H.316l5.733-6.57L0 .75h5.063l3.495 4.633L12.601.75Zm-.86 13.028h1.36L4.323 2.145H2.865z\"/>", "in": "<path d=\"M0 1.146C0 .513.526 0 1.175 0h13.65C15.474 0 16 .513 16 1.146v13.708c0 .633-.526 1.146-1.175 1.146H1.175C.526 16 0 15.487 0 14.854zm4.943 12.248V6.169H2.542v7.225zm-1.2-8.212c.837 0 1.358-.554 1.358-1.248-.015-.709-.52-1.248-1.342-1.248S2.4 3.226 2.4 3.934c0 .694.521 1.248 1.327 1.248zm4.908 8.212V9.359c0-.216.016-.432.08-.586.173-.431.568-.878 1.232-.878.869 0 1.216.662 1.216 1.634v3.865h2.401V9.25c0-2.22-1.184-3.252-2.764-3.252-1.274 0-1.845.7-2.165 1.193v.025h-.016l.016-.025V6.169h-2.4c.03.678 0 7.225 0 7.225z\"/>", "mail": "<path d=\"M0 4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2zm2-1a1 1 0 0 0-1 1v.217l7 4.2 7-4.2V4a1 1 0 0 0-1-1zm13 2.383-4.708 2.825L15 11.105zm-.034 6.876-5.64-3.471L8 9.583l-1.326-.795-5.64 3.47A1 1 0 0 0 2 13h12a1 1 0 0 0 .966-.741M1 11.105l4.708-2.897L1 5.383z\"/>", "copy": "<path d=\"M4.715 6.542 3.343 7.914a3 3 0 1 0 4.243 4.243l1.828-1.829A3 3 0 0 0 8.586 5.5L8 6.086a1 1 0 0 0-.154.199 2 2 0 0 1 .861 3.337L6.88 11.45a2 2 0 1 1-2.83-2.83l.793-.792a4 4 0 0 1-.128-1.287z\"/><path d=\"M6.586 4.672A3 3 0 0 0 7.414 9.5l.775-.776a2 2 0 0 1-.896-3.346L9.12 3.55a2 2 0 1 1 2.83 2.83l-.793.792c.112.42.155.855.128 1.287l1.372-1.372a3 3 0 1 0-4.243-4.243z\"/>", "share": "<path d=\"M13.5 1a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3M11 2.5a2.5 2.5 0 1 1 .603 1.628l-6.718 3.12a2.5 2.5 0 0 1 0 1.504l6.718 3.12a2.5 2.5 0 1 1-.488.876l-6.718-3.12a2.5 2.5 0 1 1 0-3.256l6.718-3.12A2.5 2.5 0 0 1 11 2.5m-8.5 4a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3m11 5.5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3\"/>"};
        var lang = (root.getAttribute('lang') || 'en').slice(0, 2), T = NGS[lang] || NGS.en;
        var canon = doc.querySelector('link[rel="canonical"]'), base = (canon && canon.href) || (location.origin + location.pathname);
        var touched = false, nativeOk = !!navigator.share, phone = matchMedia('(pointer: coarse)').matches;
        function svg(k) { return '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true">' + ICO[k] + '</svg>'; }
        function link(src) { return base + (base.indexOf('?') < 0 ? '?' : '&') + 'utm_source=' + src + '&utm_medium=share&utm_campaign=page_share'; }
        function heading() { var h = doc.querySelector('h1').textContent.replace(/\s+/g, ' ').trim(); return h.length > 90 ? h.split(/[:|–—-]/)[0].trim() : h; }
        function result() {
            var big = doc.querySelector('.ng-kpi .ng-big');
            if (!big || !big.offsetParent) return '';
            var v = big.textContent.replace(/\s+/g, ' ').trim(), box = big.closest('.ng-kpi'), lab = box && box.querySelector('small, .small, .ng-kpi-label, span:not(.ng-big)');
            var l = lab && lab !== big ? lab.textContent.replace(/\s+/g, ' ').trim() : '';
            return v ? (l ? l + ': ' : '') + v : '';
        }
        function text() { var r = result(); return r ? heading() + '\n' + T.mine + ' — ' + r + '\n' + T.yours : heading() + ' — ' + T.free; }
        function go(ch) {
            var t = text(), u, e = encodeURIComponent;
            track('share', { method: ch, content_type: result() ? 'result' : 'page', item_id: location.pathname });
            if (ch === 'native') { navigator.share({ title: doc.title, text: t, url: link('native') }).catch(function () { }); return; }
            if (ch === 'copy') {
                var s = t + ' ' + link('copy'), done = function () { toast(T.copied); };
                if (navigator.clipboard) navigator.clipboard.writeText(s).then(done, function () { fallback(s); done(); }); else { fallback(s); done(); }
                return;
            }
            u = { wa: 'https://wa.me/?text=' + e(t + ' ' + link('whatsapp')),
                  tg: 'https://t.me/share/url?url=' + e(link('telegram')) + '&text=' + e(t),
                  fb: 'https://www.facebook.com/sharer/sharer.php?u=' + e(link('facebook')),
                  x: 'https://twitter.com/intent/tweet?text=' + e(t) + '&url=' + e(link('x')),
                  in: 'https://www.linkedin.com/sharing/share-offsite/?url=' + e(link('linkedin')),
                  mail: 'mailto:?subject=' + e(heading()) + '&body=' + e(t + '\n' + link('email')) }[ch];
            if (ch === 'mail') location.href = u; else window.open(u, '_blank', 'noopener');
        }
        function fallback(s) { var a = doc.createElement('textarea'); a.value = s; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0'; doc.body.appendChild(a); a.select(); try { doc.execCommand('copy'); } catch (er) { } a.remove(); }
        var tt;
        function toast(m) {
            var el = doc.querySelector('.ng-share-toast');
            if (!el) { el = doc.createElement('div'); el.className = 'ng-share-toast'; el.setAttribute('role', 'status'); doc.body.appendChild(el); }
            el.textContent = m; el.classList.add('ng-in'); clearTimeout(tt); tt = setTimeout(function () { el.classList.remove('ng-in'); }, 2200);
        }
        var CH = [['tg', 'Telegram'], ['fb', 'Facebook'], ['x', 'X'], ['in', 'LinkedIn'], ['mail', 'Email']];
        function buttons(cls) {
            var h = '<button type="button" class="ng-share-wa" data-ch="wa">' + svg('wa') + '<span>' + T.wa + '</span></button><div class="' + cls + '">';
            if (nativeOk) h += '<button type="button" data-ch="native" aria-label="' + T.more + '" title="' + T.more + '">' + svg('share') + '</button>';
            CH.forEach(function (c) { h += '<button type="button" data-ch="' + c[0] + '" aria-label="' + c[1] + '" title="' + c[1] + '">' + svg(c[0]) + '</button>'; });
            return h + '<button type="button" data-ch="copy" aria-label="' + T.copy + '" title="' + T.copy + '">' + svg('copy') + '</button></div>';
        }
        function wire(box) { box.addEventListener('click', function (ev) { var b = ev.target.closest('[data-ch]'); if (b) { go(b.getAttribute('data-ch')); if (sheet && box === sheet) closeSheet(); } }); }

        // 1. End-of-page block (always below the fold: no layout shift)
        var blk = doc.createElement('section');
        blk.className = 'ng-share-block'; blk.setAttribute('aria-label', T.title);
        blk.innerHTML = '<div class="container"><div class="ng-share-card"><div class="ng-share-copy"><h2 class="h5 mb-1">' + T.block + '</h2><p class="mb-0">' + T.blockSub + '</p></div><div class="ng-share-acts">' + buttons('ng-share-icons') + '</div></div></div>';
        foot.parentNode.insertBefore(blk, foot); wire(blk);

        // 2. Floating button + bottom sheet
        var fab = doc.createElement('button'), sheet = null, back = null, last = null;
        fab.type = 'button'; fab.className = 'ng-share-fab';
        fab.innerHTML = svg('share') + '<span>' + T.share + '</span>';
        fab.setAttribute('aria-haspopup', 'dialog');
        doc.body.appendChild(fab);
        function openSheet() {
            last = doc.activeElement;
            if (!sheet) {
                back = doc.createElement('div'); back.className = 'ng-share-back'; back.addEventListener('click', closeSheet);
                sheet = doc.createElement('div'); sheet.className = 'ng-share-sheet'; sheet.setAttribute('role', 'dialog'); sheet.setAttribute('aria-modal', 'true'); sheet.setAttribute('aria-labelledby', 'ngShareT');
                doc.body.appendChild(back); doc.body.appendChild(sheet); wire(sheet);
                sheet.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') closeSheet(); });
            }
            var r = result();
            sheet.innerHTML = '<div class="ng-share-head"><p class="ng-share-t" id="ngShareT">' + (r ? T.shareRes : T.title) + '</p><button type="button" class="ng-share-x" aria-label="' + T.close + '">&times;</button></div>' +
                '<p class="ng-share-prev">' + text().replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; }).replace(/\n/g, '<br>') + '</p>' + buttons('ng-share-icons');
            sheet.querySelector('.ng-share-x').addEventListener('click', closeSheet);
            back.classList.add('ng-in'); sheet.classList.add('ng-in');
            sheet.querySelector('.ng-share-wa').focus();
            track('share_open', { content_type: r ? 'result' : 'page' });
        }
        function closeSheet() { if (!sheet) return; sheet.classList.remove('ng-in'); back.classList.remove('ng-in'); if (last && last.focus) last.focus(); }
        fab.addEventListener('click', function () { if (nativeOk && phone) go('native'); else openSheet(); });

        // Label follows the page: "Share result" once the visitor has used the calculator
        doc.addEventListener('input', function (ev) {
            if (touched || !ev.target.closest || !ev.target.closest('header, .ng-calc, form')) return;
            touched = true; if (result()) fab.querySelector('span').textContent = T.shareRes;
        }, true);

        // Show after a little scrolling; hide while the end-of-page block or footer is on screen
        var seen = false, hideFor = 0;
        function vis() { fab.classList.toggle('ng-in', (seen || touched) && !hideFor); }
        addEventListener('scroll', function () { if (!seen && scrollY > 240) { seen = true; vis(); } }, { passive: true });
        setTimeout(function () { seen = true; vis(); }, 6000);
        if ('IntersectionObserver' in window) {
            var io = new IntersectionObserver(function (en) { en.forEach(function (e) { e.target.__ngv = e.isIntersecting; }); hideFor = (blk.__ngv ? 1 : 0) + (foot.__ngv ? 1 : 0); vis(); });
            io.observe(blk); io.observe(foot);
        }
        // Keep clear of a Google anchor ad at the bottom of the screen
        setInterval(function () {
            var a = doc.querySelector('ins.adsbygoogle[data-anchor-status="displayed"]'), off = 0;
            if (a) { var r = a.getBoundingClientRect(); if (r.height && r.top > innerHeight / 2) off = Math.max(0, innerHeight - r.top); }
            root.style.setProperty('--ng-fab-lift', off + 'px');
        }, 1500);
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
        var yr = doc.querySelectorAll('.ng-year'), y = String(new Date().getFullYear());
        for (var yi = 0; yi < yr.length; yi++) if (yr[yi].textContent < y) yr[yi].textContent = y;
        shareKit();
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
