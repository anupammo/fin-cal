"""RD calculators for HDFC, ICICI, Axis, Kotak, Canara and IDBI Bank, in English, Hindi and Bengali.

Same approach as p_bankfd.py: no exact current rate is quoted; the reader enters the bank's rate. Maturity uses the
standard bank RD formula (each monthly instalment compounded quarterly until maturity), the same as the existing
SBI/PNB/BoB/BoI/UBI RD pages. Worked examples are computed here so the text matches the calculator.

    cd tools/page-generator && NG_DATE=2026-12-22 python3 p_bankrd.py
"""
import json
from base import field, check, page
from p_bankfd import BANKS, ALL, L, inr


def rd(m, r, months):
    return sum(m * (1 + r / 400) ** (4 * (months - k + 1) / 12) for k in range(1, months + 1))


assert inr(rd(5000, 6.5, 60)) == '₹3,54,954'  # same check as rc_bank.py

SCRIPT = r'''        function calc() {
            var f = NG.inr, m = NG.val('amt'), sen = document.getElementById('sen').checked, r = NG.val('rate') + (sen ? 0.5 : 0),
                n = Math.round(NG.val('yrs') * 12 + NG.val('mths'));
            if (!m || !n) return;
            var M = 0; for (var k = 1; k <= n; k++) M += m * Math.pow(1 + r / 400, 4 * (n - k + 1) / 12);
            var P = m * n, I = M - P;
            NG.setText('mat', f(M)); NG.setText('dep', f(P)); NG.setText('int', f(I)); NG.setText('rUsed', r.toFixed(2) + '%');
            var lim = sen ? 100000 : 50000, yearly = I / Math.max(n / 12, 1);
            NG.setText('tds', yearly > lim ? T.tds.replace('{x}', f(yearly * 0.1)).replace('{l}', f(lim)) : T.notds.replace('{l}', f(lim)));
            document.getElementById('b1').style.width = P / M * 100 + '%'; document.getElementById('b2').style.width = I / M * 100 + '%';
            var rows = '', bal = 0;
            for (var y = 1; y <= Math.ceil(n / 12); y++) { var mm = Math.min(12, n - (y - 1) * 12); bal += m * mm;
                rows += '<tr><td>' + y + '</td><td class="text-end">' + f(bal) + '</td></tr>'; }
            NG.setHTML('yearRows', rows);
        }
        NG.bind(calc);'''


def rd_page(key, lang):
    b = BANKS[key]; n = b['n']; r = b['rate']
    m, Y = 5000, 5
    M = rd(m, r, 60); Ms = rd(m, r + .5, 60); M1 = rd(10000, r, 12); M3 = rd(2000, r, 36)
    ex = dict(m=inr(M), i=inr(M - m * 60), ms=inr(Ms), m1=inr(M1), i1=inr(M1 - 120000), m3=inr(M3))
    T = dict(tds=L(lang, 'Interest crosses {l} a year, so about {x} a year may be deducted as TDS (10%). Submit Form 15G/15H if your total income is below the taxable limit.',
                   'ब्याज साल में {l} से ज़्यादा है, इसलिए लगभग {x} सालाना TDS (10%) कट सकता है। कुल आय टैक्स सीमा से कम हो तो फ़ॉर्म 15G/15H जमा करें।',
                   'সুদ বছরে {l}-এর বেশি, তাই বছরে প্রায় {x} TDS (10%) কাটতে পারে। মোট আয় করসীমার নিচে হলে ফর্ম 15G/15H জমা দিন।'),
             notds=L(lang, 'No TDS: interest stays under {l} a year from this bank (counting FDs and RDs together). It is still taxable income.',
                     'TDS नहीं कटेगा: इस बैंक से ब्याज साल में {l} से कम है (FD और RD मिलाकर)। फिर भी यह टैक्सेबल आय है।',
                     'TDS কাটবে না: এই ব্যাংক থেকে সুদ বছরে {l}-এর কম (FD আর RD মিলিয়ে)। তবু এটা করযোগ্য আয়।'))
    form = (field('amt', L(lang, 'Monthly instalment', 'हर महीने की किस्त', 'মাসিক কিস্তি'), m, 100, 200000, 100)
            + field('rate', L(lang, f'{n} RD interest rate (from the bank\'s rate card)', f'{n} RD ब्याज दर (बैंक के रेट कार्ड से)', f'{n} RD সুদের হার (ব্যাংকের রেট কার্ড থেকে)'), r, 3, 9, 0.05, prefix='', suffix='%',
                    help=L(lang, f'Starts at a typical {r}%. Enter the rate {n} shows today for your tenure.', f'शुरुआत में आम {r}% है। अपनी अवधि के लिए {n} की आज की दर डालें।', f'শুরুতে সাধারণ {r}%। আপনার মেয়াদের জন্য {n}-এর আজকের হার বসান।'))
            + field('yrs', L(lang, 'Years', 'साल', 'বছর'), Y, 0, 10, 1, prefix='', suffix=L(lang, 'years', 'साल', 'বছর'))
            + field('mths', L(lang, 'Extra months', 'अतिरिक्त महीने', 'অতিরিক্ত মাস'), 0, 0, 11, 1, prefix='', suffix=L(lang, 'months', 'महीने', 'মাস'), slider=False)
            + check('sen', L(lang, 'Senior citizen (60+): add 0.50%', 'वरिष्ठ नागरिक (60+): 0.50% ज़्यादा', 'প্রবীণ নাগরিক (60+): 0.50% বেশি'), False))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, f'Your {n} RD', f'आपकी {n} RD', f'আপনার {n} RD')}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'Maturity amount', 'मैच्योरिटी राशि', 'ম্যাচিউরিটির টাকা')}</small><span class="ng-big" id="mat">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-4"><div class="ng-kpi"><small>{L(lang, 'You deposit', 'आपकी जमा', 'আপনার জমা')}</small><b id="dep">–</b></div></div>
                                    <div class="col-4"><div class="ng-kpi"><small>{L(lang, 'Interest', 'ब्याज', 'সুদ')}</small><b id="int">–</b></div></div>
                                    <div class="col-4"><div class="ng-kpi"><small>{L(lang, 'Rate used', 'लगाई गई दर', 'ধরা হার')}</small><b id="rUsed">–</b></div></div>
                                </div>
                                <div class="ng-bar mb-1"><span id="b1" style="background:#03a9f4"></span><span id="b2" style="background:#00c853"></span></div>
                                <div class="ng-legend small mb-3"><span style="background:#03a9f4"></span>{L(lang, 'Deposits', 'जमा', 'জমা')} &nbsp;<span style="background:#00c853"></span>{L(lang, 'Interest', 'ब्याज', 'সুদ')}</div>
                                <p class="small mb-3" id="tds"></p>
                                <details><summary class="fw-semibold">{L(lang, 'Total deposited by year', 'साल-दर-साल कुल जमा', 'বছর অনুযায়ী মোট জমা')}</summary>
                                    <table class="table table-sm ng-table mt-2"><thead><tr><th scope="col">{L(lang, 'Year', 'साल', 'বছর')}</th><th class="text-end" scope="col">{L(lang, 'Deposited so far', 'अब तक जमा', 'এ পর্যন্ত জমা')}</th></tr></thead><tbody id="yearRows"></tbody></table>
                                </details>'''
    script = 'var T = ' + json.dumps(T, ensure_ascii=False) + ';\n' + SCRIPT
    pub = b['kind'] == 'public'
    pre = '' if lang == 'en' else f'/{lang}/'
    olinks = ' · '.join(f'<a href="{pre}{k}-rd-calculator">{BANKS[k]["n"]} RD</a>' for k in BANKS if k != key)
    olinks += f' · <a href="{pre}{key}-fd-calculator">{n} FD</a> · <a href="{pre}sbi-rd-calculator">SBI RD</a> · ' + L(lang, '<a href="post-office-rd-calculator">Post Office RD</a>', '<a href="/hi/rd-calculator">RD कैलकुलेटर</a>', '<a href="/bn/rd-calculator">RD ক্যালকুলেটর</a>')
    content = {
        'en': f'''                    <h2>About {n} recurring deposits</h2>
                    <p>{b['en']}</p>
                    <ul>
                        <li><b>How it works:</b> you deposit a fixed amount every month, usually by auto-debit from your {n} savings account, and get the deposits plus interest at maturity.</li>
                        <li><b>Tenure:</b> typically 6 months to 10 years, in multiples of 3 months. The rate is fixed for the whole term on the day you open the RD.</li>
                        <li><b>Senior citizens</b> (60 and above) usually get about 0.50% a year more.</li>
                        <li><b>Missed instalments</b> attract a small penalty, and several missed instalments in a row can lead the bank to close the RD early.</li>
                        <li><b>Closing early</b> usually costs about 1% of the rate. Most banks also allow a loan or overdraft against the RD.</li>
                        <li><b>Safety:</b> insured by DICGC up to ₹5 lakh per depositor across all your accounts in {n}{' — and it is a government-owned bank' if pub else ''}.</li>
                        <li>Open an RD in the <b>{b['app']}</b> app, net banking or at a branch.</li>
                    </ul>
                    <h2>How RD maturity is calculated</h2>
                    <p>Banks compound RD interest every quarter. Each monthly instalment earns interest from the month it is paid until maturity:</p>
                    <p class="ng-formula">Maturity = Σ R × (1 + r ÷ 400)<sup>4 × (months left) ÷ 12</sup><br>R = monthly instalment, r = yearly rate in %</p>
                    <p><b>Example:</b> ₹5,000 a month for 5 years at {r}% grows to about <b>{ex['m']}</b>: ₹3,00,000 deposited plus {ex['i']}
                        interest. A senior citizen at {r + .5:.2f}% gets about {ex['ms']}. ₹10,000 a month for 1 year becomes about {ex['m1']}
                        ({ex['i1']} interest), and ₹2,000 a month for 3 years about {ex['m3']}.</p>
                    <p><b>Rates change often.</b> Check the current {n} rate card for your tenure and type it above; this calculator does not fetch live rates.</p>
                    <h2>Tax and TDS on {n} RD interest</h2>
                    <p>RD interest is taxed at your slab rate in both tax regimes, year by year as it accrues. The bank deducts 10% TDS when your total
                        interest from it (FDs and RDs together) crosses ₹50,000 in a financial year, or ₹1 lakh for senior citizens. Submit Form 15G
                        (15H if 60+) if your total income is below the taxable limit.</p>
                    <h2>RD or SIP?</h2>
                    <p>An RD gives a fixed, guaranteed return; a SIP in an equity mutual fund can earn more over 5+ years but goes up and down. Many
                        people use an RD for goals 1–3 years away and a SIP for longer goals. Compare with the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</p>
                    <h2>Compare with other banks</h2>
                    <p>{olinks}</p>
''',
        'hi': f'''                    <h2>{n} RD के बारे में</h2>
                    <p>{b['hi']}</p>
                    <ul>
                        <li><b>कैसे काम करती है:</b> हर महीने तय रकम जमा करते हैं, आम तौर पर {n} बचत खाते से ऑटो-डेबिट, और मैच्योरिटी पर जमा के साथ ब्याज मिलता है।</li>
                        <li><b>अवधि:</b> आम तौर पर 6 महीने से 10 साल, 3 महीने के गुणकों में। RD खोलने के दिन की दर पूरी अवधि के लिए तय रहती है।</li>
                        <li><b>वरिष्ठ नागरिकों</b> (60+) को आम तौर पर सालाना लगभग 0.50% ज़्यादा मिलता है।</li>
                        <li><b>किस्त छूटने</b> पर थोड़ा जुर्माना लगता है, और लगातार कई किस्तें छूटें तो बैंक RD पहले बंद कर सकता है।</li>
                        <li><b>समय से पहले बंद करने</b> पर आम तौर पर दर में लगभग 1% कटौती। ज़्यादातर बैंक RD पर लोन या ओवरड्राफ़्ट भी देते हैं।</li>
                        <li><b>सुरक्षा:</b> {n} के सभी खातों को मिलाकर हर जमाकर्ता के ₹5 लाख तक DICGC बीमा{' — और यह सरकारी बैंक है' if pub else ''}।</li>
                        <li><b>{b['app']}</b> ऐप, नेट बैंकिंग या शाखा से RD खोलें।</li>
                    </ul>
                    <h2>RD की मैच्योरिटी कैसे निकलती है</h2>
                    <p>बैंक RD पर हर तिमाही चक्रवृद्धि ब्याज देते हैं। हर किस्त जमा होने के महीने से मैच्योरिटी तक ब्याज कमाती है:</p>
                    <p class="ng-formula">मैच्योरिटी = Σ R × (1 + r ÷ 400)<sup>4 × (बचे महीने) ÷ 12</sup><br>R = मासिक किस्त, r = सालाना दर (%)</p>
                    <p><b>उदाहरण:</b> ₹5,000 महीना 5 साल तक {r}% पर लगभग <b>{ex['m']}</b> बनता है: ₹3,00,000 जमा और {ex['i']} ब्याज। वरिष्ठ नागरिक को
                        {r + .5:.2f}% पर लगभग {ex['ms']}। ₹10,000 महीना 1 साल में लगभग {ex['m1']} ({ex['i1']} ब्याज), और ₹2,000 महीना 3 साल में लगभग {ex['m3']}।</p>
                    <p><b>दरें अक्सर बदलती हैं।</b> अपनी अवधि के लिए {n} का आज का रेट कार्ड देखकर ऊपर दर डालें; यह कैलकुलेटर लाइव दरें नहीं लाता।</p>
                    <h2>{n} RD ब्याज पर टैक्स और TDS</h2>
                    <p>RD का ब्याज दोनों व्यवस्थाओं में स्लैब के हिसाब से, हर साल जुड़ने के साथ टैक्सेबल है। बैंक से साल में कुल ब्याज (FD और RD मिलाकर)
                        ₹50,000 (वरिष्ठ नागरिकों के लिए ₹1 लाख) से ज़्यादा हो तो 10% TDS कटता है। कुल आय टैक्स सीमा से कम हो तो फ़ॉर्म 15G (60+ हों तो 15H) जमा करें।</p>
                    <h2>RD या SIP?</h2>
                    <p>RD में तय, गारंटी वाला रिटर्न मिलता है; इक्विटी म्यूचुअल फ़ंड की SIP 5+ साल में ज़्यादा दे सकती है पर ऊपर-नीचे होती है। कई लोग 1–3 साल के
                        लक्ष्यों के लिए RD और लंबे लक्ष्यों के लिए SIP रखते हैं। <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> से तुलना करें।</p>
                    <h2>दूसरे बैंकों से तुलना</h2>
                    <p>{olinks}</p>
''',
        'bn': f'''                    <h2>{n} RD সম্পর্কে</h2>
                    <p>{b['bn']}</p>
                    <ul>
                        <li><b>কীভাবে চলে:</b> প্রতি মাসে নির্দিষ্ট টাকা জমা দেন, সাধারণত {n} সেভিংস অ্যাকাউন্ট থেকে অটো-ডেবিটে, আর ম্যাচিউরিটিতে জমা আর সুদ একসঙ্গে পান।</li>
                        <li><b>মেয়াদ:</b> সাধারণত 6 মাস থেকে 10 বছর, 3 মাসের গুণিতকে। RD খোলার দিনের হার পুরো মেয়াদে বহাল থাকে।</li>
                        <li><b>প্রবীণ নাগরিকরা</b> (60+) সাধারণত বছরে প্রায় 0.50% বেশি পান।</li>
                        <li><b>কিস্তি বাদ গেলে</b> সামান্য জরিমানা লাগে, আর পরপর কয়েকটা কিস্তি বাদ গেলে ব্যাংক RD আগেই বন্ধ করে দিতে পারে।</li>
                        <li><b>মেয়াদের আগে বন্ধ করলে</b> সাধারণত হারে প্রায় 1% কাটা যায়। বেশিরভাগ ব্যাংক RD-র ওপর ঋণ বা ওভারড্রাফটও দেয়।</li>
                        <li><b>নিরাপত্তা:</b> {n}-এর সব অ্যাকাউন্ট মিলিয়ে প্রতি জমাকারীর ₹5 লাখ পর্যন্ত DICGC বিমা{' — আর এটি সরকারি ব্যাংক' if pub else ''}।</li>
                        <li><b>{b['app']}</b> অ্যাপ, নেট ব্যাংকিং বা শাখা থেকে RD খুলুন।</li>
                    </ul>
                    <h2>RD-র ম্যাচিউরিটি কীভাবে হিসাব হয়</h2>
                    <p>ব্যাংক RD-তে প্রতি ত্রৈমাসিকে চক্রবৃদ্ধি সুদ দেয়। প্রতিটা কিস্তি জমার মাস থেকে ম্যাচিউরিটি পর্যন্ত সুদ পায়:</p>
                    <p class="ng-formula">ম্যাচিউরিটি = Σ R × (1 + r ÷ 400)<sup>4 × (বাকি মাস) ÷ 12</sup><br>R = মাসিক কিস্তি, r = বার্ষিক হার (%)</p>
                    <p><b>উদাহরণ:</b> মাসে ₹5,000 করে 5 বছর {r}%-এ প্রায় <b>{ex['m']}</b> হয়: ₹3,00,000 জমা আর {ex['i']} সুদ। প্রবীণ নাগরিক {r + .5:.2f}%-এ পাবেন
                        প্রায় {ex['ms']}। মাসে ₹10,000 করে 1 বছরে প্রায় {ex['m1']} ({ex['i1']} সুদ), আর মাসে ₹2,000 করে 3 বছরে প্রায় {ex['m3']}।</p>
                    <p><b>হার প্রায়ই বদলায়।</b> আপনার মেয়াদের জন্য {n}-এর আজকের রেট কার্ড দেখে ওপরে হার বসান; এই ক্যালকুলেটর লাইভ হার আনে না।</p>
                    <h2>{n} RD-র সুদে কর আর TDS</h2>
                    <p>RD-র সুদ দুই ব্যবস্থাতেই স্ল্যাব অনুযায়ী, প্রতি বছর জমার সঙ্গে সঙ্গে করযোগ্য। ব্যাংক থেকে বছরে মোট সুদ (FD আর RD মিলিয়ে) ₹50,000
                        (প্রবীণদের ₹1 লাখ) ছাড়ালে 10% TDS কাটে। মোট আয় করসীমার নিচে হলে ফর্ম 15G (60+ হলে 15H) জমা দিন।</p>
                    <h2>RD না SIP?</h2>
                    <p>RD-তে নির্দিষ্ট, নিশ্চিত রিটার্ন; ইক্যুইটি মিউচুয়াল ফান্ডের SIP 5+ বছরে বেশি দিতে পারে কিন্তু ওঠানামা করে। অনেকে 1–3 বছরের লক্ষ্যে RD আর
                        লম্বা লক্ষ্যে SIP রাখেন। <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটর</a>-এর সঙ্গে তুলনা করুন।</p>
                    <h2>অন্য ব্যাংকের সঙ্গে তুলনা</h2>
                    <p>{olinks}</p>
''',
    }[lang]
    faqs = {
        'en': [(f'How much will ₹5,000 a month in a {n} RD become in 5 years?', f'At {r}% a year, compounded quarterly, about {ex["m"]} ({ex["i"]} interest on ₹3 lakh deposited). A senior citizen at {r + .5:.2f}% gets about {ex["ms"]}. Enter the bank\'s current rate above for an exact figure.'),
               (f'What is the minimum amount for a {n} RD?', 'Banks usually accept small monthly instalments, often from ₹100–₹1,000 in multiples of ₹100 or so. Check the current minimum with the bank.'),
               (f'What happens if I miss an RD instalment?', 'The bank usually charges a small penalty per missed month. If several instalments in a row are missed, it may close the RD and pay interest only for the period completed.'),
               (f'Is {n} RD interest taxable?', 'Yes, at your slab rate. TDS of 10% applies when your interest from the bank (FD and RD together) crosses ₹50,000 a year, or ₹1 lakh for senior citizens.'),
               ('Can I close an RD before maturity?', 'Yes. Banks usually pay the rate for the period completed, minus about 1%. Many also allow a loan against the RD instead of closing it.')],
        'hi': [(f'{n} RD में ₹5,000 महीना 5 साल में कितना बनेगा?', f'{r}% सालाना, तिमाही चक्रवृद्धि पर लगभग {ex["m"]} (₹3 लाख जमा पर {ex["i"]} ब्याज)। वरिष्ठ नागरिक को {r + .5:.2f}% पर लगभग {ex["ms"]}। सही आँकड़े के लिए बैंक की आज की दर ऊपर डालें।'),
               (f'{n} RD में कम से कम कितना जमा करना होता है?', 'बैंक आम तौर पर छोटी मासिक किस्तें लेते हैं, अक्सर ₹100–₹1,000 से, ₹100 के गुणकों में। मौजूदा न्यूनतम राशि बैंक से पूछ लें।'),
               ('RD की किस्त छूट जाए तो क्या होगा?', 'बैंक आम तौर पर हर छूटे महीने पर थोड़ा जुर्माना लेता है। लगातार कई किस्तें छूटें तो RD बंद करके सिर्फ़ पूरे हुए समय का ब्याज दे सकता है।'),
               (f'क्या {n} RD के ब्याज पर टैक्स लगता है?', 'हाँ, स्लैब के हिसाब से। बैंक से साल में ब्याज (FD और RD मिलाकर) ₹50,000 या वरिष्ठ नागरिकों के लिए ₹1 लाख से ज़्यादा हो तो 10% TDS कटता है।'),
               ('क्या RD समय से पहले बंद कर सकते हैं?', 'हाँ। बैंक आम तौर पर पूरे हुए समय की दर में से लगभग 1% घटाकर ब्याज देते हैं। कई बैंक बंद करने के बजाय RD पर लोन भी देते हैं।')],
        'bn': [(f'{n} RD-তে মাসে ₹5,000 করে 5 বছরে কত হবে?', f'বছরে {r}%, ত্রৈমাসিক চক্রবৃদ্ধিতে প্রায় {ex["m"]} (₹3 লাখ জমায় {ex["i"]} সুদ)। প্রবীণ নাগরিক {r + .5:.2f}%-এ প্রায় {ex["ms"]}। সঠিক অঙ্কের জন্য ব্যাংকের আজকের হার ওপরে বসান।'),
               (f'{n} RD-তে কমপক্ষে কত জমা দিতে হয়?', 'ব্যাংক সাধারণত ছোট মাসিক কিস্তি নেয়, প্রায়ই ₹100–₹1,000 থেকে, ₹100-র গুণিতকে। এখনকার ন্যূনতম টাকা ব্যাংকে জেনে নিন।'),
               ('RD-র কিস্তি বাদ গেলে কী হয়?', 'ব্যাংক সাধারণত প্রতি বাদ যাওয়া মাসে সামান্য জরিমানা নেয়। পরপর কয়েকটা কিস্তি বাদ গেলে RD বন্ধ করে শুধু পূর্ণ সময়ের সুদ দিতে পারে।'),
               (f'{n} RD-র সুদে কি কর লাগে?', 'হ্যাঁ, স্ল্যাব অনুযায়ী। ব্যাংক থেকে বছরে সুদ (FD আর RD মিলিয়ে) ₹50,000 বা প্রবীণদের ₹1 লাখ ছাড়ালে 10% TDS কাটে।'),
               ('মেয়াদের আগে কি RD বন্ধ করা যায়?', 'হ্যাঁ। ব্যাংক সাধারণত পূর্ণ সময়ের হার থেকে প্রায় 1% কেটে সুদ দেয়। অনেক ব্যাংক বন্ধ না করে RD-র ওপর ঋণও দেয়।')],
    }[lang]
    return dict(lang=lang, alternates=ALL, slug=f'{key}-rd-calculator', image=f'https://nivesguru.in/res/meta/{key}-rd-calculator.png',
                title=L(lang, f'{n} RD Calculator 2026: Recurring Deposit Maturity & Interest | Nivesguru', f'{n} RD कैलकुलेटर 2026: रेकरिंग डिपॉज़िट मैच्योरिटी और ब्याज | Nivesguru', f'{n} RD ক্যালকুলেটর 2026: রেকারিং ডিপোজিটের ম্যাচিউরিটি আর সুদ | Nivesguru'),
                description=L(lang, f'{n} recurring deposit calculator: maturity amount and interest for any monthly instalment, with quarterly compounding, the senior-citizen rate and a TDS check.',
                              f'{n} रेकरिंग डिपॉज़िट कैलकुलेटर: किसी भी मासिक किस्त पर मैच्योरिटी राशि और ब्याज, तिमाही चक्रवृद्धि, वरिष्ठ नागरिक दर और TDS जाँच के साथ।',
                              f'{n} রেকারিং ডিপোজিট ক্যালকুলেটর: যেকোনো মাসিক কিস্তিতে ম্যাচিউরিটির টাকা আর সুদ, ত্রৈমাসিক চক্রবৃদ্ধি, প্রবীণ নাগরিকের হার আর TDS যাচাই সহ।'),
                app_name=L(lang, f'{n} RD Calculator', f'{n} RD कैलकुलेटर', f'{n} RD ক্যালকুলেটর'),
                h1=L(lang, f'{n} RD Calculator', f'{n} RD कैलकुलेटर', f'{n} RD ক্যালকুলেটর'),
                crumb=f'{n} RD',
                tagline=L(lang, 'Monthly instalments · quarterly compounding · senior citizen +0.50% · TDS check', 'मासिक किस्त · तिमाही चक्रवृद्धि · वरिष्ठ नागरिक +0.50% · TDS जाँच', 'মাসিক কিস্তি · ত্রৈমাসিক চক্রবৃদ্ধি · প্রবীণ নাগরিক +0.50% · TDS যাচাই'),
                basis=L(lang, 'Enter the bank\'s current rate; TDS limits for FY 2026-27', 'बैंक की आज की दर डालें; FY 2026-27 की TDS सीमा', 'ব্যাংকের আজকের হার বসান; FY 2026-27-এর TDS সীমা'),
                form=form, result=result, script=script, content=content, faqs=faqs)


if __name__ == '__main__':
    for k in BANKS:
        for lang in ALL:
            p = rd_page(k, lang); page(p); print('built', lang, p['slug'])
