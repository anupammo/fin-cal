"""Add the goal SIP calculator to the menus right after the step-up SIP calculator, in English, Hindi and Bengali. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NAME = {'en': 'Goal SIP Calculator', 'hi': 'गोल SIP कैलकुलेटर', 'bn': 'গোল SIP ক্যালকুলেটর'}
DROP = re.compile(r'(\n(\s*)<li><a class="dropdown-item" href="step-up-sip-calculator">[^<]*</a></li>)')
NAV = re.compile(r'(\n(\s*)<li class="nav-item"><a class="nav-link" href="step-up-sip-calculator">[^<]*</a></li>)')
n = 0
for f in glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html'):
    lang = f.split('/')[0] if '/' in f else 'en'
    h = open(f, encoding='utf-8', newline='').read(); o = h
    if 'href="goal-sip-calculator">' not in h:
        h = DROP.sub(lambda m: m.group(1) + '\n' + m.group(2) + f'<li><a class="dropdown-item" href="goal-sip-calculator">{NAME[lang]}</a></li>', h, 1)
        h = NAV.sub(lambda m: m.group(1) + '\n' + m.group(2) + f'<li class="nav-item"><a class="nav-link" href="goal-sip-calculator">{NAME[lang]}</a></li>', h, 1)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); n += 1
print('goal SIP link added on', n, 'pages')
