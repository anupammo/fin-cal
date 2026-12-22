"""FD calculators for HDFC, ICICI, Axis, Kotak, Canara and IDBI Bank, in English, Hindi and Bengali.

Like the existing SBI/PNB/BoB/BoI/UBI pages, no exact current rate is quoted: the calculator starts from a typical
figure and every page asks the reader to enter the rate from the bank's own rate card. Worked examples are computed
here so the text matches the calculator.

    cd tools/page-generator && NG_DATE=2026-12-22 python3 p_bankfd.py
"""
import json
from base import field, check, page

ALL = ['en', 'hi', 'bn']


def L(lang, en, hi, bn):
    return {'en': en, 'hi': hi, 'bn': bn}[lang]


def inr(x):
    s = str(int(round(x)))
    if len(s) <= 3:
        return '₹' + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return '₹' + ','.join(parts + [tail])


def fd(P, r, y):
    return P * (1 + r / 400) ** (4 * y)


BANKS = {
    'hdfc': dict(n='HDFC Bank', kind='private', app='HDFC Bank MobileBanking', rate=6.5,
                 en='HDFC Bank, headquartered in Mumbai, is India\'s largest private-sector bank. Its parent, the housing finance company HDFC Ltd, merged into it in July 2023.',
                 hi='HDFC बैंक, जिसका मुख्यालय मुंबई में है, देश का सबसे बड़ा प्राइवेट बैंक है। जुलाई 2023 में इसकी पेरेंट हाउसिंग फ़ाइनेंस कंपनी HDFC लिमिटेड इसमें मिल गई।',
                 bn='HDFC ব্যাংক, যার সদর দফতর মুম্বইয়ে, দেশের সবচেয়ে বড় বেসরকারি ব্যাংক। জুলাই 2023-এ এর মূল সংস্থা, গৃহঋণ সংস্থা HDFC লিমিটেড, এর সঙ্গে মিশে যায়।'),
    'icici': dict(n='ICICI Bank', kind='private', app='iMobile', rate=6.5,
                  en='ICICI Bank is India\'s second-largest private-sector bank, headquartered in Mumbai, with a large branch and ATM network and strong digital banking.',
                  hi='ICICI बैंक देश का दूसरा सबसे बड़ा प्राइवेट बैंक है, मुख्यालय मुंबई में, बड़ा शाखा और ATM नेटवर्क और मज़बूत डिजिटल बैंकिंग।',
                  bn='ICICI ব্যাংক দেশের দ্বিতীয় বৃহত্তম বেসরকারি ব্যাংক, সদর দফতর মুম্বইয়ে, বড় শাখা আর ATM নেটওয়ার্ক আর জোরালো ডিজিটাল ব্যাংকিং।'),
    'axis': dict(n='Axis Bank', kind='private', app='Axis Mobile', rate=6.6,
                 en='Axis Bank is a large private-sector bank headquartered in Mumbai. In March 2023 it took over Citibank\'s consumer banking business in India, so former Citi customers now bank with Axis.',
                 hi='एक्सिस बैंक मुंबई में मुख्यालय वाला बड़ा प्राइवेट बैंक है। मार्च 2023 में इसने भारत में सिटीबैंक का कंज़्यूमर बैंकिंग कारोबार ले लिया, इसलिए सिटी के पुराने ग्राहक अब एक्सिस के ग्राहक हैं।',
                 bn='অ্যাক্সিস ব্যাংক মুম্বইয়ে সদর দফতরের বড় বেসরকারি ব্যাংক। মার্চ 2023-এ এটি ভারতে সিটিব্যাংকের গ্রাহক ব্যাংকিং ব্যবসা নিয়ে নেয়, তাই সিটির পুরনো গ্রাহকরা এখন অ্যাক্সিসের গ্রাহক।'),
    'kotak': dict(n='Kotak Mahindra Bank', kind='private', app='Kotak Mobile Banking', rate=6.6,
                  en='Kotak Mahindra Bank is a private-sector bank headquartered in Mumbai. ING Vysya Bank merged into it in 2015, and its zero-balance "811" account is opened fully online.',
                  hi='कोटक महिंद्रा बैंक मुंबई में मुख्यालय वाला प्राइवेट बैंक है। 2015 में ING वैश्य बैंक इसमें मिला, और इसका ज़ीरो-बैलेंस "811" खाता पूरी तरह ऑनलाइन खुलता है।',
                  bn='কোটাক মাহিন্দ্রা ব্যাংক মুম্বইয়ে সদর দফতরের বেসরকারি ব্যাংক। 2015-এ ING বৈশ্য ব্যাংক এর সঙ্গে মিশেছে, আর এর জিরো-ব্যালান্স "811" অ্যাকাউন্ট পুরো অনলাইনে খোলা যায়।'),
    'canara': dict(n='Canara Bank', kind='public', app='Canara ai1', rate=6.5,
                   en='Canara Bank is a public-sector bank headquartered in Bengaluru. Syndicate Bank merged into it in April 2020, so former Syndicate Bank deposits are now Canara Bank deposits.',
                   hi='केनरा बैंक बेंगलुरु में मुख्यालय वाला सरकारी बैंक है। अप्रैल 2020 में सिंडिकेट बैंक इसमें मिल गया, इसलिए सिंडिकेट बैंक की पुरानी जमा अब केनरा बैंक में है।',
                   bn='কানাড়া ব্যাংক বেঙ্গালুরুতে সদর দফতরের সরকারি ব্যাংক। এপ্রিল 2020-তে সিন্ডিকেট ব্যাংক এর সঙ্গে মিশে যায়, তাই সিন্ডিকেট ব্যাংকের পুরনো জমা এখন কানাড়া ব্যাংকে।'),
    'idbi': dict(n='IDBI Bank', kind='idbi', app='IDBI Bank GO Mobile+', rate=6.5,
                 en='IDBI Bank, headquartered in Mumbai, began as a government development finance institution. LIC and the Government of India together own most of it, and RBI classifies it as a private-sector bank.',
                 hi='IDBI बैंक, मुख्यालय मुंबई, एक सरकारी विकास वित्त संस्था के रूप में शुरू हुआ। इसका ज़्यादातर हिस्सा LIC और भारत सरकार के पास है, और RBI इसे प्राइवेट सेक्टर बैंक मानता है।',
                 bn='IDBI ব্যাংক, সদর দফতর মুম্বই, সরকারি উন্নয়ন অর্থ সংস্থা হিসেবে শুরু হয়েছিল। এর বেশিরভাগ অংশ LIC আর ভারত সরকারের হাতে, আর RBI এটিকে বেসরকারি ব্যাংক হিসেবে গণ্য করে।'),
}

SCRIPT = r'''        function calc() {
            var f = NG.inr, P = NG.val('amt'), sen = document.getElementById('sen').checked, r = NG.val('rate') + (sen ? 0.5 : 0),
                y = NG.val('yrs') + NG.val('mths') / 12;
            if (!P || !y) return;
            var M = y < 0.5 ? P * (1 + r / 100 * y) : P * Math.pow(1 + r / 400, 4 * y), I = M - P;
            NG.setText('mat', f(M)); NG.setText('int', f(I)); NG.setText('rUsed', r.toFixed(2) + '%');
            NG.setText('yld', ((Math.pow(1 + r / 400, 4) - 1) * 100).toFixed(2) + '%');
            NG.setText('mPay', f(P * (Math.pow(1 + r / 400, 1 / 3) - 1))); NG.setText('qPay', f(P * r / 400));
            var lim = sen ? 100000 : 50000, yearly = I / Math.max(y, 1);
            NG.setText('tds', yearly > lim ? T.tds.replace('{x}', f(yearly * 0.1)).replace('{l}', f(lim)) : T.notds.replace('{l}', f(lim)));
            var t = M; document.getElementById('b1').style.width = P / t * 100 + '%'; document.getElementById('b2').style.width = I / t * 100 + '%';
        }
        NG.bind(calc);'''


def fd_page(key, lang):
    b = BANKS[key]; n = b['n']; r = b['rate']
    P, Y = 500000, 3
    M = fd(P, r, Y); Ms = fd(P, r + .5, Y); M5 = fd(150000, r, 5)
    ex = dict(m=inr(M), i=inr(M - P), ms=inr(Ms), is_=inr(Ms - P), m5=inr(M5), mp=inr(P * ((1 + r / 400) ** (1 / 3) - 1)))
    T = dict(tds=L(lang, 'About {x} a year may be deducted as TDS (10%) because interest crosses {l} a year. Submit Form 15G/15H if your total income is below the taxable limit.',
                   'ब्याज साल में {l} से ज़्यादा है, इसलिए लगभग {x} सालाना TDS (10%) कट सकता है। कुल आय टैक्स सीमा से कम हो तो फ़ॉर्म 15G/15H जमा करें।',
                   'সুদ বছরে {l}-এর বেশি, তাই বছরে প্রায় {x} TDS (10%) কাটতে পারে। মোট আয় করসীমার নিচে হলে ফর্ম 15G/15H জমা দিন।'),
             notds=L(lang, 'No TDS: interest stays under {l} a year from this bank. It is still taxable income.',
                     'TDS नहीं कटेगा: इस बैंक से ब्याज साल में {l} से कम है। फिर भी यह टैक्सेबल आय है।',
                     'TDS কাটবে না: এই ব্যাংক থেকে সুদ বছরে {l}-এর কম। তবু এটা করযোগ্য আয়।'))
    form = (field('amt', L(lang, 'Deposit amount', 'जमा राशि', 'জমার পরিমাণ'), P, 1000, 10000000, 1000)
            + field('rate', L(lang, f'{n} FD interest rate (from the bank\'s rate card)', f'{n} FD ब्याज दर (बैंक के रेट कार्ड से)', f'{n} FD সুদের হার (ব্যাংকের রেট কার্ড থেকে)'), r, 3, 9, 0.05, prefix='', suffix='%',
                    help=L(lang, f'Starts at a typical {r}%. Enter the rate {n} shows today for your tenure.', f'शुरुआत में आम {r}% है। अपनी अवधि के लिए {n} की आज की दर डालें।', f'শুরুতে সাধারণ {r}%। আপনার মেয়াদের জন্য {n}-এর আজকের হার বসান।'))
            + field('yrs', L(lang, 'Years', 'साल', 'বছর'), Y, 0, 10, 1, prefix='', suffix=L(lang, 'years', 'साल', 'বছর'))
            + field('mths', L(lang, 'Extra months', 'अतिरिक्त महीने', 'অতিরিক্ত মাস'), 0, 0, 11, 1, prefix='', suffix=L(lang, 'months', 'महीने', 'মাস'), slider=False)
            + check('sen', L(lang, 'Senior citizen (60+): add 0.50%', 'वरिष्ठ नागरिक (60+): 0.50% ज़्यादा', 'প্রবীণ নাগরিক (60+): 0.50% বেশি'), False))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, f'Your {n} FD', f'आपकी {n} FD', f'আপনার {n} FD')}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'Maturity amount', 'मैच्योरिटी राशि', 'ম্যাচিউরিটির টাকা')}</small><span class="ng-big" id="mat">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Interest earned', 'कुल ब्याज', 'মোট সুদ')}</small><b id="int">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Rate used / yearly yield', 'लगाई गई दर / सालाना यील्ड', 'ধরা হার / বার্ষিক ইল্ড')}</small><b><span id="rUsed">–</span> / <span id="yld">–</span></b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Monthly payout option', 'मासिक ब्याज विकल्प', 'মাসিক সুদের বিকল্প')}</small><b id="mPay">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Quarterly payout option', 'तिमाही ब्याज विकल्प', 'ত্রৈমাসিক সুদের বিকল্প')}</small><b id="qPay">–</b></div></div>
                                </div>
                                <div class="ng-bar mb-1"><span id="b1" style="background:#03a9f4"></span><span id="b2" style="background:#00c853"></span></div>
                                <div class="ng-legend small mb-3"><span style="background:#03a9f4"></span>{L(lang, 'Deposit', 'जमा', 'জমা')} &nbsp;<span style="background:#00c853"></span>{L(lang, 'Interest', 'ब्याज', 'সুদ')}</div>
                                <p class="small mb-0" id="tds"></p>'''
    script = 'var T = ' + json.dumps(T, ensure_ascii=False) + ';\n' + SCRIPT
    pub = b['kind'] == 'public'
    pre = '' if lang == 'en' else f'/{lang}/'
    others = [k for k in BANKS if k != key]
    olinks = ' · '.join(f'<a href="{pre}{k}-fd-calculator">{BANKS[k]["n"]} FD</a>' for k in others)
    olinks += f' · <a href="{pre}sbi-fd-calculator">SBI FD</a> · <a href="{pre}fixed-deposit-fd-calculator">' + L(lang, 'FD calculator', 'FD कैलकुलेटर', 'FD ক্যালকুলেটর') + '</a>'
    content = {
        'en': f'''                    <h2>About {n} fixed deposits</h2>
                    <p>{b['en']}</p>
                    <ul>
                        <li><b>Tenure:</b> 7 days to 10 years. Interest is compounded every quarter on cumulative FDs; deposits under 6 months earn simple interest.</li>
                        <li><b>Senior citizens</b> (60 and above) usually get about 0.50% a year more.</li>
                        <li><b>Payout:</b> cumulative (paid at maturity) or monthly / quarterly interest. Monthly payout is slightly lower because it is paid out before it can compound.</li>
                        <li><b>Tax-saver FD:</b> 5-year lock-in, up to ₹1.5 lakh a year deductible under 80C in the old tax regime only.</li>
                        <li><b>Breaking an FD early</b> usually costs 0.50–1% of the rate; tax-saver FDs cannot be broken before 5 years.</li>
                        <li><b>Safety:</b> deposits are insured by DICGC up to ₹5 lakh per depositor across all accounts in {n}{' — and as a public-sector bank it is government-owned' if pub else ''}.</li>
                        <li>Open or renew online in the <b>{b['app']}</b> app or net banking, or at any branch.</li>
                    </ul>
                    <h2>How the maturity amount is calculated</h2>
                    <p class="ng-formula">Maturity = P × (1 + r ÷ 400)<sup>4 × years</sup><br>P = deposit, r = yearly rate in %</p>
                    <p><b>Example:</b> ₹5 lakh for 3 years at {r}% grows to about <b>{ex['m']}</b> ({ex['i']} interest). A senior citizen at
                        {r + .5:.2f}% gets about {ex['ms']}. A ₹1.5 lakh tax-saver FD for 5 years at {r}% becomes about {ex['m5']}.
                        With the monthly payout option, ₹5 lakh at {r}% pays about {ex['mp']} a month.</p>
                    <p><b>Rates change often.</b> Check the current {n} rate card for your exact tenure and type the rate above; this
                        calculator does not fetch live rates.</p>
                    <h2>Tax and TDS on {n} FD interest</h2>
                    <p>FD interest is added to your income and taxed at your slab rate in both regimes. The bank deducts 10% TDS when your
                        interest from it crosses ₹50,000 in a financial year (₹1 lakh for senior citizens), or 20% if it has no PAN. If your
                        total income is below the taxable limit, submit Form 15G (or 15H if 60+) at the start of the year.</p>
                    <h2>Compare with other banks and schemes</h2>
                    <p>{olinks} · <a href="post-office-time-deposit-td-calculator">Post Office time deposit</a> · <a href="senior-citizens-savings-scheme-scss-calculator">SCSS</a></p>
''',
        'hi': f'''                    <h2>{n} FD के बारे में</h2>
                    <p>{b['hi']}</p>
                    <ul>
                        <li><b>अवधि:</b> 7 दिन से 10 साल। क्यूमुलेटिव FD पर ब्याज हर तिमाही जुड़ता है; 6 महीने से कम की जमा पर साधारण ब्याज।</li>
                        <li><b>वरिष्ठ नागरिकों</b> (60+) को आम तौर पर सालाना लगभग 0.50% ज़्यादा मिलता है।</li>
                        <li><b>ब्याज कैसे लें:</b> मैच्योरिटी पर एक साथ, या हर महीने / हर तिमाही। मासिक ब्याज थोड़ा कम बनता है क्योंकि वह चक्रवृद्धि से पहले ही मिल जाता है।</li>
                        <li><b>टैक्स-सेवर FD:</b> 5 साल का लॉक-इन, पुरानी व्यवस्था में 80C में साल में ₹1.5 लाख तक छूट।</li>
                        <li><b>FD समय से पहले तोड़ने</b> पर आम तौर पर दर में 0.50–1% की कटौती; टैक्स-सेवर FD 5 साल से पहले नहीं टूटती।</li>
                        <li><b>सुरक्षा:</b> {n} के सभी खातों को मिलाकर हर जमाकर्ता के ₹5 लाख तक DICGC बीमा{' — और यह सरकारी बैंक है' if pub else ''}।</li>
                        <li><b>{b['app']}</b> ऐप, नेट बैंकिंग या किसी भी शाखा से FD खोलें या रिन्यू करें।</li>
                    </ul>
                    <h2>मैच्योरिटी राशि कैसे निकलती है</h2>
                    <p class="ng-formula">मैच्योरिटी = P × (1 + r ÷ 400)<sup>4 × साल</sup><br>P = जमा, r = सालाना दर (%)</p>
                    <p><b>उदाहरण:</b> ₹5 लाख 3 साल के लिए {r}% पर लगभग <b>{ex['m']}</b> बनता है ({ex['i']} ब्याज)। वरिष्ठ नागरिक को {r + .5:.2f}%
                        पर लगभग {ex['ms']}। ₹1.5 लाख की 5 साल की टैक्स-सेवर FD {r}% पर लगभग {ex['m5']} बनती है। मासिक ब्याज विकल्प में
                        ₹5 लाख पर {r}% से हर महीने लगभग {ex['mp']}।</p>
                    <p><b>दरें अक्सर बदलती हैं।</b> अपनी अवधि के लिए {n} का आज का रेट कार्ड देखकर ऊपर दर डालें; यह कैलकुलेटर लाइव दरें नहीं लाता।</p>
                    <h2>{n} FD ब्याज पर टैक्स और TDS</h2>
                    <p>FD का ब्याज आपकी आय में जुड़ता है और दोनों व्यवस्थाओं में स्लैब के हिसाब से टैक्स लगता है। बैंक से साल में ब्याज
                        ₹50,000 (वरिष्ठ नागरिकों के लिए ₹1 लाख) से ज़्यादा हो तो 10% TDS कटता है, PAN न हो तो 20%। कुल आय टैक्स सीमा से कम हो
                        तो साल की शुरुआत में फ़ॉर्म 15G (60+ हों तो 15H) जमा करें।</p>
                    <h2>दूसरे बैंक और योजनाओं से तुलना</h2>
                    <p>{olinks} · <a href="/hi/post-office-time-deposit-td-calculator">पोस्ट ऑफ़िस टाइम डिपॉज़िट</a> · <a href="/hi/senior-citizens-savings-scheme-scss-calculator">SCSS</a></p>
''',
        'bn': f'''                    <h2>{n} FD সম্পর্কে</h2>
                    <p>{b['bn']}</p>
                    <ul>
                        <li><b>মেয়াদ:</b> 7 দিন থেকে 10 বছর। কিউমুলেটিভ FD-তে সুদ প্রতি ত্রৈমাসিকে যোগ হয়; 6 মাসের কম জমায় সরল সুদ।</li>
                        <li><b>প্রবীণ নাগরিকরা</b> (60+) সাধারণত বছরে প্রায় 0.50% বেশি পান।</li>
                        <li><b>সুদ কীভাবে নেবেন:</b> ম্যাচিউরিটিতে একসঙ্গে, বা প্রতি মাসে / প্রতি ত্রৈমাসিকে। মাসিক সুদ একটু কম হয় কারণ চক্রবৃদ্ধির আগেই তা দিয়ে দেওয়া হয়।</li>
                        <li><b>ট্যাক্স-সেভার FD:</b> 5 বছরের লক-ইন, পুরনো ব্যবস্থায় 80C-তে বছরে ₹1.5 লাখ পর্যন্ত ছাড়।</li>
                        <li><b>মেয়াদের আগে FD ভাঙলে</b> সাধারণত হারে 0.50–1% কাটা যায়; ট্যাক্স-সেভার FD 5 বছরের আগে ভাঙা যায় না।</li>
                        <li><b>নিরাপত্তা:</b> {n}-এর সব অ্যাকাউন্ট মিলিয়ে প্রতি জমাকারীর ₹5 লাখ পর্যন্ত DICGC বিমা{' — আর এটি সরকারি ব্যাংক' if pub else ''}।</li>
                        <li><b>{b['app']}</b> অ্যাপ, নেট ব্যাংকিং বা যেকোনো শাখা থেকে FD খুলুন বা নবীকরণ করুন।</li>
                    </ul>
                    <h2>ম্যাচিউরিটির টাকা কীভাবে হিসাব হয়</h2>
                    <p class="ng-formula">ম্যাচিউরিটি = P × (1 + r ÷ 400)<sup>4 × বছর</sup><br>P = জমা, r = বার্ষিক হার (%)</p>
                    <p><b>উদাহরণ:</b> ₹5 লাখ 3 বছরে {r}%-এ প্রায় <b>{ex['m']}</b> হয় ({ex['i']} সুদ)। প্রবীণ নাগরিক {r + .5:.2f}%-এ পাবেন প্রায়
                        {ex['ms']}। ₹1.5 লাখের 5 বছরের ট্যাক্স-সেভার FD {r}%-এ প্রায় {ex['m5']} হয়। মাসিক সুদের বিকল্পে ₹5 লাখে {r}%-এ মাসে
                        প্রায় {ex['mp']}।</p>
                    <p><b>হার প্রায়ই বদলায়।</b> আপনার মেয়াদের জন্য {n}-এর আজকের রেট কার্ড দেখে ওপরে হার বসান; এই ক্যালকুলেটর লাইভ হার আনে না।</p>
                    <h2>{n} FD-র সুদে কর আর TDS</h2>
                    <p>FD-র সুদ আপনার আয়ে যোগ হয় আর দুই ব্যবস্থাতেই স্ল্যাব অনুযায়ী কর লাগে। ব্যাংক থেকে বছরে সুদ ₹50,000 (প্রবীণদের
                        ₹1 লাখ) ছাড়ালে 10% TDS কাটে, PAN না থাকলে 20%। মোট আয় করসীমার নিচে হলে বছরের শুরুতে ফর্ম 15G (60+ হলে 15H) জমা দিন।</p>
                    <h2>অন্য ব্যাংক আর প্রকল্পের সঙ্গে তুলনা</h2>
                    <p>{olinks} · <a href="/bn/post-office-time-deposit-td-calculator">পোস্ট অফিস টাইম ডিপোজিট</a> · <a href="/bn/senior-citizens-savings-scheme-scss-calculator">SCSS</a></p>
''',
    }[lang]
    faqs = {
        'en': [(f'How much will ₹5 lakh become in a {n} FD for 3 years?', f'At {r}% a year, compounded quarterly, about {ex["m"]}. A senior citizen at {r + .5:.2f}% gets about {ex["ms"]}. Enter the bank\'s current rate above for an exact figure.'),
               (f'Does {n} give a higher FD rate to senior citizens?', 'Yes, residents aged 60 or more usually get about 0.50% a year extra. Tick the senior-citizen box to add it.'),
               (f'Is {n} FD interest taxable?', 'Yes. It is taxed at your slab rate. TDS of 10% applies when the bank pays you more than ₹50,000 of interest in a year (₹1 lakh for senior citizens).'),
               (f'Is money in a {n} FD safe?', f'Deposits in {n} are insured by DICGC up to ₹5 lakh per depositor (principal and interest together) across all your accounts in the bank.'),
               ('Can I break an FD before maturity?', 'Yes, except tax-saver FDs. Banks usually pay the rate for the period the money actually stayed, minus a 0.50–1% penalty.')],
        'hi': [(f'{n} FD में ₹5 लाख 3 साल में कितने बनेंगे?', f'{r}% सालाना, तिमाही चक्रवृद्धि पर लगभग {ex["m"]}। वरिष्ठ नागरिक को {r + .5:.2f}% पर लगभग {ex["ms"]}। सही आँकड़े के लिए बैंक की आज की दर ऊपर डालें।'),
               (f'क्या {n} वरिष्ठ नागरिकों को ज़्यादा ब्याज देता है?', 'हाँ, 60 या ज़्यादा उम्र के निवासियों को आम तौर पर सालाना लगभग 0.50% ज़्यादा मिलता है। इसे जोड़ने के लिए वरिष्ठ नागरिक वाला बटन चालू करें।'),
               (f'क्या {n} FD के ब्याज पर टैक्स लगता है?', 'हाँ, स्लैब के हिसाब से। बैंक से साल में ₹50,000 (वरिष्ठ नागरिकों के लिए ₹1 लाख) से ज़्यादा ब्याज पर 10% TDS कटता है।'),
               (f'क्या {n} FD में पैसा सुरक्षित है?', f'{n} में आपके सभी खातों को मिलाकर ₹5 लाख तक (मूलधन और ब्याज मिलाकर) DICGC बीमा है।'),
               ('क्या FD समय से पहले तोड़ सकते हैं?', 'हाँ, टैक्स-सेवर FD छोड़कर। बैंक आम तौर पर जितने समय पैसा रहा उसकी दर में से 0.50–1% काटकर ब्याज देते हैं।')],
        'bn': [(f'{n} FD-তে ₹5 লাখ 3 বছরে কত হবে?', f'বছরে {r}%, ত্রৈমাসিক চক্রবৃদ্ধিতে প্রায় {ex["m"]}। প্রবীণ নাগরিক {r + .5:.2f}%-এ প্রায় {ex["ms"]}। সঠিক অঙ্কের জন্য ব্যাংকের আজকের হার ওপরে বসান।'),
               (f'{n} কি প্রবীণ নাগরিকদের বেশি সুদ দেয়?', 'হ্যাঁ, 60 বা বেশি বয়সের নিবাসীরা সাধারণত বছরে প্রায় 0.50% বেশি পান। যোগ করতে প্রবীণ নাগরিকের বোতামটি চালু করুন।'),
               (f'{n} FD-র সুদে কি কর লাগে?', 'হ্যাঁ, স্ল্যাব অনুযায়ী। ব্যাংক থেকে বছরে ₹50,000 (প্রবীণদের ₹1 লাখ)-এর বেশি সুদে 10% TDS কাটে।'),
               (f'{n} FD-তে টাকা কি নিরাপদ?', f'{n}-এ আপনার সব অ্যাকাউন্ট মিলিয়ে ₹5 লাখ পর্যন্ত (আসল আর সুদ মিলিয়ে) DICGC বিমা আছে।'),
               ('মেয়াদের আগে কি FD ভাঙা যায়?', 'হ্যাঁ, ট্যাক্স-সেভার FD ছাড়া। ব্যাংক সাধারণত যতদিন টাকা ছিল সেই হার থেকে 0.50–1% কেটে সুদ দেয়।')],
    }[lang]
    return dict(lang=lang, alternates=ALL, slug=f'{key}-fd-calculator', image=f'https://nivesguru.in/res/meta/{key}-fd-calculator.png',
                title=L(lang, f'{n} FD Calculator 2026: Maturity, Interest & Senior Citizen Rate | Nivesguru', f'{n} FD कैलकुलेटर 2026: मैच्योरिटी, ब्याज और वरिष्ठ नागरिक दर | Nivesguru', f'{n} FD ক্যালকুলেটর 2026: ম্যাচিউরিটি, সুদ আর প্রবীণ নাগরিকের হার | Nivesguru'),
                description=L(lang, f'{n} fixed deposit calculator: maturity amount, interest, monthly or quarterly payout, senior-citizen rate and TDS, with quarterly compounding.',
                              f'{n} फ़िक्स्ड डिपॉज़िट कैलकुलेटर: मैच्योरिटी राशि, ब्याज, मासिक या तिमाही ब्याज, वरिष्ठ नागरिक दर और TDS, तिमाही चक्रवृद्धि के साथ।',
                              f'{n} ফিক্সড ডিপোজিট ক্যালকুলেটর: ম্যাচিউরিটির টাকা, সুদ, মাসিক বা ত্রৈমাসিক সুদ, প্রবীণ নাগরিকের হার আর TDS, ত্রৈমাসিক চক্রবৃদ্ধি সহ।'),
                app_name=L(lang, f'{n} FD Calculator', f'{n} FD कैलकुलेटर', f'{n} FD ক্যালকুলেটর'),
                h1=L(lang, f'{n} FD Calculator', f'{n} FD कैलकुलेटर', f'{n} FD ক্যালকুলেটর'),
                crumb=L(lang, f'{n} FD', f'{n} FD', f'{n} FD'),
                tagline=L(lang, 'Quarterly compounding · senior citizen +0.50% · monthly or quarterly payout · TDS check', 'तिमाही चक्रवृद्धि · वरिष्ठ नागरिक +0.50% · मासिक या तिमाही ब्याज · TDS जाँच', 'ত্রৈমাসিক চক্রবৃদ্ধি · প্রবীণ নাগরিক +0.50% · মাসিক বা ত্রৈমাসিক সুদ · TDS যাচাই'),
                basis=L(lang, 'Enter the bank\'s current rate; TDS limits for FY 2026-27', 'बैंक की आज की दर डालें; FY 2026-27 की TDS सीमा', 'ব্যাংকের আজকের হার বসান; FY 2026-27-এর TDS সীমা'),
                form=form, result=result, script=script, content=content, faqs=faqs)


if __name__ == '__main__':
    for k in BANKS:
        for lang in ALL:
            p = fd_page(k, lang); page(p); print('built', lang, p['slug'])
