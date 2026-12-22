"""Batch 7: add car loan, personal loan, DA and leave encashment calculators to menus, footers, home pages and
related-calculator lines on existing pages. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

NEW = {  # slug: (after-slug in menus, en, hi, bn, blurb en, hi, bn)
    'car-loan-emi-calculator': ('home-loan-emi-calculator', 'Car Loan EMI Calculator', 'कार लोन EMI कैलकुलेटर', 'কার লোন EMI ক্যালকুলেটর',
                                'EMI, interest and fee with GST', 'EMI, ब्याज और GST सहित फ़ीस।', 'EMI, সুদ আর GST সহ ফি।'),
    'personal-loan-emi-calculator': ('car-loan-emi-calculator', 'Personal Loan EMI Calculator', 'पर्सनल लोन EMI कैलकुलेटर', 'পার্সোনাল লোন EMI ক্যালকুলেটর',
                                     'EMI and the full cost of borrowing', 'EMI और उधार की पूरी लागत।', 'EMI আর ধারের পুরো খরচ।'),
    'da-calculator': ('gratuity-calculator', 'DA Calculator (63%)', 'DA कैलकुलेटर (63%)', 'DA ক্যালকুলেটর (63%)',
                      'DA 63%, arrears, 8th Pay Commission estimate', 'DA 63%, एरियर, 8वें वेतन आयोग का अनुमान।', 'DA 63%, এরিয়ার, অষ্টম বেতন কমিশনের অনুমান।'),
    'leave-encashment-calculator': ('da-calculator', 'Leave Encashment Calculator', 'लीव एनकैशमेंट कैलकुलेटर', 'লিভ এনক্যাশমেন্ট ক্যালকুলেটর',
                                    'Amount and ₹25 lakh tax exemption', 'रकम और ₹25 लाख की टैक्स छूट।', 'টাকা আর ₹25 লাখের করছাড়।'),
}
IDX = {'en': 1, 'hi': 2, 'bn': 3}
# related-line additions: page slug -> new slugs to append to its "Related calculators" paragraph
RELATED = {'home-loan-emi-calculator': ['car-loan-emi-calculator', 'personal-loan-emi-calculator'],
           'emi-calculator-online': ['car-loan-emi-calculator', 'personal-loan-emi-calculator'],
           'gratuity-calculator': ['leave-encashment-calculator', 'da-calculator'],
           'salary-calculator': ['da-calculator', 'leave-encashment-calculator'],
           'hra-calculator': ['da-calculator']}
counts = {}


def bump(k):
    counts[k] = counts.get(k, 0) + 1


for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    for slug, v in NEW.items():
        if f'dropdown-item" href="{slug}"' not in h:
            m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="' + v[0] + r'">[^<]*</a></li>', h)
            if m:
                h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="{slug}">{v[IDX[lang]]}</a></li>' + h[m.end():]; bump('menu')
        if lang == 'en' and f'nav-link" href="{slug}"' not in h:
            m = re.search(r'\n(\s*)<li class="nav-item"><a class="nav-link" href="nps-vs-ppf-vs-epf-calculator">[^<]*</a></li>', h)
            if m:
                h = h[:m.end()] + f'\n{m.group(1)}<li class="nav-item"><a class="nav-link" href="{slug}">{v[1]}</a></li>' + h[m.end():]; bump('footer')
    base = os.path.basename(f)[:-5]
    if base in RELATED:
        pre = '' if lang == 'en' else f'/{lang}/'
        m = re.search(r'(<h2>(Related calculators|ये कैलकुलेटर भी काम आएँगे|এই ক্যালকুলেটরগুলোও কাজে লাগবে|Related Calculators)</h2>\s*<p>)(.*?)(</p>)', h, re.S)
        if m:
            add = ''.join(f' · <a href="{pre}{s}">{NEW[s][IDX[lang]]}</a>' for s in RELATED[base] if f'{s}"' not in m.group(3))
            if add:
                h = h[:m.start(4)] + add + h[m.start(4):]; bump('related')
    if f == 'index.html' and 'stretched-link" href="da-calculator"' not in h:
        anchor = '            <h2 class="h4 mb-3">New &amp; updated for FY 2026-27</h2>\n            <div class="row g-3">\n'
        cards = ''.join(f'''                <div class="col-lg-3 col-md-4 col-6">
                    <div class="card shadow-sm h-100 p-3 border-0">
                        <h3 class="card-title h6 mb-1"><a class="stretched-link" href="{s}">{NEW[s][1]}</a></h3>
                        <p class="small text-muted mb-0">{NEW[s][4]}</p>
                    </div>
                </div>
''' for s in NEW)
        if anchor in h:
            h = h.replace(anchor, anchor + cards, 1); bump('home')
    if lang != 'en' and base == 'index' and f'href="/{lang}/da-calculator"' not in h:
        m = re.search(r'(<section class="my-5" id="salary-tax">.*?<div class="row g-3 mb-2">)', h, re.S)
        if m:
            cs = ''.join(f'''
                        <div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="/{lang}/{s}">
                            <div class="card-body"><h3 class="h6 mb-1">{NEW[s][IDX[lang]]}</h3><p class="small text-body-secondary mb-0">{NEW[s][IDX[lang] + 3]}</p></div></a></div>''' for s in NEW)
            h = h[:m.end()] + cs + h[m.end():]; bump('home-' + lang)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); bump('files')
print(counts)
