"""ELSS calculator (en/hi/bn): SIP or lump sum into an ELSS (tax-saver) mutual fund.

Shows the estimated value at an assumed return, the 80C deduction used in the financial year the investment starts
(old regime only; the ₹1.5 lakh limit is shared with EPF, PPF, LIC, home-loan principal and the rest) and the tax it
saves at the chosen old-regime slab plus cess, when the first and the last SIP instalment come out of the 3-year
lock-in (each instalment is locked for 3 years from its own date), how much is free to redeem at the end, and the
long-term capital gains tax on that part (12.5% above ₹1.25 lakh a year, plus cess, for sales from 23 July 2024;
the same rule as capital-gain-tax-calculator). Limits, slabs and cess come from tax_rules.CURRENT. No fund names,
no past returns: the return is a user-editable assumption.

SIP maths follows the site's SIP calculator (invested at the start of each month, monthly rate = yearly rate / 12);
the lump sum follows the lump sum calculator (compounded yearly). Worked examples are computed here from the same
formulas, so the article always matches the calculator.

    cd tools/page-generator && NG_DATE=2027-01-01 python3 p_elss.py
"""
import json, os, sys
from base import field, select, page, REPO
from p_bankfd import L, inr
from tax_rules import CURRENT

ALL = ['en', 'hi', 'bn']
SLUG = 'elss-calculator'
LIMIT = CURRENT['limits']['c80']          # 80C limit (old regime)
CESS = CURRENT['cess']
SLABS = sorted({int(round(r * 100)) for _, r in CURRENT['old']['slabs'] if r > 0})   # 5, 20, 30
REBATE = CURRENT['old']['rebate_limit']
LT_RATE, LT_EXEMPT, LOCK = 0.125, 125000, 36   # equity LTCG from 23 July 2024; ELSS lock-in in months
SIP, LUMP, RATE, YRS = 12500, 150000, 12, 10   # defaults (₹12,500 x 12 = the full ₹1.5 lakh)
YEARS = list(range(2024, 2041))

MONTHS = {'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          'hi': ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
          'bn': ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর']}


def sip_value(a, r, n, unlocked_only=False):
    i = r / 1200
    return sum(a * (1 + i) ** (n - k) for k in range(n) if not unlocked_only or n - k >= LOCK)


def ltcg(gain):
    return max(gain - LT_EXEMPT, 0) * LT_RATE * (1 + CESS)


def exists(lang, slug):
    return os.path.exists(os.path.join(REPO, (slug if lang == 'en' else f'{lang}/{slug}') + '.html'))


def rel(lang, items):
    pre = '' if lang == 'en' else f'/{lang}/'
    return ' · '.join(f'<a href="{pre}{s}">{t}</a>' for s, t in items if exists(lang, s) or s == SLUG)


SCRIPT = r'''        (function () {   // start month and year default to this month
            var d = new Date(), m = document.getElementById('sm'), y = document.getElementById('sy');
            if (m && y && y.querySelector('option[value="' + d.getFullYear() + '"]')) { m.value = String(d.getMonth() + 1); y.value = String(d.getFullYear()); }
        })();
        function calc() {
            var f = NG.inr, sip = NG.val('mode') !== 2, amt = NG.val(sip ? 'sip' : 'lump'), r = NG.val('rate') / 100,
                n = Math.round(NG.val('yrs') * 12), slab = NG.val('slab') / 100, other = NG.val('other'),
                m0 = NG.val('sm') || 1, y0 = NG.val('sy') || new Date().getFullYear();
            document.getElementById('sipBox').hidden = !sip; document.getElementById('lumpBox').hidden = sip;
            document.getElementById('fullRow').hidden = !sip;
            function mon(k) { var t = y0 * 12 + m0 - 1 + k; return T.mon[t % 12] + ' ' + Math.floor(t / 12); }
            if (!amt || !n) { ['val', 'inv', 'gain', 'ded', 'saved', 'dedFull', 'savedFull', 'unv', 'lockv', 'ltcg'].forEach(function (id) { NG.setText(id, '–'); }); return; }
            var inv, val = 0, unInv = 0, unVal = 0;
            if (sip) {
                var i = r / 12; inv = amt * n;
                for (var k = 0; k < n; k++) { var v = amt * Math.pow(1 + i, n - k); val += v; if (n - k >= LOCK) { unVal += v; unInv += amt; } }
            } else {
                inv = amt; val = amt * Math.pow(1 + r, n / 12); if (n >= LOCK) { unVal = val; unInv = inv; }
            }
            var gain = val - inv, fy = m0 >= 4 ? y0 : y0 - 1, left = m0 >= 4 ? 16 - m0 : 4 - m0, cnt = Math.min(left, n);
            var thisFy = sip ? amt * cnt : amt, room = slab > 0 ? Math.max(LIMIT - other, 0) : 0;
            var ded = Math.min(thisFy, room), dedFull = Math.min(amt * 12, room);
            var tax = ltcg(unVal - unInv);
            NG.setText('val', f(val)); NG.setText('inv', f(inv)); NG.setText('gain', f(gain));
            NG.setText('fyl', 'FY ' + fy + '-' + String(fy + 1).slice(2));
            NG.setText('ded', f(ded)); NG.setText('saved', f(ded * slab * (1 + CESS)));
            NG.setText('dedFull', f(dedFull)); NG.setText('savedFull', f(dedFull * slab * (1 + CESS)));
            NG.setText('unv', f(unVal)); NG.setText('lockv', f(val - unVal)); NG.setText('ltcg', f(tax));
            NG.setText('endl', mon(n));
            var t = Math.max(val, 1); document.getElementById('b1').style.width = Math.min(inv, val) / t * 100 + '%';
            document.getElementById('b2').style.width = Math.max(gain, 0) / t * 100 + '%';
            function row(a, b, c) { return '<tr><td>' + a + '</td><td>' + b + '</td><td>' + c + '</td></tr>'; }
            NG.setHTML('lockRows', sip ? row(T.first, mon(0), mon(LOCK)) + (n > 1 ? row(T.last, mon(n - 1), mon(n - 1 + LOCK)) : '')
                                       : row(T.lump, mon(0), mon(LOCK)));
            var notes = [];
            if (slab === 0) notes.push(T.newreg);
            else {
                if (room === 0) notes.push(T.full);
                else if (sip && thisFy < room) notes.push(T.fewfy.replace('{k}', cnt).replace('{fy}', 'FY ' + fy + '-' + String(fy + 1).slice(2)));
                if (slab === 0.05) notes.push(T.rebate);
            }
            if (!sip && n < LOCK) notes.push(T.short);
            NG.setText('note', notes.join(' '));
        }
        NG.bind(calc);'''


def elss_page(lang):
    pre = '' if lang == 'en' else f'/{lang}/'
    mon = MONTHS[lang]
    # worked examples (same maths as the calculator)
    n = YRS * 12
    v10 = sip_value(SIP, RATE, n); u10 = sip_value(SIP, RATE, n, True); ui10 = SIP * (n - LOCK + 1)
    lump10 = LUMP * (1 + RATE / 100) ** YRS
    save = {s: inr(LIMIT * s / 100 * (1 + CESS)) for s in SLABS}
    jan = 3 * SIP
    ex = dict(inv10=inr(SIP * n), v10=inr(v10), g10=inr(v10 - SIP * n), u10=inr(u10), l10=inr(v10 - u10), tax10=inr(ltcg(u10 - ui10)),
              lump=inr(LUMP), lv10=inr(lump10), lg10=inr(lump10 - LUMP), lim=inr(LIMIT), jan=inr(jan), jansave=inr(jan * 0.3 * (1 + CESS)),
              s5=save[5], s20=save[20], s30=save[30], sip=inr(SIP))
    rows = []
    for y in (3, 5, 10, 15):
        m = y * 12; v = sip_value(SIP, RATE, m)
        rows.append(f'<tr><td>{L(lang, f"{y} years", f"{y} साल", f"{y} বছর")}</td><td class="text-end">{inr(SIP * m)}</td><td class="text-end">{inr(v)}</td>'
                    f'<td class="text-end">{inr(v - SIP * m)}</td><td class="text-end">{inr(sip_value(SIP, RATE, m, True))}</td></tr>')
    table = ('<div class="table-responsive"><table class="table table-sm ng-table">\n'
             f'                        <thead><tr><th scope="col">{L(lang, "After", "अवधि", "মেয়াদ")}</th><th class="text-end" scope="col">{L(lang, "Invested", "लगाया", "লাগানো")}</th>'
             f'<th class="text-end" scope="col">{L(lang, "Estimated value", "अनुमानित मूल्य", "আনুমানিক মূল্য")}</th><th class="text-end" scope="col">{L(lang, "Estimated gain", "अनुमानित मुनाफ़ा", "আনুমানিক লাভ")}</th>'
             f'<th class="text-end" scope="col">{L(lang, "Free to redeem then", "तब निकाल सकते हैं", "তখন তোলা যাবে")}</th></tr></thead>\n'
             '                        <tbody>' + ''.join(rows) + '</tbody></table></div>')

    slab_opts = [(s, L(lang, f'{s}% (old regime)', f'{s}% (पुरानी व्यवस्था)', f'{s}% (পুরনো ব্যবস্থা)')) for s in SLABS]
    slab_opts.append((0, L(lang, 'New regime: no 80C deduction', 'नई व्यवस्था: 80C की छूट नहीं', 'নতুন ব্যবস্থা: 80C ছাড় নেই')))
    form = (select('mode', L(lang, 'How you invest', 'कैसे निवेश करेंगे', 'কীভাবে বিনিয়োগ করবেন'),
                   [(1, L(lang, 'Monthly SIP', 'हर महीने SIP', 'প্রতি মাসে SIP')), (2, L(lang, 'Lump sum (one time)', 'एकमुश्त (एक बार)', 'এককালীন (একবারে)'))], 1)
            + '        <div id="sipBox">\n' + field('sip', L(lang, 'Monthly SIP amount', 'हर महीने की SIP', 'মাসিক SIP-এর টাকা'), SIP, 500, 100000, 500,
                                           help=L(lang, f'{inr(SIP)} a month adds up to {inr(LIMIT)} in a full year, the whole 80C limit.',
                                                  f'{inr(SIP)} महीना पूरे साल में {inr(LIMIT)} बनता है, यानी 80C की पूरी सीमा।',
                                                  f'মাসে {inr(SIP)} পুরো বছরে {inr(LIMIT)} হয়, মানে 80C-এর পুরো সীমা।')) + '        </div>\n'
            + '        <div id="lumpBox" hidden>\n' + field('lump', L(lang, 'Lump sum amount', 'एकमुश्त रकम', 'এককালীন টাকা'), LUMP, 5000, 1500000, 5000) + '        </div>\n'
            + field('rate', L(lang, 'Expected return a year (assumption)', 'सालाना अनुमानित रिटर्न (मान लिया गया)', 'বছরে আনুমানিক রিটার্ন (ধরে নেওয়া)'), RATE, 1, 20, 0.5, prefix='', suffix='%',
                    help=L(lang, 'An assumption you can change, not a promise. Equity fund returns go up and down and can be negative.',
                           'यह सिर्फ़ मान लिया गया आँकड़ा है, वादा नहीं। इक्विटी फ़ंड का रिटर्न ऊपर-नीचे होता है और घाटा भी हो सकता है।',
                           'এটা শুধু ধরে নেওয়া সংখ্যা, প্রতিশ্রুতি নয়। ইক্যুইটি ফান্ডের রিটার্ন ওঠানামা করে, লোকসানও হতে পারে।'))
            + field('yrs', L(lang, 'Years (SIP period, or how long you hold the lump sum)', 'कितने साल (SIP की अवधि, या एकमुश्त कितने साल रखेंगे)', 'কত বছর (SIP-এর মেয়াদ, বা এককালীন কত বছর রাখবেন)'),
                    YRS, 1, 30, 1, prefix='', suffix=L(lang, 'years', 'साल', 'বছর'))
            + '        <div class="row g-2">\n            <div class="col-7">\n'
            + select('sm', L(lang, 'Start month', 'शुरुआत का महीना', 'শুরুর মাস'), [(i + 1, MONTHS[lang][i]) for i in range(12)], 1)
            + '            </div>\n            <div class="col-5">\n'
            + select('sy', L(lang, 'Year', 'साल', 'বছর'), [(y, str(y)) for y in YEARS], 2027)
            + '            </div>\n        </div>\n'
            + select('slab', L(lang, 'Your income tax slab', 'आपका इनकम टैक्स स्लैब', 'আপনার আয়কর স্ল্যাব'), slab_opts, 20)
            + field('other', L(lang, 'Other 80C already used this year', 'इस साल 80C में पहले से लगाया', 'এই বছর 80C-তে আগেই লাগানো'), 0, 0, LIMIT, 5000, slider=False,
                    help=L(lang, 'EPF, PPF, life insurance premium, home-loan principal, children\'s tuition fees, NSC, tax-saver FD: all share the same ₹1.5 lakh.',
                           'EPF, PPF, जीवन बीमा प्रीमियम, होम लोन का मूलधन, बच्चों की ट्यूशन फ़ीस, NSC, टैक्स-सेवर FD: सब इसी ₹1.5 लाख में आते हैं।',
                           'EPF, PPF, জীবন বিমার প্রিমিয়াম, হোম লোনের আসল, সন্তানের টিউশন ফি, NSC, ট্যাক্স-সেভার FD: সবই এই ₹1.5 লাখের মধ্যে।')))

    T = dict(mon=mon,
             first=L(lang, 'First SIP instalment', 'पहली SIP किस्त', 'প্রথম SIP কিস্তি'),
             last=L(lang, 'Last SIP instalment', 'आख़िरी SIP किस्त', 'শেষ SIP কিস্তি'),
             lump=L(lang, 'Lump sum', 'एकमुश्त निवेश', 'এককালীন বিনিয়োগ'),
             newreg=L(lang, 'In the new tax regime (the default) there is no 80C deduction, so ELSS saves no tax; it is then simply an equity fund with a 3-year lock-in.',
                      'नई टैक्स व्यवस्था (डिफ़ॉल्ट) में 80C की छूट नहीं मिलती, इसलिए ELSS से टैक्स नहीं बचता; तब यह बस 3 साल के लॉक-इन वाला इक्विटी फ़ंड है।',
                      'নতুন কর ব্যবস্থায় (ডিফল্ট) 80C ছাড় নেই, তাই ELSS-এ কর বাঁচে না; তখন এটা শুধু 3 বছরের লক-ইন থাকা একটা ইক্যুইটি ফান্ড।'),
             full=L(lang, 'Your ₹1.5 lakh 80C limit is already used, so this investment adds no deduction.',
                    'आपकी ₹1.5 लाख की 80C सीमा पहले ही भर चुकी है, इसलिए इस निवेश से और छूट नहीं मिलेगी।',
                    'আপনার ₹1.5 লাখের 80C সীমা আগেই ভরে গেছে, তাই এই বিনিয়োগে বাড়তি ছাড় মিলবে না।'),
             fewfy=L(lang, 'In {fy} (up to 31 March) only {k} of your SIP instalments fall due, so only they count towards that year\'s deduction. A lump sum before 31 March would use more of the limit.',
                     '{fy} में (31 मार्च तक) SIP की किस्त सिर्फ़ {k} बार जाती है, इसलिए उस साल की छूट में उतनी ही रकम गिनी जाएगी। 31 मार्च से पहले एकमुश्त लगाएँ तो सीमा ज़्यादा भरेगी।',
                     '{fy}-এ (31 মার্চ পর্যন্ত) মাত্র {k}টি SIP কিস্তি পড়ছে, তাই সেই বছরের ছাড়ে শুধু ওগুলোই ধরা হবে। 31 মার্চের আগে এককালীন দিলে সীমা বেশি ভরবে।'),
             rebate=L(lang, f'At the 5% slab, check first: if your taxable income is {inr(REBATE)} or less, the 87A rebate already makes your old-regime tax nil, and the deduction saves nothing more.',
                      f'5% स्लैब में पहले देख लें: टैक्सेबल आय {inr(REBATE)} या कम हो तो 87A रिबेट से पुरानी व्यवस्था में टैक्स वैसे ही शून्य है, और छूट से कुछ अतिरिक्त नहीं बचता।',
                      f'5% স্ল্যাবে আগে দেখে নিন: করযোগ্য আয় {inr(REBATE)} বা কম হলে 87A রিবেটে পুরনো ব্যবস্থায় কর এমনিতেই শূন্য, ছাড়ে বাড়তি কিছু বাঁচে না।'),
             short=L(lang, 'A lump sum cannot be redeemed before 3 years, so nothing is free to redeem at the end of this period.',
                     'एकमुश्त निवेश 3 साल से पहले नहीं निकाल सकते, इसलिए इस अवधि के अंत में कुछ भी निकालने लायक़ नहीं होगा।',
                     'এককালীন বিনিয়োগ 3 বছরের আগে তোলা যায় না, তাই এই মেয়াদের শেষে কিছুই তোলা যাবে না।'))
    consts = f'var T = {json.dumps(T, ensure_ascii=False)};\n' \
             f'        var LIMIT = {LIMIT}, CESS = {CESS}, LOCK = {LOCK};\n' \
             f'        function ltcg(g) {{ return Math.max(g - {LT_EXEMPT}, 0) * {LT_RATE} * (1 + CESS); }}\n'
    script = consts + SCRIPT

    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Your ELSS estimate', 'आपका ELSS अनुमान', 'আপনার ELSS-এর অনুমান')}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'Estimated value in', 'अनुमानित मूल्य,', 'আনুমানিক মূল্য,')} <span id="endl">–</span></small><span class="ng-big" id="val">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'You invest', 'आप लगाएँगे', 'আপনি লাগাবেন')}</small><b id="inv">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Estimated gain', 'अनुमानित मुनाफ़ा', 'আনুমানিক লাভ')}</small><b id="gain">–</b></div></div>
                                </div>
                                <div class="ng-bar mb-1"><span id="b1" style="background:#03a9f4"></span><span id="b2" style="background:#00a86b"></span></div>
                                <div class="ng-legend small mb-3"><span style="background:#03a9f4"></span>{L(lang, 'Invested', 'लगाया', 'লাগানো')} &nbsp;<span style="background:#00a86b"></span>{L(lang, 'Estimated gain', 'अनुमानित मुनाफ़ा', 'আনুমানিক লাভ')}</div>
                                <h3 class="h6">{L(lang, '80C tax saving (old regime only)', '80C टैक्स बचत (सिर्फ़ पुरानी व्यवस्था)', '80C কর সাশ্রয় (শুধু পুরনো ব্যবস্থা)')}</h3>
                                <div class="row g-2 mb-2">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Deduction in', 'छूट,', 'ছাড়,')} <span id="fyl">FY</span></small><b id="ded">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi ng-best ng-nolabel"><small>{L(lang, 'Tax saved (with 4% cess)', 'बचा टैक्स (4% सेस सहित)', 'বাঁচা কর (4% সেস সহ)')}</small><b id="saved">–</b></div></div>
                                </div>
                                <div class="row g-2 mb-3" id="fullRow">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Deduction in each full year', 'हर पूरे साल की छूट', 'প্রতি পূর্ণ বছরে ছাড়')}</small><b id="dedFull">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Tax saved each full year', 'हर पूरे साल बचा टैक्स', 'প্রতি পূর্ণ বছরে বাঁচা কর')}</small><b id="savedFull">–</b></div></div>
                                </div>
                                <h3 class="h6">{L(lang, '3-year lock-in', '3 साल का लॉक-इन', '3 বছরের লক-ইন')}</h3>
                                <table class="table table-sm ng-table mb-2"><thead><tr><th scope="col">{L(lang, 'Units bought', 'यूनिट', 'ইউনিট')}</th><th scope="col">{L(lang, 'Invested in', 'कब लगाया', 'কবে লাগানো')}</th><th scope="col">{L(lang, 'Free to redeem from', 'कब से निकाल सकते हैं', 'কবে থেকে তোলা যাবে')}</th></tr></thead><tbody id="lockRows"></tbody></table>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Free to redeem at the end', 'अंत में निकाल सकते हैं', 'শেষে তোলা যাবে')}</small><b id="unv">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Still locked at the end', 'अंत में अभी लॉक', 'শেষে তখনও লক')}</small><b id="lockv">–</b></div></div>
                                </div>
                                <div class="ng-kpi mb-2"><small>{L(lang, 'LTCG tax if you redeem the unlocked part in one year', 'खुला हिस्सा एक साल में निकालें तो LTCG टैक्स', 'খোলা অংশ এক বছরে তুললে LTCG কর')}</small><b id="ltcg">–</b></div>
                                <p class="small text-muted mb-2">{L(lang, '12.5% on long-term gains above ₹1.25 lakh in a financial year (all your equity gains together), plus 4% cess; surcharge not included.',
                                                                   'एक वित्त वर्ष में ₹1.25 लाख से ऊपर के लॉन्ग-टर्म मुनाफ़े पर 12.5% (आपके सारे इक्विटी मुनाफ़े मिलाकर), ऊपर से 4% सेस; सरचार्ज शामिल नहीं।',
                                                                   'এক অর্থবছরে ₹1.25 লাখের ওপরের দীর্ঘমেয়াদি লাভে 12.5% (আপনার সব ইক্যুইটি লাভ মিলিয়ে), সঙ্গে 4% সেস; সারচার্জ ধরা হয়নি।')}</p>
                                <p class="small mb-2" id="note"></p>
                                <p class="small text-muted mb-0">{L(lang, 'ELSS returns are market-linked and not guaranteed; the value can fall below what you invested. The tax saved assumes the whole deduction falls in your slab.',
                                                                   'ELSS का रिटर्न बाज़ार से जुड़ा है, तय नहीं; मूल्य लगाई रकम से नीचे भी जा सकता है। बचा टैक्स यह मानकर है कि पूरी छूट आपके स्लैब में आती है।',
                                                                   'ELSS-এর রিটার্ন বাজারের সঙ্গে যুক্ত, নিশ্চিত নয়; মূল্য লাগানো টাকার নিচেও নামতে পারে। বাঁচা কর ধরে নেওয়া হয়েছে পুরো ছাড়টা আপনার স্ল্যাবে পড়ছে।')}</p>'''

    cmp_rows = {
        'en': [('ELSS', '3 years (each SIP instalment separately)', 'Market-linked: value can rise or fall'),
               ('PPF', '15 years; partial withdrawal from the 7th financial year', 'Government-backed; rate set every quarter'),
               ('NSC', '5 years', 'Government-backed; rate fixed when you buy'),
               ('Tax-saver FD', '5 years; cannot be closed early', 'Bank deposit; DICGC insures up to ₹5 lakh per bank')],
        'hi': [('ELSS', '3 साल (हर SIP किस्त का अलग)', 'बाज़ार से जुड़ा: मूल्य घट-बढ़ सकता है'),
               ('PPF', '15 साल; 7वें वित्त वर्ष से आंशिक निकासी', 'सरकारी गारंटी; दर हर तिमाही तय होती है'),
               ('NSC', '5 साल', 'सरकारी गारंटी; ख़रीदते समय की दर पूरी अवधि'),
               ('टैक्स-सेवर FD', '5 साल; बीच में बंद नहीं होती', 'बैंक जमा; DICGC से हर बैंक में ₹5 लाख तक बीमा')],
        'bn': [('ELSS', '3 বছর (প্রতিটি SIP কিস্তির আলাদা)', 'বাজারের সঙ্গে যুক্ত: মূল্য বাড়তে-কমতে পারে'),
               ('PPF', '15 বছর; 7ম অর্থবছর থেকে আংশিক তোলা যায়', 'সরকারি নিশ্চয়তা; হার প্রতি ত্রৈমাসিকে ঠিক হয়'),
               ('NSC', '5 বছর', 'সরকারি নিশ্চয়তা; কেনার সময়ের হার পুরো মেয়াদে'),
               ('ট্যাক্স-সেভার FD', '5 বছর; আগে ভাঙানো যায় না', 'ব্যাংক জমা; DICGC প্রতি ব্যাংকে ₹5 লাখ পর্যন্ত বিমা করে')],
    }[lang]
    cmp_links = {'PPF': 'ppf-calculator', 'NSC': 'national-savings-certificate-nsc-calculator', 'Tax-saver FD': 'fixed-deposit-fd-calculator',
                 'टैक्स-सेवर FD': 'fixed-deposit-fd-calculator', 'ট্যাক্স-সেভার FD': 'fixed-deposit-fd-calculator'}
    cmp_body = ''.join(f'<tr><th scope="row">' + (f'<a href="{pre}{cmp_links[a]}">{a}</a>' if a in cmp_links and exists(lang, cmp_links[a]) else a)
                       + f'</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in cmp_rows)
    cmp_table = ('<div class="table-responsive"><table class="table table-sm ng-table">\n'
                 f'                        <thead><tr><th scope="col">{L(lang, "80C option", "80C विकल्प", "80C বিকল্প")}</th><th scope="col">{L(lang, "Lock-in", "लॉक-इन", "লক-ইন")}</th>'
                 f'<th scope="col">{L(lang, "Risk", "जोखिम", "ঝুঁকি")}</th></tr></thead>\n'
                 f'                        <tbody>{cmp_body}</tbody></table></div>')

    d80 = 'health-insurance-80d-calculator'
    related = [('80c-tax-saving-calculator', L(lang, '80C tax-saving planner', '80C टैक्स बचत प्लानर', '80C কর সাশ্রয় প্ল্যানার')),
               ('old-vs-new-tax-regime-calculator', L(lang, 'Old vs new regime', 'पुरानी बनाम नई कर व्यवस्था', 'পুরনো বনাম নতুন কর ব্যবস্থা')),
               ('systematic-investment-plan-sip-return-calculator', L(lang, 'SIP calculator', 'SIP कैलकुलेटर', 'SIP ক্যালকুলেটর')),
               ('lumpsum-calculator-online', L(lang, 'Lump sum calculator', 'एकमुश्त निवेश कैलकुलेटर', 'এককালীন বিনিয়োগ ক্যালকুলেটর')),
               ('capital-gain-tax-calculator', L(lang, 'Capital gains tax', 'कैपिटल गेन टैक्स', 'মূলধনী লাভ কর')),
               ('ppf-calculator', L(lang, 'PPF calculator', 'PPF कैलकुलेटर', 'PPF ক্যালকুলেটর')),
               (d80, L(lang, 'Health insurance 80D', 'हेल्थ इंश्योरेंस 80D', 'স্বাস্থ্য বিমা 80D')),
               ('income-tax-calculator', L(lang, 'Income tax calculator', 'इनकम टैक्स कैलकुलेटर', 'আয়কর ক্যালকুলেটর'))]
    links = rel(lang, related)
    a = lambda s, t: f'<a href="{pre}{s}">{t}</a>' if exists(lang, s) else t
    reg = a('old-vs-new-tax-regime-calculator', L(lang, 'old vs new regime calculator', 'पुरानी बनाम नई व्यवस्था कैलकुलेटर', 'পুরনো বনাম নতুন ব্যবস্থার ক্যালকুলেটর'))
    cg = a('capital-gain-tax-calculator', L(lang, 'capital gains tax calculator', 'कैपिटल गेन टैक्स कैलकुलेटर', 'মূলধনী লাভ কর ক্যালকুলেটর'))
    c80 = a('80c-tax-saving-calculator', L(lang, '80C planner', '80C प्लानर', '80C প্ল্যানার'))

    content = {
        'en': f'''                    <h2>How ELSS works</h2>
                    <p>An ELSS (equity-linked savings scheme, often called a tax-saver fund) is an equity mutual fund that invests
                        at least 80% of its money in shares. What you put in, up to {ex['lim']} in a financial year, can be deducted from
                        your taxable income under section 80C, but <b>only in the old tax regime</b>. The ₹1.5 lakh is one limit for
                        everything in 80C together: EPF, PPF, life insurance, home-loan principal, tuition fees, NSC, tax-saver FDs and ELSS.</p>
                    <p>The return is <b>not fixed and not guaranteed</b>. It depends on the share market, so the value can fall below
                        what you invested, especially over a few years. The 12% in the calculator is only an assumption you can change;
                        try a lower figure too.</p>
                    <h2>The 3-year lock-in, instalment by instalment</h2>
                    <p>ELSS units cannot be redeemed for 3 years from the date you buy them. With a SIP, <b>each instalment has its own
                        3 years</b>: a SIP started in January 2027 unlocks its January 2027 units in January 2030, its December 2027 units
                        in December 2030, and so on. A lump sum unlocks on one date, 3 years after you invest. Nothing is paid out when
                        the lock-in ends; the units simply stay invested until you choose to redeem.</p>
                    <h2>Old vs new regime</h2>
                    <p>The new regime is the default and gives no 80C deduction. If you file under it, ELSS saves no tax and is just an
                        equity fund with a lock-in. ELSS helps with tax only if the old regime works out cheaper for you after all your
                        deductions: check with the {reg}. Section numbers here are those of the Income-tax Act, 1961; the Income-tax
                        Act, 2025, in force from 1 April 2026, renumbers them.</p>
                    <p>A full {ex['lim']} deduction saves {ex['s5']} at the 5% slab, {ex['s20']} at 20% and {ex['s30']} at 30% (4% cess
                        included), if the whole amount falls in that slab.</p>
                    <h2>SIP or lump sum for 80C?</h2>
                    <p>The deduction for a financial year counts only what you actually invest between 1 April and 31 March. A SIP of
                        {ex['sip']} a month started in January puts in just three instalments ({ex['jan']}) before 31 March, a saving of
                        {ex['jansave']} at the 30% slab. To use the full limit this year you would need a lump sum by 31 March; from April a
                        {ex['sip']} SIP fills the limit over the year. A SIP spreads your buying over many market levels; a lump sum buys at
                        one level. Neither is sure to do better, and it is sensible not to leave tax investing to the last week of March.</p>
                    <h2>Tax when you redeem</h2>
                    <p>Because of the lock-in, every ELSS redemption is a long-term capital gain. For sales from 23 July 2024, long-term
                        gains on equity funds are taxed at <b>12.5% above ₹1.25 lakh in a financial year</b>, plus 4% cess. The ₹1.25 lakh
                        covers all your equity gains in that year together, so spreading redemptions over several years can keep more of
                        the gain tax-free. Dividends (IDCW), if you choose that option, are taxed at your slab. See the {cg}.</p>
                    <h2>Worked example</h2>
                    <p>Suppose {ex['sip']} a month for 10 years at an assumed 12% a year. You invest {ex['inv10']} and the estimated value
                        is {ex['v10']} (gain {ex['g10']}). At the end, {ex['u10']} is free to redeem and {ex['l10']} from the last three
                        years of instalments is still locked. Redeeming the whole unlocked part in one year would mean about {ex['tax10']}
                        of LTCG tax. A one-time {ex['lump']} for the same 10 years at the same assumed return would grow to about
                        {ex['lv10']}.</p>
                    {table}
                    <p class="small text-muted">Assumed 12% a year; real returns will differ and can be negative.</p>
                    <h2>ELSS compared with PPF, NSC and tax-saver FD</h2>
                    {cmp_table}
                    <p>ELSS has the shortest lock-in of the 80C options but the value is not protected. PPF, NSC and tax-saver FDs pay a
                        known rate and lock your money for longer.</p>
                    <h2>When ELSS may suit you</h2>
                    <ul>
                        <li>You file under the old regime and still have 80C room after EPF, insurance and loan principal (the {c80}
                            shows what is left).</li>
                        <li>You will not need the money for at least 3 years, and ideally longer: equity needs time to ride out falls.</li>
                        <li>You are comfortable seeing the value go down for a while.</li>
                    </ul>
                    <p>It may not suit you if you need the money soon, if you are in the new regime and want a tax benefit, or if your
                        80C limit is already full. This page does not recommend any fund.</p>
                    <h2>Related calculators</h2>
                    <p>{links}</p>
''',
        'hi': f'''                    <h2>ELSS कैसे काम करता है</h2>
                    <p>ELSS (इक्विटी लिंक्ड सेविंग्स स्कीम, जिसे टैक्स-सेवर फ़ंड भी कहते हैं) एक इक्विटी म्यूचुअल फ़ंड है, जो अपना कम से कम
                        80% पैसा शेयरों में लगाता है। एक वित्त वर्ष में {ex['lim']} तक का निवेश सेक्शन 80C में टैक्सेबल आय से घटाया जा सकता है,
                        लेकिन <b>सिर्फ़ पुरानी टैक्स व्यवस्था में</b>। यह ₹1.5 लाख 80C की सभी चीज़ों की एक ही सीमा है: EPF, PPF, जीवन बीमा,
                        होम लोन का मूलधन, ट्यूशन फ़ीस, NSC, टैक्स-सेवर FD और ELSS, सब मिलाकर।</p>
                    <p>रिटर्न <b>न तय है, न गारंटी वाला</b>। यह शेयर बाज़ार पर निर्भर है, इसलिए कुछ सालों में मूल्य लगाई रकम से नीचे भी जा सकता है।
                        कैलकुलेटर का 12% सिर्फ़ मान लिया गया आँकड़ा है, इसे बदलकर कम रिटर्न पर भी देखें।</p>
                    <h2>3 साल का लॉक-इन, हर किस्त का अलग</h2>
                    <p>ELSS की यूनिट ख़रीदने की तारीख़ से 3 साल तक नहीं बेची जा सकतीं। SIP में <b>हर किस्त के 3 साल अलग गिने जाते हैं</b>: जनवरी 2027
                        से शुरू SIP की जनवरी 2027 वाली यूनिट जनवरी 2030 में खुलेंगी, दिसंबर 2027 वाली दिसंबर 2030 में, और इसी तरह आगे। एकमुश्त
                        निवेश एक ही तारीख़ को, 3 साल बाद खुलता है। लॉक-इन ख़त्म होने पर पैसा अपने आप नहीं आता; यूनिट तब तक लगी रहती हैं जब तक
                        आप ख़ुद न निकालें।</p>
                    <h2>पुरानी या नई व्यवस्था</h2>
                    <p>नई व्यवस्था डिफ़ॉल्ट है और इसमें 80C की छूट नहीं है। अगर आप नई व्यवस्था में रिटर्न भरते हैं तो ELSS से टैक्स नहीं बचता, यह बस
                        लॉक-इन वाला इक्विटी फ़ंड रह जाता है। ELSS टैक्स में तभी मदद करता है जब सारी छूटों के बाद पुरानी व्यवस्था आपके लिए सस्ती पड़े:
                        {reg} से जाँच लें। यहाँ के सेक्शन नंबर आयकर अधिनियम, 1961 के हैं; 1 अप्रैल 2026 से लागू आयकर अधिनियम, 2025 में इनके नंबर बदले हैं।</p>
                    <p>पूरी {ex['lim']} की छूट से 5% स्लैब में {ex['s5']}, 20% में {ex['s20']} और 30% में {ex['s30']} टैक्स बचता है (4% सेस सहित),
                        बशर्ते पूरी रकम उसी स्लैब में आए।</p>
                    <h2>80C के लिए SIP या एकमुश्त?</h2>
                    <p>किसी वित्त वर्ष की छूट में वही गिना जाता है जो आप 1 अप्रैल से 31 मार्च के बीच सच में लगाते हैं। जनवरी में शुरू की गई
                        {ex['sip']} महीने की SIP 31 मार्च से पहले सिर्फ़ तीन किस्त ({ex['jan']}) डालती है, यानी 30% स्लैब में {ex['jansave']} की बचत। इसी
                        साल पूरी सीमा भरनी हो तो 31 मार्च तक एकमुश्त लगाना होगा; अप्रैल से शुरू {ex['sip']} की SIP साल भर में सीमा भर देती है। SIP से
                        ख़रीद बाज़ार के कई स्तरों पर बँट जाती है, एकमुश्त एक ही स्तर पर होता है। कौन बेहतर रहेगा, यह पक्का नहीं कहा जा सकता; और टैक्स
                        का निवेश मार्च के आख़िरी हफ़्ते पर न छोड़ें।</p>
                    <h2>निकालने पर टैक्स</h2>
                    <p>लॉक-इन की वजह से ELSS से हर निकासी लॉन्ग-टर्म कैपिटल गेन होती है। 23 जुलाई 2024 से इक्विटी फ़ंड के लॉन्ग-टर्म मुनाफ़े पर
                        <b>एक वित्त वर्ष में ₹1.25 लाख से ऊपर 12.5%</b> टैक्स लगता है, ऊपर से 4% सेस। ₹1.25 लाख उस साल के आपके सारे इक्विटी मुनाफ़े
                        मिलाकर है, इसलिए निकासी कई सालों में बाँटें तो ज़्यादा मुनाफ़ा टैक्स-फ़्री रह सकता है। डिविडेंड (IDCW) विकल्प चुनें तो वह आपके
                        स्लैब से टैक्सेबल है। {cg} देखें।</p>
                    <h2>एक उदाहरण</h2>
                    <p>मान लीजिए 10 साल तक हर महीने {ex['sip']}, 12% सालाना के अनुमान पर। आप {ex['inv10']} लगाते हैं और अनुमानित मूल्य {ex['v10']}
                        बनता है (मुनाफ़ा {ex['g10']})। अंत में {ex['u10']} निकाला जा सकता है और आख़िरी तीन साल की किस्तों का {ex['l10']} अभी लॉक रहता है।
                        पूरा खुला हिस्सा एक ही साल में निकालें तो लगभग {ex['tax10']} LTCG टैक्स बनेगा। उन्हीं 10 साल और उसी अनुमानित रिटर्न पर एक बार
                        का {ex['lump']} लगभग {ex['lv10']} बनता।</p>
                    {table}
                    <p class="small text-muted">सालाना 12% माना गया है; असली रिटर्न अलग होगा और घाटा भी हो सकता है।</p>
                    <h2>ELSS बनाम PPF, NSC और टैक्स-सेवर FD</h2>
                    {cmp_table}
                    <p>80C के विकल्पों में ELSS का लॉक-इन सबसे छोटा है, पर मूल्य सुरक्षित नहीं है। PPF, NSC और टैक्स-सेवर FD में दर पहले से पता
                        होती है और पैसा ज़्यादा समय के लिए बँधता है।</p>
                    <h2>ELSS कब ठीक रहता है</h2>
                    <ul>
                        <li>आप पुरानी व्यवस्था में रिटर्न भरते हैं और EPF, बीमा और लोन के मूलधन के बाद भी 80C में जगह बची है ({c80} से
                            देखें कितनी बची)।</li>
                        <li>यह पैसा कम से कम 3 साल, और बेहतर हो कि उससे ज़्यादा, नहीं चाहिए: इक्विटी को गिरावट से उबरने में समय लगता है।</li>
                        <li>कुछ समय तक मूल्य घटता दिखे तो आप घबराएँगे नहीं।</li>
                    </ul>
                    <p>अगर पैसा जल्दी चाहिए, आप नई व्यवस्था में हैं और टैक्स बचाना चाहते हैं, या 80C की सीमा पहले ही भर चुकी है, तो यह ठीक नहीं
                        रहेगा। यह पेज किसी फ़ंड की सलाह नहीं देता।</p>
                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p>{links}</p>
''',
        'bn': f'''                    <h2>ELSS কীভাবে কাজ করে</h2>
                    <p>ELSS (ইক্যুইটি লিঙ্কড সেভিংস স্কিম, অনেকে বলেন ট্যাক্স-সেভার ফান্ড) একটা ইক্যুইটি মিউচুয়াল ফান্ড, যা তার টাকার অন্তত
                        80% শেয়ারে লাগায়। এক অর্থবছরে {ex['lim']} পর্যন্ত বিনিয়োগ 80C ধারায় করযোগ্য আয় থেকে বাদ দেওয়া যায়, কিন্তু
                        <b>শুধু পুরনো কর ব্যবস্থায়</b>। এই ₹1.5 লাখ 80C-র সব কিছুর একটাই সীমা: EPF, PPF, জীবন বিমা, হোম লোনের আসল,
                        টিউশন ফি, NSC, ট্যাক্স-সেভার FD আর ELSS, সব মিলিয়ে।</p>
                    <p>রিটার্ন <b>বাঁধা নয়, নিশ্চিতও নয়</b>। এটা শেয়ার বাজারের ওপর নির্ভর করে, তাই কয়েক বছরে মূল্য লাগানো টাকার নিচেও নামতে পারে।
                        ক্যালকুলেটরের 12% শুধু ধরে নেওয়া একটা সংখ্যা; কম রিটার্ন দিয়েও দেখে নিন।</p>
                    <h2>3 বছরের লক-ইন, প্রতিটি কিস্তির আলাদা</h2>
                    <p>ELSS-এর ইউনিট কেনার দিন থেকে 3 বছর বিক্রি করা যায় না। SIP-এ <b>প্রতিটি কিস্তির 3 বছর আলাদা করে গোনা হয়</b>: জানুয়ারি 2027-এ
                        শুরু SIP-এর জানুয়ারি 2027-এর ইউনিট খুলবে জানুয়ারি 2030-এ, ডিসেম্বর 2027-এরটা ডিসেম্বর 2030-এ, এভাবেই। এককালীন বিনিয়োগ একটাই
                        দিনে, 3 বছর পরে খোলে। লক-ইন শেষ হলে টাকা নিজে থেকে আসে না; আপনি না তোলা পর্যন্ত ইউনিট লাগানোই থাকে।</p>
                    <h2>পুরনো না নতুন ব্যবস্থা</h2>
                    <p>নতুন ব্যবস্থা ডিফল্ট, তাতে 80C ছাড় নেই। নতুন ব্যবস্থায় রিটার্ন জমা দিলে ELSS-এ কর বাঁচে না, তখন এটা শুধু লক-ইন থাকা একটা
                        ইক্যুইটি ফান্ড। সব ছাড় ধরার পর পুরনো ব্যবস্থা আপনার পক্ষে সস্তা হলে তবেই ELSS করে সাহায্য করে: {reg} দিয়ে মিলিয়ে নিন।
                        এখানে ধারার নম্বরগুলো আয়কর আইন, 1961-এর; 1 এপ্রিল 2026 থেকে চালু আয়কর আইন, 2025-এ এগুলোর নম্বর বদলেছে।</p>
                    <p>পুরো {ex['lim']} ছাড়ে 5% স্ল্যাবে {ex['s5']}, 20%-এ {ex['s20']} আর 30%-এ {ex['s30']} কর বাঁচে (4% সেস সহ), যদি পুরো টাকাটা
                        সেই স্ল্যাবে পড়ে।</p>
                    <h2>80C-র জন্য SIP না এককালীন?</h2>
                    <p>কোনো অর্থবছরের ছাড়ে শুধু সেটাই ধরা হয় যা আপনি 1 এপ্রিল থেকে 31 মার্চের মধ্যে সত্যিই লাগান। জানুয়ারিতে শুরু করা মাসে
                        {ex['sip']}-এর SIP 31 মার্চের আগে মাত্র তিনটে কিস্তি ({ex['jan']}) দেয়, মানে 30% স্ল্যাবে {ex['jansave']} সাশ্রয়। এ বছরই পুরো সীমা
                        ভরতে চাইলে 31 মার্চের মধ্যে এককালীন লাগাতে হবে; এপ্রিল থেকে {ex['sip']}-এর SIP সারা বছরে সীমা ভরে দেয়। SIP-এ কেনাটা বাজারের
                        নানা স্তরে ছড়িয়ে যায়, এককালীনে একটাই স্তরে। কোনটা ভালো করবে তা নিশ্চিত নয়; আর করের বিনিয়োগ মার্চের শেষ সপ্তাহের জন্য
                        ফেলে রাখবেন না।</p>
                    <h2>তোলার সময় কর</h2>
                    <p>লক-ইনের জন্য ELSS থেকে প্রতিটি তোলাই দীর্ঘমেয়াদি মূলধনী লাভ। 23 জুলাই 2024 থেকে ইক্যুইটি ফান্ডের দীর্ঘমেয়াদি লাভে
                        <b>এক অর্থবছরে ₹1.25 লাখের ওপরে 12.5%</b> কর, সঙ্গে 4% সেস। ₹1.25 লাখ সেই বছরের আপনার সব ইক্যুইটি লাভ মিলিয়ে, তাই কয়েক বছরে
                        ভাগ করে তুললে বেশি লাভ করমুক্ত থাকতে পারে। ডিভিডেন্ড (IDCW) বিকল্প নিলে তা আপনার স্ল্যাবে করযোগ্য। {cg} দেখুন।</p>
                    <h2>একটা উদাহরণ</h2>
                    <p>ধরুন 10 বছর ধরে প্রতি মাসে {ex['sip']}, বছরে 12% ধরে নিয়ে। আপনি লাগাবেন {ex['inv10']}, আনুমানিক মূল্য দাঁড়াবে {ex['v10']}
                        (লাভ {ex['g10']})। শেষে {ex['u10']} তোলা যাবে, আর শেষ তিন বছরের কিস্তির {ex['l10']} তখনও লক থাকবে। খোলা অংশ পুরোটা এক বছরে
                        তুললে মোটামুটি {ex['tax10']} LTCG কর হবে। একই 10 বছরে একই ধরে নেওয়া রিটার্নে একবারের {ex['lump']} হত প্রায় {ex['lv10']}।</p>
                    {table}
                    <p class="small text-muted">বছরে 12% ধরে নেওয়া হয়েছে; আসল রিটার্ন আলাদা হবে, লোকসানও হতে পারে।</p>
                    <h2>ELSS বনাম PPF, NSC আর ট্যাক্স-সেভার FD</h2>
                    {cmp_table}
                    <p>80C-র বিকল্পগুলোর মধ্যে ELSS-এর লক-ইন সবচেয়ে ছোট, কিন্তু মূল্য সুরক্ষিত নয়। PPF, NSC আর ট্যাক্স-সেভার FD-তে হার আগে থেকে
                        জানা, আর টাকা বেশি দিন আটকে থাকে।</p>
                    <h2>ELSS কখন মানানসই</h2>
                    <ul>
                        <li>আপনি পুরনো ব্যবস্থায় রিটার্ন জমা দেন, আর EPF, বিমা আর লোনের আসলের পরেও 80C-তে জায়গা বাকি ({c80} দিয়ে দেখুন কত
                            বাকি)।</li>
                        <li>এই টাকা অন্তত 3 বছর, ভালো হয় তারও বেশি, লাগবে না: পতন সামলে উঠতে ইক্যুইটির সময় লাগে।</li>
                        <li>কিছুদিন মূল্য কমে থাকলে আপনি ঘাবড়ে যাবেন না।</li>
                    </ul>
                    <p>টাকা তাড়াতাড়ি লাগলে, নতুন ব্যবস্থায় থেকে কর বাঁচাতে চাইলে, বা 80C সীমা আগেই ভরে গেলে এটা মানানসই নয়। এই পাতা কোনো ফান্ডের
                        পরামর্শ দেয় না।</p>
                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p>{links}</p>
''',
    }[lang]

    faqs = {
        'en': [('What is the lock-in period of ELSS?',
                'Three years from the date you buy the units. With a SIP, each instalment is locked for three years from its own date, so the units unlock month by month.'),
               ('Can I claim ELSS under the new tax regime?',
                'No. The 80C deduction, including ELSS, is available only in the old regime. In the new regime ELSS is simply an equity fund with a lock-in.'),
               ('How much tax can I save with ELSS?',
                f'ELSS shares the {ex["lim"]} 80C limit with EPF, PPF, insurance and the rest. A full {ex["lim"]} deduction saves {ex["s5"]} at 5%, {ex["s20"]} at 20% and {ex["s30"]} at 30%, with 4% cess.'),
               ('Are ELSS returns guaranteed?',
                'No. ELSS invests in shares, so returns are market-linked and the value can fall below what you invested. The return in the calculator is only an assumption.'),
               ('How is ELSS taxed when I redeem?',
                'Redemptions after the lock-in are long-term capital gains: 12.5% on gains above ₹1.25 lakh in a financial year (all equity gains together), plus 4% cess, for sales from 23 July 2024.'),
               ('Should I start a SIP or invest a lump sum before 31 March?',
                'Only what you invest by 31 March counts for that year. A SIP started in January adds just three instalments; a lump sum by 31 March can use more of the limit. Neither is sure to earn more.'),
               ('What happens when the lock-in ends?',
                'Nothing is paid out automatically. The units stay invested and you can redeem them, fully or partly, whenever you choose.')],
        'hi': [('ELSS का लॉक-इन कितने साल का है?',
                'यूनिट ख़रीदने की तारीख़ से 3 साल। SIP में हर किस्त अपनी तारीख़ से 3 साल लॉक रहती है, इसलिए यूनिट महीने-दर-महीने खुलती हैं।'),
               ('क्या नई टैक्स व्यवस्था में ELSS की छूट मिलती है?',
                'नहीं। ELSS समेत 80C की छूट सिर्फ़ पुरानी व्यवस्था में है। नई व्यवस्था में ELSS बस लॉक-इन वाला इक्विटी फ़ंड है।'),
               ('ELSS से कितना टैक्स बच सकता है?',
                f'ELSS, EPF, PPF, बीमा वग़ैरह के साथ {ex["lim"]} की 80C सीमा साझा करता है। पूरी {ex["lim"]} की छूट से 5% पर {ex["s5"]}, 20% पर {ex["s20"]} और 30% पर {ex["s30"]} बचते हैं, 4% सेस सहित।'),
               ('क्या ELSS का रिटर्न तय है?',
                'नहीं। ELSS शेयरों में लगता है, इसलिए रिटर्न बाज़ार से जुड़ा है और मूल्य लगाई रकम से नीचे भी जा सकता है। कैलकुलेटर का रिटर्न सिर्फ़ अनुमान है।'),
               ('ELSS निकालने पर टैक्स कैसे लगता है?',
                'लॉक-इन के बाद की निकासी लॉन्ग-टर्म कैपिटल गेन है: एक वित्त वर्ष में ₹1.25 लाख से ऊपर के मुनाफ़े पर 12.5% (सारे इक्विटी मुनाफ़े मिलाकर), ऊपर से 4% सेस, 23 जुलाई 2024 से।'),
               ('31 मार्च से पहले SIP शुरू करें या एकमुश्त लगाएँ?',
                'उस साल की छूट में सिर्फ़ 31 मार्च तक लगाया पैसा गिना जाता है। जनवरी में शुरू SIP सिर्फ़ तीन किस्त जोड़ती है; 31 मार्च तक एकमुश्त से सीमा ज़्यादा भर सकती है। कौन ज़्यादा कमाएगा, तय नहीं।'),
               ('लॉक-इन ख़त्म होने पर क्या होता है?',
                'पैसा अपने आप नहीं आता। यूनिट लगी रहती हैं और आप जब चाहें, पूरी या कुछ, निकाल सकते हैं।')],
        'bn': [('ELSS-এর লক-ইন কত বছরের?',
                'ইউনিট কেনার দিন থেকে 3 বছর। SIP-এ প্রতিটি কিস্তি নিজের তারিখ থেকে 3 বছর লক থাকে, তাই ইউনিট মাসে মাসে খোলে।'),
               ('নতুন কর ব্যবস্থায় কি ELSS-এর ছাড় মেলে?',
                'না। ELSS সহ 80C ছাড় শুধু পুরনো ব্যবস্থায়। নতুন ব্যবস্থায় ELSS শুধু লক-ইন থাকা একটা ইক্যুইটি ফান্ড।'),
               ('ELSS-এ কত কর বাঁচতে পারে?',
                f'ELSS, EPF, PPF, বিমা ইত্যাদির সঙ্গে {ex["lim"]}-এর 80C সীমা ভাগ করে। পুরো {ex["lim"]} ছাড়ে 5%-এ {ex["s5"]}, 20%-এ {ex["s20"]} আর 30%-এ {ex["s30"]} বাঁচে, 4% সেস সহ।'),
               ('ELSS-এর রিটার্ন কি নিশ্চিত?',
                'না। ELSS শেয়ারে লাগায়, তাই রিটার্ন বাজারের সঙ্গে যুক্ত আর মূল্য লাগানো টাকার নিচেও নামতে পারে। ক্যালকুলেটরের রিটার্ন শুধু অনুমান।'),
               ('ELSS তুললে কর কীভাবে লাগে?',
                'লক-ইনের পরে তোলা দীর্ঘমেয়াদি মূলধনী লাভ: এক অর্থবছরে ₹1.25 লাখের ওপরের লাভে 12.5% (সব ইক্যুইটি লাভ মিলিয়ে), সঙ্গে 4% সেস, 23 জুলাই 2024 থেকে।'),
               ('31 মার্চের আগে SIP শুরু করব, না এককালীন লাগাব?',
                'সেই বছরের ছাড়ে শুধু 31 মার্চের মধ্যে লাগানো টাকা ধরা হয়। জানুয়ারিতে শুরু SIP মাত্র তিনটে কিস্তি যোগ করে; 31 মার্চের মধ্যে এককালীনে সীমা বেশি ভরতে পারে। কোনটা বেশি আয় করবে, নিশ্চিত নয়।'),
               ('লক-ইন শেষ হলে কী হয়?',
                'টাকা নিজে থেকে আসে না। ইউনিট লাগানোই থাকে, আপনি যখন খুশি পুরো বা কিছুটা তুলতে পারেন।')],
    }[lang]

    return dict(lang=lang, alternates=ALL, published='2027-01-01T10:00:00+05:30', slug=SLUG,
                title=L(lang, 'ELSS Calculator: SIP Returns, 80C Tax Saving & 3-Year Lock-in | Nivesguru',
                        'ELSS कैलकुलेटर: SIP रिटर्न, 80C टैक्स बचत और 3 साल का लॉक-इन | Nivesguru',
                        'ELSS ক্যালকুলেটর: SIP রিটার্ন, 80C কর সাশ্রয় আর 3 বছরের লক-ইন | Nivesguru'),
                description=L(lang, 'ELSS calculator for a SIP or lump sum: estimated value, 80C deduction and tax saved in the old regime, when each instalment\'s 3-year lock-in ends, and LTCG tax.',
                              'ELSS में SIP या एकमुश्त निवेश का अनुमानित मूल्य, पुरानी व्यवस्था में 80C छूट और बचा टैक्स, हर किस्त का 3 साल का लॉक-इन कब खुलेगा और LTCG टैक्स निकालें।',
                              'ELSS-এ SIP বা এককালীন বিনিয়োগের আনুমানিক মূল্য, পুরনো ব্যবস্থায় 80C ছাড় আর বাঁচা কর, প্রতিটি কিস্তির 3 বছরের লক-ইন কবে শেষ আর LTCG কর হিসাব করুন।'),
                app_name=L(lang, 'ELSS Calculator', 'ELSS कैलकुलेटर', 'ELSS ক্যালকুলেটর'),
                h1=L(lang, 'ELSS Calculator: Returns, 80C Tax Saving and Lock-in', 'ELSS कैलकुलेटर: रिटर्न, 80C टैक्स बचत और लॉक-इन', 'ELSS ক্যালকুলেটর: রিটার্ন, 80C কর সাশ্রয় আর লক-ইন'),
                crumb=L(lang, 'ELSS calculator', 'ELSS कैलकुलेटर', 'ELSS ক্যালকুলেটর'),
                tagline=L(lang, 'SIP or lump sum · 80C up to ₹1.5 lakh (old regime only) · 3-year lock-in for each instalment · LTCG 12.5% above ₹1.25 lakh',
                          'SIP या एकमुश्त · 80C में ₹1.5 लाख तक (सिर्फ़ पुरानी व्यवस्था) · हर किस्त का 3 साल का लॉक-इन · ₹1.25 लाख से ऊपर 12.5% LTCG',
                          'SIP বা এককালীন · 80C-তে ₹1.5 লাখ পর্যন্ত (শুধু পুরনো ব্যবস্থা) · প্রতিটি কিস্তির 3 বছরের লক-ইন · ₹1.25 লাখের ওপরে 12.5% LTCG'),
                basis=L(lang, 'Income-tax rules for FY 2026-27', 'FY 2026-27 के इनकम-टैक्स नियम', 'FY 2026-27-এর আয়কর নিয়ম'),
                form=form, result=result, script=script, content=content, faqs=faqs)


if __name__ == '__main__':
    for lang in sys.argv[1:] or ALL:
        p = elss_page(lang); page(p); print('built', lang, p['slug'])
