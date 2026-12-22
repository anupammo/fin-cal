"""NPS vs PPF vs EPF comparison calculator, in English, Hindi and Bengali.

    cd tools/page-generator && NG_DATE=2026-12-22 python3 p_compare.py
"""
import json
from base import field, page

ALL = ['en', 'hi', 'bn']


def L(lang, en, hi, bn):
    return {'en': en, 'hi': hi, 'bn': bn}[lang]


def compare_page(lang):
    form = (field('amt', L(lang, 'Monthly investment', 'हर महीने निवेश', 'প্রতি মাসে বিনিয়োগ'), 5000, 500, 100000, 500)
            + field('yrs', L(lang, 'Years until you withdraw', 'कितने साल बाद निकालेंगे', 'কত বছর পরে তুলবেন'), 25, 15, 40, 1, prefix='', suffix=L(lang, 'years', 'साल', 'বছর'))
            + field('rN', L(lang, 'Expected NPS return (market-linked)', 'NPS पर अनुमानित रिटर्न (बाज़ार से जुड़ा)', 'NPS-এ আনুমানিক রিটার্ন (বাজার-নির্ভর)'), 10, 6, 14, 0.5, prefix='', suffix='%')
            + field('rP', L(lang, 'PPF interest rate', 'PPF ब्याज दर', 'PPF সুদের হার'), 7.1, 6, 9, 0.1, prefix='', suffix='%', slider=False)
            + field('rE', L(lang, 'EPF / VPF interest rate', 'EPF / VPF ब्याज दर', 'EPF / VPF সুদের হার'), 8.25, 7, 9, 0.05, prefix='', suffix='%', slider=False)
            + field('rA', L(lang, 'Annuity (pension) rate for NPS', 'NPS एन्युटी (पेंशन) दर', 'NPS অ্যানুইটি (পেনশন) হার'), 6, 4, 9, 0.1, prefix='', suffix='%', slider=False))
    th = L(lang, ('', 'NPS', 'PPF', 'EPF / VPF'), ('', 'NPS', 'PPF', 'EPF / VPF'), ('', 'NPS', 'PPF', 'EPF / VPF'))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'What each one builds', 'किसमें कितना बनेगा', 'কোনটায় কত জমবে')}</h2>
                                <div class="row g-2 mb-3">
                                    <div class="col-4"><div class="ng-kpi ng-nolabel" id="kN"><small>NPS</small><b id="cN">–</b></div></div>
                                    <div class="col-4"><div class="ng-kpi ng-nolabel" id="kP"><small>PPF</small><b id="cP">–</b></div></div>
                                    <div class="col-4"><div class="ng-kpi ng-nolabel" id="kE"><small>EPF / VPF</small><b id="cE">–</b></div></div>
                                </div>
                                <p id="verdict" class="mb-3"></p>
                                <table class="table ng-table">
                                    <thead><tr><th scope="col"><span class="visually-hidden">{L(lang, 'Item', 'मद', 'খাত')}</span></th><th class="text-end" scope="col">NPS</th><th class="text-end" scope="col">PPF</th><th class="text-end" scope="col">EPF / VPF</th></tr></thead>
                                    <tbody id="tbl"></tbody>
                                </table>
                                <ul class="small mb-0" id="notes"></ul>'''
    S = dict(
        inv=L(lang, 'You invest', 'आपका निवेश', 'আপনার বিনিয়োগ'),
        corpus=L(lang, 'Corpus', 'कुल फ़ंड', 'মোট তহবিল'),
        lump=L(lang, 'Lump sum you can take', 'एक साथ मिलेगा', 'একসঙ্গে পাবেন'),
        free=L(lang, 'Tax-free part of it', 'उसमें टैक्स-फ़्री', 'তার মধ্যে করমুক্ত'),
        pension=L(lang, 'Monthly pension', 'मासिक पेंशन', 'মাসিক পেনশন'),
        lock=L(lang, 'Money locked until', 'पैसा कब तक बंद', 'টাকা কতদিন আটকে'),
        lockN=L(lang, 'age 60', '60 की उम्र', '60 বছর বয়স'),
        lockP=L(lang, '15 years (partial from year 7)', '15 साल (7वें साल से आंशिक)', '15 বছর (7ম বছর থেকে আংশিক)'),
        lockE=L(lang, 'retirement / job change', 'रिटायरमेंट / नौकरी छोड़ने तक', 'অবসর / চাকরি ছাড়া পর্যন্ত'),
        best=L(lang, '<b>{x} builds the most: {v}.</b> NPS is market-linked, so its figure is an estimate, not a promise; PPF and EPF rates are set by the government.',
               '<b>सबसे ज़्यादा {x} में बनता है: {v}।</b> NPS बाज़ार से जुड़ा है, इसलिए उसका आँकड़ा अनुमान है, गारंटी नहीं; PPF और EPF की दरें सरकार तय करती है।',
               '<b>সবচেয়ে বেশি জমে {x}-এ: {v}।</b> NPS বাজার-নির্ভর, তাই তার অঙ্ক আনুমানিক, নিশ্চিত নয়; PPF আর EPF-এর হার সরকার ঠিক করে।'),
        cap=L(lang, 'PPF accepts at most ₹1.5 lakh a year, so the PPF column uses ₹12,500 a month.',
              'PPF में साल में अधिकतम ₹1.5 लाख जमा होते हैं, इसलिए PPF कॉलम ₹12,500 महीना मानकर है।',
              'PPF-এ বছরে সর্বোচ্চ ₹1.5 লাখ জমা দেওয়া যায়, তাই PPF কলামে মাসে ₹12,500 ধরা হয়েছে।'),
        epfcap=L(lang, 'Your own EPF/VPF contributions above ₹2.5 lakh a year earn taxable interest.',
                 'साल में ₹2.5 लाख से ज़्यादा अपने EPF/VPF योगदान पर ब्याज टैक्सेबल है।',
                 'বছরে ₹2.5 লাখের বেশি নিজের EPF/VPF অবদানের সুদে কর লাগে।'),
        npsrule=L(lang, 'NPS (private sector, rules from December 2025): up to 80% of a corpus above ₹12 lakh as a lump sum, at least 20% buys a pension; the Income-tax Act still exempts 60% of the corpus.',
                  'NPS (प्राइवेट सेक्टर, दिसंबर 2025 के नियम): ₹12 लाख से बड़े फ़ंड का 80% तक एक साथ, कम से कम 20% से पेंशन; इनकम-टैक्स क़ानून में फ़ंड का 60% ही टैक्स-फ़्री है।',
                  'NPS (বেসরকারি, ডিসেম্বর 2025-এর নিয়ম): ₹12 লাখের বেশি তহবিলের 80% পর্যন্ত একসঙ্গে, অন্তত 20% দিয়ে পেনশন; আয়কর আইনে তহবিলের 60%-ই করমুক্ত।'),
        regime=L(lang, 'Tax deduction on what you put in (80C, and ₹50,000 extra for NPS under 80CCD(1B)) applies only in the old regime; employer NPS under 80CCD(2) counts in both.',
                 'जमा करने पर टैक्स छूट (80C, और NPS पर 80CCD(1B) में ₹50,000 अतिरिक्त) सिर्फ़ पुरानी व्यवस्था में; नियोक्ता का NPS (80CCD(2)) दोनों में।',
                 'জমার ওপর করছাড় (80C, আর NPS-এ 80CCD(1B)-তে অতিরিক্ত ₹50,000) শুধু পুরনো ব্যবস্থায়; নিয়োগকর্তার NPS (80CCD(2)) দুটোতেই।'),
    )
    script = 'var S = ' + json.dumps(S, ensure_ascii=False) + ';\n' + r'''        function ppf(a, r, n) { // yearly deposit before 5 April, interest credited yearly
            var b = 0; for (var y = 0; y < n; y++) b = (b + a) * (1 + r); return b;
        }
        function epf(m, r, n) { // monthly contributions, interest on monthly balances credited each March
            var b = 0; for (var y = 0; y < n; y++) { var i = 0; for (var k = 0; k < 12; k++) { b += m; i += b * r / 12; } b += i; } return b;
        }
        function nps(m, r, n) { var g = Math.pow(1 + r, 1 / 12) - 1, b = 0; for (var k = 0; k < n * 12; k++) b = (b + m) * (1 + g); return b; }
        function calc() {
            var f = NG.inr, m = NG.val('amt'), n = Math.round(NG.val('yrs')) || 1;
            var mp = Math.min(m, 12500);
            var N = nps(m, NG.val('rN') / 100, n), P = ppf(mp * 12, NG.val('rP') / 100, n), E = epf(m, NG.val('rE') / 100, n);
            var lump = N <= 800000 ? N : (N <= 1200000 ? Math.min(600000, N) : N * 0.8), ann = N > 1200000 ? N - lump : 0;
            var pen = ann * NG.val('rA') / 100 / 12;
            NG.setText('cN', f(N)); NG.setText('cP', f(P)); NG.setText('cE', f(E));
            var arr = [['NPS', N, 'kN'], ['PPF', P, 'kP'], ['EPF / VPF', E, 'kE']], top = arr.slice().sort(function (a, b) { return b[1] - a[1]; })[0];
            arr.forEach(function (x) { document.getElementById(x[2]).classList.toggle('ng-best', x === top); });
            NG.setHTML('verdict', S.best.replace('{x}', top[0]).replace('{v}', f(top[1])));
            function row(l, a, b, c) { return '<tr><td>' + l + '</td><td class="text-end">' + a + '</td><td class="text-end">' + b + '</td><td class="text-end">' + c + '</td></tr>'; }
            NG.setHTML('tbl',
                row(S.inv, f(m * 12 * n), f(mp * 12 * n), f(m * 12 * n)) +
                row('<b>' + S.corpus + '</b>', '<b>' + f(N) + '</b>', '<b>' + f(P) + '</b>', '<b>' + f(E) + '</b>') +
                row(S.lump, f(lump), f(P), f(E)) +
                row(S.free, f(Math.min(lump, N * 0.6)), f(P), f(E)) +
                row(S.pension, f(pen), '–', '–') +
                row(S.lock, S.lockN, S.lockP, S.lockE));
            var notes = [S.npsrule, S.regime];
            if (m > 12500) notes.unshift(S.cap);
            if (m * 12 > 250000) notes.push(S.epfcap);
            NG.setHTML('notes', notes.map(function (x) { return '<li>' + x + '</li>'; }).join(''));
        }
        NG.bind(calc);'''
    return dict(
        lang=lang, alternates=ALL, slug='nps-vs-ppf-vs-epf-calculator', image='https://nivesguru.in/res/meta/nps-vs-ppf-vs-epf-calculator.png',
        title=L(lang, 'NPS vs PPF vs EPF Calculator 2026: Which Is Better? | Nivesguru',
                'NPS बनाम PPF बनाम EPF कैलकुलेटर 2026: कौन बेहतर है? | Nivesguru',
                'NPS বনাম PPF বনাম EPF ক্যালকুলেটর 2026: কোনটা ভালো? | Nivesguru'),
        description=L(lang, 'Compare NPS, PPF and EPF/VPF side by side: corpus, tax-free lump sum, pension and lock-in for the same monthly investment. Updated for the December 2025 NPS exit rules.',
                      'एक ही मासिक निवेश पर NPS, PPF और EPF/VPF की तुलना: कुल फ़ंड, टैक्स-फ़्री रकम, पेंशन और लॉक-इन। दिसंबर 2025 के NPS निकासी नियमों के साथ।',
                      'একই মাসিক বিনিয়োগে NPS, PPF আর EPF/VPF-এর তুলনা: মোট তহবিল, করমুক্ত টাকা, পেনশন আর লক-ইন। ডিসেম্বর 2025-এর NPS নিয়ম অনুযায়ী।'),
        app_name=L(lang, 'NPS vs PPF vs EPF Calculator', 'NPS बनाम PPF बनाम EPF कैलकुलेटर', 'NPS বনাম PPF বনাম EPF ক্যালকুলেটর'),
        h1=L(lang, 'NPS vs PPF vs EPF Calculator: Which Is Better for You?', 'NPS बनाम PPF बनाम EPF: आपके लिए कौन बेहतर?', 'NPS বনাম PPF বনাম EPF: আপনার জন্য কোনটা ভালো?'),
        crumb=L(lang, 'NPS vs PPF vs EPF', 'NPS बनाम PPF बनाम EPF', 'NPS বনাম PPF বনাম EPF'),
        tagline=L(lang, 'Same monthly amount in all three · corpus, tax-free lump sum, pension · PPF 7.1% · EPF 8.25% · NPS market-linked',
                  'तीनों में एक जैसी मासिक रकम · फ़ंड, टैक्स-फ़्री रकम, पेंशन · PPF 7.1% · EPF 8.25% · NPS बाज़ार से जुड़ा',
                  'তিনটেতেই একই মাসিক টাকা · তহবিল, করমুক্ত টাকা, পেনশন · PPF 7.1% · EPF 8.25% · NPS বাজার-নির্ভর'),
        basis=L(lang, 'Rates for January–March 2027; NPS exit rules of December 2025', 'जनवरी–मार्च 2027 की दरें; दिसंबर 2025 के NPS नियम', 'জানুয়ারি–মার্চ 2027-এর হার; ডিসেম্বর 2025-এর NPS নিয়ম'),
        form=form, result=result, script=script, content=CONTENT[lang], faqs=FAQ[lang])


CONTENT = {
    'en': '''                    <h2>NPS, PPF and EPF at a glance</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th></th><th>NPS</th><th>PPF</th><th>EPF / VPF</th></tr></thead>
                        <tbody>
                            <tr><td>Return</td><td>Market-linked (equity up to 75%)</td><td>7.1%, fixed each quarter</td><td>8.25% (FY 2025-26)</td></tr>
                            <tr><td>Who can join</td><td>Any Indian aged 18–70</td><td>Any resident Indian</td><td>Salaried employees (VPF on top of EPF)</td></tr>
                            <tr><td>Yearly limit</td><td>None</td><td>₹500 – ₹1.5 lakh</td><td>VPF up to 100% of basic + DA</td></tr>
                            <tr><td>Lock-in</td><td>Until 60</td><td>15 years, extendable</td><td>Until retirement or job loss</td></tr>
                            <tr><td>At the end</td><td>Up to 80% lump sum, at least 20% pension (corpus above ₹12 lakh)</td><td>All of it, tax-free</td><td>All of it, tax-free</td></tr>
                            <tr><td>Tax on deposits (old regime)</td><td>80C + extra ₹50,000 (80CCD(1B))</td><td>80C</td><td>80C</td></tr>
                        </tbody>
                    </table></div>
                    <p>PPF and EPF interest rates are announced by the government (PPF every quarter, EPF every year). NPS has no
                        fixed rate: long-term equity-heavy NPS funds have returned roughly 9–12% a year, but there is no guarantee.</p>

                    <h2>Which should you choose?</h2>
                    <ul>
                        <li><b>Salaried and want safe, tax-free growth:</b> VPF gives the highest safe rate, 8.25%, and your
                            employer deducts it from salary. Interest on your own contributions above ₹2.5 lakh a year is taxable.</li>
                        <li><b>Self-employed, or want money you can reach sooner:</b> PPF. Partial withdrawals start from the
                            7th year and the whole amount is free after 15 years.</li>
                        <li><b>Long horizon and comfortable with market ups and downs:</b> NPS. It usually builds the biggest
                            corpus, and in the old regime it gives an extra ₹50,000 deduction. Part of the money comes back as a
                            pension.</li>
                        <li>Most people do best with a <b>mix</b>: EPF/VPF or PPF for the safe part, NPS or equity funds for growth.</li>
                    </ul>

                    <h2>Example</h2>
                    <p>Suppose you put ₹5,000 a month into each for 25 years. At today's rates, PPF grows to about ₹41 lakh and
                        EPF/VPF to about ₹47.5 lakh, both fully tax-free. NPS at an assumed 10% a year grows to about ₹62 lakh; you can
                        take up to about ₹50 lakh as a lump sum and the rest buys a pension of roughly ₹6,200 a month at 6%.</p>

                    <h2>NPS withdrawal rules from December 2025</h2>
                    <p>For private-sector and self-employed members, PFRDA's December 2025 rules allow the whole corpus to be
                        withdrawn if it is ₹8 lakh or less; between ₹8 and ₹12 lakh, up to ₹6 lakh as a lump sum with the rest in
                        instalments or a pension; and above ₹12 lakh, up to 80% as a lump sum with at least 20% buying a pension.
                        The account can stay open until 85. Government employees keep the 60% lump sum / 40% pension split.</p>

                    <h2>Related calculators</h2>
                    <p><a href="national-pension-system-nps-calculator">NPS calculator</a> · <a href="ppf-calculator">PPF calculator</a> ·
                        <a href="epf-calculator">EPF calculator</a> · <a href="retirement-calculator">Retirement calculator</a> ·
                        <a href="80c-tax-saving-calculator">80C tax-saving planner</a> · <a href="old-vs-new-tax-regime-calculator">Old vs new regime calculator</a></p>
''',
    'hi': '''                    <h2>NPS, PPF और EPF एक नज़र में</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th></th><th>NPS</th><th>PPF</th><th>EPF / VPF</th></tr></thead>
                        <tbody>
                            <tr><td>रिटर्न</td><td>बाज़ार से जुड़ा (75% तक शेयर)</td><td>7.1%, हर तिमाही तय</td><td>8.25% (FY 2025-26)</td></tr>
                            <tr><td>कौन जुड़ सकता है</td><td>18–70 साल का कोई भी भारतीय</td><td>कोई भी भारतीय निवासी</td><td>नौकरीपेशा (EPF के ऊपर VPF)</td></tr>
                            <tr><td>सालाना सीमा</td><td>कोई सीमा नहीं</td><td>₹500 – ₹1.5 लाख</td><td>VPF बेसिक + DA के 100% तक</td></tr>
                            <tr><td>लॉक-इन</td><td>60 की उम्र तक</td><td>15 साल, आगे बढ़ा सकते हैं</td><td>रिटायरमेंट या नौकरी जाने तक</td></tr>
                            <tr><td>आख़िर में</td><td>80% तक एक साथ, कम से कम 20% पेंशन (₹12 लाख से बड़ा फ़ंड)</td><td>पूरा, टैक्स-फ़्री</td><td>पूरा, टैक्स-फ़्री</td></tr>
                            <tr><td>जमा पर टैक्स छूट (पुरानी व्यवस्था)</td><td>80C + ₹50,000 अतिरिक्त (80CCD(1B))</td><td>80C</td><td>80C</td></tr>
                        </tbody>
                    </table></div>
                    <p>PPF और EPF की ब्याज दरें सरकार तय करती है (PPF हर तिमाही, EPF हर साल)। NPS की कोई तय दर नहीं: लंबे समय में
                        ज़्यादा शेयर वाले NPS फ़ंड ने लगभग 9–12% सालाना दिया है, लेकिन इसकी कोई गारंटी नहीं।</p>

                    <h2>आपके लिए कौन-सा?</h2>
                    <ul>
                        <li><b>नौकरीपेशा हैं और सुरक्षित, टैक्स-फ़्री बढ़त चाहिए:</b> VPF सबसे ऊँची सुरक्षित दर (8.25%) देता है और
                            सैलरी से अपने-आप कटता है। साल में ₹2.5 लाख से ज़्यादा अपने योगदान के ब्याज पर टैक्स लगता है।</li>
                        <li><b>स्वरोज़गार हैं या पैसा जल्दी चाहिए हो सकता है:</b> PPF। 7वें साल से आंशिक निकासी, 15 साल बाद पूरा पैसा।</li>
                        <li><b>लंबा समय है और बाज़ार के उतार-चढ़ाव से डर नहीं:</b> NPS। आम तौर पर सबसे बड़ा फ़ंड बनता है और पुरानी
                            व्यवस्था में ₹50,000 की अतिरिक्त छूट मिलती है। पैसे का एक हिस्सा पेंशन के रूप में मिलता है।</li>
                        <li>ज़्यादातर लोगों के लिए <b>मिला-जुला</b> तरीक़ा बेहतर है: सुरक्षित हिस्सा EPF/VPF या PPF में, बढ़त के लिए NPS या इक्विटी फ़ंड।</li>
                    </ul>

                    <h2>उदाहरण</h2>
                    <p>मान लीजिए तीनों में 25 साल तक ₹5,000 महीना डालते हैं। आज की दरों पर PPF लगभग ₹41 लाख और EPF/VPF लगभग ₹47.5 लाख
                        बनता है, दोनों पूरी तरह टैक्स-फ़्री। NPS में 10% सालाना मानें तो लगभग ₹62 लाख बनता है; इसमें से लगभग ₹50 लाख
                        एक साथ ले सकते हैं और बाक़ी से 6% पर लगभग ₹6,200 महीने की पेंशन मिलती है।</p>

                    <h2>दिसंबर 2025 से NPS निकासी के नियम</h2>
                    <p>प्राइवेट नौकरी और स्वरोज़गार वालों के लिए PFRDA के दिसंबर 2025 के नियमों में ₹8 लाख तक का पूरा फ़ंड एक साथ
                        निकाल सकते हैं; ₹8–12 लाख पर ₹6 लाख तक एक साथ और बाक़ी किस्तों या पेंशन में; ₹12 लाख से ऊपर 80% तक एक साथ
                        और कम से कम 20% से पेंशन। खाता 85 साल तक चालू रख सकते हैं। सरकारी कर्मचारियों के लिए 60% / 40% ही है।</p>

                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p><a href="/hi/national-pension-system-nps-calculator">NPS कैलकुलेटर</a> · <a href="/hi/ppf-calculator">PPF कैलकुलेटर</a> ·
                        <a href="/hi/epf-calculator">EPF कैलकुलेटर</a> · <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> ·
                        <a href="/hi/80c-tax-saving-calculator">80C टैक्स बचत प्लानर</a> · <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई कर व्यवस्था</a></p>
''',
    'bn': '''                    <h2>এক নজরে NPS, PPF আর EPF</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th></th><th>NPS</th><th>PPF</th><th>EPF / VPF</th></tr></thead>
                        <tbody>
                            <tr><td>রিটার্ন</td><td>বাজার-নির্ভর (75% পর্যন্ত শেয়ার)</td><td>7.1%, প্রতি ত্রৈমাসিকে ঠিক হয়</td><td>8.25% (FY 2025-26)</td></tr>
                            <tr><td>কে যোগ দিতে পারেন</td><td>18–70 বছরের যেকোনো ভারতীয়</td><td>যেকোনো ভারতীয় নিবাসী</td><td>চাকরিজীবী (EPF-এর ওপর VPF)</td></tr>
                            <tr><td>বছরের সীমা</td><td>সীমা নেই</td><td>₹500 – ₹1.5 লাখ</td><td>VPF বেসিক + DA-র 100% পর্যন্ত</td></tr>
                            <tr><td>লক-ইন</td><td>60 বছর পর্যন্ত</td><td>15 বছর, বাড়ানো যায়</td><td>অবসর বা চাকরি যাওয়া পর্যন্ত</td></tr>
                            <tr><td>শেষে</td><td>80% পর্যন্ত একসঙ্গে, অন্তত 20% পেনশন (₹12 লাখের বেশি তহবিল)</td><td>পুরোটা, করমুক্ত</td><td>পুরোটা, করমুক্ত</td></tr>
                            <tr><td>জমায় করছাড় (পুরনো ব্যবস্থা)</td><td>80C + অতিরিক্ত ₹50,000 (80CCD(1B))</td><td>80C</td><td>80C</td></tr>
                        </tbody>
                    </table></div>
                    <p>PPF আর EPF-এর সুদের হার সরকার ঠিক করে (PPF প্রতি ত্রৈমাসিকে, EPF প্রতি বছর)। NPS-এর কোনো নির্দিষ্ট হার নেই:
                        দীর্ঘমেয়াদে বেশি শেয়ারের NPS ফান্ড বছরে মোটামুটি 9–12% দিয়েছে, তবে তার কোনো নিশ্চয়তা নেই।</p>

                    <h2>আপনার জন্য কোনটা?</h2>
                    <ul>
                        <li><b>চাকরি করেন আর নিরাপদ, করমুক্ত বৃদ্ধি চান:</b> VPF-এ সবচেয়ে বেশি নিরাপদ হার (8.25%), মাইনে থেকে নিজে
                            থেকেই কাটে। বছরে ₹2.5 লাখের বেশি নিজের অবদানের সুদে কর লাগে।</li>
                        <li><b>স্বনিযুক্ত, বা টাকা আগে লাগতে পারে:</b> PPF। 7ম বছর থেকে আংশিক তোলা যায়, 15 বছর পরে পুরোটা।</li>
                        <li><b>সময় অনেক আর বাজারের ওঠানামায় ভয় নেই:</b> NPS। সাধারণত সবচেয়ে বড় তহবিল হয়, আর পুরনো ব্যবস্থায় অতিরিক্ত
                            ₹50,000 ছাড় মেলে। টাকার একটা অংশ পেনশন হিসেবে আসে।</li>
                        <li>বেশিরভাগ মানুষের জন্য <b>মিশিয়ে</b> রাখাই ভালো: নিরাপদ অংশ EPF/VPF বা PPF-এ, বৃদ্ধির জন্য NPS বা ইক্যুইটি ফান্ডে।</li>
                    </ul>

                    <h2>উদাহরণ</h2>
                    <p>ধরা যাক তিনটেতেই 25 বছর ধরে মাসে ₹5,000 রাখছেন। আজকের হারে PPF-এ প্রায় ₹41 লাখ আর EPF/VPF-এ প্রায় ₹47.5 লাখ জমে,
                        দুটোই পুরো করমুক্ত। NPS-এ বছরে 10% ধরলে প্রায় ₹62 লাখ হয়; তার প্রায় ₹50 লাখ একসঙ্গে নিতে পারেন, বাকিটা দিয়ে 6%
                        হারে মাসে প্রায় ₹6,200 পেনশন।</p>

                    <h2>ডিসেম্বর 2025 থেকে NPS তোলার নিয়ম</h2>
                    <p>বেসরকারি চাকরি আর স্বনিযুক্তদের জন্য PFRDA-র ডিসেম্বর 2025-এর নিয়মে ₹8 লাখ পর্যন্ত তহবিল পুরোটা একসঙ্গে তোলা যায়;
                        ₹8–12 লাখে ₹6 লাখ পর্যন্ত একসঙ্গে, বাকিটা কিস্তিতে বা পেনশনে; ₹12 লাখের বেশি হলে 80% পর্যন্ত একসঙ্গে আর অন্তত
                        20% দিয়ে পেনশন। অ্যাকাউন্ট 85 বছর পর্যন্ত চালু রাখা যায়। সরকারি কর্মীদের জন্য 60% / 40%-ই বহাল।</p>

                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p><a href="/bn/national-pension-system-nps-calculator">NPS ক্যালকুলেটর</a> · <a href="/bn/ppf-calculator">PPF ক্যালকুলেটর</a> ·
                        <a href="/bn/epf-calculator">EPF ক্যালকুলেটর</a> · <a href="/bn/retirement-calculator">অবসর পরিকল্পনা ক্যালকুলেটর</a> ·
                        <a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটর</a> · <a href="/bn/old-vs-new-tax-regime-calculator">পুরনো বনাম নতুন কর ব্যবস্থা</a></p>
''',
}

FAQ = {
    'en': [
        ('Which is better, NPS, PPF or EPF?',
         'There is no single winner. EPF/VPF gives the highest safe, tax-free rate for salaried people; PPF suits anyone who wants safe, tax-free savings with a 15-year horizon; NPS usually builds the largest corpus over 20+ years because it invests in shares, but returns are not guaranteed and part of it becomes a pension.'),
        ('Is NPS maturity tax-free?',
         'Up to 60% of the corpus withdrawn at 60 is tax-free under the Income-tax Act. Since December 2025 private-sector members can take up to 80% as a lump sum; the pension bought with the rest is taxed as income each year.'),
        ('What is the PPF interest rate for January–March 2027?',
         '7.1% a year, compounded yearly. The government reviews small-savings rates every quarter.'),
        ('What is the EPF interest rate?',
         '8.25% for FY 2025-26. The same rate applies to voluntary contributions (VPF).'),
        ('Can I invest in NPS, PPF and EPF together?',
         'Yes. Salaried people often have EPF through work, add VPF or PPF for safe savings and NPS for growth. In the old tax regime, PPF, EPF and NPS share the ₹1.5 lakh 80C limit, and NPS gets an extra ₹50,000 under 80CCD(1B).'),
    ],
    'hi': [
        ('NPS, PPF और EPF में कौन बेहतर है?',
         'कोई एक विजेता नहीं। नौकरीपेशा लोगों के लिए EPF/VPF सबसे ऊँची सुरक्षित, टैक्स-फ़्री दर देता है; 15 साल के लिए सुरक्षित, टैक्स-फ़्री बचत चाहने वाले किसी के लिए भी PPF ठीक है; 20+ साल में NPS आम तौर पर सबसे बड़ा फ़ंड बनाता है क्योंकि यह शेयरों में लगता है, लेकिन रिटर्न की गारंटी नहीं और एक हिस्सा पेंशन बनता है।'),
        ('क्या NPS की मैच्योरिटी टैक्स-फ़्री है?',
         '60 पर निकाले गए फ़ंड का 60% तक इनकम-टैक्स क़ानून में टैक्स-फ़्री है। दिसंबर 2025 से प्राइवेट सेक्टर के सदस्य 80% तक एक साथ ले सकते हैं; बाक़ी से मिलने वाली पेंशन हर साल आय में जुड़कर टैक्स होती है।'),
        ('जनवरी–मार्च 2027 में PPF की ब्याज दर क्या है?',
         '7.1% सालाना, सालाना चक्रवृद्धि। सरकार हर तिमाही छोटी बचत योजनाओं की दरें देखती है।'),
        ('EPF की ब्याज दर क्या है?',
         'FY 2025-26 के लिए 8.25%। यही दर अपनी मर्ज़ी से किए गए अतिरिक्त योगदान (VPF) पर भी मिलती है।'),
        ('क्या NPS, PPF और EPF तीनों में साथ निवेश कर सकते हैं?',
         'हाँ। नौकरीपेशा लोगों का EPF कंपनी से होता है; सुरक्षित बचत के लिए VPF या PPF और बढ़त के लिए NPS जोड़ सकते हैं। पुरानी व्यवस्था में PPF, EPF और NPS 80C की ₹1.5 लाख सीमा साझा करते हैं, और NPS पर 80CCD(1B) में ₹50,000 अतिरिक्त मिलते हैं।'),
    ],
    'bn': [
        ('NPS, PPF আর EPF-এর মধ্যে কোনটা ভালো?',
         'একটাই সেরা নয়। চাকরিজীবীদের জন্য EPF/VPF সবচেয়ে বেশি নিরাপদ, করমুক্ত হার দেয়; 15 বছরের নিরাপদ, করমুক্ত সঞ্চয় চাইলে যে কারও জন্য PPF ভালো; 20+ বছরে NPS সাধারণত সবচেয়ে বড় তহবিল গড়ে কারণ এটা শেয়ারে খাটে, তবে রিটার্নের নিশ্চয়তা নেই আর একটা অংশ পেনশন হয়।'),
        ('NPS-এর ম্যাচিউরিটি কি করমুক্ত?',
         '60-এ তোলা তহবিলের 60% পর্যন্ত আয়কর আইনে করমুক্ত। ডিসেম্বর 2025 থেকে বেসরকারি সদস্যরা 80% পর্যন্ত একসঙ্গে নিতে পারেন; বাকিটা দিয়ে কেনা পেনশন প্রতি বছর আয় হিসেবে করযোগ্য।'),
        ('জানুয়ারি–মার্চ 2027-এ PPF-এর সুদের হার কত?',
         'বছরে 7.1%, বার্ষিক চক্রবৃদ্ধি। সরকার প্রতি ত্রৈমাসিকে ক্ষুদ্র সঞ্চয়ের হার পর্যালোচনা করে।'),
        ('EPF-এর সুদের হার কত?',
         'FY 2025-26-এর জন্য 8.25%। নিজের ইচ্ছেয় দেওয়া অতিরিক্ত অবদানেও (VPF) একই হার।'),
        ('NPS, PPF আর EPF তিনটেতেই কি একসঙ্গে রাখা যায়?',
         'হ্যাঁ। চাকরিজীবীদের EPF অফিস থেকেই থাকে; নিরাপদ সঞ্চয়ের জন্য VPF বা PPF আর বৃদ্ধির জন্য NPS যোগ করা যায়। পুরনো ব্যবস্থায় PPF, EPF আর NPS মিলে 80C-র ₹1.5 লাখ সীমা, আর NPS-এ 80CCD(1B)-তে অতিরিক্ত ₹50,000।'),
    ],
}

if __name__ == '__main__':
    for lang in ALL:
        p = compare_page(lang)
        page(p)
        print('built', lang, p['slug'])
