"""Deeper Hindi SBI FD / RD / savings and PNB RD pages (used by rc_bank.py for those four pages only).

Like sbi_deep.py for the English pages: no "current SBI/PNB rate" is printed, because the banks change rates often.
The visitor reads the bank's own rate card, and the tables show results across a range of rates. Rules are
long-standing ones, phrased so the reader checks the bank for exact figures. Digits stay Western (0-9).
"""
import os, re
from base import REPO
from rtext import h, p, ul

RATES = (6.0, 6.25, 6.5, 6.75, 7.0, 7.25)
YRS = (1, 2, 3, 5, 10)
HIDE_YRS = (2, 10)          # phones show 4 columns: rate, 1, 3, 5 years
I = '                    '
LINK = {
    'sbi': '<a href="https://sbi.co.in/web/interest-rates/deposit-rates" rel="noopener" target="_blank">sbi.co.in → Interest Rates → Deposit Rates</a>',
    'pnb': '<a href="https://www.pnbindia.in/" rel="noopener" target="_blank">pnbindia.in</a> (Interest Rates वाला पेज)',
}


def _td5():
    s = open(os.path.join(REPO, 'post-office-time-deposit-td-calculator.html'), encoding='utf-8').read()
    return float(re.search(r'([\d.]+)% \(5 years\)', s).group(1))


def inr(x):
    s = str(int(round(x)))
    if len(s) <= 3:
        return '₹' + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return '₹' + ','.join(parts + [tail])


def fd(P, r, y): return P * (1 + r / 400) ** (4 * y)
def rd(m, r, y): return sum(m * (1 + r / 400) ** (4 * (12 * y - k + 1) / 12) for k in range(1, 12 * y + 1))


def wtable(cap, head, rows, hide=()):
    """Bordered table; columns whose index is in `hide` are hidden on phones (max 4 visible at 390px)."""
    cl = lambda i: ' class="text-end{}"'.format(' d-none d-sm-table-cell' if i in hide else '') if i else ''
    th = ''.join(f'<th scope="col"{cl(i)}>{x}</th>' for i, x in enumerate(head))
    tr = ''.join('<tr>' + ''.join((f'<th scope="row" class="text-nowrap">{c}</th>' if i == 0 else f'<td{cl(i)}>{c}</td>')
                                  for i, c in enumerate(r)) + '</tr>' for r in rows)
    return (f'{I}<p class="small text-muted mb-1">{cap}</p>\n'
            f'{I}<div class="table-responsive"><table class="table table-bordered table-sm">\n'
            f'{I}    <thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>\n')


def small(t): return f'{I}<p class="small text-muted">{t}</p>\n'


YH = ['दर (सालाना)'] + [f'{y} साल' for y in YRS]
YHIDE = tuple(i + 1 for i, y in enumerate(YRS) if y in HIDE_YRS)
PHONE = 'मोबाइल पर 2 और 10 साल के कॉलम छिपे हैं; बड़ी स्क्रीन पर पूरी टेबल दिखती है।'
DICGC = '<b>पैसा कितना सुरक्षित:</b> DICGC बीमा हर बैंक में एक व्यक्ति की कुल जमा (बचत + FD + RD मिलाकर) ₹5 लाख तक कवर करता है।'
TDS = ('<b>टैक्स और TDS:</b> ब्याज आपकी आमदनी में जुड़ता है और स्लैब के हिसाब से टैक्स लगता है। एक बैंक में साल भर का ब्याज (FD + RD मिलाकर) '
       '₹50,000 से ज़्यादा हो (60+ के लिए ₹1 लाख) तो बैंक TDS काटता है। आमदनी टैक्स सीमा से कम है तो फ़ॉर्म 15G (60 से कम) या 15H (60+) जमा करें।')


def help_text(b, kind):
    n = b.upper()
    what = {'fd': 'FD दर', 'rd': 'RD दर', 'sb': 'बचत खाते की दर'}[kind]
    tail = ' 6.5% सिर्फ़ शुरुआती अंदाज़ा है।' if kind != 'sb' else ' बड़े सरकारी बैंक आम तौर पर 2.5–3% देते हैं।'
    sr = ' वरिष्ठ नागरिक (60+) "Senior Citizens" वाला कॉलम देखें।' if kind != 'sb' else ''
    return f'{n} की आज की {what} {LINK[b]} पर देखकर डालें।{sr}{tail}'


# ---------------------------------------------------------------- FD
def fd_deep(b):
    n = b.upper()
    td5 = _td5()
    table = (h(f'{n} FD: ₹1 लाख कितना बनेगा? (अलग-अलग दरों पर)')
             + p(f'{n} अपनी FD दरें अक्सर बदलता है, इसलिए हम यहाँ कोई एक "आज की दर" नहीं लिखते। नीचे 6% से 7.25% तक की दरों पर '
                 f'₹1,00,000 की FD का मैच्योरिटी पर मिलने वाला पैसा है। अपनी मियाद की दर {LINK[b]} पर देखें और उसी लाइन में पढ़ें।')
             + wtable('₹1,00,000 की FD — मैच्योरिटी पर कुल रकम (ब्याज हर तिमाही जुड़ता है)', YH,
                      [[f'{r:g}%'] + [inr(fd(1e5, r, y)) for y in YRS] for r in RATES], YHIDE)
             + small(f'₹5 लाख की FD के लिए रकम को 5 से गुणा करें, ₹50,000 के लिए आधा करें। {PHONE} '
                     '6 महीने से कम की FD पर आम तौर पर साधारण ब्याज मिलता है।'))
    rules = (h(f'{n} FD के नियम — ध्यान रखने वाली बातें')
             + ul(['<b>मियाद:</b> 7 दिन से 10 साल। FD खोलते दिन जो दर है, वही पूरी मियाद चलती है।',
                   f'<b>वरिष्ठ नागरिक (60+):</b> आम दर से आम तौर पर लगभग 0.50% ज़्यादा; कुछ मियादों पर इससे भी ज़्यादा। पक्की दर {n} की साइट पर देखें।',
                   '<b>ब्याज कब मिले:</b> हर महीने या हर तिमाही ले सकते हैं, या जुड़ने दें और मैच्योरिटी पर एक साथ लें (कैलकुलेटर यही मानता है)।',
                   '<b>टैक्स सेवर FD:</b> 5 साल की FD, जिस पर पुरानी टैक्स व्यवस्था में 80C के तहत साल में ₹1.5 लाख तक छूट मिलती है। यह 5 साल से पहले नहीं टूटती।',
                   f'<b>समय से पहले तोड़ना:</b> आम FD तोड़ सकते हैं, पर ब्याज कुछ कम मिलता है। जुर्माने का मौजूदा नियम {n} की शाखा या साइट से पूछें।',
                   DICGC]))
    compare = (h(f'{n} FD या पोस्ट ऑफ़िस TD?')
               + p(f'पोस्ट ऑफ़िस की 5 साल की टाइम डिपॉज़िट (TD) पर इस तिमाही {td5:g}% ब्याज है। इसके पीछे भारत सरकार की गारंटी है '
                   f'(₹5 लाख की कोई सीमा नहीं), और 5 साल वाली TD पर भी 80C छूट मिलती है। {n} FD में आप कोई भी मियाद चुन सकते हैं, '
                   'हर महीने ब्याज ले सकते हैं और मोबाइल ऐप से घर बैठे खोल सकते हैं। दोनों की आज की दर मिलाकर देखें:')
               + p(f'<a href="/hi/post-office-time-deposit-td-calculator">पोस्ट ऑफ़िस TD कैलकुलेटर</a> · '
                   f'<a class="ng-compare" href="/hi/bank-fd-calculator#{b}">{n} बनाम 10 दूसरे बैंक</a> · '
                   '<a href="/hi/senior-citizens-savings-scheme-scss-calculator">60+ के लिए SCSS</a>'))
    faqs = [
        (f'{n} में ₹1 लाख की FD 5 साल में कितनी बनेगी?',
         f'यह FD खोलते दिन की दर पर निर्भर है। 6.5% सालाना पर लगभग {inr(fd(1e5, 6.5, 5))} और 7% पर लगभग {inr(fd(1e5, 7, 5))} '
         f'(ब्याज हर तिमाही जुड़ता है)। सही रकम के लिए {n} की आज की दर ऊपर कैलकुलेटर में डालें।'),
        (f'{n} FD पर TDS कब कटता है?',
         f'जब एक वित्त वर्ष में {n} से मिलने वाला कुल ब्याज (FD + RD) ₹50,000 से ज़्यादा हो जाए (60+ के लिए ₹1 लाख)। '
         'आपकी आमदनी टैक्स सीमा से कम है तो फ़ॉर्म 15G या 15H जमा करके TDS रुकवा सकते हैं।'),
        (f'{n} टैक्स सेवर FD क्या है?',
         '5 साल की FD, जिसमें जमा रकम पर पुरानी टैक्स व्यवस्था में 80C के तहत साल में ₹1.5 लाख तक छूट मिलती है। यह 5 साल से पहले नहीं टूटती, '
         'और इसका ब्याज आम FD की तरह टैक्स के दायरे में आता है। नई टैक्स व्यवस्था में 80C छूट नहीं मिलती।'),
    ]
    return dict(table=table, rules=rules, compare=compare, faqs=faqs)


# ---------------------------------------------------------------- RD
def rd_deep(b):
    n = b.upper()
    tenure = '1 से 10 साल' if b == 'sbi' else 'आम तौर पर 6 महीने से 10 साल'
    table = (h(f'{n} RD: ₹5,000 महीना कितना बनेगा? (अलग-अलग दरों पर)')
             + p(f'{n} अपनी दरें अक्सर बदलता है, इसलिए हम कोई एक "आज की दर" नहीं लिखते। नीचे 6% से 7.25% तक की दरों पर ₹5,000 महीने की RD का '
                 f'मैच्योरिटी पर मिलने वाला पैसा है। अपनी मियाद की दर {LINK[b]} पर देखें और उसी लाइन में पढ़ें।')
             + wtable('₹5,000 हर महीने — मैच्योरिटी पर कुल रकम (ब्याज हर तिमाही जुड़ता है)', YH,
                      [[f'{r:g}%'] + [inr(rd(5000, r, y)) for y in YRS] for r in RATES], YHIDE)
             + small(f'आप साल में ₹60,000 जमा करते हैं (5 साल में ₹3,00,000)। ₹10,000 महीने के लिए रकम दोगुनी करें, ₹1,000 के लिए 5 से भाग दें। {PHONE}'))
    rules = (h(f'{n} RD के नियम — ध्यान रखने वाली बातें')
             + ul([f'<b>मियाद:</b> {tenure}, महीनों में। RD खोलते दिन की दर पूरी मियाद चलती है।',
                   f'<b>किस्त:</b> हर महीने एक ही रकम। {n} बचत खाते से ऑटो-डेबिट चालू रखें, ताकि कोई किस्त न छूटे — देर से जमा पर छोटा जुर्माना लगता है।',
                   f'<b>वरिष्ठ नागरिक (60+):</b> FD की तरह आम तौर पर लगभग 0.50% ज़्यादा। पक्की दर {n} की साइट पर देखें।',
                   f'<b>बीच में बंद करना:</b> हो सकता है, पर ब्याज कुछ कम मिलता है। मौजूदा नियम {n} की शाखा से पूछें।',
                   TDS, DICGC]))
    compare = (p(f'<b>{n} RD या पोस्ट ऑफ़िस RD:</b> पोस्ट ऑफ़िस RD सिर्फ़ 5 साल की होती है और उस पर भारत सरकार की गारंटी है। '
                 f'{n} RD में मियाद अपनी ज़रूरत से चुन सकते हैं और वरिष्ठ नागरिकों को अतिरिक्त ब्याज मिलता है। तुलना करें: '
                 '<a href="/hi/rd-calculator">पोस्ट ऑफ़िस और बैंक RD कैलकुलेटर</a> · '
                 f'<a class="ng-compare" href="/hi/bank-rd-calculator#{b}">{n} बनाम 10 दूसरे बैंक</a> · '
                 f'<a href="/hi/{b}-fd-calculator">{n} FD कैलकुलेटर</a>'))
    faqs = [
        (f'{n} RD कितने साल की हो सकती है?',
         f'{n} में RD की मियाद {tenure} तक चुन सकते हैं (महीनों में)। आपकी मियाद पर आज कितनी दर है, यह {n} की साइट या ऐप पर देखें।'),
        ('RD की किस्त छूट जाए तो क्या होगा?',
         f'देर से जमा हुई किस्त पर बैंक छोटा जुर्माना ले सकता है, और लगातार कई किस्तें छूटें तो RD बंद भी हो सकती है। मौजूदा नियम {n} की शाखा से पूछें, '
         'और ऑटो-डेबिट चालू रखें।'),
        (f'{n} RD या पोस्ट ऑफ़िस RD — कौन बेहतर?',
         'पोस्ट ऑफ़िस RD 5 साल की होती है और उस पर सरकार की गारंटी है। बैंक RD में मियाद चुन सकते हैं, वरिष्ठ नागरिकों को ज़्यादा ब्याज मिलता है, '
         'और जमा ₹5 लाख तक DICGC बीमा से सुरक्षित है। फ़ैसले से पहले दोनों की आज की दर मिलाकर देखें।'),
    ]
    return dict(table=table, rules=rules, compare=compare, faqs=faqs)


# ---------------------------------------------------------------- Savings
BAL = (25000, 50000, 100000, 200000, 500000, 1000000)
SBR = (2.5, 2.7, 3.0)


def sb_deep(b):
    n = b.upper()
    table = (h(f'{n} बचत खाते पर साल भर का ब्याज')
             + p(f'{n} की बचत खाते की दर भी बदलती रहती है, इसलिए नीचे 2.5%, 2.7% और 3% — तीनों दरों पर हिसाब है, '
                 'साथ में यह भी कि वही पैसा 6.5% की 1 साल की FD में कितना कमाता।')
             + wtable('बैलेंस के हिसाब से साल का ब्याज', ['बैलेंस'] + [f'{r:g}% पर' for r in SBR] + ['1 साल की FD (6.5%)'],
                      [[inr(x)] + [inr(x * r / 100) for r in SBR] + [inr(fd(x, 6.5, 1) - x)] for x in BAL], (2,))
             + small(f'ब्याज हर दिन के आख़िरी बैलेंस पर गिना जाता है और समय-समय पर खाते में जुड़ता है। {n} की आज की दर {LINK[b]} पर देखें। '
                     'मोबाइल पर 2.7% वाला कॉलम छिपा है।'))
    rules = (h('खाते में पड़े पैसे से ज़्यादा कमाई')
             + ul(['<b>1 से 3 महीने का ख़र्च</b> इमरजेंसी के लिए बचत खाते में रखें, बाक़ी FD या RD में।',
                   f'<b>ऑटो-स्वीप:</b> {n} का मल्टी ऑप्शन डिपॉज़िट (MOD) एक तय बैलेंस से ऊपर का पैसा FD में डाल देता है और ज़रूरत पर वापस खाते में ले आता है। '
                   'शर्तें शाखा या YONO ऐप में देखें।' if b == 'sbi' else
                   '<b>ऑटो-स्वीप:</b> एक तय बैलेंस से ऊपर का पैसा अपने-आप FD में जा सकता है। शर्तें शाखा या ऐप में पूछें।',
                   DICGC])
             + p(f'आगे: <a href="/hi/{b}-fd-calculator">{n} FD कैलकुलेटर</a> · <a href="/hi/{b}-rd-calculator">{n} RD कैलकुलेटर</a> · '
                 f'<a class="ng-compare" href="/hi/bank-savings-interest-calculator#{b}">{n} बनाम 10 दूसरे बैंक</a> · '
                 '<a href="/hi/post-office-time-deposit-td-calculator">पोस्ट ऑफ़िस TD कैलकुलेटर</a>'))
    faqs = [
        (f'{n} बचत खाते में ₹5 लाख रखें तो साल में कितना ब्याज मिलेगा?',
         f'2.5% पर लगभग {inr(5e5 * 0.025)} और 3% पर लगभग {inr(5e5 * 0.03)}। वही ₹5 लाख 6.5% की 1 साल की FD में हों तो लगभग {inr(fd(5e5, 6.5, 1) - 5e5)}।'),
        ('बैंक को कुछ हो जाए तो बचत खाते का पैसा सुरक्षित है?',
         'हर बैंक में एक व्यक्ति की कुल जमा (बचत + FD + RD मिलाकर) ₹5 लाख तक DICGC बीमा से सुरक्षित है। इससे ज़्यादा रकम हो तो अलग-अलग बैंकों में बाँट सकते हैं।'),
    ]
    return dict(table=table, rules=rules, compare='', faqs=faqs)


DEEP = {('sbi', 'fd'): fd_deep, ('sbi', 'rd'): rd_deep, ('sbi', 'sb'): sb_deep, ('pnb', 'rd'): rd_deep}


def get(b, kind, lang):
    f = DEEP.get((b, kind)) if lang == 'hi' else None
    if not f:
        return None
    d = f(b)
    d['help'] = help_text(b, kind)
    return d
