"""Section 80D (health insurance) deduction calculator, in English, Hindi and Bengali.

    cd tools/page-generator && NG_DATE=2027-01-01 python3 p_80d.py

Rules (FY 2026-27, old tax regime only; the new regime allows no 80D):
  - self, spouse and dependent children: up to d80_self (d80_self_senior if you or your spouse is 60+)
  - parents: a separate d80_parents (d80_parents_senior if either parent is 60+)
  - preventive health check-ups: up to CHECKUP for the whole family, inside those limits (cash allowed)
  - a senior citizen with no health insurance: medical expenses count instead, inside the 60+ limit
  - premium paid in cash does not count; a multi-year premium paid upfront is spread evenly over the years
The four limits come from tax_rules.CURRENT (the calculator reads the same values through calc-core.js), the old
slab rates and cess too. Worked examples are computed by d80() below, which is the calculator's own logic, so the
text always matches what the calculator shows. Links to elss-calculator appear only once that page exists.
"""
import json, os, sys
from base import field, select, page, REPO
import tax_rules

ALL = ['en', 'hi', 'bn']
SLUG = 'health-insurance-80d-calculator'
PUBLISHED = '2027-01-01T10:00:00+05:30'
R0 = tax_rules.CURRENT
LIM = R0['limits']
SELF, SELF_SR, PAR, PAR_SR = LIM['d80_self'], LIM['d80_self_senior'], LIM['d80_parents'], LIM['d80_parents_senior']
CHECKUP = 5000                       # preventive health check-ups, whole family, within the limits above
CESS = R0['cess']
RATES = sorted({int(r * 100) for _, r in R0['old']['slabs'] if r > 0})       # [5, 20, 30]
BANDS = []                                                                     # (rate %, from, to) of the old slabs
_lo = 0
for _up, _r in R0['old']['slabs']:
    if _r > 0:
        BANDS.append((int(_r * 100), _lo, _up))
    _lo = _up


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


def lakh(n, lang):
    u = L(lang, 'lakh', 'लाख', 'লাখ')
    v = n / 100000
    return f'₹{v:g} {u}'


def d80(s_sr=False, s_prem=0, s_yrs=1, s_chk=0, s_med=0, p_sr=False, p_prem=0, p_yrs=1, p_chk=0, p_med=0):
    """Same steps as the page script: premium (this year's share) first, then medical expenses of an uninsured
    senior, then check-ups (family total CHECKUP), each group capped at its own limit."""
    out = {}
    for g, sr, prem, yrs, med, lim in (('s', s_sr, s_prem, s_yrs, s_med, SELF_SR if s_sr else SELF),
                                       ('p', p_sr, p_prem, p_yrs, p_med, PAR_SR if p_sr else PAR)):
        a = prem / max(yrs, 1)
        pc = min(a, lim)
        mc = min(med if sr else 0, lim - pc)
        out[g] = dict(lim=lim, prem=pc, med=mc, year=a)
    out['s']['chk'] = cs = min(s_chk, out['s']['lim'] - out['s']['prem'] - out['s']['med'], CHECKUP)
    out['p']['chk'] = min(p_chk, out['p']['lim'] - out['p']['prem'] - out['p']['med'], CHECKUP - cs)
    for g, chk, med in (('s', s_chk, s_med), ('p', p_chk, p_med)):
        o = out[g]
        o['ded'] = o['prem'] + o['med'] + o['chk']
        o['unused'] = o['lim'] - o['ded']
        o['over'] = o['year'] + med + chk - o['ded']
    out['total'] = out['s']['ded'] + out['p']['ded']
    return out


def saved(ded, rate):
    return ded * rate / 100 * (1 + CESS)


def rel(lang, items):
    pre = '' if lang == 'en' else f'/{lang}/'
    have = [(s, t) for s, t in items if os.path.exists(os.path.join(REPO, (lang + '/' if lang != 'en' else '') + s + '.html'))]
    return ' · '.join(f'<a href="{pre}{s}">{t}</a>' for s, t in have)


# ---------------------------------------------------------------- worked examples
E1 = d80(s_prem=20000, s_chk=5000, p_sr=True, p_prem=40000)              # young family, senior parents
E2 = d80(s_sr=True, s_med=60000)                                        # senior couple, no insurance
E3 = d80(s_prem=32000, s_chk=3000, p_prem=30000)                        # over the limits
E4 = d80(s_prem=54000, s_yrs=3)                                         # 3-year policy paid upfront
EX = dict(e1=inr(E1['total']), e1s=inr(E1['s']['ded']), e1p=inr(E1['p']['ded']), e1u=inr(E1['p']['unused']),
          e1t=inr(saved(E1['total'], 30)),
          e2=inr(E2['total']), e2o=inr(E2['s']['over']), e2t=inr(saved(E2['total'], 20)),
          e3=inr(E3['total']), e3o=inr(E3['s']['over'] + E3['p']['over']), e3t=inr(saved(E3['total'], 30)),
          e4=inr(E4['s']['ded']), e4l=inr(54000 - E4['s']['ded']))
assert round(E1['total']) == 65000 and round(E2['total']) == 50000 and round(E3['total']) == 50000 and round(E4['total']) == 18000


SCRIPT = r'''        function calc() {
            var f = NG.inr, T = NG.rules(), M = T.limits, cess = T.cess, CHK = __CHK__;
            function grp(sr, prem, yrs, med, lim) { var a = prem / Math.max(yrs, 1), pc = Math.min(a, lim);
                return { lim: lim, year: a, prem: pc, med: Math.min(sr ? med : 0, lim - pc), left: prem - a }; }
            var ss = NG.val('ss') > 0, ps = NG.val('ps') > 0, sc = NG.val('sc'), pc = NG.val('pc'), sm = NG.val('sm'), pm = NG.val('pm');
            var s = grp(ss, NG.val('sp'), NG.val('sy') || 1, sm, ss ? M.d80SelfSenior : M.d80Self);
            var p = grp(ps, NG.val('pp'), NG.val('py') || 1, pm, ps ? M.d80ParentsSenior : M.d80Parents);
            s.chk = Math.min(sc, s.lim - s.prem - s.med, CHK); p.chk = Math.min(pc, p.lim - p.prem - p.med, CHK - s.chk);
            [[s, sc, sm], [p, pc, pm]].forEach(function (g) { var o = g[0]; o.ded = o.prem + o.med + o.chk; o.unused = o.lim - o.ded; o.over = o.year + g[2] + g[1] - o.ded; });
            var tot = s.ded + p.ded, rate = NG.val('slab') / 100;
            NG.setText('tot', f(tot)); NG.setText('save', f(tot * rate * (1 + cess)));
            NG.setText('sd', f(s.ded)); NG.setText('pd', f(p.ded)); NG.setText('un', f(s.unused + p.unused));
            function row(l, a, b, cls) { return '<tr' + (cls ? ' class="' + cls + '"' : '') + '><td>' + l + '</td><td class="text-end text-nowrap">' + f(a) + '</td><td class="text-end text-nowrap">' + f(b) + '</td></tr>'; }
            NG.setHTML('tbl', row(R.lim, s.lim, p.lim) + row(R.prem, s.prem, p.prem) + row(R.chk, s.chk, p.chk) + row(R.med, s.med, p.med)
                + row(R.ded, s.ded, p.ded, 'fw-semibold') + row(R.unused, s.unused, p.unused) + (s.over + p.over > 0.5 ? row(R.over, s.over, p.over) : ''));
            var n = [];
            if ((sm > 0 && !ss) || (pm > 0 && !ps)) n.push(R.medOff);
            if (sc + pc > CHK) n.push(R.chkCap.replace('{x}', f(CHK)));
            if (s.left + p.left > 0.5) n.push(R.later.replace('{x}', f(s.left + p.left)));
            if (s.over + p.over > 0.5) n.push(R.overNote.replace('{x}', f(s.over + p.over)));
            n.push(R.rate.replace('{r}', NG.val('slab')));
            NG.setHTML('note', n.map(function (t) { return '<li>' + t + '</li>'; }).join(''));
        }
        NG.bind(calc);'''.replace('__CHK__', str(CHECKUP))


def build(lang):
    yes_no = [('0', L(lang, 'No, both below 60', 'नहीं, दोनों 60 से कम', 'না, দুজনেই 60-এর কম')),
              ('1', L(lang, 'Yes, 60 or older', 'हाँ, 60 या ज़्यादा', 'হ্যাঁ, 60 বা তার বেশি'))]
    yrs = [(str(n), L(lang, f'{n} year' + ('s' if n > 1 else ''), f'{n} साल', f'{n} বছর')) for n in range(1, 6)]
    cash = L(lang, 'Only premium paid by UPI, card, net banking or cheque counts, not cash.',
             'सिर्फ़ UPI, कार्ड, नेट बैंकिंग या चेक से भरा प्रीमियम गिना जाता है, नकद नहीं।',
             'শুধু UPI, কার্ড, নেট ব্যাংকিং বা চেকে দেওয়া প্রিমিয়াম ধরা হয়, নগদ নয়।')
    med_help = L(lang, 'Only for a member aged 60+ who has no health insurance.',
                 'सिर्फ़ उस 60+ सदस्य के लिए जिसका कोई हेल्थ इंश्योरेंस नहीं है।',
                 'শুধু সেই 60+ সদস্যের জন্য, যাঁর কোনো স্বাস্থ্য বিমা নেই।')
    yrs_help = L(lang, 'For a policy paid upfront for more than one year, only one year’s share counts each year.',
                 'कई साल का प्रीमियम एक साथ भरा हो तो हर साल सिर्फ़ एक साल का हिस्सा गिना जाता है।',
                 'কয়েক বছরের প্রিমিয়াম একসঙ্গে দিলে প্রতি বছর শুধু এক বছরের ভাগ ধরা হয়।')
    h = lambda t: f'        <h2 class="h6 mt-2 mb-3">{t}</h2>\n'
    form = (h(L(lang, 'You, spouse and children', 'आप, पति/पत्नी और बच्चे', 'আপনি, স্বামী/স্ত্রী আর সন্তান'))
            + select('ss', L(lang, 'Are you or your spouse 60 or older?', 'क्या आप या आपके पति/पत्नी 60 साल या उससे ज़्यादा के हैं?', 'আপনি বা আপনার স্বামী/স্ত্রীর বয়স কি 60 বা তার বেশি?'), yes_no, '0')
            + field('sp', L(lang, 'Health insurance premium paid', 'भरा गया हेल्थ इंश्योरेंस प्रीमियम', 'দেওয়া স্বাস্থ্য বিমার প্রিমিয়াম'), 20000, 0, 100000, 500, help=cash)
            + select('sy', L(lang, 'Years of cover this premium pays for', 'यह प्रीमियम कितने साल के कवर का है', 'এই প্রিমিয়াম কত বছরের কভারের'), yrs, '1').replace('</select>', f'</select>\n            <div class="form-text">{yrs_help}</div>')
            + field('sc', L(lang, 'Preventive health check-ups', 'प्रिवेंटिव हेल्थ चेक-अप', 'প্রিভেন্টিভ হেলথ চেক-আপ'), 5000, 0, 5000, 500, slider=False)
            + field('sm', L(lang, 'Medical expenses of a senior citizen with no insurance', 'बिना बीमे वाले सीनियर सिटीज़न का इलाज ख़र्च', 'বিমা নেই এমন প্রবীণ নাগরিকের চিকিৎসার খরচ'), 0, 0, 100000, 500, slider=False, help=med_help)
            + h(L(lang, 'Parents', 'माता-पिता', 'বাবা-মা'))
            + select('ps', L(lang, 'Is either parent 60 or older?', 'क्या माता-पिता में से कोई 60 साल या उससे ज़्यादा का है?', 'বাবা-মায়ের কারও বয়স কি 60 বা তার বেশি?'),
                     [('0', L(lang, 'No, both below 60', 'नहीं, दोनों 60 से कम', 'না, দুজনেই 60-এর কম')), ('1', L(lang, 'Yes, 60 or older', 'हाँ, 60 या ज़्यादा', 'হ্যাঁ, 60 বা তার বেশি'))], '1')
            + field('pp', L(lang, 'Health insurance premium paid for parents', 'माता-पिता का भरा गया हेल्थ इंश्योरेंस प्रीमियम', 'বাবা-মায়ের জন্য দেওয়া স্বাস্থ্য বিমার প্রিমিয়াম'), 40000, 0, 100000, 500, help=cash)
            + select('py', L(lang, 'Years of cover this premium pays for', 'यह प्रीमियम कितने साल के कवर का है', 'এই প্রিমিয়াম কত বছরের কভারের'), yrs, '1')
            + field('pc', L(lang, 'Preventive health check-ups for parents', 'माता-पिता के प्रिवेंटिव हेल्थ चेक-अप', 'বাবা-মায়ের প্রিভেন্টিভ হেলথ চেক-আপ'), 0, 0, 5000, 500, slider=False)
            + field('pm', L(lang, 'Medical expenses of a senior parent with no insurance', 'बिना बीमे वाले सीनियर माता/पिता का इलाज ख़र्च', 'বিমা নেই এমন প্রবীণ বাবা/মায়ের চিকিৎসার খরচ'), 0, 0, 100000, 500, slider=False, help=med_help)
            + h(L(lang, 'Your tax slab', 'आपका टैक्स स्लैब', 'আপনার কর স্ল্যাব'))
            + select('slab', L(lang, 'Old-regime slab rate on your top income', 'पुरानी व्यवस्था में आपकी सबसे ऊपरी आय पर स्लैब दर', 'পুরনো ব্যবস্থায় আপনার সবচেয়ে ওপরের আয়ের স্ল্যাব হার'),
                     [(str(r), L(lang, f'{r}% (taxable income {lakh(a, lang)} to {lakh(b, lang)})' if b else f'{r}% (taxable income above {lakh(a, lang)})',
                                 f'{r}% (टैक्सेबल आय {lakh(a, lang)} से {lakh(b, lang)})' if b else f'{r}% (टैक्सेबल आय {lakh(a, lang)} से ऊपर)',
                                 f'{r}% (করযোগ্য আয় {lakh(a, lang)} থেকে {lakh(b, lang)})' if b else f'{r}% (করযোগ্য আয় {lakh(a, lang)}-এর বেশি)'))
                      for r, a, b in BANDS], '20'))
    R = dict(lim=L(lang, 'Limit', 'सीमा', 'সীমা'),
             prem=L(lang, 'Premium (this year’s share)', 'प्रीमियम (इस साल का हिस्सा)', 'প্রিমিয়াম (এই বছরের ভাগ)'),
             chk=L(lang, 'Health check-ups', 'हेल्थ चेक-अप', 'হেলথ চেক-আপ'),
             med=L(lang, 'Medical expenses (uninsured senior)', 'इलाज ख़र्च (बिना बीमे वाले सीनियर)', 'চিকিৎসার খরচ (বিমাহীন প্রবীণ)'),
             ded=L(lang, 'Deduction', 'कटौती', 'ছাড়'), unused=L(lang, 'Limit left unused', 'बची हुई सीमा', 'অব্যবহৃত সীমা'),
             over=L(lang, 'Not deductible (over the limit)', 'कटौती नहीं मिलेगी (सीमा से ऊपर)', 'ছাড় মিলবে না (সীমার বেশি)'),
             medOff=L(lang, 'Medical expenses count only for a senior citizen (60+) with no health insurance; set the 60+ question to “Yes” if that applies.',
                      'इलाज का ख़र्च सिर्फ़ बिना हेल्थ इंश्योरेंस वाले सीनियर सिटीज़न (60+) के लिए गिना जाता है; ऐसा है तो 60+ वाले सवाल में “हाँ” चुनें।',
                      'চিকিৎসার খরচ শুধু স্বাস্থ্য বিমা নেই এমন প্রবীণ নাগরিকের (60+) জন্য ধরা হয়; তেমন হলে 60+ প্রশ্নে “হ্যাঁ” বাছুন।'),
             chkCap=L(lang, 'Health check-ups count up to {x} for the whole family together, inside the limits.',
                      'हेल्थ चेक-अप पूरे परिवार का मिलाकर {x} तक ही गिना जाता है, और वह भी सीमा के अंदर।',
                      'হেলথ চেক-আপ পুরো পরিবার মিলিয়ে {x} পর্যন্তই ধরা হয়, তাও সীমার মধ্যে।'),
             later=L(lang, '{x} of the premium is for later years of cover; it is deducted in those years.',
                     'प्रीमियम का {x} आगे के सालों के कवर का है; उसकी कटौती उन्हीं सालों में मिलेगी।',
                     'প্রিমিয়ামের {x} পরের বছরগুলোর কভারের; তার ছাড় সেই বছরগুলোতেই মিলবে।'),
             overNote=L(lang, '{x} is above the limits and gives no deduction.',
                        '{x} सीमा से ऊपर है, उस पर कोई कटौती नहीं मिलती।',
                        '{x} সীমার বেশি, তাতে কোনো ছাড় মেলে না।'),
             rate=L(lang, 'Tax saved = deduction × {r}% + 4% cess, old regime. Surcharge (income above ₹50 lakh) is not included. If your taxable income is ₹5 lakh or less, the 87A rebate already makes your tax nil.',
                    'बचा टैक्स = कटौती × {r}% + 4% सेस, पुरानी व्यवस्था में। सरचार्ज (₹50 लाख से ज़्यादा आय) इसमें नहीं जोड़ा गया। टैक्सेबल आय ₹5 लाख या कम हो तो 87A रिबेट से टैक्स पहले ही शून्य है।',
                    'বাঁচানো কর = ছাড় × {r}% + 4% সেস, পুরনো ব্যবস্থায়। সারচার্জ (₹50 লাখের বেশি আয়) এতে ধরা হয়নি। করযোগ্য আয় ₹5 লাখ বা কম হলে 87A রিবেটে কর আগেই শূন্য।'))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Your Section 80D deduction', 'आपकी धारा 80D कटौती', 'আপনার ধারা 80D ছাড়')}</h2>
                                <div class="ng-kpi mb-3"><small>{L(lang, 'Total 80D deduction (old regime)', 'कुल 80D कटौती (पुरानी व्यवस्था)', 'মোট 80D ছাড় (পুরনো ব্যবস্থা)')}</small><span class="ng-big" id="tot">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Tax saved', 'बचा टैक्स', 'বাঁচানো কর')}</small><b id="save">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Limit left unused', 'बची हुई सीमा', 'অব্যবহৃত সীমা')}</small><b id="un">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'You, spouse, children', 'आप, पति/पत्नी, बच्चे', 'আপনি, স্বামী/স্ত্রী, সন্তান')}</small><b id="sd">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Parents', 'माता-पिता', 'বাবা-মা')}</small><b id="pd">–</b></div></div>
                                </div>
                                <div class="table-responsive"><table class="table table-sm ng-table mb-2">
                                    <thead><tr><th scope="col"></th><th class="text-end" scope="col">{L(lang, 'Self &amp; family', 'आप और परिवार', 'নিজে ও পরিবার')}</th><th class="text-end" scope="col">{L(lang, 'Parents', 'माता-पिता', 'বাবা-মা')}</th></tr></thead>
                                    <tbody id="tbl"></tbody></table></div>
                                <ul class="small mb-2 ps-3" id="note"></ul>
                                <p class="small text-muted mb-0">{L(lang, 'New tax regime (the default): no 80D deduction, so ₹0.', 'नई कर व्यवस्था (डिफ़ॉल्ट) में 80D की कटौती नहीं मिलती, यानी ₹0।', 'নতুন কর ব্যবস্থায় (ডিফল্ট) 80D ছাড় নেই, অর্থাৎ ₹0।')}</p>'''
    script = 'var R = ' + json.dumps(R, ensure_ascii=False) + ';\n' + SCRIPT

    rows = lambda a, b, c: f'<tr><td>{a}</td><td class="text-end text-nowrap">{b}</td><td class="text-end text-nowrap">{c}</td></tr>'
    table = (f'''                    <div class="table-responsive"><table class="table table-sm ng-table">
                        <thead><tr><th scope="col">{L(lang, 'Who is covered', 'किसके लिए', 'কার জন্য')}</th><th class="text-end" scope="col">{L(lang, 'All below 60', 'सब 60 से कम', 'সবাই 60-এর কম')}</th><th class="text-end" scope="col">{L(lang, 'Anyone 60+', 'कोई 60+', 'কেউ 60+')}</th></tr></thead>
                        <tbody>{rows(L(lang, 'You, spouse, dependent children', 'आप, पति/पत्नी, आश्रित बच्चे', 'আপনি, স্বামী/স্ত্রী, নির্ভরশীল সন্তান'), inr(SELF), inr(SELF_SR))}
                            {rows(L(lang, 'Parents (separate limit)', 'माता-पिता (अलग सीमा)', 'বাবা-মা (আলাদা সীমা)'), inr(PAR), inr(PAR_SR))}
                            {rows(L(lang, 'Most you can claim', 'ज़्यादा से ज़्यादा कुल', 'সর্বোচ্চ মোট'), inr(SELF + PAR), inr(SELF_SR + PAR_SR))}</tbody></table></div>
''')
    related = rel(lang, [('80c-tax-saving-calculator', L(lang, '80C tax-saving planner', '80C टैक्स बचत प्लानर', '80C কর সাশ্রয় প্ল্যানার')),
                         ('elss-calculator', L(lang, 'ELSS calculator', 'ELSS कैलकुलेटर', 'ELSS ক্যালকুলেটর')),
                         ('income-tax-calculator', L(lang, 'Income tax', 'इनकम टैक्स', 'আয়কর')),
                         ('old-vs-new-tax-regime-calculator', L(lang, 'Old vs new regime', 'पुरानी बनाम नई व्यवस्था', 'পুরনো বনাম নতুন ব্যবস্থা')),
                         ('pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator', L(lang, 'PMJJBY life cover', 'PMJJBY जीवन बीमा', 'PMJJBY জীবন বিমা')),
                         ('tax-calculators', L(lang, 'All tax calculators', 'सभी टैक्स कैलकुलेटर', 'সব কর ক্যালকুলেটর'))])
    x = EX
    content = {
        'en': f'''                    <h2>What Section 80D covers</h2>
                    <p>Section 80D lets you deduct the health insurance premium you pay for yourself, your spouse, your dependent
                        children and your parents from your taxable income. Preventive health check-ups count too, and a senior
                        citizen who has no health insurance can claim medical expenses instead. It is a deduction in the
                        <b>old tax regime only</b>.</p>
                    <h2>80D limits for FY 2026-27</h2>
                    <p>There are two separate limits: one for you, your spouse and children, and one for your parents. Each
                        limit doubles when someone in that group is 60 or older.</p>
{table}                    <h2>Health insurance for parents</h2>
                    <p>The parents’ limit is in addition to your own. If your parents are below 60, up to {inr(PAR)} counts; if
                        either of them is 60 or older, up to {inr(PAR_SR)}. So a taxpayer below 60 with senior-citizen parents can
                        claim up to {inr(SELF + PAR_SR)} in all.</p>
                    <h2>Senior citizens without health insurance</h2>
                    <p>If a senior citizen (60+) in either group has no health insurance, the medical expenses you pay for them
                        can be claimed instead, within that group’s {inr(SELF_SR)} limit.</p>
                    <h2>Preventive health check-ups</h2>
                    <p>Up to {inr(CHECKUP)} a year of preventive health check-ups counts for the whole family together. This is
                        <b>inside</b> the limits above, not extra: if your premium already uses the full {inr(SELF)}, a check-up
                        adds nothing in that group.</p>
                    <h2>Pay the premium by any mode other than cash</h2>
                    <p>Premium paid in cash gives no deduction. Pay by UPI, card, net banking or cheque. Payments for
                        preventive health check-ups can be made in cash.</p>
                    <h2>Multi-year policies</h2>
                    <p>If you pay the premium for a policy of more than one year in one go, the deduction is spread evenly over
                        the years of cover. A 3-year policy paid ₹54,000 upfront gives {x['e4']} a year, and the remaining
                        {x['e4l']} is claimed in the next two years, within each year’s limit.</p>
                    <h2>Old vs new tax regime</h2>
                    <p>The new tax regime, which is the default, does not allow 80D. The deduction lowers your tax only if you
                        file under the old regime. Compare both with the
                        <a href="old-vs-new-tax-regime-calculator">old vs new regime calculator</a> before you decide.</p>
                    <h2>Worked examples</h2>
                    <ul>
                        <li><b>Young family, senior parents.</b> You pay ₹20,000 premium for yourself, your spouse and child,
                            plus a ₹5,000 health check-up; your parents are over 60 and their premium is ₹40,000. Deduction:
                            {x['e1s']} + {x['e1p']} = <b>{x['e1']}</b>, with {x['e1u']} of the parents’ limit unused. At the 30%
                            slab that saves about {x['e1t']} of tax.</li>
                        <li><b>Senior couple without insurance.</b> You are 65, have no health insurance and spend ₹60,000 on
                            treatment. {x['e2']} counts; the other {x['e2o']} does not. At the 20% slab the tax saved is about
                            {x['e2t']}.</li>
                        <li><b>Premiums above the limit.</b> Below 60, with ₹32,000 premium plus a ₹3,000 check-up for your
                            family and ₹30,000 for parents below 60: the deduction is capped at <b>{x['e3']}</b> and {x['e3o']}
                            gives no deduction. Tax saved at 30%: about {x['e3t']}.</li>
                    </ul>
                    <p class="small">Section numbers are those of the Income-tax Act, 1961; the Income-tax Act, 2025, in force from
                        1 April 2026, renumbers them. Confirm the current rules with the Income Tax Department at
                        <a href="https://www.incometax.gov.in/" rel="noopener" target="_blank">incometax.gov.in</a> before you file.</p>
                    <h2>Related calculators</h2>
                    <p>{related}</p>
''',
        'hi': f'''                    <h2>धारा 80D में क्या आता है</h2>
                    <p>धारा 80D में आप अपने, पति/पत्नी, आश्रित बच्चों और माता-पिता के हेल्थ इंश्योरेंस का प्रीमियम अपनी टैक्सेबल आय से
                        घटा सकते हैं। प्रिवेंटिव हेल्थ चेक-अप का ख़र्च भी गिना जाता है, और जिस सीनियर सिटीज़न का कोई हेल्थ इंश्योरेंस
                        नहीं है, उसके इलाज का ख़र्च भी क्लेम हो सकता है। यह कटौती <b>सिर्फ़ पुरानी कर व्यवस्था</b> में मिलती है।</p>
                    <h2>FY 2026-27 में 80D की सीमा</h2>
                    <p>सीमाएँ दो हैं, अलग-अलग: एक आपके, पति/पत्नी और बच्चों के लिए, दूसरी माता-पिता के लिए। किसी ग्रुप में कोई 60 साल
                        या उससे ऊपर हो तो उस ग्रुप की सीमा दोगुनी हो जाती है।</p>
{table}                    <h2>माता-पिता का हेल्थ इंश्योरेंस</h2>
                    <p>माता-पिता की सीमा आपकी अपनी सीमा के ऊपर से मिलती है। माता-पिता 60 से कम हों तो {inr(PAR)} तक, और दोनों में से
                        कोई भी 60 या ज़्यादा का हो तो {inr(PAR_SR)} तक। यानी 60 से कम उम्र के टैक्सपेयर जिनके माता-पिता सीनियर सिटीज़न
                        हैं, कुल {inr(SELF + PAR_SR)} तक क्लेम कर सकते हैं।</p>
                    <h2>बिना इंश्योरेंस वाले सीनियर सिटीज़न</h2>
                    <p>किसी भी ग्रुप में 60+ सदस्य का हेल्थ इंश्योरेंस नहीं है, तो उसके इलाज पर आपका किया ख़र्च प्रीमियम की जगह
                        क्लेम होता है, उस ग्रुप की {inr(SELF_SR)} की सीमा के अंदर।</p>
                    <h2>प्रिवेंटिव हेल्थ चेक-अप</h2>
                    <p>पूरे परिवार का मिलाकर साल में {inr(CHECKUP)} तक का हेल्थ चेक-अप गिना जाता है। यह ऊपर की सीमाओं के
                        <b>अंदर</b> है, अलग से नहीं: अगर प्रीमियम से ही {inr(SELF)} पूरे हो गए, तो उस ग्रुप में चेक-अप से कुछ नहीं बढ़ता।</p>
                    <h2>प्रीमियम नकद में न भरें</h2>
                    <p>नकद में भरे प्रीमियम पर कोई कटौती नहीं मिलती। UPI, कार्ड, नेट बैंकिंग या चेक से भरें। हेल्थ चेक-अप का
                        भुगतान नकद भी चल जाता है।</p>
                    <h2>कई साल की पॉलिसी</h2>
                    <p>एक से ज़्यादा साल की पॉलिसी का प्रीमियम एक बार में भरा हो, तो कटौती कवर के सालों में बराबर बँटती है। 3 साल की
                        पॉलिसी के लिए ₹54,000 एक साथ भरे, तो हर साल {x['e4']} गिने जाएँगे; बाक़ी {x['e4l']} अगले दो सालों में, हर साल
                        की सीमा के अंदर।</p>
                    <h2>पुरानी बनाम नई कर व्यवस्था</h2>
                    <p>नई कर व्यवस्था, जो डिफ़ॉल्ट है, उसमें 80D नहीं मिलता। यह कटौती तभी टैक्स घटाती है जब आप पुरानी व्यवस्था में
                        रिटर्न भरें। फ़ैसले से पहले <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई व्यवस्था कैलकुलेटर</a>
                        से दोनों की तुलना कर लें।</p>
                    <h2>उदाहरण से समझें</h2>
                    <ul>
                        <li><b>युवा परिवार, सीनियर माता-पिता।</b> मान लीजिए आप अपने, पति/पत्नी और बच्चे के लिए ₹20,000 प्रीमियम भरते हैं और
                            ₹5,000 का हेल्थ चेक-अप कराते हैं; माता-पिता 60 से ऊपर हैं और उनका प्रीमियम ₹40,000 है। कटौती:
                            {x['e1s']} + {x['e1p']} = <b>{x['e1']}</b>, माता-पिता की सीमा में {x['e1u']} बचा रहा। 30% स्लैब पर करीब
                            {x['e1t']} टैक्स बचता है।</li>
                        <li><b>बिना बीमे वाले सीनियर दंपति।</b> आप 65 साल के हैं, कोई हेल्थ इंश्योरेंस नहीं, और इलाज पर ₹60,000 ख़र्च
                            हुए। {x['e2']} गिने जाएँगे, बाक़ी {x['e2o']} नहीं। 20% स्लैब पर करीब {x['e2t']} टैक्स बचता है।</li>
                        <li><b>सीमा से ज़्यादा प्रीमियम।</b> उम्र 60 से कम, परिवार का ₹32,000 प्रीमियम और ₹3,000 चेक-अप, और 60 से कम
                            उम्र के माता-पिता का ₹30,000: कटौती <b>{x['e3']}</b> पर रुक जाती है और {x['e3o']} पर कोई कटौती नहीं। 30% पर
                            करीब {x['e3t']} टैक्स बचता है।</li>
                    </ul>
                    <p class="small">धाराओं के नंबर इनकम-टैक्स एक्ट, 1961 के हैं; 1 अप्रैल 2026 से लागू इनकम-टैक्स एक्ट, 2025 में
                        इनके नंबर बदले हैं। रिटर्न भरने से पहले मौजूदा नियम इनकम टैक्स विभाग की वेबसाइट
                        <a href="https://www.incometax.gov.in/" rel="noopener" target="_blank">incometax.gov.in</a> पर ज़रूर देख लें।</p>
                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p>{related}</p>
''',
        'bn': f'''                    <h2>ধারা 80D-তে কী কী ধরা হয়</h2>
                    <p>ধারা 80D-তে নিজের, স্বামী/স্ত্রীর, নির্ভরশীল সন্তানের আর বাবা-মায়ের স্বাস্থ্য বিমার প্রিমিয়াম করযোগ্য আয় থেকে
                        বাদ দেওয়া যায়। প্রিভেন্টিভ হেলথ চেক-আপের খরচও ধরা হয়, আর যে প্রবীণ নাগরিকের কোনো স্বাস্থ্য বিমা নেই, তাঁর
                        চিকিৎসার খরচও দাবি করা যায়। এই ছাড় <b>শুধু পুরনো কর ব্যবস্থায়</b> মেলে।</p>
                    <h2>FY 2026-27-এ 80D-র সীমা</h2>
                    <p>সীমা দুটো, আলাদা আলাদা: একটা আপনার, স্বামী/স্ত্রী আর সন্তানদের জন্য, অন্যটা বাবা-মায়ের জন্য। কোনো দলে কারও
                        বয়স 60 বা তার বেশি হলে সেই দলের সীমা দ্বিগুণ হয়।</p>
{table}                    <h2>বাবা-মায়ের স্বাস্থ্য বিমা</h2>
                    <p>বাবা-মায়ের সীমা আপনার নিজের সীমার বাইরে, বাড়তি। বাবা-মা 60-এর কম হলে {inr(PAR)} পর্যন্ত, আর দুজনের কেউ 60
                        বা তার বেশি হলে {inr(PAR_SR)} পর্যন্ত। তাই 60-এর কম বয়সী করদাতার বাবা-মা প্রবীণ নাগরিক হলে মোট
                        {inr(SELF + PAR_SR)} পর্যন্ত দাবি করা যায়।</p>
                    <h2>স্বাস্থ্য বিমা নেই এমন প্রবীণ নাগরিক</h2>
                    <p>কোনো দলে 60+ সদস্যের স্বাস্থ্য বিমা না থাকলে, তাঁর চিকিৎসায় আপনার খরচ প্রিমিয়ামের বদলে দাবি করা যায়, সেই
                        দলের {inr(SELF_SR)} সীমার মধ্যে।</p>
                    <h2>প্রিভেন্টিভ হেলথ চেক-আপ</h2>
                    <p>পুরো পরিবার মিলিয়ে বছরে {inr(CHECKUP)} পর্যন্ত হেলথ চেক-আপ ধরা হয়। এটা ওপরের সীমার <b>মধ্যেই</b>, আলাদা
                        নয়: প্রিমিয়ামেই {inr(SELF)} পুরো হয়ে গেলে সেই দলে চেক-আপে আর কিছু বাড়ে না।</p>
                    <h2>প্রিমিয়াম নগদে দেবেন না</h2>
                    <p>নগদে দেওয়া প্রিমিয়ামে কোনো ছাড় মেলে না। UPI, কার্ড, নেট ব্যাংকিং বা চেকে দিন। হেলথ চেক-আপের টাকা নগদে
                        দিলেও চলে।</p>
                    <h2>কয়েক বছরের পলিসি</h2>
                    <p>এক বছরের বেশি মেয়াদের পলিসির প্রিমিয়াম একবারে দিলে ছাড় কভারের বছরগুলোতে সমান ভাগে হয়। 3 বছরের পলিসিতে
                        ₹54,000 একসঙ্গে দিলে প্রতি বছর {x['e4']} ধরা হবে; বাকি {x['e4l']} পরের দুই বছরে, প্রতি বছরের সীমার মধ্যে।</p>
                    <h2>পুরনো বনাম নতুন কর ব্যবস্থা</h2>
                    <p>নতুন কর ব্যবস্থায়, যেটা ডিফল্ট, 80D মেলে না। পুরনো ব্যবস্থায় রিটার্ন দাখিল করলে তবেই এই ছাড়ে কর কমে।
                        সিদ্ধান্তের আগে <a href="/bn/old-vs-new-tax-regime-calculator">পুরনো বনাম নতুন ব্যবস্থা ক্যালকুলেটর</a>-এ দুটো
                        মিলিয়ে দেখুন।</p>
                    <h2>উদাহরণ দিয়ে বুঝুন</h2>
                    <ul>
                        <li><b>তরুণ পরিবার, প্রবীণ বাবা-মা।</b> ধরুন নিজের, স্বামী/স্ত্রী আর সন্তানের জন্য ₹20,000 প্রিমিয়াম দেন আর ₹5,000-এর
                            হেলথ চেক-আপ করান; বাবা-মা 60-এর বেশি, তাঁদের প্রিমিয়াম ₹40,000। ছাড়: {x['e1s']} + {x['e1p']} =
                            <b>{x['e1']}</b>, বাবা-মায়ের সীমায় {x['e1u']} বাকি থাকে। 30% স্ল্যাবে প্রায় {x['e1t']} কর বাঁচে।</li>
                        <li><b>বিমা নেই এমন প্রবীণ দম্পতি।</b> আপনার বয়স 65, কোনো স্বাস্থ্য বিমা নেই, চিকিৎসায় খরচ ₹60,000।
                            {x['e2']} ধরা হবে, বাকি {x['e2o']} নয়। 20% স্ল্যাবে প্রায় {x['e2t']} কর বাঁচে।</li>
                        <li><b>সীমার বেশি প্রিমিয়াম।</b> বয়স 60-এর কম, পরিবারের ₹32,000 প্রিমিয়াম আর ₹3,000 চেক-আপ, আর 60-এর কম
                            বয়সী বাবা-মায়ের ₹30,000: ছাড় <b>{x['e3']}</b>-এ আটকে যায়, {x['e3o']}-এ কোনো ছাড় নেই। 30%-এ প্রায়
                            {x['e3t']} কর বাঁচে।</li>
                    </ul>
                    <p class="small">ধারার নম্বরগুলো আয়কর আইন, 1961-এর; 1 এপ্রিল 2026 থেকে চালু আয়কর আইন, 2025-এ নম্বর বদলেছে।
                        রিটার্ন দাখিলের আগে বর্তমান নিয়ম আয়কর বিভাগের ওয়েবসাইট
                        <a href="https://www.incometax.gov.in/" rel="noopener" target="_blank">incometax.gov.in</a>-এ মিলিয়ে নিন।</p>
                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p>{related}</p>
''',
    }[lang]
    faqs = {
        'en': [('What is the maximum deduction under Section 80D?',
                f'{inr(SELF)} for yourself, spouse and children ({inr(SELF_SR)} if you or your spouse is 60+), plus {inr(PAR)} for parents ({inr(PAR_SR)} if either is 60+). The most is {inr(SELF_SR + PAR_SR)} when both groups include a senior citizen.'),
               ('Can I claim 80D in the new tax regime?',
                'No. Section 80D is allowed only in the old tax regime. In the new regime the deduction is nil.'),
               ('Is the ₹5,000 health check-up over and above the limit?',
                f'No. Preventive health check-ups of up to {inr(CHECKUP)} for the whole family count within the {inr(SELF)} / {inr(SELF_SR)} limits, not on top of them.'),
               ('Can I pay the health insurance premium in cash?',
                'Premium paid in cash gives no deduction; pay by UPI, card, net banking or cheque. Only the health check-up may be paid in cash.'),
               ('How is a multi-year health insurance premium deducted?',
                'If you pay for more than one year upfront, the deduction is spread evenly over the years of cover, each year within that year’s limit.'),
               ('My parents are over 60 and have no health insurance. Can I claim anything?',
                f'Yes. The medical expenses you pay for them can be claimed within the parents’ limit of {inr(PAR_SR)}.'),
               ('I am below 60 and my parents are over 60. How much can I claim?',
                f'Up to {inr(SELF + PAR_SR)}: {inr(SELF)} for your own family and {inr(PAR_SR)} for your parents.')],
        'hi': [('धारा 80D में ज़्यादा से ज़्यादा कितनी कटौती मिलती है?',
                f'आप, पति/पत्नी और बच्चों के लिए {inr(SELF)} (आप या पति/पत्नी 60+ हों तो {inr(SELF_SR)}), और माता-पिता के लिए अलग से {inr(PAR)} (कोई एक 60+ हो तो {inr(PAR_SR)})। दोनों ग्रुप में सीनियर सिटीज़न हों तो कुल {inr(SELF_SR + PAR_SR)} तक।'),
               ('क्या नई कर व्यवस्था में 80D मिलता है?',
                'नहीं। धारा 80D की कटौती सिर्फ़ पुरानी कर व्यवस्था में है। नई व्यवस्था में यह शून्य है।'),
               ('क्या ₹5,000 का हेल्थ चेक-अप सीमा के ऊपर से मिलता है?',
                f'नहीं। पूरे परिवार के {inr(CHECKUP)} तक के प्रिवेंटिव हेल्थ चेक-अप {inr(SELF)} / {inr(SELF_SR)} की सीमा के अंदर ही गिने जाते हैं, ऊपर से नहीं।'),
               ('क्या हेल्थ इंश्योरेंस का प्रीमियम नकद में भर सकते हैं?',
                'नकद में भरे प्रीमियम पर कटौती नहीं मिलती; UPI, कार्ड, नेट बैंकिंग या चेक से भरें। सिर्फ़ हेल्थ चेक-अप का भुगतान नकद चल सकता है।'),
               ('कई साल के हेल्थ इंश्योरेंस प्रीमियम की कटौती कैसे मिलती है?',
                'एक से ज़्यादा साल का प्रीमियम एक साथ भरा हो तो कटौती कवर के सालों में बराबर बँटती है, हर साल उस साल की सीमा के अंदर।'),
               ('माता-पिता 60 से ऊपर हैं और उनका कोई हेल्थ इंश्योरेंस नहीं है। क्या कुछ क्लेम कर सकते हैं?',
                f'हाँ। उनके इलाज पर आपका किया ख़र्च माता-पिता की {inr(PAR_SR)} की सीमा के अंदर क्लेम हो सकता है।'),
               ('आपकी उम्र 60 से कम है और माता-पिता 60 से ऊपर हैं। कितना क्लेम कर सकते हैं?',
                f'{inr(SELF + PAR_SR)} तक: अपने परिवार के लिए {inr(SELF)} और माता-पिता के लिए {inr(PAR_SR)}।')],
        'bn': [('ধারা 80D-তে সর্বোচ্চ কত ছাড় মেলে?',
                f'নিজে, স্বামী/স্ত্রী আর সন্তানদের জন্য {inr(SELF)} (আপনি বা স্বামী/স্ত্রী 60+ হলে {inr(SELF_SR)}), আর বাবা-মায়ের জন্য আলাদা {inr(PAR)} (একজন 60+ হলে {inr(PAR_SR)})। দুই দলেই প্রবীণ নাগরিক থাকলে মোট {inr(SELF_SR + PAR_SR)} পর্যন্ত।'),
               ('নতুন কর ব্যবস্থায় কি 80D মেলে?',
                'না। ধারা 80D-র ছাড় শুধু পুরনো কর ব্যবস্থায়। নতুন ব্যবস্থায় এটা শূন্য।'),
               ('₹5,000-এর হেলথ চেক-আপ কি সীমার বাইরে বাড়তি পাওয়া যায়?',
                f'না। পুরো পরিবারের {inr(CHECKUP)} পর্যন্ত প্রিভেন্টিভ হেলথ চেক-আপ {inr(SELF)} / {inr(SELF_SR)} সীমার মধ্যেই ধরা হয়, বাড়তি নয়।'),
               ('স্বাস্থ্য বিমার প্রিমিয়াম কি নগদে দেওয়া যায়?',
                'নগদে দেওয়া প্রিমিয়ামে ছাড় মেলে না; UPI, কার্ড, নেট ব্যাংকিং বা চেকে দিন। শুধু হেলথ চেক-আপের টাকা নগদে দেওয়া চলে।'),
               ('কয়েক বছরের স্বাস্থ্য বিমার প্রিমিয়ামে ছাড় কীভাবে হয়?',
                'এক বছরের বেশি মেয়াদের প্রিমিয়াম একসঙ্গে দিলে ছাড় কভারের বছরগুলোতে সমান ভাগে হয়, প্রতি বছর সেই বছরের সীমার মধ্যে।'),
               ('বাবা-মায়ের বয়স 60-এর বেশি, কোনো স্বাস্থ্য বিমা নেই। কিছু দাবি করা যায়?',
                f'হ্যাঁ। তাঁদের চিকিৎসায় আপনার খরচ বাবা-মায়ের {inr(PAR_SR)} সীমার মধ্যে দাবি করা যায়।'),
               ('নিজের বয়স 60-এর কম, বাবা-মা 60-এর বেশি। কত দাবি করা যায়?',
                f'{inr(SELF + PAR_SR)} পর্যন্ত: নিজের পরিবারের জন্য {inr(SELF)} আর বাবা-মায়ের জন্য {inr(PAR_SR)}।')],
    }[lang]
    return dict(lang=lang, alternates=ALL, published=PUBLISHED, slug=SLUG,
                image=f'https://nivesguru.in/res/og/{lang}/{SLUG}.jpg',
                title=L(lang, 'Section 80D Calculator FY 2026-27: Health Insurance Tax Deduction | Nivesguru',
                        'धारा 80D कैलकुलेटर FY 2026-27: हेल्थ इंश्योरेंस पर टैक्स छूट | Nivesguru',
                        'ধারা 80D ক্যালকুলেটর FY 2026-27: স্বাস্থ্য বিমায় করছাড় | Nivesguru'),
                description=L(lang, 'Work out your Section 80D deduction for FY 2026-27: health insurance for self, family and parents, the ₹5,000 check-up, senior citizen limits and the tax saved in the old regime.',
                              'FY 2026-27 के लिए अपनी धारा 80D कटौती निकालें: अपने, परिवार और माता-पिता का हेल्थ इंश्योरेंस, ₹5,000 का चेक-अप, सीनियर सिटीज़न की सीमा और पुरानी व्यवस्था में बचने वाला टैक्स।',
                              'FY 2026-27-এর জন্য আপনার ধারা 80D ছাড় হিসাব করুন: নিজের, পরিবারের আর বাবা-মায়ের স্বাস্থ্য বিমা, ₹5,000-এর চেক-আপ, প্রবীণ নাগরিকের সীমা আর পুরনো ব্যবস্থায় কত কর বাঁচে।'),
                app_name=L(lang, 'Section 80D Health Insurance Calculator', 'धारा 80D हेल्थ इंश्योरेंस कैलकुलेटर', 'ধারা 80D স্বাস্থ্য বিমা ক্যালকুলেটর'),
                h1=L(lang, 'Section 80D Calculator: Health Insurance Deduction', 'धारा 80D कैलकुलेटर: हेल्थ इंश्योरेंस पर कटौती', 'ধারা 80D ক্যালকুলেটর: স্বাস্থ্য বিমায় ছাড়'),
                crumb=L(lang, 'Section 80D', 'धारा 80D', 'ধারা 80D'),
                tagline=L(lang, f'{inr(SELF)} / {inr(SELF_SR)} for your family · {inr(PAR)} / {inr(PAR_SR)} for parents · old regime only',
                          f'परिवार के लिए {inr(SELF)} / {inr(SELF_SR)} · माता-पिता के लिए {inr(PAR)} / {inr(PAR_SR)} · सिर्फ़ पुरानी व्यवस्था',
                          f'পরিবারের জন্য {inr(SELF)} / {inr(SELF_SR)} · বাবা-মায়ের জন্য {inr(PAR)} / {inr(PAR_SR)} · শুধু পুরনো ব্যবস্থা'),
                basis=L(lang, f'Income-tax rules for FY {R0["fy"]} (old regime)', f'FY {R0["fy"]} के इनकम-टैक्स नियम (पुरानी व्यवस्था)', f'FY {R0["fy"]}-এর আয়কর নিয়ম (পুরনো ব্যবস্থা)'),
                form=form, result=result, script=script, content=content, faqs=faqs)


if __name__ == '__main__':
    for lang in sys.argv[1:] or ALL:
        p = build(lang); page(p); print('built', lang, p['slug'])
