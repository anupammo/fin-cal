"""Tax-season pages (Jan–Mar 2027 push), each in English, Hindi and Bengali:
rent receipt generator, advance tax calculator, old vs new regime break-even calculator.

    cd tools/page-generator && NG_DATE=2026-12-21 python3 p_taxseason.py
"""
import json
from base import field, select, check, page
import tax_blocks

ALL = ['en', 'hi', 'bn']
IMG = 'https://nivesguru.in/res/meta/{}.png'


def L(lang, en, hi, bn):
    return {'en': en, 'hi': hi, 'bn': bn}[lang]


def pre(lang):
    """Link prefix for this language (English pages use relative links)."""
    return '' if lang == 'en' else f'/{lang}/'


def text_field(id, label, placeholder='', help=''):
    hp = f'\n            <div class="form-text">{help}</div>' if help else ''
    return f'''        <div class="mb-3">
            <label class="form-label" for="{id}">{label}</label>
            <input type="text" class="form-control" id="{id}" placeholder="{placeholder}" autocomplete="off" maxlength="80">{hp}
        </div>
'''


AGE = {
    'en': [('normal', 'Below 60 years'), ('senior', '60 to 79 years'), ('super', '80 years and above')],
    'hi': [('normal', '60 वर्ष से कम'), ('senior', '60 से 79 वर्ष'), ('super', '80 वर्ष या अधिक')],
    'bn': [('normal', '60 বছরের কম'), ('senior', '60 থেকে 79 বছর'), ('super', '80 বছর বা তার বেশি')],
}

# ----------------------------------------------------------------------------------------------
# 1. Rent receipt generator
# ----------------------------------------------------------------------------------------------
MONTHS = {
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    'hi': ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
    'bn': ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর'],
}
RS = {  # receipt wording, filled in by the script
    'en': dict(title='RENT RECEIPT', no='Receipt no.', date='Date',
               body='Received a sum of <b>{amt}</b> ({words}) from <b>{tenant}</b> towards the rent of the property at <b>{addr}</b> for the month of <b>{month}</b>, paid by {mode}.',
               landlord='Landlord', pan='Landlord PAN', sign='Signature of landlord', stamp='Revenue stamp ₹1',
               modes={'upi': 'UPI / bank transfer', 'cash': 'cash', 'cheque': 'cheque'}),
    'hi': dict(title='किराया रसीद', no='रसीद नं.', date='तारीख़',
               body='मैंने <b>{tenant}</b> से <b>{addr}</b> स्थित मकान के <b>{month}</b> महीने के किराए के रूप में <b>{amt}</b> प्राप्त किए। भुगतान का तरीक़ा: {mode}।',
               landlord='मकान मालिक', pan='मकान मालिक का PAN', sign='मकान मालिक के हस्ताक्षर', stamp='रेवेन्यू स्टैम्प ₹1',
               modes={'upi': 'UPI / बैंक ट्रांसफ़र', 'cash': 'नकद', 'cheque': 'चेक'}),
    'bn': dict(title='ভাড়ার রসিদ', no='রসিদ নং', date='তারিখ',
               body='আমি <b>{tenant}</b>-এর কাছ থেকে <b>{addr}</b>-এ অবস্থিত বাড়ির <b>{month}</b> মাসের ভাড়া বাবদ <b>{amt}</b> পেয়েছি। পেমেন্টের মাধ্যম: {mode}।',
               landlord='বাড়িওয়ালা', pan='বাড়িওয়ালার PAN', sign='বাড়িওয়ালার স্বাক্ষর', stamp='রেভিনিউ স্ট্যাম্প ₹1',
               modes={'upi': 'UPI / ব্যাংক ট্রান্সফার', 'cash': 'নগদ', 'cheque': 'চেক'}),
}


def rent_page(lang):
    p = pre(lang)
    month_opts = [(f'{y}-{m}', f'{MONTHS[lang][m - 1]} {y}') for y, m in
                  [(2026, m) for m in range(1, 13)] + [(2027, m) for m in range(1, 4)]]
    rlang_opts = [('en', 'English'), (lang, {'hi': 'हिंदी', 'bn': 'বাংলা'}[lang])] if lang != 'en' else None
    form = (text_field('tenant', L(lang, 'Tenant name (you)', 'किराएदार का नाम (आप)', 'ভাড়াটের নাম (আপনি)'))
            + text_field('landlord', L(lang, 'Landlord name', 'मकान मालिक का नाम', 'বাড়িওয়ালার নাম'))
            + text_field('addr', L(lang, 'Rented house address', 'किराए के मकान का पता', 'ভাড়া বাড়ির ঠিকানা'),
                         L(lang, 'Flat 12, MG Road, Pune', 'फ़्लैट 12, एमजी रोड, लखनऊ', 'ফ্ল্যাট 12, লেক রোড, কলকাতা'))
            + field('rent', L(lang, 'Monthly rent', 'महीने का किराया', 'মাসিক ভাড়া'), 20000, 1000, 150000, 500)
            + select('from', L(lang, 'First month', 'पहला महीना', 'প্রথম মাস'), month_opts, '2026-4')
            + select('count', L(lang, 'Number of receipts', 'कितनी रसीदें', 'কতগুলো রসিদ'),
                     [(str(i), str(i)) for i in range(1, 13)], '12')
            + select('mode', L(lang, 'Paid by', 'भुगतान का तरीक़ा', 'কীভাবে দিয়েছেন'),
                     [(k, v) for k, v in RS[lang]['modes'].items()], 'upi')
            + field('day', L(lang, 'Rent paid on day', 'किराया हर महीने किस तारीख़ को दिया', 'মাসের কত তারিখে ভাড়া দেন'), 5, 1, 28, 1, prefix='', slider=False)
            + (select('rlang', L(lang, '', 'रसीद की भाषा', 'রসিদের ভাষা'), rlang_opts, 'en') if rlang_opts else '')
            + f'''        <p class="small text-muted mb-0">{L(lang,
                'Nothing you type is sent or saved: the receipts are made on your phone or computer.',
                'आप जो भी लिखते हैं, वह कहीं भेजा या सेव नहीं होता: रसीदें आपके फ़ोन या कंप्यूटर पर ही बनती हैं।',
                'আপনি যা লেখেন তা কোথাও পাঠানো বা সেভ হয় না: রসিদ আপনার ফোন বা কম্পিউটারেই তৈরি হয়।')}</p>
''')
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Your rent receipts', 'आपकी किराया रसीदें', 'আপনার ভাড়ার রসিদ')}</h2>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Total rent', 'कुल किराया', 'মোট ভাড়া')}</small><b id="total">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Receipts', 'रसीदें', 'রসিদ')}</small><b id="nrec">–</b></div></div>
                                </div>
                                <ul class="small mb-3" id="notes"></ul>
                                <button type="button" class="btn btn-primary rounded-pill px-4 mb-3" id="printRec">{L(lang, 'Print / save receipts as PDF', 'रसीदें प्रिंट करें / PDF सेव करें', 'রসিদ প্রিন্ট / PDF সেভ করুন')}</button>
                                <div id="receipts" class="ng-receipts"></div>'''
    S = dict(months={'en': MONTHS['en'], lang: MONTHS[lang]}, rs={'en': RS['en'], lang: RS[lang]}, lang=lang,
             blank='____________',
             pan_need=L(lang, 'Rent for the year is above ₹1 lakh, so your employer will ask for the landlord\'s PAN. Write it on the receipts by hand.',
                        'साल का किराया ₹1 लाख से ज़्यादा है, इसलिए कंपनी मकान मालिक का PAN माँगेगी। इसे रसीदों पर हाथ से लिख दें।',
                        'বছরের ভাড়া ₹1 লাখের বেশি, তাই অফিস বাড়িওয়ালার PAN চাইবে। রসিদে সেটা হাতে লিখে দিন।'),
             pan_ok=L(lang, 'Rent for the year is ₹1 lakh or less: the landlord\'s PAN is not needed.',
                      'साल का किराया ₹1 लाख या कम है: मकान मालिक का PAN ज़रूरी नहीं।',
                      'বছরের ভাড়া ₹1 লাখ বা তার কম: বাড়িওয়ালার PAN লাগবে না।'),
             stamp=L(lang, 'Cash rent above ₹5,000: many employers ask for a ₹1 revenue stamp signed across by the landlord.',
                     '₹5,000 से ज़्यादा नकद किराया: कई कंपनियाँ ₹1 का रेवेन्यू स्टैम्प माँगती हैं, जिस पर मकान मालिक हस्ताक्षर करें।',
                     '₹5,000-এর বেশি নগদ ভাড়া: অনেক অফিস ₹1-এর রেভিনিউ স্ট্যাম্প চায়, যার ওপর বাড়িওয়ালা সই করবেন।'),
             tds=L(lang, 'Rent above ₹50,000 a month: you must deduct 2% TDS (Section 194-IB) and file Form 26QC.',
                   '₹50,000 महीने से ज़्यादा किराया: आपको 2% TDS (धारा 194-IB) काटकर फ़ॉर्म 26QC भरना होगा।',
                   'মাসে ₹50,000-এর বেশি ভাড়া: আপনাকে 2% TDS (ধারা 194-IB) কেটে ফর্ম 26QC জমা দিতে হবে।'),
             hra=L(lang, 'HRA exemption works only in the old tax regime. <a href="hra-calculator">Work out your HRA exemption</a>.',
                   'HRA छूट सिर्फ़ पुरानी कर व्यवस्था में मिलती है। <a href="/hi/hra-calculator">अपनी HRA छूट निकालें</a>।',
                   'HRA ছাড় শুধু পুরনো কর ব্যবস্থায় পাওয়া যায়। <a href="/bn/hra-calculator">আপনার HRA ছাড় হিসেব করুন</a>।'))
    script = 'var S = ' + json.dumps(S, ensure_ascii=False) + ';\n' + r'''        function words(n) {
            var a = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve',
                'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen'];
            var t = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety'];
            function two(x) { return x < 20 ? a[x] : t[Math.floor(x / 10)] + (x % 10 ? '-' + a[x % 10] : ''); }
            function three(x) { return (x >= 100 ? a[Math.floor(x / 100)] + ' Hundred' + (x % 100 ? ' ' : '') : '') + (x % 100 ? two(x % 100) : ''); }
            n = Math.round(n); if (!n) return 'Zero';
            var out = [], cr = Math.floor(n / 1e7), lk = Math.floor(n / 1e5) % 100, th = Math.floor(n / 1e3) % 100, rest = n % 1000;
            if (cr) out.push(three(cr) + ' Crore'); if (lk) out.push(two(lk) + ' Lakh'); if (th) out.push(two(th) + ' Thousand'); if (rest) out.push(three(rest));
            return out.join(' ');
        }
        function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
        function v(id) { var e = document.getElementById(id); return e ? e.value.trim() : ''; }
        function calc() {
            var rent = NG.val('rent'), n = parseInt(v('count'), 10) || 12, mode = v('mode');
            var rl = v('rlang') || S.lang, R = S.rs[rl], M = S.months[rl];
            var day = Math.min(28, Math.max(1, Math.round(NG.val('day')) || 1));
            var p = v('from').split('-'), y = +p[0], m = +p[1];
            var tenant = esc(v('tenant')) || S.blank, landlord = esc(v('landlord')) || S.blank, addr = esc(v('addr')) || S.blank;
            var amt = NG.inr(rent), html = '';
            for (var i = 0; i < n; i++) {
                var mm = (m - 1 + i) % 12, yy = y + Math.floor((m - 1 + i) / 12);
                var month = M[mm] + ' ' + yy, date = day + ' ' + M[mm] + ' ' + yy;
                var body = R.body.replace('{amt}', amt).replace('{words}', 'Rupees ' + words(rent) + ' only')
                    .replace('{tenant}', tenant).replace('{addr}', addr).replace('{month}', month).replace('{mode}', R.modes[mode]);
                html += '<div class="ng-receipt"><div class="d-flex justify-content-between small"><span>' + R.no + ' ' + (i + 1) +
                    '</span><span>' + R.date + ': ' + date + '</span></div><h3 class="h6 text-center my-2">' + R.title + '</h3><p>' + body + '</p>' +
                    '<div class="d-flex justify-content-between align-items-end gap-3 small"><div>' + R.landlord + ': <b>' + landlord + '</b><br>' +
                    R.pan + ': ' + S.blank + '</div>' + (mode === 'cash' && rent > 5000 ? '<div class="ng-stamp">' + R.stamp + '</div>' : '') +
                    '<div class="text-end"><br>' + R.sign + '</div></div></div>';
            }
            NG.setHTML('receipts', html);
            NG.setText('total', NG.inr(rent * n)); NG.setText('nrec', String(n));
            var notes = [rent * 12 > 100000 ? S.pan_need : S.pan_ok];
            if (mode === 'cash' && rent > 5000) notes.push(S.stamp);
            if (rent > 50000) notes.push(S.tds);
            notes.push(S.hra);
            NG.setHTML('notes', notes.map(function (x) { return '<li>' + x + '</li>'; }).join(''));
        }
        document.getElementById('printRec').addEventListener('click', function () {
            var box = document.createElement('div'); box.id = 'ngPrintBox';
            box.innerHTML = document.getElementById('receipts').innerHTML;
            document.body.appendChild(box); document.body.classList.add('ng-print-receipts');
            var done = function () { document.body.classList.remove('ng-print-receipts'); if (box.parentNode) box.parentNode.removeChild(box); window.removeEventListener('afterprint', done); };
            window.addEventListener('afterprint', done); window.print(); setTimeout(done, 1000);
        });
        NG.bind(calc);'''
    extra_head = '''    <style>
        .ng-receipt { border: 1px dashed #9aa4b2; border-radius: 10px; padding: 14px 16px; margin-bottom: 12px; background: #fff; color: #1d1d1f; font-size: .92rem; }
        .ng-receipt p { margin: 0 0 10px; }
        .ng-stamp { border: 1px solid #9aa4b2; padding: 6px; width: 74px; height: 74px; font-size: .7rem; text-align: center; display: flex; align-items: center; }
        @media print {
            body.ng-print-receipts > *:not(#ngPrintBox) { display: none !important; }
            #ngPrintBox .ng-receipt { break-inside: avoid; margin-bottom: 18px; }
        }
        @media screen {
            #ngPrintBox { display: none; }
        }
    </style>
'''
    content = RENT_CONTENT[lang]
    return dict(
        lang=lang, alternates=ALL, slug='rent-receipt-generator', image=IMG.format('rent-receipt-generator'),
        title=L(lang, 'Rent Receipt Generator for HRA (FY 2026-27): Free PDF | Nivesguru',
                'किराया रसीद जनरेटर: HRA के लिए मुफ़्त रेंट रसीद PDF (FY 2026-27) | Nivesguru',
                'ভাড়ার রসিদ জেনারেটর: HRA-র জন্য ফ্রি রেন্ট রসিদ PDF (FY 2026-27) | Nivesguru'),
        description=L(lang, 'Make 12 monthly rent receipts for HRA proof in one minute. Free, printable, PDF-ready. Covers landlord PAN, revenue stamp and 194-IB TDS rules for FY 2026-27.',
                      'HRA प्रूफ़ के लिए 12 महीनों की किराया रसीदें एक मिनट में बनाएँ। मुफ़्त, प्रिंट और PDF के लिए तैयार। मकान मालिक का PAN, रेवेन्यू स्टैम्प और TDS के नियम भी।',
                      'HRA প্রমাণের জন্য 12 মাসের ভাড়ার রসিদ এক মিনিটে বানান। ফ্রি, প্রিন্ট ও PDF-এর জন্য তৈরি। বাড়িওয়ালার PAN, রেভিনিউ স্ট্যাম্প আর TDS-এর নিয়মও।'),
        app_name=L(lang, 'Rent Receipt Generator', 'किराया रसीद जनरेटर', 'ভাড়ার রসিদ জেনারেটর'),
        h1=L(lang, 'Rent Receipt Generator for HRA (FY 2026-27)', 'किराया रसीद जनरेटर – HRA क्लेम के लिए (FY 2026-27)', 'ভাড়ার রসিদ জেনারেটর – HRA ক্লেমের জন্য (FY 2026-27)'),
        crumb=L(lang, 'Rent Receipt Generator', 'किराया रसीद जनरेटर', 'ভাড়ার রসিদ জেনারেটর'),
        tagline=L(lang, '12 monthly receipts · print or save as PDF · landlord PAN and revenue stamp rules · nothing is uploaded',
                  '12 महीनों की रसीदें · प्रिंट या PDF · PAN और रेवेन्यू स्टैम्प के नियम · कुछ भी अपलोड नहीं होता',
                  '12 মাসের রসিদ · প্রিন্ট বা PDF · PAN আর রেভিনিউ স্ট্যাম্পের নিয়ম · কিছুই আপলোড হয় না'),
        basis=L(lang, 'Rules as applicable for FY 2026-27', 'FY 2026-27 के नियमों के अनुसार', 'FY 2026-27-এর নিয়ম অনুযায়ী'),
        extra_head=extra_head, form=form, result=result, script=script, content=content, faqs=RENT_FAQ[lang])


RENT_CONTENT = {
    'en': '''                    <h2>How to make rent receipts for HRA</h2>
                    <p>Fill in your name, your landlord's name, the address and the monthly rent. Choose the first month
                        (April 2026 for the full FY 2026-27) and how many receipts you need. The receipts appear on the right;
                        tap <b>Print / save receipts as PDF</b> and choose "Save as PDF" in the print window. Then get each
                        receipt signed by your landlord and submit it to your employer with your investment proofs.</p>
                    <p>Most employers collect rent receipts in <b>January and February</b>. If you miss the deadline, the
                        company deducts TDS as if you had no HRA, and you can still claim the exemption when you file your
                        return (keep the receipts and rent agreement safe in case the tax department asks).</p>

                    <h2>What a valid rent receipt must show</h2>
                    <ul>
                        <li>Tenant's name and landlord's name</li>
                        <li>Address of the rented house</li>
                        <li>Rent amount and the month it is for</li>
                        <li>Date and mode of payment (UPI, bank transfer, cheque or cash)</li>
                        <li>Landlord's signature, and the landlord's <b>PAN if the rent for the year is above ₹1 lakh</b>
                            (₹8,334 or more a month)</li>
                        <li>A ₹1 revenue stamp signed across by the landlord, if a cash payment is above ₹5,000 (employers
                            usually ask for it)</li>
                    </ul>
                    <p>Pay rent by UPI or bank transfer where you can: the bank record backs up the receipts if your claim
                        is ever questioned.</p>

                    <h2>Does HRA still save tax?</h2>
                    <p>Only in the <b>old tax regime</b>. The new regime, which is the default, does not allow the HRA exemption
                        at all. Before collecting receipts, check which regime is cheaper for you with the
                        <a href="old-vs-new-tax-regime-calculator">old vs new regime calculator</a>. If you stay in the old
                        regime, the exempt part of your HRA is the lowest of: the HRA you receive, rent paid minus 10% of
                        salary, and 50% of salary (metro cities) or 40% (other cities). The
                        <a href="hra-calculator">HRA calculator</a> works this out.</p>

                    <h2>Example</h2>
                    <p>Suppose Priya pays ₹20,000 a month in rent in Pune by UPI from April 2026 to March 2027. She needs 12
                        receipts for ₹2,40,000 in all. Because the yearly rent is above ₹1 lakh, her employer will ask for her
                        landlord's PAN; no revenue stamp is needed because she pays by UPI.</p>

                    <h2>Rent paid to parents, and other special cases</h2>
                    <ul>
                        <li><b>Paying rent to parents:</b> allowed if the house belongs to them, you really pay the rent (ideally
                            by bank transfer) and they show it as income in their tax return.</li>
                        <li><b>Rent to your spouse:</b> generally not accepted, because spouses usually share the home.</li>
                        <li><b>No HRA in salary:</b> self-employed people, and employees who get no HRA, can claim Section 80GG
                            (up to ₹5,000 a month) in the old regime.</li>
                        <li><b>Rent above ₹50,000 a month:</b> the tenant must deduct 2% TDS under Section 194-IB and file Form
                            26QC.</li>
                    </ul>
                    <p class="small">Section numbers are those of the Income-tax Act, 1961; the Income-tax Act, 2025, in force
                        from 1 April 2026, renumbers them but keeps the same rules.</p>

                    <h2>Related calculators</h2>
                    <p><a href="hra-calculator">HRA exemption calculator</a> · <a href="old-vs-new-tax-regime-calculator">Old vs new regime calculator</a> ·
                        <a href="80c-tax-saving-calculator">80C tax-saving planner</a> · <a href="income-tax-calculator">Income tax calculator</a> ·
                        <a href="advance-tax-calculator">Advance tax calculator</a></p>
''',
    'hi': '''                    <h2>HRA के लिए किराया रसीद कैसे बनाएँ</h2>
                    <p>अपना नाम, मकान मालिक का नाम, पता और महीने का किराया भरें। पहला महीना चुनें (पूरे FY 2026-27 के लिए
                        अप्रैल 2026) और कितनी रसीदें चाहिए। रसीदें तुरंत बन जाती हैं; <b>रसीदें प्रिंट करें / PDF सेव करें</b>
                        दबाएँ और प्रिंट विंडो में "Save as PDF" चुनें। फिर हर रसीद पर मकान मालिक के हस्ताक्षर लेकर अपने
                        इन्वेस्टमेंट प्रूफ़ के साथ कंपनी में जमा कर दें।</p>
                    <p>ज़्यादातर कंपनियाँ <b>जनवरी-फ़रवरी</b> में रसीदें माँगती हैं। अगर समय निकल गया, तो कंपनी HRA छूट के बिना
                        TDS काटेगी, लेकिन रिटर्न भरते समय आप छूट फिर भी ले सकते हैं। रसीदें और रेंट एग्रीमेंट सँभालकर रखें।
                        कई कंपनियाँ अंग्रेज़ी रसीद चाहती हैं, इसलिए रसीद की भाषा पहले से English रखी गई है; ज़रूरत हो तो हिंदी चुनें।</p>

                    <h2>सही किराया रसीद में क्या-क्या होना चाहिए</h2>
                    <ul>
                        <li>किराएदार और मकान मालिक का नाम</li>
                        <li>किराए के मकान का पता</li>
                        <li>किराए की रकम और किस महीने का किराया है</li>
                        <li>भुगतान की तारीख़ और तरीक़ा (UPI, बैंक ट्रांसफ़र, चेक या नकद)</li>
                        <li>मकान मालिक के हस्ताक्षर, और <b>साल का किराया ₹1 लाख से ज़्यादा हो तो मकान मालिक का PAN</b>
                            (यानी ₹8,334 या उससे ज़्यादा महीना)</li>
                        <li>₹5,000 से ज़्यादा नकद भुगतान पर ₹1 का रेवेन्यू स्टैम्प, जिस पर मकान मालिक हस्ताक्षर करें
                            (कंपनियाँ अक्सर माँगती हैं)</li>
                    </ul>
                    <p>हो सके तो किराया UPI या बैंक से दें: अगर कभी सवाल उठे, तो बैंक का रिकॉर्ड आपकी रसीदों को सही साबित करता है।</p>

                    <h2>क्या HRA से अब भी टैक्स बचता है?</h2>
                    <p>सिर्फ़ <b>पुरानी कर व्यवस्था</b> में। नई व्यवस्था, जो डिफ़ॉल्ट है, में HRA छूट बिल्कुल नहीं मिलती। रसीदें
                        जुटाने से पहले <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई व्यवस्था कैलकुलेटर</a> से देख लें कि
                        आपके लिए कौन-सी सस्ती है। पुरानी व्यवस्था में HRA का छूट वाला हिस्सा इन तीनों में सबसे कम होता है: मिला HRA,
                        दिया गया किराया घटा वेतन का 10%, और वेतन का 50% (मेट्रो शहर) या 40% (बाक़ी शहर)।
                        <a href="/hi/hra-calculator">HRA कैलकुलेटर</a> यह हिसाब कर देता है।</p>

                    <h2>उदाहरण</h2>
                    <p>मान लीजिए रवि लखनऊ में ₹15,000 महीना किराया अप्रैल 2026 से मार्च 2027 तक UPI से देते हैं। उन्हें कुल
                        ₹1,80,000 की 12 रसीदें चाहिए। साल का किराया ₹1 लाख से ज़्यादा है, इसलिए कंपनी मकान मालिक का PAN माँगेगी;
                        UPI से भुगतान है, तो रेवेन्यू स्टैम्प की ज़रूरत नहीं।</p>

                    <h2>माता-पिता को किराया और दूसरे ख़ास मामले</h2>
                    <ul>
                        <li><b>माता-पिता को किराया:</b> चल सकता है, अगर मकान उनके नाम है, आप सच में किराया देते हैं (बेहतर है बैंक
                            से) और वे इसे अपने रिटर्न में आय दिखाते हैं।</li>
                        <li><b>पति या पत्नी को किराया:</b> आम तौर पर मान्य नहीं, क्योंकि घर साझा माना जाता है।</li>
                        <li><b>वेतन में HRA नहीं मिलता:</b> स्वरोज़गार वाले और बिना HRA वाले कर्मचारी पुरानी व्यवस्था में धारा 80GG
                            (₹5,000 महीने तक) ले सकते हैं।</li>
                        <li><b>₹50,000 महीने से ज़्यादा किराया:</b> किराएदार को धारा 194-IB में 2% TDS काटकर फ़ॉर्म 26QC भरना होता है।</li>
                    </ul>
                    <p class="small">धाराओं के नंबर पुराने इनकम-टैक्स एक्ट, 1961 के हैं; 1 अप्रैल 2026 से लागू इनकम-टैक्स एक्ट, 2025
                        इनके नंबर बदलता है, नियम वही रखता है।</p>

                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p><a href="/hi/hra-calculator">HRA छूट कैलकुलेटर</a> · <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई व्यवस्था</a> ·
                        <a href="/hi/80c-tax-saving-calculator">80C टैक्स बचत प्लानर</a> · <a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a> ·
                        <a href="/hi/advance-tax-calculator">एडवांस टैक्स कैलकुलेटर</a></p>
''',
    'bn': '''                    <h2>HRA-র জন্য ভাড়ার রসিদ কীভাবে বানাবেন</h2>
                    <p>আপনার নাম, বাড়িওয়ালার নাম, ঠিকানা আর মাসিক ভাড়া লিখুন। প্রথম মাস বেছে নিন (পুরো FY 2026-27-এর জন্য
                        এপ্রিল 2026) আর কতগুলো রসিদ লাগবে। রসিদ সঙ্গে সঙ্গে তৈরি হয়ে যায়; <b>রসিদ প্রিন্ট / PDF সেভ করুন</b>
                        টিপে প্রিন্ট উইন্ডোতে "Save as PDF" বাছুন। তারপর প্রতিটা রসিদে বাড়িওয়ালার সই নিয়ে ইনভেস্টমেন্ট প্রুফের
                        সঙ্গে অফিসে জমা দিন।</p>
                    <p>বেশিরভাগ অফিস <b>জানুয়ারি-ফেব্রুয়ারিতে</b> রসিদ চায়। সময় পেরিয়ে গেলে অফিস HRA ছাড় ছাড়াই TDS কাটবে, তবে
                        রিটার্ন জমার সময় ছাড়টা নিতে পারবেন। রসিদ আর ভাড়ার চুক্তি যত্ন করে রাখুন। অনেক অফিস ইংরেজি রসিদ চায়, তাই
                        রসিদের ভাষা আগে থেকে English রাখা আছে; দরকার হলে বাংলা বেছে নিন।</p>

                    <h2>ঠিকঠাক ভাড়ার রসিদে কী কী থাকা চাই</h2>
                    <ul>
                        <li>ভাড়াটে আর বাড়িওয়ালার নাম</li>
                        <li>ভাড়া বাড়ির ঠিকানা</li>
                        <li>ভাড়ার পরিমাণ আর কোন মাসের ভাড়া</li>
                        <li>পেমেন্টের তারিখ আর মাধ্যম (UPI, ব্যাংক ট্রান্সফার, চেক বা নগদ)</li>
                        <li>বাড়িওয়ালার সই, আর <b>বছরের ভাড়া ₹1 লাখের বেশি হলে বাড়িওয়ালার PAN</b> (মানে মাসে ₹8,334 বা তার বেশি)</li>
                        <li>₹5,000-এর বেশি নগদ পেমেন্টে ₹1-এর রেভিনিউ স্ট্যাম্প, যার ওপর বাড়িওয়ালা সই করবেন (অফিস প্রায়ই চায়)</li>
                    </ul>
                    <p>পারলে ভাড়া UPI বা ব্যাংকে দিন: কখনও প্রশ্ন উঠলে ব্যাংকের রেকর্ডই আপনার রসিদকে সমর্থন করবে।</p>

                    <h2>HRA দিয়ে কি এখনও কর বাঁচে?</h2>
                    <p>শুধু <b>পুরনো কর ব্যবস্থায়</b>। নতুন ব্যবস্থায়, যেটা ডিফল্ট, HRA ছাড় একেবারেই নেই। রসিদ জোগাড়ের আগে
                        <a href="/bn/old-vs-new-tax-regime-calculator">পুরনো বনাম নতুন ব্যবস্থা ক্যালকুলেটরে</a> দেখে নিন আপনার জন্য কোনটা
                        সস্তা। পুরনো ব্যবস্থায় HRA-র ছাড়যোগ্য অংশ এই তিনটের মধ্যে সবচেয়ে কম: পাওয়া HRA, দেওয়া ভাড়া বাদ মাইনের
                        10%, আর মাইনের 50% (মেট্রো শহর) বা 40% (অন্য শহর)। <a href="/bn/hra-calculator">HRA ক্যালকুলেটর</a> হিসেবটা
                        করে দেয়।</p>

                    <h2>উদাহরণ</h2>
                    <p>ধরা যাক, সুমন কলকাতায় মাসে ₹12,000 ভাড়া এপ্রিল 2026 থেকে মার্চ 2027 পর্যন্ত UPI-তে দেন। তাঁর মোট
                        ₹1,44,000-এর 12টা রসিদ লাগবে। বছরের ভাড়া ₹1 লাখের বেশি, তাই অফিস বাড়িওয়ালার PAN চাইবে; UPI-তে পেমেন্ট
                        বলে রেভিনিউ স্ট্যাম্প লাগবে না।</p>

                    <h2>বাবা-মাকে ভাড়া আর অন্য বিশেষ ক্ষেত্র</h2>
                    <ul>
                        <li><b>বাবা-মাকে ভাড়া:</b> চলে, যদি বাড়ি তাঁদের নামে হয়, আপনি সত্যিই ভাড়া দেন (ভালো হয় ব্যাংকে) আর তাঁরা
                            নিজেদের রিটার্নে সেটা আয় হিসেবে দেখান।</li>
                        <li><b>স্বামী বা স্ত্রীকে ভাড়া:</b> সাধারণত মানা হয় না, কারণ বাড়ি একসঙ্গেই ধরা হয়।</li>
                        <li><b>মাইনেতে HRA নেই:</b> স্বনিযুক্ত আর HRA-হীন কর্মীরা পুরনো ব্যবস্থায় ধারা 80GG (মাসে ₹5,000 পর্যন্ত) নিতে পারেন।</li>
                        <li><b>মাসে ₹50,000-এর বেশি ভাড়া:</b> ভাড়াটেকে ধারা 194-IB-তে 2% TDS কেটে ফর্ম 26QC জমা দিতে হয়।</li>
                    </ul>
                    <p class="small">ধারার নম্বরগুলো পুরনো আয়কর আইন, 1961-এর; 1 এপ্রিল 2026 থেকে চালু আয়কর আইন, 2025 নম্বর বদলেছে,
                        নিয়ম একই রেখেছে।</p>

                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p><a href="/bn/hra-calculator">HRA ছাড় ক্যালকুলেটর</a> · <a href="/bn/old-vs-new-tax-regime-calculator">পুরনো বনাম নতুন ব্যবস্থা</a> ·
                        <a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটর</a> · <a href="/bn/advance-tax-calculator">অ্যাডভান্স ট্যাক্স ক্যালকুলেটর</a> ·
                        <a href="/bn/salary-calculator">ইন-হ্যান্ড স্যালারি ক্যালকুলেটর</a></p>
''',
}

RENT_FAQ = {
    'en': [
        ('Is the landlord\'s PAN mandatory on rent receipts?',
         'Only if the rent you pay in the year is more than ₹1 lakh (about ₹8,334 a month or more). Below that, receipts without PAN are enough. If the landlord has no PAN, employers usually ask for a signed declaration from the landlord.'),
        ('Is a revenue stamp needed on a rent receipt?',
         'Employers usually ask for a ₹1 revenue stamp, signed across by the landlord, when rent above ₹5,000 is paid in cash. For UPI, bank transfer or cheque payments a stamp is not needed.'),
        ('Can I claim HRA in the new tax regime?',
         'No. The HRA exemption is available only in the old tax regime. In the new regime you do not need rent receipts for tax purposes.'),
        ('Can I pay rent to my parents and claim HRA?',
         'Yes, if the house is owned by your parents, you actually pay the rent (preferably by bank transfer) and they report it as rental income in their tax return. Rent paid to a spouse is generally not accepted.'),
        ('What if I missed my employer\'s deadline for rent receipts?',
         'Your employer will deduct TDS without the HRA exemption, but you can still claim it in your income tax return for FY 2026-27 if you are in the old regime. Keep the receipts, rent agreement and payment records.'),
        ('Do I need a rent agreement as well?',
         'Most employers accept receipts alone, but some ask for a rent agreement, especially for higher rents. Having one, along with bank records of payment, makes your claim stronger.'),
    ],
    'hi': [
        ('क्या किराया रसीद पर मकान मालिक का PAN ज़रूरी है?',
         'सिर्फ़ तब, जब साल का किराया ₹1 लाख से ज़्यादा हो (लगभग ₹8,334 महीना या ज़्यादा)। इससे कम पर बिना PAN की रसीदें काफ़ी हैं। मकान मालिक के पास PAN न हो, तो कंपनियाँ आम तौर पर उनसे लिखित घोषणा माँगती हैं।'),
        ('क्या किराया रसीद पर रेवेन्यू स्टैम्प चाहिए?',
         '₹5,000 से ज़्यादा किराया नकद दिया हो, तो कंपनियाँ आम तौर पर ₹1 का रेवेन्यू स्टैम्प माँगती हैं, जिस पर मकान मालिक हस्ताक्षर करें। UPI, बैंक ट्रांसफ़र या चेक से भुगतान पर स्टैम्प नहीं चाहिए।'),
        ('क्या नई कर व्यवस्था में HRA क्लेम कर सकते हैं?',
         'नहीं। HRA छूट सिर्फ़ पुरानी कर व्यवस्था में मिलती है। नई व्यवस्था में टैक्स के लिए किराया रसीद की ज़रूरत नहीं।'),
        ('क्या माता-पिता को किराया देकर HRA ले सकते हैं?',
         'हाँ, अगर मकान माता-पिता के नाम है, आप सच में किराया देते हैं (बेहतर है बैंक से) और वे इसे अपने रिटर्न में किराये की आय दिखाते हैं। पति या पत्नी को दिया किराया आम तौर पर मान्य नहीं।'),
        ('कंपनी की आख़िरी तारीख़ निकल गई तो क्या करें?',
         'कंपनी HRA छूट के बिना TDS काटेगी, लेकिन पुरानी व्यवस्था में आप FY 2026-27 का रिटर्न भरते समय छूट ले सकते हैं। रसीदें, रेंट एग्रीमेंट और भुगतान का रिकॉर्ड सँभालकर रखें।'),
        ('क्या रेंट एग्रीमेंट भी चाहिए?',
         'ज़्यादातर कंपनियाँ सिर्फ़ रसीदें मान लेती हैं, लेकिन ज़्यादा किराए पर कुछ एग्रीमेंट भी माँगती हैं। एग्रीमेंट और बैंक रिकॉर्ड साथ हों, तो आपका क्लेम मज़बूत रहता है।'),
    ],
    'bn': [
        ('ভাড়ার রসিদে কি বাড়িওয়ালার PAN লাগবেই?',
         'শুধু যদি বছরের ভাড়া ₹1 লাখের বেশি হয় (মোটামুটি মাসে ₹8,334 বা তার বেশি)। তার কম হলে PAN ছাড়া রসিদই যথেষ্ট। বাড়িওয়ালার PAN না থাকলে অফিস সাধারণত তাঁর লিখিত ঘোষণা চায়।'),
        ('ভাড়ার রসিদে কি রেভিনিউ স্ট্যাম্প লাগে?',
         '₹5,000-এর বেশি ভাড়া নগদে দিলে অফিস সাধারণত ₹1-এর রেভিনিউ স্ট্যাম্প চায়, যার ওপর বাড়িওয়ালা সই করবেন। UPI, ব্যাংক ট্রান্সফার বা চেকে দিলে স্ট্যাম্প লাগে না।'),
        ('নতুন কর ব্যবস্থায় কি HRA ক্লেম করা যায়?',
         'না। HRA ছাড় শুধু পুরনো কর ব্যবস্থায় পাওয়া যায়। নতুন ব্যবস্থায় করের জন্য ভাড়ার রসিদ লাগে না।'),
        ('বাবা-মাকে ভাড়া দিয়ে কি HRA নেওয়া যায়?',
         'হ্যাঁ, যদি বাড়ি বাবা-মায়ের নামে হয়, আপনি সত্যিই ভাড়া দেন (ভালো হয় ব্যাংকে) আর তাঁরা রিটার্নে সেটা ভাড়ার আয় হিসেবে দেখান। স্বামী বা স্ত্রীকে দেওয়া ভাড়া সাধারণত মানা হয় না।'),
        ('অফিসের শেষ তারিখ পেরিয়ে গেলে কী করব?',
         'অফিস HRA ছাড় ছাড়াই TDS কাটবে, তবে পুরনো ব্যবস্থায় থাকলে FY 2026-27-এর রিটার্ন জমার সময় ছাড়টা নিতে পারবেন। রসিদ, ভাড়ার চুক্তি আর পেমেন্টের রেকর্ড রেখে দিন।'),
        ('ভাড়ার চুক্তিও কি লাগে?',
         'বেশিরভাগ অফিস শুধু রসিদেই রাজি, তবে বেশি ভাড়ায় কেউ কেউ চুক্তিও চায়। চুক্তি আর ব্যাংকের রেকর্ড থাকলে ক্লেম আরও পোক্ত হয়।'),
    ],
}

# ----------------------------------------------------------------------------------------------
# 2. Advance tax calculator
# ----------------------------------------------------------------------------------------------


def advance_page(lang):
    p = pre(lang)
    REG = {'en': [('new', 'New regime (default)'), ('old', 'Old regime')],
           'hi': [('new', 'नई व्यवस्था (डिफ़ॉल्ट)'), ('old', 'पुरानी व्यवस्था')],
           'bn': [('new', 'নতুন ব্যবস্থা (ডিফল্ট)'), ('old', 'পুরনো ব্যবস্থা')]}[lang]
    form = (select('regime', L(lang, 'Tax regime', 'कर व्यवस्था', 'কর ব্যবস্থা'), REG, 'new')
            + select('age', L(lang, 'Your age', 'आपकी उम्र', 'আপনার বয়স'), AGE[lang], 'normal')
            + field('gross', L(lang, 'Salary, pension or business income for the year', 'साल भर की सैलरी, पेंशन या व्यवसाय की आय', 'বছরের মাইনে, পেনশন বা ব্যবসার আয়'), 1800000, 0, 10000000, 10000)
            + check('salaried', L(lang, 'Salaried or pensioner (standard deduction)', 'वेतनभोगी / पेंशनभोगी (स्टैंडर्ड डिडक्शन)', 'চাকরিজীবী / পেনশনভোগী (স্ট্যান্ডার্ড ডিডাকশন)'), True)
            + field('other', L(lang, 'Other income: FD interest, rent, freelance', 'अन्य आय: FD ब्याज, किराया, फ़्रीलांस', 'অন্য আয়: FD-র সুদ, ভাড়া, ফ্রিল্যান্স'), 300000, 0, 5000000, 5000)
            + field('ded', L(lang, 'Deductions (old regime only: 80C, 80D, HRA…)', 'कटौतियाँ (सिर्फ़ पुरानी व्यवस्था: 80C, 80D, HRA…)', 'ছাড় (শুধু পুরনো ব্যবস্থা: 80C, 80D, HRA…)'), 0, 0, 1000000, 5000, slider=False)
            + field('tds', L(lang, 'TDS/TCS for the whole year (salary TDS, FD TDS…)', 'पूरे साल का TDS/TCS (सैलरी TDS, FD TDS…)', 'পুরো বছরের TDS/TCS (মাইনের TDS, FD-র TDS…)'), 150000, 0, 3000000, 1000, slider=False,
                    help=L(lang, 'Check Form 26AS or AIS, and ask HR for the salary TDS planned up to March.',
                           'फ़ॉर्म 26AS या AIS देखें, और HR से पूछें कि मार्च तक सैलरी पर कितना TDS कटेगा।',
                           'ফর্ম 26AS বা AIS দেখুন, আর HR-কে জিজ্ঞেস করুন মার্চ পর্যন্ত মাইনেতে কত TDS কাটবে।'))
            + check('biz', L(lang, 'I have business or professional income', 'मेरी व्यवसाय या प्रोफ़ेशन से आय है', 'আমার ব্যবসা বা পেশা থেকে আয় আছে'), False)
            + check('presumptive', L(lang, 'Presumptive scheme (44AD / 44ADA): one instalment', 'अनुमानित आय योजना (44AD / 44ADA): एक ही किस्त', 'আনুমানিক আয় প্রকল্প (44AD / 44ADA): একটাই কিস্তি'), False)
            + f'''        <h3 class="h6 mt-4 mb-2">{L(lang, 'Advance tax already paid', 'अब तक जमा एडवांस टैक्स', 'এ পর্যন্ত জমা অ্যাডভান্স ট্যাক্স')}</h3>
'''
            + field('p1', L(lang, 'Paid by 15 June 2026', '15 जून 2026 तक जमा', '15 জুন 2026 পর্যন্ত জমা'), 0, 0, 3000000, 1000, slider=False)
            + field('p2', L(lang, 'Paid 16 June – 15 September', '16 जून – 15 सितंबर के बीच', '16 জুন – 15 সেপ্টেম্বরের মধ্যে'), 0, 0, 3000000, 1000, slider=False)
            + field('p3', L(lang, 'Paid 16 September – 15 December', '16 सितंबर – 15 दिसंबर के बीच', '16 সেপ্টেম্বর – 15 ডিসেম্বরের মধ্যে'), 0, 0, 3000000, 1000, slider=False)
            + field('p4', L(lang, 'Paid 16 December – 15 March 2027', '16 दिसंबर – 15 मार्च 2027 के बीच', '16 ডিসেম্বর – 15 মার্চ 2027-এর মধ্যে'), 0, 0, 3000000, 1000, slider=False))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Your advance tax for FY 2026-27', 'FY 2026-27 का आपका एडवांस टैक्स', 'FY 2026-27-এ আপনার অ্যাডভান্স ট্যাক্স')}</h2>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Total tax for the year', 'साल का कुल टैक्स', 'বছরের মোট কর')}</small><b id="tax">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{L(lang, 'Advance tax (after TDS)', 'एडवांस टैक्स (TDS के बाद)', 'অ্যাডভান্স ট্যাক্স (TDS বাদে)')}</small><b id="net">–</b></div></div>
                                </div>
                                <div class="ng-kpi mb-3" id="nextBox"><small>{L(lang, 'Next step', 'अगला क़दम', 'পরের ধাপ')}</small><span class="ng-big" id="next">–</span></div>
                                <p id="msg" class="mb-3"></p>
                                <table class="table ng-table">
                                    <thead><tr><th scope="col">{L(lang, 'Due date', 'आख़िरी तारीख़', 'শেষ তারিখ')}</th><th class="text-end" scope="col">{L(lang, 'Total due by then', 'तब तक कुल', 'তখন পর্যন্ত মোট')}</th><th class="text-end" scope="col">{L(lang, 'Paid', 'जमा', 'জমা')}</th><th class="text-end" scope="col">{L(lang, 'Interest', 'ब्याज', 'সুদ')}</th></tr></thead>
                                    <tbody id="sched"></tbody>
                                </table>
                                <p class="small text-muted" id="int"></p>'''
    MON = MONTHS[lang]
    S = dict(
        dates=[f'15 {MON[5]} 2026', f'15 {MON[8]} 2026', f'15 {MON[11]} 2026', f'15 {MON[2]} 2027'],
        none=L(lang, 'No advance tax needed', 'एडवांस टैक्स की ज़रूरत नहीं', 'অ্যাডভান্স ট্যাক্স লাগবে না'),
        none_msg=L(lang, 'Your tax after TDS is below ₹10,000, so you do not have to pay advance tax. Pay any balance as self-assessment tax before filing your return.',
                   'TDS के बाद आपका टैक्स ₹10,000 से कम है, इसलिए एडवांस टैक्स नहीं देना है। बची रकम रिटर्न भरने से पहले सेल्फ़-असेसमेंट टैक्स के रूप में जमा करें।',
                   'TDS বাদে আপনার কর ₹10,000-এর কম, তাই অ্যাডভান্স ট্যাক্স দিতে হবে না। বাকি টাকা রিটার্ন জমার আগে সেলফ-অ্যাসেসমেন্ট ট্যাক্স হিসেবে দিন।'),
        senior=L(lang, 'Senior citizens without business income are exempt from advance tax', 'बिना व्यवसाय आय वाले वरिष्ठ नागरिकों को छूट', 'ব্যবসার আয় ছাড়া প্রবীণ নাগরিকদের ছাড়'),
        senior_msg=L(lang, 'You are 60 or older and have no business or professional income, so you need not pay advance tax and no interest under 234B/234C applies. Pay the balance as self-assessment tax before you file.',
                     'आपकी उम्र 60 या ज़्यादा है और व्यवसाय या प्रोफ़ेशन से आय नहीं है, इसलिए एडवांस टैक्स नहीं देना है और 234B/234C का ब्याज नहीं लगेगा। बची रकम रिटर्न से पहले सेल्फ़-असेसमेंट टैक्स के रूप में दें।',
                     'আপনার বয়স 60 বা তার বেশি আর ব্যবসা বা পেশার আয় নেই, তাই অ্যাডভান্স ট্যাক্স দিতে হবে না, 234B/234C-র সুদও লাগবে না। বাকি টাকা রিটার্নের আগে সেলফ-অ্যাসেসমেন্ট ট্যাক্স হিসেবে দিন।'),
        pay=L(lang, 'Pay {amt} by {date}', '{date} तक {amt} जमा करें', '{date}-এর মধ্যে {amt} জমা দিন'),
        done=L(lang, 'All instalments are covered', 'सभी किस्तें पूरी हैं', 'সব কিস্তি দেওয়া হয়ে গেছে'),
        late=L(lang, 'Pay the remaining {amt} as soon as possible', 'बाक़ी {amt} जितनी जल्दी हो सके जमा करें', 'বাকি {amt} যত তাড়াতাড়ি সম্ভব জমা দিন'),
        msg=L(lang, 'Pay online through the e-filing portal: e-Pay Tax → Advance Tax (100), assessment year 2027-28.',
              'ई-फ़ाइलिंग पोर्टल पर ऑनलाइन जमा करें: e-Pay Tax → Advance Tax (100), असेसमेंट ईयर 2027-28।',
              'ই-ফাইলিং পোর্টালে অনলাইনে জমা দিন: e-Pay Tax → Advance Tax (100), অ্যাসেসমেন্ট ইয়ার 2027-28।'),
        int=L(lang, 'Interest so far (234C): {c}. If the rest is paid when you file by 31 July 2027, 234B interest adds about {b}. Total about {t}.',
              'अब तक का ब्याज (234C): {c}। बाक़ी टैक्स 31 जुलाई 2027 तक रिटर्न भरते समय दिया, तो 234B का ब्याज लगभग {b} और। कुल लगभग {t}।',
              'এ পর্যন্ত সুদ (234C): {c}। বাকি কর 31 জুলাই 2027-এর মধ্যে রিটার্নের সময় দিলে 234B-র সুদ আরও প্রায় {b}। মোট প্রায় {t}।'),
        soFar=L(lang, 'Interest so far for missed instalments (234C): about {c}. Pay the balance by 15 March 2027 to avoid more interest under 234C and 234B.',
                'छूटी किस्तों पर अब तक का ब्याज (234C): लगभग {c}। और ब्याज (234C व 234B) से बचने के लिए बाक़ी रकम 15 मार्च 2027 तक जमा करें।',
                'বাদ পড়া কিস্তিতে এ পর্যন্ত সুদ (234C): প্রায় {c}। আরও সুদ (234C ও 234B) এড়াতে বাকি টাকা 15 মার্চ 2027-এর মধ্যে জমা দিন।'),
        ontime=L(lang, 'No interest so far. Keep paying by the due dates above.', 'अब तक कोई ब्याज नहीं। ऊपर की तारीख़ों तक जमा करते रहें।', 'এ পর্যন্ত কোনো সুদ নেই। ওপরের তারিখগুলোর মধ্যে জমা দিতে থাকুন।'),
        noint=L(lang, 'No interest: your payments are on schedule.', 'कोई ब्याज नहीं: आपका भुगतान समय पर है।', 'কোনো সুদ নেই: আপনার পেমেন্ট সময়মতো।'),
    )
    script = 'var S = ' + json.dumps(S, ensure_ascii=False) + ';\n' + r'''        var ADV = (NG.rules && NG.rules().advance) || null; // due dates and shares: tax_rules.py
        function day(iso) { var p = iso.split('-'); return new Date(+p[0], p[1] - 1, +p[2], 23, 59); }
        var DUE = ADV ? ADV.due.map(day) : [new Date(2026, 5, 15, 23, 59), new Date(2026, 8, 15, 23, 59), new Date(2026, 11, 15, 23, 59), new Date(2027, 2, 15, 23, 59)];
        var FY_END = ADV ? day(ADV.fyEnd) : new Date(2027, 2, 31, 23, 59), MIN = ADV ? ADV.threshold : 10000, RATE = ADV ? ADV.interest : 0.01;
        if (ADV && ADV.labels[document.documentElement.lang]) S.dates = ADV.labels[document.documentElement.lang];
        function h(x) { return Math.floor(Math.max(0, x) / 100) * 100; }
        function calc() {
            var f = NG.inr, regime = document.getElementById('regime').value, age = document.getElementById('age').value;
            var biz = document.getElementById('biz').checked, pres = document.getElementById('presumptive').checked;
            if (pres && !biz) { document.getElementById('biz').checked = biz = true; }
            var t = NG.computeTax(regime, { gross: NG.val('gross'), other: NG.val('other'), salaried: document.getElementById('salaried').checked,
                ageGroup: age, otherDed: regime === 'old' ? NG.val('ded') : 0 }).total;
            var net = Math.max(0, t - NG.val('tds'));
            NG.setText('tax', f(t)); NG.setText('net', f(net));
            var paid = [NG.val('p1'), NG.val('p2'), NG.val('p3'), NG.val('p4')], cum = [], s = 0;
            paid.forEach(function (x) { s += x; cum.push(s); });
            var exempt = net < MIN || (age !== 'normal' && !biz);
            if (exempt) {
                NG.setText('next', net < MIN ? S.none : S.senior);
                NG.setText('msg', net < MIN ? S.none_msg : S.senior_msg);
                NG.setHTML('sched', ''); NG.setText('int', ''); return;
            }
            var once = ADV ? ADV.presumptive : [0, 0, 0, 1];
            var pct = pres ? once : (ADV ? ADV.pct : [0.15, 0.45, 0.75, 1]), tol = pres ? once : (ADV ? ADV.safe : [0.12, 0.36, 0.75, 1]);
            var months = ADV ? ADV.months : [3, 3, 3, 1], c = 0, rows = '', now = new Date(), next = null;
            for (var i = 0; i < 4; i++) {
                var due = pct[i] * net, ic = 0;
                if (pct[i] > 0 && now > DUE[i] && cum[i] < tol[i] * net) ic = h(due - cum[i]) * RATE * months[i];
                c += ic;
                if (pct[i] > 0 && !next && now <= DUE[i] && cum[3] < due) next = { amt: due - Math.max(cum[i - 1] || 0, cum[3]), date: S.dates[i] };
                if (pct[i] > 0) rows += '<tr><td>' + S.dates[i] + ' (' + Math.round(pct[i] * 100) + '%)</td><td class="text-end">' + f(due) +
                    '</td><td class="text-end">' + f(cum[i]) + '</td><td class="text-end">' + (ic ? f(ic) : '–') + '</td></tr>';
            }
            var yearOver = now > FY_END;
            var b = yearOver && cum[3] < 0.9 * net ? h(net - cum[3]) * RATE * 4 : 0;
            NG.setHTML('sched', rows);
            if (next && next.amt > 0) NG.setText('next', S.pay.replace('{amt}', f(next.amt)).replace('{date}', next.date));
            else if (cum[3] >= net) NG.setText('next', S.done);
            else NG.setText('next', S.late.replace('{amt}', f(net - cum[3])));
            NG.setText('msg', S.msg);
            NG.setText('int', !yearOver && cum[3] < net ? (c > 0 ? S.soFar.replace('{c}', f(c)) : S.ontime) :
                (c + b > 0 ? S.int.replace('{c}', f(c)).replace('{b}', f(b)).replace('{t}', f(c + b)) : S.noint));
        }
        NG.bind(calc);'''
    return dict(
        lang=lang, alternates=ALL, slug='advance-tax-calculator', image=IMG.format('advance-tax-calculator'),
        title=L(lang, 'Advance Tax Calculator FY 2026-27: Due Dates & Interest | Nivesguru',
                'एडवांस टैक्स कैलकुलेटर FY 2026-27: किस्तें, तारीख़ें और ब्याज | Nivesguru',
                'অ্যাডভান্স ট্যাক্স ক্যালকুলেটর FY 2026-27: কিস্তি, তারিখ আর সুদ | Nivesguru'),
        description=L(lang, 'Work out your advance tax instalments for FY 2026-27, the amount due by 15 March 2027 and interest under 234B and 234C. Old and new regime, salaried, freelancers and 44AD/44ADA.',
                      'FY 2026-27 की एडवांस टैक्स किस्तें, 15 मार्च 2027 तक देय रकम और 234B/234C का ब्याज निकालें। नई और पुरानी व्यवस्था, नौकरीपेशा, फ़्रीलांसर और 44AD/44ADA के लिए।',
                      'FY 2026-27-এর অ্যাডভান্স ট্যাক্সের কিস্তি, 15 মার্চ 2027-এর মধ্যে দেয় টাকা আর 234B/234C-র সুদ হিসেব করুন। নতুন ও পুরনো ব্যবস্থা, চাকরিজীবী, ফ্রিল্যান্সার আর 44AD/44ADA।'),
        app_name=L(lang, 'Advance Tax Calculator', 'एडवांस टैक्स कैलकुलेटर', 'অ্যাডভান্স ট্যাক্স ক্যালকুলেটর'),
        h1=L(lang, 'Advance Tax Calculator FY 2026-27', 'एडवांस टैक्स कैलकुलेटर FY 2026-27', 'অ্যাডভান্স ট্যাক্স ক্যালকুলেটর FY 2026-27'),
        crumb=L(lang, 'Advance Tax Calculator', 'एडवांस टैक्स कैलकुलेटर', 'অ্যাডভান্স ট্যাক্স ক্যালকুলেটর'),
        tagline=L(lang, '15 June · 15 Sept · 15 Dec · 15 March instalments · 234B and 234C interest · old and new regime',
                  '15 जून · 15 सितंबर · 15 दिसंबर · 15 मार्च की किस्तें · 234B और 234C ब्याज · दोनों व्यवस्थाएँ',
                  '15 জুন · 15 সেপ্টেম্বর · 15 ডিসেম্বর · 15 মার্চের কিস্তি · 234B আর 234C সুদ · দুই ব্যবস্থা'),
        basis=L(lang, 'Rules as applicable for FY 2026-27', 'FY 2026-27 के नियमों के अनुसार', 'FY 2026-27-এর নিয়ম অনুযায়ী'),
        form=form, result=result, script=script, content=ADV_CONTENT[lang], faqs=ADV_FAQ[lang])


ADV_CONTENT = {
    'en': '''                    <h2>Who has to pay advance tax?</h2>
                    <p>Anyone whose tax for the year, after TDS and TCS, is <b>₹10,000 or more</b> must pay it in advance
                        during the year instead of all at once when filing the return. That usually means:</p>
                    <ul>
                        <li>salaried people with large FD interest, rent, capital gains or freelance income on top of salary;</li>
                        <li>freelancers, consultants, doctors, shop owners and other business owners;</li>
                        <li>investors who sold shares, mutual funds or property at a gain.</li>
                    </ul>
                    <p><b>Exception:</b> resident senior citizens (60 or older) with no business or professional income do not
                        have to pay advance tax.</p>

                    <h2>Advance tax due dates for FY 2026-27</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>Pay by</th><th>Total paid by then</th><th>44AD / 44ADA</th></tr></thead>
                        <tbody>
                            <!-- taxrules:advance-schedule -->
                            <tr><td>15 June 2026</td><td>15% of the tax</td><td>–</td></tr>
                            <tr><td>15 September 2026</td><td>45%</td><td>–</td></tr>
                            <tr><td>15 December 2026</td><td>75%</td><td>–</td></tr>
                            <tr><td><b>15 March 2027</b></td><td>100%</td><td>100% in one go</td></tr>
                            <!-- /taxrules:advance-schedule -->
                        </tbody>
                    </table></div>
                    <p>Anything paid by 31 March 2027 still counts as advance tax for this year, but interest for the
                        March shortfall applies after 15 March.</p>

                    <h2>Interest for paying late or too little</h2>
                    <ul>
                        <li><b>Section 234C (deferment):</b> 1% a month on the shortfall at each due date, for 3 months (1 month
                            for the March instalment). No interest for June if you paid at least 12%, or for September if you
                            paid at least 36%.</li>
                        <li><b>Section 234B (default):</b> if less than 90% of the tax is paid by 31 March, 1% a month on the
                            unpaid tax from April until you pay it, usually when you file the return.</li>
                    </ul>
                    <p>Shortfalls are rounded down to the nearest ₹100 before working out interest. The calculator above uses
                        your payments to show both, so you can see how much a March payment saves.</p>

                    <h2>Example</h2>
                    <p>Suppose a salaried person earns ₹18 lakh and also gets ₹3 lakh of FD interest and freelance income
                        (new regime). The total tax is about ₹2,14,500. If ₹1,50,000 is deducted as TDS, ₹64,500 is left as
                        advance tax. Having paid nothing so far, they should pay the full ₹64,500 by 15 March 2027. Interest
                        under 234C for the missed June, September and December instalments comes to about ₹2,600.</p>

                    <h2>How to pay advance tax online</h2>
                    <ol>
                        <li>Go to the income tax e-filing portal and choose <b>e-Pay Tax</b> (no login needed with PAN and mobile OTP).</li>
                        <li>Pick assessment year <b>2027-28</b> and type of payment <b>Advance Tax (100)</b>.</li>
                        <li>Pay by net banking, UPI, card or at the bank, and keep the challan (CIN) for your return.</li>
                    </ol>
                    <p class="small">Section numbers are those of the Income-tax Act, 1961; the Income-tax Act, 2025, in force
                        from 1 April 2026, renumbers them but keeps the same instalments and interest rates.</p>

                    <h2>Related calculators</h2>
                    <p><a href="income-tax-calculator">Income tax calculator</a> · <a href="old-vs-new-tax-regime-calculator">Old vs new regime calculator</a> ·
                        <a href="capital-gain-tax-calculator">Capital gains tax calculator</a> · <a href="tds-calculator">TDS calculator</a> ·
                        <a href="80c-tax-saving-calculator">80C tax-saving planner</a></p>
''',
    'hi': '''                    <h2>एडवांस टैक्स किसे देना होता है?</h2>
                    <p>जिसका साल भर का टैक्स, TDS और TCS घटाने के बाद, <b>₹10,000 या ज़्यादा</b> है, उसे यह टैक्स रिटर्न के समय
                        एक साथ नहीं, बल्कि साल के दौरान किस्तों में पहले ही देना होता है। आम तौर पर ये लोग:</p>
                    <ul>
                        <li>नौकरीपेशा, जिनकी सैलरी के अलावा FD ब्याज, किराया, कैपिटल गेन या फ़्रीलांस आय अच्छी-ख़ासी है;</li>
                        <li>फ़्रीलांसर, कंसल्टेंट, डॉक्टर, दुकानदार और दूसरे व्यवसायी;</li>
                        <li>शेयर, म्यूचुअल फ़ंड या प्रॉपर्टी मुनाफ़े में बेचने वाले निवेशक।</li>
                    </ul>
                    <p><b>छूट:</b> 60 साल या ज़्यादा उम्र के निवासी वरिष्ठ नागरिक, जिनकी व्यवसाय या प्रोफ़ेशन से आय नहीं है, उन्हें
                        एडवांस टैक्स नहीं देना होता।</p>

                    <h2>FY 2026-27 में एडवांस टैक्स की तारीख़ें</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>कब तक</th><th>तब तक कुल जमा</th><th>44AD / 44ADA</th></tr></thead>
                        <tbody>
                            <!-- taxrules:advance-schedule -->
                            <tr><td>15 जून 2026</td><td>टैक्स का 15%</td><td>–</td></tr>
                            <tr><td>15 सितंबर 2026</td><td>45%</td><td>–</td></tr>
                            <tr><td>15 दिसंबर 2026</td><td>75%</td><td>–</td></tr>
                            <tr><td><b>15 मार्च 2027</b></td><td>100%</td><td>पूरा 100% एक बार में</td></tr>
                            <!-- /taxrules:advance-schedule -->
                        </tbody>
                    </table></div>
                    <p>31 मार्च 2027 तक जमा की गई रकम भी इस साल का एडवांस टैक्स मानी जाती है, लेकिन 15 मार्च के बाद मार्च की कमी
                        पर ब्याज लगता है।</p>

                    <h2>देर से या कम टैक्स देने पर ब्याज</h2>
                    <ul>
                        <li><b>धारा 234C:</b> हर किस्त की तारीख़ पर जितनी कमी रही, उस पर 1% महीना, 3 महीने के लिए (मार्च की किस्त पर
                            1 महीना)। जून तक कम से कम 12% और सितंबर तक 36% दिया हो, तो उन किस्तों पर ब्याज नहीं।</li>
                        <li><b>धारा 234B:</b> 31 मार्च तक 90% से कम टैक्स दिया हो, तो बाक़ी टैक्स पर अप्रैल से भुगतान तक 1% महीना,
                            आम तौर पर रिटर्न भरने तक।</li>
                    </ul>
                    <p>ब्याज निकालने से पहले कमी की रकम को नीचे के ₹100 तक राउंड किया जाता है। ऊपर का कैलकुलेटर आपके भुगतान के हिसाब
                        से दोनों ब्याज दिखाता है, ताकि आप देख सकें कि मार्च में जमा करने से कितना बचेगा।</p>

                    <h2>उदाहरण</h2>
                    <p>मान लीजिए किसी की सैलरी ₹18 लाख है और ₹3 लाख FD ब्याज और फ़्रीलांस से भी आते हैं (नई व्यवस्था)। कुल टैक्स
                        लगभग ₹2,14,500 बनता है। ₹1,50,000 TDS कटा, तो ₹64,500 एडवांस टैक्स बचता है। अब तक कुछ नहीं दिया, तो
                        15 मार्च 2027 तक पूरे ₹64,500 जमा करने चाहिए। जून, सितंबर और दिसंबर की छूटी किस्तों पर 234C का ब्याज लगभग
                        ₹2,600 बनता है।</p>

                    <h2>एडवांस टैक्स ऑनलाइन कैसे जमा करें</h2>
                    <ol>
                        <li>इनकम टैक्स ई-फ़ाइलिंग पोर्टल पर <b>e-Pay Tax</b> चुनें (PAN और मोबाइल OTP से, लॉगिन ज़रूरी नहीं)।</li>
                        <li>असेसमेंट ईयर <b>2027-28</b> और भुगतान का प्रकार <b>Advance Tax (100)</b> चुनें।</li>
                        <li>नेट बैंकिंग, UPI, कार्ड या बैंक से भुगतान करें और चालान (CIN) रिटर्न के लिए सँभालकर रखें।</li>
                    </ol>
                    <p class="small">धाराओं के नंबर पुराने इनकम-टैक्स एक्ट, 1961 के हैं; 1 अप्रैल 2026 से लागू इनकम-टैक्स एक्ट, 2025
                        इनके नंबर बदलता है, किस्तें और ब्याज दरें वही रखता है।</p>

                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p><a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a> · <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई व्यवस्था</a> ·
                        <a href="/hi/capital-gain-tax-calculator">कैपिटल गेन टैक्स</a> · <a href="/hi/tds-calculator">TDS कैलकुलेटर</a> ·
                        <a href="/hi/rent-receipt-generator">किराया रसीद जनरेटर</a></p>
''',
    'bn': '''                    <h2>অ্যাডভান্স ট্যাক্স কাকে দিতে হয়?</h2>
                    <p>যাঁর বছরের কর, TDS আর TCS বাদ দিয়ে, <b>₹10,000 বা তার বেশি</b>, তাঁকে সেটা রিটার্নের সময় একবারে নয়, বছরের
                        মধ্যেই কিস্তিতে আগাম দিতে হয়। সাধারণত এঁরা:</p>
                    <ul>
                        <li>চাকরিজীবী, যাঁদের মাইনের বাইরে ভালো অঙ্কের FD-র সুদ, ভাড়া, ক্যাপিটাল গেন বা ফ্রিল্যান্স আয় আছে;</li>
                        <li>ফ্রিল্যান্সার, কনসালট্যান্ট, ডাক্তার, দোকানদার আর অন্য ব্যবসায়ী;</li>
                        <li>শেয়ার, মিউচুয়াল ফান্ড বা সম্পত্তি লাভে বিক্রি করা বিনিয়োগকারী।</li>
                    </ul>
                    <p><b>ছাড়:</b> 60 বছর বা তার বেশি বয়সের নিবাসী প্রবীণ নাগরিক, যাঁদের ব্যবসা বা পেশার আয় নেই, তাঁদের অ্যাডভান্স
                        ট্যাক্স দিতে হয় না।</p>

                    <h2>FY 2026-27-এ অ্যাডভান্স ট্যাক্সের তারিখ</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>কবের মধ্যে</th><th>তখন পর্যন্ত মোট জমা</th><th>44AD / 44ADA</th></tr></thead>
                        <tbody>
                            <!-- taxrules:advance-schedule -->
                            <tr><td>15 জুন 2026</td><td>করের 15%</td><td>–</td></tr>
                            <tr><td>15 সেপ্টেম্বর 2026</td><td>45%</td><td>–</td></tr>
                            <tr><td>15 ডিসেম্বর 2026</td><td>75%</td><td>–</td></tr>
                            <tr><td><b>15 মার্চ 2027</b></td><td>100%</td><td>পুরো 100% একবারে</td></tr>
                            <!-- /taxrules:advance-schedule -->
                        </tbody>
                    </table></div>
                    <p>31 মার্চ 2027-এর মধ্যে জমা টাকাও এ বছরের অ্যাডভান্স ট্যাক্স ধরা হয়, তবে 15 মার্চের পর মার্চের ঘাটতিতে সুদ লাগে।</p>

                    <h2>দেরিতে বা কম কর দিলে সুদ</h2>
                    <ul>
                        <li><b>ধারা 234C:</b> প্রতিটা কিস্তির তারিখে যতটা কম পড়ল, তার ওপর মাসে 1%, 3 মাসের জন্য (মার্চের কিস্তিতে 1 মাস)।
                            জুনের মধ্যে অন্তত 12% আর সেপ্টেম্বরের মধ্যে 36% দিলে সেই কিস্তিতে সুদ নেই।</li>
                        <li><b>ধারা 234B:</b> 31 মার্চের মধ্যে 90%-এর কম কর দিলে বাকি করের ওপর এপ্রিল থেকে পেমেন্ট পর্যন্ত মাসে 1%,
                            সাধারণত রিটার্ন জমা পর্যন্ত।</li>
                    </ul>
                    <p>সুদ হিসেবের আগে ঘাটতির অঙ্ক নিচের দিকে ₹100-এ রাউন্ড করা হয়। ওপরের ক্যালকুলেটর আপনার পেমেন্ট ধরে দুটো সুদই দেখায়,
                        যাতে বুঝতে পারেন মার্চে জমা দিলে কত বাঁচবে।</p>

                    <h2>উদাহরণ</h2>
                    <p>ধরা যাক কারও মাইনে ₹18 লাখ, আর FD-র সুদ ও ফ্রিল্যান্স থেকে আরও ₹3 লাখ আসে (নতুন ব্যবস্থা)। মোট কর প্রায়
                        ₹2,14,500। ₹1,50,000 TDS কাটা হলে ₹64,500 অ্যাডভান্স ট্যাক্স বাকি থাকে। এখনও কিছু না দিয়ে থাকলে 15 মার্চ
                        2027-এর মধ্যে পুরো ₹64,500 জমা দেওয়া উচিত। জুন, সেপ্টেম্বর আর ডিসেম্বরের বাদ পড়া কিস্তিতে 234C-র সুদ প্রায়
                        ₹2,600।</p>

                    <h2>অনলাইনে অ্যাডভান্স ট্যাক্স কীভাবে দেবেন</h2>
                    <ol>
                        <li>আয়কর ই-ফাইলিং পোর্টালে <b>e-Pay Tax</b> বাছুন (PAN আর মোবাইল OTP দিয়ে, লগইন লাগে না)।</li>
                        <li>অ্যাসেসমেন্ট ইয়ার <b>2027-28</b> আর পেমেন্টের ধরন <b>Advance Tax (100)</b> বাছুন।</li>
                        <li>নেট ব্যাংকিং, UPI, কার্ড বা ব্যাংকে পেমেন্ট করে চালান (CIN) রিটার্নের জন্য রেখে দিন।</li>
                    </ol>
                    <p class="small">ধারার নম্বরগুলো পুরনো আয়কর আইন, 1961-এর; 1 এপ্রিল 2026 থেকে চালু আয়কর আইন, 2025 নম্বর বদলেছে,
                        কিস্তি আর সুদের হার একই রেখেছে।</p>

                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p><a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটর</a> · <a href="/bn/old-vs-new-tax-regime-calculator">পুরনো বনাম নতুন ব্যবস্থা</a> ·
                        <a href="/bn/capital-gain-tax-calculator">ক্যাপিটাল গেন ট্যাক্স</a> · <a href="/bn/tds-calculator">TDS ক্যালকুলেটর</a> ·
                        <a href="/bn/rent-receipt-generator">ভাড়ার রসিদ জেনারেটর</a></p>
''',
}

ADV_FAQ = {
    'en': [
        ('What is the last date for advance tax in FY 2026-27?',
         'The last instalment is due on 15 March 2027, by which 100% of the advance tax should be paid. The earlier instalments were due on 15 June (15%), 15 September (45%) and 15 December 2026 (75%).'),
        ('Do salaried employees need to pay advance tax?',
         'Usually not, because the employer deducts TDS on salary. You need to pay advance tax only if other income, such as FD interest, rent, capital gains or freelance work, leaves ₹10,000 or more of tax unpaid after TDS.'),
        ('What happens if I miss an advance tax instalment?',
         'You pay simple interest of 1% a month on the shortfall under Section 234C, and if less than 90% is paid by 31 March, a further 1% a month under Section 234B until the tax is paid. Paying the missed amount soon keeps the interest small.'),
        ('Do senior citizens have to pay advance tax?',
         'Resident individuals aged 60 or more who have no income from business or profession are exempt. They can pay any tax due as self-assessment tax before filing the return.'),
        ('How do freelancers under 44ADA pay advance tax?',
         'Taxpayers under the presumptive schemes 44AD and 44ADA pay the whole advance tax in one instalment by 15 March. Anything paid by 31 March still counts as advance tax.'),
        ('Which challan is used to pay advance tax?',
         'Use e-Pay Tax on the income tax e-filing portal, choose assessment year 2027-28 for FY 2026-27 and the payment type Advance Tax (100).'),
    ],
    'hi': [
        ('FY 2026-27 में एडवांस टैक्स की आख़िरी तारीख़ क्या है?',
         'आख़िरी किस्त 15 मार्च 2027 तक देनी है, तब तक 100% एडवांस टैक्स जमा हो जाना चाहिए। पहले की किस्तें 15 जून (15%), 15 सितंबर (45%) और 15 दिसंबर 2026 (75%) को थीं।'),
        ('क्या नौकरीपेशा लोगों को एडवांस टैक्स देना होता है?',
         'आम तौर पर नहीं, क्योंकि कंपनी सैलरी पर TDS काटती है। एडवांस टैक्स तभी देना है जब FD ब्याज, किराया, कैपिटल गेन या फ़्रीलांस जैसी दूसरी आय की वजह से TDS के बाद ₹10,000 या ज़्यादा टैक्स बाक़ी हो।'),
        ('एडवांस टैक्स की किस्त छूट जाए तो क्या होता है?',
         'धारा 234C में कमी की रकम पर 1% महीना साधारण ब्याज लगता है, और 31 मार्च तक 90% से कम दिया हो, तो धारा 234B में भुगतान होने तक 1% महीना और। छूटी रकम जल्दी जमा करने से ब्याज कम रहता है।'),
        ('क्या वरिष्ठ नागरिकों को एडवांस टैक्स देना होता है?',
         '60 साल या ज़्यादा उम्र के निवासी, जिनकी व्यवसाय या प्रोफ़ेशन से आय नहीं है, उन्हें छूट है। वे देय टैक्स रिटर्न से पहले सेल्फ़-असेसमेंट टैक्स के रूप में दे सकते हैं।'),
        ('44ADA वाले फ़्रीलांसर एडवांस टैक्स कैसे दें?',
         '44AD और 44ADA जैसी अनुमानित आय योजनाओं वाले करदाता पूरा एडवांस टैक्स 15 मार्च तक एक ही किस्त में देते हैं। 31 मार्च तक दी गई रकम भी एडवांस टैक्स मानी जाती है।'),
        ('एडवांस टैक्स किस चालान से जमा होता है?',
         'इनकम टैक्स ई-फ़ाइलिंग पोर्टल पर e-Pay Tax से; FY 2026-27 के लिए असेसमेंट ईयर 2027-28 और भुगतान का प्रकार Advance Tax (100) चुनें।'),
    ],
    'bn': [
        ('FY 2026-27-এ অ্যাডভান্স ট্যাক্সের শেষ তারিখ কবে?',
         'শেষ কিস্তি 15 মার্চ 2027-এর মধ্যে, তখন পর্যন্ত 100% অ্যাডভান্স ট্যাক্স জমা হওয়া চাই। আগের কিস্তিগুলো ছিল 15 জুন (15%), 15 সেপ্টেম্বর (45%) আর 15 ডিসেম্বর 2026 (75%)।'),
        ('চাকরিজীবীদের কি অ্যাডভান্স ট্যাক্স দিতে হয়?',
         'সাধারণত না, কারণ অফিস মাইনেতে TDS কাটে। FD-র সুদ, ভাড়া, ক্যাপিটাল গেন বা ফ্রিল্যান্সের মতো অন্য আয়ের জন্য TDS বাদে ₹10,000 বা তার বেশি কর বাকি থাকলে তবেই দিতে হয়।'),
        ('অ্যাডভান্স ট্যাক্সের কিস্তি বাদ পড়লে কী হয়?',
         'ধারা 234C-তে ঘাটতির ওপর মাসে 1% সরল সুদ লাগে, আর 31 মার্চের মধ্যে 90%-এর কম দিলে ধারা 234B-তে পেমেন্ট পর্যন্ত আরও মাসে 1%। বাদ পড়া টাকা তাড়াতাড়ি দিলে সুদ কম থাকে।'),
        ('প্রবীণ নাগরিকদের কি অ্যাডভান্স ট্যাক্স দিতে হয়?',
         '60 বছর বা তার বেশি বয়সের নিবাসী, যাঁদের ব্যবসা বা পেশার আয় নেই, তাঁরা ছাড় পান। দেয় কর রিটার্নের আগে সেলফ-অ্যাসেসমেন্ট ট্যাক্স হিসেবে দিতে পারেন।'),
        ('44ADA-র ফ্রিল্যান্সাররা কীভাবে অ্যাডভান্স ট্যাক্স দেবেন?',
         '44AD আর 44ADA-র মতো আনুমানিক আয় প্রকল্পের করদাতারা পুরো অ্যাডভান্স ট্যাক্স 15 মার্চের মধ্যে একটাই কিস্তিতে দেন। 31 মার্চের মধ্যে দেওয়া টাকাও অ্যাডভান্স ট্যাক্স ধরা হয়।'),
        ('কোন চালানে অ্যাডভান্স ট্যাক্স জমা হয়?',
         'আয়কর ই-ফাইলিং পোর্টালের e-Pay Tax দিয়ে; FY 2026-27-এর জন্য অ্যাসেসমেন্ট ইয়ার 2027-28 আর পেমেন্টের ধরন Advance Tax (100) বাছুন।'),
    ],
}

# ----------------------------------------------------------------------------------------------
# 3. Old vs new regime break-even
# ----------------------------------------------------------------------------------------------


def regime_page(lang):
    form = (select('age', L(lang, 'Your age', 'आपकी उम्र', 'আপনার বয়স'), AGE[lang], 'normal')
            + check('salaried', L(lang, 'Salaried or pensioner (standard deduction)', 'वेतनभोगी / पेंशनभोगी (स्टैंडर्ड डिडक्शन)', 'চাকরিজীবী / পেনশনভোগী (স্ট্যান্ডার্ড ডিডাকশন)'), True)
            + field('gross', L(lang, 'Annual salary (gross)', 'सालाना वेतन (ग्रॉस)', 'বছরের মাইনে (গ্রস)'), 1500000, 300000, 5000000, 10000)
            + field('other', L(lang, 'Other income (interest, rent…)', 'अन्य आय (ब्याज, किराया…)', 'অন্য আয় (সুদ, ভাড়া…)'), 0, 0, 2000000, 5000, slider=False)
            + f'''        <h3 class="h6 mt-4 mb-2">{L(lang, 'Your deductions (count only in the old regime)', 'आपकी कटौतियाँ (सिर्फ़ पुरानी व्यवस्था में)', 'আপনার ছাড় (শুধু পুরনো ব্যবস্থায়)')}</h3>
'''
            + field('d80c', L(lang, 'Section 80C (EPF, PPF, ELSS, LIC…) – max ₹1.5 lakh', 'धारा 80C (EPF, PPF, ELSS, LIC…) – अधिकतम ₹1.5 लाख', 'ধারা 80C (EPF, PPF, ELSS, LIC…) – সর্বোচ্চ ₹1.5 লাখ'), 150000, 0, 150000, 5000)
            + field('d80d', L(lang, 'Section 80D – health insurance', 'धारा 80D – स्वास्थ्य बीमा', 'ধারা 80D – স্বাস্থ্য বিমা'), 25000, 0, 100000, 1000, slider=False)
            + field('hra', L(lang, 'HRA exemption', 'HRA छूट', 'HRA ছাড়'), 0, 0, 1000000, 5000, slider=False,
                    help=L(lang, 'Not sure? Use the <a href="hra-calculator">HRA calculator</a>.', 'पता नहीं? <a href="/hi/hra-calculator">HRA कैलकुलेटर</a> से निकालें।', 'জানেন না? <a href="/bn/hra-calculator">HRA ক্যালকুলেটরে</a> দেখুন।'))
            + field('home', L(lang, 'Home-loan interest – 24(b), max ₹2 lakh', 'होम लोन ब्याज – 24(b), अधिकतम ₹2 लाख', 'হোম লোনের সুদ – 24(b), সর্বোচ্চ ₹2 লাখ'), 0, 0, 200000, 5000, slider=False)
            + field('nps', L(lang, 'Own NPS – 80CCD(1B), max ₹50,000', 'अपना NPS – 80CCD(1B), अधिकतम ₹50,000', 'নিজের NPS – 80CCD(1B), সর্বোচ্চ ₹50,000'), 0, 0, 50000, 1000, slider=False)
            + field('oth', L(lang, 'Other (80E, 80G, 80TTA, professional tax…)', 'अन्य (80E, 80G, 80TTA, प्रोफ़ेशनल टैक्स…)', 'অন্য (80E, 80G, 80TTA, প্রফেশনাল ট্যাক্স…)'), 0, 0, 500000, 1000, slider=False))
    result = f'''                                <h2 class="h5 mb-3">{L(lang, 'Which regime saves you more?', 'किस व्यवस्था में ज़्यादा बचत?', 'কোন ব্যবস্থায় বেশি সাশ্রয়?')}</h2>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi" id="boxNew"><small>{L(lang, 'Tax – new regime', 'टैक्स – नई व्यवस्था', 'কর – নতুন ব্যবস্থা')}</small><b id="newTax">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi" id="boxOld"><small>{L(lang, 'Tax – old regime', 'टैक्स – पुरानी व्यवस्था', 'কর – পুরনো ব্যবস্থা')}</small><b id="oldTax">–</b></div></div>
                                </div>
                                <p id="verdict" class="mb-3"></p>
                                <div class="ng-kpi mb-2"><small>{L(lang, 'Break-even deductions', 'ब्रेक-ईवन कटौती', 'ব্রেক-ইভেন ছাড়')}</small><span class="ng-big" id="be">–</span></div>
                                <div class="ng-bar mb-1"><span id="bar" style="background:#138808"></span></div>
                                <p class="small text-muted mb-3" id="beNote"></p>
                                <h3 class="h6 mt-4">{L(lang, 'Break-even at other salaries', 'दूसरी सैलरी पर ब्रेक-ईवन', 'অন্য মাইনেতে ব্রেক-ইভেন')}</h3>
                                <table class="table table-sm ng-table">
                                    <thead><tr><th scope="col">{L(lang, 'Salary', 'सैलरी', 'মাইনে')}</th><th class="text-end" scope="col">{L(lang, 'New-regime tax', 'नई व्यवस्था टैक्स', 'নতুন ব্যবস্থার কর')}</th><th class="text-end" scope="col">{L(lang, 'Deductions needed', 'ज़रूरी कटौती', 'যতটা ছাড় লাগবে')}</th></tr></thead>
                                    <tbody id="tbl"></tbody>
                                </table>'''
    S = dict(
        cheaper=L(lang, '<b>The {r} regime is cheaper by {d}</b> a year.', '<b>{r} व्यवस्था {d} सालाना सस्ती है</b>।', '<b>{r} ব্যবস্থায় বছরে {d} কম কর</b>।'),
        new=L(lang, 'new', 'नई', 'নতুন'), old=L(lang, 'old', 'पुरानी', 'পুরনো'),
        same=L(lang, 'Both regimes give the same tax.', 'दोनों व्यवस्थाओं में टैक्स बराबर है।', 'দুই ব্যবস্থাতেই কর সমান।'),
        have=L(lang, 'You have {h} of deductions; the old regime needs at least {n} to match the new one.',
               'आपकी कटौतियाँ {h} हैं; पुरानी व्यवस्था को नई के बराबर आने के लिए कम से कम {n} चाहिए।',
               'আপনার ছাড় {h}; পুরনো ব্যবস্থাকে নতুনের সমান হতে অন্তত {n} লাগবে।'),
        zero=L(lang, 'Your new-regime tax is zero, so the old regime can at best equal it.',
               'नई व्यवस्था में आपका टैक्स शून्य है, इसलिए पुरानी व्यवस्था ज़्यादा से ज़्यादा उसके बराबर आ सकती है।',
               'নতুন ব্যবস্থায় আপনার কর শূন্য, তাই পুরনো ব্যবস্থা বড়জোর সমান হতে পারে।'),
        gap=L(lang, 'Add {g} more deductions and the old regime starts to win.', 'अगर {g} और कटौती हो, तो पुरानी व्यवस्था सस्ती पड़ने लगेगी।', 'আরও {g} ছাড় পেলে পুরনো ব্যবস্থা সস্তা হতে শুরু করবে।'),
        ahead=L(lang, 'You are {g} above the break-even, so the old regime saves you money.', 'आप ब्रेक-ईवन से {g} ऊपर हैं, इसलिए पुरानी व्यवस्था में बचत है।', 'আপনি ব্রেক-ইভেনের চেয়ে {g} এগিয়ে, তাই পুরনো ব্যবস্থায় সাশ্রয়।'),
        never=L(lang, 'n/a', 'लागू नहीं', 'প্রযোজ্য নয়'),
        lakh=L(lang, 'lakh', 'लाख', 'লাখ'),
    )
    script = 'var S = ' + json.dumps(S, ensure_ascii=False) + ';\n' + r'''        function oldTax(base, ded) { return NG.computeTax('old', Object.assign({}, base, { otherDed: ded })).total; }
        function breakEven(base) {
            var n = NG.computeTax('new', base).total, lo = 0, hi = base.gross + base.other;
            if (oldTax(base, hi) > n) return { n: n, d: null };
            for (var i = 0; i < 50; i++) { var m = (lo + hi) / 2; if (oldTax(base, m) <= n) hi = m; else lo = m; }
            var d = Math.ceil(hi / 1000) * 1000; if (d >= 1000 && oldTax(base, d - 1000) <= n) d -= 1000; return { n: n, d: d };
        }
        function calc() {
            var f = NG.inr, age = document.getElementById('age').value, sal = document.getElementById('salaried').checked;
            var base = { gross: NG.val('gross'), other: NG.val('other'), salaried: sal, ageGroup: age };
            var LIM = (NG.rules && NG.rules().limits) || { c80: 150000, ccd1b: 50000, homeLoan: 200000 };
            var ded = Math.min(NG.val('d80c'), LIM.c80) + NG.val('d80d') + NG.val('hra') + Math.min(NG.val('home'), LIM.homeLoan) +
                Math.min(NG.val('nps'), LIM.ccd1b) + NG.val('oth');
            var n = NG.computeTax('new', base).total, o = oldTax(base, ded);
            NG.setText('newTax', f(n)); NG.setText('oldTax', f(o));
            var best = n <= o ? 'new' : 'old';
            document.getElementById('boxNew').classList.toggle('ng-best', best === 'new');
            document.getElementById('boxOld').classList.toggle('ng-best', best === 'old');
            NG.setHTML('verdict', n === o ? S.same : S.cheaper.replace('{r}', S[best]).replace('{d}', f(Math.abs(n - o))));
            var be = breakEven(base);
            NG.setText('be', be.d === null ? S.never : f(be.d));
            document.getElementById('bar').style.width = (be.d ? Math.min(100, ded / be.d * 100) : 0) + '%';
            var note = be.d === null ? '' : S.have.replace('{h}', f(ded)).replace('{n}', f(be.d));
            if (be.d !== null) note += ' ' + (be.n === 0 ? S.zero : (ded < be.d ? S.gap.replace('{g}', f(be.d - ded)) : S.ahead.replace('{g}', f(ded - be.d))));
            NG.setText('beNote', note);
            var rows = '';
            [800000, 1000000, 1275000, 1500000, 1800000, 2000000, 2500000, 3000000].forEach(function (g) {
                var r = breakEven({ gross: g, other: 0, salaried: sal, ageGroup: age });
                rows += '<tr><td>₹ ' + (g / 1e5).toLocaleString('en-IN') + ' ' + S.lakh + '</td><td class="text-end">' + f(r.n) +
                    '</td><td class="text-end">' + (r.d === null ? S.never : f(r.d)) + '</td></tr>';
            });
            NG.setHTML('tbl', rows);
        }
        NG.bind(calc);'''
    return dict(
        lang=lang, alternates=ALL, slug='old-vs-new-tax-regime-calculator', image=IMG.format('old-vs-new-tax-regime-calculator'),
        title=L(lang, 'Old vs New Tax Regime Calculator FY 2026-27: Break-even | Nivesguru',
                'पुरानी बनाम नई कर व्यवस्था कैलकुलेटर FY 2026-27: ब्रेक-ईवन | Nivesguru',
                'পুরনো বনাম নতুন কর ব্যবস্থা ক্যালকুলেটর FY 2026-27: ব্রেক-ইভেন | Nivesguru'),
        description=L(lang, 'Which tax regime is better for you in FY 2026-27? Compare old vs new regime tax and see the break-even deductions you need for the old regime to win, at any salary.',
                      'FY 2026-27 में आपके लिए कौन-सी कर व्यवस्था बेहतर है? पुरानी और नई व्यवस्था का टैक्स मिलाएँ और देखें कि पुरानी व्यवस्था को फ़ायदेमंद बनाने के लिए कितनी कटौती चाहिए।',
                      'FY 2026-27-এ আপনার জন্য কোন কর ব্যবস্থা ভালো? পুরনো আর নতুন ব্যবস্থার কর মেলান আর দেখুন পুরনো ব্যবস্থা লাভজনক হতে কত ছাড় লাগবে।'),
        app_name=L(lang, 'Old vs New Tax Regime Calculator', 'पुरानी बनाम नई कर व्यवस्था कैलकुलेटर', 'পুরনো বনাম নতুন কর ব্যবস্থা ক্যালকুলেটর'),
        h1=L(lang, 'Old vs New Tax Regime Calculator FY 2026-27 (Break-even)', 'पुरानी बनाम नई कर व्यवस्था कैलकुलेटर FY 2026-27 (ब्रेक-ईवन)', 'পুরনো বনাম নতুন কর ব্যবস্থা ক্যালকুলেটর FY 2026-27 (ব্রেক-ইভেন)'),
        crumb=L(lang, 'Old vs New Regime Calculator', 'पुरानी बनाम नई व्यवस्था', 'পুরনো বনাম নতুন ব্যবস্থা'),
        tagline=L(lang, 'Side-by-side tax · break-even deductions for your salary · 80C, 80D, HRA, home loan, NPS',
                  'दोनों का टैक्स साथ-साथ · आपकी सैलरी पर ब्रेक-ईवन कटौती · 80C, 80D, HRA, होम लोन, NPS',
                  'দুটোর কর পাশাপাশি · আপনার মাইনেতে ব্রেক-ইভেন ছাড় · 80C, 80D, HRA, হোম লোন, NPS'),
        basis=L(lang, 'Finance Act 2025 slabs, unchanged for FY 2026-27', 'फ़ाइनेंस एक्ट 2025 के स्लैब, FY 2026-27 में अपरिवर्तित', 'ফিনান্স অ্যাক্ট 2025-এর স্ল্যাব, FY 2026-27-এ অপরিবর্তিত'),
        form=form, result=result, script=script, content=REG_CONTENT[lang], faqs=REG_FAQ[lang])


def be_table(lang):
    """Break-even table, worked out from tax_rules.CURRENT (tax_blocks refreshes it between the markers)."""
    hd = L(lang, ('Salary', 'New-regime tax', 'Old-regime deductions needed to match'),
           ('सैलरी', 'नई व्यवस्था में टैक्स', 'पुरानी व्यवस्था में बराबरी के लिए कटौती'),
           ('মাইনে', 'নতুন ব্যবস্থায় কর', 'পুরনো ব্যবস্থায় সমান হতে ছাড়'))
    return f'''                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>{hd[0]}</th><th>{hd[1]}</th><th>{hd[2]}</th></tr></thead>
{tax_blocks.marked('be-table', lang, ind=' ' * 24)}
                    </table></div>
'''


REG_CONTENT = {
    'en': '''                    <h2>What "break-even" means</h2>
                    <p>The new regime has lower slab rates and no tax up to ₹12 lakh of taxable income, but it allows almost no
                        deductions. The old regime has higher rates but lets you subtract 80C, 80D, HRA, home-loan interest and
                        NPS. The <b>break-even</b> is the total of those deductions at which both regimes give the same tax. Above
                        it, the old regime is cheaper; below it, the new regime wins.</p>

                    <h2>Break-even deductions by salary (FY 2026-27, below 60)</h2>
''' + '@@BE@@' + '''                    <!-- taxrules:be-note -->
                    <p class="small">Salaried, standard deduction included (₹75,000 new, ₹50,000 old), 4% cess, no
                        other income. "Deductions" means everything you subtract in the old regime besides the
                        standard deduction.</p>
                    <!-- /taxrules:be-note -->
                    <p>Two things stand out. Up to ₹12.75 lakh, the new regime charges no tax at all, so the old regime can only
                        tie. And above ₹24 lakh, both regimes charge 30% at the margin, so the break-even stays at about
                        ₹8 lakh of deductions, which only people with a large HRA plus a home loan reach.</p>

                    <h2>How much can you realistically deduct?</h2>
                    <!-- taxrules:deduction-list -->
                    <ul>
                        <li>Section 80C: up to ₹1,50,000 (EPF often fills much of it on its own)</li>
                        <li>Section 80D: ₹25,000 for your family, plus ₹25,000–₹50,000 for parents</li>
                        <li>NPS 80CCD(1B): ₹50,000</li>
                        <li>Home-loan interest, Section 24(b): up to ₹2,00,000 on a self-occupied home</li>
                        <li>HRA exemption: depends on rent and salary (use the <a href="hra-calculator">HRA
                            calculator</a>)</li>
                    </ul>
                    <!-- /taxrules:deduction-list -->
                    <p>Without HRA or a home loan, most people top out around ₹2.25–3 lakh, well below the break-even for
                        salaries above ₹12.75 lakh. That is why the new regime is the better choice for most salaried people.</p>

                    <h2>Example</h2>
                    <p>Suppose Ankit earns ₹15 lakh, has ₹1.5 lakh in 80C and ₹25,000 in 80D. New regime: ₹97,500. Old regime:
                        about ₹2,03,000. He needs ₹5.44 lakh of deductions to break even. If he paid ₹30,000 a month in rent in a
                        metro and claimed an HRA exemption of about ₹2.85 lakh, plus ₹50,000 in NPS, he would reach about ₹5.1 lakh: still
                        just short, so the new regime remains slightly cheaper.</p>

                    <h2>Can you switch every year?</h2>
                    <p>Salaried people can choose either regime every year when filing the return (and tell the employer at the
                        start of the year for TDS). People with business income can switch back to the old regime only once.</p>

                    <h2>Related calculators</h2>
                    <p><a href="income-tax-calculator">Income tax calculator</a> · <a href="80c-tax-saving-calculator">80C tax-saving planner</a> ·
                        <a href="hra-calculator">HRA calculator</a> · <a href="rent-receipt-generator">Rent receipt generator</a> ·
                        <a href="salary-calculator">In-hand salary calculator</a> · <a href="advance-tax-calculator">Advance tax calculator</a></p>
''',
    'hi': '''                    <h2>"ब्रेक-ईवन" का मतलब</h2>
                    <p>नई व्यवस्था में स्लैब दरें कम हैं और ₹12 लाख तक की कर योग्य आय पर टैक्स नहीं, लेकिन कटौतियाँ लगभग नहीं
                        मिलतीं। पुरानी व्यवस्था में दरें ज़्यादा हैं, पर 80C, 80D, HRA, होम लोन ब्याज और NPS घटा सकते हैं।
                        <b>ब्रेक-ईवन</b> वह कुल कटौती है जिस पर दोनों व्यवस्थाओं में टैक्स बराबर हो जाता है। उससे ज़्यादा कटौती हो तो
                        पुरानी व्यवस्था सस्ती, कम हो तो नई।</p>

                    <h2>सैलरी के हिसाब से ब्रेक-ईवन कटौती (FY 2026-27, 60 से कम उम्र)</h2>
''' + '@@BE@@' + '''                    <p class="small">नौकरीपेशा, स्टैंडर्ड डिडक्शन शामिल (नई में ₹75,000, पुरानी में ₹50,000), 4% सेस, कोई और आय नहीं।
                        "कटौती" यानी स्टैंडर्ड डिडक्शन के अलावा पुरानी व्यवस्था में जो कुछ भी घटाते हैं।</p>
                    <p>दो बातें साफ़ दिखती हैं। ₹12.75 लाख तक नई व्यवस्था में टैक्स ही नहीं है, इसलिए पुरानी बस बराबरी कर सकती है।
                        और ₹24 लाख से ऊपर दोनों में आख़िरी दर 30% है, इसलिए ब्रेक-ईवन लगभग ₹8 लाख कटौती पर टिक जाता है, जहाँ तक
                        बड़ा HRA और होम लोन दोनों वाले ही पहुँचते हैं।</p>

                    <h2>असल में कितनी कटौती मिल सकती है?</h2>
                    <ul>
                        <li>धारा 80C: ₹1,50,000 तक (अक्सर EPF से ही काफ़ी भर जाता है)</li>
                        <li>धारा 80D: परिवार के लिए ₹25,000, और माता-पिता के लिए ₹25,000–₹50,000</li>
                        <li>NPS 80CCD(1B): ₹50,000</li>
                        <li>होम लोन ब्याज, धारा 24(b): अपने रहने वाले घर पर ₹2,00,000 तक</li>
                        <li>HRA छूट: किराए और सैलरी पर निर्भर (<a href="/hi/hra-calculator">HRA कैलकुलेटर</a> देखें)</li>
                    </ul>
                    <p>HRA या होम लोन के बिना ज़्यादातर लोग ₹2.25–3 लाख तक ही पहुँचते हैं, जो ₹12.75 लाख से ऊपर की सैलरी के
                        ब्रेक-ईवन से काफ़ी कम है। इसीलिए ज़्यादातर नौकरीपेशा लोगों के लिए नई व्यवस्था बेहतर है।</p>

                    <h2>उदाहरण</h2>
                    <p>मान लीजिए अंकित की सैलरी ₹15 लाख है, 80C में ₹1.5 लाख और 80D में ₹25,000। नई व्यवस्था: ₹97,500। पुरानी:
                        लगभग ₹2,03,000। ब्रेक-ईवन के लिए उन्हें ₹5.44 लाख कटौती चाहिए। अगर वे मेट्रो में ₹30,000 महीना किराया देकर
                        लगभग ₹2.85 लाख HRA छूट लें और ₹50,000 NPS में डालें, तो कुल लगभग ₹5.1 लाख होगा: फिर भी थोड़ा कम, इसलिए
                        नई व्यवस्था थोड़ी सस्ती रहेगी।</p>

                    <h2>क्या हर साल व्यवस्था बदल सकते हैं?</h2>
                    <p>नौकरीपेशा लोग हर साल रिटर्न भरते समय कोई भी व्यवस्था चुन सकते हैं (TDS के लिए साल की शुरुआत में कंपनी को बता
                        दें)। व्यवसाय की आय वालों को पुरानी व्यवस्था में सिर्फ़ एक बार लौटने की छूट है।</p>

                    <h2>ये कैलकुलेटर भी काम आएँगे</h2>
                    <p><a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a> · <a href="/hi/80c-tax-saving-calculator">80C टैक्स बचत प्लानर</a> ·
                        <a href="/hi/hra-calculator">HRA कैलकुलेटर</a> · <a href="/hi/rent-receipt-generator">किराया रसीद जनरेटर</a> ·
                        <a href="/hi/salary-calculator">इन-हैंड सैलरी</a> · <a href="/hi/advance-tax-calculator">एडवांस टैक्स</a></p>
''',
    'bn': '''                    <h2>"ব্রেক-ইভেন" মানে কী</h2>
                    <p>নতুন ব্যবস্থায় স্ল্যাবের হার কম আর ₹12 লাখ পর্যন্ত করযোগ্য আয়ে কর নেই, কিন্তু ছাড় প্রায় নেই। পুরনো ব্যবস্থায়
                        হার বেশি, তবে 80C, 80D, HRA, হোম লোনের সুদ আর NPS বাদ দেওয়া যায়। <b>ব্রেক-ইভেন</b> হল সেই মোট ছাড়, যেখানে
                        দুই ব্যবস্থায় কর সমান হয়। তার বেশি ছাড় থাকলে পুরনো ব্যবস্থা সস্তা, কম থাকলে নতুন।</p>

                    <h2>মাইনে অনুযায়ী ব্রেক-ইভেন ছাড় (FY 2026-27, 60-এর কম বয়স)</h2>
''' + '@@BE@@' + '''                    <p class="small">চাকরিজীবী, স্ট্যান্ডার্ড ডিডাকশন ধরা হয়েছে (নতুনে ₹75,000, পুরনোতে ₹50,000), 4% সেস, অন্য আয় নেই।
                        "ছাড়" মানে স্ট্যান্ডার্ড ডিডাকশন বাদে পুরনো ব্যবস্থায় যা কিছু বাদ দেন।</p>
                    <p>দুটো জিনিস চোখে পড়ে। ₹12.75 লাখ পর্যন্ত নতুন ব্যবস্থায় কোনো কর নেই, তাই পুরনো বড়জোর সমান হতে পারে। আর
                        ₹24 লাখের ওপরে দুটোতেই শেষ হার 30%, তাই ব্রেক-ইভেন প্রায় ₹8 লাখ ছাড়ে আটকে থাকে, যেখানে বড় HRA আর হোম লোন
                        দুটোই থাকলে তবে পৌঁছনো যায়।</p>

                    <h2>বাস্তবে কতটা ছাড় পাওয়া যায়?</h2>
                    <ul>
                        <li>ধারা 80C: ₹1,50,000 পর্যন্ত (প্রায়ই EPF দিয়েই অনেকটা ভরে যায়)</li>
                        <li>ধারা 80D: পরিবারের জন্য ₹25,000, আর বাবা-মায়ের জন্য ₹25,000–₹50,000</li>
                        <li>NPS 80CCD(1B): ₹50,000</li>
                        <li>হোম লোনের সুদ, ধারা 24(b): নিজের থাকার বাড়িতে ₹2,00,000 পর্যন্ত</li>
                        <li>HRA ছাড়: ভাড়া আর মাইনের ওপর নির্ভর (<a href="/bn/hra-calculator">HRA ক্যালকুলেটর</a> দেখুন)</li>
                    </ul>
                    <p>HRA বা হোম লোন ছাড়া বেশিরভাগ মানুষ ₹2.25–3 লাখ পর্যন্তই পৌঁছন, যা ₹12.75 লাখের বেশি মাইনের ব্রেক-ইভেনের চেয়ে
                        অনেক কম। তাই বেশিরভাগ চাকরিজীবীর জন্য নতুন ব্যবস্থাই ভালো।</p>

                    <h2>উদাহরণ</h2>
                    <p>ধরা যাক অঙ্কিতের মাইনে ₹15 লাখ, 80C-তে ₹1.5 লাখ আর 80D-তে ₹25,000। নতুন ব্যবস্থা: ₹97,500। পুরনো: প্রায়
                        ₹2,03,000। ব্রেক-ইভেনে পৌঁছতে তাঁর ₹5.44 লাখ ছাড় লাগবে। মেট্রোতে মাসে ₹30,000 ভাড়া দিয়ে প্রায় ₹2.85 লাখ HRA
                        ছাড় আর NPS-এ ₹50,000 রাখলে মোট প্রায় ₹5.1 লাখ হয়: তবুও একটু কম, তাই নতুন ব্যবস্থা সামান্য সস্তা থাকবে।</p>

                    <h2>প্রতি বছর কি ব্যবস্থা বদলানো যায়?</h2>
                    <p>চাকরিজীবীরা প্রতি বছর রিটার্ন জমার সময় যেকোনো ব্যবস্থা বাছতে পারেন (TDS-এর জন্য বছরের শুরুতে অফিসকে জানিয়ে দিন)।
                        ব্যবসার আয় থাকলে পুরনো ব্যবস্থায় ফেরার সুযোগ একবারই।</p>

                    <h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>
                    <p><a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটর</a> · <a href="/bn/hra-calculator">HRA ক্যালকুলেটর</a> ·
                        <a href="/bn/rent-receipt-generator">ভাড়ার রসিদ জেনারেটর</a> · <a href="/bn/salary-calculator">ইন-হ্যান্ড স্যালারি</a> ·
                        <a href="/bn/advance-tax-calculator">অ্যাডভান্স ট্যাক্স</a></p>
''',
}
for _l in REG_CONTENT:
    REG_CONTENT[_l] = REG_CONTENT[_l].replace('@@BE@@', be_table(_l))

REG_FAQ = {
    'en': [
        ('Which tax regime is better for a ₹15 lakh salary?',
         'For most people the new regime. At ₹15 lakh the new regime tax is ₹97,500, and the old regime only matches it if your deductions besides the standard deduction add up to about ₹5.44 lakh, which usually needs both a large HRA and a home loan.'),
        ('What is the break-even deduction between the old and new regime?',
         'It depends on salary. For FY 2026-27 it is about ₹5.44 lakh at ₹15 lakh, ₹6.42 lakh at ₹18 lakh, ₹7.09 lakh at ₹20 lakh and about ₹8 lakh at ₹25 lakh and above.'),
        ('Is income up to ₹12.75 lakh tax-free in the new regime?',
         'Yes, for salaried people. The ₹75,000 standard deduction brings taxable income to ₹12 lakh, and the Section 87A rebate cancels the tax on it. The rebate does not apply to special-rate income such as capital gains.'),
        ('Can a salaried person switch between regimes every year?',
         'Yes. Salaried people without business income can pick either regime each year when filing the return. People with business or professional income can switch back to the old regime only once.'),
        ('Which deductions are allowed in the new regime?',
         'The standard deduction of ₹75,000, the employer\'s NPS contribution under 80CCD(2) and a few others such as Agniveer corpus. 80C, 80D, HRA and home-loan interest on a self-occupied home are not allowed.'),
    ],
    'hi': [
        ('₹15 लाख सैलरी पर कौन-सी व्यवस्था बेहतर है?',
         'ज़्यादातर लोगों के लिए नई। ₹15 लाख पर नई व्यवस्था का टैक्स ₹97,500 है, और पुरानी व्यवस्था तभी बराबर आती है जब स्टैंडर्ड डिडक्शन के अलावा कटौतियाँ लगभग ₹5.44 लाख हों, जिसके लिए आम तौर पर बड़ा HRA और होम लोन दोनों चाहिए।'),
        ('पुरानी और नई व्यवस्था के बीच ब्रेक-ईवन कटौती कितनी है?',
         'यह सैलरी पर निर्भर है। FY 2026-27 में ₹15 लाख पर लगभग ₹5.44 लाख, ₹18 लाख पर ₹6.42 लाख, ₹20 लाख पर ₹7.09 लाख और ₹25 लाख या ज़्यादा पर लगभग ₹8 लाख।'),
        ('क्या नई व्यवस्था में ₹12.75 लाख तक की आय टैक्स-फ़्री है?',
         'हाँ, नौकरीपेशा लोगों के लिए। ₹75,000 स्टैंडर्ड डिडक्शन से कर योग्य आय ₹12 लाख रह जाती है और धारा 87A की रिबेट उस पर टैक्स ख़त्म कर देती है। कैपिटल गेन जैसी विशेष दर वाली आय पर यह रिबेट नहीं मिलती।'),
        ('क्या नौकरीपेशा व्यक्ति हर साल व्यवस्था बदल सकता है?',
         'हाँ। बिना व्यवसाय आय वाले नौकरीपेशा लोग हर साल रिटर्न भरते समय कोई भी व्यवस्था चुन सकते हैं। व्यवसाय या प्रोफ़ेशन की आय वाले पुरानी व्यवस्था में सिर्फ़ एक बार लौट सकते हैं।'),
        ('नई व्यवस्था में कौन-सी कटौतियाँ मिलती हैं?',
         '₹75,000 का स्टैंडर्ड डिडक्शन, 80CCD(2) में नियोक्ता का NPS योगदान और अग्निवीर कॉर्पस जैसी कुछ और। 80C, 80D, HRA और अपने घर के होम लोन का ब्याज नहीं मिलता।'),
    ],
    'bn': [
        ('₹15 লাখ মাইনেতে কোন ব্যবস্থা ভালো?',
         'বেশিরভাগ মানুষের জন্য নতুন। ₹15 লাখে নতুন ব্যবস্থার কর ₹97,500, আর পুরনো ব্যবস্থা তখনই সমান হয় যখন স্ট্যান্ডার্ড ডিডাকশন বাদে ছাড় প্রায় ₹5.44 লাখ, যার জন্য সাধারণত বড় HRA আর হোম লোন দুটোই লাগে।'),
        ('পুরনো আর নতুন ব্যবস্থার ব্রেক-ইভেন ছাড় কত?',
         'মাইনের ওপর নির্ভর করে। FY 2026-27-এ ₹15 লাখে প্রায় ₹5.44 লাখ, ₹18 লাখে ₹6.42 লাখ, ₹20 লাখে ₹7.09 লাখ আর ₹25 লাখ বা তার বেশিতে প্রায় ₹8 লাখ।'),
        ('নতুন ব্যবস্থায় কি ₹12.75 লাখ পর্যন্ত আয় করমুক্ত?',
         'হ্যাঁ, চাকরিজীবীদের জন্য। ₹75,000 স্ট্যান্ডার্ড ডিডাকশনে করযোগ্য আয় ₹12 লাখ হয়, আর ধারা 87A-র রিবেট তার ওপর কর মুছে দেয়। ক্যাপিটাল গেনের মতো বিশেষ হারের আয়ে এই রিবেট নেই।'),
        ('চাকরিজীবী কি প্রতি বছর ব্যবস্থা বদলাতে পারেন?',
         'হ্যাঁ। ব্যবসার আয় নেই এমন চাকরিজীবীরা প্রতি বছর রিটার্ন জমার সময় যেকোনো ব্যবস্থা বাছতে পারেন। ব্যবসা বা পেশার আয় থাকলে পুরনো ব্যবস্থায় একবারই ফেরা যায়।'),
        ('নতুন ব্যবস্থায় কোন কোন ছাড় পাওয়া যায়?',
         '₹75,000 স্ট্যান্ডার্ড ডিডাকশন, 80CCD(2)-তে নিয়োগকর্তার NPS অবদান আর অগ্নিবীর কর্পাসের মতো আরও কয়েকটা। 80C, 80D, HRA আর নিজের বাড়ির হোম লোনের সুদ পাওয়া যায় না।'),
    ],
}

if __name__ == '__main__':
    for fn in (rent_page, advance_page, regime_page):
        for lang in ALL:
            p = fn(lang)
            page(p)
            print('built', lang, p['slug'])
