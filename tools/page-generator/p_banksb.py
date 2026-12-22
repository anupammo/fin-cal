"""Savings account interest calculators for HDFC, ICICI, Axis, Kotak, Canara and IDBI Bank, in English, Hindi and Bengali.

Same approach as the other bank pages: no exact current rate is quoted; the reader enters the bank's rate. Interest is
worked out on the average balance and credited quarterly. Worked examples are computed here.

    cd tools/page-generator && NG_DATE=2026-12-22 python3 p_banksb.py
"""
import json
from base import field, check, page
from p_bankfd import BANKS, ALL, L, inr

SB_RATE = 2.5
FD_RATE = 6.5

SCRIPT = r'''        function calc() {
            var f = NG.inr, b = NG.val('amt'), r = NG.val('rate'), fr = NG.val('fdr'), sen = document.getElementById('sen').checked;
            if (!b) return;
            var yr = b * (Math.pow(1 + r / 400, 4) - 1), q = b * r / 400, fdI = b * (Math.pow(1 + fr / 400, 4) - 1);
            NG.setText('yr', f(yr)); NG.setText('q', f(q)); NG.setText('mo', f(yr / 12)); NG.setText('fdI', f(fdI));
            NG.setText('gap', f(Math.max(fdI - yr, 0)));
            var cap = sen ? 50000 : 10000, free = Math.min(yr, cap);
            NG.setText('tax', (sen ? T.ttb : T.tta).replace('{x}', f(free)).replace('{l}', f(cap)));
        }
        NG.bind(calc);'''


def sb_page(key, lang):
    b = BANKS[key]; n = b['n']
    pre = '' if lang == 'en' else f'/{lang}/'
    y1 = 100000 * ((1 + SB_RATE / 400) ** 4 - 1); f1 = 100000 * ((1 + FD_RATE / 400) ** 4 - 1)
    ex = dict(y1=inr(y1), f1=inr(f1), d1=inr(f1 - y1), d5=inr(5 * (f1 - y1)))
    T = dict(tta=L(lang, 'Old regime: {x} of this is tax-free under 80TTA (limit {l} a year). In the new regime it is all taxable. Banks do not deduct TDS on savings interest.',
                   'पुरानी व्यवस्था: इसमें से {x} 80TTA में टैक्स-फ़्री (सीमा {l} सालाना)। नई व्यवस्था में पूरा टैक्सेबल। बचत खाते के ब्याज पर TDS नहीं कटता।',
                   'পুরনো ব্যবস্থা: এর মধ্যে {x} 80TTA-তে করমুক্ত (সীমা বছরে {l})। নতুন ব্যবস্থায় পুরোটাই করযোগ্য। সেভিংসের সুদে TDS কাটে না।'),
             ttb=L(lang, 'Old regime, 60+: {x} is tax-free under 80TTB (limit {l} a year for savings, FD and RD interest together). In the new regime it is all taxable.',
                   'पुरानी व्यवस्था, 60+: {x} 80TTB में टैक्स-फ़्री (बचत, FD और RD के ब्याज को मिलाकर सीमा {l} सालाना)। नई व्यवस्था में पूरा टैक्सेबल।',
                   'পুরনো ব্যবস্থা, 60+: {x} 80TTB-তে করমুক্ত (সেভিংস, FD আর RD-র সুদ মিলিয়ে সীমা বছরে {l})। নতুন ব্যবস্থায় পুরোটাই করযোগ্য।'))
    form = (field('amt', L(lang, 'Average balance in the account', 'खाते में औसत बैलेंस', 'অ্যাকাউন্টে গড় ব্যালান্স'), 100000, 1000, 5000000, 1000)
            + field('rate', L(lang, f'{n} savings interest rate', f'{n} बचत खाते की ब्याज दर', f'{n} সেভিংস অ্যাকাউন্টের সুদের হার'), SB_RATE, 2, 8, 0.05, prefix='', suffix='%',
                    help=L(lang, f'Starts at a typical {SB_RATE}%. Check {n}\'s current rate for your balance; some banks pay more on larger balances.',
                           f'शुरुआत में आम {SB_RATE}% है। अपने बैलेंस के लिए {n} की आज की दर देखें; कुछ बैंक बड़े बैलेंस पर ज़्यादा देते हैं।',
                           f'শুরুতে সাধারণ {SB_RATE}%। আপনার ব্যালান্সের জন্য {n}-এর আজকের হার দেখুন; কিছু ব্যাংক বড় ব্যালান্সে বেশি দেয়।'))
            + field('fdr', L(lang, '1-year FD rate, to compare', 'तुलना के लिए 1 साल की FD दर', 'তুলনার জন্য 1 বছরের FD হার'), FD_RATE, 3, 9, 0.05, prefix='', suffix='%', slider=False)
            + check('sen', L(lang, 'I am 60 or older', 'मेरी उम्र 60 या ज़्यादा है', 'আমার বয়স 60 বা বেশি'), False))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, f'Interest on your {n} savings account', f'आपके {n} बचत खाते पर ब्याज', f'আপনার {n} সেভিংস অ্যাকাউন্টে সুদ')}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'Interest in a year', 'साल भर का ब्याज', 'বছরে সুদ')}</small><span class="ng-big" id="yr">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Credited each quarter', 'हर तिमाही जमा', 'প্রতি ত্রৈমাসিকে জমা')}</small><b id="q">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Per month, on average', 'औसतन हर महीने', 'গড়ে প্রতি মাসে')}</small><b id="mo">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Same money in a 1-year FD', 'यही पैसा 1 साल की FD में', 'একই টাকা 1 বছরের FD-তে')}</small><b id="fdI">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi ng-best ng-nolabel"><small>{L(lang, 'Extra you could earn', 'कितना ज़्यादा मिल सकता है', 'কত বেশি পেতে পারেন')}</small><b id="gap">–</b></div></div>
                                </div>
                                <p class="small mb-0" id="tax"></p>'''
    script = 'var T = ' + json.dumps(T, ensure_ascii=False) + ';\n' + SCRIPT
    olinks = ' · '.join(f'<a href="{pre}{k}-sb-calculator">{BANKS[k]["n"]}</a>' for k in BANKS if k != key)
    olinks += f' · <a href="{pre}{key}-fd-calculator">{n} FD</a> · <a href="{pre}{key}-rd-calculator">{n} RD</a> · <a href="{pre}sb-calculator">' + L(lang, 'Savings account calculator', 'बचत खाता कैलकुलेटर', 'সেভিংস অ্যাকাউন্ট ক্যালকুলেটর') + '</a>'
    content = {
        'en': f'''                    <h2>About {n} savings accounts</h2>
                    <p>{b['en']}</p>
                    <h2>How savings account interest is calculated</h2>
                    <p>Interest is worked out on the balance at the end of <b>each day</b> and credited to the account every quarter (some banks
                        credit monthly). Money that sits in the account for more days earns more, even within a month.</p>
                    <p class="ng-formula">Yearly interest ≈ average balance × rate (credited quarterly)</p>
                    <h2>Savings account vs FD</h2>
                    <p>₹1 lakh left in a savings account at {SB_RATE}% earns about <b>{ex['y1']}</b> a year. The same amount in a 1-year FD at {FD_RATE}%
                        earns about {ex['f1']}: {ex['d1']} more, or {ex['d5']} on ₹5 lakh. Keep one to two months' spending in savings and move the rest to an
                        FD, RD or an <b>auto-sweep</b> deposit, where money above a set limit moves into an FD automatically and comes back when you need it.
                        Ask {n} about its sweep-in or flexi deposit option in the {b['app']} app.</p>
                    <h2>Tax on savings interest</h2>
                    <ul>
                        <li><b>Old regime:</b> up to ₹10,000 a year of savings-account interest is tax-free under section 80TTA.</li>
                        <li><b>Senior citizens (old regime):</b> up to ₹50,000 of interest from savings, FDs and RDs together under 80TTB.</li>
                        <li><b>New regime:</b> no such deduction; the interest is added to your income.</li>
                        <li>Banks do not deduct TDS on savings interest, but you must show it in your tax return.</li>
                    </ul>
                    <h2>Good habits</h2>
                    <ul>
                        <li>Know the minimum-balance rule for your account variant so you are not charged needlessly.</li>
                        <li>Add a nominee; it takes two minutes in the app or at a branch.</li>
                        <li>Keep KYC up to date, or transactions can be blocked.</li>
                        <li>{n} will never ask for your OTP, PIN or password by phone, SMS or link.</li>
                    </ul>
                    <h2>Other banks and calculators</h2>
                    <p>{olinks}</p>
''',
        'hi': f'''                    <h2>{n} बचत खाते के बारे में</h2>
                    <p>{b['hi']}</p>
                    <h2>बचत खाते पर ब्याज कैसे बनता है</h2>
                    <p>ब्याज <b>हर दिन</b> के आख़िरी बैलेंस पर गिना जाता है और हर तिमाही खाते में जमा होता है (कुछ बैंक हर महीने)। पैसा जितने ज़्यादा दिन खाते में
                        रहता है, उतना ज़्यादा ब्याज बनता है, महीने के बीच में भी।</p>
                    <p class="ng-formula">साल का ब्याज ≈ औसत बैलेंस × दर (हर तिमाही जमा)</p>
                    <h2>बचत खाता बनाम FD</h2>
                    <p>₹1 लाख बचत खाते में {SB_RATE}% पर साल में लगभग <b>{ex['y1']}</b> कमाता है। यही रकम 1 साल की FD में {FD_RATE}% पर लगभग {ex['f1']}:
                        {ex['d1']} ज़्यादा, या ₹5 लाख पर {ex['d5']}। बचत खाते में 1–2 महीने का ख़र्च रखें और बाक़ी FD, RD या <b>ऑटो-स्वीप</b> में, जहाँ तय सीमा से
                        ऊपर का पैसा अपने-आप FD में चला जाता है और ज़रूरत पर वापस आ जाता है। {b['app']} ऐप में {n} के स्वीप-इन या फ़्लेक्सी डिपॉज़िट के बारे में देखें।</p>
                    <h2>बचत के ब्याज पर टैक्स</h2>
                    <ul>
                        <li><b>पुरानी व्यवस्था:</b> धारा 80TTA में बचत खाते के ब्याज पर साल में ₹10,000 तक छूट।</li>
                        <li><b>वरिष्ठ नागरिक (पुरानी व्यवस्था):</b> 80TTB में बचत, FD और RD के ब्याज पर मिलाकर ₹50,000 तक।</li>
                        <li><b>नई व्यवस्था:</b> यह छूट नहीं; ब्याज आय में जुड़ता है।</li>
                        <li>बचत के ब्याज पर TDS नहीं कटता, पर रिटर्न में दिखाना ज़रूरी है।</li>
                    </ul>
                    <h2>अच्छी आदतें</h2>
                    <ul>
                        <li>अपने खाते की मिनिमम बैलेंस शर्त जान लें, ताकि बेवजह चार्ज न कटे।</li>
                        <li>नॉमिनी ज़रूर जोड़ें; ऐप या शाखा में 2 मिनट का काम है।</li>
                        <li>KYC अपडेट रखें, वरना लेन-देन रुक सकता है।</li>
                        <li>{n} कभी फ़ोन, SMS या लिंक पर OTP, PIN या पासवर्ड नहीं माँगता।</li>
                    </ul>
                    <h2>दूसरे बैंक और कैलकुलेटर</h2>
                    <p>{olinks}</p>
''',
        'bn': f'''                    <h2>{n} সেভিংস অ্যাকাউন্ট সম্পর্কে</h2>
                    <p>{b['bn']}</p>
                    <h2>সেভিংস অ্যাকাউন্টে সুদ কীভাবে হয়</h2>
                    <p>সুদ হিসাব হয় <b>প্রতিদিনের</b> শেষ ব্যালান্সে, আর প্রতি ত্রৈমাসিকে অ্যাকাউন্টে জমা পড়ে (কিছু ব্যাংক প্রতি মাসে)। টাকা যত বেশি দিন অ্যাকাউন্টে থাকে,
                        তত বেশি সুদ, মাসের মাঝেও।</p>
                    <p class="ng-formula">বছরের সুদ ≈ গড় ব্যালান্স × হার (প্রতি ত্রৈমাসিকে জমা)</p>
                    <h2>সেভিংস অ্যাকাউন্ট বনাম FD</h2>
                    <p>₹1 লাখ সেভিংসে {SB_RATE}%-এ বছরে প্রায় <b>{ex['y1']}</b> আয় করে। একই টাকা 1 বছরের FD-তে {FD_RATE}%-এ প্রায় {ex['f1']}: {ex['d1']} বেশি,
                        বা ₹5 লাখে {ex['d5']}। সেভিংসে 1–2 মাসের খরচ রাখুন, বাকিটা FD, RD বা <b>অটো-সুইপে</b>, যেখানে নির্দিষ্ট সীমার ওপরের টাকা নিজে থেকেই FD-তে
                        যায় আর দরকারে ফিরে আসে। {b['app']} অ্যাপে {n}-এর সুইপ-ইন বা ফ্লেক্সি ডিপোজিট দেখুন।</p>
                    <h2>সেভিংসের সুদে কর</h2>
                    <ul>
                        <li><b>পুরনো ব্যবস্থা:</b> 80TTA-তে সেভিংসের সুদে বছরে ₹10,000 পর্যন্ত ছাড়।</li>
                        <li><b>প্রবীণ নাগরিক (পুরনো ব্যবস্থা):</b> 80TTB-তে সেভিংস, FD আর RD-র সুদ মিলিয়ে ₹50,000 পর্যন্ত।</li>
                        <li><b>নতুন ব্যবস্থা:</b> এই ছাড় নেই; সুদ আয়ে যোগ হয়।</li>
                        <li>সেভিংসের সুদে TDS কাটে না, তবে রিটার্নে দেখাতে হয়।</li>
                    </ul>
                    <h2>ভালো অভ্যাস</h2>
                    <ul>
                        <li>আপনার অ্যাকাউন্টের ন্যূনতম ব্যালান্সের নিয়ম জেনে রাখুন, যাতে অকারণে চার্জ না কাটে।</li>
                        <li>নমিনি অবশ্যই যোগ করুন; অ্যাপে বা শাখায় 2 মিনিটের কাজ।</li>
                        <li>KYC হালনাগাদ রাখুন, নইলে লেনদেন আটকে যেতে পারে।</li>
                        <li>{n} কখনো ফোন, SMS বা লিংকে OTP, PIN বা পাসওয়ার্ড চায় না।</li>
                    </ul>
                    <h2>অন্য ব্যাংক আর ক্যালকুলেটর</h2>
                    <p>{olinks}</p>
''',
    }[lang]
    faqs = {
        'en': [(f'How much interest does {n} pay on a savings account?', f'Large banks usually pay about 2.5–3% a year, and some pay more on bigger balances. Enter {n}\'s current rate in the calculator for your exact figure.'),
               ('How much interest will ₹1 lakh earn in a savings account in a year?', f'About {ex["y1"]} at {SB_RATE}%. In a 1-year FD at {FD_RATE}% it would earn about {ex["f1"]}.'),
               ('When is savings account interest credited?', 'It is calculated on the daily closing balance and usually credited every quarter; some banks credit it monthly.'),
               ('Is savings account interest taxable?', 'Yes. In the old regime up to ₹10,000 a year is exempt under 80TTA (₹50,000 under 80TTB for senior citizens, including FD and RD interest). In the new regime it is fully taxable. No TDS is deducted.')],
        'hi': [(f'{n} बचत खाते पर कितना ब्याज देता है?', f'बड़े बैंक आम तौर पर सालाना लगभग 2.5–3% देते हैं, कुछ बड़े बैलेंस पर ज़्यादा। सही आँकड़े के लिए {n} की आज की दर कैलकुलेटर में डालें।'),
               ('₹1 लाख बचत खाते में साल में कितना ब्याज कमाएगा?', f'{SB_RATE}% पर लगभग {ex["y1"]}। 1 साल की FD में {FD_RATE}% पर लगभग {ex["f1"]}।'),
               ('बचत खाते का ब्याज कब जमा होता है?', 'रोज़ के आख़िरी बैलेंस पर गिना जाता है और आम तौर पर हर तिमाही जमा होता है; कुछ बैंक हर महीने जमा करते हैं।'),
               ('क्या बचत खाते के ब्याज पर टैक्स लगता है?', 'हाँ। पुरानी व्यवस्था में 80TTA में ₹10,000 तक छूट (वरिष्ठ नागरिकों को 80TTB में FD और RD समेत ₹50,000)। नई व्यवस्था में पूरा टैक्सेबल। TDS नहीं कटता।')],
        'bn': [(f'{n} সেভিংস অ্যাকাউন্টে কত সুদ দেয়?', f'বড় ব্যাংক সাধারণত বছরে প্রায় 2.5–3% দেয়, কিছু বড় ব্যালান্সে বেশি। সঠিক অঙ্কের জন্য {n}-এর আজকের হার ক্যালকুলেটরে বসান।'),
               ('সেভিংসে ₹1 লাখে বছরে কত সুদ?', f'{SB_RATE}%-এ প্রায় {ex["y1"]}। 1 বছরের FD-তে {FD_RATE}%-এ প্রায় {ex["f1"]}।'),
               ('সেভিংসের সুদ কখন জমা পড়ে?', 'প্রতিদিনের শেষ ব্যালান্সে হিসাব হয় আর সাধারণত প্রতি ত্রৈমাসিকে জমা পড়ে; কিছু ব্যাংক প্রতি মাসে জমা করে।'),
               ('সেভিংসের সুদে কি কর লাগে?', 'হ্যাঁ। পুরনো ব্যবস্থায় 80TTA-তে ₹10,000 পর্যন্ত ছাড় (প্রবীণদের 80TTB-তে FD আর RD সহ ₹50,000)। নতুন ব্যবস্থায় পুরোটাই করযোগ্য। TDS কাটে না।')],
    }[lang]
    return dict(lang=lang, alternates=ALL, slug=f'{key}-sb-calculator', image=f'https://nivesguru.in/res/meta/{key}-sb-calculator.png',
                title=L(lang, f'{n} Savings Account Interest Calculator 2026 | Nivesguru', f'{n} बचत खाता ब्याज कैलकुलेटर 2026 | Nivesguru', f'{n} সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর 2026 | Nivesguru'),
                description=L(lang, f'{n} savings account interest calculator: yearly and quarterly interest on your balance, how much more an FD would earn, and the 80TTA/80TTB tax exemption.',
                              f'{n} बचत खाता ब्याज कैलकुलेटर: बैलेंस पर सालाना और तिमाही ब्याज, FD में कितना ज़्यादा मिलता, और 80TTA/80TTB टैक्स छूट।',
                              f'{n} সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর: ব্যালান্সে বার্ষিক আর ত্রৈমাসিক সুদ, FD-তে কত বেশি পেতেন, আর 80TTA/80TTB করছাড়।'),
                app_name=L(lang, f'{n} Savings Account Calculator', f'{n} बचत खाता कैलकुलेटर', f'{n} সেভিংস অ্যাকাউন্ট ক্যালকুলেটর'),
                h1=L(lang, f'{n} Savings Account Interest Calculator', f'{n} बचत खाता ब्याज कैलकुलेटर', f'{n} সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর'),
                crumb=L(lang, f'{n} savings account', f'{n} बचत खाता', f'{n} সেভিংস অ্যাকাউন্ট'),
                tagline=L(lang, 'Interest on daily balance · FD comparison · 80TTA / 80TTB', 'रोज़ के बैलेंस पर ब्याज · FD से तुलना · 80TTA / 80TTB', 'রোজকার ব্যালান্সে সুদ · FD-র সঙ্গে তুলনা · 80TTA / 80TTB'),
                basis=L(lang, 'Enter the bank\'s current rate; tax rules for FY 2026-27', 'बैंक की आज की दर डालें; FY 2026-27 के टैक्स नियम', 'ব্যাংকের আজকের হার বসান; FY 2026-27-এর কর নিয়ম'),
                form=form, result=result, script=script, content=content, faqs=faqs)


if __name__ == '__main__':
    for k in BANKS:
        for lang in ALL:
            p = sb_page(k, lang); page(p); print('built', lang, p['slug'])
