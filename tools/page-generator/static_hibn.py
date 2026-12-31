"""Rewrite the Hindi/Bengali static pages (home, about, contact, FAQ, services) in natural language.

The page shell (head assets, nav, footer, team cards, map) is kept; the head text, the hero text and the
prose between </header> and <footer> are replaced. The home pages get the whole English-style hero (hero()). Run from tools/page-generator, then run the usual pipeline."""
import json, os, re, html
from base import REPO
from rmake import REG, name
from rtext import h, p, ul, ol

I = '                    '


def esc(s): return html.escape(s, quote=True)


def swap_head(doc, title, desc):
    doc = re.sub(r'<title>.*?</title>', f'<title>{esc(title)}</title>', doc, count=1, flags=re.S)
    for attr, key, val in (('name', 'description', desc), ('name', 'title', title), ('property', 'og:title', title), ('property', 'og:description', desc),
                           ('property', 'twitter:title', title), ('property', 'twitter:description', desc),
                           ('name', 'twitter:title', title), ('name', 'twitter:description', desc)):
        doc = re.sub(rf'(<meta {attr}="{key}"\s+content=")[^"]*(")', lambda m: m.group(1) + esc(val) + m.group(2), doc)
    return doc


def swap_ld(doc, title, desc, faqs=None):
    def fix(m):
        body = m.group(2)
        if '"FAQPage"' in body:
            if not faqs: return m.group(0)
            data = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}
            return m.group(1) + '\n' + json.dumps(data, ensure_ascii=False, indent=4) + '\n    ' + m.group(3)
        if not re.search(r'"@type":\s*"(website|WebSite|WebPage|AboutPage|ContactPage)"', body): return m.group(0)
        body = re.sub(r'("name":\s*")[^"]*(")', lambda x: x.group(1) + title.replace('"', '') + x.group(2), body, count=1)
        body = re.sub(r'("description":\s*")[^"]*(")', lambda x: x.group(1) + desc.replace('"', '') + x.group(2), body, count=1)
        body = body.replace('nivesguru.in/hi//', 'nivesguru.in/').replace('nivesguru.in/bn//', 'nivesguru.in/')
        return m.group(1) + body + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix, doc, flags=re.S)


def swap_hero(doc, h1, intro):
    a = doc.find('<header'); e = doc.find('</header>')
    head = doc[a:e]
    head = re.sub(r'(<h1[^>]*>).*?(</h1>)', lambda m: m.group(1) + h1 + m.group(2), head, count=1, flags=re.S)
    k = head.find('</h1>')
    tail = re.sub(r'(<p class="(?:lead fs-6|ng-sub)">).*?(</p>)', lambda m: m.group(1) + intro + m.group(2), head[k:], count=1, flags=re.S)
    return doc[:a] + head[:k] + tail + doc[e:]


def swap_header(doc, new):
    a = doc.find('<header'); e = doc.find('</header>') + len('</header>')
    return doc[:a] + new + doc[e:]


def region(doc):
    return doc.find('</header>') + len('</header>'), doc.find('<footer')


def swap_region(doc, new):
    a, b = region(doc)
    return doc[:a] + '\n' + new + '\n    ' + doc[b:]


def section(inner, sid='', cls='my-5'):
    ida = f' id="{sid}"' if sid else ''
    return f'''    <section class="{cls}"{ida}>
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-lg-10 col-12">
{inner}                </div>
            </div>
        </div>
    </section>
'''


def cards(items):
    """items: [(href, title, text)]"""
    cols = ''.join(f'''{I}    <div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="{href}">
{I}        <div class="card-body"><h3 class="h6 mb-1">{t}</h3><p class="small text-body-secondary mb-0">{d}</p></div></a></div>
''' for href, t, d in items)
    return f'{I}<div class="row g-3 mb-2">\n{cols}{I}</div>\n'


def accordion(faqs, idp):
    out = f'{I}<div class="accordion my-3" id="{idp}">\n'
    for i, (q, a) in enumerate(faqs):
        out += f'''{I}    <div class="accordion-item">
{I}        <h3 class="accordion-header"><button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#{idp}{i}" aria-expanded="false" aria-controls="{idp}{i}">{q}</button></h3>
{I}        <div id="{idp}{i}" class="accordion-collapse collapse" data-bs-parent="#{idp}"><div class="accordion-body">{a}</div></div>
{I}    </div>
'''
    return out + f'{I}</div>\n'


def link(lang, key): return f'/{lang}/{REG[key][0]}'


# ================================================================ HOME
DESC = {
    'hi': {
        'tax': 'नई या पुरानी व्यवस्था — किसमें कम टैक्स, एक क्लिक में।', '80c': '₹1.5 लाख की सीमा कैसे भरें, कौन-सा विकल्प सही।',
        'ppf': '15 साल, 7.1% टैक्स-फ़्री ब्याज — कितना जमा होगा।', 'ssy': 'बेटी की पढ़ाई और शादी के लिए 8.2% वाली योजना।',
        'scss': 'वरिष्ठ नागरिकों के लिए 8.2%, हर तिमाही ब्याज।', 'mis': 'एक बार जमा, हर महीने पक्की आमदनी (7.4%)।',
        'td': 'डाकघर की FD: 1, 2, 3 या 5 साल।', 'nsc': '5 साल, 7.7% और 80C में छूट।', 'kvp': 'पैसा 115 महीने में पक्का दोगुना।',
        'mssc': 'पुराने खातों की 2 साल बाद की रकम।', 'rd': 'हर महीने थोड़ा जमा — बैंक या डाकघर RD।',
        'nps': '60 पर कितना फ़ंड, कितनी पेंशन — नए नियमों के साथ।', 'apy': '₹1,000–₹5,000 पक्की पेंशन के लिए मासिक किस्त।',
        'pmjjby': '₹436 में ₹2 लाख का जीवन बीमा।', 'pmsby': '₹20 में ₹2 लाख का दुर्घटना बीमा।',
        'fd': 'किसी भी बैंक की FD पर मैच्योरिटी रकम।', 'sb': 'बचत खाते का ब्याज और FD से तुलना।',
        'sip': 'हर महीने की SIP से 10–30 साल में कितना।', 'lumpsum': 'एक साथ लगाया पैसा कितना बढ़ेगा।',
        'swp': 'जमा फ़ंड से हर महीने पैसा निकालें — कितने दिन चलेगा।', 'emi': 'होम, कार, पर्सनल लोन की किस्त और कुल ब्याज।',
        'ci': 'सालाना, तिमाही, मासिक चक्रवृद्धि का फ़र्क़।', 'si': 'उधार-लेनदेन का सीधा ब्याज।',
        'inflation': 'आज का ₹1 लाख 10–20 साल बाद कितने का।', 'sgb': 'पुराने गोल्ड बॉन्ड भुनाने पर कितना मिलेगा।',
    },
    'bn': {
        'ppf': '15 বছর, 7.1% করমুক্ত সুদ — কত জমবে।', 'ssy': 'মেয়ের পড়াশোনা আর বিয়ের জন্য 8.2%-এর প্রকল্প।',
        'scss': 'প্রবীণ নাগরিকদের 8.2%, প্রতি তিন মাসে সুদ।', 'mis': 'একবার জমা, প্রতি মাসে নিশ্চিত আয় (7.4%)।',
        'td': 'ডাকঘরের FD: 1, 2, 3 বা 5 বছর।', 'nsc': '5 বছর, 7.7% আর 80C ছাড়।', 'kvp': 'টাকা 115 মাসে নিশ্চিত দ্বিগুণ।',
        'mssc': 'পুরনো অ্যাকাউন্টে 2 বছর পরের টাকা।', 'rd': 'মাসে মাসে অল্প জমা — ব্যাংক বা ডাকঘরের RD।',
        'nps': '60-এ কত তহবিল, কত পেনশন — নতুন নিয়মে।', 'apy': '₹1,000–₹5,000 নিশ্চিত পেনশনের মাসিক কিস্তি।',
        'pmjjby': '₹436-এ ₹2 লাখের জীবন বিমা।', 'pmsby': '₹20-এ ₹2 লাখের দুর্ঘটনা বিমা।',
        'fd': 'যে কোনো ব্যাংকের FD-র ম্যাচিওরিটি।', 'sb': 'সেভিংস অ্যাকাউন্টের সুদ আর FD-র সঙ্গে তুলনা।',
        'sip': 'মাসিক SIP থেকে 10–30 বছরে কত।', 'lumpsum': 'একসঙ্গে রাখা টাকা কতটা বাড়বে।',
        'swp': 'জমা তহবিল থেকে মাসে মাসে টাকা তুলুন — কতদিন চলবে।', 'emi': 'হোম, গাড়ি, পার্সোনাল লোনের কিস্তি আর মোট সুদ।',
        'ci': 'বার্ষিক, ত্রৈমাসিক, মাসিক চক্রবৃদ্ধির তফাত।', 'si': 'ধার-দেনার সোজা সুদের হিসেব।',
        'inflation': 'আজকের ₹1 লাখ 10–20 বছর পরে কত।', 'sgb': 'পুরনো গোল্ড বন্ড ভাঙালে কত পাবেন।',
    },
}
BANK_LBL = {'hi': ('FD', 'RD', 'बचत खाता'), 'bn': ('FD', 'RD', 'সেভিংস')}
BANKS = {'sbi': ('SBI', 'SBI'), 'pnb': ('PNB', 'PNB'), 'bob': ('बैंक ऑफ़ बड़ौदा', 'ব্যাংক অফ বরোদা'),
         'boi': ('बैंक ऑफ़ इंडिया', 'ব্যাংক অফ ইন্ডিয়া'), 'ubi': ('यूनियन बैंक', 'ইউনিয়ন ব্যাংক')}


def group(lang, keys):
    return cards([(link(lang, k), name(k, lang), DESC[lang][k]) for k in keys if k in DESC[lang] and name(k, lang)])


def bank_grid(lang):
    fd_, rd_, sb_ = BANK_LBL[lang]
    cols = ''
    for b, nm in BANKS.items():
        n = nm[0 if lang == 'hi' else 1]
        cols += f'''{I}    <div class="col-6 col-md-4 col-lg"><div class="card h-100 border-0 shadow-sm"><div class="card-body">
{I}        <h3 class="h6 mb-2">{n}</h3><div class="d-flex flex-wrap gap-1">
{I}        <a class="ng-chip" href="/{lang}/{b}-fd-calculator">{fd_}</a><a class="ng-chip" href="/{lang}/{b}-rd-calculator">{rd_}</a><a class="ng-chip" href="/{lang}/{b}-sb-calculator">{sb_}</a></div></div></div></div>
'''
    return f'{I}<div class="row g-3 mb-2">\n{cols}{I}</div>\n'


HOME = {
    'hi': dict(
        title='निवेश कैलकुलेटर हिंदी में: PPF, SIP, FD, NPS, टैक्स | Nivesguru',
        desc='Nivesguru पर आसान हिंदी में मुफ़्त कैलकुलेटर: PPF, सुकन्या, SIP, FD, RD, NPS, अटल पेंशन, पोस्ट ऑफ़िस योजनाएँ और इनकम टैक्स। अक्टूबर–दिसंबर 2026 की सरकारी दरों के साथ, बिना साइन-अप।',
        h1='बचत और निवेश का हिसाब — <em>आसान हिंदी में</em>',
        intro='PPF में कितना जमा होगा, FD पर कितना ब्याज मिलेगा, SIP से 20 साल में कितना बनेगा, NPS से कितनी पेंशन — '
              'यहाँ हर सवाल का जवाब एक छोटे कैलकुलेटर में है। रकम डालिए, नतीजा तुरंत देखिए। न साइन-अप, न कोई फ़ीस, और आपकी कोई जानकारी हमारे पास नहीं जाती।',
        sections=[
            ('new-calculators', 'टैक्स का हिसाब (FY 2026-27)', 'नई और पुरानी टैक्स व्यवस्था में कितना टैक्स बनेगा, और 31 मार्च से पहले कहाँ निवेश करें।', ['tax', '80c']),
            ('post-office', 'डाकघर की बचत योजनाएँ', 'सरकारी गारंटी, पक्का ब्याज — गाँव से शहर तक सबसे भरोसेमंद बचत। दरें अक्टूबर–दिसंबर 2026 की।',
             ['ppf', 'ssy', 'scss', 'mis', 'td', 'nsc', 'kvp', 'rd', 'mssc']),
            ('pension-bima', 'पेंशन और बीमा', 'बुढ़ापे की आमदनी और परिवार की सुरक्षा — कम ख़र्च में सरकारी योजनाएँ।', ['nps', 'apy', 'pmjjby', 'pmsby']),
            ('calculators', 'म्यूचुअल फ़ंड, लोन और ब्याज', 'SIP से लेकर EMI तक — पैसे बढ़ने और कर्ज़ चुकाने का पूरा हिसाब।',
             ['sip', 'lumpsum', 'swp', 'emi', 'ci', 'si', 'inflation', 'sgb']),
        ],
        bank_h='बैंक जमा: FD, RD और बचत खाता', bank_p='सामान्य कैलकुलेटर या अपने बैंक का पेज चुनें। हर बैंक की आज की दर डालकर सही रकम देखें।',
        hub_h='परिवार का पूरा हिसाब एक जगह', hub_p='फ़ैमिली मनी हब में घर के लक्ष्य, बीमा, किस्तें और बचत एक साथ रखें — सब कुछ सिर्फ़ आपके फ़ोन में सेव रहता है।',
        hub_btn='मनी हब खोलें', bal='बैंक बैलेंस चेक: मिस्ड कॉल नंबर',
        why_h='Nivesguru पर भरोसा क्यों?',
        why=['<b>सरकारी दरें, हर तिमाही अपडेट:</b> डाकघर योजनाओं की दरें वित्त मंत्रालय की तिमाही घोषणा से ली जाती हैं।',
             '<b>बोलचाल की भाषा:</b> हर पेज पर उदाहरण, टेबल और आम सवालों के जवाब — जैसे कोई जानकार दोस्त समझा रहा हो।',
             '<b>आपकी जानकारी आपके पास:</b> कैलकुलेटर आपके ब्राउज़र में चलते हैं; हम कभी खाता नंबर, OTP या पासवर्ड नहीं माँगते।',
             '<b>फ़ोन पर भी तेज़:</b> धीमे नेटवर्क पर भी पेज जल्दी खुलता है, और ऐप की तरह होम स्क्रीन पर जोड़ सकते हैं।'],
        note='यहाँ दिए हिसाब अनुमान हैं, निवेश सलाह नहीं। बड़ा फ़ैसला लेने से पहले बैंक/डाकघर की आधिकारिक दर देख लें।',
    ),
    'bn': dict(
        title='বিনিয়োগ ক্যালকুলেটর বাংলায়: PPF, SIP, FD, NPS, পোস্ট অফিস | Nivesguru',
        desc='Nivesguru-তে সহজ বাংলায় বিনামূল্যে ক্যালকুলেটর: PPF, সুকন্যা, SIP, FD, RD, NPS, অটল পেনশন আর পোস্ট অফিসের প্রকল্প। অক্টোবর–ডিসেম্বর 2026-এর সরকারি হারে, কোনো সাইন-আপ ছাড়াই।',
        h1='সঞ্চয় আর বিনিয়োগের হিসেব — <em>সহজ বাংলায়</em>',
        intro='PPF-এ কত জমবে, FD-তে কত সুদ পাবেন, SIP-এ 20 বছরে কত দাঁড়াবে, NPS-এ কত পেনশন — '
              'সব প্রশ্নের উত্তর এখানে একটা ছোট্ট ক্যালকুলেটরে। টাকার অঙ্ক বসান, ফল সঙ্গে সঙ্গে দেখুন। সাইন-আপ নেই, খরচ নেই, আর আপনার কোনো তথ্য আমাদের কাছে আসে না।',
        sections=[
            ('post-office', 'ডাকঘরের সঞ্চয় প্রকল্প', 'সরকারি গ্যারান্টি, নিশ্চিত সুদ — গ্রাম থেকে শহর, সবচেয়ে ভরসার সঞ্চয়। হার অক্টোবর–ডিসেম্বর 2026-এর।',
             ['ppf', 'ssy', 'scss', 'mis', 'td', 'nsc', 'kvp', 'rd', 'mssc']),
            ('pension-bima', 'পেনশন আর বিমা', 'বুড়ো বয়সের আয় আর পরিবারের সুরক্ষা — অল্প খরচে সরকারি প্রকল্প।', ['nps', 'apy', 'pmjjby', 'pmsby']),
            ('calculators', 'মিউচুয়াল ফান্ড, লোন আর সুদ', 'SIP থেকে EMI — টাকা বাড়ানো আর ধার শোধের পুরো হিসেব।',
             ['sip', 'lumpsum', 'swp', 'emi', 'ci', 'si', 'inflation', 'sgb']),
        ],
        bank_h='ব্যাংকে জমা: FD, RD আর সেভিংস', bank_p='সাধারণ ক্যালকুলেটর বা আপনার ব্যাংকের পাতা বাছুন। ব্যাংকের আজকের হার বসিয়ে ঠিক অঙ্ক দেখুন।',
        hub_h='পরিবারের পুরো হিসেব এক জায়গায়', hub_p='ফ্যামিলি মানি হাবে সংসারের লক্ষ্য, বিমা, কিস্তি আর সঞ্চয় একসঙ্গে রাখুন — সব কিছু শুধু আপনার ফোনেই সেভ থাকে।',
        hub_btn='মানি হাব খুলুন', bal='ব্যাংক ব্যালান্স চেক: মিসড কল নম্বর',
        why_h='Nivesguru-কে কেন ভরসা করবেন?',
        why=['<b>সরকারি হার, প্রতি ত্রৈমাসিকে আপডেট:</b> ডাকঘরের প্রকল্পের হার অর্থ মন্ত্রকের ত্রৈমাসিক ঘোষণা থেকে নেওয়া।',
             '<b>মুখের ভাষায় লেখা:</b> প্রতিটা পাতায় উদাহরণ, টেবিল আর চেনা প্রশ্নের উত্তর — যেন জানাশোনা কোনো বন্ধু বুঝিয়ে দিচ্ছেন।',
             '<b>আপনার তথ্য আপনার কাছেই:</b> ক্যালকুলেটর আপনার ব্রাউজারেই চলে; আমরা কখনো অ্যাকাউন্ট নম্বর, OTP বা পাসওয়ার্ড চাই না।',
             '<b>ফোনেও তাড়াতাড়ি খোলে:</b> দুর্বল নেটওয়ার্কেও পাতা চটপট খোলে, আর অ্যাপের মতো হোম স্ক্রিনে রাখা যায়।'],
        note='এখানকার হিসেব আন্দাজ, বিনিয়োগের পরামর্শ নয়। বড় সিদ্ধান্তের আগে ব্যাংক/ডাকঘরের সরকারি হার দেখে নিন।',
    ),
}


def home(lang):
    c = HOME[lang]
    out = ''
    for sid, title, intro, keys in c['sections']:
        out += section(h(title) + p(intro) + group(lang, keys), sid)
    out += section(h(c['bank_h']) + p(c['bank_p']) + group(lang, ['fd', 'rd', 'sb']) + bank_grid(lang), 'bank-deposit')
    out += network(lang)   # the Money Hub card moved into the hero (hero()), as on the English home page
    out += section(h(c['why_h']) + ul(c['why']) + p(f'<small class="text-body-secondary">{c["note"]}</small>'), 'why')
    return out


# Home hero: same layout as the English index.html (.ng-hero: eyebrow, h1, search, chips, Money Hub promo, stats).
HERO = {
    'hi': dict(crumb='होम', eyebrow='सरकारी दरें, हर तिमाही अपडेट', ph='कैलकुलेटर खोजें — जैसे “टैक्स”, “PPF” या “EMI”',
               aria='कैलकुलेटर खोजें', btn='खोजें', chips_aria='लोकप्रिय कैलकुलेटर',
               chips=[('income-tax-calculator', 'इनकम टैक्स'), ('old-vs-new-tax-regime-calculator', 'पुरानी बनाम नई व्यवस्था'),
                      ('salary-calculator', 'इन-हैंड सैलरी'), ('systematic-investment-plan-sip-return-calculator', 'SIP'),
                      ('ppf-calculator', 'PPF'), ('fixed-deposit-fd-calculator', 'FD'), ('emi-calculator-online', 'EMI'),
                      ('sukanya-samriddhi-yojana-ssy-calculator', 'सुकन्या'), ('post-office-monthly-income-scheme-mis-calculator', 'डाकघर MIS')],
               stats=[('70+', 'मुफ़्त कैलकुलेटर'), ('3', 'भाषाएँ: English, हिंदी, বাংলা'), ('0', 'साइन-अप, कोई डेटा सेव नहीं')],
               net_h='Nivesguru से और भी'),
    'bn': dict(crumb='হোম', eyebrow='সরকারি হার, প্রতি ত্রৈমাসিকে আপডেট', ph='ক্যালকুলেটর খুঁজুন — যেমন “আয়কর”, “PPF” বা “EMI”',
               aria='ক্যালকুলেটর খুঁজুন', btn='খুঁজুন', chips_aria='জনপ্রিয় ক্যালকুলেটর',
               chips=[('income-tax-calculator', 'আয়কর'), ('old-vs-new-tax-regime-calculator', 'পুরনো বনাম নতুন কর ব্যবস্থা'),
                      ('salary-calculator', 'হাতে পাওয়া বেতন'), ('systematic-investment-plan-sip-return-calculator', 'SIP'),
                      ('ppf-calculator', 'PPF'), ('fixed-deposit-fd-calculator', 'FD'), ('emi-calculator-online', 'EMI'),
                      ('sukanya-samriddhi-yojana-ssy-calculator', 'সুকন্যা'), ('post-office-monthly-income-scheme-mis-calculator', 'ডাকঘর MIS')],
               stats=[('70+', 'বিনামূল্যের ক্যালকুলেটর'), ('3', 'ভাষা: English, हिंदी, বাংলা'), ('0', 'সাইন-আপ, কোনো তথ্য জমা থাকে না')],
               net_h='Nivesguru থেকে আরও'),
}
SEARCH_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
              '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>')


def hub_icons():
    """The three Money Hub icons, copied from the English home page so both stay identical."""
    en = open(os.path.join(REPO, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<span class="ng-hub-promo-icons" aria-hidden="true">.*?</svg></span>', en, re.S)
    return m.group(0) if m else ''


def hero(lang, doc):
    c, x = HOME[lang], HERO[lang]
    m = re.search(r'<!--ng-season-->.*?<!--/ng-season-->', doc, re.S)   # wire_wishes.py owns this block: keep it
    season = f'\n                {m.group(0)}' if m else ''
    for s, _ in x['chips']:
        assert os.path.exists(os.path.join(REPO, lang, s + '.html')), f'{lang}/{s}'
    chips = ''.join(f'\n                    <a class="ng-chip" href="/{lang}/{s}">{t}</a>' for s, t in x['chips'])
    stats = ''.join(f'\n                    <span><b>{n}</b> {t}</span>' for n, t in x['stats'])
    return f'''<header>
        <div class="wave1">
            <div class="container ng-hero">
                <nav aria-label="breadcrumb" class="visually-hidden">
                    <ol class="breadcrumb"><li class="breadcrumb-item active" aria-current="page">{x['crumb']}</li></ol>
                </nav>
                <span class="ng-eyebrow"><i></i>{x['eyebrow']}</span>
                <h1>{c['h1']}</h1>
                <p class="ng-sub">{c['intro']}</p>
                <div class="ng-hero-search" role="search">
                    {SEARCH_SVG}
                    <input id="ngHeroSearch" type="search" placeholder="{esc(x['ph'])}" aria-label="{esc(x['aria'])}" autocomplete="off">
                    <button type="button" id="ngHeroBtn" class="btn btn-primary rounded-pill px-4">{x['btn']}</button>
                </div>{season}
                <div class="ng-chips" aria-label="{esc(x['chips_aria'])}">{chips}
                </div>
                <a class="ng-hub-promo" href="/{lang}/money-hub">
                    {hub_icons()}
                    <span class="ng-hub-promo-text"><b>{c['hub_h']}</b><small>{c['hub_p']}</small></span>
                    <span class="btn btn-primary rounded-pill px-3">{c['hub_btn']}</span>
                </a>
                <div class="ng-stats">{stats}
                </div>
            </div>
        </div>
    </header>'''


NETWORK = [('https://wheelguru.in', 'https://wheelguru.in/wheelguru-logo-130x130.webp', 'Wheelguru'),
           ('https://sundarban-tour.com', 'https://sundarban-tour.com/ms-icon-150x150.png', 'Sundarban Tour'),
           ('https://anupammo.github.io/zodiac/', 'https://anupammo.github.io/zodiac/apple-icon-152x152.png', 'Zodiac')]


def network(lang):
    """"More from Nivesguru" strip, as on the English home page (was the right-hand header card)."""
    card = ('                <div class="col-md-3 col-6"><div class="card h-100 p-3"><a href="{0}"{3} class="stretched-link d-flex align-items-center gap-2">'
            '<img src="{1}" width="44" height="44" loading="lazy" decoding="async" alt=""><span class="fw-semibold">{2}</span></a></div></div>\n')
    cols = card.format(f'/{lang}/bank-balance-check', '/res/icon/bank-balance-check.webp', HOME[lang]['bal'], '')
    cols += ''.join(card.format(u, img, t, ' rel="sponsored noopener"') for u, img, t in NETWORK)
    return f'''    <section class="ng-network py-2">
        <div class="container">
            <h2 class="h5">{HERO[lang]['net_h']}</h2>
            <div class="row g-3">
{cols}            </div>
        </div>
    </section>
'''


# ================================================================ ABOUT
ABOUT = {
    'hi': dict(
        title='हमारे बारे में — Nivesguru की टीम और काम करने का तरीक़ा',
        desc='Nivesguru कोलकाता की एक छोटी टीम है जो भारतीय परिवारों के लिए बचत, निवेश, पेंशन और टैक्स के मुफ़्त कैलकुलेटर हिंदी, बांग्ला और अंग्रेज़ी में बनाती है। जानिए हम कौन हैं और हिसाब कैसे करते हैं।',
        h1='हमारे बारे में',
        intro='Nivesguru की शुरुआत एक सीधे सवाल से हुई: आम परिवार को PPF, FD या पेंशन का हिसाब समझने के लिए अंग्रेज़ी के भारी-भरकम पन्ने क्यों पढ़ने पड़ें? '
              'हम कोलकाता की एक छोटी टीम हैं, और हमारा काम है पैसे के ज़रूरी हिसाब को आसान भाषा और आसान कैलकुलेटर में आप तक पहुँचाना — मुफ़्त।',
        body=h('हम क्या करते हैं')
        + ul(['<b>40 से ज़्यादा मुफ़्त कैलकुलेटर:</b> डाकघर योजनाएँ, बैंक FD/RD, PPF, सुकन्या, NPS, अटल पेंशन, SIP, EMI और इनकम टैक्स।',
              '<b>तीन भाषाएँ:</b> हिंदी, बांग्ला और अंग्रेज़ी — ताकि घर के बड़े-बुज़ुर्ग भी ख़ुद हिसाब देख सकें।',
              '<b>फ़ैमिली मनी हब:</b> परिवार के लक्ष्य, बीमा और किस्तों का हिसाब एक जगह, जो सिर्फ़ आपके फ़ोन में सेव रहता है।'])
        + h('हिसाब कहाँ से आता है')
        + p('डाकघर योजनाओं की ब्याज दरें वित्त मंत्रालय की तिमाही घोषणा से, पेंशन के नियम PFRDA से और टैक्स के नियम आयकर विभाग से लिए जाते हैं। '
            'हर तिमाही दरें बदलने पर हम पेज अपडेट करते हैं। बैंकों की दरें बार-बार बदलती हैं, इसलिए बैंक वाले कैलकुलेटर में हम आपको अपने बैंक की आज की दर डालने को कहते हैं।')
        + h('हमारा वादा')
        + ul(['हम कोई निवेश उत्पाद नहीं बेचते और किसी योजना के एजेंट नहीं हैं।',
              'कैलकुलेटर आपके ब्राउज़र में चलते हैं — आपकी रकम या कोई निजी जानकारी हमारे सर्वर पर नहीं जाती।',
              'हम कभी खाता नंबर, OTP, PIN या पासवर्ड नहीं माँगते। Nivesguru के नाम से कोई ऐसा माँगे तो वह धोखा है।',
              'साइट विज्ञापनों से चलती है; विज्ञापन हमारी सलाह या हिसाब पर असर नहीं डालते।'])
        + p('<small class="text-body-secondary">यहाँ दिए हिसाब शिक्षा और अनुमान के लिए हैं, निवेश सलाह नहीं। बड़ा फ़ैसला लेने से पहले आधिकारिक दर और शर्तें ज़रूर देखें।</small>'),
        team_h='टीम Nivesguru', team_p='डेवलपर, डिज़ाइनर और वित्त के जानकार — छोटी टीम, पर हर पेज को ख़ुद जाँचकर लिखते हैं।',
        roles={'सलाहकार | ब्रांड एडवोकेट | बजे': 'सलाहकार | ब्रांड एडवोकेट | PM', 'हिसाब | कर | एचआरएम | वित्त सलाहकार': 'अकाउंट्स | टैक्स | HR | वित्त सलाहकार',
               'संस्थापक | पीएम | डेवलपर': 'संस्थापक | PM | डेवलपर', 'सह-संस्थापक | यूआई/यूएक्स | मिडिया': 'सह-संस्थापक | UI/UX | मीडिया',
               '>रितिक बी<': '>हृतिक बी<'},
        amrita=('अमृता आर', 'बिज़नेस डेवलपमेंट मैनेजर'),
    ),
    'bn': dict(
        title='আমাদের কথা — Nivesguru-র টিম আর কাজের ধরন',
        desc='Nivesguru কলকাতার একটা ছোট টিম, যারা ভারতীয় পরিবারের জন্য সঞ্চয়, বিনিয়োগ, পেনশন আর করের বিনামূল্যে ক্যালকুলেটর বাংলা, হিন্দি আর ইংরেজিতে বানায়। জানুন আমরা কারা আর হিসেব কীভাবে করি।',
        h1='আমাদের কথা',
        intro='Nivesguru শুরু হয়েছিল একটা সোজা প্রশ্ন থেকে: সাধারণ পরিবারকে PPF, FD বা পেনশনের হিসেব বুঝতে ইংরেজির ভারী ভারী পাতা কেন পড়তে হবে? '
              'আমরা কলকাতার একটা ছোট টিম, আর আমাদের কাজ টাকাপয়সার জরুরি হিসেব সহজ ভাষায়, সহজ ক্যালকুলেটরে আপনার কাছে পৌঁছে দেওয়া — বিনামূল্যে।',
        body=h('আমরা কী করি')
        + ul(['<b>40-টার বেশি বিনামূল্যে ক্যালকুলেটর:</b> ডাকঘরের প্রকল্প, ব্যাংকের FD/RD, PPF, সুকন্যা, NPS, অটল পেনশন, SIP, EMI আর আয়কর।',
              '<b>তিনটে ভাষা:</b> বাংলা, হিন্দি আর ইংরেজি — যাতে বাড়ির বয়স্করাও নিজেরাই হিসেব দেখে নিতে পারেন।',
              '<b>ফ্যামিলি মানি হাব:</b> পরিবারের লক্ষ্য, বিমা আর কিস্তির হিসেব এক জায়গায়, যা শুধু আপনার ফোনেই সেভ থাকে।'])
        + h('হিসেব আসে কোথা থেকে')
        + p('ডাকঘরের প্রকল্পের সুদের হার অর্থ মন্ত্রকের ত্রৈমাসিক ঘোষণা থেকে, পেনশনের নিয়ম PFRDA থেকে আর করের নিয়ম আয়কর দফতর থেকে নেওয়া হয়। '
            'প্রতি ত্রৈমাসিকে হার বদলালে আমরা পাতা আপডেট করি। ব্যাংকের হার ঘনঘন বদলায়, তাই ব্যাংকের ক্যালকুলেটরে আমরা আপনাকে ব্যাংকের আজকের হার বসাতে বলি।')
        + h('আমাদের কথা দেওয়া')
        + ul(['আমরা কোনো বিনিয়োগের প্রোডাক্ট বিক্রি করি না, কোনো প্রকল্পের এজেন্টও নই।',
              'ক্যালকুলেটর আপনার ব্রাউজারেই চলে — আপনার টাকার অঙ্ক বা কোনো ব্যক্তিগত তথ্য আমাদের সার্ভারে আসে না।',
              'আমরা কখনো অ্যাকাউন্ট নম্বর, OTP, PIN বা পাসওয়ার্ড চাই না। Nivesguru-র নাম করে কেউ চাইলে সেটা প্রতারণা।',
              'সাইট চলে বিজ্ঞাপনে; বিজ্ঞাপন আমাদের হিসেব বা পরামর্শে প্রভাব ফেলে না।'])
        + p('<small class="text-body-secondary">এখানকার হিসেব শেখা আর আন্দাজের জন্য, বিনিয়োগের পরামর্শ নয়। বড় সিদ্ধান্তের আগে সরকারি হার আর শর্ত অবশ্যই দেখে নিন।</small>'),
        team_h='টিম Nivesguru', team_p='ডেভেলপার, ডিজাইনার আর অর্থনীতির জানকার — ছোট টিম, কিন্তু প্রতিটা পাতা নিজেরা যাচাই করে লিখি।',
        roles={'সহ-প্রতিষ্ঠাতা | বিকাশকারী': 'সহ-প্রতিষ্ঠাতা | ডেভেলপার', 'প্রতিষ্ঠাতা | পিএম | বিকাশকারী': 'প্রতিষ্ঠাতা | PM | ডেভেলপার',
               'পরামর্শদাতা | ব্র্যান্ড অ্যাডভোকেট | পিএম': 'পরামর্শদাতা | ব্র্যান্ড অ্যাডভোকেট | PM', 'হিসাব | এইচআরএম | অর্থায়ন | ট্যাক্স': 'অ্যাকাউন্টস | HR | ফিনান্স | ট্যাক্স'},
        amrita=('অমৃতা আর', 'বিজনেস ডেভেলপমেন্ট ম্যানেজার'),
    ),
}


def amrita_card(lang, nm, role):
    en = open(os.path.join(REPO, 'about-us.html'), encoding='utf-8').read()
    i = en.find('nivesguru-team-amrita-r.webp')
    s = en.rfind('<div class="col-lg-3 col-md-4 col-12">', 0, i)
    e = en.find('<div class="col-lg-3 col-md-4 col-12">', i)
    card = en[s:e].rstrip()
    card = card.replace('src="nivesguru-team-amrita-r.webp"', 'src="/nivesguru-team-amrita-r.webp"')
    card = card.replace('>Amrita R<', f'>{nm}<').replace('>BDM | Business Development<', f'>{role}<')
    return card + '\n                '


def about(lang, doc):
    c = ABOUT[lang]
    a, b = region(doc)
    r = doc[a:b]
    t = r.find('<section id="section2"')
    team = r[t:r.rfind('</section>') + len('</section>')]
    team = re.sub(r'(<h2 class="text-center mb-3">).*?(</h2>)', lambda m: m.group(1) + c['team_h'] + m.group(2), team, count=1, flags=re.S)
    team = re.sub(r'(<p class="lead fs-6">).*?(</p>)', lambda m: m.group(1) + c['team_p'] + m.group(2), team, count=1, flags=re.S)
    for k, v in c['roles'].items():
        team = team.replace(k, v)
    if 'amrita' not in team:
        # add the card as the second member, as on the English page
        first = team.find('<div class="col-lg-3 col-md-4 col-12">')
        second = team.find('<div class="col-lg-3 col-md-4 col-12">', first + 10)
        team = team[:second] + amrita_card(lang, *c['amrita']) + team[second:]
    return section(c['body'], 'about') + '    ' + team + '\n'


# ================================================================ CONTACT
CONTACT = {
    'hi': dict(
        title='संपर्क करें — Nivesguru',
        desc='Nivesguru से संपर्क करें: ईमेल nivesguru@gmail.com, फ़ोन 9382399893। कैलकुलेटर में ग़लती दिखे, कोई नई योजना जुड़वानी हो या सुझाव देना हो — हमें लिखें।',
        h1='हमसे संपर्क करें',
        intro='किसी कैलकुलेटर में ग़लती दिखी, किसी योजना की नई दर नहीं बदली, या कोई नया कैलकुलेटर चाहिए? हमें बताइए। '
              'हम आम तौर पर 1–2 कामकाजी दिनों में जवाब देते हैं।',
        how='कैसे पहुँचें', email='ईमेल', phone='फ़ोन', addr='पता', hours='समय',
        addr_v='प्रतापनगर, मेटियारी, पश्चिम बंगाल 743330 (कोलकाता के पास)', hours_v='सोमवार–शनिवार, दोपहर 12 बजे से रात 8 बजे तक · रविवार बंद',
        help_h='हम किसमें मदद कर सकते हैं',
        help=['कैलकुलेटर का नतीजा समझ न आए या ग़लत लगे — स्क्रीनशॉट के साथ लिखें।',
              'किसी योजना की दर या नियम पुराना दिखे — हम जाँचकर पेज ठीक करेंगे।',
              'नया कैलकुलेटर, नई भाषा या कोई सुझाव।',
              'विज्ञापन, साझेदारी या वेबसाइट/डिजिटल सेवाओं के बारे में बात।'],
        warn='ध्यान दें: हम आपका निजी निवेश या बैंक खाता नहीं संभालते। Nivesguru कभी खाता नंबर, OTP, PIN, कार्ड नंबर या पासवर्ड नहीं माँगता — ईमेल में भी ये न भेजें।',
        map_h='नक़्शे पर हम',
    ),
    'bn': dict(
        title='যোগাযোগ করুন — Nivesguru',
        desc='Nivesguru-র সঙ্গে যোগাযোগ: ইমেল nivesguru@gmail.com, ফোন 9382399893। ক্যালকুলেটরে ভুল চোখে পড়লে, নতুন প্রকল্প যোগ করাতে চাইলে বা কোনো পরামর্শ থাকলে লিখুন।',
        h1='আমাদের সঙ্গে যোগাযোগ করুন',
        intro='কোনো ক্যালকুলেটরে ভুল চোখে পড়েছে, কোনো প্রকল্পের নতুন হার বদলানো হয়নি, বা নতুন ক্যালকুলেটর চান? আমাদের জানান। '
              'আমরা সাধারণত 1–2 কাজের দিনের মধ্যে উত্তর দিই।',
        how='কীভাবে যোগাযোগ করবেন', email='ইমেল', phone='ফোন', addr='ঠিকানা', hours='সময়',
        addr_v='প্রতাপনগর, মেটিয়াড়ি, পশ্চিমবঙ্গ 743330 (কলকাতার কাছে)', hours_v='সোমবার–শনিবার, দুপুর 12টা থেকে রাত 8টা · রবিবার বন্ধ',
        help_h='কীসে সাহায্য করতে পারি',
        help=['ক্যালকুলেটরের ফল বুঝতে না পারলে বা ভুল মনে হলে — স্ক্রিনশট দিয়ে লিখুন।',
              'কোনো প্রকল্পের হার বা নিয়ম পুরনো দেখালে — আমরা যাচাই করে পাতা ঠিক করব।',
              'নতুন ক্যালকুলেটর, নতুন ভাষা বা যে কোনো পরামর্শ।',
              'বিজ্ঞাপন, পার্টনারশিপ বা ওয়েবসাইট/ডিজিটাল পরিষেবার ব্যাপারে কথা।'],
        warn='খেয়াল রাখবেন: আমরা আপনার ব্যক্তিগত বিনিয়োগ বা ব্যাংক অ্যাকাউন্ট সামলাই না। Nivesguru কখনো অ্যাকাউন্ট নম্বর, OTP, PIN, কার্ড নম্বর বা পাসওয়ার্ড চায় না — ইমেলেও এগুলো পাঠাবেন না।',
        map_h='ম্যাপে আমরা',
    ),
}


def contact(lang, doc):
    c = CONTACT[lang]
    a, b = region(doc)
    m = re.search(r'<iframe.*?</iframe>', doc[a:b], flags=re.S)
    iframe = m.group(0) if m else ''
    tiles = f'''{I}<div class="row g-3 my-3">
{I}    <div class="col-12 col-md-6"><div class="ng-kpi h-100"><small>{c['email']}</small><b><a href="mailto:nivesguru@gmail.com">nivesguru@gmail.com</a></b></div></div>
{I}    <div class="col-12 col-md-6"><div class="ng-kpi h-100"><small>{c['phone']}</small><b><a href="tel:+919382399893">93823 99893</a> · <a href="tel:+919474460058">94744 60058</a></b></div></div>
{I}    <div class="col-12 col-md-6"><div class="ng-kpi h-100"><small>{c['addr']}</small><b>{c['addr_v']}</b></div></div>
{I}    <div class="col-12 col-md-6"><div class="ng-kpi h-100"><small>{c['hours']}</small><b>{c['hours_v']}</b></div></div>
{I}</div>
'''
    warn = f'''{I}<div class="card border-0 shadow-sm my-4" style="border-left:4px solid var(--bs-warning) !important"><div class="card-body">{c['warn']}</div></div>
'''
    mp = (h(c['map_h']) + f'{I}<div class="ratio ratio-16x9">{iframe}</div>\n') if iframe else ''
    return section(h(c['how']) + tiles + h(c['help_h']) + ul(c['help']) + warn + mp, 'contact')


# ================================================================ FAQ
FAQ = {
    'hi': dict(
        title='अक्सर पूछे जाने वाले सवाल — बचत, FD, PPF, NPS | Nivesguru',
        desc='बचत खाता, FD, RD, PPF, सुकन्या, NSC, NPS और अटल पेंशन से जुड़े आम सवालों के सीधे जवाब, आसान हिंदी में। अक्टूबर–दिसंबर 2026 की दरों और नियमों के साथ।',
        h1='अक्सर पूछे जाने वाले सवाल',
        intro='बचत और निवेश के वे सवाल जो लोग हमसे सबसे ज़्यादा पूछते हैं — सीधे, छोटे जवाबों के साथ। हर जवाब के साथ उस विषय का कैलकुलेटर भी है।',
        groups=[
            ('बैंक: बचत खाता, FD, RD', [
                ('बचत खाते पर कितना ब्याज मिलता है?', 'बड़े सरकारी बैंक आम तौर पर 2.5–3% सालाना देते हैं। ब्याज रोज़ के बैलेंस पर गिना जाता है और आम तौर पर हर तिमाही खाते में जमा होता है।'),
                ('FD का ब्याज कब टैक्सेबल होता है और TDS कब कटता है?', 'FD का पूरा ब्याज टैक्सेबल है। एक बैंक में साल का ब्याज ₹50,000 (वरिष्ठ नागरिक ₹1 लाख) से ज़्यादा हो तो 10% TDS कटता है। आमदनी टैक्स सीमा से कम हो तो फ़ॉर्म 15G/15H जमा करें।'),
                ('FD समय से पहले तोड़ें तो क्या होता है?', 'जितने दिन FD चली, उस मियाद की दर से ब्याज मिलता है, और आम तौर पर 0.5–1% जुर्माना कटता है। 5 साल की टैक्स सेवर FD पहले नहीं टूटती।'),
                ('RD की किस्त छूट जाए तो?', 'बैंक छोटा जुर्माना लेता है; लगातार कई किस्तें छूटें तो RD बंद हो सकती है। किस्त की तारीख़ तनख़्वाह आने के 2–3 दिन बाद रखें।'),
                ('बैंक में जमा पैसा कितना सुरक्षित है?', 'हर बैंक में एक व्यक्ति की कुल जमा ₹5 लाख तक DICGC बीमा से सुरक्षित है। डाकघर योजनाओं पर पूरी रकम की सरकारी गारंटी है।'),
            ]),
            ('डाकघर और सरकारी योजनाएँ', [
                ('PPF से पैसा कब निकाल सकते हैं?', 'पूरा पैसा 15 साल बाद। 7वें साल से हर साल एक बार आंशिक निकासी हो सकती है, और तीसरे साल से PPF पर लोन भी मिलता है। 15 साल बाद 5-5 साल के लिए खाता बढ़ा सकते हैं।'),
                ('सुकन्या समृद्धि के नियम क्या हैं?', 'बेटी के 10 साल की होने से पहले खाता खुलता है। साल में कम से कम ₹250, ज़्यादा से ज़्यादा ₹1.5 लाख, 15 साल तक जमा। खाता 21 साल में पूरा होता है; 18 के बाद पढ़ाई या शादी के लिए निकासी हो सकती है। अभी ब्याज 8.2%।'),
                ('NSC मैच्योरिटी से पहले निकाल सकते हैं?', 'नहीं, सिर्फ़ खाताधारक की मृत्यु या कोर्ट के आदेश जैसे ख़ास हालात में। NSC 5 साल का है, अभी 7.7% ब्याज।'),
                ('पोस्ट ऑफ़िस की दरें कब बदलती हैं?', 'वित्त मंत्रालय हर तिमाही (जनवरी, अप्रैल, जुलाई, अक्टूबर से पहले) दरें घोषित करता है। अक्टूबर–दिसंबर 2026 की दरें पिछली तिमाही जैसी ही हैं।'),
            ]),
            ('पेंशन: NPS और अटल पेंशन', [
                ('क्या 60 से पहले NPS से निकल सकते हैं?', 'हाँ, पर समय से पहले बाहर निकलने पर फ़ंड का बड़ा हिस्सा एन्युटी (पेंशन) में लगाना पड़ता है। खाता 3 साल पुराना होने पर पढ़ाई, शादी, घर या बीमारी के लिए अपने योगदान का एक हिस्सा आंशिक रूप से निकाल सकते हैं।'),
                ('60 पर NPS से कितना एक साथ मिलता है?', 'दिसंबर 2025 के नियमों से ग़ैर-सरकारी सदस्य ₹12 लाख से बड़े फ़ंड का 80% तक एक साथ ले सकते हैं, कम से कम 20% की एन्युटी लेनी होती है। ₹8 लाख तक का पूरा फ़ंड एक साथ मिल सकता है।'),
                ('नौकरी छूट जाए तो NPS का क्या होगा?', 'खाता चालू रहता है और पैसा बढ़ता रहता है। Tier-1 में साल में कम से कम ₹1,000 जमा करते रहें ताकि खाता फ़्रीज़ न हो।'),
                ('अटल पेंशन योजना में कौन नहीं जुड़ सकता?', '1 अक्टूबर 2022 से इनकम टैक्स भरने वाले नए खाते नहीं खोल सकते। जुड़ने की उम्र 18 से 40 साल है।'),
            ]),
            ('Nivesguru के बारे में', [
                ('क्या ये कैलकुलेटर मुफ़्त हैं?', 'हाँ, सभी कैलकुलेटर पूरी तरह मुफ़्त हैं, बिना साइन-अप। साइट विज्ञापनों से चलती है।'),
                ('क्या आप मेरी जानकारी सेव करते हैं?', 'नहीं। कैलकुलेटर आपके ब्राउज़र में चलते हैं। मनी हब का डेटा भी सिर्फ़ आपके फ़ोन/ब्राउज़र में रहता है। हम कभी खाता नंबर, OTP या पासवर्ड नहीं माँगते।'),
                ('क्या नतीजे बिल्कुल सही होते हैं?', 'हिसाब आधिकारिक फ़ॉर्मूलों से होता है, पर नतीजे अनुमान हैं — बैंक का गोल करने का तरीक़ा या तारीख़ अलग होने से कुछ रुपयों का फ़र्क़ आ सकता है। अंतिम रकम बैंक/डाकघर से पक्की करें।'),
            ]),
        ],
    ),
    'bn': dict(
        title='সাধারণ প্রশ্ন আর উত্তর — সঞ্চয়, FD, PPF, NPS | Nivesguru',
        desc='সেভিংস অ্যাকাউন্ট, FD, RD, PPF, সুকন্যা, NSC, NPS আর অটল পেনশন নিয়ে চেনা প্রশ্নের সোজা উত্তর, সহজ বাংলায়। অক্টোবর–ডিসেম্বর 2026-এর হার আর নিয়ম অনুযায়ী।',
        h1='সাধারণ প্রশ্ন আর উত্তর',
        intro='সঞ্চয় আর বিনিয়োগ নিয়ে যে প্রশ্নগুলো লোকে আমাদের সবচেয়ে বেশি করেন — ছোট, সোজা উত্তরসহ। প্রতিটা উত্তরের সঙ্গে সেই বিষয়ের ক্যালকুলেটরও আছে।',
        groups=[
            ('ব্যাংক: সেভিংস, FD, RD', [
                ('সেভিংস অ্যাকাউন্টে কত সুদ পাওয়া যায়?', 'বড় সরকারি ব্যাংক সাধারণত বছরে 2.5–3% দেয়। সুদ রোজকার ব্যালান্সে হিসেব হয় আর সাধারণত প্রতি তিন মাসে অ্যাকাউন্টে জমা পড়ে।'),
                ('FD-র সুদে কর কবে লাগে, TDS কবে কাটে?', 'FD-র পুরো সুদই করযোগ্য। এক ব্যাংকে বছরের সুদ ₹50,000 (প্রবীণ নাগরিক ₹1 লাখ)-এর বেশি হলে 10% TDS কাটে। আয় করের সীমার নিচে হলে ফর্ম 15G/15H জমা দিন।'),
                ('মেয়াদের আগে FD ভাঙালে কী হয়?', 'যতদিন FD চলেছে, সেই মেয়াদের হারে সুদ মেলে, আর সাধারণত 0.5–1% জরিমানা কাটে। 5 বছরের ট্যাক্স সেভার FD আগে ভাঙে না।'),
                ('RD-র কিস্তি ফসকালে?', 'ব্যাংক সামান্য জরিমানা নেয়; পরপর কয়েকটা কিস্তি বাদ গেলে RD বন্ধ হয়ে যেতে পারে। কিস্তির তারিখ মাইনে ঢোকার 2–3 দিন পরে রাখুন।'),
                ('ব্যাংকে রাখা টাকা কতটা নিরাপদ?', 'প্রতিটা ব্যাংকে একজনের মোট জমা ₹5 লাখ পর্যন্ত DICGC বিমায় সুরক্ষিত। ডাকঘরের প্রকল্পে পুরো টাকার সরকারি গ্যারান্টি।'),
            ]),
            ('ডাকঘর আর সরকারি প্রকল্প', [
                ('PPF থেকে টাকা কবে তোলা যায়?', 'পুরো টাকা 15 বছর পরে। 7ম বছর থেকে বছরে একবার আংশিক তোলা যায়, আর তৃতীয় বছর থেকে PPF-এর উপর লোনও মেলে। 15 বছর পরে 5 বছর করে অ্যাকাউন্ট বাড়ানো যায়।'),
                ('সুকন্যা সমৃদ্ধির নিয়ম কী?', 'মেয়ের 10 বছর হওয়ার আগে অ্যাকাউন্ট খোলা যায়। বছরে অন্তত ₹250, বড়জোর ₹1.5 লাখ, 15 বছর পর্যন্ত জমা। অ্যাকাউন্ট পূর্ণ হয় 21 বছরে; 18-র পরে পড়াশোনা বা বিয়ের জন্য টাকা তোলা যায়। এখন সুদ 8.2%।'),
                ('NSC কি মেয়াদের আগে তোলা যায়?', 'না, শুধু অ্যাকাউন্টধারীর মৃত্যু বা আদালতের নির্দেশের মতো বিশেষ ক্ষেত্রে। NSC 5 বছরের, এখন সুদ 7.7%।'),
                ('পোস্ট অফিসের হার কবে বদলায়?', 'অর্থ মন্ত্রক প্রতি ত্রৈমাসিকে (জানুয়ারি, এপ্রিল, জুলাই, অক্টোবরের আগে) হার ঘোষণা করে। অক্টোবর–ডিসেম্বর 2026-এর হার আগের ত্রৈমাসিকের মতোই।'),
            ]),
            ('পেনশন: NPS আর অটল পেনশন', [
                ('60-এর আগে কি NPS থেকে বেরোনো যায়?', 'হ্যাঁ, তবে আগে বেরোলে তহবিলের বড় অংশ দিয়ে অ্যানুইটি (পেনশন) কিনতে হয়। অ্যাকাউন্ট 3 বছরের পুরনো হলে পড়াশোনা, বিয়ে, বাড়ি বা অসুখের জন্য নিজের জমার একটা অংশ আংশিক তোলা যায়।'),
                ('60-এ NPS থেকে একসঙ্গে কত পাওয়া যায়?', 'ডিসেম্বর 2025-এর নিয়মে বেসরকারি সদস্যরা ₹12 লাখের বেশি তহবিলের 80% পর্যন্ত একসঙ্গে নিতে পারেন, অন্তত 20% দিয়ে অ্যানুইটি কিনতে হয়। ₹8 লাখ পর্যন্ত পুরো তহবিলই একসঙ্গে তোলা যায়।'),
                ('চাকরি চলে গেলে NPS-এর কী হবে?', 'অ্যাকাউন্ট চালু থাকে, টাকাও বাড়তে থাকে। Tier-1-এ বছরে অন্তত ₹1,000 জমা দিয়ে যান, যাতে অ্যাকাউন্ট ফ্রিজ না হয়।'),
                ('অটল পেনশন যোজনায় কারা যোগ দিতে পারেন না?', '1 অক্টোবর 2022 থেকে আয়করদাতারা নতুন অ্যাকাউন্ট খুলতে পারেন না। যোগ দেওয়ার বয়স 18 থেকে 40।'),
            ]),
            ('Nivesguru নিয়ে', [
                ('ক্যালকুলেটরগুলো কি বিনামূল্যে?', 'হ্যাঁ, সব ক্যালকুলেটর পুরোপুরি বিনামূল্যে, সাইন-আপ ছাড়াই। সাইট চলে বিজ্ঞাপনে।'),
                ('আপনারা কি আমার তথ্য রেখে দেন?', 'না। ক্যালকুলেটর আপনার ব্রাউজারেই চলে। মানি হাবের তথ্যও শুধু আপনার ফোন/ব্রাউজারে থাকে। আমরা কখনো অ্যাকাউন্ট নম্বর, OTP বা পাসওয়ার্ড চাই না।'),
                ('ফল কি একদম নির্ভুল?', 'হিসেব সরকারি সূত্রে হয়, তবে ফল আন্দাজ — ব্যাংকের রাউন্ড করার ধরন বা তারিখের তফাতে কয়েক টাকার ফারাক হতে পারে। চূড়ান্ত অঙ্ক ব্যাংক/ডাকঘর থেকে মিলিয়ে নিন।'),
            ]),
        ],
    ),
}


def faq(lang):
    c = FAQ[lang]
    out = ''
    for i, (g, qs) in enumerate(c['groups']):
        out += h(g) + accordion(qs, f'fq{i}')
    return section(out, 'faq')


def faq_all(lang): return [qa for _, qs in FAQ[lang]['groups'] for qa in qs]


# ================================================================ SERVICES (web / digital services of the team)
SERV = {
    'hi': dict(
        title='हमारी सेवाएँ: वेबसाइट, SEO और डिजिटल मार्केटिंग | Nivesguru',
        desc='Nivesguru टीम छोटे कारोबार, दुकानों और संस्थाओं के लिए वेबसाइट बनाने, SEO और डिजिटल मार्केटिंग का काम करती है — हिंदी, बांग्ला और अंग्रेज़ी में। काम के बारे में जानें और संपर्क करें।',
        h1='हमारी सेवाएँ: वेबसाइट, SEO और डिजिटल मार्केटिंग',
        intro='Nivesguru के कैलकुलेटर बनाने वाली यही टीम छोटे कारोबार, दुकानों, स्कूलों और संस्थाओं के लिए भी काम करती है — तेज़ वेबसाइट, Google पर दिखना, और सोशल मीडिया पर सही ग्राहकों तक पहुँचना।',
        items=[('वेबसाइट और वेब ऐप', 'मोबाइल पर तेज़ खुलने वाली, आसान और भरोसेमंद वेबसाइट — दुकान, क्लिनिक, स्कूल या कंपनी के लिए। ज़रूरत हो तो ऑनलाइन बुकिंग, फ़ॉर्म, पेमेंट या ऐप जैसी सुविधाएँ (PWA)। बनने के बाद देखभाल और अपडेट भी।'),
               ('SEO — Google पर दिखना', 'आपके ग्राहक Google पर क्या खोजते हैं, यह समझकर वेबसाइट और कंटेंट तैयार करना, पेज की स्पीड ठीक करना, Google Business Profile सँवारना और हर महीने नतीजों की रिपोर्ट। हिंदी और बांग्ला खोज पर ख़ास ध्यान।'),
               ('डिजिटल मार्केटिंग', 'Facebook, Instagram, YouTube और WhatsApp पर पोस्ट, विज्ञापन और कंटेंट की योजना — बजट के हिसाब से, ताकि पैसा सही लोगों तक पहुँचे। हर अभियान का हिसाब साफ़-साफ़।')],
        what_h='हम क्या करते हैं', how_h='काम कैसे होता है',
        how=['पहली बातचीत मुफ़्त: आप अपनी ज़रूरत बताते हैं, हम सीधा सुझाव और ख़र्च का अंदाज़ा देते हैं।',
             'लिखित योजना: क्या बनेगा, कितने दिन में, कितने में — सब पहले से तय।',
             'बीच-बीच में दिखाते हैं: हर चरण पर आप देखकर बदलाव बता सकते हैं।',
             'लॉन्च के बाद भी साथ: छोटे बदलाव और सवालों के लिए हम उपलब्ध रहते हैं।'],
        cta='काम के बारे में बात करनी है? लिखें nivesguru@gmail.com या फ़ोन करें 93823 99893।',
        team_h='टीम Nivesguru',
        roles={'Co-Founder | Developer': 'सह-संस्थापक | डेवलपर', 'Co-Founder | UI/UX | Media': 'सह-संस्थापक | UI/UX | मीडिया',
               'Consultant | Brand Advocate': 'सलाहकार | ब्रांड एडवोकेट', 'Founder | PM | Developer': 'संस्थापक | PM | डेवलपर'},
    ),
    'bn': dict(
        title='আমাদের পরিষেবা: ওয়েবসাইট, SEO আর ডিজিটাল মার্কেটিং | Nivesguru',
        desc='Nivesguru টিম ছোট ব্যবসা, দোকান আর প্রতিষ্ঠানের জন্য ওয়েবসাইট বানানো, SEO আর ডিজিটাল মার্কেটিংয়ের কাজ করে — বাংলা, হিন্দি আর ইংরেজিতে। কাজের কথা জানুন, যোগাযোগ করুন।',
        h1='আমাদের পরিষেবা: ওয়েবসাইট, SEO আর ডিজিটাল মার্কেটিং',
        intro='Nivesguru-র ক্যালকুলেটর যারা বানায়, সেই টিমই ছোট ব্যবসা, দোকান, স্কুল আর প্রতিষ্ঠানের জন্যও কাজ করে — চটপটে ওয়েবসাইট, Google-এ চোখে পড়া, আর সোশ্যাল মিডিয়ায় ঠিক খদ্দেরের কাছে পৌঁছনো।',
        items=[('ওয়েবসাইট আর ওয়েব অ্যাপ', 'মোবাইলে তাড়াতাড়ি খোলে, সহজ আর ভরসাযোগ্য ওয়েবসাইট — দোকান, ক্লিনিক, স্কুল বা কোম্পানির জন্য। দরকারে অনলাইন বুকিং, ফর্ম, পেমেন্ট বা অ্যাপের মতো সুবিধা (PWA)। তৈরির পরে দেখাশোনা আর আপডেটও।'),
               ('SEO — Google-এ চোখে পড়া', 'আপনার খদ্দেররা Google-এ কী খোঁজেন বুঝে ওয়েবসাইট আর লেখা সাজানো, পাতার গতি ঠিক করা, Google Business Profile গুছিয়ে দেওয়া আর প্রতি মাসে ফলাফলের রিপোর্ট। বাংলা আর হিন্দি সার্চে বিশেষ নজর।'),
               ('ডিজিটাল মার্কেটিং', 'Facebook, Instagram, YouTube আর WhatsApp-এ পোস্ট, বিজ্ঞাপন আর কনটেন্টের পরিকল্পনা — বাজেট বুঝে, যাতে টাকা ঠিক মানুষের কাছে পৌঁছয়। প্রতিটা ক্যাম্পেনের হিসেব পরিষ্কার।')],
        what_h='আমরা কী করি', how_h='কাজ কীভাবে হয়',
        how=['প্রথম কথাবার্তা বিনামূল্যে: আপনি দরকারটা বলুন, আমরা সোজা পরামর্শ আর খরচের আন্দাজ দেব।',
             'লিখিত পরিকল্পনা: কী তৈরি হবে, কতদিনে, কত খরচে — সব আগে থেকে ঠিক।',
             'মাঝে মাঝে দেখিয়ে নিই: প্রতিটা ধাপে দেখে আপনি বদল বলতে পারবেন।',
             'চালু হওয়ার পরেও পাশে: ছোটখাটো বদল আর প্রশ্নের জন্য আমরা আছি।'],
        cta='কাজের ব্যাপারে কথা বলতে চান? লিখুন nivesguru@gmail.com বা ফোন করুন 93823 99893।',
        team_h='টিম Nivesguru',
        roles={'Co-Founder | Developer': 'সহ-প্রতিষ্ঠাতা | ডেভেলপার', 'Co-Founder | UI/UX | Media': 'সহ-প্রতিষ্ঠাতা | UI/UX | মিডিয়া',
               'Consultant | Brand Advocate': 'পরামর্শদাতা | ব্র্যান্ড অ্যাডভোকেট', 'Founder | PM | Developer': 'প্রতিষ্ঠাতা | PM | ডেভেলপার'},
    ),
}


def services(lang, doc):
    c = SERV[lang]
    a, b = region(doc)
    r = doc[a:b]
    t = r.find('<section class="main" id="section2">')
    team = r[t:r.rfind('</section>') + len('</section>')]
    team = re.sub(r'(<h2 class="lead fw-bold text-center fs-3 mb-3">).*?(</h2>)', lambda m: m.group(1) + c['team_h'] + m.group(2), team, count=1, flags=re.S)
    for k, v in c['roles'].items():
        team = team.replace(f'>{k}<', f'>{v}<')
    items = cards([('#contact', t, d) for t, d in c['items']]).replace('href="#contact"', f'href="/{lang}/contact-us"')
    body = h(c['what_h']) + items + h(c['how_h']) + ol(c['how']) + p(f'<b>{c["cta"]}</b>')
    return section(body, 'services') + '    ' + team + '\n'


# ================================================================ run
def run():
    for lang in ('hi', 'bn'):
        for slug, cfg, fn in (('index', HOME, None), ('about-us', ABOUT, about), ('contact-us', CONTACT, contact),
                              ('faq-page', FAQ, None), ('services', SERV, services)):
            path = os.path.join(REPO, lang, slug + '.html')
            doc = open(path, encoding='utf-8').read()
            c = cfg[lang]
            if slug == 'index':
                new = home(lang)
                doc = doc.replace('href="../bn/bank-balance-check"' if lang == 'hi' else 'href="../hi/bank-balance-check"',
                                  f'href="/{lang}/bank-balance-check"')
            elif slug == 'faq-page':
                new = faq(lang)
            else:
                new = fn(lang, doc)
            doc = swap_region(doc, new)
            doc = swap_header(doc, hero(lang, doc)) if slug == 'index' else swap_hero(doc, c['h1'], c['intro'])
            doc = swap_head(doc, c['title'], c['desc'])
            doc = swap_ld(doc, c['title'], c['desc'], faq_all(lang) if slug == 'faq-page' else None)
            for w in ('নিভেসগুরু', 'নিবেশগুরু', 'निवेसगुरु', 'निवेशगुरु', 'निवासगुरु'):
                doc = doc.replace(w, 'Nivesguru')
            open(path, 'w', encoding='utf-8').write(doc)
            print('rewrote', lang + '/' + slug)


if __name__ == '__main__':
    run()
