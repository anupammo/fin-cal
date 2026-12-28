"""Calculator widgets (form, result panel, script) for the Hindi and Bengali small-savings pages.

The maths is shared; every visible label is written per language. Page modules import build(calc, lang).
"""
import json
from base import field, check, select

S = {
    'hi': dict(
        yrs='साल', yr_after='साल पूरे होने पर', deposited='कुल जमा', balance='खाते में रकम', interest='ब्याज की कमाई',
        mat='मैच्योरिटी पर मिलेंगे', deposits='आपकी जमा', interest_leg='ब्याज', rate='ब्याज दर (सालाना)',
        ppf_dep='हर साल कितना जमा करेंगे', ppf_yrs='कितने साल (15 साल + 5-5 साल का विस्तार)',
        ppf_help='एक साल में कम से कम ₹500 और ज़्यादा से ज़्यादा ₹1.5 लाख। अक्टूबर–दिसंबर 2026 की दर 7.1% है।',
        ssy_dep='हर साल कितना जमा करेंगे', ssy_age='बेटी की आज की उम्र', ssy_help='सालाना ₹250 से ₹1.5 लाख तक। पैसा सिर्फ़ पहले 15 साल जमा होता है।',
        ssy_age_opt='{n} साल', ssy_age_0='1 साल से कम', ssy_when='खाता {y} में मैच्योर होगा — तब बेटी लगभग {a} साल की होगी।',
        ssy_note='16वें से 21वें साल तक कोई जमा नहीं, फिर भी ब्याज जुड़ता रहता है।',
        fd_amt='FD की रकम', fd_yrs='कितने साल के लिए', fd_senior='मैं 60 साल या उससे ज़्यादा उम्र का हूँ (आमतौर पर +0.5%)',
        fd_help='ज़्यादातर बैंक हर तिमाही ब्याज जोड़ते हैं। अपने बैंक की आज की दर डालें।', fd_eff='असल सालाना कमाई (तिमाही चक्रवृद्धि)',
        rd_dep='हर महीने कितना जमा करेंगे', rd_yrs='कितने साल', rd_help='पोस्ट ऑफिस RD: 5 साल, 6.7% (अक्टूबर–दिसंबर 2026)। बैंक RD के लिए अपने बैंक की दर डालें।',
        mis_amt='एक बार में कितना जमा करेंगे', mis_joint='जॉइंट खाता (पति-पत्नी या 2-3 लोग मिलकर)',
        mis_help='सिंगल खाते में अधिकतम ₹9 लाख, जॉइंट में ₹15 लाख। दर 7.4% (अक्टूबर–दिसंबर 2026)।',
        mis_month='हर महीने मिलेंगे', mis_year='साल भर में', mis_total='5 साल में कुल ब्याज', mis_back='5 साल बाद पूरी रकम वापस',
        mis_over='सिंगल खाते की सीमा ₹9 लाख है — ज़्यादा रकम के लिए जॉइंट खाता चुनें।', mis_over_j='जॉइंट खाते की सीमा ₹15 लाख है।',
        scss_amt='कितना जमा करेंगे', scss_help='अधिकतम ₹30 लाख (पति-पत्नी के अलग-अलग खाते में कुल ₹60 लाख)। दर 8.2% (अक्टूबर–दिसंबर 2026)।',
        scss_q='हर तिमाही मिलेंगे', scss_m='यानी हर महीने लगभग', scss_y='साल भर में', scss_total='5 साल में कुल ब्याज',
        scss_tds='सालाना ब्याज ₹1 लाख से ज़्यादा है, इसलिए TDS कट सकता है। आय टैक्स के दायरे से कम हो तो बैंक/पोस्ट ऑफिस में फ़ॉर्म 15H जमा करें।',
        scss_notds='सालाना ब्याज ₹1 लाख से कम है, इसलिए वरिष्ठ नागरिकों के लिए TDS नहीं कटेगा।',
        title_ppf='15 साल बाद आपका PPF', title_ssy='सुकन्या खाते की मैच्योरिटी', title_fd='FD पूरी होने पर',
        title_rd='RD पूरी होने पर', title_mis='आपकी पक्की मासिक आमदनी', title_scss='आपकी तिमाही पेंशन जैसी आमदनी',
    ),
    'bn': dict(
        yrs='বছর', yr_after='বছর শেষে', deposited='মোট জমা', balance='অ্যাকাউন্টে টাকা', interest='সুদ থেকে আয়',
        mat='ম্যাচিওরিটিতে পাবেন', deposits='আপনার জমা', interest_leg='সুদ', rate='সুদের হার (বার্ষিক)',
        ppf_dep='বছরে কত টাকা জমা করবেন', ppf_yrs='কত বছর (১৫ বছর + ৫ বছর করে বাড়ানো যায়)',
        ppf_help='বছরে কমপক্ষে ₹৫০০, সর্বোচ্চ ₹১.৫ লাখ। অক্টোবর–ডিসেম্বর ২০২৬-এর হার ৭.১%।',
        ssy_dep='বছরে কত টাকা জমা করবেন', ssy_age='মেয়ের এখনকার বয়স', ssy_help='বছরে ₹২৫০ থেকে ₹১.৫ লাখ। টাকা জমা হয় শুধু প্রথম ১৫ বছর।',
        ssy_age_opt='{n} বছর', ssy_age_0='১ বছরের কম', ssy_when='অ্যাকাউন্ট ম্যাচিওর হবে {y} সালে — তখন মেয়ের বয়স হবে প্রায় {a} বছর।',
        ssy_note='১৬ থেকে ২১ বছর কোনো জমা লাগে না, তবু সুদ যোগ হতে থাকে।',
        fd_amt='FD-র টাকা', fd_yrs='কত বছরের জন্য', fd_senior='আমার বয়স ৬০ বা তার বেশি (সাধারণত +০.৫%)',
        fd_help='বেশিরভাগ ব্যাংক প্রতি তিন মাসে সুদ যোগ করে। আপনার ব্যাংকের আজকের হার বসান।', fd_eff='আসল বার্ষিক আয় (ত্রৈমাসিক চক্রবৃদ্ধি)',
        rd_dep='মাসে কত টাকা জমা করবেন', rd_yrs='কত বছর', rd_help='পোস্ট অফিস RD: ৫ বছর, ৬.৭% (অক্টোবর–ডিসেম্বর ২০২৬)। ব্যাংক RD হলে ব্যাংকের হার বসান।',
        mis_amt='এককালীন কত টাকা রাখবেন', mis_joint='জয়েন্ট অ্যাকাউন্ট (স্বামী-স্ত্রী বা ২-৩ জন মিলে)',
        mis_help='সিঙ্গল অ্যাকাউন্টে সর্বোচ্চ ₹৯ লাখ, জয়েন্টে ₹১৫ লাখ। হার ৭.৪% (অক্টোবর–ডিসেম্বর ২০২৬)।',
        mis_month='প্রতি মাসে পাবেন', mis_year='বছরে মোট', mis_total='৫ বছরে মোট সুদ', mis_back='৫ বছর পরে পুরো টাকা ফেরত',
        mis_over='সিঙ্গল অ্যাকাউন্টের সীমা ₹৯ লাখ — বেশি টাকা রাখতে জয়েন্ট অ্যাকাউন্ট বেছে নিন।', mis_over_j='জয়েন্ট অ্যাকাউন্টের সীমা ₹১৫ লাখ।',
        scss_amt='কত টাকা রাখবেন', scss_help='সর্বোচ্চ ₹৩০ লাখ (স্বামী-স্ত্রীর আলাদা অ্যাকাউন্টে মিলিয়ে ₹৬০ লাখ)। হার ৮.২% (অক্টোবর–ডিসেম্বর ২০২৬)।',
        scss_q='প্রতি তিন মাসে পাবেন', scss_m='মানে মাসে প্রায়', scss_y='বছরে মোট', scss_total='৫ বছরে মোট সুদ',
        scss_tds='বছরের সুদ ₹১ লাখের বেশি, তাই TDS কাটতে পারে। আয় করযোগ্য সীমার নিচে হলে ব্যাংক/পোস্ট অফিসে ফর্ম 15H জমা দিন।',
        scss_notds='বছরের সুদ ₹১ লাখের কম, তাই প্রবীণ নাগরিকদের TDS কাটবে না।',
        title_ppf='মেয়াদ শেষে আপনার PPF', title_ssy='সুকন্যা অ্যাকাউন্টের ম্যাচিওরিটি', title_fd='FD-র মেয়াদ শেষে',
        title_rd='RD-র মেয়াদ শেষে', title_mis='আপনার নিশ্চিত মাসিক আয়', title_scss='আপনার ত্রৈমাসিক আয়',
    ),
}

_BN = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
S['bn'] = {k: v.translate(_BN) for k, v in S['bn'].items()}


def _picks(target, picks, lang):
    head = 'झटपट चुनें' if lang == 'hi' else 'চটজলদি বাছুন'
    btns = ''.join(f'<button type="button" class="ng-chip" data-for="{target}" data-pick="{v}">{t}</button>' for v, t in picks)
    return f'        <div class="d-flex flex-wrap gap-2 align-items-center mb-3"><small class="text-muted me-1">{head}:</small>{btns}</div>\n'


PICK_JS = r'''
        Array.prototype.forEach.call(document.querySelectorAll('[data-pick]'), function (b) {
            b.addEventListener('click', function () {
                var el = document.getElementById(b.dataset.for); el.value = b.dataset.pick;
                el.dispatchEvent(new Event('input', { bubbles: true }));
            });
        });'''


def _kpis(t, big_id, big_label, small):
    cols = ''.join(f'<div class="col-6"><div class="ng-kpi"><small>{lab}</small><b id="{i}">–</b></div></div>' for i, lab in small)
    return (f'''                                <h2 class="h5 mb-3">{t}</h2>
                                <div class="ng-kpi mb-3"><small>{big_label}</small><span class="ng-big" id="{big_id}">–</span></div>
                                <div class="row g-2 mb-3">{cols}</div>''')


def _bar(L):
    return f'''
                                <div class="ng-bar mb-1"><span id="b1" style="background:#2848d6"></span><span id="b2" style="background:#138808"></span></div>
                                <div class="ng-legend small mb-3"><span style="background:#2848d6"></span>{L['deposits']} &nbsp;<span style="background:#138808"></span>{L['interest_leg']}</div>'''


def _table(L, extra=''):
    return f'''{extra}
                                <div class="table-responsive" style="max-height:330px"><table class="table table-sm ng-table">
                                    <thead><tr><th>{L['yr_after']}</th><th class="text-end">{L['deposited']}</th><th class="text-end">{L['balance']}</th></tr></thead>
                                    <tbody id="yearRows"></tbody></table></div>'''


GROWTH_JS = r'''
        function show(mat, inv, rows) {
            NG.setText('mat', NG.inr(mat)); NG.setText('inv', NG.inr(inv)); NG.setText('int', NG.inr(mat - inv));
            NG.setHTML('yearRows', rows.map(function (r) { return '<tr><td>' + r[0] + '</td><td class="text-end">' + NG.inr(r[1]) + '</td><td class="text-end">' + NG.inr(r[2]) + '</td></tr>'; }).join(''));
            document.getElementById('b1').style.width = (mat ? inv / mat * 100 : 0) + '%';
            document.getElementById('b2').style.width = (mat ? (mat - inv) / mat * 100 : 0) + '%';
        }'''


def build(calc, lang, picks=None, rate_default=None, help=None):
    L = dict(S[lang])
    if help:
        L['fd_help'] = L['rd_help'] = help
    T = 'var T = ' + json.dumps(L, ensure_ascii=False) + ';'
    rate = lambda v, lo, hi, help='': field('rate', L['rate'], v, lo, hi, 0.05, prefix='', suffix='%', help=help)
    if calc == 'ppf':
        form = (field('dep', L['ppf_dep'], 60000, 500, 150000, 500, help=L['ppf_help'])
                + rate(7.1, 5, 9) + field('yrs', L['ppf_yrs'], 15, 15, 50, 5, prefix='', suffix=' ' + L['yrs']))
        result = _kpis(L['title_ppf'], 'mat', L['mat'], [('inv', L['deposited']), ('int', L['interest'])]) + _bar(L) + _table(L)
        script = GROWTH_JS + r'''
        function calc() {
            var p = NG.val('dep'), r = NG.val('rate') / 100, n = Math.round(NG.val('yrs')), v = 0, rows = [];
            for (var y = 1; y <= n; y++) { v = (v + p) * (1 + r); rows.push([y, p * y, v]); }   // deposit by 5 April each year
            show(v, p * n, rows);
        }'''
    elif calc == 'ssy':
        ages = [(str(a), L['ssy_age_0'] if a == 0 else L['ssy_age_opt'].format(n=a)) for a in range(0, 11)]
        form = (field('dep', L['ssy_dep'], 50000, 250, 150000, 250, help=L['ssy_help'])
                + rate(8.2, 6, 10) + select('age', L['ssy_age'], ages, '2'))
        result = (_kpis(L['title_ssy'], 'mat', L['mat'], [('inv', L['deposited']), ('int', L['interest'])])
                  + '\n                                <p class="small mb-2" id="when"></p>' + _bar(L)
                  + _table(L, f'\n                                <p class="small text-muted mb-2">{L["ssy_note"]}</p>'))
        script = GROWTH_JS + r'''
        function calc() {
            var p = NG.val('dep'), r = NG.val('rate') / 100, age = +document.getElementById('age').value, v = 0, rows = [];
            for (var y = 1; y <= 21; y++) { if (y <= 15) v += p; v *= 1 + r; rows.push([y, p * Math.min(y, 15), v]); }
            var yr = new Date().getFullYear() + 21;
            NG.setText('when', T.ssy_when.replace('{y}', yr).replace('{a}', age + 21));
            show(v, p * 15, rows);
        }'''
    elif calc == 'fd':
        form = (field('amt', L['fd_amt'], 200000, 10000, 10000000, 5000, help=L['fd_help'])
                + rate(rate_default or 7.0, 3, 10) + field('yrs', L['fd_yrs'], 3, 1, 10, 1, prefix='', suffix=' ' + L['yrs'])
                + check('senior', L['fd_senior'], False))
        result = _kpis(L['title_fd'], 'mat', L['mat'], [('inv', L['deposited']), ('int', L['interest'])]) + _bar(L) + \
            f'\n                                <p class="small mb-3">{L["fd_eff"]}: <b id="eff">–</b></p>' + _table(L)
        script = GROWTH_JS + r'''
        function calc() {
            var P = NG.val('amt'), r = (NG.val('rate') + (document.getElementById('senior').checked ? 0.5 : 0)) / 100, n = Math.round(NG.val('yrs')), rows = [];
            for (var y = 1; y <= n; y++) rows.push([y, P, P * Math.pow(1 + r / 4, 4 * y)]);
            NG.setText('eff', ((Math.pow(1 + r / 4, 4) - 1) * 100).toFixed(2) + '%');
            show(P * Math.pow(1 + r / 4, 4 * n), P, rows);
        }'''
    elif calc == 'rd':
        form = (field('dep', L['rd_dep'], 3000, 100, 100000, 100, help=L['rd_help'])
                + rate(rate_default or 6.7, 3, 10) + field('yrs', L['rd_yrs'], 5, 1, 10, 1, prefix='', suffix=' ' + L['yrs']))
        result = _kpis(L['title_rd'], 'mat', L['mat'], [('inv', L['deposited']), ('int', L['interest'])]) + _bar(L) + _table(L)
        script = GROWTH_JS + r'''
        // Each monthly instalment earns quarterly-compounded interest for the months it stays deposited.
        function value(p, r, months) { var v = 0; for (var k = 1; k <= months; k++) v += p * Math.pow(1 + r / 400, 4 * (months - k + 1) / 12); return v; }
        function calc() {
            var p = NG.val('dep'), r = NG.val('rate'), n = Math.round(NG.val('yrs')), rows = [];
            for (var y = 1; y <= n; y++) rows.push([y, p * 12 * y, value(p, r, 12 * y)]);
            show(value(p, r, 12 * n), p * 12 * n, rows);
        }'''
    elif calc == 'mis':
        form = (field('amt', L['mis_amt'], 900000, 1000, 1500000, 1000, help=L['mis_help'])
                + rate(7.4, 5, 9) + check('joint', L['mis_joint'], False))
        result = (_kpis(L['title_mis'], 'month', L['mis_month'], [('year', L['mis_year']), ('total', L['mis_total'])])
                  + f'\n                                <p class="small mb-2">{L["mis_back"]}: <b id="back">–</b></p>'
                  + '\n                                <p class="small text-danger mb-0" id="warn"></p>')
        script = r'''
        function calc() {
            var joint = document.getElementById('joint').checked, cap = joint ? 1500000 : 900000, P = NG.val('amt'), r = NG.val('rate');
            NG.setText('warn', P > cap ? (joint ? T.mis_over_j : T.mis_over) : '');
            P = Math.min(P, cap);
            var m = P * r / 1200;
            NG.setText('month', NG.inr(m)); NG.setText('year', NG.inr(m * 12)); NG.setText('total', NG.inr(m * 60)); NG.setText('back', NG.inr(P));
        }'''
    elif calc == 'scss':
        form = (field('amt', L['scss_amt'], 1000000, 1000, 3000000, 1000, help=L['scss_help']) + rate(8.2, 6, 10))
        result = (_kpis(L['title_scss'], 'q', L['scss_q'], [('m', L['scss_m']), ('y', L['scss_y'])])
                  + f'\n                                <div class="ng-kpi mb-3"><small>{L["scss_total"]}</small><b id="total">–</b></div>'
                  + '\n                                <p class="small mb-0" id="tds"></p>')
        script = r'''
        function calc() {
            var P = Math.min(NG.val('amt'), 3000000), r = NG.val('rate'), q = P * r / 400;
            NG.setText('q', NG.inr(q)); NG.setText('m', NG.inr(q / 3)); NG.setText('y', NG.inr(q * 4)); NG.setText('total', NG.inr(q * 20));
            NG.setText('tds', q * 4 > 100000 ? T.scss_tds : T.scss_notds);
        }'''
    else:
        raise ValueError(calc)
    if picks:
        form = _picks(picks[0], picks[1], lang) + form
        script += PICK_JS
    return form, result, '        ' + T + script + '\n        NG.bind(calc);'


# ---------- page helpers ----------
SLUG = {'ppf': 'ppf-calculator', 'ssy': 'sukanya-samriddhi-yojana-ssy-calculator', 'fd': 'fixed-deposit-fd-calculator',
        'rd': 'rd-calculator', 'mis': 'post-office-monthly-income-scheme-mis-calculator',
        'scss': 'senior-citizens-savings-scheme-scss-calculator'}
IMG = {'ppf': 'public-provident-fund-calculator', 'ssy': 'sukanya-samriddhi-yojana-calculator', 'fd': 'fixed-deposit-calculator',
       'rd': 'recurring-deposit-calculator', 'mis': 'post-office-monthly-income-scheme-calculator',
       'scss': 'senior-citizens-savings-scheme-calculator'}
NAMES = {
    'hi': {'ppf': 'PPF कैलकुलेटर', 'ssy': 'सुकन्या समृद्धि कैलकुलेटर', 'fd': 'FD कैलकुलेटर', 'rd': 'RD कैलकुलेटर',
           'mis': 'पोस्ट ऑफिस MIS कैलकुलेटर', 'scss': 'SCSS कैलकुलेटर'},
    'bn': {'ppf': 'PPF ক্যালকুলেটর', 'ssy': 'সুকন্যা সমৃদ্ধি ক্যালকুলেটর', 'fd': 'FD ক্যালকুলেটর', 'rd': 'RD ক্যালকুলেটর',
           'mis': 'পোস্ট অফিস MIS ক্যালকুলেটর', 'scss': 'SCSS ক্যালকুলেটর'},
}


def glance(items):
    """'At a glance' tiles: [(label, value), ...]"""
    cols = ''.join(f'''
                        <div class="col-6 col-md-4"><div class="ng-kpi h-100"><small>{a}</small><b>{b}</b></div></div>''' for a, b in items)
    return f'''                    <div class="row g-2 my-3">{cols}
                    </div>
'''


def note(title, body, kind='primary'):
    return f'''                    <div class="card border-0 shadow-sm my-4" style="border-left:4px solid var(--bs-{kind}) !important">
                        <div class="card-body"><p class="fw-semibold mb-1">{title}</p><div class="mb-0">{body}</div></div>
                    </div>
'''


def table(head, rows, hide=None):
    def cls(i):  # right-align numbers; optionally hide one column on phones
        c = ('text-end' if i else '') + (' d-none d-sm-table-cell' if i == hide else '')
        return f' class="{c.strip()}"' if c.strip() else ''
    th = ''.join(f'<th{cls(i)}>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{cls(i)}>{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'''                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
'''


def related(calc, lang):
    head = 'ये कैलकुलेटर भी काम आएँगे' if lang == 'hi' else 'এই ক্যালকুলেটরগুলোও কাজে লাগবে'
    chips = ''.join(f'<a class="ng-chip" href="/{lang}/{SLUG[c]}">{NAMES[lang][c]}</a>' for c in SLUG if c != calc)
    extra = ('<a class="ng-chip" href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a><a class="ng-chip" href="/money-hub">फ़ैमिली मनी हब</a>'
             if lang == 'hi' else '<a class="ng-chip" href="/money-hub">ফ্যামিলি মানি হাব</a>')
    return f'''                    <h2>{head}</h2>
                    <div class="d-flex flex-wrap gap-2">{chips}{extra}</div>
'''


def make(calc, lang, picks=None, rate_default=None, **kw):
    form, result, script = build(calc, lang, picks, rate_default=rate_default)
    d = dict(lang=lang, alternates=['en', 'hi', 'bn'], slug=SLUG[calc],
             image=f'https://nivesguru.in/res/meta/{IMG[calc]}.png',
             form=form, result=result, script=script)
    d.update(kw)
    d['content'] = d['content'] + related(calc, lang)
    return d
