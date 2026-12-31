"""Figures and fixed calculators for the Hindi and Bengali PPF, SSY, NSC, NPS, PMJJBY and PMSBY pages.

Pages: p_ppf_hi/bn.py, p_ssy_hi/bn.py (build.py) and p_schemes_hi/bn.py (NSC, NPS, PMJJBY, PMSBY; build_pages.py).
The English pages were deepened by savings_deep.py; this module brings the hi/bn pages to the same level.

- Rates and the quarter come from each hi/bn page's own rate-check line ("मौजूदा ब्याज दर: <b>7.1% ..." /
  "বর্তমান সুদের হার: <b>বছরে 7.1% ...", written by tools/add-rate-check.py), and are checked against the
  English page's line, so a quarterly rate change moves every table, FAQ and calculator default.
- The maths below is the same as the hi/bn calculator scripts (regional.py / regional2.py), so the tables
  match what the calculator shows. NPS here contributes monthly and compounds monthly (the hi/bn calculator
  takes a monthly amount); the English NPS calculator uses a yearly amount, so its figures differ a little.
- calc_*() wrap the shared calculator widgets and fix them for these pages (without editing the shared
  modules): live rate defaults, the ₹1.5 lakh cap on PPF/SSY, NPS when the exit age is not above today's age,
  PMJJBY/PMSBY totals that use the age, and wording that promised typical returns.
"""
import json, math, os, re
from base import REPO, HI_MONTHS, BN_MONTHS
import regional, regional2

_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
DIGITS = re.compile('[\u0966-\u096F\u09E6-\u09EF]')


def _read(path):
    return open(os.path.join(REPO, path), encoding='utf-8').read()


def _line(lang, slug):
    s = _read(f'{lang}/{slug}.html')
    if lang == 'hi':
        m = re.search(r'मौजूदा ब्याज दर: <b>([^<]*)</b> \(([^()]+) तिमाही\)', s)
    else:
        m = re.search(r'বর্তমান সুদের হার: <b>([^<]*)</b> \(([^()]+) ত্রৈমাসিক\)', s)
    if m:
        return m.group(1), m.group(2)
    # Freshly generated page (tools/add-rate-check.py adds the line later in the pipeline): use the English line,
    # with the quarter's month names in the page's language.
    en = re.search(r'Current rate: <b>([^<]*)</b> for ([A-Z][a-z]+)–([A-Z][a-z]+) (\d{4})', _read(slug + '.html'))
    assert en, (lang, slug, 'rate-check line missing')
    names = HI_MONTHS if lang == 'hi' else BN_MONTHS
    q = f'{names[_EN.index(en.group(2))]}–{names[_EN.index(en.group(3))]} {en.group(4)}'
    text = en.group(1).replace(' years)', ' साल)' if lang == 'hi' else ' বছর)')
    return text, q


def rate(lang, slug, term=None):
    """Rate from the hi/bn page's own rate-check line (term: '5 साल' / '5 বছর' style for TD). Checked against English."""
    text, _ = _line(lang, slug)
    if term:
        v = float(re.search(r'([\d.]+)% \(' + str(term) + ' (?:साल|বছর)\\)', text).group(1))
        en = float(re.search(r'([\d.]+)% \(' + str(term) + ' years\\)', _read(slug + '.html')).group(1))
    else:
        v = float(re.search(r'([\d.]+)%', text).group(1))
        en = float(re.search(r'Current rate: <b>([\d.]+)%', _read(slug + '.html')).group(1))
    assert v == en, (lang, slug, v, en, 'hi/bn rate line differs from English')
    return v


def quarter(lang, slug='ppf-calculator'):
    return _line(lang, slug)[1]


def jsround(x):
    return math.floor(x + 0.5)


def inr(n):
    n = jsround(n); s = str(abs(n))
    if len(s) > 3:
        s = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', s[:-3]) + ',' + s[-3:]
    return ('-' if n < 0 else '') + '₹' + s


def lakh(n, lang):
    """₹40.68 लाख / ₹1.14 करोड़ (two decimals, trailing zeros dropped)."""
    if n >= 1e7:
        return f'₹{round(n / 1e7, 2):g} ' + ('करोड़' if lang == 'hi' else 'কোটি')
    return f'₹{round(n / 1e5, 2):g} ' + ('लाख' if lang == 'hi' else 'লাখ')


def pct(x):
    return f'{x:g}%'


# ---------------------------------------------------------------- the hi/bn calculators' maths
def ppf(p, r, n):
    """Deposit p at the start of every year, r% compounded yearly, n years (regional.py 'ppf')."""
    b = 0.0
    for _ in range(n):
        b = (b + p) * (1 + r / 100)
    return b


def ppf_years(p, r, n):
    rows, b = [], 0.0
    for y in range(1, n + 1):
        start = b + p
        b = start * (1 + r / 100)
        rows.append((y, p * y, start * r / 100, b))
    return rows


def ssy_years(p, r):
    """Balance at the end of each year 1..21: deposits in years 1-15 only (regional.py 'ssy')."""
    out, b = {}, 0.0
    for y in range(1, 22):
        if y <= 15:
            b += p
        b *= 1 + r / 100
        out[y] = b
    return out


def ssy(p, r):
    return ssy_years(p, r)[21]


def nsc_years(p, r):
    """(year, interest that year, value at year end) for 5 years (regional2.py 'nsc')."""
    v, out = p, []
    for y in range(1, 6):
        it = v * r / 100
        v += it
        out.append((y, it, v))
    return out


def nsc(p, r):
    return nsc_years(p, r)[-1][2]


def nps(monthly, ret, years):
    """Monthly contribution at the start of each month, ret% a year compounded monthly (regional2.py 'nps')."""
    v, i = 0.0, ret / 1200
    for _ in range(int(years) * 12):
        v = (v + monthly) * (1 + i)
    return v


def nps_split(c, ann, ar):
    """(lump sum, annuity part, pension a month) for annuity share ann% at annuity rate ar%."""
    a = c * ann / 100
    return c - a, a, a * ar / 1200


JJ_PREM, JJ_TO, SB_PREM, SB_TO = 436, 55, 20, 70
PRORATA = (436, 342, 228, 114)


def jj_total(age, first=JJ_PREM):
    """Premium if you join at `age` and renew every year until 55 (same as the fixed calculator)."""
    yrs = max(JJ_TO - age, 1)
    return yrs, first + JJ_PREM * (yrs - 1)


def sb_total(age):
    yrs = max(SB_TO - age, 1)
    return yrs, SB_PREM * yrs


# ---------------------------------------------------------------- calculator fixes
def _default(form, fid, v):
    """Set the starting value of a field (number box and its slider)."""
    form, n1 = re.subn(rf'(id="{fid}" data-sync="{fid}R"\s+min="0" step="any" value=")[^"]*"', rf'\g<1>{v:g}"', form)
    form, n2 = re.subn(rf'(id="{fid}R" data-sync="{fid}" min="[^"]*" max="[^"]*" step="[^"]*" value=")[^"]*"', rf'\g<1>{v:g}"', form)
    assert n1 == 1 and n2 == 1, fid
    return form


def _sub(s, old, new):
    assert old in s, old[:80]
    return s.replace(old, new)


def _extra(script, T):
    """Add labels the fixed scripts need, right after the shared `var T = {...};` line."""
    head = 'var T = '
    i = script.index(head)
    j = script.index(';\n', i) + 1
    return script[:j] + '\n        var TX = ' + json.dumps(T, ensure_ascii=False) + ';' + script[j:]


CAP = {'hi': '₹1.5 लाख से ज़्यादा जमा पर ब्याज नहीं मिलता, इसलिए हिसाब ₹1,50,000 पर किया है।',
       'bn': '₹1.5 লাখের বেশি জমায় সুদ মেলে না, তাই হিসেব ₹1,50,000 ধরে করা হয়েছে।'}
CAP_P = '\n                                <p class="small text-danger mb-2" id="cap"></p>'


def calc_ppf(lang, picks, r, q):
    form, result, script = regional.build('ppf', lang, picks)
    old = regional.S[lang]['ppf_help']
    new = (f'एक साल में कम से कम ₹500 और ज़्यादा से ज़्यादा ₹1.5 लाख। {q} की दर {pct(r)} है।' if lang == 'hi'
           else f'বছরে কমপক্ষে ₹500, সর্বোচ্চ ₹1.5 লাখ। {q}-এর হার {pct(r)}।')
    form = _default(_sub(form, old, new), 'rate', r)
    result = _sub(result, '\n                                <div class="ng-bar', CAP_P + '\n                                <div class="ng-bar')
    script = _sub(script, "var p = NG.val('dep'),", "var p = Math.min(NG.val('dep'), 150000),")
    script = _sub(script, 'show(v, p * n, rows);', "NG.setText('cap', NG.val('dep') > 150000 ? TX.cap : '');\n            show(v, p * n, rows);")
    return form, result, _extra(script, {'cap': CAP[lang]})


def calc_ssy(lang, picks, r):
    form, result, script = regional.build('ssy', lang, picks)
    form = _default(form, 'rate', r)
    result = _sub(result, '\n                                <div class="ng-bar', CAP_P + '\n                                <div class="ng-bar')
    script = _sub(script, "var p = NG.val('dep'),", "var p = Math.min(NG.val('dep'), 150000),")
    script = _sub(script, 'show(v, p * 15, rows);', "NG.setText('cap', NG.val('dep') > 150000 ? TX.cap : '');\n            show(v, p * 15, rows);")
    return form, result, _extra(script, {'cap': CAP[lang]})


def calc_nsc(lang, picks, r, q):
    form, result, script = regional2.build('nsc', lang, picks)
    old = ('अक्टूबर–दिसंबर 2026 की दर 7.7%; ख़रीदते समय की दर पूरे 5 साल लागू रहती है।' if lang == 'hi'
           else 'অক্টোবর–ডিসেম্বর 2026-এর হার 7.7%; কেনার সময়ের হারই পুরো 5 বছর চলে।')
    new = (f'{q} की दर {pct(r)}; ख़रीदते समय की दर पूरे 5 साल लागू रहती है।' if lang == 'hi'
           else f'{q}-এর হার {pct(r)}; কেনার সময়ের হারই পুরো 5 বছর চলে।')
    form = _default(_sub(form, old, new), 'rate', r)
    result = _sub(result, '\n                                <div class="table-responsive"',
                  '\n                                <p class="small mb-2" id="c80"></p>\n                                <div class="table-responsive"')
    script = _sub(script, 'bar(P, v - P); rows(out);',
                  "bar(P, v - P); rows(out);\n            NG.setText('c80', TX.c80.replace('{v}', inr(P * Math.pow(1 + r, 4) - P)));")
    T = {'c80': 'पुरानी टैक्स व्यवस्था में साल 1–4 का ब्याज, जिसे 80C में जोड़ सकते हैं: {v}' if lang == 'hi'
         else 'পুরনো কর ব্যবস্থায় 1–4 বছরের সুদ, যা 80C-তে যোগ করা যায়: {v}'}
    return form, result, _extra(script, T)


def calc_nps(lang, picks):
    form, result, script = regional2.build('nps', lang, picks)
    if lang == 'hi':
        form = _sub(form, 'इक्विटी-डेट मिलाकर NPS का लंबा औसत 9–11% रहा है।', 'NPS का रिटर्न तय नहीं है, बाज़ार के साथ ऊपर-नीचे होता है। यह सिर्फ़ अनुमान है — अलग-अलग दर डालकर देखें।')
        script = _sub(script, 'एक साथ मिलने वाली रकम का 60% तक टैक्स-फ़्री है;', 'कुल फ़ंड का 60% तक हिस्सा, जो एक साथ निकाला जाए, टैक्स-फ़्री है;')
        T = {'late': 'पैसा निकालने की उम्र आपकी आज की उम्र से ज़्यादा रखें।'}
    else:
        form = _sub(form, 'ইকুইটি আর ডেট মিলিয়ে NPS-এর লম্বা সময়ের গড় 9–11%।', 'NPS-এর রিটার্ন নির্দিষ্ট নয়, বাজারের সঙ্গে ওঠানামা করে। এটা শুধু আন্দাজ — আলাদা আলাদা হার বসিয়ে দেখুন।')
        script = _sub(script, 'একসঙ্গে পাওয়া টাকার 60% পর্যন্ত করমুক্ত;', 'মোট তহবিলের 60% পর্যন্ত অংশ, যা একসঙ্গে তোলা হয়, করমুক্ত;')
        T = {'late': 'টাকা তোলার বয়স আপনার এখনকার বয়সের চেয়ে বেশি রাখুন।'}
    script = _sub(script, "        function calc() {\n            var p = NG.val('amt'),",
                  "        function calc() {\n            if (NG.val('ret_age') <= NG.val('age')) {\n"
                  "                ['corp', 'lump', 'pen', 'inv'].forEach(function (k) { NG.setText(k, '—'); }); bar(0, 0); NG.setText('note', TX.late); return;\n"
                  "            }\n            var p = NG.val('amt'),")
    return form, result, _extra(script, T)


def _kpi(i, label):
    return f'\n                                <div class="ng-kpi mb-3"><small>{label}</small><b id="{i}">–</b></div>'


def calc_pmjjby(lang):
    form, result, script = regional2.build('pmjjby', lang)
    if lang == 'hi':
        script = _sub(script, 'ऑटो-डेबिट 25 मई से 31 मई के बीच होता है।', 'प्रीमियम हर साल 31 मई तक बचत खाते से अपने-आप कटता है।')
        lab, T = '55 की उम्र तक हर साल रिन्यू करें तो कुल प्रीमियम', {'yrs': 'लगभग {n} साल का कवर (55 की उम्र तक)।'}
    else:
        script = _sub(script, 'অটো-ডেবিট হয় 25 থেকে 31 মে-র মধ্যে।', 'প্রিমিয়াম প্রতি বছর 31 মে-র মধ্যে সেভিংস অ্যাকাউন্ট থেকে নিজে থেকেই কাটে।')
        lab, T = '55 বছর পর্যন্ত প্রতি বছর রিনিউ করলে মোট প্রিমিয়াম', {'yrs': 'প্রায় {n} বছরের কভার (55 বছর বয়স পর্যন্ত)।'}
    result = _sub(result, '\n                                <p class="small mb-2" id="note"></p>',
                  _kpi('tot', lab) + '\n                                <p class="small mb-2" id="yrs"></p>\n                                <p class="small mb-2" id="note"></p>')
    script = _sub(script, "NG.setText('note', ok ? T.ok : T.no);",
                  "var yrs = Math.max(55 - Math.round(a), 1);\n"
                  "            NG.setText('tot', ok ? inr((p + 436 * (yrs - 1)) * n) : '—'); NG.setText('yrs', ok ? TX.yrs.replace('{n}', yrs) : '');\n"
                  "            NG.setText('note', ok ? T.ok : T.no);")
    return form, result, _extra(script, T)


def calc_pmsby(lang):
    form, result, script = regional2.build('pmsby', lang)
    if lang == 'hi':
        lab = '70 की उम्र तक हर साल रिन्यू करें तो PMSBY का कुल प्रीमियम'
        T = {'yrs': 'लगभग {n} साल का कवर (70 की उम्र तक)।', 'both_no': 'PMJJBY में 50 की उम्र के बाद नहीं जुड़ सकते, इसलिए ऊपर सिर्फ़ PMSBY जोड़ा गया है।'}
    else:
        lab = '70 বছর পর্যন্ত প্রতি বছর রিনিউ করলে PMSBY-র মোট প্রিমিয়াম'
        T = {'yrs': 'প্রায় {n} বছরের কভার (70 বছর বয়স পর্যন্ত)।', 'both_no': 'PMJJBY-তে 50 বছরের পরে যোগ দেওয়া যায় না, তাই ওপরে শুধু PMSBY ধরা হয়েছে।'}
    result = _sub(result, '\n                                <p class="small mb-2" id="note"></p>',
                  _kpi('tot', lab) + '\n                                <p class="small mb-2" id="yrs"></p>\n                                <p class="small mb-2" id="note"></p>')
    script = _sub(script, "NG.setText('note', ok ? (both ? T.both : T.ok) : T.no);",
                  "var yrs = Math.max(70 - Math.round(a), 1), want = document.getElementById('both').checked;\n"
                  "            NG.setText('tot', ok ? inr(20 * yrs * n) : '—'); NG.setText('yrs', ok ? TX.yrs.replace('{n}', yrs) : '');\n"
                  "            NG.setText('note', ok ? (both ? T.both : (want ? TX.both_no : T.ok)) : T.no);")
    return form, result, _extra(script, T)


def check_digits(*texts):
    for t in texts:
        assert not DIGITS.findall(json.dumps(t, ensure_ascii=False)), 'Devanagari/Bengali digits found'


def ttable(head, rows, hide=None):
    """Like regional.table, for tables of words: nothing right-aligned (optionally hide one column on phones)."""
    def cls(i):
        return ' class="d-none d-sm-table-cell"' if i == hide else ''
    th = ''.join(f'<th{cls(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{cls(i)}>{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'''                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
'''


def kvp_months(lang):
    return int(re.search(r'(\d+) (?:महीने|মাসে|months)', _line(lang, 'kvp-calculator')[0]).group(1))
