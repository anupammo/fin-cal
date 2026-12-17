"""Add a one-line "education only, not advice" note to the footer of every page, in the page's language.

Run after the page pipeline. Safe to rerun: pages that already have it are skipped.
"""
import glob, os, re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

TEXT = {
    'en': "Nivesguru's calculators and articles are for education only and are not investment, tax or legal advice. "
          "Results are estimates: check current rates and rules, or ask a SEBI-registered adviser, before you decide.",
    'hi': 'Nivesguru के कैलकुलेटर और लेख सिर्फ़ जानकारी के लिए हैं — यह निवेश, टैक्स या क़ानूनी सलाह नहीं है। '
          'नतीजे अनुमान हैं; फ़ैसला लेने से पहले ताज़ा दरें और नियम जाँच लें, या SEBI में पंजीकृत सलाहकार से पूछें।',
    'bn': 'Nivesguru-র ক্যালকুলেটর আর লেখা শুধু জানার জন্য — এটা বিনিয়োগ, কর বা আইনি পরামর্শ নয়। '
          'ফলাফল আনুমানিক; সিদ্ধান্ত নেওয়ার আগে সর্বশেষ হার আর নিয়ম মিলিয়ে নিন, বা SEBI-তে নথিভুক্ত উপদেষ্টাকে জিজ্ঞেস করুন।',
}
COPY = re.compile(r'(\n[ \t]*)(<p>(?:🇮🇳 )?Nivesguru &copy)')

n = 0
for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    h = open(f, encoding='utf-8').read()
    if 'ng-disclaimer' in h:
        continue
    lang = 'hi' if f.startswith('hi/') else 'bn' if f.startswith('bn/') else 'en'
    m = COPY.search(h)
    if not m:
        continue
    note = f'{m.group(1)}<p class="ng-disclaimer small mx-auto mb-3" style="max-width:60rem">{TEXT[lang]}</p>'
    h = h[:m.start()] + note + h[m.start():]
    h = h.replace('Co-Sponserd -', 'Co-sponsored by')
    open(f, 'w', encoding='utf-8').write(h)
    n += 1
print(f'disclaimer added to {n} page(s)')
