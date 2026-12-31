"""Calculator widgets for the salary, tax and planning pages in Hindi and Bengali.

The maths mirrors the English pages (salary, HRA, EPF, gratuity, home loan, retirement,
step-up SIP, GST, CAGR) and adds fresh logic for TDS and capital gains.
build(calc, lang, picks=None, **opt) -> (form_html, result_html, script)
"""
import json
from base import field, check, select
from regional import _picks, PICK_JS
from regional2 import COMMON, HELPERS, kpis, barhtml, ytable, para


def tbl(cols, body_id, height=None):
    th = ''.join(f'<th{" class=\"text-end\"" if i else ""}>{c}</th>' for i, c in enumerate(cols))
    style = f' style="max-height:{height}px"' if height else ''
    return f'''
                                <div class="table-responsive"{style}><table class="table table-sm ng-table">
                                    <thead><tr>{th}</tr></thead><tbody id="{body_id}"></tbody></table></div>'''


def build(calc, lang, picks=None, **opt):
    X = lambda hi, bn: hi if lang == 'hi' else bn
    L = COMMON[lang]
    T = {}
    yrs = lambda id, label, v, lo, hi_, help='': field(id, label, v, lo, hi_, 1, prefix='', suffix=' ' + L['yrs'], help=help)
    pct = lambda id, label, v, lo, hi_, step=0.1, help='': field(id, label, v, lo, hi_, step, prefix='', suffix='%', help=help)
    item = X('हिसाब', 'হিসেব')

    if calc == 'salary':
        # Defaults as on the English salary-calculator.html (basic 50%, PF on full basic), so the same CTC gives the same result.
        form = (field('ctc', X('सालाना CTC', 'বার্ষিক CTC'), 1200000, 200000, 10000000, 10000,
                      help=X('ऑफ़र लेटर में लिखा कुल सालाना पैकेज।', 'অফার লেটারে লেখা মোট বার্ষিক প্যাকেজ।'))
                + pct('basic', X('CTC में बेसिक + DA का हिस्सा', 'CTC-তে বেসিক + DA-র ভাগ'), 50, 20, 70, 1,
                      X('ज़्यादातर कंपनियों में 40–50%। सैलरी स्लिप या ऑफ़र लेटर में देखें।', 'বেশিরভাগ কোম্পানিতে 40–50%। স্যালারি স্লিপ বা অফার লেটারে দেখুন।'))
                + select('pfOn', X('PF किस रकम पर कटता है', 'PF কোন টাকার উপর কাটে'),
                         [('cap', X('₹15,000 बेसिक की सीमा पर (₹1,800 महीना)', '₹15,000 বেসিকের সীমায় (মাসে ₹1,800)')),
                          ('full', X('पूरी बेसिक पर (12%)', 'পুরো বেসিকের উপর (12%)'))], 'full')
                + check('pfIn', X('कंपनी का PF हिस्सा CTC में शामिल है', 'কোম্পানির PF-এর ভাগ CTC-র মধ্যে ধরা'), True)
                + check('gratIn', X('ग्रेच्युटी (बेसिक का 4.81%) CTC में शामिल है', 'গ্র্যাচুইটি (বেসিকের 4.81%) CTC-র মধ্যে ধরা'), True)
                + field('pt', X('प्रोफ़ेशनल टैक्स (महीना)', 'প্রফেশনাল ট্যাক্স (মাসে)'), 200, 0, 300, 10,
                        help=X('पश्चिम बंगाल, महाराष्ट्र, कर्नाटक जैसे राज्यों में ₹200 तक; कई राज्यों में शून्य।', 'পশ্চিমবঙ্গ, মহারাষ্ট্র, কর্ণাটকের মতো রাজ্যে ₹200 পর্যন্ত; অনেক রাজ্যে শূন্য।'))
                + field('othDed', X('दूसरी कटौती (महीना) — जैसे मेडिकल बीमा, कैंटीन', 'অন্য কাটা (মাসে) — যেমন মেডিক্যাল বিমা, ক্যান্টিন'), 0, 0, 50000, 100)
                + select('regime', X('टैक्स व्यवस्था', 'কর ব্যবস্থা'),
                         [('new', X('नई व्यवस्था (डिफ़ॉल्ट)', 'নতুন ব্যবস্থা (ডিফল্ট)')), ('old', X('पुरानी व्यवस्था', 'পুরনো ব্যবস্থা'))], 'new')
                + field('old80', X('पुरानी व्यवस्था में PF के अलावा 80C निवेश (साल)', 'পুরনো ব্যবস্থায় PF ছাড়া 80C বিনিয়োগ (বছরে)'), 0, 0, 150000, 1000,
                        help=X('PPF, ELSS, बीमा प्रीमियम वग़ैरह। PF मिलाकर कुल सीमा ₹1.5 लाख।', 'PPF, ELSS, বিমার প্রিমিয়াম ইত্যাদি। PF মিলিয়ে মোট সীমা ₹1.5 লাখ।')))
        result = (kpis(X('हर महीने हाथ में कितना आएगा', 'প্রতি মাসে হাতে কত আসবে'), ('monthly', X('मासिक इन-हैंड सैलरी', 'মাসিক ইন-হ্যান্ড স্যালারি')),
                       [('yearly', X('साल भर में हाथ में', 'বছরে হাতে')), ('taxY', X('सालाना इनकम टैक्स', 'বার্ষিক আয়কর'))])
                  + barhtml(X('हाथ में', 'হাতে'), X('टैक्स, PF और बाक़ी कटौती', 'কর, PF আর অন্য কাটা'))
                  + tbl([item, X('महीना', 'মাসে'), X('साल', 'বছরে')], 'brk'))
        T['rows'] = X(['CTC', 'बेसिक + DA', 'कंपनी का PF (12%)', 'ग्रेच्युटी का हिस्सा', 'ग्रॉस सैलरी', 'आपका PF (12%)', 'प्रोफ़ेशनल टैक्स', 'दूसरी कटौती', 'इनकम टैक्स (सेस मिलाकर)', 'इन-हैंड सैलरी'],
                      ['CTC', 'বেসিক + DA', 'কোম্পানির PF (12%)', 'গ্র্যাচুইটির ভাগ', 'গ্রস স্যালারি', 'আপনার PF (12%)', 'প্রফেশনাল ট্যাক্স', 'অন্য কাটা', 'আয়কর (সেস সমেত)', 'ইন-হ্যান্ড স্যালারি'])
        script = r'''
        function r(label, y, bold) {
            var a = NG.inr(y / 12), b = NG.inr(y);
            if (bold) { label = '<b>' + label + '</b>'; a = '<b>' + a + '</b>'; b = '<b>' + b + '</b>'; }
            return '<tr><td>' + label + '</td><td class="text-end">' + a + '</td><td class="text-end">' + b + '</td></tr>';
        }
        function calc() {
            var ctc = NG.val('ctc'), basic = ctc * Math.min(NG.val('basic'), 100) / 100;
            var pfWage = document.getElementById('pfOn').value === 'cap' ? Math.min(basic / 12, 15000) * 12 : basic;
            var erPf = document.getElementById('pfIn').checked ? pfWage * 0.12 : 0;
            var grat = document.getElementById('gratIn').checked ? basic * 0.0481 : 0;
            var gross = Math.max(0, ctc - erPf - grat), eePf = Math.min(pfWage * 0.12, gross);
            var pt = Math.min(NG.val('pt') * 12, 2500), oth = NG.val('othDed') * 12, regime = document.getElementById('regime').value;
            var t = NG.computeTax(regime, { gross: gross, salaried: true, profTax: pt, ded80C: eePf + NG.val('old80') });
            var inHand = Math.max(0, gross - eePf - pt - oth - t.total);
            NG.setText('monthly', inr(inHand / 12)); NG.setText('yearly', inr(inHand)); NG.setText('taxY', inr(t.total));
            bar(inHand, Math.max(0, ctc - inHand));
            var R = T.rows;
            NG.setHTML('brk', r(R[0], ctc, true) + r(R[1], basic) + r(R[2], erPf) + r(R[3], grat) + r(R[4], gross, true) +
                r(R[5], eePf) + r(R[6], pt) + r(R[7], oth) + r(R[8], t.total) + r(R[9], inHand, true));
        }'''

    elif calc == 'hra':
        form = (field('basic', X('बेसिक + DA (महीना)', 'বেসিক + DA (মাসে)'), 40000, 5000, 500000, 1000)
                + field('hra', X('कंपनी से मिलने वाला HRA (महीना)', 'কোম্পানি থেকে পাওয়া HRA (মাসে)'), 16000, 0, 300000, 500)
                + field('rent', X('असल में दिया गया किराया (महीना)', 'আসলে দেওয়া ভাড়া (মাসে)'), 15000, 0, 300000, 500)
                + field('months', X('कितने महीने किराए पर रहे', 'কত মাস ভাড়ায় ছিলেন'), 12, 1, 12, 1, prefix='', suffix=' ' + L['months'])
                + select('city', X('किस शहर में रहते हैं', 'কোন শহরে থাকেন'),
                         [('m4', X('दिल्ली, मुंबई, कोलकाता या चेन्नई', 'দিল্লি, মুম্বই, কলকাতা বা চেন্নাই')),
                          ('m8', X('बेंगलुरु, हैदराबाद, पुणे या अहमदाबाद', 'বেঙ্গালুরু, হায়দরাবাদ, পুনে বা আমেদাবাদ')),
                          ('other', X('कोई और शहर', 'অন্য কোনো শহর'))], 'm4')
                + select('fy', X('वित्त वर्ष', 'আর্থিক বছর'), [('2627', '2026-27'), ('2526', '2025-26')], '2627'))
        result = (kpis(X('आपकी HRA छूट', 'আপনার HRA ছাড়'), ('ex', X('टैक्स-फ़्री HRA', 'করমুক্ত HRA')),
                       [('tx', X('HRA जिस पर टैक्स लगेगा', 'HRA-র যে অংশে কর লাগবে')), ('mo', X('हर महीने छूट', 'মাসে ছাড়'))])
                  + tbl([X('तीन नियम — सबसे कम रकम की छूट', 'তিনটে নিয়ম — সবচেয়ে কম অঙ্কে ছাড়'), X('रकम', 'টাকা')], 'rules') + para('note'))
        T['r'] = X(['1. मिला हुआ HRA', '2. किराया − बेसिक का 10%', '3. बेसिक का {p}% ({c})'],
                   ['1. পাওয়া HRA', '2. ভাড়া − বেসিকের 10%', '3. বেসিকের {p}% ({c})'])
        T['metro'] = X('मेट्रो', 'মেট্রো'); T['non'] = X('नॉन-मेट्रो', 'নন-মেট্রো')
        T['old'] = X('वित्त वर्ष 2025-26 तक इन चार शहरों पर 40% की सीमा लगती है; 2026-27 से इन्हें भी 50% मिलता है।', '2025-26 আর্থিক বছর পর্যন্ত এই চার শহরে 40%-এর সীমা; 2026-27 থেকে এরাও 50% পায়।')
        T['only'] = X('HRA की छूट सिर्फ़ पुरानी टैक्स व्यवस्था में मिलती है। नई व्यवस्था चुनी है तो पूरा HRA टैक्सेबल है।', 'HRA-র ছাড় শুধু পুরনো কর ব্যবস্থায় মেলে। নতুন ব্যবস্থা বাছলে পুরো HRA করযোগ্য।')
        script = r'''
        function calc() {
            var m = Math.min(Math.max(Math.round(NG.val('months')), 1), 12);
            var basic = NG.val('basic') * m, hra = NG.val('hra') * m, rent = NG.val('rent') * m;
            var city = document.getElementById('city').value, fy = document.getElementById('fy').value;
            var metro = city === 'm4' || (city === 'm8' && fy === '2627'), p = metro ? 50 : 40;
            var a = hra, b = Math.max(0, rent - basic * 0.10), c = basic * p / 100, ex = Math.min(a, b, c);
            NG.setText('ex', inr(ex)); NG.setText('tx', inr(hra - ex)); NG.setText('mo', inr(ex / m));
            function tr(t, v) { return '<tr' + (v === ex ? ' class="table-success"' : '') + '><td>' + t + '</td><td class="text-end">' + inr(v) + '</td></tr>'; }
            NG.setHTML('rules', tr(T.r[0], a) + tr(T.r[1], b) + tr(T.r[2].replace('{p}', p).replace('{c}', metro ? T.metro : T.non), c));
            NG.setText('note', (city === 'm8' && fy === '2526') ? T.old : T.only);
        }'''

    elif calc == 'epf':
        form = (field('basic', X('बेसिक + DA (महीना)', 'বেসিক + DA (মাসে)'), 25000, 5000, 500000, 500)
                + yrs('age', X('आपकी उम्र', 'আপনার বয়স'), 25, 18, 57)
                + yrs('ret', X('रिटायरमेंट की उम्र', 'অবসরের বয়স'), 58, 40, 60)
                + field('bal', X('PF खाते में अभी कितना है', 'PF অ্যাকাউন্টে এখন কত আছে'), 0, 0, 10000000, 1000,
                        help=X('UMANG ऐप या EPFO पासबुक में देखें।', 'UMANG অ্যাপ বা EPFO পাসবুকে দেখুন।'))
                + pct('inc', X('हर साल तनख़्वाह कितनी बढ़ेगी', 'প্রতি বছর মাইনে কতটা বাড়বে'), 5, 0, 20, 0.5)
                + pct('rate', X('EPF ब्याज दर', 'EPF সুদের হার'), opt.get('rate', 8.25), 5, 12, 0.05,
                      opt.get('rate_help') or X('2024-25 के लिए घोषित दर 8.25% है।', '2024-25-এর জন্য ঘোষিত হার 8.25%।'))
                + check('eps', X('कंपनी के हिस्से से 8.33% पेंशन (EPS) में जाता है', 'কোম্পানির ভাগ থেকে 8.33% পেনশনে (EPS) যায়'), True))
        result = (kpis(X('रिटायरमेंट पर आपका PF', 'অবসরে আপনার PF'), ('corpus', X('अनुमानित PF रकम', 'আনুমানিক PF টাকা')),
                       [('ee', X('आपका कुल योगदान', 'আপনার মোট জমা')), ('er', X('कंपनी का योगदान (EPF में)', 'কোম্পানির জমা (EPF-এ)')),
                        ('int', X('कुल ब्याज', 'মোট সুদ')), ('epsT', X('पेंशन (EPS) में गया', 'পেনশনে (EPS) গেছে'))])
                  + barhtml(X('आपका + कंपनी का पैसा', 'আপনার + কোম্পানির টাকা'), L['interest'])
                  + tbl([X('उम्र', 'বয়স'), X('बेसिक (महीना)', 'বেসিক (মাসে)'), X('PF बैलेंस', 'PF ব্যালান্স')], 'yearRows', 330))
        script = r'''
        function calc() {
            var basic = NG.val('basic'), age = Math.floor(NG.val('age')), ret = Math.floor(NG.val('ret'));
            var bal = NG.val('bal'), b0 = bal, inc = NG.val('inc') / 100, rate = NG.val('rate') / 100, eps = document.getElementById('eps').checked;
            var tEe = 0, tEr = 0, tInt = 0, tEps = 0, out = [];
            for (var a = age; a < ret; a++) {
                var interest = 0;
                for (var m = 0; m < 12; m++) {
                    var ee = basic * 0.12, pension = eps ? Math.min(basic, 15000) * 0.0833 : 0, er = basic * 0.12 - pension;
                    bal += ee + er; interest += bal * rate / 12; tEe += ee; tEr += er; tEps += pension;
                }
                bal += interest; tInt += interest;
                out.push([a + 1, inr(basic), inr(bal)]);
                basic *= 1 + inc;
            }
            NG.setText('corpus', inr(bal)); NG.setText('ee', inr(tEe)); NG.setText('er', inr(tEr));
            NG.setText('int', inr(tInt)); NG.setText('epsT', inr(tEps));
            bar(b0 + tEe + tEr, tInt); rows(out);
        }'''

    elif calc == 'gratuity':
        form = (field('sal', X('आख़िरी बेसिक + DA (महीना)', 'শেষ বেসিক + DA (মাসে)'), 50000, 5000, 1000000, 1000)
                + yrs('yrs', X('नौकरी के पूरे साल', 'চাকরির পুরো বছর'), 10, 0, 45)
                + field('mos', X('ऊपर के महीने', 'তার উপরে মাস'), 7, 0, 11, 1, prefix='', suffix=' ' + L['months'])
                + select('cov', X('कंपनी ग्रेच्युटी क़ानून में आती है?', 'কোম্পানি কি গ্র্যাচুইটি আইনের আওতায়?'),
                         [('yes', X('हाँ (10 या ज़्यादा कर्मचारी)', 'হ্যাঁ (10 বা বেশি কর্মী)')), ('no', X('नहीं', 'না'))], 'yes'))
        result = (kpis(X('आपकी ग्रेच्युटी', 'আপনার গ্র্যাচুইটি'), ('g', X('मिलने वाली ग्रेच्युटी', 'প্রাপ্য গ্র্যাচুইটি')),
                       [('cnt', X('गिने गए साल', 'গোনা বছর')), ('raw', X('फ़ॉर्मूले से रकम', 'সূত্র অনুযায়ী টাকা'))])
                  + tbl([item, X('रकम', 'টাকা')], 'det') + para('note'))
        T['f1'] = X('15 × सैलरी × साल ÷ 26', '15 × মাইনে × বছর ÷ 26'); T['f2'] = X('15 × सैलरी × साल ÷ 30', '15 × মাইনে × বছর ÷ 30')
        T['lab'] = X(['फ़ॉर्मूला', 'टैक्स-फ़्री सीमा (प्राइवेट नौकरी)'], ['সূত্র', 'করমুক্ত সীমা (বেসরকারি চাকরি)'])
        T['short'] = X('आम तौर पर 5 साल लगातार नौकरी ज़रूरी है (फ़िक्स्ड-टर्म कर्मचारियों के लिए 1 साल; मृत्यु या विकलांगता में यह शर्त नहीं)।', 'সাধারণত টানা 5 বছর চাকরি লাগে (ফিক্সড-টার্ম কর্মীদের জন্য 1 বছর; মৃত্যু বা অক্ষমতায় এই শর্ত নেই)।')
        T['cap'] = X('रकम ₹20 लाख की सीमा पर रुक गई है।', 'টাকা ₹20 লাখের সীমায় আটকে গেছে।')
        T['ok'] = X('प्राइवेट नौकरी में ₹20 लाख तक की ग्रेच्युटी पूरी टैक्स-फ़्री है।', 'বেসরকারি চাকরিতে ₹20 লাখ পর্যন্ত গ্র্যাচুইটি পুরো করমুক্ত।')
        script = r'''
        function calc() {
            var sal = NG.val('sal'), y = Math.floor(NG.val('yrs')), mo = Math.floor(NG.val('mos')), cov = document.getElementById('cov').value === 'yes';
            var years = cov ? y + (mo > 6 ? 1 : 0) : y, raw = cov ? sal * 15 * years / 26 : sal * 15 * years / 30, g = Math.min(raw, 2000000);
            NG.setText('g', inr(g)); NG.setText('cnt', years + ' ' + C.yrs); NG.setText('raw', inr(raw));
            NG.setHTML('det', '<tr><td>' + T.lab[0] + '</td><td class="text-end">' + (cov ? T.f1 : T.f2) + '</td></tr>' +
                '<tr><td>' + T.lab[1] + '</td><td class="text-end">₹ 20,00,000</td></tr>');
            NG.setText('note', y + mo / 12 < 5 ? '⚠ ' + T.short : (raw > 2000000 ? T.cap : T.ok));
        }'''

    elif calc == 'homeloan':
        form = (field('amt', X('होम लोन की रकम', 'হোম লোনের টাকা'), 3000000, 100000, 50000000, 50000)
                + pct('rate', L['rate'], 8.5, 6, 14, 0.05, X('सरकारी बैंक अभी लगभग 7.5–9% पर होम लोन दे रहे हैं; अपना ऑफ़र डालें।', 'সরকারি ব্যাংক এখন মোটামুটি 7.5–9%-এ হোম লোন দিচ্ছে; আপনার অফার বসান।'))
                + yrs('yrs', X('लोन की अवधि', 'লোনের মেয়াদ'), 20, 1, 30)
                + field('extra', X('हर महीने EMI के ऊपर अतिरिक्त जमा', 'প্রতি মাসে EMI-র উপরে বাড়তি জমা'), 0, 0, 200000, 500)
                + field('lump', X('एकमुश्त प्रीपेमेंट', 'এককালীন প্রিপেমেন্ট'), 0, 0, 10000000, 10000)
                + yrs('lumpYr', X('एकमुश्त प्रीपेमेंट किस साल के अंत में', 'এককালীন প্রিপেমেন্ট কোন বছরের শেষে'), 5, 1, 30))
        result = (kpis(X('आपकी होम लोन EMI', 'আপনার হোম লোনের EMI'), ('emi', X('हर महीने EMI', 'মাসিক EMI')),
                       [('int', X('कुल ब्याज', 'মোট সুদ')), ('tot', X('कुल भुगतान', 'মোট শোধ')),
                        ('saved', X('प्रीपेमेंट से ब्याज बचा', 'প্রিপেমেন্টে সুদ বাঁচল')), ('tenure', X('लोन कितने में ख़त्म', 'লোন কতদিনে শেষ'))])
                  + barhtml(L['principal'], L['interest'])
                  + tbl([L['year'], L['principal'], L['interest'], X('प्रीपेमेंट', 'প্রিপেমেন্ট'), L['balance']], 'yearRows', 330))
        T['y'] = X(' साल', ' বছর'); T['m'] = X(' महीने', ' মাস')
        script = r'''
        function emiOf(p, i, n) { return i ? p * i * Math.pow(1 + i, n) / (Math.pow(1 + i, n) - 1) : p / n; }
        function months(m) { var y = Math.floor(m / 12), r = m % 12; return y + T.y + (r ? ' ' + r + T.m : ''); }
        function calc() {
            var p = NG.val('amt'), i = NG.val('rate') / 1200, n = Math.round(NG.val('yrs') * 12);
            if (!p || !n) return;
            var extra = NG.val('extra'), lump = NG.val('lump'), lumpAt = Math.round(NG.val('lumpYr')) * 12;
            var emi = emiOf(p, i, n), baseInt = emi * n - p, b = p, m = 0, tInt = 0, out = [], yP = 0, yI = 0, yX = 0;
            while (b > 0.5 && m < n) {
                m++;
                var interest = b * i, princ = Math.min(emi - interest, b);
                b -= princ; tInt += interest; yP += princ; yI += interest;
                var pre = Math.min(extra, b); b -= pre; yX += pre;
                if (m === lumpAt && lump > 0) { var l = Math.min(lump, b); b -= l; yX += l; }
                if (m % 12 === 0 || b <= 0.5 || m === n) { out.push([Math.ceil(m / 12), inr(yP), inr(yI), inr(yX), inr(Math.max(b, 0))]); yP = yI = yX = 0; }
            }
            NG.setText('emi', inr(emi)); NG.setText('int', inr(tInt)); NG.setText('tot', inr(p + tInt));
            NG.setText('saved', inr(Math.max(0, baseInt - tInt))); NG.setText('tenure', months(m) + (m < n ? ' (−' + months(n - m) + ')' : ''));
            bar(p, tInt); rows(out);
        }'''

    elif calc == 'retirement':
        form = (yrs('age', X('आपकी उम्र', 'আপনার বয়স'), 30, 18, 65)
                + yrs('ret', X('कब रिटायर होना चाहते हैं', 'কবে অবসর নিতে চান'), 60, 35, 75)
                + yrs('life', X('कितनी उम्र तक का इंतज़ाम', 'কত বয়স পর্যন্ত ব্যবস্থা'), 85, 60, 100)
                + field('exp', X('आज का घर ख़र्च (महीना)', 'আজকের সংসার খরচ (মাসে)'), 40000, 5000, 1000000, 1000)
                + pct('inf', X('महँगाई दर', 'মূল্যবৃদ্ধির হার'), 6, 2, 12, 0.5)
                + pct('pre', X('रिटायरमेंट तक निवेश पर रिटर्न', 'অবসর পর্যন্ত বিনিয়োগে রিটার্ন'), 11, 4, 16, 0.5)
                + pct('post', X('रिटायरमेंट के बाद रिटर्न', 'অবসরের পরে রিটার্ন'), 7, 3, 12, 0.5,
                      X('रिटायरमेंट के बाद पैसा सुरक्षित जगह रहेगा, इसलिए रिटर्न कम मानें।', 'অবসরের পরে টাকা নিরাপদ জায়গায় থাকবে, তাই রিটার্ন কম ধরুন।'))
                + field('sav', X('रिटायरमेंट के लिए अभी तक की बचत', 'অবসরের জন্য এখন পর্যন্ত সঞ্চয়'), 500000, 0, 100000000, 10000,
                        help=X('PF, PPF, NPS, म्यूचुअल फ़ंड — जो पैसा सिर्फ़ रिटायरमेंट के लिए रखा है।', 'PF, PPF, NPS, মিউচুয়াল ফান্ড — যে টাকা শুধু অবসরের জন্য রাখা।'))
                + pct('step', X('हर साल SIP कितनी बढ़ाएँगे', 'প্রতি বছর SIP কতটা বাড়াবেন'), 5, 0, 20, 1))
        result = (kpis(X('रिटायरमेंट के लिए कितना पैसा चाहिए', 'অবসরের জন্য কত টাকা লাগবে'), ('corpus', X('ज़रूरी रिटायरमेंट फ़ंड', 'দরকারি অবসর তহবিল')),
                       [('expRet', X('रिटायरमेंट के समय मासिक ख़र्च', 'অবসরের সময় মাসিক খরচ')), ('fvs', X('मौजूदा बचत तब तक बनेगी', 'এখনকার সঞ্চয় ততদিনে হবে')),
                        ('gap', X('बाक़ी कमी', 'বাকি ঘাটতি')), ('sip', X('हर महीने SIP चाहिए', 'মাসে SIP লাগবে'))])
                  + para('msg'))
        T['ok'] = X('आपकी मौजूदा बचत ही रिटायरमेंट के लिए काफ़ी दिख रही है। महँगाई से आगे रहने के लिए निवेश जारी रखें।', 'আপনার এখনকার সঞ্চয়েই অবসর চলে যাবে বলে মনে হচ্ছে। মূল্যবৃদ্ধির থেকে এগিয়ে থাকতে বিনিয়োগ চালিয়ে যান।')
        T['msg'] = X('यह फ़ंड रिटायरमेंट के {y} साल का ख़र्च चलाएगा — ख़र्च हर साल महँगाई से बढ़ेगा और बचा पैसा {r}% कमाता रहेगा।', 'এই তহবিল অবসরের {y} বছরের খরচ চালাবে — খরচ প্রতি বছর মূল্যবৃদ্ধিতে বাড়বে আর বাকি টাকা {r}% আয় করবে।')
        T['st'] = X(' ऊपर बताई SIP हर साल {s}% बढ़ानी है।', ' উপরের SIP প্রতি বছর {s}% করে বাড়াতে হবে।')
        script = r'''
        function sipFactor(i, months, step) { var v = 0, s = 1; for (var m = 1; m <= months; m++) { v = (v + s) * (1 + i); if (m % 12 === 0) s *= 1 + step; } return v; }
        function calc() {
            var age = Math.round(NG.val('age')), ret = Math.round(NG.val('ret')), life = Math.round(NG.val('life'));
            var inf = NG.val('inf') / 100, pre = NG.val('pre') / 100, post = NG.val('post') / 100, step = NG.val('step') / 100;
            var n = Math.max(ret - age, 0), yrs = Math.max(life - ret, 1), annual = NG.val('exp') * 12 * Math.pow(1 + inf, n), corpus = 0;
            for (var k = 0; k < yrs; k++) corpus += annual * Math.pow(1 + inf, k) / Math.pow(1 + post, k);
            var fvs = NG.val('sav') * Math.pow(1 + pre, n), gap = Math.max(0, corpus - fvs), sip = n > 0 ? gap / sipFactor(pre / 12, n * 12, step) : 0;
            NG.setText('corpus', inr(corpus)); NG.setText('expRet', inr(annual / 12)); NG.setText('fvs', inr(fvs));
            NG.setText('gap', inr(gap)); NG.setText('sip', gap > 0 ? inr(sip) : '₹ 0');
            NG.setText('msg', gap === 0 ? T.ok : T.msg.replace('{y}', yrs).replace('{r}', (post * 100).toFixed(1)) + (step > 0 ? T.st.replace('{s}', Math.round(step * 100)) : ''));
        }'''

    elif calc == 'stepup':
        form = (field('sip', X('शुरुआती SIP (महीना)', 'শুরুর SIP (মাসে)'), 10000, 500, 500000, 500)
                + pct('step', X('हर साल SIP कितनी बढ़ाएँगे', 'প্রতি বছর SIP কতটা বাড়াবেন'), 10, 0, 50, 1,
                      X('तनख़्वाह जितनी बढ़ती है, उसके आसपास — आम तौर पर 5–10%।', 'মাইনে যতটা বাড়ে তার কাছাকাছি — সাধারণত 5–10%।'))
                + pct('ret', L['ret'], 12, 1, 30, 0.5)
                + yrs('yrs', X('कितने साल चलाएँगे', 'কত বছর চালাবেন'), 15, 1, 40))
        result = (kpis(X('स्टेप-अप SIP का नतीजा', 'স্টেপ-আপ SIP-এর ফল'), ('fv', X('अंत में अनुमानित रकम', 'শেষে আনুমানিক টাকা')),
                       [('inv', L['invested']), ('gain', L['gain'])])
                  + barhtml(L['invested'], L['gain']) + para('cmp')
                  + tbl([L['year'], X('मासिक SIP', 'মাসিক SIP'), X('कुल लगाया', 'মোট লাগানো'), X('अनुमानित वैल्यू', 'আনুমানিক মূল্য')], 'yearRows', 330))
        T['cmp'] = X('बिना स्टेप-अप के {s} की सीधी SIP {f} बनती। हर साल बढ़ाने से {d} ज़्यादा बनते हैं।', 'স্টেপ-আপ ছাড়া {s}-এর সাধারণ SIP হত {f}। প্রতি বছর বাড়ালে {d} বেশি হয়।')
        script = r'''
        function grow(sip, step, i, years, keep) {
            var val = 0, inv = 0, out = [];
            for (var y = 1; y <= years; y++) {
                for (var m = 0; m < 12; m++) { val = (val + sip) * (1 + i); inv += sip; }
                if (keep) out.push([y, inr(sip), inr(inv), inr(val)]);
                sip *= 1 + step;
            }
            return { val: val, inv: inv, out: out };
        }
        function calc() {
            var sip = NG.val('sip'), step = NG.val('step') / 100, i = NG.val('ret') / 1200, n = Math.round(NG.val('yrs'));
            var s = grow(sip, step, i, n, true), flat = grow(sip, 0, i, n, false);
            NG.setText('fv', inr(s.val)); NG.setText('inv', inr(s.inv)); NG.setText('gain', inr(s.val - s.inv));
            bar(s.inv, s.val - s.inv); rows(s.out);
            NG.setText('cmp', T.cmp.replace('{s}', inr(sip)).replace('{f}', inr(flat.val)).replace('{d}', inr(s.val - flat.val)));
        }'''

    elif calc == 'gst':
        form = (field('amt', X('रकम', 'টাকা'), 10000, 1, 10000000, 100)
                + select('mode', X('क्या करना है', 'কী করবেন'),
                         [('add', X('GST जोड़ें (बिना GST वाली क़ीमत डाली है)', 'GST যোগ করুন (GST ছাড়া দাম দিয়েছেন)')),
                          ('remove', X('GST निकालें (GST मिलाकर क़ीमत डाली है)', 'GST বাদ দিন (GST সমেত দাম দিয়েছেন)'))], 'add')
                + select('rate', X('GST दर', 'GST হার'),
                         [('5', X('5% — रोज़मर्रा का सामान, कई सेवाएँ', '5% — রোজকার জিনিস, অনেক পরিষেবা')),
                          ('18', X('18% — ज़्यादातर सामान और सेवाएँ', '18% — বেশিরভাগ জিনিস আর পরিষেবা')),
                          ('40', X('40% — तंबाकू, लग्ज़री गाड़ियाँ जैसी चीज़ें', '40% — তামাক, বিলাসবহুল গাড়ির মতো জিনিস')),
                          ('3', X('3% — सोना, चाँदी', '3% — সোনা, রুপো')), ('0.25', X('0.25% — कच्चे हीरे', '0.25% — কাঁচা হিরে')),
                          ('0', X('0% — छूट वाली चीज़ें', '0% — ছাড়ের জিনিস')), ('custom', X('कोई और दर', 'অন্য হার'))], '18')
                + '        <div id="customBox" class="d-none">\n' + pct('crate', X('अपनी GST दर', 'নিজের GST হার'), 12, 0, 50, 0.25) + '        </div>\n'
                + select('supply', X('बिक्री कहाँ हो रही है', 'বিক্রি কোথায় হচ্ছে'),
                         [('intra', X('उसी राज्य में (CGST + SGST)', 'একই রাজ্যে (CGST + SGST)')), ('inter', X('दूसरे राज्य में (IGST)', 'অন্য রাজ্যে (IGST)'))], 'intra'))
        result = (kpis(X('GST का हिसाब', 'GST-র হিসেব'), ('total', X('GST मिलाकर कुल क़ीमत', 'GST সমেত মোট দাম')),
                       [('net', X('बिना GST क़ीमत', 'GST ছাড়া দাম')), ('gst', X('GST की रकम', 'GST-র টাকা'))])
                  + barhtml(X('असली क़ीमत', 'আসল দাম'), 'GST') + tbl([X('टैक्स', 'কর'), X('रकम', 'টাকা')], 'split'))
        script = r'''
        function calc() {
            var amt = NG.val('amt'), mode = document.getElementById('mode').value, sel = document.getElementById('rate').value;
            document.getElementById('customBox').classList.toggle('d-none', sel !== 'custom');
            var rate = sel === 'custom' ? NG.val('crate') : parseFloat(sel), net, gst;
            if (mode === 'add') { net = amt; gst = amt * rate / 100; } else { net = amt * 100 / (100 + rate); gst = amt - net; }
            var f = function (v) { return '₹ ' + v.toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
            NG.setText('net', f(net)); NG.setText('gst', f(gst)); NG.setText('total', f(net + gst));
            NG.setHTML('split', document.getElementById('supply').value === 'inter'
                ? '<tr><td>IGST @ ' + rate + '%</td><td class="text-end">' + f(gst) + '</td></tr>'
                : '<tr><td>CGST @ ' + rate / 2 + '%</td><td class="text-end">' + f(gst / 2) + '</td></tr><tr><td>SGST / UTGST @ ' + rate / 2 + '%</td><td class="text-end">' + f(gst / 2) + '</td></tr>');
            bar(net, gst);
        }'''

    elif calc == 'cagr':
        form = (field('pv', X('शुरुआती रकम (लगाया पैसा)', 'শুরুর টাকা (লাগানো টাকা)'), 100000, 1000, 100000000, 1000)
                + field('fv', X('आज की वैल्यू / आख़िरी रकम', 'আজকের মূল্য / শেষ টাকা'), 200000, 0, 1000000000, 1000)
                + field('yrs', X('कितने साल में', 'কত বছরে'), 5, 0.5, 40, 0.5, prefix='', suffix=' ' + L['yrs']))
        result = (kpis(X('आपकी सालाना बढ़त', 'আপনার বার্ষিক বৃদ্ধি'), ('cagr', 'CAGR'),
                       [('abs', X('कुल (ऐब्सोल्यूट) रिटर्न', 'মোট (অ্যাবসোলিউট) রিটার্ন')), ('gain', X('कुल कमाई', 'মোট লাভ'))])
                  + para('msg') + tbl([L['year'], X('इस दर से वैल्यू', 'এই হারে মূল্য')], 'yearRows', 300))
        T['dbl'] = X('इस रफ़्तार से पैसा लगभग {y} साल में दोगुना होता है।', 'এই গতিতে টাকা মোটামুটি {y} বছরে দ্বিগুণ হয়।')
        script = r'''
        function calc() {
            var pv = NG.val('pv'), fv = NG.val('fv'), n = NG.val('yrs');
            if (!pv || !n) { NG.setText('cagr', '–'); return; }
            var c = Math.pow(fv / pv, 1 / n) - 1, out = [];
            NG.setText('cagr', (c * 100).toFixed(2) + '%'); NG.setText('abs', ((fv / pv - 1) * 100).toFixed(2) + '%'); NG.setText('gain', inr(fv - pv));
            NG.setText('msg', c > 0 ? T.dbl.replace('{y}', (Math.log(2) / Math.log(1 + c)).toFixed(1)) : '');
            for (var y = 1; y <= Math.min(Math.ceil(n), 40); y++) out.push([y, inr(pv * Math.pow(1 + c, Math.min(y, n)))]);
            rows(out);
        }'''

    elif calc == 'tds':
        # value: rate %, threshold ₹, threshold kind (y = yearly total, m = per month, b = per bill)
        kinds = [
            ('int', 10, 50000, 'y', X('बैंक/पोस्ट ऑफ़िस FD-RD का ब्याज', 'ব্যাংক/পোস্ট অফিস FD-RD-র সুদ')),
            ('intsr', 10, 100000, 'y', X('FD ब्याज — वरिष्ठ नागरिक (60+)', 'FD-র সুদ — প্রবীণ নাগরিক (60+)')),
            ('rent', 10, 50000, 'm', X('दुकान/घर का किराया (कंपनी या फ़र्म दे रही है)', 'দোকান/বাড়ি ভাড়া (কোম্পানি বা ফার্ম দিচ্ছে)')),
            ('rentind', 2, 50000, 'm', X('किराया — कोई व्यक्ति दे रहा है', 'ভাড়া — কোনো ব্যক্তি দিচ্ছেন')),
            ('prof', 10, 50000, 'y', X('प्रोफ़ेशनल फ़ीस (डॉक्टर, वकील, CA, कंसल्टेंट)', 'প্রফেশনাল ফি (ডাক্তার, উকিল, CA, কনসালট্যান্ট)')),
            ('tech', 2, 50000, 'y', X('टेक्निकल सर्विस फ़ीस', 'টেকনিক্যাল সার্ভিস ফি')),
            ('comm', 2, 20000, 'y', X('कमीशन या ब्रोकरेज', 'কমিশন বা ব্রোকারেজ')),
            ('con1', 1, 30000, 'b', X('ठेकेदार — व्यक्ति या HUF', 'ঠিকাদার — ব্যক্তি বা HUF')),
            ('con2', 2, 30000, 'b', X('ठेकेदार — कंपनी या फ़र्म', 'ঠিকাদার — কোম্পানি বা ফার্ম')),
            ('div', 10, 10000, 'y', X('शेयर/म्यूचुअल फ़ंड का डिविडेंड', 'শেয়ার/মিউচুয়াল ফান্ডের ডিভিডেন্ড')),
            ('prop', 1, 5000000, 'b', X('मकान/ज़मीन की ख़रीद (₹50 लाख या ज़्यादा)', 'বাড়ি/জমি কেনা (₹50 লাখ বা বেশি)')),
        ]
        form = (select('kind', X('किस भुगतान पर TDS', 'কোন পেমেন্টে TDS'), [(k[0], k[4]) for k in kinds], 'int')
                + field('amt', X('भुगतान की रकम', 'পেমেন্টের টাকা'), 80000, 0, 100000000, 1000)
                + '        <div class="form-text mb-3" id="unit"></div>\n'
                + check('pan', X('पाने वाले ने PAN दिया है', 'যিনি পাচ্ছেন তিনি PAN দিয়েছেন'), True))
        result = (kpis(X('कितना TDS कटेगा', 'কত TDS কাটবে'), ('tds', X('TDS की रकम', 'TDS-এর টাকা')),
                       [('rt', X('लागू दर', 'প্রযোজ্য হার')), ('net', X('हाथ में आएगा', 'হাতে আসবে'))])
                  + para('msg'))
        T['k'] = {k[0]: [k[1], k[2], k[3]] for k in kinds}
        T['u'] = {'y': X('पूरे वित्त वर्ष में इस व्यक्ति/संस्था से मिली कुल रकम डालें।', 'পুরো আর্থিক বছরে এই ব্যক্তি/প্রতিষ্ঠান থেকে পাওয়া মোট টাকা বসান।'),
                  'm': X('एक महीने का किराया डालें।', 'এক মাসের ভাড়া বসান।'),
                  'b': X('एक बिल / एक सौदे की रकम डालें।', 'একটা বিল / একটা লেনদেনের টাকা বসান।')}
        T['below'] = X('रकम {t} की सीमा से कम है, इसलिए TDS नहीं कटेगा।', 'টাকা {t}-এর সীমার কম, তাই TDS কাটবে না।')
        T['above'] = X('{t} की सीमा पार हो गई है, इसलिए पूरी रकम पर TDS कटेगा। कटा TDS आपके फ़ॉर्म 26AS / AIS में दिखेगा और रिटर्न भरते समय टैक्स में एडजस्ट होगा।', '{t}-এর সীমা পেরিয়েছে, তাই পুরো টাকায় TDS কাটবে। কাটা TDS আপনার ফর্ম 26AS / AIS-এ দেখা যাবে আর রিটার্ন ভরার সময় করের সঙ্গে মিলিয়ে নেওয়া হবে।')
        T['con'] = X(' ठेकेदार के मामले में एक बिल ₹30,000 से कम हो, पर साल के कुल बिल ₹1 लाख पार कर जाएँ, तब भी TDS कटता है।', ' ঠিকাদারের ক্ষেত্রে একটা বিল ₹30,000-এর কম হলেও বছরের মোট বিল ₹1 লাখ পেরোলে TDS কাটে।')
        T['nopan'] = X(' PAN न होने पर ऊँची दर (कम से कम 20%) लगती है।', ' PAN না থাকলে বেশি হার (অন্তত 20%) লাগে।')
        T['form'] = X(' आमदनी टैक्स की सीमा से कम है तो बैंक को फ़ॉर्म 15G (60 से कम उम्र) या 15H (60+) दें, ताकि TDS न कटे।', ' আয় করের সীমার নিচে হলে ব্যাংককে ফর্ম 15G (60-এর কম বয়স) বা 15H (60+) দিন, যাতে TDS না কাটে।')
        script = r'''
        function calc() {
            var kd = document.getElementById('kind').value, k = T.k[kd], amt = NG.val('amt'), pan = document.getElementById('pan').checked;
            NG.setText('unit', T.u[k[2]]);
            var rate = pan ? k[0] : Math.max(k[0] * 2, 20), on = kd === 'prop' ? amt >= k[1] : amt > k[1], tds = on ? amt * rate / 100 : 0;
            NG.setText('tds', inr(tds)); NG.setText('rt', on ? rate + '%' : '0%'); NG.setText('net', inr(amt - tds));
            var t = inr(k[1]), msg = on ? T.above.replace('{t}', t) : T.below.replace('{t}', t);
            if (kd === 'con1' || kd === 'con2') msg += T.con;
            if (!pan) msg += T.nopan;
            if (kd === 'int' || kd === 'intsr' || kd === 'div') msg += T.form;
            NG.setText('msg', msg);
        }'''

    elif calc == 'cg':
        form = (select('asset', X('क्या बेचा', 'কী বেচলেন'),
                       [('eq', X('शेयर या इक्विटी म्यूचुअल फ़ंड', 'শেয়ার বা ইকুইটি মিউচুয়াল ফান্ড')),
                        ('prop', X('मकान, फ़्लैट या ज़मीन', 'বাড়ি, ফ্ল্যাট বা জমি')),
                        ('gold', X('सोना (गहने, सिक्के) या अनलिस्टेड शेयर', 'সোনা (গয়না, কয়েন) বা আনলিস্টেড শেয়ার')),
                        ('debt', X('डेट म्यूचुअल फ़ंड (1 अप्रैल 2023 के बाद ख़रीदा)', 'ডেট মিউচুয়াল ফান্ড (1 এপ্রিল 2023-এর পরে কেনা)'))], 'eq')
                + field('buy', X('ख़रीद की क़ीमत (ख़र्च मिलाकर)', 'কেনার দাম (খরচ সমেত)'), 500000, 0, 500000000, 10000)
                + field('sell', X('बिक्री की क़ीमत (ख़र्च घटाकर)', 'বিক্রির দাম (খরচ বাদে)'), 800000, 0, 500000000, 10000)
                + field('held', X('कितने महीने अपने पास रखा', 'কত মাস নিজের কাছে রেখেছিলেন'), 30, 0, 600, 1, prefix='', suffix=' ' + L['months'])
                + select('slab', X('आपकी टैक्स स्लैब दर', 'আপনার কর স্ল্যাবের হার'),
                         [(str(s), f'{s}%') for s in (0, 5, 10, 15, 20, 25, 30)], '20')
                + field('used', X('इस साल पहले ही इस्तेमाल हुई ₹1.25 लाख की छूट', 'এই বছর আগেই ব্যবহার হওয়া ₹1.25 লাখের ছাড়'), 0, 0, 125000, 1000,
                        help=X('सिर्फ़ शेयर/इक्विटी फ़ंड के लॉन्ग टर्म फ़ायदे पर लागू।', 'শুধু শেয়ার/ইকুইটি ফান্ডের লং টার্ম লাভে প্রযোজ্য।')))
        result = (kpis(X('कैपिटल गेन टैक्स', 'ক্যাপিটাল গেন ট্যাক্স'), ('tax', X('टैक्स (4% सेस मिलाकर)', 'কর (4% সেস সমেত)')),
                       [('gain', X('मुनाफ़ा', 'লাভ')), ('type', X('किस तरह का फ़ायदा', 'কী ধরনের লাভ')),
                        ('rt', X('दर', 'হার')), ('net', X('टैक्स के बाद हाथ में', 'করের পরে হাতে'))])
                  + para('msg'))
        T['lt'] = X('लॉन्ग टर्म (LTCG)', 'লং টার্ম (LTCG)'); T['st'] = X('शॉर्ट टर्म (STCG)', 'শর্ট টার্ম (STCG)'); T['sl'] = X('स्लैब से', 'স্ল্যাব অনুযায়ী')
        T['loss'] = X('यह नुक़सान है, टैक्स नहीं लगेगा। नुक़सान को रिटर्न में दिखाएँ — इसे अगले 8 साल तक फ़ायदे से घटाया जा सकता है।', 'এটা লোকসান, কর লাগবে না। লোকসান রিটার্নে দেখান — পরের 8 বছর পর্যন্ত লাভ থেকে বাদ দেওয়া যায়।')
        T['eqlt'] = X('शेयर/इक्विटी फ़ंड पर साल के कुल लॉन्ग टर्म फ़ायदे में ₹1.25 लाख तक टैक्स नहीं; उसके ऊपर 12.5%।', 'শেয়ার/ইকুইটি ফান্ডে বছরের মোট লং টার্ম লাভে ₹1.25 লাখ পর্যন্ত কর নেই; তার উপরে 12.5%।')
        T['eqst'] = X('12 महीने से कम में बेचे शेयर/इक्विटी फ़ंड पर 20% शॉर्ट टर्म टैक्स।', '12 মাসের কম সময়ে বেচা শেয়ার/ইকুইটি ফান্ডে 20% শর্ট টার্ম কর।')
        T['plt'] = X('24 महीने से ज़्यादा रखी प्रॉपर्टी/सोने पर 12.5% (इंडेक्सेशन के बिना)। 23 जुलाई 2024 से पहले ख़रीदी ज़मीन-मकान पर व्यक्ति 20% इंडेक्सेशन के साथ भी चुन सकते हैं — जो कम बने।', '24 মাসের বেশি রাখা সম্পত্তি/সোনায় 12.5% (ইনডেক্সেশন ছাড়া)। 23 জুলাই 2024-এর আগে কেনা জমি-বাড়িতে ব্যক্তি চাইলে ইনডেক্সেশন সহ 20%-ও বাছতে পারেন — যেটা কম হয়।')
        T['pst'] = X('24 महीने से कम में बेचने पर फ़ायदा आपकी आमदनी में जुड़ता है और स्लैब से टैक्स लगता है।', '24 মাসের কম সময়ে বেচলে লাভ আপনার আয়ের সঙ্গে যোগ হয়ে স্ল্যাব অনুযায়ী কর লাগে।')
        T['debt'] = X('1 अप्रैल 2023 के बाद ख़रीदे डेट फ़ंड पर फ़ायदा हमेशा स्लैब से टैक्स होता है, चाहे कितने भी साल रखें।', '1 এপ্রিল 2023-এর পরে কেনা ডেট ফান্ডে লাভে সবসময় স্ল্যাব অনুযায়ী কর, যত বছরই রাখুন।')
        T['sur'] = X(' बड़ी आमदनी पर सरचार्ज अलग से लग सकता है।', ' বড় আয়ে সারচার্জ আলাদা লাগতে পারে।')
        script = r'''
        function calc() {
            var a = document.getElementById('asset').value, g = NG.val('sell') - NG.val('buy'), m = NG.val('held'), slab = +document.getElementById('slab').value;
            NG.setText('gain', inr(g));
            if (g <= 0) { NG.setText('tax', inr(0)); NG.setText('type', '—'); NG.setText('rt', '—'); NG.setText('net', inr(NG.val('sell'))); NG.setText('msg', T.loss); return; }
            var lt, rate, taxable = g, msg;
            if (a === 'eq') { lt = m > 12; rate = lt ? 12.5 : 20; if (lt) taxable = Math.max(0, g - Math.max(0, 125000 - NG.val('used'))); msg = lt ? T.eqlt : T.eqst; }
            else if (a === 'debt') { lt = false; rate = slab; msg = T.debt; }
            else { lt = m > 24; rate = lt ? 12.5 : slab; msg = lt ? T.plt : T.pst; }
            var tax = taxable * rate / 100 * 1.04;
            NG.setText('tax', inr(tax)); NG.setText('type', lt ? T.lt : T.st);
            NG.setText('rt', (a === 'debt' || (!lt && a !== 'eq')) ? T.sl + ' (' + rate + '%)' : rate + '%');
            NG.setText('net', inr(NG.val('sell') - tax)); NG.setText('msg', msg + T.sur);
        }'''
    else:
        raise ValueError(calc)

    if picks:
        form = _picks(picks[0], picks[1], lang) + form
        script += PICK_JS
    head = ('        var T = ' + json.dumps(T, ensure_ascii=False) + ';\n        var C = ' + json.dumps(L, ensure_ascii=False) + ';' + HELPERS)
    return form, result, head + script + '\n        NG.bind(calc);'
