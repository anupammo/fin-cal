"""Calculator widgets for the remaining Hindi and Bengali pages (investment, loan, pension, insurance, bank).

Every visible word is written per language (no machine translation); the maths is shared.
build(calc, lang, **opt) -> (form_html, result_html, script)
"""
import json
from base import field, check, select
from regional import _picks, PICK_JS

C1, C2 = '#0071e3', '#1d7a37'   # deposits / growth colours (match the theme)

COMMON = {
    'hi': dict(yrs='साल', months='महीने', rate='ब्याज दर (सालाना)', ret='अनुमानित रिटर्न (सालाना)', year='साल',
               invested='आपका लगाया पैसा', gain='कमाई (रिटर्न)', interest='ब्याज', total='कुल रकम', balance='बचा पैसा',
               principal='मूलधन', quick='झटपट चुनें'),
    'bn': dict(yrs='বছর', months='মাস', rate='সুদের হার (বার্ষিক)', ret='আনুমানিক রিটার্ন (বার্ষিক)', year='বছর',
               invested='আপনার লাগানো টাকা', gain='লাভ (রিটার্ন)', interest='সুদ', total='মোট টাকা', balance='বাকি টাকা',
               principal='আসল', quick='চটজলদি বাছুন'),
}

HELPERS = r'''
        function bar(a, b) {
            var s = a + b;
            document.getElementById('b1').style.width = (s ? a / s * 100 : 0) + '%';
            document.getElementById('b2').style.width = (s ? b / s * 100 : 0) + '%';
        }
        function rows(list) {
            NG.setHTML('yearRows', list.map(function (r) {
                return '<tr>' + r.map(function (c, i) { return '<td' + (i ? ' class="text-end"' : '') + '>' + c + '</td>'; }).join('') + '</tr>';
            }).join(''));
        }
        function inr(v) { return NG.inr(Math.round(v)); }'''


def kpis(title, big, small):
    """big = (id, label); small = [(id, label), ...] shown two per row."""
    cols = ''.join(f'<div class="col-6"><div class="ng-kpi"><small>{lab}</small><b id="{i}">–</b></div></div>' for i, lab in small)
    return (f'''                                <h2 class="h5 mb-3">{title}</h2>
                                <div class="ng-kpi mb-3"><small>{big[1]}</small><span class="ng-big" id="{big[0]}">–</span></div>
                                <div class="row g-2 mb-3">{cols}</div>''')


def barhtml(a, b):
    return f'''
                                <div class="ng-bar mb-1"><span id="b1" style="background:{C1}"></span><span id="b2" style="background:{C2}"></span></div>
                                <div class="ng-legend small mb-3"><span style="background:{C1}"></span>{a} &nbsp;<span style="background:{C2}"></span>{b}</div>'''


def ytable(cols, height=330):
    th = ''.join(f'<th{" class=\"text-end\"" if i else ""}>{c}</th>' for i, c in enumerate(cols))
    return f'''
                                <div class="table-responsive" style="max-height:{height}px"><table class="table table-sm ng-table">
                                    <thead><tr>{th}</tr></thead><tbody id="yearRows"></tbody></table></div>'''


def para(id, cls='small mb-2'):
    return f'\n                                <p class="{cls}" id="{id}"></p>'


def build(calc, lang, picks=None, **opt):
    X = lambda hi, bn: hi if lang == 'hi' else bn
    L = COMMON[lang]
    T = {}
    yrs = lambda id, label, v, lo, hi_: field(id, label, v, lo, hi_, 1, prefix='', suffix=' ' + L['yrs'])
    pct = lambda id, label, v, lo, hi_, step=0.1, help='': field(id, label, v, lo, hi_, step, prefix='', suffix='%', help=help)

    if calc == 'sip':
        form = (field('amt', X('हर महीने SIP की रकम', 'মাসে SIP-এর টাকা'), 5000, 100, 200000, 100,
                      help=X('ज़्यादातर म्यूचुअल फ़ंड ₹100–₹500 से SIP शुरू करने देते हैं।', 'বেশিরভাগ মিউচুয়াল ফান্ডে ₹100–₹500 দিয়েই SIP শুরু করা যায়।'))
                + pct('ret', L['ret'], 12, 1, 30, 0.5, X('इक्विटी फ़ंड का लंबा औसत 10–12% मानकर चलें; गारंटी नहीं होती।', 'ইকুইটি ফান্ডে লম্বা সময়ে 10–12% ধরে হিসেব করুন; এটা গ্যারান্টি নয়।'))
                + yrs('yrs', X('कितने साल चलाएँगे', 'কত বছর চালাবেন'), 10, 1, 40)
                + pct('step', X('हर साल SIP कितनी बढ़ाएँगे (स्टेप-अप)', 'প্রতি বছর SIP কতটা বাড়াবেন (স্টেপ-আপ)'), 0, 0, 25, 1,
                      X('तनख़्वाह बढ़ने पर SIP भी बढ़ाएँ — 0 रखें तो रकम हर साल एक जैसी रहेगी।', 'মাইনে বাড়লে SIP-ও বাড়ান — 0 রাখলে প্রতি বছর একই টাকা।')))
        result = (kpis(X('आपका SIP कितना बढ़ेगा', 'আপনার SIP কত বাড়বে'), ('fv', X('अंत में अनुमानित रकम', 'শেষে আনুমানিক টাকা')),
                       [('inv', L['invested']), ('gain', L['gain'])]) + barhtml(L['invested'], L['gain'])
                  + ytable([X('साल', 'বছর'), X('कुल लगाया', 'মোট লাগানো'), X('अनुमानित वैल्यू', 'আনুমানিক মূল্য')]))
        script = r'''
        function calc() {
            var p = NG.val('amt'), i = NG.val('ret') / 1200, n = Math.round(NG.val('yrs')), s = NG.val('step') / 100, v = 0, inv = 0, out = [];
            for (var y = 1; y <= n; y++) {
                for (var m = 0; m < 12; m++) { v = (v + p) * (1 + i); inv += p; }   // invest at the start of each month
                out.push([y, inr(inv), inr(v)]); p = p * (1 + s);
            }
            NG.setText('fv', inr(v)); NG.setText('inv', inr(inv)); NG.setText('gain', inr(v - inv)); bar(inv, v - inv); rows(out);
        }'''

    elif calc == 'lumpsum':
        form = (field('amt', X('एक साथ कितना लगाएँगे', 'একবারে কত টাকা লাগাবেন'), 100000, 1000, 10000000, 1000)
                + pct('ret', L['ret'], 12, 1, 30, 0.5, X('डेट फ़ंड 6–7%, बैलेंस्ड 9–10%, इक्विटी 11–12% — ये लंबे समय के मोटे अनुमान हैं।', 'ডেট ফান্ড 6–7%, ব্যালান্সড 9–10%, ইকুইটি 11–12% — লম্বা সময়ের মোটামুটি আন্দাজ।'))
                + yrs('yrs', X('कितने साल रखेंगे', 'কত বছর রাখবেন'), 10, 1, 40))
        result = (kpis(X('आपका पैसा कितना बढ़ेगा', 'আপনার টাকা কত বাড়বে'), ('fv', X('अंत में अनुमानित रकम', 'শেষে আনুমানিক টাকা')),
                       [('inv', L['invested']), ('gain', L['gain'])]) + barhtml(L['invested'], L['gain'])
                  + para('dbl') + ytable([X('साल', 'বছর'), X('अनुमानित वैल्यू', 'আনুমানিক মূল্য'), X('उस साल की कमाई', 'সেই বছরের লাভ')]))
        T['dbl'] = X('इस रफ़्तार से पैसा लगभग {n} साल में दोगुना होता है।', 'এই হারে টাকা মোটামুটি {n} বছরে দ্বিগুণ হয়।')
        script = r'''
        function calc() {
            var P = NG.val('amt'), r = NG.val('ret') / 100, n = Math.round(NG.val('yrs')), v = P, out = [];
            for (var y = 1; y <= n; y++) { var prev = v; v = v * (1 + r); out.push([y, inr(v), inr(v - prev)]); }
            NG.setText('fv', inr(v)); NG.setText('inv', inr(P)); NG.setText('gain', inr(v - P)); bar(P, v - P); rows(out);
            NG.setText('dbl', r > 0 ? T.dbl.replace('{n}', (Math.log(2) / Math.log(1 + r)).toFixed(1)) : '');
        }'''

    elif calc == 'swp':
        form = (field('amt', X('फ़ंड में कुल जमा रकम', 'ফান্ডে মোট জমা টাকা'), 1000000, 10000, 50000000, 10000)
                + field('wd', X('हर महीने कितना निकालेंगे', 'মাসে কত টাকা তুলবেন'), 8000, 500, 500000, 500)
                + pct('ret', L['ret'], 8, 1, 20, 0.5, X('SWP के लिए ज़्यादातर लोग हाइब्रिड या डेट फ़ंड चुनते हैं — 7–9% मानना ठीक रहता है।', 'SWP-র জন্য বেশিরভাগ লোক হাইব্রিড বা ডেট ফান্ড বাছেন — 7–9% ধরা ঠিক।'))
                + yrs('yrs', X('कितने साल तक निकालेंगे', 'কত বছর ধরে তুলবেন'), 10, 1, 40))
        result = (kpis(X('आपकी SWP योजना', 'আপনার SWP পরিকল্পনা'), ('end', X('आख़िर में फ़ंड में बचेगा', 'শেষে ফান্ডে থাকবে')),
                       [('tw', X('कुल निकाला', 'মোট তুলবেন')), ('tm', X('हर महीने मिलेगा', 'প্রতি মাসে পাবেন'))])
                  + para('note') + ytable([X('साल', 'বছর'), X('उस साल निकाला', 'সেই বছরে তোলা'), X('साल के अंत में बचा', 'বছর শেষে বাকি')]))
        T['ok'] = X('पैसा पूरी अवधि चलेगा। हर महीने की निकासी रिटर्न से {c} है, इसलिए मूल रकम {d}।', 'পুরো সময় টাকা চলবে। মাসের তোলা টাকা রিটার্নের চেয়ে {c}, তাই আসল টাকা {d}।')
        T['less'], T['more'] = X('कम', 'কম'), X('ज़्यादा', 'বেশি')
        T['grow'], T['shrink'] = X('बढ़ती रहेगी', 'বাড়তে থাকবে'), X('धीरे-धीरे घटेगी', 'ধীরে ধীরে কমবে')
        T['out'] = X('ध्यान दें: इस रफ़्तार से फ़ंड {y} साल {m} महीने में ख़त्म हो जाएगा। निकासी घटाएँ या रकम बढ़ाएँ।', 'খেয়াল করুন: এই হারে ফান্ড {y} বছর {m} মাসে ফুরিয়ে যাবে। তোলার টাকা কমান বা জমা বাড়ান।')
        script = r'''
        function calc() {
            var v = NG.val('amt'), w = NG.val('wd'), i = NG.val('ret') / 1200, n = Math.round(NG.val('yrs')), tw = 0, out = [], gone = 0;
            for (var y = 1; y <= n; y++) {
                var yw = 0;
                for (var m = 1; m <= 12; m++) {
                    v = v * (1 + i); var take = Math.min(w, v); v -= take; tw += take; yw += take;
                    if (v <= 0 && !gone) gone = (y - 1) * 12 + m;
                }
                out.push([y, inr(yw), inr(v)]);
            }
            NG.setText('end', inr(v)); NG.setText('tw', inr(tw)); NG.setText('tm', inr(w));
            NG.setText('note', gone ? T.out.replace('{y}', Math.floor(gone / 12)).replace('{m}', gone % 12)
                : T.ok.replace('{c}', w < NG.val('amt') * i ? T.less : T.more).replace('{d}', w < NG.val('amt') * i ? T.grow : T.shrink));
            rows(out);
        }'''

    elif calc == 'emi':
        form = (field('amt', X('लोन की रकम', 'লোনের টাকা'), opt.get('amount', 1000000), 10000, 50000000, 10000)
                + pct('rate', L['rate'], opt.get('rate', 9), 5, 30, 0.05, X('होम लोन 8–9.5%, कार लोन 9–11%, पर्सनल लोन 11–16% के आसपास चलते हैं।', 'হোম লোন 8–9.5%, গাড়ির লোন 9–11%, পার্সোনাল লোন 11–16%-এর আশেপাশে।'))
                + yrs('yrs', X('कितने साल में चुकाएँगे', 'কত বছরে শোধ করবেন'), opt.get('years', 5), 1, 30))
        result = (kpis(X('आपकी मासिक EMI', 'আপনার মাসিক EMI'), ('emi', X('हर महीने की EMI', 'প্রতি মাসের EMI')),
                       [('ti', X('कुल ब्याज', 'মোট সুদ')), ('tp', X('कुल चुकाना होगा', 'মোট শোধ করবেন'))])
                  + barhtml(L['principal'], L['interest'])
                  + ytable([X('साल', 'বছর'), X('मूलधन चुकाया', 'আসল শোধ'), X('ब्याज दिया', 'সুদ দিলেন'), X('बकाया लोन', 'বাকি লোন')]))
        script = r'''
        function calc() {
            var P = NG.val('amt'), i = NG.val('rate') / 1200, n = Math.round(NG.val('yrs')) * 12;
            var e = i ? P * i * Math.pow(1 + i, n) / (Math.pow(1 + i, n) - 1) : P / n, b = P, out = [];
            for (var y = 1; y <= n / 12; y++) {
                var pp = 0, ii = 0;
                for (var m = 0; m < 12; m++) { var it = b * i; ii += it; pp += e - it; b -= e - it; }
                out.push([y, inr(pp), inr(ii), inr(Math.max(b, 0))]);
            }
            NG.setText('emi', inr(e)); NG.setText('ti', inr(e * n - P)); NG.setText('tp', inr(e * n)); bar(P, e * n - P); rows(out);
        }'''

    elif calc == 'ci':
        freq = [('1', X('साल में एक बार', 'বছরে একবার')), ('2', X('हर छह महीने', 'প্রতি ছ’মাসে')),
                ('4', X('हर तिमाही (बैंक FD)', 'প্রতি তিন মাসে (ব্যাংক FD)')), ('12', X('हर महीने', 'প্রতি মাসে'))]
        form = (field('amt', X('मूल रकम', 'আসল টাকা'), 100000, 1000, 50000000, 1000)
                + pct('rate', L['rate'], 8, 1, 30, 0.05) + yrs('yrs', X('कितने साल', 'কত বছর'), 5, 1, 50)
                + select('f', X('ब्याज कितनी बार जुड़ता है', 'সুদ কতবার যোগ হয়'), freq, '4'))
        result = (kpis(X('चक्रवृद्धि ब्याज का हिसाब', 'চক্রবৃদ্ধি সুদের হিসেব'), ('fv', X('अवधि के अंत में रकम', 'মেয়াদ শেষে টাকা')),
                       [('ci', X('कुल ब्याज', 'মোট সুদ')), ('si', X('साधारण ब्याज होता तो', 'সরল সুদ হলে'))])
                  + barhtml(L['principal'], L['interest']) + para('eff')
                  + ytable([X('साल', 'বছর'), X('उस साल का ब्याज', 'সেই বছরের সুদ'), X('साल के अंत में रकम', 'বছর শেষে টাকা')]))
        T['eff'] = X('असल सालाना कमाई (इफ़ेक्टिव रेट): {e}%', 'আসল বার্ষিক আয় (এফেক্টিভ রেট): {e}%')
        script = r'''
        function calc() {
            var P = NG.val('amt'), r = NG.val('rate') / 100, n = Math.round(NG.val('yrs')), f = +document.getElementById('f').value, out = [], v = P;
            for (var y = 1; y <= n; y++) { var prev = v; v = P * Math.pow(1 + r / f, f * y); out.push([y, inr(v - prev), inr(v)]); }
            NG.setText('fv', inr(v)); NG.setText('ci', inr(v - P)); NG.setText('si', inr(P * r * n));
            NG.setText('eff', T.eff.replace('{e}', ((Math.pow(1 + r / f, f) - 1) * 100).toFixed(2)));
            bar(P, v - P); rows(out);
        }'''

    elif calc == 'si':
        form = (field('amt', X('मूल रकम', 'আসল টাকা'), 100000, 100, 50000000, 1000)
                + pct('rate', L['rate'], 8, 0.5, 36, 0.05) + field('yrs', X('समय (साल में, जैसे 1.5)', 'সময় (বছরে, যেমন 1.5)'), 3, 0.25, 30, 0.25, prefix='', suffix=' ' + L['yrs']))
        result = (kpis(X('साधारण ब्याज का हिसाब', 'সরল সুদের হিসেব'), ('tot', X('कुल रकम (मूल + ब्याज)', 'মোট টাকা (আসল + সুদ)')),
                       [('si', X('कुल ब्याज', 'মোট সুদ')), ('pm', X('हर महीने का ब्याज', 'প্রতি মাসের সুদ'))])
                  + barhtml(L['principal'], L['interest']) + para('cmp'))
        T['cmp'] = X('यही रकम अगर सालाना चक्रवृद्धि पर होती तो ब्याज {c} बनता — यानी {d} ज़्यादा।', 'এই টাকা বছরে চক্রবৃদ্ধি হারে থাকলে সুদ হত {c} — মানে {d} বেশি।')
        script = r'''
        function calc() {
            var P = NG.val('amt'), r = NG.val('rate') / 100, t = NG.val('yrs'), si = P * r * t, ci = P * Math.pow(1 + r, t) - P;
            NG.setText('tot', inr(P + si)); NG.setText('si', inr(si)); NG.setText('pm', inr(P * r / 12)); bar(P, si);
            NG.setText('cmp', T.cmp.replace('{c}', inr(ci)).replace('{d}', inr(ci - si)));
        }'''

    elif calc == 'inflation':
        form = (field('amt', X('आज का ख़र्च / चीज़ की क़ीमत', 'আজকের খরচ / জিনিসের দাম'), 100000, 100, 100000000, 1000)
                + pct('inf', X('महँगाई दर (सालाना)', 'মূল্যবৃদ্ধির হার (বার্ষিক)'), 6, 1, 15, 0.1,
                      X('भारत में खुदरा महँगाई पिछले 10 साल में औसतन 5–6% रही है; पढ़ाई और इलाज का ख़र्च इससे तेज़ बढ़ता है।', 'ভারতে খুচরো মূল্যবৃদ্ধি গত 10 বছরে গড়ে 5–6%; পড়াশোনা আর চিকিৎসার খরচ আরও দ্রুত বাড়ে।'))
                + yrs('yrs', X('कितने साल बाद', 'কত বছর পরে'), 10, 1, 50))
        result = (kpis(X('महँगाई का असर', 'মূল্যবৃদ্ধির প্রভাব'), ('fv', X('तब इतने पैसे लगेंगे', 'তখন এত টাকা লাগবে')),
                       [('pv', X('आज के पैसे की तब क़ीमत', 'আজকের টাকার তখন মূল্য')), ('up', X('क़ीमत कितनी बढ़ी', 'দাম কতটা বাড়ল'))])
                  + ytable([X('साल', 'বছর'), X('तब की क़ीमत', 'তখনকার দাম'), X('आज के ₹ की ताक़त', 'আজকের ₹-এর জোর')]))
        script = r'''
        function calc() {
            var P = NG.val('amt'), r = NG.val('inf') / 100, n = Math.round(NG.val('yrs')), out = [];
            for (var y = 1; y <= n; y++) out.push([y, inr(P * Math.pow(1 + r, y)), inr(P / Math.pow(1 + r, y))]);
            var f = P * Math.pow(1 + r, n);
            NG.setText('fv', inr(f)); NG.setText('pv', inr(P / Math.pow(1 + r, n))); NG.setText('up', ((f / P - 1) * 100).toFixed(0) + '%'); rows(out);
        }'''

    elif calc == 'nps':
        form = (field('amt', X('हर महीने NPS में जमा', 'মাসে NPS-এ জমা'), 5000, 100, 200000, 100,
                      help=X('Tier-1 खाते में साल में कम से कम ₹1,000 जमा करना ज़रूरी है।', 'Tier-1 অ্যাকাউন্টে বছরে অন্তত ₹1,000 জমা করতে হয়।'))
                + yrs('age', X('आपकी आज की उम्र', 'আপনার এখনকার বয়স'), 30, 18, 70)
                + yrs('ret_age', X('किस उम्र में पैसा निकालेंगे', 'কোন বয়সে টাকা তুলবেন'), 60, 60, 75)
                + pct('ret', L['ret'], 10, 5, 14, 0.5, X('इक्विटी-डेट मिलाकर NPS का लंबा औसत 9–11% रहा है।', 'ইকুইটি আর ডেট মিলিয়ে NPS-এর লম্বা সময়ের গড় 9–11%।'))
                + pct('ann', X('पेंशन (एन्युटी) के लिए कितना हिस्सा', 'পেনশন (অ্যানুইটি)-র জন্য কত ভাগ'), 40, 20, 100, 5,
                      X('दिसंबर 2025 के नए नियम: ग़ैर-सरकारी सदस्यों को कम से कम 20% से एन्युटी लेनी होती है।', 'ডিসেম্বর 2025-এর নতুন নিয়ম: বেসরকারি সদস্যদের অন্তত 20% দিয়ে অ্যানুইটি কিনতে হয়।'))
                + pct('ar', X('एन्युटी पर सालाना दर', 'অ্যানুইটির বার্ষিক হার'), 6, 4, 9, 0.1))
        result = (kpis(X('रिटायरमेंट पर आपका NPS', 'অবসরে আপনার NPS'), ('corp', X('कुल जमा फ़ंड', 'মোট জমা তহবিল')),
                       [('lump', X('एक साथ मिलेगा', 'একসঙ্গে পাবেন')), ('pen', X('हर महीने पेंशन', 'মাসিক পেনশন'))])
                  + barhtml(L['invested'], L['gain'])
                  + f'\n                                <p class="small mb-2">{X("आपने कुल जमा किया", "আপনি মোট জমা করলেন")}: <b id="inv">–</b></p>' + para('note'))
        T['small'] = X('फ़ंड ₹8 लाख या उससे कम है, इसलिए नए नियमों में पूरी रकम एक साथ निकाली जा सकती है।', 'তহবিল ₹8 লাখ বা তার কম, তাই নতুন নিয়মে পুরো টাকা একসঙ্গে তোলা যায়।')
        T['mid'] = X('₹8–12 लाख के फ़ंड पर ₹6 लाख तक एक साथ मिलते हैं; बाक़ी किस्तों में या एन्युटी से।', '₹8–12 লাখের তহবিলে ₹6 লাখ পর্যন্ত একসঙ্গে পাওয়া যায়; বাকিটা কিস্তিতে বা অ্যানুইটিতে।')
        T['big'] = X('एक साथ मिलने वाली रकम का 60% तक टैक्स-फ़्री है; पेंशन आपकी आय में जुड़कर टैक्स होती है।', 'একসঙ্গে পাওয়া টাকার 60% পর্যন্ত করমুক্ত; পেনশন আপনার আয়ের সঙ্গে যোগ হয়ে কর হয়।')
        script = r'''
        function calc() {
            var p = NG.val('amt'), i = NG.val('ret') / 1200, n = Math.max(0, Math.round(NG.val('ret_age') - NG.val('age'))) * 12, v = 0;
            for (var m = 0; m < n; m++) v = (v + p) * (1 + i);
            var a = Math.min(100, Math.max(20, NG.val('ann'))) / 100, inv = p * n;
            NG.setText('corp', inr(v)); NG.setText('lump', inr(v * (1 - a))); NG.setText('pen', inr(v * a * NG.val('ar') / 1200));
            NG.setText('inv', inr(inv)); bar(inv, Math.max(v - inv, 0));
            NG.setText('note', v <= 800000 ? T.small : (v <= 1200000 ? T.mid : T.big));
        }'''

    elif calc == 'apy':
        chart = {18: [42, 84, 126, 168, 210], 19: [46, 92, 138, 183, 228], 20: [50, 100, 150, 198, 248], 21: [54, 108, 162, 215, 269],
                 22: [59, 117, 177, 234, 292], 23: [64, 127, 192, 254, 318], 24: [70, 139, 208, 277, 346], 25: [76, 151, 226, 301, 376],
                 26: [82, 164, 246, 327, 409], 27: [90, 178, 268, 356, 446], 28: [97, 194, 292, 388, 485], 29: [106, 212, 318, 423, 529],
                 30: [116, 231, 347, 462, 577], 31: [126, 252, 379, 504, 630], 32: [138, 276, 414, 551, 689], 33: [151, 302, 453, 602, 752],
                 34: [165, 330, 495, 659, 824], 35: [181, 362, 543, 722, 902], 36: [198, 396, 594, 792, 990], 37: [218, 436, 654, 870, 1087],
                 38: [240, 480, 720, 957, 1196], 39: [264, 528, 792, 1054, 1318], 40: [291, 582, 873, 1164, 1454]}
        ages = [(str(a), X(f'{a} साल', f'{a} বছর')) for a in range(18, 41)]
        pens = [(str(k), X(f'₹{k:,} महीना', f'মাসে ₹{k:,}')) for k in (1000, 2000, 3000, 4000, 5000)]
        form = (select('age', X('आज आपकी उम्र', 'আপনার এখনকার বয়স'), ages, '30')
                + select('pen', X('60 की उम्र के बाद कितनी पेंशन चाहिए', '60 বছরের পরে কত পেনশন চান'), pens, '5000'))
        result = (kpis(X('आपको कितना जमा करना होगा', 'আপনাকে কত জমা দিতে হবে'), ('m', X('हर महीने जमा', 'প্রতি মাসে জমা')),
                       [('q', X('यानी साल भर में', 'মানে বছরে')), ('yrs', X('कितने साल जमा', 'কত বছর জমা'))])
                  + f'''
                                <div class="row g-2 mb-3"><div class="col-6"><div class="ng-kpi"><small>{X("कुल जमा करेंगे", "মোট জমা দেবেন")}</small><b id="tot">–</b></div></div>
                                <div class="col-6"><div class="ng-kpi"><small>{X("नॉमिनी को वापस", "নমিনি ফেরত পাবেন")}</small><b id="corp">–</b></div></div></div>''' + para('note'))
        T['chart'] = chart
        T['note'] = X('60 की उम्र से हर महीने {p} पेंशन, जीवनसाथी को भी उतनी ही, और दोनों के बाद नॉमिनी को {c}।', '60 বছর থেকে প্রতি মাসে {p} পেনশন, স্বামী/স্ত্রীও একই টাকা পাবেন, আর দুজনের পরে নমিনি পাবেন {c}।')
        script = r'''
        function calc() {
            var a = +document.getElementById('age').value, k = +document.getElementById('pen').value, m = T.chart[a][k / 1000 - 1], y = 60 - a;
            var corpus = k * 170;   // ₹1.7 lakh for every ₹1,000 of monthly pension
            NG.setText('m', inr(m)); NG.setText('q', inr(m * 12)); NG.setText('yrs', y + ' ' + T.yrs);
            NG.setText('tot', inr(m * 12 * y)); NG.setText('corp', inr(corpus));
            NG.setText('note', T.note.replace('{p}', inr(k)).replace('{c}', inr(corpus)));
        }'''
        T['yrs'] = L['yrs']

    elif calc == 'kvp':
        form = (field('amt', X('कितना पैसा लगाएँगे', 'কত টাকা রাখবেন'), 100000, 1000, 10000000, 100,
                      help=X('कम से कम ₹1,000, फिर ₹100 के गुणक में; ऊपर कोई सीमा नहीं।', 'কমপক্ষে ₹1,000, তারপর ₹100-এর গুণিতকে; ওপরে কোনো সীমা নেই।'))
                + pct('rate', L['rate'], 7.5, 5, 10, 0.1, X('अक्टूबर–दिसंबर 2026: 7.5% सालाना, पैसा 115 महीने में दोगुना।', 'অক্টোবর–ডিসেম্বর 2026: বছরে 7.5%, টাকা 115 মাসে দ্বিগুণ।')))
        result = (kpis(X('आपका किसान विकास पत्र', 'আপনার কিষাণ বিকাশ পত্র'), ('mat', X('मैच्योरिटी पर मिलेंगे', 'ম্যাচিওরিটিতে পাবেন')),
                       [('int', X('ब्याज की कमाई', 'সুদ থেকে আয়')), ('dur', X('पैसा दोगुना होने में', 'টাকা দ্বিগুণ হতে'))])
                  + barhtml(X('आपकी जमा', 'আপনার জমা'), L['interest']) + para('when'))
        T.update(when=X('आज लगाएँ तो पैसा लगभग {d} में दोगुना होकर मिलेगा।', 'আজ রাখলে টাকা মোটামুটি {d} সালে দ্বিগুণ হয়ে ফেরত পাবেন।'),
                 mo=X(['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
                      ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর']),
                 ym=X('{y} साल {m} महीने', '{y} বছর {m} মাস'))
        script = r'''
        function calc() {
            var P = NG.val('amt'), r = NG.val('rate') / 100, months = r ? Math.ceil(Math.log(2) / Math.log(1 + r) * 12) : 0;
            if (Math.abs(r - 0.075) < 1e-9) months = 115;   // the notified term for the current rate
            var d = new Date(); d.setMonth(d.getMonth() + months);
            NG.setText('mat', inr(P * 2)); NG.setText('int', inr(P)); bar(P, P);
            NG.setText('dur', T.ym.replace('{y}', Math.floor(months / 12)).replace('{m}', months % 12));
            NG.setText('when', T.when.replace('{d}', T.mo[d.getMonth()] + ' ' + d.getFullYear()));
        }'''

    elif calc == 'nsc':
        form = (field('amt', X('कितने का NSC ख़रीदेंगे', 'কত টাকার NSC কিনবেন'), 100000, 1000, 10000000, 100,
                      help=X('कम से कम ₹1,000; कोई ऊपरी सीमा नहीं। मियाद 5 साल।', 'কমপক্ষে ₹1,000; ওপরে কোনো সীমা নেই। মেয়াদ 5 বছর।'))
                + pct('rate', L['rate'], 7.7, 5, 10, 0.1, X('अक्टूबर–दिसंबर 2026 की दर 7.7%; ख़रीदते समय की दर पूरे 5 साल लागू रहती है।', 'অক্টোবর–ডিসেম্বর 2026-এর হার 7.7%; কেনার সময়ের হারই পুরো 5 বছর চলে।')))
        result = (kpis(X('5 साल बाद आपका NSC', '5 বছর পরে আপনার NSC'), ('mat', X('मैच्योरिटी पर मिलेंगे', 'ম্যাচিওরিটিতে পাবেন')),
                       [('inv', X('आपकी जमा', 'আপনার জমা')), ('int', X('कुल ब्याज', 'মোট সুদ'))])
                  + barhtml(X('आपकी जमा', 'আপনার জমা'), L['interest'])
                  + ytable([X('साल', 'বছর'), X('उस साल का ब्याज', 'সেই বছরের সুদ'), X('80C में दोबारा छूट?', '80C-তে আবার ছাড়?')]))
        T['yes'], T['no'] = X('हाँ (पुरानी व्यवस्था)', 'হ্যাঁ (পুরনো ব্যবস্থা)'), X('नहीं — टैक्स लगेगा', 'না — কর লাগবে')
        script = r'''
        function calc() {
            var P = NG.val('amt'), r = NG.val('rate') / 100, v = P, out = [];
            for (var y = 1; y <= 5; y++) { var it = v * r; v += it; out.push([y, inr(it), y < 5 ? T.yes : T.no]); }
            NG.setText('mat', inr(v)); NG.setText('inv', inr(P)); NG.setText('int', inr(v - P)); bar(P, v - P); rows(out);
        }'''

    elif calc == 'sgb':
        form = (field('g', X('आपके पास कितने ग्राम का बॉन्ड है', 'আপনার কত গ্রামের বন্ড আছে'), 10, 1, 4000, 1, prefix='', suffix=X(' ग्राम', ' গ্রাম'))
                + field('ip', X('ख़रीद का भाव (प्रति ग्राम)', 'কেনার দাম (প্রতি গ্রাম)'), 5000, 2500, 20000, 10,
                        help=X('बॉन्ड सर्टिफ़िकेट पर लिखा इश्यू प्राइस डालें।', 'বন্ড সার্টিফিকেটে লেখা ইস্যু প্রাইস বসান।'))
                + field('rp', X('भुनाते समय सोने का भाव (प्रति ग्राम)', 'ভাঙানোর সময় সোনার দাম (প্রতি গ্রাম)'), 13000, 2500, 40000, 10,
                        help=X('RBI पिछले 3 कारोबारी दिनों के IBJA के 999 सोने के औसत भाव से भुगतान करता है।', 'RBI আগের 3 কাজের দিনের IBJA-র 999 সোনার গড় দামে টাকা দেয়।'))
                + yrs('yrs', X('कितने साल रखा', 'কত বছর রেখেছেন'), 8, 5, 8))
        result = (kpis(X('आपके गोल्ड बॉन्ड का हिसाब', 'আপনার গোল্ড বন্ডের হিসেব'), ('tot', X('कुल मिलेगा (भुनाना + ब्याज)', 'মোট পাবেন (ভাঙানো + সুদ)')),
                       [('red', X('भुनाने पर', 'ভাঙালে')), ('int', X('2.5% ब्याज (कुल)', '2.5% সুদ (মোট)'))])
                  + barhtml(X('आपकी लागत', 'আপনার খরচ'), X('कुल फ़ायदा', 'মোট লাভ')) + para('gain'))
        T['gain'] = X('कुल फ़ायदा {g} — यानी लगाई रकम पर {p}%। हर छह महीने {h} ब्याज खाते में आता है।', 'মোট লাভ {g} — মানে লাগানো টাকার উপর {p}%। প্রতি ছ’মাসে {h} সুদ অ্যাকাউন্টে আসে।')
        script = r'''
        function calc() {
            var g = NG.val('g'), cost = g * NG.val('ip'), red = g * NG.val('rp'), y = NG.val('yrs'), it = cost * 0.025 * y, gain = red + it - cost;
            NG.setText('tot', inr(red + it)); NG.setText('red', inr(red)); NG.setText('int', inr(it)); bar(cost, Math.max(gain, 0));
            NG.setText('gain', T.gain.replace('{g}', inr(gain)).replace('{p}', (cost ? gain / cost * 100 : 0).toFixed(0)).replace('{h}', inr(cost * 0.0125)));
        }'''

    elif calc == 'mssc':
        form = (field('amt', X('कितना जमा किया', 'কত টাকা জমা করেছেন'), 200000, 1000, 200000, 100,
                      help=X('अधिकतम ₹2 लाख। नई जमा 31 मार्च 2025 के बाद बंद है; पुराने खाते 2 साल पूरे करते हैं।', 'সর্বোচ্চ ₹2 লাখ। 31 মার্চ 2025-এর পরে নতুন জমা বন্ধ; পুরনো অ্যাকাউন্ট 2 বছর পূর্ণ করে।'))
                + pct('rate', L['rate'], 7.5, 5, 10, 0.1))
        result = (kpis(X('2 साल बाद मिलेंगे', '2 বছর পরে পাবেন'), ('mat', X('मैच्योरिटी रकम', 'ম্যাচিওরিটির টাকা')),
                       [('inv', X('आपकी जमा', 'আপনার জমা')), ('int', X('ब्याज की कमाई', 'সুদ থেকে আয়'))])
                  + barhtml(X('आपकी जमा', 'আপনার জমা'), L['interest'])
                  + ytable([X('तिमाही', 'ত্রৈমাসিক'), X('ब्याज', 'সুদ'), X('खाते में रकम', 'অ্যাকাউন্টে টাকা')], 260))
        script = r'''
        function calc() {
            var P = Math.min(NG.val('amt'), 200000), r = NG.val('rate') / 400, v = P, out = [];
            for (var q = 1; q <= 8; q++) { var it = v * r; v += it; out.push([q, inr(it), inr(v)]); }
            NG.setText('mat', inr(v)); NG.setText('inv', inr(P)); NG.setText('int', inr(v - P)); bar(P, v - P); rows(out);
        }'''

    elif calc == 'td':
        # Rates and quarter can be passed in (p_td_hi/p_td_bn read them from the English page's rate-check line).
        rates = {int(k): v for k, v in (opt.get('rates') or {1: 6.9, 2: 7.0, 3: 7.1, 5: 7.5}).items()}
        qtr = opt.get('quarter') or X('अक्टूबर–दिसंबर 2026', 'অক্টোবর–ডিসেম্বর 2026')
        yl = X('साल', 'বছর')
        ten = [(str(n), f'{n} {yl} — {rates[n]:.1f}%' + (X(' (80C छूट)', ' (80C ছাড়)') if n == 5 else '')) for n in (1, 2, 3, 5)]
        form = (field('amt', X('कितना जमा करेंगे', 'কত টাকা রাখবেন'), 100000, 1000, 10000000, 100,
                      help=X('कम से कम ₹1,000; ऊपर कोई सीमा नहीं।', 'কমপক্ষে ₹1,000; ওপরে কোনো সীমা নেই।'))
                + select('ten', X(f'मियाद चुनें ({qtr} की दरें)', f'মেয়াদ বাছুন ({qtr}-এর হার)'), ten, '5'))
        result = (kpis(X('पोस्ट ऑफ़िस TD का हिसाब', 'পোস্ট অফিস TD-র হিসেব'), ('yr', X('हर साल ब्याज मिलेगा', 'প্রতি বছর সুদ পাবেন')),
                       [('tot', X('पूरी मियाद में ब्याज', 'পুরো মেয়াদে সুদ')), ('back', X('मियाद पूरी होने पर वापस', 'মেয়াদ শেষে ফেরত'))])
                  + para('eff'))
        T['rates'] = {str(n): r for n, r in rates.items()}
        T['eff'] = X('ब्याज हर तिमाही जुड़ता है पर साल में एक बार मिलता है, इसलिए {r}% की दर पर असल सालाना कमाई {e}% बनती है।', 'সুদ প্রতি তিন মাসে হিসেব হয় কিন্তু বছরে একবার দেওয়া হয়, তাই {r}% হারে আসল বার্ষিক আয় দাঁড়ায় {e}%।')
        script = r'''
        function calc() {
            // Compounded quarterly, paid out once a year (India Post method): yearly = P x [(1 + r/4)^4 - 1], rounded to the rupee.
            var P = NG.val('amt'), n = +document.getElementById('ten').value, r = T.rates[n] / 100, e = Math.pow(1 + r / 4, 4) - 1;
            var yearly = Math.round(P * e);
            NG.setText('yr', inr(yearly)); NG.setText('tot', inr(yearly * n)); NG.setText('back', inr(P));
            NG.setText('eff', T.eff.replace('{r}', (r * 100).toFixed(1)).replace('{e}', (e * 100).toFixed(2)));
        }'''

    elif calc == 'pmjjby':
        mon = [('436', X('जून, जुलाई या अगस्त', 'জুন, জুলাই বা আগস্ট')), ('342', X('सितंबर, अक्टूबर या नवंबर', 'সেপ্টেম্বর, অক্টোবর বা নভেম্বর')),
               ('228', X('दिसंबर, जनवरी या फ़रवरी', 'ডিসেম্বর, জানুয়ারি বা ফেব্রুয়ারি')), ('114', X('मार्च, अप्रैल या मई', 'মার্চ, এপ্রিল বা মে'))]
        form = (yrs('age', X('आपकी उम्र', 'আপনার বয়স'), 30, 18, 60)
                + select('mon', X('किस महीने जुड़ रहे हैं', 'কোন মাসে যোগ দিচ্ছেন'), mon, '436')
                + field('n', X('परिवार के कितने लोगों का बीमा', 'পরিবারের কতজনের বিমা'), 1, 1, 8, 1, prefix='', suffix=X(' लोग', ' জন')))
        result = (kpis(X('PMJJBY: आपका प्रीमियम', 'PMJJBY: আপনার প্রিমিয়াম'), ('prem', X('पहले साल का प्रीमियम', 'প্রথম বছরের প্রিমিয়াম')),
                       [('next', X('अगले साल से (हर साल)', 'পরের বছর থেকে (প্রতি বছর)')), ('cover', X('कुल जीवन बीमा कवर', 'মোট জীবন বিমা কভার'))])
                  + para('note'))
        T['ok'] = X('ऑटो-डेबिट 25 मई से 31 मई के बीच होता है। कवर 55 साल की उम्र तक चलता है। प्रति व्यक्ति रोज़ का ख़र्च सिर्फ़ ₹1.2।', 'অটো-ডেবিট হয় 25 থেকে 31 মে-র মধ্যে। কভার চলে 55 বছর বয়স পর্যন্ত। মাথাপিছু রোজকার খরচ মাত্র ₹1.2।')
        T['no'] = X('PMJJBY में 18 से 50 साल की उम्र में ही जुड़ सकते हैं। 50 से ऊपर हैं तो PMSBY (दुर्घटना बीमा) 70 साल तक मिलता है।', 'PMJJBY-তে 18 থেকে 50 বছর বয়সেই যোগ দেওয়া যায়। 50-এর বেশি হলে PMSBY (দুর্ঘটনা বিমা) 70 বছর পর্যন্ত পাওয়া যায়।')
        script = r'''
        function calc() {
            var a = NG.val('age'), n = Math.max(1, Math.round(NG.val('n'))), p = +document.getElementById('mon').value, ok = a >= 18 && a <= 50;
            NG.setText('prem', ok ? inr(p * n) : '—'); NG.setText('next', ok ? inr(436 * n) : '—'); NG.setText('cover', ok ? inr(200000 * n) : '—');
            NG.setText('note', ok ? T.ok : T.no);
        }'''

    elif calc == 'pmsby':
        form = (yrs('age', X('आपकी उम्र', 'আপনার বয়স'), 35, 18, 80)
                + field('n', X('परिवार के कितने लोगों का बीमा', 'পরিবারের কতজনের বিমা'), 2, 1, 8, 1, prefix='', suffix=X(' लोग', ' জন'))
                + check('both', X('साथ में PMJJBY (₹436, ₹2 लाख जीवन बीमा) भी लूँगा', 'সঙ্গে PMJJBY-ও (₹436, ₹2 লাখ জীবন বিমা) নেব'), False))
        result = (kpis(X('PMSBY: आपका ख़र्च और कवर', 'PMSBY: আপনার খরচ আর কভার'), ('prem', X('सालाना प्रीमियम (कुल)', 'বার্ষিক প্রিমিয়াম (মোট)')),
                       [('death', X('दुर्घटना में मृत्यु/पूरी विकलांगता', 'দুর্ঘটনায় মৃত্যু/পুরো অক্ষমতা')), ('part', X('आंशिक विकलांगता', 'আংশিক অক্ষমতা'))])
                  + para('note'))
        T['ok'] = X('हर सदस्य को ₹2 लाख का दुर्घटना कवर। प्रीमियम 1 जून से पहले बचत खाते से अपने-आप कटता है।', 'প্রত্যেক সদস্যের ₹2 লাখের দুর্ঘটনা কভার। প্রিমিয়াম 1 জুনের আগে সেভিংস অ্যাকাউন্ট থেকে নিজে থেকেই কাটে।')
        T['both'] = X('PMJJBY जोड़ने पर किसी भी कारण से मृत्यु पर ₹2 लाख और, दुर्घटना में मृत्यु पर कुल ₹4 लाख। (PMJJBY 50 की उम्र तक ही लिया जा सकता है।)', 'PMJJBY যোগ করলে যে কোনো কারণে মৃত্যুতে আরও ₹2 লাখ, দুর্ঘটনায় মৃত্যুতে মোট ₹4 লাখ। (PMJJBY নেওয়া যায় 50 বছর বয়স পর্যন্ত।)')
        T['no'] = X('PMSBY 18 से 70 साल की उम्र तक के लिए है।', 'PMSBY 18 থেকে 70 বছর বয়স পর্যন্ত।')
        script = r'''
        function calc() {
            var a = NG.val('age'), n = Math.max(1, Math.round(NG.val('n'))), both = document.getElementById('both').checked && a <= 50, ok = a >= 18 && a <= 70;
            NG.setText('prem', ok ? inr(n * (20 + (both ? 436 : 0))) : '—');
            NG.setText('death', ok ? inr(200000 + (both ? 200000 : 0)) : '—'); NG.setText('part', ok ? inr(100000) : '—');
            NG.setText('note', ok ? (both ? T.both : T.ok) : T.no);
        }'''

    elif calc == 'sb':
        form = (field('amt', X('खाते में औसतन कितना पैसा रहता है', 'অ্যাকাউন্টে গড়ে কত টাকা থাকে'), 100000, 1000, 50000000, 1000)
                + pct('rate', X('बचत खाते की ब्याज दर', 'সেভিংস অ্যাকাউন্টের সুদের হার'), opt.get('rate', 2.7), 2, 8, 0.05,
                      opt.get('help', X('बड़े सरकारी बैंक आम तौर पर 2.5–3% देते हैं; अपने बैंक की आज की दर डालें।', 'বড় সরকারি ব্যাংক সাধারণত 2.5–3% দেয়; আপনার ব্যাংকের আজকের হার বসান।')))
                + pct('fd', X('तुलना के लिए 1 साल की FD दर', 'তুলনার জন্য 1 বছরের FD হার'), opt.get('fd', 6.5), 3, 9, 0.05))
        result = (kpis(X('बचत खाते पर ब्याज', 'সেভিংস অ্যাকাউন্টে সুদ'), ('yr', X('साल भर में ब्याज', 'বছরে সুদ')),
                       [('q', X('हर तिमाही जुड़ेगा', 'প্রতি তিন মাসে যোগ হবে')), ('fdv', X('FD में रखते तो साल में', 'FD-তে রাখলে বছরে'))])
                  + para('diff') + para('tax'))
        T['diff'] = X('जो पैसा तुरंत नहीं चाहिए, उसे FD या ऑटो-स्वीप में रखें तो साल में लगभग {d} ज़्यादा मिल सकते हैं।', 'যে টাকা এখনই লাগবে না, সেটা FD বা অটো-সুইপে রাখলে বছরে মোটামুটি {d} বেশি পেতে পারেন।')
        T['tax1'] = X('पुरानी टैक्स व्यवस्था में बचत खाते का ₹10,000 तक का ब्याज 80TTA में टैक्स-फ़्री है (वरिष्ठ नागरिकों के लिए 80TTB में ₹50,000)। नई व्यवस्था में यह छूट नहीं है।', 'পুরনো কর ব্যবস্থায় সেভিংস অ্যাকাউন্টের ₹10,000 পর্যন্ত সুদ 80TTA-তে করমুক্ত (প্রবীণ নাগরিকদের 80TTB-তে ₹50,000)। নতুন ব্যবস্থায় এই ছাড় নেই।')
        script = r'''
        function calc() {
            var P = NG.val('amt'), y = P * NG.val('rate') / 100, f = P * (Math.pow(1 + NG.val('fd') / 400, 4) - 1);
            NG.setText('yr', inr(y)); NG.setText('q', inr(y / 4)); NG.setText('fdv', inr(f));
            NG.setText('diff', f > y ? T.diff.replace('{d}', inr(f - y)) : ''); NG.setText('tax', T.tax1);
        }'''
    else:
        raise ValueError(calc)

    if picks:
        form = _picks(picks[0], picks[1], lang) + form
        script += PICK_JS
    head = '        var T = ' + json.dumps(T, ensure_ascii=False) + ';' + HELPERS
    return form, result, head + script + '\n        NG.bind(calc);'
