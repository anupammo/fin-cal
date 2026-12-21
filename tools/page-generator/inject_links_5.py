"""Add the tax-season pages (rent receipt generator, advance tax, old vs new regime) to the menus,
footers and home pages in English, Hindi and Bengali. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

NEW = [  # slug, en, hi, bn, en blurb, hi blurb, bn blurb
    ('old-vs-new-tax-regime-calculator', 'Old vs New Regime Calculator', 'पुरानी बनाम नई कर व्यवस्था', 'পুরনো বনাম নতুন কর ব্যবস্থা',
     'Break-even deductions for your salary', 'आपकी सैलरी पर कौन-सी व्यवस्था सस्ती।', 'আপনার মাইনেতে কোন ব্যবস্থা সস্তা।'),
    ('rent-receipt-generator', 'Rent Receipt Generator', 'किराया रसीद जनरेटर', 'ভাড়ার রসিদ জেনারেটর',
     '12 receipts for HRA proof, as PDF', 'HRA प्रूफ़ के लिए 12 रसीदें, PDF में।', 'HRA প্রমাণের জন্য 12টা রসিদ, PDF-এ।'),
    ('advance-tax-calculator', 'Advance Tax Calculator', 'एडवांस टैक्स कैलकुलेटर', 'অ্যাডভান্স ট্যাক্স ক্যালকুলেটর',
     'Last instalment due 15 March 2027', 'आख़िरी किस्त 15 मार्च 2027 तक।', 'শেষ কিস্তি 15 মার্চ 2027-এর মধ্যে।'),
]
IDX = {'en': 1, 'hi': 2, 'bn': 3}
counts = {}


def bump(k):
    counts[k] = counts.get(k, 0) + 1


for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    # Menu anchor: the 80C planner (English, Hindi), else the HRA calculator (Bengali, and any page without 80C).
    for kind, tpl in (('dropdown-item', '<li><a class="dropdown-item" href="{}">{}</a></li>'),
                      ('nav-link', '<li class="nav-item"><a class="nav-link" href="{}">{}</a></li>')):
        for anchor in ('80c-tax-saving-calculator', 'hra-calculator'):
            m = re.search(r'\n(\s*)<li(?: class="nav-item")?><a class="' + kind + r'" href="' + anchor + r'">[^<]*</a></li>', h)
            if m:
                add = ''.join('\n' + m.group(1) + tpl.format(s[0], s[IDX[lang]]) for s in NEW
                              if f'{kind}" href="{s[0]}"' not in h)
                if add:
                    h = h[:m.end()] + add + h[m.end():]; bump(kind)
                break
    # Home pages: cards
    if f == 'index.html' and 'href="rent-receipt-generator">Rent Receipt' not in h.split('id="new-calculators"')[1][:3000]:
        card = '''                <div class="col-lg-3 col-md-4 col-6">
                    <div class="card shadow-sm h-100 p-3 border-0">
                        <h3 class="card-title h6 mb-1"><a class="stretched-link" href="{}">{}</a></h3>
                        <p class="small text-muted mb-0">{}</p>
                    </div>
                </div>
'''
        anchor = '            <h2 class="h4 mb-3">New &amp; updated for FY 2026-27</h2>\n            <div class="row g-3">\n'
        h = h.replace(anchor, anchor + ''.join(card.format(s[0], s[1], s[4]) for s in NEW), 1); bump('home')
        h = h.replace('<a class="ng-chip" href="income-tax-calculator">Income tax</a>',
                      '<a class="ng-chip" href="income-tax-calculator">Income tax</a>\n                    <a class="ng-chip" href="old-vs-new-tax-regime-calculator">Old vs new regime</a>', 1)
    if lang != 'en' and os.path.basename(f) == 'index.html' and f'href="/{lang}/rent-receipt-generator"' not in h:
        m = re.search(r'(<section class="my-5" id="salary-tax">.*?<div class="row g-3 mb-2">)', h, re.S)
        if m:
            cs = ''.join(f'''
                        <div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/{lang}/{s[0]}">
                            <div class="card-body"><h3 class="h6 mb-1">{s[IDX[lang]]}</h3><p class="small text-body-secondary mb-0">{s[IDX[lang] + 3]}</p></div></a></div>''' for s in NEW)
            h = h[:m.end()] + cs + h[m.end():]; bump('home-' + lang)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')
print(counts)
