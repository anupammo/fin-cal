"""Shared figures, helpers and calculator fixes for the Hindi and Bengali SIP, step-up SIP, lumpsum, SWP and CAGR pages
(p_invest_hi.py, p_invest_bn.py), built to the level of the English pages that invest_deep.py upgraded.

Every table figure comes from the same method as the page's own calculator script (see invest_deep.py for the
English copies, reused here):
  SIP      instalment at the start of each month, monthly rate = yearly return / 12          (regional2 'sip', step-up 0)
  Step-up  same as SIP; the instalment rises by the step-up % after every 12 instalments     (regional3 'stepup')
  Lumpsum  compounded once a year: P x (1 + r)^years                                         (regional2 'lumpsum')
  SWP      monthly rate = (1 + r)^(1/12) - 1, withdrawal at the end of each month            (regional2 'swp', fixed below)
  CAGR     (final / initial)^(1 / years) - 1                                                  (regional3 'cagr')
Returns are assumptions, not market facts, and every table says so.

Calculator fixes (applied to the widget HTML/JS from regional2/regional3 here, so those shared files are untouched):
  * the return help texts quoted "typical" fund returns; they now say the return is an assumption to vary;
  * the hi/bn SWP used yearly return / 12 as the monthly rate, while the English SWP calculator (and its tables) use
    (1 + r)^(1/12) - 1; the hi/bn page now uses the English rate and also shows the English result: the monthly
    withdrawal that uses up the money in exactly the years chosen.

Build:  cd tools/page-generator && NG_DATE=2026-12-31 python3 build_pages.py p_invest_hi p_invest_bn
then ./build_taxseason.sh twice and node scripts/migrate-page.mjs on the 10 pages (see README.md).
"""
import json, os

_cwd = os.getcwd()
import invest_deep as D          # its import moves to the repo root; come back
os.chdir(_cwd)
from rmake import REG, name
from invest_deep import sip, stepup, lump, swp_rate, swp_payout, cagr, inr, pct, xirr   # noqa: F401  (re-exported)

# datePublished of the pages being replaced (kept unchanged)
PUBLISHED = {
    'sip': '2023-10-04T10:00:00+05:30', 'lumpsum': '2023-11-26T10:00:00+05:30', 'swp': '2023-11-26T10:00:00+05:30',
    'stepup': '2026-12-12T10:00:00+05:30', 'cagr': '2026-12-12T10:00:00+05:30',
}

UNITS = {'hi': ('लाख', 'करोड़', 'साल', 'महीने'), 'bn': ('লাখ', 'কোটি', 'বছর', 'মাস')}


def short(n, lang):
    lk, cr = UNITS[lang][:2]
    if n >= 1e7:
        return f'₹{n / 1e7:.2f} {cr}'
    if n >= 1e5:
        return f'₹{n / 1e5:.2f} {lk}'
    return inr(n)


def lakh(n, lang):
    return inr(n) if n < 1e5 else f'₹{n / 1e5:g} {UNITS[lang][0]}'


def yrs_mo(m, lang):
    y, mo = divmod(m, 12)
    u = UNITS[lang]
    return f'{y} {u[2]}' + (f' {mo} {u[3]}' if mo else '')


def table(head, rows, hide=(), cls='table table-bordered'):
    """Like regional.table (numbers right-aligned), but any columns in `hide` are hidden on phones."""
    def c(i):
        k = ('text-end' if i else '') + (' d-none d-sm-table-cell' if i in hide else '')
        return f' class="{k.strip()}"' if k.strip() else ''
    th = ''.join(f'<th{c(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{c(i)}>{x}</td>' for i, x in enumerate(r)) + '</tr>' for r in rows)
    return f'''                    <div class="table-responsive"><table class="{cls}">
                        <thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
'''


def small(t):
    return f'                    <p class="small text-muted">{t}</p>\n'


# ---------------------------------------------------------------- links
SLUG = {
    'sip': 'systematic-investment-plan-sip-return-calculator', 'stepup': 'step-up-sip-calculator',
    'lumpsum': 'lumpsum-calculator-online', 'swp': 'swp-calculator-online', 'cagr': 'cagr-calculator',
    'goal': 'goal-sip-calculator', 'hub': 'sip-mutual-fund-calculators', 'cg': 'capital-gain-tax-calculator',
    'inflation': 'inflation-calculator-india', 'fd': 'fixed-deposit-fd-calculator', 'rd': 'rd-calculator',
    'retirement': 'retirement-calculator', 'ci': 'compound-interest-calculator',
    'mis': 'post-office-monthly-income-scheme-mis-calculator', 'scss': 'senior-citizens-savings-scheme-scss-calculator',
}
FAMILY = ('sip', 'stepup', 'lumpsum', 'swp', 'cagr', 'goal', 'hub')
NAMES = {
    'hi': dict(goal='गोल SIP कैलकुलेटर', hub='सारे SIP और म्यूचुअल फ़ंड कैलकुलेटर'),
    'bn': dict(goal='গোল SIP ক্যালকুলেটর', hub='সব SIP আর মিউচুয়াল ফান্ড ক্যালকুলেটর'),
}


def nm(key, lang):
    return NAMES[lang].get(key) or name(key, lang)


def a(key, text, lang):
    return f'<a href="/{lang}/{SLUG.get(key) or REG[key][0]}">{text}</a>'


XIRR_EN = '/xirr-calculator'     # English page; hi/bn pages now link /hi/ and /bn/xirr-calculator


def related(me, lang, extra=()):
    """Chips: the other pages of this family, the goal SIP page, the SIP hub, then `extra` (rmake keys), then the Money Hub."""
    head = 'ये कैलकुलेटर भी काम आएँगे' if lang == 'hi' else 'এই ক্যালকুলেটরগুলোও কাজে লাগবে'
    hub = 'फ़ैमिली मनी हब' if lang == 'hi' else 'ফ্যামিলি মানি হাব'
    keys = [k for k in FAMILY if k != me] + list(extra)
    chips = ''.join(f'<a class="ng-chip" href="/{lang}/{SLUG.get(k) or REG[k][0]}">{nm(k, lang)}</a>' for k in keys)
    return f'''                    <h2>{head}</h2>
                    <div class="d-flex flex-wrap gap-2">{chips}<a class="ng-chip" href="/money-hub">{hub}</a></div>
'''


# ---------------------------------------------------------------- figures (same inputs as the English pages)
SIP_AMTS, SIP_YRS, SIP_R = D.SIP_AMTS, D.SIP_YRS, D.SIP_R          # (2000, 5000, 10000, 25000), (10, 15, 20), 12
SVL_SIP, SVL_LUMP = D.SVL_SIP, D.SVL_LUMP                           # ₹5,000 x 120 vs ₹6 lakh, 10 years, 12%
ST_P, ST_R, ST_Y = D.ST_P, D.ST_R, D.ST_Y                           # 5000, 12, 20
ST = D.st                                                           # {step %: (value, invested, last SIP)}
FLAT_MATCH = round(D.flat_match, -1)
L_AMTS, L_RATES, L_YRS = D.L_AMTS, D.L_RATES, D.L_YRS
C_CASES = D.c_cases
X12, X5 = D.X12, D.X5                                               # XIRR of the 12-month SIP / the 5-year lumpsum
SW_C, SW_R = D.C, D.SR                                              # ₹20 lakh, 8%
SW_EARN = SW_C * swp_rate(SW_R)                                     # what ₹20 lakh earns in a month at 8%
SW_WD = (10000, 15000, 20000, 25000)
SW_YRS = (10, 15, 20, 25)


def swp_calc(c, w, r, n):
    """Python copy of the (fixed) hi/bn SWP script: grow, then withdraw min(w, balance) at the end of each month.
    Returns (balance after n years, total withdrawn, month the money ran out or 0)."""
    i, v, tw, gone = swp_rate(r), float(c), 0.0, 0
    for y in range(1, n + 1):
        for m in range(1, 13):
            v *= 1 + i
            take = min(w, v); v -= take; tw += take
            if v <= 0 and not gone:
                gone = (y - 1) * 12 + m
    return v, tw, gone


SW = {w: dict(end20=swp_calc(SW_C, w, SW_R, 20)[0], tw20=swp_calc(SW_C, w, SW_R, 20)[1], gone=swp_calc(SW_C, w, SW_R, 40)[2])
      for w in SW_WD}
assert SW[10000]['gone'] == 0 and all(SW[w]['gone'] for w in SW_WD[1:])


# ---------------------------------------------------------------- calculator fixes
def _sub(s, old, new):
    assert old in s, old[:80]
    return s.replace(old, new)


HELP = {
    ('sip', 'hi'): ('इक्विटी फ़ंड का लंबा औसत 10–12% मानकर चलें; गारंटी नहीं होती।',
                    'यह आपका अनुमान है, गारंटी नहीं। 8%, 10% और 12% जैसे कुछ अनुमान डालकर देखें और कम वाले से योजना बनाएँ।'),
    ('sip', 'bn'): ('ইকুইটি ফান্ডে লম্বা সময়ে 10–12% ধরে হিসেব করুন; এটা গ্যারান্টি নয়।',
                    'এটা আপনার আন্দাজ, গ্যারান্টি নয়। 8%, 10%, 12% — কয়েকটা হার বসিয়ে দেখুন, আর কম হারটা ধরে পরিকল্পনা করুন।'),
    ('lumpsum', 'hi'): ('डेट फ़ंड 6–7%, बैलेंस्ड 9–10%, इक्विटी 11–12% — ये लंबे समय के मोटे अनुमान हैं।',
                        'यह आपका अनुमान है, गारंटी नहीं। 8%, 10% और 12% जैसे कुछ अनुमान डालकर देखें और कम वाले से योजना बनाएँ।'),
    ('lumpsum', 'bn'): ('ডেট ফান্ড 6–7%, ব্যালান্সড 9–10%, ইকুইটি 11–12% — লম্বা সময়ের মোটামুটি আন্দাজ।',
                        'এটা আপনার আন্দাজ, গ্যারান্টি নয়। 8%, 10%, 12% — কয়েকটা হার বসিয়ে দেখুন, আর কম হারটা ধরে পরিকল্পনা করুন।'),
    ('swp', 'hi'): ('SWP के लिए ज़्यादातर लोग हाइब्रिड या डेट फ़ंड चुनते हैं — 7–9% मानना ठीक रहता है।',
                    'यह आपका अनुमान है, गारंटी नहीं। कम दर डालकर भी देखें कि पैसा कितने साल चलता है।'),
    ('swp', 'bn'): ('SWP-র জন্য বেশিরভাগ লোক হাইব্রিড বা ডেট ফান্ড বাছেন — 7–9% ধরা ঠিক।',
                    'এটা আপনার আন্দাজ, গ্যারান্টি নয়। কম হার বসিয়েও দেখুন টাকা কত বছর চলে।'),
}
PAY = {'hi': '{n} साल में पूरा पैसा ख़त्म करने वाली मासिक निकासी: {p}',
       'bn': '{n} বছরে পুরো টাকা শেষ করার মতো মাসিক তোলা: {p}'}


def fix_calc(d, key):
    """Apply the calculator fixes to a page dict from rmake.make()."""
    lang = d['lang']
    if (key, lang) in HELP:
        d['form'] = _sub(d['form'], *HELP[key, lang])
    if key == 'swp':
        d['result'] = _sub(d['result'], '<p class="small mb-2" id="note"></p>',
                           '<p class="small mb-2" id="note"></p>\n                                <p class="small mb-2" id="pay"></p>')
        d['script'] = _sub(d['script'], "i = NG.val('ret') / 1200,", "i = Math.pow(1 + NG.val('ret') / 100, 1 / 12) - 1,")
        d['script'] = _sub(d['script'], '            rows(out);\n        }',
                           "            NG.setText('pay', i > 0 && n > 0 ? T.pay.replace('{n}', n).replace('{p}', inr(NG.val('amt') * i / (1 - Math.pow(1 + i, -n * 12)))) : '');\n"
                           '            rows(out);\n        }')
        d['script'] = _sub(d['script'], '        var T = {', '        var T = {"pay": ' + json.dumps(PAY[lang], ensure_ascii=False) + ', ')
    return d
