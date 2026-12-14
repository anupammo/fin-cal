"""Point the phone language menu (English / हिंदी / বাংলা) on every page at the same page in that language,
or at that language's home page when it has no translation. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ITEM = re.compile(r'(<a class="dropdown-item" href=")[^"]*(">)(English|हिंदी|বাংলা)(</a>)')
CODE = {'English': 'en', 'हिंदी': 'hi', 'বাংলা': 'bn'}
SKIP = {'404', 'offline', 'google843786092a7f748f', 'hdu16dvs7z7j2wf1um4dj8md16j4v0'}
def exists(lang, slug):
    return os.path.exists((slug if lang == 'en' else lang + '/' + slug) + '.html')
def target(lang, slug):
    if slug == 'index':
        return '/' if lang == 'en' else '/' + lang + '/'
    if exists(lang, slug):
        return '/' + slug if lang == 'en' else '/' + lang + '/' + slug
    return '/' if lang == 'en' else '/' + lang + '/'
n = 0
for f in sorted(glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html')):
    slug = os.path.basename(f)[:-5]
    if slug in SKIP:
        continue
    h = open(f, encoding='utf-8', newline='').read()
    alt = {l: u for u, l in re.findall(r'<link rel="alternate" href="https://nivesguru\.in(/[^"]*)" hreflang="(en|hi|bn)"', h)}
    h2 = ITEM.sub(lambda m: m.group(1) + alt.get(CODE[m.group(3)], target(CODE[m.group(3)], slug)) + m.group(2) + m.group(3) + m.group(4), h)
    if h2 != h:
        open(f, 'w', encoding='utf-8', newline='').write(h2); n += 1
print('language menu fixed on', n, 'pages')
