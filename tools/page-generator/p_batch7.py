"""Batch 7: car loan EMI, personal loan EMI, DA / 8th Pay Commission salary and leave encashment calculators,
each in English, Hindi and Bengali. Worked examples are computed here so the text always matches the calculator.

    cd tools/page-generator && NG_DATE=2026-12-22 python3 p_batch7.py en && NG_DATE=2026-12-31 python3 p_batch7.py hi bn

The Hindi and Bengali pages also get the worked tables, rules and FAQs that loan_deep.py and misc_deep.py add to the
English pages (same figures; see batch7_hibn.py). English output is unchanged by that.
"""
import json, sys
from base import field, select, page
import batch7_hibn as H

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
    return '₹' + ','.join(parts) + ',' + tail


def emi(p, r, n):
    i = r / 1200
    return p * i * (1 + i) ** n / ((1 + i) ** n - 1) if i else p / n


def rel(lang, items):
    pre = '' if lang == 'en' else f'/{lang}/'
    return ' · '.join(f'<a href="{pre}{s}">{t}</a>' for s, t in items)


# ---------------------------------------------------------------- loans
LOAN_SCRIPT = r'''        function calc() {
            var price = NG.val('amt'), down = NG.val('down'), p = Math.max(price - down, 0), i = NG.val('rate') / 1200,
                n = Math.round(NG.val('yrs') * 12), fee = p * NG.val('fee') / 100 * 1.18;
            if (!p || !n) { NG.setText('emi', '–'); return; }
            var e = i ? p * i * Math.pow(1 + i, n) / (Math.pow(1 + i, n) - 1) : p / n, int = e * n - p;
            NG.setText('emi', NG.inr(e)); NG.setText('loan', NG.inr(p)); NG.setText('int', NG.inr(int));
            NG.setText('feeOut', NG.inr(fee)); NG.setText('tot', NG.inr(p + int + fee));
            var t = p + int; document.getElementById('b1').style.width = p / t * 100 + '%'; document.getElementById('b2').style.width = int / t * 100 + '%';
            var rows = '', b = p;
            for (var y = 1; y <= Math.ceil(n / 12); y++) { var yp = 0, yi = 0;
                for (var m = 0; m < 12 && b > 0.5; m++) { var it = b * i, pr = Math.min(e - it, b); b -= pr; yp += pr; yi += it; }
                rows += '<tr><td>' + y + '</td><td class="text-end">' + NG.inr(yp) + '</td><td class="text-end">' + NG.inr(yi) + '</td><td class="text-end">' + NG.inr(Math.max(b, 0)) + '</td></tr>'; }
            NG.setHTML('yearRows', rows);
            var cmp = ''; [-1, 0, 1].forEach(function (d) { var j = (NG.val('rate') + d) / 1200, ee = j ? p * j * Math.pow(1 + j, n) / (Math.pow(1 + j, n) - 1) : p / n;
                cmp += '<tr' + (d === 0 ? ' class="fw-semibold"' : '') + '><td>' + (NG.val('rate') + d).toFixed(2) + '%</td><td class="text-end">' + NG.inr(ee) + '</td><td class="text-end">' + NG.inr(ee * n - p) + '</td></tr>'; });
            NG.setHTML('cmpRows', cmp);
        }
        NG.bind(calc);'''


def loan_result(lang, what):
    return f'''                                <h2 class="h5 mb-3">{what}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'Monthly EMI', 'मासिक EMI', 'মাসিক EMI')}</small><span class="ng-big" id="emi">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Loan amount', 'लोन राशि', 'ঋণের পরিমাণ')}</small><b id="loan">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Total interest', 'कुल ब्याज', 'মোট সুদ')}</small><b id="int">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Processing fee + 18% GST', 'प्रोसेसिंग फ़ीस + 18% GST', 'প্রসেসিং ফি + 18% GST')}</small><b id="feeOut">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Total cost of the loan', 'लोन की कुल लागत', 'ঋণের মোট খরচ')}</small><b id="tot">–</b></div></div>
                                </div>
                                <div class="ng-bar mb-1"><span id="b1" style="background:#03a9f4"></span><span id="b2" style="background:#f50057"></span></div>
                                <div class="ng-legend small mb-3"><span style="background:#03a9f4"></span>{L(lang, 'Principal', 'मूलधन', 'আসল')} &nbsp;<span style="background:#f50057"></span>{L(lang, 'Interest', 'ब्याज', 'সুদ')}</div>
                                <h3 class="h6">{L(lang, 'If the rate is 1% lower or higher', 'अगर दर 1% कम या ज़्यादा हो', 'হার 1% কম বা বেশি হলে')}</h3>
                                <table class="table table-sm ng-table mb-3"><thead><tr><th scope="col">{L(lang, 'Rate', 'दर', 'হার')}</th><th class="text-end" scope="col">EMI</th><th class="text-end" scope="col">{L(lang, 'Total interest', 'कुल ब्याज', 'মোট সুদ')}</th></tr></thead><tbody id="cmpRows"></tbody></table>
                                <details><summary class="fw-semibold">{L(lang, 'Year-by-year schedule', 'साल-दर-साल हिसाब', 'বছর অনুযায়ী হিসাব')}</summary>
                                    <div class="table-responsive mt-2"><table class="table table-sm ng-table">
                                        <thead><tr><th scope="col">{L(lang, 'Year', 'साल', 'বছর')}</th><th class="text-end" scope="col">{L(lang, 'Principal', 'मूलधन', 'আসল')}</th><th class="text-end" scope="col">{L(lang, 'Interest', 'ब्याज', 'সুদ')}</th><th class="text-end" scope="col">{L(lang, 'Balance', 'बाक़ी', 'বাকি')}</th></tr></thead>
                                        <tbody id="yearRows"></tbody></table></div>
                                </details>'''


def car_page(lang):
    P, D, R, N = 1000000, 200000, 9, 60
    e = emi(P - D, R, N); it = e * N - (P - D)
    e7 = emi(P - D, R, 84); it7 = e7 * 84 - (P - D)
    ex = dict(e=inr(e), it=inr(it), e7=inr(e7), it7=inr(it7), d=inr(it7 - it))
    form = (field('amt', L(lang, 'On-road price of the car', 'कार की ऑन-रोड क़ीमत', 'গাড়ির অন-রোড দাম'), P, 200000, 5000000, 50000)
            + field('down', L(lang, 'Down payment', 'डाउन पेमेंट', 'ডাউন পেমেন্ট'), D, 0, 3000000, 10000)
            + field('rate', L(lang, 'Interest rate (yearly)', 'ब्याज दर (सालाना)', 'সুদের হার (বার্ষিক)'), R, 7, 16, 0.05, prefix='', suffix='%')
            + field('yrs', L(lang, 'Tenure', 'अवधि', 'মেয়াদ'), 5, 1, 8, 1, prefix='', suffix=L(lang, 'years', 'साल', 'বছর'))
            + field('fee', L(lang, 'Processing fee', 'प्रोसेसिंग फ़ीस', 'প্রসেসিং ফি'), 0.5, 0, 3, 0.05, prefix='', suffix='%', slider=False))
    content = {
        'en': f'''                    <h2>How car loan EMI is calculated</h2>
                    <p>Banks lend on the on-road price minus your down payment, usually up to 85–100% of the ex-showroom price.
                        The EMI uses the standard reducing-balance formula:</p>
                    <p class="ng-formula">EMI = P × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1)<br>P = loan, r = yearly rate ÷ 12 ÷ 100, n = months</p>
                    <p><b>Example:</b> a ₹10 lakh car with ₹2 lakh down, ₹8 lakh at 9% for 5 years: EMI about <b>{ex['e']}</b>, total
                        interest about {ex['it']}. Stretch it to 7 years and the EMI falls to {ex['e7']}, but interest rises to {ex['it7']}:
                        {ex['d']} more for the same car.</p>
                    <h2>Ways to pay less on a car loan</h2>
                    <ul>
                        <li><b>Put more down.</b> A car loses value fast; borrowing less keeps you from owing more than the car is worth.</li>
                        <li><b>Keep the tenure short.</b> 3–5 years is a sensible limit. The 20/4/10 rule of thumb: 20% down, at most
                            4 years, and all car costs (EMI, fuel, insurance) under 10% of monthly income.</li>
                        <li><b>Compare the full cost</b>, not just the rate: processing fee (with 18% GST), documentation charges and
                            foreclosure charges. Fixed-rate car loans often charge a fee for closing early; the loan agreement states it.</li>
                        <li>A good credit score (750+) usually gets the lowest rate.</li>
                    </ul>
                    <h2>Tax on a car loan</h2>
                    <p>Salaried people get no tax deduction on a personal car loan. A business or professional who uses the car for work
                        can claim the interest and depreciation as business expenses. For an electric vehicle bought on a loan taken
                        between April 2019 and March 2023, Section 80EEB allowed up to ₹1.5 lakh of interest a year.</p>
                    <h2>Related calculators</h2>
                    <p>{rel(lang, [('personal-loan-emi-calculator', 'Personal loan EMI'), ('home-loan-emi-calculator', 'Home loan EMI'), ('emi-calculator-online', 'EMI calculator'), ('salary-calculator', 'In-hand salary')])}</p>
''',
        'hi': f'''                    <h2>कार लोन की EMI कैसे निकलती है</h2>
                    <p>बैंक ऑन-रोड क़ीमत में से आपका डाउन पेमेंट घटाकर लोन देते हैं, आम तौर पर एक्स-शोरूम क़ीमत का 85–100% तक।
                        EMI घटते बैलेंस के सामान्य फ़ॉर्मूले से निकलती है:</p>
                    <p class="ng-formula">EMI = P × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1)<br>P = लोन, r = सालाना दर ÷ 12 ÷ 100, n = महीने</p>
                    <p><b>उदाहरण:</b> ₹10 लाख की कार, ₹2 लाख डाउन पेमेंट, ₹8 लाख का लोन 9% पर 5 साल: EMI लगभग <b>{ex['e']}</b>, कुल ब्याज
                        लगभग {ex['it']}। 7 साल करें तो EMI {ex['e7']} हो जाती है, पर ब्याज बढ़कर {ex['it7']}: उसी कार के लिए {ex['d']} ज़्यादा।</p>
                    <h2>कार लोन सस्ता कैसे पड़े</h2>
                    <ul>
                        <li><b>डाउन पेमेंट ज़्यादा रखें।</b> कार की क़ीमत तेज़ी से घटती है; कम उधार से कार की क़ीमत से ज़्यादा कर्ज़ नहीं रहता।</li>
                        <li><b>अवधि छोटी रखें।</b> 3–5 साल ठीक है। 20/4/10 नियम: 20% डाउन, ज़्यादा से ज़्यादा 4 साल, और कार का पूरा ख़र्च
                            (EMI, पेट्रोल, बीमा) महीने की आमदनी के 10% से कम।</li>
                        <li><b>पूरी लागत देखें</b>, सिर्फ़ ब्याज दर नहीं: प्रोसेसिंग फ़ीस (18% GST के साथ), दस्तावेज़ शुल्क और जल्दी बंद
                            करने का चार्ज। फ़िक्स्ड रेट कार लोन पर अक्सर फ़ोरक्लोज़र चार्ज लगता है; यह लोन एग्रीमेंट में लिखा होता है।</li>
                        <li>अच्छा क्रेडिट स्कोर (750+) हो तो आम तौर पर सबसे कम दर मिलती है।</li>
                    </ul>
                    <h2>कार लोन पर टैक्स</h2>
                    <p>नौकरीपेशा लोगों को निजी कार लोन पर कोई टैक्स छूट नहीं मिलती। कार को काम में लेने वाले व्यापारी या प्रोफ़ेशनल
                        ब्याज और डेप्रिसिएशन को कारोबारी ख़र्च में दिखा सकते हैं।</p>
                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p>{rel(lang, [('personal-loan-emi-calculator', 'पर्सनल लोन EMI'), ('home-loan-emi-calculator', 'होम लोन EMI'), ('emi-calculator-online', 'EMI कैलकुलेटर'), ('salary-calculator', 'इन-हैंड सैलरी')])}</p>
''',
        'bn': f'''                    <h2>গাড়ির ঋণের EMI কীভাবে হিসাব হয়</h2>
                    <p>ব্যাংক অন-রোড দাম থেকে আপনার ডাউন পেমেন্ট বাদ দিয়ে ঋণ দেয়, সাধারণত এক্স-শোরুম দামের 85–100% পর্যন্ত।
                        EMI কমতে-থাকা ব্যালান্সের সাধারণ সূত্রে হয়:</p>
                    <p class="ng-formula">EMI = P × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1)<br>P = ঋণ, r = বার্ষিক হার ÷ 12 ÷ 100, n = মাস</p>
                    <p><b>উদাহরণ:</b> ₹10 লাখের গাড়ি, ₹2 লাখ ডাউন, ₹8 লাখ ঋণ 9%-এ 5 বছর: EMI প্রায় <b>{ex['e']}</b>, মোট সুদ প্রায়
                        {ex['it']}। 7 বছর করলে EMI কমে {ex['e7']}, কিন্তু সুদ বেড়ে {ex['it7']}: একই গাড়ির জন্য {ex['d']} বেশি।</p>
                    <h2>গাড়ির ঋণে কম খরচ করার উপায়</h2>
                    <ul>
                        <li><b>ডাউন পেমেন্ট বেশি দিন।</b> গাড়ির দাম দ্রুত কমে; কম ধার নিলে গাড়ির দামের চেয়ে বেশি দেনা থাকে না।</li>
                        <li><b>মেয়াদ ছোট রাখুন।</b> 3–5 বছর ঠিক আছে। 20/4/10 নিয়ম: 20% ডাউন, সর্বোচ্চ 4 বছর, আর গাড়ির সব খরচ
                            (EMI, জ্বালানি, বিমা) মাসিক আয়ের 10%-এর কম।</li>
                        <li><b>পুরো খরচ দেখুন</b>, শুধু সুদের হার নয়: প্রসেসিং ফি (18% GST সহ), নথির খরচ আর আগে বন্ধ করার চার্জ।
                            ফিক্সড রেটের গাড়ির ঋণে প্রায়ই ফোরক্লোজার চার্জ থাকে; ঋণের চুক্তিতে তা লেখা থাকে।</li>
                        <li>ভালো ক্রেডিট স্কোর (750+) থাকলে সাধারণত সবচেয়ে কম হার মেলে।</li>
                    </ul>
                    <h2>গাড়ির ঋণে কর</h2>
                    <p>চাকরিজীবীরা ব্যক্তিগত গাড়ির ঋণে কোনো করছাড় পান না। ব্যবসা বা পেশার কাজে গাড়ি ব্যবহার করলে সুদ আর অবচয়
                        ব্যবসার খরচ হিসেবে দেখানো যায়।</p>
                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p>{rel(lang, [('personal-loan-emi-calculator', 'পার্সোনাল লোন EMI'), ('home-loan-emi-calculator', 'হোম লোন EMI'), ('emi-calculator-online', 'EMI ক্যালকুলেটর'), ('salary-calculator', 'হাতে-পাওয়া বেতন')])}</p>
''',
    }[lang]
    faqs = {
        'en': [(f'What is the EMI on an ₹8 lakh car loan for 5 years?', f'At 9% a year the EMI is about {ex["e"]} and total interest about {ex["it"]}. Each 1% change in the rate moves the EMI by roughly ₹390.'),
               ('How much down payment should I make on a car?', 'At least 20% of the on-road price is a good rule. It lowers the EMI and interest and keeps the loan below what the car is worth as it loses value.'),
               ('Can I prepay a car loan?', 'Usually yes, often after 6–12 EMIs. Fixed-rate car loans commonly charge a percentage of the outstanding amount for foreclosure; check your loan agreement.'),
               ('Is a 7-year car loan a good idea?', f'It lowers the EMI but costs much more interest: on ₹8 lakh at 9%, about {ex["d"]} more than a 5-year loan, and you may owe more than the car is worth for years.')],
        'hi': [('₹8 लाख के कार लोन की 5 साल की EMI कितनी होगी?', f'9% सालाना पर EMI लगभग {ex["e"]} और कुल ब्याज लगभग {ex["it"]}। दर में 1% के बदलाव से EMI लगभग ₹390 बदलती है।'),
               ('कार पर कितना डाउन पेमेंट करना चाहिए?', 'ऑन-रोड क़ीमत का कम से कम 20% अच्छा नियम है। इससे EMI और ब्याज कम होते हैं और लोन कार की घटती क़ीमत से ऊपर नहीं जाता।'),
               ('क्या कार लोन पहले चुका सकते हैं?', 'आम तौर पर हाँ, अक्सर 6–12 EMI के बाद। फ़िक्स्ड रेट कार लोन पर बचे लोन के कुछ प्रतिशत का फ़ोरक्लोज़र चार्ज लग सकता है; अपना लोन एग्रीमेंट देखें।'),
               ('क्या 7 साल का कार लोन ठीक है?', f'EMI घटती है पर ब्याज बहुत बढ़ता है: ₹8 लाख पर 9% में 5 साल के लोन से लगभग {ex["d"]} ज़्यादा।')],
        'bn': [('₹8 লাখের গাড়ির ঋণে 5 বছরের EMI কত?', f'বছরে 9% হারে EMI প্রায় {ex["e"]} আর মোট সুদ প্রায় {ex["it"]}। হার 1% বদলালে EMI প্রায় ₹390 বদলায়।'),
               ('গাড়িতে কত ডাউন পেমেন্ট দেওয়া উচিত?', 'অন-রোড দামের অন্তত 20% ভালো নিয়ম। এতে EMI আর সুদ কমে, আর ঋণ গাড়ির কমতে-থাকা দামের ওপরে যায় না।'),
               ('গাড়ির ঋণ কি আগে শোধ করা যায়?', 'সাধারণত হ্যাঁ, প্রায়ই 6–12টা EMI-র পরে। ফিক্সড রেটের ঋণে বাকি টাকার কিছু শতাংশ ফোরক্লোজার চার্জ লাগতে পারে; ঋণের চুক্তি দেখুন।'),
               ('7 বছরের গাড়ির ঋণ কি ভালো?', f'EMI কমে কিন্তু সুদ অনেক বাড়ে: ₹8 লাখে 9%-এ 5 বছরের তুলনায় প্রায় {ex["d"]} বেশি।')],
    }[lang]
    if lang != 'en':
        content = H.insert(content, lang, H.car_block(lang))
        content = H.replace(content, L(lang, '', 'कारोबारी ख़र्च में दिखा सकते हैं।</p>', 'ব্যবসার খরচ হিসেবে দেখানো যায়।</p>'),
                            L(lang, '', 'कारोबारी ख़र्च में दिखा सकते हैं।', 'ব্যবসার খরচ হিসেবে দেখানো যায়।') + H.car_tax(lang) + '</p>')
        faqs = faqs + H.car_faq(lang)
    return dict(lang=lang, alternates=ALL, published=H.PUBLISHED, slug='car-loan-emi-calculator', image='https://nivesguru.in/res/meta/car-loan-emi-calculator.png',
                title=L(lang, 'Car Loan EMI Calculator 2027: EMI, Interest & Total Cost | Nivesguru', 'कार लोन EMI कैलकुलेटर 2027: EMI, ब्याज और कुल लागत | Nivesguru', 'গাড়ির ঋণ EMI ক্যালকুলেটর 2027: EMI, সুদ আর মোট খরচ | Nivesguru'),
                description=L(lang, 'Car loan EMI calculator with down payment, processing fee and a year-by-year schedule. See how tenure and rate change your EMI and total interest.',
                              'डाउन पेमेंट, प्रोसेसिंग फ़ीस और साल-दर-साल हिसाब के साथ कार लोन EMI कैलकुलेटर। देखें अवधि और दर से EMI और कुल ब्याज कैसे बदलते हैं।',
                              'ডাউন পেমেন্ট, প্রসেসিং ফি আর বছর-ভিত্তিক হিসাব সহ গাড়ির ঋণের EMI ক্যালকুলেটর। মেয়াদ আর হারে EMI ও মোট সুদ কীভাবে বদলায় দেখুন।'),
                app_name=L(lang, 'Car Loan EMI Calculator', 'कार लोन EMI कैलकुलेटर', 'গাড়ির ঋণ EMI ক্যালকুলেটর'),
                h1=L(lang, 'Car Loan EMI Calculator', 'कार लोन EMI कैलकुलेटर', 'গাড়ির ঋণ (কার লোন) EMI ক্যালকুলেটর'),
                crumb=L(lang, 'Car loan EMI', 'कार लोन EMI', 'কার লোন EMI'),
                tagline=L(lang, 'EMI · total interest · processing fee with GST · year-by-year schedule', 'EMI · कुल ब्याज · GST सहित प्रोसेसिंग फ़ीस · साल-दर-साल हिसाब', 'EMI · মোট সুদ · GST সহ প্রসেসিং ফি · বছর-ভিত্তিক হিসাব'),
                basis=L(lang, 'Reducing-balance EMI; rates as of December 2026', 'घटते बैलेंस पर EMI; दिसंबर 2026 की दरें', 'কমতে-থাকা ব্যালান্সে EMI; ডিসেম্বর 2026-এর হার'),
                form=form, result=loan_result(lang, L(lang, 'Your car loan', 'आपका कार लोन', 'আপনার গাড়ির ঋণ')), script=LOAN_SCRIPT, content=content, faqs=faqs)


def personal_page(lang):
    P, R, N, F = 500000, 12, 36, 2
    e = emi(P, R, N); it = e * N - P; fee = P * F / 100 * 1.18
    e5 = emi(P, R, 60); it5 = e5 * 60 - P
    ex = dict(e=inr(e), it=inr(it), fee=inr(fee), tot=inr(P + it + fee), e5=inr(e5), it5=inr(it5))
    form = (field('amt', L(lang, 'Loan amount', 'लोन राशि', 'ঋণের পরিমাণ'), P, 50000, 4000000, 10000)
            + '        <input type="hidden" id="down" value="0">\n'
            + field('rate', L(lang, 'Interest rate (yearly)', 'ब्याज दर (सालाना)', 'সুদের হার (বার্ষিক)'), R, 9, 30, 0.25, prefix='', suffix='%')
            + field('yrs', L(lang, 'Tenure', 'अवधि', 'মেয়াদ'), 3, 1, 7, 1, prefix='', suffix=L(lang, 'years', 'साल', 'বছর'))
            + field('fee', L(lang, 'Processing fee', 'प्रोसेसिंग फ़ीस', 'প্রসেসিং ফি'), F, 0, 5, 0.25, prefix='', suffix='%', slider=False))
    content = {
        'en': f'''                    <h2>How personal loan EMI is calculated</h2>
                    <p>A personal loan is unsecured, so rates are higher than home or car loans and depend on your credit score, income and
                        employer. The EMI uses the reducing-balance formula, and the
                        processing fee (usually 1–3%, plus 18% GST) is cut from the amount you receive.</p>
                    <p><b>Example:</b> ₹5 lakh at 12% for 3 years: EMI about <b>{ex['e']}</b>, interest about {ex['it']}, fee about
                        {ex['fee']}. Total cost about {ex['tot']}. Over 5 years the EMI drops to {ex['e5']} but interest rises to {ex['it5']}.</p>
                    <h2>Before you take a personal loan</h2>
                    <ul>
                        <li><b>Keep all EMIs under about 40% of take-home pay.</b> Lenders check this, and it keeps the budget safe.</li>
                        <li><b>Compare the APR</b>, not just the headline rate. A low rate with a high fee can cost more.</li>
                        <li><b>Check foreclosure terms.</b> Many lenders allow prepayment after 6–12 EMIs with a charge set in the loan agreement.</li>
                        <li><b>Look at cheaper options first:</b> a loan against FD, gold, PPF or mutual funds, or a top-up on a home loan
                            usually costs less.</li>
                        <li>Avoid unregistered instant-loan apps; borrow only from RBI-regulated banks and NBFCs.</li>
                    </ul>
                    <h2>Tax on personal loans</h2>
                    <p>There is no general deduction. If the money is used to build or buy a house, the interest can count under Section
                        24(b) (old regime); if used in a business, the interest is a business expense.</p>
                    <h2>Related calculators</h2>
                    <p>{rel(lang, [('car-loan-emi-calculator', 'Car loan EMI'), ('home-loan-emi-calculator', 'Home loan EMI'), ('emi-calculator-online', 'EMI calculator'), ('salary-calculator', 'In-hand salary')])}</p>
''',
        'hi': f'''                    <h2>पर्सनल लोन की EMI कैसे निकलती है</h2>
                    <p>{H.PL_BODY_FIX['hi']}</p>
                    <p><b>उदाहरण:</b> ₹5 लाख 12% पर 3 साल: EMI लगभग <b>{ex['e']}</b>, ब्याज लगभग {ex['it']}, फ़ीस लगभग {ex['fee']}।
                        कुल लागत लगभग {ex['tot']}। 5 साल पर EMI {ex['e5']} रह जाती है पर ब्याज {ex['it5']} हो जाता है।</p>
                    <h2>पर्सनल लोन लेने से पहले</h2>
                    <ul>
                        <li><b>सारी EMI मिलाकर हाथ में आने वाली सैलरी के लगभग 40% से कम रखें।</b></li>
                        <li><b>सिर्फ़ ब्याज दर नहीं, पूरी लागत (APR) देखें।</b> कम दर और ज़्यादा फ़ीस महँगी पड़ सकती है।</li>
                        <li><b>फ़ोरक्लोज़र की शर्तें देखें।</b> कई लोन 6–12 EMI के बाद एग्रीमेंट में लिखे चार्ज पर बंद हो सकते हैं।</li>
                        <li><b>पहले सस्ते विकल्प देखें:</b> FD, सोने, PPF या म्यूचुअल फ़ंड पर लोन, या होम लोन टॉप-अप आम तौर पर सस्ते पड़ते हैं।</li>
                        <li>बिना रजिस्ट्रेशन वाले इंस्टेंट लोन ऐप से बचें; सिर्फ़ RBI से नियंत्रित बैंक और NBFC से उधार लें।</li>
                    </ul>
                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p>{rel(lang, [('car-loan-emi-calculator', 'कार लोन EMI'), ('home-loan-emi-calculator', 'होम लोन EMI'), ('emi-calculator-online', 'EMI कैलकुलेटर'), ('salary-calculator', 'इन-हैंड सैलरी')])}</p>
''',
        'bn': f'''                    <h2>পার্সোনাল লোনের EMI কীভাবে হিসাব হয়</h2>
                    <p>{H.PL_BODY_FIX['bn']}</p>
                    <p><b>উদাহরণ:</b> ₹5 লাখ 12%-এ 3 বছর: EMI প্রায় <b>{ex['e']}</b>, সুদ প্রায় {ex['it']}, ফি প্রায় {ex['fee']}।
                        মোট খরচ প্রায় {ex['tot']}। 5 বছরে EMI কমে {ex['e5']} কিন্তু সুদ বেড়ে {ex['it5']}।</p>
                    <h2>পার্সোনাল লোন নেওয়ার আগে</h2>
                    <ul>
                        <li><b>সব EMI মিলিয়ে হাতে-পাওয়া বেতনের প্রায় 40%-এর কম রাখুন।</b></li>
                        <li><b>শুধু সুদের হার নয়, পুরো খরচ (APR) দেখুন।</b> কম হার কিন্তু বেশি ফি হলে খরচ বেশি পড়তে পারে।</li>
                        <li><b>ফোরক্লোজারের শর্ত দেখুন।</b> অনেক ঋণ 6–12টা EMI-র পরে চুক্তিতে লেখা চার্জে বন্ধ করা যায়।</li>
                        <li><b>আগে সস্তা বিকল্প দেখুন:</b> FD, সোনা, PPF বা মিউচুয়াল ফান্ডের ওপর ঋণ, বা হোম লোন টপ-আপ সাধারণত সস্তা।</li>
                        <li>রেজিস্ট্রেশন-হীন ইনস্ট্যান্ট লোন অ্যাপ এড়িয়ে চলুন; শুধু RBI-নিয়ন্ত্রিত ব্যাংক আর NBFC থেকে ধার নিন।</li>
                    </ul>
                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p>{rel(lang, [('car-loan-emi-calculator', 'কার লোন EMI'), ('home-loan-emi-calculator', 'হোম লোন EMI'), ('emi-calculator-online', 'EMI ক্যালকুলেটর'), ('salary-calculator', 'হাতে-পাওয়া বেতন')])}</p>
''',
    }[lang]
    faqs = {
        'en': [('What is the EMI on a ₹5 lakh personal loan for 3 years?', f'At 12% a year the EMI is about {ex["e"]} and total interest about {ex["it"]}. Over 5 years the EMI is about {ex["e5"]}.'),
               ('How is my personal loan interest rate decided?', 'The lender sets it from your credit score, income, employer and existing loans, so rates differ a lot between borrowers and lenders. Get quotes from a few RBI-regulated lenders and compare the APR (rate plus fees), not the headline rate.'),
               ('Is the processing fee included in the EMI?', 'No. It is usually deducted from the loan amount when it is paid out, and 18% GST is charged on it. This calculator adds it to the total cost.'),
               ('Can I close a personal loan early?', 'Most lenders allow it after 6–12 EMIs; a foreclosure charge (a percentage of the outstanding amount) is common on fixed-rate loans. Floating-rate loans to individuals cannot carry a foreclosure charge under RBI rules.')],
        'hi': [('₹5 लाख के पर्सनल लोन की 3 साल की EMI कितनी होगी?', f'12% सालाना पर EMI लगभग {ex["e"]} और कुल ब्याज लगभग {ex["it"]}। 5 साल पर EMI लगभग {ex["e5"]}।'),
               H.PL_RATE_FAQ['hi'],
               ('क्या प्रोसेसिंग फ़ीस EMI में शामिल होती है?', 'नहीं। यह आम तौर पर लोन देते समय रकम से काट ली जाती है, और इस पर 18% GST लगता है। यह कैलकुलेटर इसे कुल लागत में जोड़ता है।'),
               ('क्या पर्सनल लोन जल्दी बंद कर सकते हैं?', 'ज़्यादातर लोन 6–12 EMI के बाद बंद हो सकते हैं; फ़िक्स्ड रेट लोन पर बचे लोन के कुछ प्रतिशत का चार्ज आम है। RBI नियमों में व्यक्तियों के फ़्लोटिंग रेट लोन पर फ़ोरक्लोज़र चार्ज नहीं लग सकता।')],
        'bn': [('₹5 লাখের পার্সোনাল লোনে 3 বছরের EMI কত?', f'বছরে 12% হারে EMI প্রায় {ex["e"]} আর মোট সুদ প্রায় {ex["it"]}। 5 বছরে EMI প্রায় {ex["e5"]}।'),
               H.PL_RATE_FAQ['bn'],
               ('প্রসেসিং ফি কি EMI-তে ধরা থাকে?', 'না। সাধারণত ঋণ দেওয়ার সময় টাকা থেকে কেটে নেওয়া হয়, আর তার ওপর 18% GST লাগে। এই ক্যালকুলেটর সেটা মোট খরচে যোগ করে।'),
               ('পার্সোনাল লোন কি আগে বন্ধ করা যায়?', 'বেশিরভাগ ঋণ 6–12টা EMI-র পরে বন্ধ করা যায়; ফিক্সড রেটের ঋণে বাকি টাকার কিছু শতাংশ চার্জ সাধারণ। RBI-র নিয়মে ব্যক্তিদের ফ্লোটিং রেটের ঋণে ফোরক্লোজার চার্জ লাগানো যায় না।')],
    }[lang]
    if lang != 'en':
        content = H.insert(content, lang, H.pl_block(lang))
        faqs = faqs + H.pl_faq(lang)
    return dict(lang=lang, alternates=ALL, published=H.PUBLISHED, slug='personal-loan-emi-calculator', image='https://nivesguru.in/res/meta/personal-loan-emi-calculator.png',
                title=L(lang, 'Personal Loan EMI Calculator 2027: EMI, Interest & Fees | Nivesguru', 'पर्सनल लोन EMI कैलकुलेटर 2027: EMI, ब्याज और फ़ीस | Nivesguru', 'পার্সোনাল লোন EMI ক্যালকুলেটর 2027: EMI, সুদ আর ফি | Nivesguru'),
                description=L(lang, 'Personal loan EMI calculator with processing fee and GST, total cost and a year-by-year schedule. Compare tenures and rates before you borrow.',
                              'प्रोसेसिंग फ़ीस और GST, कुल लागत और साल-दर-साल हिसाब के साथ पर्सनल लोन EMI कैलकुलेटर। उधार लेने से पहले अवधि और दरों की तुलना करें।',
                              'প্রসেসিং ফি আর GST, মোট খরচ আর বছর-ভিত্তিক হিসাব সহ পার্সোনাল লোন EMI ক্যালকুলেটর। ধার নেওয়ার আগে মেয়াদ আর হার তুলনা করুন।'),
                app_name=L(lang, 'Personal Loan EMI Calculator', 'पर्सनल लोन EMI कैलकुलेटर', 'পার্সোনাল লোন EMI ক্যালকুলেটর'),
                h1=L(lang, 'Personal Loan EMI Calculator', 'पर्सनल लोन EMI कैलकुलेटर', 'পার্সোনাল লোন EMI ক্যালকুলেটর'),
                crumb=L(lang, 'Personal loan EMI', 'पर्सनल लोन EMI', 'পার্সোনাল লোন EMI'),
                tagline=L(lang, 'EMI · total interest · processing fee with GST · total cost', 'EMI · कुल ब्याज · GST सहित फ़ीस · कुल लागत', 'EMI · মোট সুদ · GST সহ ফি · মোট খরচ'),
                basis=L(lang, 'Reducing-balance EMI; rates as of December 2026', 'घटते बैलेंस पर EMI; दिसंबर 2026 की दरें', 'কমতে-থাকা ব্যালান্সে EMI; ডিসেম্বর 2026-এর হার'),
                form=form, result=loan_result(lang, L(lang, 'Your personal loan', 'आपका पर्सनल लोन', 'আপনার পার্সোনাল লোন')), script=LOAN_SCRIPT, content=content, faqs=faqs)


# ---------------------------------------------------------------- DA / 8th Pay Commission
DA_NOW, DA_PREV = 63, 60


def da_page(lang):
    B = 50000
    ex = dict(da=inr(B * DA_NOW / 100), inc=inr(B * (DA_NOW - DA_PREV) / 100), arr=inr(B * (DA_NOW - DA_PREV) / 100 * 3),
              hra=inr(B * .3), gross=inr(B * (1 + DA_NOW / 100 + .3)), nb=inr(B * 2), ngross=inr(B * 2 * 1.24))
    form = (field('basic', L(lang, 'Basic pay (7th CPC pay matrix)', 'बेसिक पे (7वाँ वेतन आयोग)', 'বেসিক পে (সপ্তম বেতন কমিশন)'), B, 18000, 250000, 100)
            + field('da', L(lang, 'DA rate now', 'अभी का DA', 'এখনকার DA'), DA_NOW, 0, 100, 1, prefix='', suffix='%', slider=False,
                    help=L(lang, f'{DA_NOW}% from 1 July 2026 ({DA_PREV}% from 1 January 2026).', f'1 जुलाई 2026 से {DA_NOW}% (1 जनवरी 2026 से {DA_PREV}%)।', f'1 জুলাই 2026 থেকে {DA_NOW}% (1 জানুয়ারি 2026 থেকে {DA_PREV}%)।'))
            + field('daOld', L(lang, 'Previous DA rate', 'पिछला DA', 'আগের DA'), DA_PREV, 0, 100, 1, prefix='', suffix='%', slider=False)
            + field('arm', L(lang, 'Months of arrears', 'कितने महीने का एरियर', 'কত মাসের এরিয়ার'), 3, 0, 12, 1, prefix='', suffix=L(lang, 'months', 'महीने', 'মাস'), slider=False)
            + select('city', L(lang, 'City class for HRA', 'HRA के लिए शहर की श्रेणी', 'HRA-র জন্য শহরের শ্রেণি'),
                     [('30', L(lang, 'X city (30%)', 'X शहर (30%)', 'X শহর (30%)')), ('20', L(lang, 'Y city (20%)', 'Y शहर (20%)', 'Y শহর (20%)')), ('10', L(lang, 'Z city (10%)', 'Z शहर (10%)', 'Z শহর (10%)'))], '30')
            + field('ff', L(lang, '8th Pay Commission fitment factor (estimate)', '8वें वेतन आयोग का फ़िटमेंट फ़ैक्टर (अनुमान)', 'অষ্টম বেতন কমিশনের ফিটমেন্ট ফ্যাক্টর (আনুমানিক)'), 2, 1.5, 3, 0.01, prefix='', suffix='×',
                    help=L(lang, 'Not decided yet. Estimates in the news range from 1.83 to 2.2; staff unions ask for 3.83.', 'अभी तय नहीं। ख़बरों में अनुमान 1.83 से 2.2; कर्मचारी संगठन 3.83 माँग रहे हैं।', 'এখনও ঠিক হয়নি। খবরে অনুমান 1.83 থেকে 2.2; কর্মী সংগঠনগুলো 3.83 চাইছে।')))
    S = dict(up=L(lang, 'up {x} a month', '{x} महीना बढ़ा', 'মাসে {x} বেড়েছে'))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Your pay with the new DA', 'नए DA के साथ आपकी सैलरी', 'নতুন DA-তে আপনার বেতন')}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'Dearness allowance per month', 'हर महीने महँगाई भत्ता', 'মাসে মহার্ঘ ভাতা')}</small><span class="ng-big" id="daAmt">–</span><small id="daUp"></small></div>
                                <table class="table ng-table mb-3"><tbody id="tbl"></tbody></table>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Increase per month', 'हर महीने बढ़त', 'মাসে বৃদ্ধি')}</small><b id="inc">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi ng-best ng-nolabel"><small>{L(lang, 'Arrears due', 'मिलने वाला एरियर', 'প্রাপ্য এরিয়ার')}</small><b id="arr">–</b></div></div>
                                </div>
                                <h3 class="h6">{L(lang, '8th Pay Commission estimate', '8वें वेतन आयोग का अनुमान', 'অষ্টম বেতন কমিশনের অনুমান')}</h3>
                                <table class="table table-sm ng-table mb-1"><tbody id="tbl8"></tbody></table>
                                <p class="small text-body-secondary mb-0">{L(lang, 'An estimate only: new basic = basic × fitment factor, DA restarts at 0% and HRA at 24/16/8%. The real figures come only after the Commission reports and the government accepts it.',
                                                                              'सिर्फ़ अनुमान: नई बेसिक = बेसिक × फ़िटमेंट फ़ैक्टर, DA 0% से और HRA 24/16/8% से शुरू। असली आँकड़े आयोग की रिपोर्ट और सरकार की मंज़ूरी के बाद ही आएँगे।',
                                                                              'শুধু অনুমান: নতুন বেসিক = বেসিক × ফিটমেন্ট ফ্যাক্টর, DA 0% থেকে আর HRA 24/16/8% থেকে শুরু। আসল অঙ্ক কমিশনের রিপোর্ট আর সরকারের অনুমোদনের পরেই জানা যাবে।')}</p>'''
    R = dict(basic=L(lang, 'Basic pay', 'बेसिक पे', 'বেসিক পে'), da=L(lang, 'DA', 'DA', 'DA'), hra=L(lang, 'HRA', 'HRA', 'HRA'),
             gross=L(lang, 'Basic + DA + HRA', 'बेसिक + DA + HRA', 'বেসিক + DA + HRA'), nb=L(lang, 'New basic pay', 'नई बेसिक पे', 'নতুন বেসিক পে'),
             ng=L(lang, 'New basic + HRA', 'नई बेसिक + HRA', 'নতুন বেসিক + HRA'), ch=L(lang, 'Change from today', 'आज से फ़र्क', 'আজকের তুলনায় পার্থক্য'))
    script = 'var R = ' + json.dumps(R, ensure_ascii=False) + ', S = ' + json.dumps(S, ensure_ascii=False) + ';\n' + r'''        function calc() {
            var f = NG.inr, b = NG.val('basic'), d = NG.val('da'), d0 = NG.val('daOld'), h = NG.val('city'), ff = NG.val('ff') || 1;
            var da = b * d / 100, hra = b * h / 100, inc = b * (d - d0) / 100, g = b + da + hra;
            NG.setText('daAmt', f(da)); NG.setText('daUp', inc > 0 ? ' · ' + S.up.replace('{x}', f(inc)) : '');
            NG.setText('inc', f(inc)); NG.setText('arr', f(Math.max(inc, 0) * NG.val('arm')));
            function row(l, v, bold) { return '<tr' + (bold ? ' class="fw-semibold"' : '') + '><td>' + l + '</td><td class="text-end">' + v + '</td></tr>'; }
            NG.setHTML('tbl', row(R.basic, f(b)) + row(R.da + ' (' + d + '%)', f(da)) + row(R.hra + ' (' + h + '%)', f(hra)) + row(R.gross, f(g), 1));
            var nb = b * ff, nh = nb * ({30: 24, 20: 16, 10: 8}[h] || 24) / 100, ng = nb + nh;
            NG.setHTML('tbl8', row(R.nb + ' (' + ff + '×)', f(nb)) + row(R.ng, f(ng), 1) + row(R.ch, (ng >= g ? '+' : '−') + f(Math.abs(ng - g))));
        }
        NG.bind(calc);'''
    content = {
        'en': f'''                    <h2>DA rate in 2026</h2>
                    <p>Dearness allowance for central government employees under the 7th Pay Commission is <b>{DA_NOW}% of basic pay from
                        1 July 2026</b>, up from {DA_PREV}% (1 January 2026) and 58% (1 July 2025). Dearness relief for pensioners moves
                        the same way. DA is revised twice a year from the 12-month average of the All-India Consumer Price Index for
                        industrial workers (CPI-IW); the January hike is usually announced around March and the July hike around October,
                        with arrears for the months in between.</p>
                    <p class="ng-formula">DA = basic pay × DA rate · Arrears = basic × (new rate − old rate) × months</p>
                    <p><b>Example:</b> basic pay ₹50,000. DA at {DA_NOW}% is {ex['da']} a month, {ex['inc']} more than at {DA_PREV}%, so
                        three months of arrears (July–September) come to {ex['arr']}. With 30% HRA in an X city ({ex['hra']}), basic + DA +
                        HRA is {ex['gross']}.</p>
                    <h2>8th Pay Commission: where things stand</h2>
                    <p>The 8th Central Pay Commission was set up on 3 November 2025 under Justice Ranjana Prakash Desai and has 18 months
                        to report, so its recommendations are expected around mid-2027. <b>No fitment factor has been decided.</b> News reports and brokerages estimate 1.83 to about
                        2.2; staff unions have asked for 3.83. When new pay scales start, DA goes back to 0% and HRA to 24/16/8%.</p>
                    <p>With a 2.0 factor, the ₹50,000 basic in the example would become {ex['nb']}, and basic + HRA (24%) about
                        {ex['ngross']}. Change the factor in the calculator to see other scenarios.</p>
                    <h2>Tax on DA</h2>
                    <p>DA is fully taxable as salary. For employees whose terms count DA as part of salary for retirement benefits,
                        it also raises HRA exemption, gratuity, leave encashment and pension contributions.</p>
                    <h2>Related calculators</h2>
                    <p>{rel(lang, [('salary-calculator', 'In-hand salary'), ('hra-calculator', 'HRA exemption'), ('leave-encashment-calculator', 'Leave encashment'), ('gratuity-calculator', 'Gratuity'), ('income-tax-calculator', 'Income tax')])}</p>
''',
        'hi': f'''                    <h2>2026 में DA की दर</h2>
                    <p>7वें वेतन आयोग के तहत केंद्रीय कर्मचारियों का महँगाई भत्ता <b>1 जुलाई 2026 से बेसिक पे का {DA_NOW}%</b> है, जो
                        1 जनवरी 2026 को {DA_PREV}% और 1 जुलाई 2025 को 58% था। पेंशनरों की महँगाई राहत (DR) भी इसी तरह बढ़ती है। DA साल में
                        दो बार औद्योगिक श्रमिकों के उपभोक्ता मूल्य सूचकांक (CPI-IW) के 12 महीने के औसत से तय होता है; जनवरी की बढ़ोतरी
                        आम तौर पर मार्च के आसपास और जुलाई की अक्टूबर के आसपास घोषित होती है, बीच के महीनों का एरियर मिलता है।</p>
                    <p class="ng-formula">DA = बेसिक पे × DA दर · एरियर = बेसिक × (नई दर − पुरानी दर) × महीने</p>
                    <p><b>उदाहरण:</b> बेसिक पे ₹50,000। {DA_NOW}% पर DA {ex['da']} महीना, {DA_PREV}% से {ex['inc']} ज़्यादा, तो तीन महीने
                        (जुलाई–सितंबर) का एरियर {ex['arr']}। X शहर में 30% HRA ({ex['hra']}) जोड़कर बेसिक + DA + HRA = {ex['gross']}।</p>
                    <h2>8वाँ वेतन आयोग: अभी क्या स्थिति है</h2>
                    <p>8वाँ केंद्रीय वेतन आयोग 3 नवंबर 2025 को जस्टिस रंजना प्रकाश देसाई की अध्यक्षता में बना और इसे 18 महीने में
                        रिपोर्ट देनी है, यानी सिफ़ारिशें 2027 के मध्य तक आने की उम्मीद है।
                        <b>फ़िटमेंट फ़ैक्टर अभी तय नहीं हुआ है।</b> ख़बरों और ब्रोकरेज के अनुमान 1.83 से लगभग 2.2 हैं; कर्मचारी संगठन 3.83
                        माँग रहे हैं। नया वेतनमान लागू होने पर DA फिर 0% और HRA 24/16/8% से शुरू होता है।</p>
                    <p>2.0 फ़ैक्टर पर उदाहरण की ₹50,000 बेसिक {ex['nb']} बनेगी, और बेसिक + HRA (24%) लगभग {ex['ngross']}।</p>
                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p>{rel(lang, [('salary-calculator', 'इन-हैंड सैलरी'), ('hra-calculator', 'HRA छूट'), ('leave-encashment-calculator', 'लीव एनकैशमेंट'), ('gratuity-calculator', 'ग्रेच्युटी'), ('income-tax-calculator', 'इनकम टैक्स')])}</p>
''',
        'bn': f'''                    <h2>2026-এ DA-র হার</h2>
                    <p>সপ্তম বেতন কমিশনে কেন্দ্রীয় সরকারি কর্মীদের মহার্ঘ ভাতা <b>1 জুলাই 2026 থেকে বেসিক পে-র {DA_NOW}%</b>, যা
                        1 জানুয়ারি 2026-এ ছিল {DA_PREV}% আর 1 জুলাই 2025-এ 58%। পেনশনভোগীদের মহার্ঘ ত্রাণও (DR) একইভাবে বাড়ে। DA বছরে
                        দু'বার শিল্প শ্রমিকদের ভোক্তা মূল্য সূচকের (CPI-IW) 12 মাসের গড় থেকে ঠিক হয়; জানুয়ারির বৃদ্ধি সাধারণত মার্চ নাগাদ
                        আর জুলাইয়ের বৃদ্ধি অক্টোবর নাগাদ ঘোষণা হয়, মাঝের মাসগুলোর এরিয়ার মেলে।</p>
                    <p class="ng-formula">DA = বেসিক পে × DA হার · এরিয়ার = বেসিক × (নতুন হার − পুরনো হার) × মাস</p>
                    <p><b>উদাহরণ:</b> বেসিক পে ₹50,000। {DA_NOW}%-এ DA মাসে {ex['da']}, {DA_PREV}%-এর চেয়ে {ex['inc']} বেশি, তাই তিন মাসের
                        (জুলাই–সেপ্টেম্বর) এরিয়ার {ex['arr']}। X শহরে 30% HRA ({ex['hra']}) ধরলে বেসিক + DA + HRA = {ex['gross']}।</p>
                    <h2>অষ্টম বেতন কমিশন: এখন কী অবস্থা</h2>
                    <p>অষ্টম কেন্দ্রীয় বেতন কমিশন 3 নভেম্বর 2025-এ বিচারপতি রঞ্জনা প্রকাশ দেশাইয়ের নেতৃত্বে গঠিত হয়েছে, রিপোর্ট দেওয়ার সময়
                        18 মাস, অর্থাৎ সুপারিশ 2027-এর মাঝামাঝি আসার কথা।
                        <b>ফিটমেন্ট ফ্যাক্টর এখনও ঠিক হয়নি।</b> খবর আর ব্রোকারেজের অনুমান 1.83 থেকে প্রায় 2.2; কর্মী সংগঠনগুলো 3.83 চাইছে।
                        নতুন বেতনক্রম চালু হলে DA আবার 0% আর HRA 24/16/8% থেকে শুরু হয়।</p>
                    <p>2.0 ফ্যাক্টরে উদাহরণের ₹50,000 বেসিক হবে {ex['nb']}, আর বেসিক + HRA (24%) প্রায় {ex['ngross']}।</p>
                    <p>রাজ্য সরকারি কর্মীদের DA রাজ্য আলাদাভাবে ঠিক করে; আপনার রাজ্যের হার বসিয়ে হিসাব করুন।</p>
                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p>{rel(lang, [('salary-calculator', 'হাতে-পাওয়া বেতন'), ('hra-calculator', 'HRA ছাড়'), ('leave-encashment-calculator', 'লিভ এনক্যাশমেন্ট'), ('gratuity-calculator', 'গ্র্যাচুইটি'), ('income-tax-calculator', 'আয়কর')])}</p>
''',
    }[lang]
    faqs = {
        'en': [('What is the current DA rate for central government employees?', f'{DA_NOW}% of basic pay from 1 July 2026, approved in October 2026. It was {DA_PREV}% from 1 January 2026. The next revision is due from 1 January 2027.'),
               ('How is DA arrear calculated?', f'Arrears = basic pay × (new DA − old DA) × number of months. For basic ₹50,000 and a 3-point hike for July–September, arrears are {ex["arr"]}.'),
               ('What will be the fitment factor in the 8th Pay Commission?', 'It has not been decided. The Commission was formed in November 2025 and is expected to report around mid-2027. Estimates range from 1.83 to about 2.2; unions ask for 3.83.'),
               ('Does DA become zero after the 8th Pay Commission?', 'Yes. When revised pay scales start, the accumulated DA is merged into the new basic through the fitment factor and DA restarts from 0%.'),
               ('Is DA taxable?', 'Yes, DA is fully taxable as part of salary in both tax regimes.')],
        'hi': [('केंद्रीय कर्मचारियों का अभी DA कितना है?', f'1 जुलाई 2026 से बेसिक पे का {DA_NOW}%, जिसे अक्टूबर 2026 में मंज़ूरी मिली। 1 जनवरी 2026 से यह {DA_PREV}% था। अगली बढ़ोतरी 1 जनवरी 2027 से होगी।'),
               ('DA एरियर कैसे निकालते हैं?', f'एरियर = बेसिक पे × (नया DA − पुराना DA) × महीने। ₹50,000 बेसिक और जुलाई–सितंबर के 3 अंक की बढ़ोतरी पर एरियर {ex["arr"]}।'),
               ('8वें वेतन आयोग में फ़िटमेंट फ़ैक्टर कितना होगा?', 'अभी तय नहीं। आयोग नवंबर 2025 में बना और 2027 के मध्य तक रिपोर्ट आने की उम्मीद है। अनुमान 1.83 से लगभग 2.2; संगठन 3.83 माँग रहे हैं।'),
               ('क्या 8वें वेतन आयोग के बाद DA शून्य हो जाएगा?', 'हाँ। नया वेतनमान शुरू होने पर जमा DA फ़िटमेंट फ़ैक्टर के ज़रिए नई बेसिक में मिल जाता है और DA 0% से फिर शुरू होता है।'),
               ('क्या DA पर टैक्स लगता है?', 'हाँ, DA सैलरी का हिस्सा है और दोनों टैक्स व्यवस्थाओं में पूरी तरह टैक्सेबल है।')],
        'bn': [('কেন্দ্রীয় সরকারি কর্মীদের এখন DA কত?', f'1 জুলাই 2026 থেকে বেসিক পে-র {DA_NOW}%, অক্টোবর 2026-এ অনুমোদিত। 1 জানুয়ারি 2026 থেকে ছিল {DA_PREV}%। পরের বৃদ্ধি 1 জানুয়ারি 2027 থেকে।'),
               ('DA এরিয়ার কীভাবে হিসাব হয়?', f'এরিয়ার = বেসিক পে × (নতুন DA − পুরনো DA) × মাস। ₹50,000 বেসিক আর জুলাই–সেপ্টেম্বরের 3 পয়েন্ট বৃদ্ধিতে এরিয়ার {ex["arr"]}।'),
               ('অষ্টম বেতন কমিশনে ফিটমেন্ট ফ্যাক্টর কত হবে?', 'এখনও ঠিক হয়নি। কমিশন নভেম্বর 2025-এ গঠিত, রিপোর্ট 2027-এর মাঝামাঝি আসার কথা। অনুমান 1.83 থেকে প্রায় 2.2; সংগঠনগুলো 3.83 চাইছে।'),
               ('অষ্টম বেতন কমিশনের পরে কি DA শূন্য হয়ে যাবে?', 'হ্যাঁ। নতুন বেতনক্রম শুরু হলে জমা DA ফিটমেন্ট ফ্যাক্টরের মাধ্যমে নতুন বেসিকে মিশে যায় আর DA 0% থেকে আবার শুরু হয়।'),
               ('DA-তে কি কর লাগে?', 'হ্যাঁ, DA বেতনের অংশ, দুই কর ব্যবস্থাতেই পুরোপুরি করযোগ্য।')],
    }[lang]
    if lang != 'en':
        content = H.insert(content, lang, H.da_block(lang))
        faqs = faqs + H.da_faq(lang)
    return dict(lang=lang, alternates=ALL, published=H.PUBLISHED, slug='da-calculator', image='https://nivesguru.in/res/meta/da-calculator.png',
                title=L(lang, f'DA Calculator 2027: {DA_NOW}% DA, Arrears & 8th Pay Commission Salary | Nivesguru', f'DA कैलकुलेटर 2027: {DA_NOW}% DA, एरियर और 8वें वेतन आयोग की सैलरी | Nivesguru', f'DA ক্যালকুলেটর 2027: {DA_NOW}% DA, এরিয়ার আর অষ্টম বেতন কমিশনের বেতন | Nivesguru'),
                description=L(lang, f'Calculate dearness allowance at {DA_NOW}% (from July 2026), the monthly increase and arrears, HRA, and an 8th Pay Commission salary estimate for any fitment factor.',
                              f'{DA_NOW}% (जुलाई 2026 से) पर महँगाई भत्ता, हर महीने की बढ़त और एरियर, HRA, और किसी भी फ़िटमेंट फ़ैक्टर पर 8वें वेतन आयोग की सैलरी का अनुमान निकालें।',
                              f'{DA_NOW}% (জুলাই 2026 থেকে) হারে মহার্ঘ ভাতা, মাসিক বৃদ্ধি আর এরিয়ার, HRA, আর যেকোনো ফিটমেন্ট ফ্যাক্টরে অষ্টম বেতন কমিশনের বেতনের অনুমান।'),
                app_name=L(lang, 'DA Calculator', 'DA कैलकुलेटर', 'DA ক্যালকুলেটর'),
                h1=L(lang, 'DA Calculator: Dearness Allowance, Arrears and 8th Pay Commission Estimate', 'DA कैलकुलेटर: महँगाई भत्ता, एरियर और 8वें वेतन आयोग का अनुमान', 'DA ক্যালকুলেটর: মহার্ঘ ভাতা, এরিয়ার আর অষ্টম বেতন কমিশনের অনুমান'),
                crumb=L(lang, 'DA calculator', 'DA कैलकुलेटर', 'DA ক্যালকুলেটর'),
                tagline=L(lang, f'7th CPC · DA {DA_NOW}% from July 2026 · arrears · HRA 30/20/10% · 8th CPC fitment estimate', f'7वाँ वेतन आयोग · जुलाई 2026 से DA {DA_NOW}% · एरियर · HRA 30/20/10% · 8वें आयोग का अनुमान', f'সপ্তম বেতন কমিশন · জুলাই 2026 থেকে DA {DA_NOW}% · এরিয়ার · HRA 30/20/10% · অষ্টম কমিশনের অনুমান'),
                basis=L(lang, f'DA {DA_NOW}% from 1 July 2026 (central government)', f'1 जुलाई 2026 से DA {DA_NOW}% (केंद्र सरकार)', f'1 জুলাই 2026 থেকে DA {DA_NOW}% (কেন্দ্রীয় সরকার)'),
                form=form, result=result, script=script, content=content, faqs=faqs)


# ---------------------------------------------------------------- leave encashment
def leave_page(lang):
    sal, days, yrs = 80000, 400, 20
    got = sal / 30 * days; exm = min(got, 2500000, sal * 10, sal / 30 * min(days, 30 * yrs))
    ex = dict(got=inr(got), ten=inr(sal * 10), exm=inr(exm), tax=inr(got - exm))
    form = (field('sal', L(lang, 'Last monthly basic + DA', 'आख़िरी मासिक बेसिक + DA', 'শেষ মাসিক বেসিক + DA'), sal, 10000, 500000, 1000)
            + field('avg', L(lang, 'Average basic + DA of the last 10 months', 'पिछले 10 महीनों की औसत बेसिक + DA', 'শেষ 10 মাসের গড় বেসিক + DA'), sal, 10000, 500000, 1000, slider=False)
            + field('days', L(lang, 'Leave days being encashed', 'कितने दिन की छुट्टी भुना रहे हैं', 'কত দিনের ছুটি নগদ করছেন'), days, 0, 600, 1, prefix='', suffix=L(lang, 'days', 'दिन', 'দিন'))
            + field('yrs', L(lang, 'Completed years of service', 'पूरे किए गए सेवा वर्ष', 'চাকরির পূর্ণ বছর'), yrs, 0, 45, 1, prefix='', suffix=L(lang, 'years', 'साल', 'বছর'))
            + select('who', L(lang, 'Your case', 'आपकी स्थिति', 'আপনার ক্ষেত্র'),
                     [('1', L(lang, 'Private / PSU employee leaving the job (retirement or resignation)', 'प्राइवेट / PSU कर्मचारी, नौकरी छोड़ते समय (रिटायरमेंट या इस्तीफ़ा)', 'বেসরকারি / PSU কর্মী, চাকরি ছাড়ার সময় (অবসর বা পদত্যাগ)')),
                      ('2', L(lang, 'Central or state government employee at retirement', 'केंद्र या राज्य सरकार के कर्मचारी, रिटायरमेंट पर', 'কেন্দ্র বা রাজ্য সরকারি কর্মী, অবসরে')),
                      ('3', L(lang, 'Encashing leave while still in the job', 'नौकरी में रहते हुए छुट्टी भुनाना', 'চাকরিতে থাকতেই ছুটি নগদ করা'))], '1'))
    R = dict(got=L(lang, 'Leave encashment you receive', 'मिलने वाला लीव एनकैशमेंट', 'যে লিভ এনক্যাশমেন্ট পাবেন'), a=L(lang, 'Actual amount received', 'असल में मिली रकम', 'আসলে পাওয়া টাকা'),
             b=L(lang, 'Limit set by the government', 'सरकार की सीमा', 'সরকারের সীমা'), c=L(lang, '10 months of average salary', '10 महीने का औसत वेतन', '10 মাসের গড় বেতন'),
             d=L(lang, 'Leave value at most 30 days per year of service', 'सेवा के हर साल अधिकतम 30 दिन की छुट्टी का मूल्य', 'চাকরির প্রতি বছরে সর্বোচ্চ 30 দিনের ছুটির মূল্য'),
             ex=L(lang, 'Tax-free (lowest of these)', 'टैक्स-फ़्री (इनमें सबसे कम)', 'করমুক্ত (এগুলোর মধ্যে সবচেয়ে কম)'),
             gov=L(lang, 'Government employees: the whole amount is tax-free at retirement.', 'सरकारी कर्मचारी: रिटायरमेंट पर पूरी रकम टैक्स-फ़्री।', 'সরকারি কর্মী: অবসরে পুরো টাকা করমুক্ত।'),
             svc=L(lang, 'Leave encashed while in service is fully taxable as salary (in both regimes).', 'नौकरी में रहते हुए भुनाई गई छुट्टी पूरी तरह सैलरी की तरह टैक्सेबल है (दोनों व्यवस्थाओं में)।', 'চাকরিতে থাকতে নগদ করা ছুটি পুরোপুরি বেতনের মতো করযোগ্য (দুই ব্যবস্থাতেই)।'))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Your leave encashment', 'आपका लीव एनकैशमेंट', 'আপনার লিভ এনক্যাশমেন্ট')}</h2>
                                <div class="ng-kpi mb-3"><small>{R['got']}</small><span class="ng-big" id="got">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi ng-best ng-nolabel"><small>{L(lang, 'Tax-free', 'टैक्स-फ़्री', 'করমুক্ত')}</small><b id="exm">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Taxable', 'टैक्सेबल', 'করযোগ্য')}</small><b id="tax">–</b></div></div>
                                </div>
                                <table class="table table-sm ng-table mb-2"><tbody id="tbl"></tbody></table>
                                <p class="small mb-0" id="note"></p>'''
    script = 'var R = ' + json.dumps(R, ensure_ascii=False) + ';\n' + r'''        function calc() {
            var f = NG.inr, s = NG.val('sal'), a = NG.val('avg') || s, d = NG.val('days'), y = Math.floor(NG.val('yrs')), who = NG.val('who');
            var got = s / 30 * d, rows = '', exm, note = '';
            function row(l, v, b) { return '<tr' + (b ? ' class="fw-semibold"' : '') + '><td>' + l + '</td><td class="text-end">' + v + '</td></tr>'; }
            if (who === 2) { exm = got; note = R.gov; }
            else if (who === 3) { exm = 0; note = R.svc; }
            else { var lim = [got, 2500000, a * 10, a / 30 * Math.min(d, 30 * y)]; exm = Math.min.apply(null, lim);
                rows = row(R.a, f(lim[0])) + row(R.b, f(lim[1])) + row(R.c, f(lim[2])) + row(R.d, f(lim[3])) + row(R.ex, f(exm), 1); }
            NG.setText('got', f(got)); NG.setText('exm', f(exm)); NG.setText('tax', f(got - exm));
            NG.setHTML('tbl', rows); NG.setText('note', note);
        }
        NG.bind(calc);'''
    content = {
        'en': f'''                    <h2>How leave encashment is calculated</h2>
                    <p>Most employers pay unused earned leave at <b>basic + DA ÷ 30 for each day</b> (some use 26 working days; check your
                        leave policy). Government employees can encash up to 300 days at retirement.</p>
                    <h2>Tax exemption rules</h2>
                    <ul>
                        <li><b>Government employees</b> (central and state): leave encashment at retirement is fully tax-free.</li>
                        <li><b>Private sector and PSU employees</b>, at retirement or resignation: the tax-free part is the <b>lowest</b> of
                            (1) the amount received, (2) ₹25 lakh, (3) 10 months' average salary, and (4) the cash value of leave counted
                            at no more than 30 days for each completed year of service. Average salary means basic + DA (and commission
                            based on turnover) over the 10 months before leaving.</li>
                        <li>The ₹25 lakh limit (raised from ₹3 lakh from April 2023) applies to all employers combined over your working life.</li>
                        <li><b>Leave encashed while still in service</b> is fully taxable as salary.</li>
                        <li>The exemption is available in both the old and new tax regimes. From April 2026 it sits in the new Income-tax
                            Act, 2025 with the same limits.</li>
                    </ul>
                    <p><b>Example:</b> private-sector employee with basic + DA ₹80,000, 400 days of leave and 20 years of service receives
                        {ex['got']}. The limits are {ex['got']}, ₹25 lakh, {ex['ten']} (10 months) and {ex['got']} (leave value), so
                        {ex['exm']} is tax-free and {ex['tax']} is added to taxable salary.</p>
                    <h2>Related calculators</h2>
                    <p>{rel(lang, [('gratuity-calculator', 'Gratuity'), ('da-calculator', 'DA calculator'), ('income-tax-calculator', 'Income tax'), ('salary-calculator', 'In-hand salary'), ('retirement-calculator', 'Retirement')])}</p>
''',
        'hi': f'''                    <h2>लीव एनकैशमेंट कैसे निकलता है</h2>
                    <p>ज़्यादातर नियोक्ता बची हुई अर्जित छुट्टी का भुगतान <b>हर दिन के लिए बेसिक + DA ÷ 30</b> पर करते हैं (कुछ 26 कार्य-दिवस
                        लेते हैं; अपनी लीव पॉलिसी देखें)। सरकारी कर्मचारी रिटायरमेंट पर 300 दिन तक भुना सकते हैं।</p>
                    <h2>टैक्स छूट के नियम</h2>
                    <ul>
                        <li><b>सरकारी कर्मचारी</b> (केंद्र और राज्य): रिटायरमेंट पर लीव एनकैशमेंट पूरी तरह टैक्स-फ़्री।</li>
                        <li><b>प्राइवेट और PSU कर्मचारी</b>, रिटायरमेंट या इस्तीफ़े पर: टैक्स-फ़्री हिस्सा इनमें <b>सबसे कम</b> है:
                            (1) मिली रकम, (2) ₹25 लाख, (3) 10 महीने का औसत वेतन, (4) सेवा के हर पूरे साल के अधिकतम 30 दिन गिनकर छुट्टी का
                            मूल्य। औसत वेतन = नौकरी छोड़ने से पहले के 10 महीनों का बेसिक + DA।</li>
                        <li>₹25 लाख की सीमा (अप्रैल 2023 से ₹3 लाख से बढ़ी) पूरी नौकरी में सभी नियोक्ताओं को मिलाकर है।</li>
                        <li><b>नौकरी में रहते हुए भुनाई गई छुट्टी</b> पूरी तरह सैलरी की तरह टैक्सेबल है।</li>
                        <li>यह छूट पुरानी और नई दोनों व्यवस्थाओं में मिलती है।</li>
                    </ul>
                    <p><b>उदाहरण:</b> प्राइवेट कर्मचारी, बेसिक + DA ₹80,000, 400 दिन की छुट्टी, 20 साल की सेवा: मिलते हैं {ex['got']}।
                        सीमाएँ {ex['got']}, ₹25 लाख, {ex['ten']} (10 महीने) और {ex['got']} (छुट्टी का मूल्य), इसलिए {ex['exm']} टैक्स-फ़्री और
                        {ex['tax']} टैक्सेबल सैलरी में जुड़ता है।</p>
                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p>{rel(lang, [('gratuity-calculator', 'ग्रेच्युटी'), ('da-calculator', 'DA कैलकुलेटर'), ('income-tax-calculator', 'इनकम टैक्स'), ('salary-calculator', 'इन-हैंड सैलरी'), ('retirement-calculator', 'रिटायरमेंट')])}</p>
''',
        'bn': f'''                    <h2>লিভ এনক্যাশমেন্ট কীভাবে হিসাব হয়</h2>
                    <p>বেশিরভাগ নিয়োগকর্তা না-নেওয়া অর্জিত ছুটির টাকা দেন <b>প্রতি দিনে বেসিক + DA ÷ 30</b> হারে (কেউ কেউ 26 কর্মদিবস ধরে;
                        আপনার ছুটির নিয়ম দেখুন)। সরকারি কর্মীরা অবসরে 300 দিন পর্যন্ত নগদ করতে পারেন।</p>
                    <h2>করছাড়ের নিয়ম</h2>
                    <ul>
                        <li><b>সরকারি কর্মী</b> (কেন্দ্র ও রাজ্য): অবসরে লিভ এনক্যাশমেন্ট পুরো করমুক্ত।</li>
                        <li><b>বেসরকারি আর PSU কর্মী</b>, অবসর বা পদত্যাগে: করমুক্ত অংশ এগুলোর মধ্যে <b>সবচেয়ে কম</b>: (1) পাওয়া টাকা,
                            (2) ₹25 লাখ, (3) 10 মাসের গড় বেতন, (4) চাকরির প্রতি পূর্ণ বছরে সর্বোচ্চ 30 দিন ধরে ছুটির মূল্য। গড় বেতন =
                            চাকরি ছাড়ার আগের 10 মাসের বেসিক + DA।</li>
                        <li>₹25 লাখের সীমা (এপ্রিল 2023 থেকে ₹3 লাখ থেকে বেড়েছে) সারা চাকরিজীবনে সব নিয়োগকর্তা মিলিয়ে।</li>
                        <li><b>চাকরিতে থাকতে নগদ করা ছুটি</b> পুরোপুরি বেতনের মতো করযোগ্য।</li>
                        <li>এই ছাড় পুরনো আর নতুন দুই ব্যবস্থাতেই মেলে।</li>
                    </ul>
                    <p><b>উদাহরণ:</b> বেসরকারি কর্মী, বেসিক + DA ₹80,000, 400 দিনের ছুটি, 20 বছরের চাকরি: পাবেন {ex['got']}। সীমাগুলো
                        {ex['got']}, ₹25 লাখ, {ex['ten']} (10 মাস) আর {ex['got']} (ছুটির মূল্য), তাই {ex['exm']} করমুক্ত আর {ex['tax']}
                        করযোগ্য বেতনে যোগ হয়।</p>
                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p>{rel(lang, [('gratuity-calculator', 'গ্র্যাচুইটি'), ('da-calculator', 'DA ক্যালকুলেটর'), ('income-tax-calculator', 'আয়কর'), ('salary-calculator', 'হাতে-পাওয়া বেতন'), ('retirement-calculator', 'অবসর')])}</p>
''',
    }[lang]
    faqs = {
        'en': [('How much leave encashment is tax-free?', 'For government employees, all of it at retirement. For private-sector and PSU employees at retirement or resignation, the lowest of the amount received, ₹25 lakh, 10 months\' average salary and the value of leave at 30 days per year of service.'),
               ('Is leave encashment taxable in the new tax regime?', 'The exemption on leaving a job is available in both regimes. Leave encashed while still employed is taxable in both.'),
               ('How is leave encashment calculated?', 'Usually (basic + DA) ÷ 30 × leave days. Some employers divide by 26. Check your company\'s leave policy.'),
               ('Is the ₹25 lakh limit per employer?', 'No. It is the total exemption across all employers over your working life.')],
        'hi': [('कितना लीव एनकैशमेंट टैक्स-फ़्री है?', 'सरकारी कर्मचारियों का रिटायरमेंट पर पूरा। प्राइवेट और PSU कर्मचारियों का रिटायरमेंट या इस्तीफ़े पर: मिली रकम, ₹25 लाख, 10 महीने का औसत वेतन और हर साल 30 दिन के हिसाब से छुट्टी का मूल्य, इनमें सबसे कम।'),
               ('क्या नई टैक्स व्यवस्था में लीव एनकैशमेंट टैक्सेबल है?', 'नौकरी छोड़ने पर मिलने वाली छूट दोनों व्यवस्थाओं में है। नौकरी में रहते हुए भुनाई गई छुट्टी दोनों में टैक्सेबल है।'),
               ('लीव एनकैशमेंट कैसे निकालते हैं?', 'आम तौर पर (बेसिक + DA) ÷ 30 × छुट्टी के दिन। कुछ कंपनियाँ 26 से भाग देती हैं। अपनी लीव पॉलिसी देखें।'),
               ('क्या ₹25 लाख की सीमा हर नियोक्ता के लिए अलग है?', 'नहीं। यह पूरी नौकरी में सभी नियोक्ताओं को मिलाकर कुल छूट है।')],
        'bn': [('কত লিভ এনক্যাশমেন্ট করমুক্ত?', 'সরকারি কর্মীদের অবসরে পুরোটা। বেসরকারি আর PSU কর্মীদের অবসর বা পদত্যাগে: পাওয়া টাকা, ₹25 লাখ, 10 মাসের গড় বেতন আর বছরে 30 দিন ধরে ছুটির মূল্য, এগুলোর মধ্যে সবচেয়ে কম।'),
               ('নতুন কর ব্যবস্থায় কি লিভ এনক্যাশমেন্ট করযোগ্য?', 'চাকরি ছাড়ার সময়ের ছাড় দুই ব্যবস্থাতেই আছে। চাকরিতে থাকতে নগদ করা ছুটি দুটোতেই করযোগ্য।'),
               ('লিভ এনক্যাশমেন্ট কীভাবে হিসাব হয়?', 'সাধারণত (বেসিক + DA) ÷ 30 × ছুটির দিন। কিছু প্রতিষ্ঠান 26 দিয়ে ভাগ করে। আপনার ছুটির নিয়ম দেখুন।'),
               ('₹25 লাখের সীমা কি প্রতি নিয়োগকর্তার জন্য আলাদা?', 'না। সারা চাকরিজীবনে সব নিয়োগকর্তা মিলিয়ে মোট ছাড়।')],
    }[lang]
    if lang != 'en':
        content = H.insert(content, lang, H.le_block(lang))
        faqs = faqs + H.le_faq(lang)
    return dict(lang=lang, alternates=ALL, published=H.PUBLISHED, slug='leave-encashment-calculator', image='https://nivesguru.in/res/meta/leave-encashment-calculator.png',
                title=L(lang, 'Leave Encashment Calculator 2027: Amount & Tax Exemption (₹25 Lakh) | Nivesguru', 'लीव एनकैशमेंट कैलकुलेटर 2027: रकम और टैक्स छूट (₹25 लाख) | Nivesguru', 'লিভ এনক্যাশমেন্ট ক্যালকুলেটর 2027: টাকা আর করছাড় (₹25 লাখ) | Nivesguru'),
                description=L(lang, 'Calculate leave encashment and how much is tax-free: full exemption for government staff, ₹25 lakh limit and the four-part rule for private employees.',
                              'लीव एनकैशमेंट और उसमें कितना टैक्स-फ़्री है, निकालें: सरकारी कर्मचारियों को पूरी छूट, प्राइवेट कर्मचारियों के लिए ₹25 लाख सीमा और चार शर्तों वाला नियम।',
                              'লিভ এনক্যাশমেন্ট আর তার কতটা করমুক্ত হিসাব করুন: সরকারি কর্মীদের পুরো ছাড়, বেসরকারি কর্মীদের ₹25 লাখ সীমা আর চার শর্তের নিয়ম।'),
                app_name=L(lang, 'Leave Encashment Calculator', 'लीव एनकैशमेंट कैलकुलेटर', 'লিভ এনক্যাশমেন্ট ক্যালকুলেটর'),
                h1=L(lang, 'Leave Encashment Calculator and Tax Exemption', 'लीव एनकैशमेंट कैलकुलेटर और टैक्स छूट', 'লিভ এনক্যাশমেন্ট ক্যালকুলেটর আর করছাড়'),
                crumb=L(lang, 'Leave encashment', 'लीव एनकैशमेंट', 'লিভ এনক্যাশমেন্ট'),
                tagline=L(lang, 'Amount at (basic + DA) ÷ 30 per day · ₹25 lakh exemption limit · government vs private', 'रकम (बेसिक + DA) ÷ 30 प्रति दिन · ₹25 लाख छूट सीमा · सरकारी बनाम प्राइवेट', 'টাকা (বেসিক + DA) ÷ 30 প্রতি দিন · ₹25 লাখ ছাড়ের সীমা · সরকারি বনাম বেসরকারি'),
                basis=L(lang, 'Income-tax rules for FY 2026-27', 'FY 2026-27 के इनकम-टैक्स नियम', 'FY 2026-27-এর আয়কর নিয়ম'),
                form=form, result=result, script=script, content=content, faqs=faqs)


PAGES = [car_page, personal_page, da_page, leave_page]

if __name__ == '__main__':
    langs = sys.argv[1:] or ALL          # build_taxseason.sh builds en and hi/bn separately (different NG_DATE)
    for fn in PAGES:
        for lang in langs:
            p = fn(lang); page(p); print('built', lang, p['slug'])
