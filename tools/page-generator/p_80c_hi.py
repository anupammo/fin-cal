from base import field, select, check

AGE = [('normal', '60 वर्ष से कम'), ('senior', '60 से 79 वर्ष'), ('super', '80 वर्ष या अधिक')]

form = (field('sal', 'सालाना वेतन (ग्रॉस)', 1500000, 300000, 5000000, 10000)
        + select('age', 'आपकी उम्र', AGE, 'normal')
        + '''        <h3 class="h6 mt-4 mb-2">इस साल धारा 80C में निवेश (सीमा ₹1.5 लाख)</h3>
''' + field('epf', 'आपका EPF / VPF योगदान', 72000, 0, 300000, 1000, slider=False,
                help='आमतौर पर बेसिक वेतन का 12%; अपनी सैलरी स्लिप देखें।')
        + field('ppf', 'PPF जमा', 0, 0, 150000, 5000, slider=False)
        + field('elss', 'ELSS म्यूचुअल फंड', 0, 0, 150000, 5000, slider=False)
        + field('lic', 'जीवन बीमा प्रीमियम', 0, 0, 150000, 1000, slider=False)
        + field('homep', 'होम लोन का चुकाया गया मूलधन', 0, 0, 300000, 5000, slider=False)
        + field('fees', 'बच्चों की ट्यूशन फ़ीस (अधिकतम 2 बच्चे)', 0, 0, 300000, 5000, slider=False)
        + field('oth', 'NSC, टैक्स-सेवर FD, SSY, SCSS आदि', 0, 0, 300000, 5000, slider=False)
        + '''        <h3 class="h6 mt-4 mb-2">80C के अलावा</h3>
''' + field('nps', 'अपना NPS योगदान – 80CCD(1B), अतिरिक्त ₹50,000', 0, 0, 50000, 1000, slider=False)
        + field('hself', 'अपने, जीवनसाथी, बच्चों का स्वास्थ्य बीमा – 80D', 0, 0, 50000, 1000, slider=False)
        + field('hpar', 'माता-पिता का स्वास्थ्य बीमा – 80D', 0, 0, 50000, 1000, slider=False)
        + check('parSen', 'मेरे माता-पिता 60 वर्ष या उससे अधिक के हैं', False)
        + '''        <details class="mb-3">
            <summary class="fw-semibold mb-2">पुरानी व्यवस्था की अन्य कटौतियाँ (वैकल्पिक)</summary>
''' + field('hra', 'HRA छूट', 0, 0, 1000000, 5000, slider=False,
                help='इसे <a href="/hra-calculator">HRA कैलकुलेटर</a> से निकालें।')
        + field('hint', 'होम लोन ब्याज – धारा 24(b), अधिकतम ₹2 लाख', 0, 0, 200000, 5000, slider=False)
        + '''        </details>
''')

result = '''                                <h2 class="h5 mb-3">आपकी टैक्स बचत की स्थिति</h2>
                                <div class="ng-kpi mb-2"><small>धारा 80C में इस्तेमाल</small><span class="ng-big" id="used">–</span></div>
                                <div class="ng-bar mb-1"><span id="bUsed" style="background:#138808"></span></div>
                                <p class="small text-muted mb-3" id="room"></p>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi" id="boxNew"><small>टैक्स – नई व्यवस्था</small><b id="newTax">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi" id="boxOld"><small>टैक्स – पुरानी व्यवस्था</small><b id="oldTax">–</b></div></div>
                                </div>
                                <p id="verdict" class="mb-3"></p>
                                <p id="tip" class="mb-3"></p>
                                <table class="table ng-table">
                                    <thead><tr><th scope="col">कटौती (पुरानी व्यवस्था)</th><th class="text-end" scope="col">मिलने वाली</th></tr></thead>
                                    <tbody id="ded"></tbody>
                                </table>'''

script = r'''        function calc() {
            var f = NG.inr, age = document.getElementById('age').value;
            var raw80c = NG.val('epf') + NG.val('ppf') + NG.val('elss') + NG.val('lic') + NG.val('homep') + NG.val('fees') + NG.val('oth');
            var LIM = (NG.rules && NG.rules().limits) || { c80: 150000, ccd1b: 50000, d80Self: 25000, d80SelfSenior: 50000, d80Parents: 25000, d80ParentsSenior: 50000, homeLoan: 200000 };
            var C80 = LIM.c80, c80 = Math.min(raw80c, C80), room = C80 - c80;
            var nps = Math.min(NG.val('nps'), LIM.ccd1b);
            var selfCap = age === 'normal' ? LIM.d80Self : LIM.d80SelfSenior;
            var parCap = document.getElementById('parSen').checked ? LIM.d80ParentsSenior : LIM.d80Parents;
            var d80 = Math.min(NG.val('hself'), selfCap) + Math.min(NG.val('hpar'), parCap);
            var base = { gross: NG.val('sal'), salaried: true, ageGroup: age, ded80D: d80, nps1B: nps,
                         hra: NG.val('hra'), homeLoan: NG.val('hint') };
            var o = NG.computeTax('old', Object.assign({ ded80C: c80 }, base));
            var full = NG.computeTax('old', Object.assign({ ded80C: C80 }, base));
            var n = NG.computeTax('new', base);
            NG.setText('used', f(c80) + ' / ' + f(C80));
            document.getElementById('bUsed').style.width = (c80 / C80 * 100) + '%';
            NG.setText('room', room > 0 ? '80C में ' + f(room) + ' की गुंजाइश बाकी है।' :
                (raw80c > C80 ? 'सीमा पूरी: सीमा से ऊपर के ' + f(raw80c - C80) + ' पर कोई अतिरिक्त कटौती नहीं मिलती।' : 'सीमा पूरी तरह इस्तेमाल हो चुकी है।'));
            NG.setText('newTax', f(n.total)); NG.setText('oldTax', f(o.total));
            var best = n.total <= o.total ? 'new' : 'old';
            document.getElementById('boxNew').classList.toggle('ng-best', best === 'new');
            document.getElementById('boxOld').classList.toggle('ng-best', best === 'old');
            var diff = Math.abs(n.total - o.total), name = best === 'new' ? 'नई' : 'पुरानी';
            NG.setHTML('verdict', diff === 0 ? 'दोनों व्यवस्थाओं में टैक्स बराबर है।' :
                '<b>' + name + ' व्यवस्था सालाना ' + f(diff) + ' सस्ती है।</b>' +
                (best === 'new' ? ' नई व्यवस्था में 80C, 80D और NPS 80CCD(1B) की कटौती नहीं मिलती, इसलिए सिर्फ़ टैक्स के लिए नहीं, अपने लक्ष्यों के लिए निवेश करें।' : ''));
            var save = o.total - full.total;
            NG.setHTML('tip', room > 0 && save > 0 ?
                'बाकी <b>' + f(room) + '</b> 80C में लगाने से पुरानी व्यवस्था का टैक्स <b>' + f(save) + '</b> कम होगा' +
                (full.total < n.total ? ' — और तब पुरानी व्यवस्था बेहतर हो जाएगी।' : (best === 'new' ? ', लेकिन नई व्यवस्था फिर भी सस्ती रहेगी।' : '।')) :
                (room > 0 ? 'और 80C निवेश से आपका टैक्स कम नहीं होगा।' : ''));
            function r(l, v) { return '<tr><td>' + l + '</td><td class="text-end">' + f(v) + '</td></tr>'; }
            NG.setHTML('ded', r('स्टैंडर्ड डिडक्शन', o.stdDeduction) + r('धारा 80C', c80) + r('NPS 80CCD(1B)', nps) +
                r('धारा 80D', d80) + r('HRA + होम लोन ब्याज', NG.val('hra') + Math.min(NG.val('hint'), LIM.homeLoan)) +
                '<tr><td><b>कर योग्य आय (पुरानी)</b></td><td class="text-end"><b>' + f(o.taxable) + '</b></td></tr>');
        }
        NG.bind(calc);'''

content = '''                    <h2>यह 80C प्लानर कैसे इस्तेमाल करें</h2>
                    <p>अपना वेतन और इस वित्तीय वर्ष में टैक्स बचाने वाले निवेश डालें। प्लानर आपके धारा 80C निवेशों को
                        <b>₹1.5 लाख की सीमा</b> से मिलाता है, NPS और स्वास्थ्य बीमा की अतिरिक्त कटौतियाँ जोड़ता है, और
                        FY 2026-27 के लिए <b>पुरानी और नई दोनों व्यवस्थाओं</b> में आपका टैक्स दिखाता है। साथ ही बताता है कि
                        80C की बची हुई गुंजाइश से असल में कितना टैक्स बचेगा — ताकि आप टैक्स के लिए तभी निवेश करें जब
                        उसका फ़ायदा हो।</p>
                    <p><b>अंतिम तारीख:</b> FY 2026-27 के लिए निवेश <b>31 मार्च 2027</b> तक करना होगा। ज़्यादातर नियोक्ता
                        जनवरी–फ़रवरी में प्रूफ़ माँगते हैं, इसलिए उससे पहले योजना बना लें।</p>

                    <h2>क्या 80C अब भी काम का है?</h2>
                    <p>केवल <b>पुरानी कर व्यवस्था</b> में। नई व्यवस्था — जो FY 2023-24 से डिफ़ॉल्ट है — में 80C, 80D और
                        80CCD(1B) की कटौती नहीं मिलती। ₹12 लाख तक की कर योग्य आय (वेतनभोगी लोगों के लिए ₹12.75 लाख) पर
                        शून्य टैक्स और कम स्लैब दरों की वजह से ज़्यादातर लोगों के लिए नई व्यवस्था सस्ती है, जब तक उनकी
                        कटौतियाँ बड़ी न हों। नियोक्ता का NPS योगदान (80CCD(2)) अकेली कटौती है जो दोनों व्यवस्थाओं में मिलती है।</p>

                    <h2>धारा 80C के विकल्पों की तुलना (दिसंबर 2026)</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>विकल्प</th><th>रिटर्न</th><th>लॉक-इन</th><th>रिटर्न पर टैक्स</th></tr></thead>
                        <tbody>
                            <tr><td><a href="/epf-calculator">EPF / VPF</a></td><td>8.25% (FY 2025-26)</td><td>रिटायरमेंट तक*</td><td>टैक्स-फ्री (सीमाओं के साथ)</td></tr>
                            <tr><td><a href="/hi/ppf-calculator">PPF</a></td><td>7.1%</td><td>15 वर्ष</td><td>टैक्स-फ्री</td></tr>
                            <tr><td><a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि (SSY)</a></td><td>8.2%</td><td>बेटी के 21 वर्ष होने तक</td><td>टैक्स-फ्री</td></tr>
                            <tr><td>ELSS म्यूचुअल फंड</td><td>बाज़ार पर आधारित</td><td>3 वर्ष</td><td>साल में ₹1.25 लाख से ऊपर LTCG टैक्स</td></tr>
                            <tr><td><a href="/hi/national-savings-certificate-nsc-calculator">NSC</a></td><td>7.7%</td><td>5 वर्ष</td><td>कर योग्य</td></tr>
                            <tr><td><a href="/hi/senior-citizens-savings-scheme-scss-calculator">SCSS</a> (60+)</td><td>8.2%</td><td>5 वर्ष</td><td>कर योग्य</td></tr>
                            <tr><td>टैक्स-सेवर बैंक FD</td><td>बैंक की दर</td><td>5 वर्ष</td><td>कर योग्य</td></tr>
                            <tr><td>जीवन बीमा प्रीमियम</td><td>—</td><td>पॉलिसी अवधि</td><td>भुगतान आमतौर पर टैक्स-फ्री</td></tr>
                            <tr><td>होम लोन मूलधन, ट्यूशन फ़ीस</td><td>—</td><td>—</td><td>—</td></tr>
                        </tbody>
                    </table></div>
                    <p class="small">*कुछ ज़रूरतों के लिए आंशिक निकासी की अनुमति है। छोटी बचत योजनाओं की दरें
                        अक्टूबर–दिसंबर 2026 की हैं और हर तिमाही बदल सकती हैं।</p>

                    <h2>₹1.5 लाख के अलावा: अन्य कटौतियाँ</h2>
                    <ul>
                        <li><b>NPS – 80CCD(1B):</b> अपने NPS योगदान पर 80C के ऊपर अतिरिक्त ₹50,000।</li>
                        <li><b>स्वास्थ्य बीमा – 80D:</b> अपने, जीवनसाथी और बच्चों के लिए ₹25,000 तक (आप 60+ हों तो ₹50,000),
                            और माता-पिता के लिए ₹25,000 तक (वे 60+ हों तो ₹50,000)। ₹5,000 तक का प्रिवेंटिव हेल्थ चेक-अप
                            इन्हीं सीमाओं में शामिल है।</li>
                        <li><b>नियोक्ता का NPS – 80CCD(2):</b> दोनों व्यवस्थाओं में मिलता है।</li>
                        <li><b>HRA और होम लोन ब्याज (24(b)):</b> केवल पुरानी व्यवस्था में।</li>
                    </ul>

                    <h2>उदाहरण</h2>
                    <p>₹15 लाख कमाने वाले वेतनभोगी व्यक्ति, जिनका ₹72,000 EPF और ₹25,000 स्वास्थ्य बीमा है, नई व्यवस्था
                        में लगभग <b>₹97,500</b> और पुरानी व्यवस्था में लगभग <b>₹2.27 लाख</b> टैक्स देंगे। 80C की बाकी ₹78,000
                        की गुंजाइश भरने से पुरानी व्यवस्था में लगभग ₹24,300 बचेंगे — फिर भी नई व्यवस्था कहीं सस्ती रहेगी।
                        ऐसे व्यक्ति के लिए अतिरिक्त 80C निवेश टैक्स के लिए नहीं, सिर्फ़ अपने फ़ायदे के लिए (जैसे सुरक्षित
                        लंबी बचत के लिए PPF) समझदारी है।</p>

                    <h2>संबंधित कैलकुलेटर</h2>
                    <p><a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर (नई बनाम पुरानी)</a> · <a href="/hi/ppf-calculator">PPF कैलकुलेटर</a> ·
                        <a href="/hi/national-pension-system-nps-calculator">NPS कैलकुलेटर</a> · <a href="/hi/hra-calculator">HRA कैलकुलेटर</a> · <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई कर व्यवस्था</a> · <a href="/hi/rent-receipt-generator">किराया रसीद जनरेटर</a> · <a href="/hi/advance-tax-calculator">एडवांस टैक्स कैलकुलेटर</a></p>
'''

faqs = [
    ('धारा 80C में अधिकतम कितनी कटौती मिलती है?',
     'एक वित्तीय वर्ष में ₹1.5 लाख — सभी योग्य निवेशों और भुगतानों को मिलाकर: EPF, PPF, ELSS, जीवन बीमा, होम लोन मूलधन, ट्यूशन फ़ीस, NSC, टैक्स-सेवर FD, SSY और SCSS।'),
    ('क्या नई कर व्यवस्था में 80C का फ़ायदा मिलता है?',
     'नहीं। धारा 80C, 80D और 80CCD(1B) की कटौती केवल पुरानी व्यवस्था में मिलती है। नई व्यवस्था में केवल स्टैंडर्ड डिडक्शन और नियोक्ता का NPS योगदान (80CCD(2)) कर योग्य आय कम करते हैं।'),
    ('FY 2026-27 के लिए 80C निवेश की अंतिम तारीख क्या है?',
     '31 मार्च 2027। उसके बाद किया गया निवेश अगले वित्तीय वर्ष में गिना जाएगा। नियोक्ता आमतौर पर जनवरी और फ़रवरी में प्रूफ़ लेते हैं।'),
    ('क्या NPS ₹1.5 लाख की 80C सीमा का हिस्सा है?',
     'आपका अपना NPS योगदान 80CCD(1) के तहत ₹1.5 लाख की सीमा में गिना जा सकता है, और उसके ऊपर 80CCD(1B) में अतिरिक्त ₹50,000 मिलते हैं — दोनों केवल पुरानी व्यवस्था में।'),
    ('सबसे अच्छा 80C निवेश कौन सा है?',
     'यह आपके लक्ष्य पर निर्भर है। EPF/VPF और PPF सुरक्षित और टैक्स-फ्री हैं; बेटी के माता-पिता के लिए SSY अच्छा है; ELSS का लॉक-इन सबसे छोटा (3 वर्ष) है और बढ़त की संभावना सबसे ज़्यादा, लेकिन बाज़ार का जोखिम भी है।'),
]

PAGE = dict(
    lang='hi',
    alternates=['en', 'hi', 'bn'],
    slug='80c-tax-saving-calculator',
    title='80C कैलकुलेटर FY 2026-27: टैक्स बचत प्लानर | Nivesguru',
    description='FY 2026-27 के लिए 80C, 80D और NPS टैक्स बचत की योजना बनाएँ। देखें ₹1.5 लाख की सीमा में कितना इस्तेमाल हुआ, और निवेश से कितना बचेगा, नई बनाम पुरानी व्यवस्था में।',
    app_name='80C टैक्स बचत प्लानर',
    h1='80C टैक्स बचत प्लानर FY 2026-27',
    crumb='80C टैक्स बचत कैलकुलेटर',
    tagline='₹1.5 लाख 80C सीमा · NPS 80CCD(1B) · 80D · नई बनाम पुरानी व्यवस्था · अंतिम तारीख 31 मार्च 2027',
    image='https://nivesguru.in/res/meta/80c-tax-saving-calculator.png',
    basis='इनकम-टैक्स कानून के अनुसार सीमाएँ (FY 2026-27 में अपरिवर्तित)',
    form=form, result=result, script=script, content=content, faqs=faqs,
)
