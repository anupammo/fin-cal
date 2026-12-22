"""Add the SGB redemption calculator to menus and the existing SGB pages. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
S = 'sgb-redemption-calculator'
WORD = {'en': 'SGB Redemption Calculator', 'hi': 'SGB रिडेम्पशन कैलकुलेटर', 'bn': 'SGB রিডেম্পশন ক্যালকুলেটর'}
LINE = {'en': '<p class="lead fs-6"><b>Redeeming early?</b> Use the <a href="sgb-redemption-calculator">SGB redemption calculator</a> to see what RBI pays at the latest redemption price and the tax after 1 April 2026.</p>',
        'hi': '<p><b>जल्दी रिडीम कर रहे हैं?</b> <a href="/hi/sgb-redemption-calculator">SGB रिडेम्पशन कैलकुलेटर</a> से देखें RBI के ताज़ा भाव पर कितना मिलेगा और 1 अप्रैल 2026 के बाद कितना टैक्स।</p>',
        'bn': '<p><b>আগে রিডিম করছেন?</b> <a href="/bn/sgb-redemption-calculator">SGB রিডেম্পশন ক্যালকুলেটর</a> দিয়ে দেখুন RBI-র সর্বশেষ দরে কত পাবেন আর 1 এপ্রিল 2026-এর পর কত কর।</p>'}
c = {}
for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    lang = f.split('/')[0] if '/' in f else 'en'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    if f'dropdown-item" href="{S}"' not in h:
        m = re.search(r'\n(\s*)<li><a class="dropdown-item" href="sgb-calculator">[^<]*</a></li>', h)
        if m:
            h = h[:m.end()] + f'\n{m.group(1)}<li><a class="dropdown-item" href="{S}">{WORD[lang]}</a></li>' + h[m.end():]; c['menu'] = c.get('menu', 0) + 1
    base = os.path.basename(f)
    if base in ('sgb-calculator.html', 'sovereign-gold-bond-calculator.html') and 'Redeeming early?' not in h and 'जल्दी रिडीम कर रहे' not in h and 'আগে রিডিম করছেন' not in h:
        anchor = {'en': r'\n(\s*)<h2 class="h4 mb-3" id="conclusion">' if 'sovereign' in base else r'\n(\s*)<h2[^>]*>[^<]*Sovereign Gold Bond[^<]*Tax',
                  'hi': r'\n(\s*)<h2 id="faq">', 'bn': r'\n(\s*)<h2>এই ক্যালকুলেটরগুলোও কাজে লাগবে</h2>'}[lang]
        m = re.search(anchor, h)
        if not m and lang == 'en':
            m = re.search(r'\n(\s*)<h2 class="h4[^"]*"[^>]*>[^<]*(FAQ|Conclusion)', h)
        if m:
            h = h[:m.start()] + f'\n{m.group(1)}{LINE[lang]}' + h[m.start():]; c['line'] = c.get('line', 0) + 1
        else:
            print('no anchor', f)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); c['files'] = c.get('files', 0) + 1
print(c)
