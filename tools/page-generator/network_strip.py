"""'More from Nivesguru' strip on the English, Hindi and Bengali home pages.

One place for the product list. Icons are inline SVG (no hotlinked logos, which broke when the
other sites moved their files). Idempotent: replaces the whole <section class="ng-network ...">.

    python3 network_strip.py            # rewrite the strip on index.html, hi/index.html, bn/index.html
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

HEAD = {'en': 'More from Nivesguru', 'hi': 'Nivesguru से और भी', 'bn': 'Nivesguru থেকে আরও'}

# 24px stroke icons (inherit the tile colour)
ICON = {
    'bank': '<path d="M3 10h18"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8"/><path d="M3 21h18"/><path d="m12 3 9 5H3z"/>',
    'health': '<path d="M20.8 5.6a5 5 0 0 0-7.1 0L12 7.3l-1.7-1.7a5 5 0 1 0-7.1 7.1L12 21.5l8.8-8.8a5 5 0 0 0 0-7.1z"/><path d="M8 12h2l1-2 2 4 1-2h2"/>',
    'school': '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/>',
    'resort': '<path d="M3 21h18"/><path d="M12 4c-3 0-6 2-7 5h14c-1-3-4-5-7-5z"/><path d="M12 9v12"/><path d="M7 21c0-2.5 2-4 5-4s5 1.5 5 4"/>',
    'chrome': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5h8.2M8.97 13.75 4.9 6.7M15.03 13.75 10.9 20.9"/>',
    'bike': '<circle cx="5.5" cy="16.5" r="3.5"/><circle cx="18.5" cy="16.5" r="3.5"/><path d="M5.5 16.5 9 10h6l3.5 6.5M9 10l3.5 6.5L15 10M15 10l-1-3h3M7.5 10H10"/>',
    'plugin': '<path d="M9 3v5M15 3v5"/><path d="M6 8h12v3a6 6 0 0 1-12 0z"/><path d="M12 17v4"/>',
}

# (href, icon, name, {lang: what it is}); first entry is the site's own page
PRODUCTS = [
    (None, 'bank', None, {}),
    ('https://fitly-virid-phi.vercel.app', 'health', 'Fitly',
     {'en': 'Family health app', 'hi': 'परिवार का हेल्थ ऐप', 'bn': 'পরিবারের হেলথ অ্যাপ'}),
    ({'en': 'https://wheelguru.anupammondal.in', 'hi': 'https://wheelguru.anupammondal.in/hi', 'bn': 'https://wheelguru.anupammondal.in/bn'}, 'bike', 'Wheelguru',
     {'en': 'Bike prices, compare and EMI', 'hi': 'बाइक की कीमत, तुलना और EMI', 'bn': 'বাইকের দাম, তুলনা ও EMI'}),
    ('https://sms-app-dusky.vercel.app', 'school',
     {'en': 'School Management System', 'hi': 'स्कूल मैनेजमेंट सिस्टम', 'bn': 'স্কুল ম্যানেজমেন্ট সিস্টেম'},
     {'en': 'SaaS · web + mobile app', 'hi': 'SaaS · वेब + मोबाइल ऐप', 'bn': 'SaaS · ওয়েব + মোবাইল অ্যাপ'}),
    ('https://resort-booking-gold.vercel.app', 'resort',
     {'en': 'Resort Booking System', 'hi': 'रिज़ॉर्ट बुकिंग सिस्टम', 'bn': 'রিসর্ট বুকিং সিস্টেম'},
     {'en': 'SaaS booking engine', 'hi': 'SaaS बुकिंग इंजन', 'bn': 'SaaS বুকিং ইঞ্জিন'}),
    ('https://chromewebstore.google.com/detail/jgigdhidhmgikfnccdnehcpgoggmagfh', 'chrome', 'SEO Checklist',
     {'en': 'Chrome extension', 'hi': 'Chrome एक्सटेंशन', 'bn': 'Chrome এক্সটেনশন'}),
    ('https://wordpress.org/plugins/smart-seo-booster/', 'plugin', 'Smart SEO Booster',
     {'en': 'WordPress plugin', 'hi': 'WordPress प्लगइन', 'bn': 'WordPress প্লাগইন'}),
]

BAL = {'en': ('Bank Balance Check', 'Missed-call numbers'),
       'hi': ('बैंक बैलेंस चेक', 'मिस्ड कॉल नंबर'),
       'bn': ('ব্যাংক ব্যালান্স চেক', 'মিসড কল নম্বর')}


def network(lang):
    rows = []
    for href, icon, name, sub in PRODUCTS:
        if href is None:
            href = '/bank-balance-check' if lang == 'en' else f'/{lang}/bank-balance-check'
            title, what, rel = BAL[lang][0], BAL[lang][1], ''
        else:
            title = name[lang] if isinstance(name, dict) else name
            what, rel = sub[lang], ' rel="noopener"'
            if isinstance(href, dict):
                href = href[lang]
        rows.append(
            f'                <div class="col-lg-4 col-sm-6"><div class="card h-100 p-3"><a href="{href}"{rel} class="stretched-link d-flex align-items-center gap-3">'
            f'<span class="ng-net-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[icon]}</svg></span>'
            f'<span><span class="d-block fw-semibold">{title}</span><span class="d-block small text-body-secondary">{what}</span></span></a></div></div>\n')
    return (f'    <section class="ng-network py-2">\n        <div class="container">\n'
            f'            <h2 class="h5">{HEAD[lang]}</h2>\n            <div class="row g-3">\n'
            + ''.join(rows) + '            </div>\n        </div>\n    </section>\n')


SECTION = re.compile(r'[ \t]*<section class="ng-network[^"]*">.*?</section>\n', re.S)


def run():
    changed = 0
    for lang, rel in (('en', 'index.html'), ('hi', 'hi/index.html'), ('bn', 'bn/index.html')):
        p = os.path.join(ROOT, rel)
        s = open(p, encoding='utf-8').read()
        assert len(SECTION.findall(s)) == 1, f'{rel}: expected one ng-network section'
        new = SECTION.sub(lambda m: network(lang), s)
        if new != s:
            open(p, 'w', encoding='utf-8').write(new)
            changed += 1
    print(f'network_strip: {changed} page(s) updated')


if __name__ == '__main__':
    run()
