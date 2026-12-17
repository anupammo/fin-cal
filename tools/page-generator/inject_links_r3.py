"""Link the salary/tax/planning calculators from every Hindi and Bengali page.

Adds them to the "Loans & tax" menu and adds a card section to the hi/bn home pages.
Safe to rerun (skips anything already present). Run after the rest of the pipeline.
"""
import glob, os, re
from base import REPO

KEYS = [  # slug, hi name, hi blurb, bn name, bn blurb
    ('salary-calculator', 'सैलरी (इन-हैंड) कैलकुलेटर', 'CTC से हर महीने हाथ में कितना आएगा।', 'স্যালারি (ইন-হ্যান্ড) ক্যালকুলেটর', 'CTC থেকে মাসে হাতে কত আসবে।'),
    ('hra-calculator', 'HRA छूट कैलकुलेटर', 'किराए पर कितना HRA टैक्स-फ़्री।', 'HRA ছাড় ক্যালকুলেটর', 'ভাড়ায় কতটা HRA করমুক্ত।'),
    ('epf-calculator', 'EPF (PF) कैलकुलेटर', 'रिटायरमेंट तक PF में कितना बनेगा।', 'EPF (PF) ক্যালকুলেটর', 'অবসর পর্যন্ত PF-এ কত জমবে।'),
    ('gratuity-calculator', 'ग्रेच्युटी कैलकुलेटर', 'नौकरी छोड़ने पर कितनी ग्रेच्युटी।', 'গ্র্যাচুইটি ক্যালকুলেটর', 'চাকরি ছাড়লে কত গ্র্যাচুইটি।'),
    ('tds-calculator', 'TDS कैलकुलेटर', 'FD ब्याज, किराया, फ़ीस पर कितना TDS।', 'TDS ক্যালকুলেটর', 'FD-র সুদ, ভাড়া, ফি-তে কত TDS।'),
    ('capital-gain-tax-calculator', 'कैपिटल गेन टैक्स कैलकुलेटर', 'शेयर, फ़ंड, प्रॉपर्टी बेचने पर टैक्स।', 'ক্যাপিটাল গেন ট্যাক্স ক্যালকুলেটর', 'শেয়ার, ফান্ড, সম্পত্তি বেচলে কর।'),
    ('gst-calculator', 'GST कैलकुलेटर', 'क़ीमत में GST जोड़ें या निकालें।', 'GST ক্যালকুলেটর', 'দামে GST যোগ বা বাদ।'),
    ('home-loan-emi-calculator', 'होम लोन EMI कैलकुलेटर', 'EMI और प्रीपेमेंट से ब्याज की बचत।', 'হোম লোন EMI ক্যালকুলেটর', 'EMI আর প্রিপেমেন্টে সুদের সাশ্রয়।'),
    ('retirement-calculator', 'रिटायरमेंट कैलकुलेटर', 'कितना फ़ंड चाहिए, आज से कितनी SIP।', 'অবসর পরিকল্পনা ক্যালকুলেটর', 'কত তহবিল লাগবে, আজ থেকে কত SIP।'),
    ('step-up-sip-calculator', 'स्टेप-अप SIP कैलकुलेटर', 'हर साल SIP बढ़ाने का असर।', 'স্টেপ-আপ SIP ক্যালকুলেটর', 'প্রতি বছর SIP বাড়ানোর ফল।'),
    ('cagr-calculator', 'CAGR कैलकुलेटर', 'निवेश हर साल औसतन कितना बढ़ा।', 'CAGR ক্যালকুলেটর', 'বিনিয়োগ বছরে গড়ে কত বাড়ল।'),
]
MENU = {'hi': 'लोन और टैक्स', 'bn': 'লোন ও ট্যাক্স'}
HEAD = {'hi': ('सैलरी, टैक्स और प्लानिंग', 'तनख़्वाह का हिसाब, टैक्स की छूट और लंबी योजना — सब अपनी भाषा में।'),
        'bn': ('মাইনে, কর আর পরিকল্পনা', 'মাইনের হিসেব, করের ছাড় আর লম্বা পরিকল্পনা — সবই নিজের ভাষায়।')}

menus = cards = 0
for lang in ('hi', 'bn'):
    for f in sorted(glob.glob(os.path.join(REPO, lang, '*.html'))):
        h = open(f, encoding='utf-8').read()
        o = h
        m = re.search(r'dropdown-toggle"[^>]*>\s*' + re.escape(MENU[lang]) + r'\s*</a>\s*<ul class="dropdown-menu">(.*?)</ul>', h, re.S)
        if m:
            body = m.group(1)
            add = ''.join(f'\n                                    <li><a class="dropdown-item" href="{k[0]}">{k[1] if lang == "hi" else k[3]}</a></li>'
                          for k in KEYS if f'href="{k[0]}"' not in body and f'href="/{lang}/{k[0]}"' not in body)
            if add:
                add = '\n                                    <li>\n                                        <hr class="dropdown-divider">\n                                    </li>' + add
                h = h[:m.end(1)] + add + '\n                                ' + h[m.end(1):]
        if os.path.basename(f) == 'index.html' and 'id="salary-tax"' not in h:
            t, d = HEAD[lang]
            cs = ''.join(f'''
                        <div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/{lang}/{k[0]}">
                            <div class="card-body"><h3 class="h6 mb-1">{k[1] if lang == "hi" else k[3]}</h3><p class="small text-body-secondary mb-0">{k[2] if lang == "hi" else k[4]}</p></div></a></div>''' for k in KEYS)
            sec = f'''    <section class="my-5" id="salary-tax">
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-lg-10 col-12">
                    <h2>{t}</h2>
                    <p>{d}</p>
                    <div class="row g-3 mb-2">{cs}
                    </div>
                </div>
            </div>
        </div>
    </section>
'''
            h = h.replace('    <section class="my-5" id="post-office">', sec + '    <section class="my-5" id="post-office">', 1)
            cards += h != o
        if h != o:
            open(f, 'w', encoding='utf-8').write(h)
            menus += 1
print(f'r3 links: {menus} page(s) updated, home sections added: {cards}')
