"""SGB redemption calculator (en/hi/bn): money at RBI redemption, interest, and tax after the 1 April 2026 rule change.

Rules used (secondary sources, Dec 2026): from 1 April 2026 the capital gains exemption on SGB redemption applies only to an
individual who subscribed at the original issue and holds to maturity (8 years). Premature redemption with RBI, or redemption of
bonds bought on the exchange, is taxed as long-term capital gain at 12.5% (+4% cess). Interest is 2.5% a year on the issue price,
taxed at slab, with no TDS. Default redemption price is the RBI price reported for the 16 Dec 2026 premature window
(2020-21 Series III, Rs 12,624/g; issue price Rs 4,627/g online).

    cd tools/page-generator && NG_DATE=2026-12-22 python3 p_sgbred.py en && NG_DATE=2026-12-31 python3 p_sgbred.py hi bn

Hindi/Bengali fix (Dec 2026): the calculator charged 12.5% in every taxable case, but a bond bought on the exchange and held
12 months or less is a short-term gain taxed at the slab rate (as the page text says). The English page gets the same fix
from misc_deep.py (SGB_FIX) after this generator runs, so the English output here is left as it was; HIBN_SCRIPT below is
the English script after that fix.
"""
import json, sys
from base import field, select, page
from p_bankfd import L, inr

ALL = ['en', 'hi', 'bn']
ISSUE, RED, G, YRS = 4627, 12624, 10, 6.5

SCRIPT = r'''        function calc() {
            var f = NG.inr, g = NG.val('g'), iss = NG.val('iss'), cost = NG.val('cost') || iss, red = NG.val('red'),
                hold = NG.val('hold'), exit = NG.val('exit'), slab = NG.val('slab') / 100, y = NG.val('yrs');
            if (!g || !iss || !red) return;
            if (hold === 1 && exit === 1) y = 8;
            var amt = red * g, paid = cost * g, interest = iss * g * 0.025 * y, gain = amt - paid;
            var free = hold === 1 && exit === 1, gtax = free || gain <= 0 ? 0 : gain * 0.125 * 1.04, itax = interest * slab * 1.04;
            var net = amt + interest - paid - gtax - itax, ann = y > 0 && paid > 0 ? Math.pow((amt + interest - gtax - itax) / paid, 1 / y) - 1 : 0;
            NG.setText('amt', f(amt)); NG.setText('paid', f(paid)); NG.setText('int', f(interest)); NG.setText('gain', f(gain));
            NG.setText('gtax', f(gtax)); NG.setText('itax', f(itax)); NG.setText('net', f(net)); NG.setText('ann', (ann * 100).toFixed(1) + '%');
            NG.setText('rule', free ? T.free : T.tax);
        }
        NG.bind(calc);'''
# misc_deep.SGB_FIX, applied here to the hi/bn script
HIBN_SCRIPT = (SCRIPT.replace('var free = hold === 1 && exit === 1, gtax = free || gain <= 0 ? 0 : gain * 0.125 * 1.04,',
                              'var free = hold === 1 && exit === 1, st = hold === 2 && y <= 1, gtax = free || gain <= 0 ? 0 : gain * (st ? slab : 0.125) * 1.04,')
               .replace("NG.setText('rule', free ? T.free : T.tax);", "NG.setText('rule', free ? T.free : st ? T.st : T.tax);"))
assert 'st ? slab : 0.125' in HIBN_SCRIPT and 'T.st' in HIBN_SCRIPT


def sgb_page(lang):
    pre = '' if lang == 'en' else f'/{lang}/'
    paid = ISSUE * G; amt = RED * G; gain = amt - paid; gtax = gain * 0.125 * 1.04
    intr = ISSUE * G * 0.025 * YRS; intr8 = ISSUE * G * 0.025 * 8
    ex = dict(paid=inr(paid), amt=inr(amt), gain=inr(gain), gtax=inr(gtax), intr=inr(intr), intr8=inr(intr8), x=f'{RED / ISSUE:.2f}')
    T = dict(free=L(lang, 'Original subscriber holding to maturity: the gain is tax-free. Only the interest is taxed, at your slab.',
                    'मूल ख़रीदार, मैच्योरिटी तक: मुनाफ़ा टैक्स-फ़्री। सिर्फ़ ब्याज पर आपके स्लैब से टैक्स।',
                    'মূল গ্রাহক, মেয়াদ পর্যন্ত: লাভ করমুক্ত। শুধু সুদে আপনার স্ল্যাব অনুযায়ী কর।'),
             tax=L(lang, 'From 1 April 2026 this gain is taxable: long-term capital gain at 12.5% plus 4% cess, with no indexation.',
                   '1 अप्रैल 2026 से यह मुनाफ़ा टैक्सेबल है: 12.5% लॉन्ग-टर्म कैपिटल गेन टैक्स और 4% सेस, बिना इंडेक्सेशन।',
                   '1 এপ্রিল 2026 থেকে এই লাভ করযোগ্য: 12.5% দীর্ঘমেয়াদি মূলধনী লাভ কর আর 4% সেস, ইনডেক্সেশন ছাড়া।'))
    if lang != 'en':
        T['st'] = L(lang, '', 'स्टॉक एक्सचेंज से ख़रीदा और 12 महीने या उससे कम रखा: मुनाफ़ा शॉर्ट-टर्म है, आपके स्लैब और 4% सेस से टैक्स।',
                    'স্টক এক্সচেঞ্জ থেকে কেনা আর 12 মাস বা তার কম রাখা: লাভ স্বল্পমেয়াদি, আপনার স্ল্যাব আর 4% সেসে কর।')
    form = (field('g', L(lang, 'Grams you hold', 'आपके पास कितने ग्राम', 'আপনার কাছে কত গ্রাম'), G, 1, 4000, 1, prefix='', suffix='g')
            + field('iss', L(lang, 'Issue price per gram', 'प्रति ग्राम इश्यू प्राइस', 'প্রতি গ্রাম ইস্যু মূল্য'), ISSUE, 2500, 6500, 1, slider=False,
                    help=L(lang, 'Printed on your SGB holding statement. Interest is paid on this price.', 'आपके SGB स्टेटमेंट पर लिखा होता है। ब्याज इसी पर मिलता है।', 'আপনার SGB স্টেটমেন্টে লেখা থাকে। সুদ এর ওপরেই হয়।'))
            + field('cost', L(lang, 'What you paid per gram', 'आपने प्रति ग्राम कितना दिया', 'আপনি প্রতি গ্রাম কত দিয়েছেন'), ISSUE, 2500, 16000, 1, slider=False,
                    help=L(lang, 'Same as the issue price if you applied at issue; your purchase price if you bought on the stock exchange.',
                           'इश्यू पर लिया तो इश्यू प्राइस; स्टॉक एक्सचेंज से ख़रीदा तो ख़रीद का भाव।', 'ইস্যুতে নিলে ইস্যু মূল্য; স্টক এক্সচেঞ্জ থেকে কিনলে কেনার দাম।'))
            + field('red', L(lang, 'Redemption price per gram', 'प्रति ग्राम रिडेम्पशन प्राइस', 'প্রতি গ্রাম রিডেম্পশন মূল্য'), RED, 5000, 20000, 1,
                    help=L(lang, f'Starts at ₹{RED:,} a gram, the RBI price reported for the 16 December 2026 window. RBI announces a new price before each window.',
                           f'शुरुआत में ₹{RED:,} प्रति ग्राम, 16 दिसंबर 2026 की विंडो का RBI भाव। हर विंडो से पहले RBI नया भाव बताता है।',
                           f'শুরুতে প্রতি গ্রাম ₹{RED:,}, 16 ডিসেম্বর 2026-এর উইন্ডোর RBI দর। প্রতি উইন্ডোর আগে RBI নতুন দর জানায়।'))
            + select('hold', L(lang, 'How you got the bond', 'बॉन्ड कैसे लिया', 'বন্ড কীভাবে নিয়েছেন'),
                     [(1, L(lang, 'Applied at original issue', 'मूल इश्यू में आवेदन किया', 'মূল ইস্যুতে আবেদন করেছি')), (2, L(lang, 'Bought on the stock exchange', 'स्टॉक एक्सचेंज से ख़रीदा', 'স্টক এক্সচেঞ্জ থেকে কিনেছি'))], 1)
            + select('exit', L(lang, 'When you redeem with RBI', 'RBI से कब रिडीम', 'RBI-তে কখন রিডিম'),
                     [(2, L(lang, 'Early (after 5 years, on an interest date)', 'जल्दी (5 साल बाद, ब्याज की तारीख़ पर)', 'আগে (5 বছর পর, সুদের তারিখে)')), (1, L(lang, 'At maturity (8 years)', 'मैच्योरिटी पर (8 साल)', 'মেয়াদ শেষে (8 বছর)'))], 2)
            + field('yrs', L(lang, 'Years you held the bond', 'कितने साल रखा', 'কত বছর রেখেছেন'), YRS, 0.5, 8, 0.5, prefix='', suffix=L(lang, 'yrs', 'साल', 'বছর'),
                    help=L(lang, 'Used for interest. At maturity for an original subscriber this is 8.',
                           'ब्याज के लिए, और एक्सचेंज से ख़रीदा हो तो 12 महीने की जाँच के लिए। मूल ख़रीदार की मैच्योरिटी पर यह 8 है।',
                           'সুদের জন্য, আর এক্সচেঞ্জ থেকে কিনলে 12 মাসের হিসাবের জন্য। মূল গ্রাহকের মেয়াদ শেষে এটা 8।'))
            + select('slab', L(lang, 'Your income tax slab', 'आपका इनकम टैक्स स्लैब', 'আপনার আয়কর স্ল্যাব'), [(0, '0%'), (5, '5%'), (10, '10%'), (15, '15%'), (20, '20%'), (25, '25%'), (30, '30%')], 30))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Your SGB redemption', 'आपका SGB रिडेम्पशन', 'আপনার SGB রিডেম্পশন')}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'RBI pays you', 'RBI आपको देगा', 'RBI আপনাকে দেবে')}</small><span class="ng-big" id="amt">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'You paid', 'आपने लगाया', 'আপনি দিয়েছেন')}</small><b id="paid">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Capital gain', 'कैपिटल गेन', 'মূলধনী লাভ')}</small><b id="gain">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Interest received (2.5%)', 'मिला ब्याज (2.5%)', 'পাওয়া সুদ (2.5%)')}</small><b id="int">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Tax on gain', 'मुनाफ़े पर टैक्स', 'লাভে কর')}</small><b id="gtax">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Tax on interest', 'ब्याज पर टैक्स', 'সুদে কর')}</small><b id="itax">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Yearly return after tax', 'टैक्स के बाद सालाना रिटर्न', 'কর বাদে বার্ষিক রিটার্ন')}</small><b id="ann">–</b></div></div>
                                    <div class="col-12"><div class="ng-kpi ng-best ng-nolabel"><small>{L(lang, 'Profit after tax', 'टैक्स के बाद मुनाफ़ा', 'কর বাদে লাভ')}</small><b id="net">–</b></div></div>
                                </div>
                                <p class="small mb-0" id="rule"></p>'''
    script = 'var T = ' + json.dumps(T, ensure_ascii=False) + ';\n' + (SCRIPT if lang == 'en' else HIBN_SCRIPT)
    links = (f'<a href="{pre}sgb-calculator">' + L(lang, 'SGB calculator', 'SGB कैलकुलेटर', 'SGB ক্যালকুলেটর') + '</a>'
             + (' · <a href="sovereign-gold-bond-calculator">Sovereign gold bond returns</a>' if lang == 'en' else '')
             + f' · <a href="{pre}income-tax-calculator">' + L(lang, 'Income tax calculator', 'इनकम टैक्स कैलकुलेटर', 'আয়কর ক্যালকুলেটর') + '</a>'
             + f' · <a href="{pre}fixed-deposit-fd-calculator">' + L(lang, 'FD calculator', 'FD कैलकुलेटर', 'FD ক্যালকুলেটর') + '</a>')
    content = {
        'en': f'''                    <h2>How RBI fixes the redemption price</h2>
                    <p>RBI pays the <b>simple average of the closing price of 999-purity gold</b> published by the India Bullion and Jewellers Association
                        (IBJA) for the three business days before the redemption date. It announces the price a few days before each window, so the
                        figure changes every time. Enter the latest price in the calculator.</p>
                    <h2>Early redemption or wait for maturity?</h2>
                    <p>SGBs run for <b>8 years</b>. From the 5th year you can redeem early with RBI, but only on an interest payment date (every six months),
                        by asking your bank, post office, broker or RBI Retail Direct before the window closes. You can also sell on the stock exchange at
                        any time, usually at a small discount to the gold price.</p>
                    <h2>Tax after 1 April 2026</h2>
                    <ul>
                        <li><b>Applied at issue and held to maturity:</b> the capital gain is tax-free.</li>
                        <li><b>Redeemed early with RBI:</b> from 1 April 2026 the gain is taxed as long-term capital gain at 12.5% (+4% cess), even for original subscribers.</li>
                        <li><b>Bought on the stock exchange:</b> the gain is taxable when you redeem, at 12.5% if held over 12 months, otherwise at your slab.</li>
                        <li><b>Interest</b> (2.5% a year on the issue price, paid every six months) is always taxed at your slab. No TDS is deducted, so show it in your return.</li>
                    </ul>
                    <p>These rules come from the Finance Act 2026 as reported. Check with a tax adviser before a large redemption.</p>
                    <h2>An example</h2>
                    <p>10 grams bought at issue for ₹{ISSUE:,} a gram ({ex['paid']}) and redeemed early at ₹{RED:,} pays {ex['amt']}, {ex['x']} times the money.
                        The gain of {ex['gain']} now carries about {ex['gtax']} of tax. Over {YRS} years you would also have received about {ex['intr']} of interest.
                        Held to maturity instead, the gain would be tax-free and interest would total about {ex['intr8']}, but the gold price on that day could be higher or lower.</p>
                    <h2>Related calculators</h2>
                    <p>{links}</p>
''',
        'hi': f'''                    <h2>RBI रिडेम्पशन प्राइस कैसे तय करता है</h2>
                    <p>RBI रिडेम्पशन की तारीख़ से पहले के तीन कारोबारी दिनों में India Bullion and Jewellers Association (IBJA) के
                        <b>999 शुद्धता वाले सोने के क्लोज़िंग भाव का साधारण औसत</b> देता है। हर विंडो से कुछ दिन पहले भाव घोषित होता है, इसलिए यह हर बार बदलता है।
                        कैलकुलेटर में ताज़ा भाव डालें।</p>
                    <h2>जल्दी रिडीम करें या मैच्योरिटी तक रुकें?</h2>
                    <p>SGB <b>8 साल</b> का होता है। 5वें साल से RBI से जल्दी रिडीम कर सकते हैं, पर सिर्फ़ ब्याज की तारीख़ पर (हर छह महीने), विंडो बंद होने से पहले
                        अपने बैंक, पोस्ट ऑफ़िस, ब्रोकर या RBI Retail Direct से अर्ज़ी देकर। स्टॉक एक्सचेंज पर कभी भी बेच सकते हैं, आम तौर पर सोने के भाव से थोड़ा कम पर।</p>
                    <h2>1 अप्रैल 2026 के बाद टैक्स</h2>
                    <ul>
                        <li><b>इश्यू में लिया, मैच्योरिटी तक रखा:</b> कैपिटल गेन टैक्स-फ़्री।</li>
                        <li><b>RBI से जल्दी रिडीम:</b> 1 अप्रैल 2026 से मुनाफ़े पर 12.5% (+4% सेस) लॉन्ग-टर्म कैपिटल गेन टैक्स, मूल ख़रीदारों के लिए भी।</li>
                        <li><b>स्टॉक एक्सचेंज से ख़रीदा:</b> रिडीम करने पर मुनाफ़ा टैक्सेबल, 12 महीने से ज़्यादा रखा तो 12.5%, वरना आपके स्लैब से।</li>
                        <li><b>ब्याज</b> (इश्यू प्राइस पर सालाना 2.5%, हर छह महीने) पर हमेशा स्लैब से टैक्स। TDS नहीं कटता, इसलिए रिटर्न में दिखाएँ।</li>
                    </ul>
                    <p>ये नियम Finance Act 2026 की रिपोर्टों पर आधारित हैं। बड़ी रकम रिडीम करने से पहले टैक्स सलाहकार से पूछ लें।</p>
                    <h2>एक उदाहरण</h2>
                    <p>इश्यू में ₹{ISSUE:,} प्रति ग्राम पर 10 ग्राम ({ex['paid']}), ₹{RED:,} पर जल्दी रिडीम करने पर {ex['amt']} मिलते हैं, पैसा {ex['x']} गुना।
                        {ex['gain']} के मुनाफ़े पर अब लगभग {ex['gtax']} टैक्स। {YRS} साल में लगभग {ex['intr']} ब्याज भी मिला।
                        मैच्योरिटी तक रखते तो मुनाफ़ा टैक्स-फ़्री और ब्याज लगभग {ex['intr8']}, पर उस दिन सोने का भाव ऊपर या नीचे हो सकता है।</p>
                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p>{links}</p>
''',
        'bn': f'''                    <h2>RBI কীভাবে রিডেম্পশন মূল্য ঠিক করে</h2>
                    <p>RBI রিডেম্পশনের তারিখের আগের তিন কাজের দিনে India Bullion and Jewellers Association (IBJA)-র প্রকাশিত
                        <b>999 বিশুদ্ধতার সোনার ক্লোজিং দামের সরল গড়</b> দেয়। প্রতি উইন্ডোর কয়েক দিন আগে দর ঘোষণা হয়, তাই প্রতিবার বদলায়। ক্যালকুলেটরে সর্বশেষ দর বসান।</p>
                    <h2>আগে রিডিম করবেন, না মেয়াদ পর্যন্ত অপেক্ষা?</h2>
                    <p>SGB-র মেয়াদ <b>8 বছর</b>। 5ম বছর থেকে RBI-তে আগে রিডিম করা যায়, তবে শুধু সুদের তারিখে (প্রতি ছয় মাসে), উইন্ডো বন্ধের আগে আপনার ব্যাংক,
                        পোস্ট অফিস, ব্রোকার বা RBI Retail Direct-এ আবেদন করে। স্টক এক্সচেঞ্জে যেকোনো সময় বেচা যায়, সাধারণত সোনার দামের চেয়ে একটু কমে।</p>
                    <h2>1 এপ্রিল 2026-এর পর কর</h2>
                    <ul>
                        <li><b>ইস্যুতে নিয়ে মেয়াদ পর্যন্ত রাখলে:</b> মূলধনী লাভ করমুক্ত।</li>
                        <li><b>RBI-তে আগে রিডিম:</b> 1 এপ্রিল 2026 থেকে লাভে 12.5% (+4% সেস) দীর্ঘমেয়াদি মূলধনী লাভ কর, মূল গ্রাহকদেরও।</li>
                        <li><b>স্টক এক্সচেঞ্জ থেকে কেনা:</b> রিডিমে লাভ করযোগ্য, 12 মাসের বেশি রাখলে 12.5%, নইলে আপনার স্ল্যাবে।</li>
                        <li><b>সুদ</b> (ইস্যু মূল্যে বছরে 2.5%, প্রতি ছয় মাসে) সবসময় স্ল্যাবে করযোগ্য। TDS কাটে না, তাই রিটার্নে দেখান।</li>
                    </ul>
                    <p>এই নিয়ম Finance Act 2026-এর খবরের ভিত্তিতে। বড় অঙ্ক রিডিমের আগে কর পরামর্শদাতাকে জিজ্ঞেস করুন।</p>
                    <p class="small text-muted">এখানের সব নিয়ম ভারতের: RBI-র সভরেন গোল্ড বন্ড প্রকল্প আর ভারতের আয়কর।</p>
                    <h2>একটা উদাহরণ</h2>
                    <p>ইস্যুতে প্রতি গ্রাম ₹{ISSUE:,}-এ 10 গ্রাম ({ex['paid']}), ₹{RED:,}-এ আগে রিডিম করলে {ex['amt']} পাবেন, টাকা {ex['x']} গুণ।
                        {ex['gain']} লাভে এখন প্রায় {ex['gtax']} কর। {YRS} বছরে প্রায় {ex['intr']} সুদও পেয়েছেন।
                        মেয়াদ পর্যন্ত রাখলে লাভ করমুক্ত আর সুদ প্রায় {ex['intr8']}, তবে সেদিন সোনার দাম বেশি বা কম হতে পারে।</p>
                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p>{links}</p>
''',
    }[lang]
    faqs = {
        'en': [('How is the SGB redemption price calculated?', 'It is the simple average of IBJA closing prices for 999-purity gold over the three business days before the redemption date. RBI announces it before each window.'),
               ('Is SGB premature redemption tax-free?', 'Not from 1 April 2026. Only an original subscriber who holds to maturity gets the tax-free gain. Early redemption with RBI is taxed as long-term capital gain at 12.5% plus cess.'),
               ('When can I redeem SGB early?', 'After 5 years from the issue date, on the interest payment dates that fall every six months. Apply through your bank, post office, broker or RBI Retail Direct before the window closes.'),
               ('Is SGB interest taxable?', 'Yes. The 2.5% yearly interest is added to your income and taxed at your slab. No TDS is deducted.')],
        'hi': [('SGB रिडेम्पशन प्राइस कैसे तय होता है?', 'रिडेम्पशन से पहले के तीन कारोबारी दिनों में 999 शुद्धता वाले सोने के IBJA क्लोज़िंग भाव का साधारण औसत। RBI हर विंडो से पहले घोषित करता है।'),
               ('क्या SGB का जल्दी रिडेम्पशन टैक्स-फ़्री है?', '1 अप्रैल 2026 से नहीं। सिर्फ़ मूल ख़रीदार को मैच्योरिटी तक रखने पर मुनाफ़ा टैक्स-फ़्री मिलता है। RBI से जल्दी रिडीम करने पर 12.5% और सेस।'),
               ('SGB जल्दी कब रिडीम कर सकते हैं?', 'इश्यू की तारीख़ से 5 साल बाद, हर छह महीने की ब्याज तारीख़ पर। विंडो बंद होने से पहले बैंक, पोस्ट ऑफ़िस, ब्रोकर या RBI Retail Direct से अर्ज़ी दें।'),
               ('क्या SGB के ब्याज पर टैक्स लगता है?', 'हाँ। सालाना 2.5% ब्याज आय में जुड़ता है और स्लैब से टैक्स लगता है। TDS नहीं कटता।')],
        'bn': [('SGB রিডেম্পশন মূল্য কীভাবে ঠিক হয়?', 'রিডেম্পশনের আগের তিন কাজের দিনে 999 বিশুদ্ধতার সোনার IBJA ক্লোজিং দামের সরল গড়। RBI প্রতি উইন্ডোর আগে ঘোষণা করে।'),
               ('SGB আগে রিডিম করলে কি করমুক্ত?', '1 এপ্রিল 2026 থেকে না। শুধু মূল গ্রাহক মেয়াদ পর্যন্ত রাখলে লাভ করমুক্ত। RBI-তে আগে রিডিমে 12.5% আর সেস।'),
               ('SGB কখন আগে রিডিম করা যায়?', 'ইস্যুর তারিখ থেকে 5 বছর পর, প্রতি ছয় মাসের সুদের তারিখে। উইন্ডো বন্ধের আগে ব্যাংক, পোস্ট অফিস, ব্রোকার বা RBI Retail Direct-এ আবেদন করুন।'),
               ('SGB-র সুদে কি কর লাগে?', 'হ্যাঁ। বছরে 2.5% সুদ আয়ে যোগ হয় আর স্ল্যাবে কর লাগে। TDS কাটে না।')],
    }[lang]
    return dict(lang=lang, alternates=ALL, published='2026-12-22T10:00:00+05:30', slug='sgb-redemption-calculator', image='https://nivesguru.in/res/meta/sgb-redemption-calculator.png',
                title=L(lang, 'SGB Redemption Calculator 2026: Premature Redemption Value & Tax | Nivesguru',
                        'SGB रिडेम्पशन कैलकुलेटर 2026: जल्दी रिडीम पर कितना पैसा और टैक्स | Nivesguru',
                        'SGB রিডেম্পশন ক্যালকুলেটর 2026: আগে রিডিমে কত টাকা আর কর | Nivesguru'),
                description=L(lang, f'SGB redemption calculator: what RBI pays at today\'s redemption price (₹{RED:,}/g on 16 Dec 2026), your gain, 2.5% interest, and the new 12.5% tax on early redemption from April 2026.',
                              f'SGB रिडेम्पशन कैलकुलेटर: RBI के रिडेम्पशन भाव (16 दिसंबर 2026 को ₹{RED:,}/ग्राम) पर कितना मिलेगा, मुनाफ़ा, 2.5% ब्याज और अप्रैल 2026 से जल्दी रिडीम पर 12.5% टैक्स।',
                              f'SGB রিডেম্পশন ক্যালকুলেটর: RBI-র রিডেম্পশন দরে (16 ডিসেম্বর 2026-এ ₹{RED:,}/গ্রাম) কত পাবেন, লাভ, 2.5% সুদ আর এপ্রিল 2026 থেকে আগে রিডিমে 12.5% কর।'),
                app_name=L(lang, 'SGB Redemption Calculator', 'SGB रिडेम्पशन कैलकुलेटर', 'SGB রিডেম্পশন ক্যালকুলেটর'),
                h1=L(lang, 'SGB Redemption Calculator', 'SGB रिडेम्पशन कैलकुलेटर', 'SGB রিডেম্পশন ক্যালকুলেটর'),
                crumb=L(lang, 'SGB redemption', 'SGB रिडेम्पशन', 'SGB রিডেম্পশন'),
                tagline=L(lang, 'RBI redemption price · interest · tax after April 2026', 'RBI रिडेम्पशन भाव · ब्याज · अप्रैल 2026 के बाद टैक्स', 'RBI রিডেম্পশন দর · সুদ · এপ্রিল 2026-এর পর কর'),
                basis=L(lang, 'Tax rules from 1 April 2026; enter RBI\'s latest price', '1 अप्रैल 2026 के टैक्स नियम; RBI का ताज़ा भाव डालें', '1 এপ্রিল 2026-এর কর নিয়ম; RBI-র সর্বশেষ দর বসান'),
                form=form, result=result, script=script, content=content, faqs=faqs)


if __name__ == '__main__':
    for lang in sys.argv[1:] or ALL:     # build_taxseason.sh builds en and hi/bn separately (different NG_DATE)
        p = sgb_page(lang); page(p); print('built', lang, p['slug'])
