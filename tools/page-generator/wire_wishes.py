"""Wire every wish page in p_wishes.O into sitemap.xml, docs/url-map.txt, src/llms.njk,
assets/js/theme.js (site search), sitemap.html and the share-image list. Safe to re-run:
wish entries are rewritten in date order each time.  Usage: NG_DATE=YYYY-MM-DD python3 wire_wishes.py"""
import json, os, re
import p_wishes as W
from base import REPO

LASTMOD = os.environ.get('NG_DATE', '2026-12-25') + 'T12:00:00+05:30'
ALL = ['en', 'hi', 'bn']
occ = list(W.O.values())
SL = ['wishes'] + [o['slug'] for o in occ]


def rd(p): return open(os.path.join(REPO, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(REPO, p), 'w', encoding='utf-8').write(s)
def path(lang, slug): return slug if lang == 'en' else f'{lang}/{slug}'


# sitemap.xml: drop existing wish <url> blocks, append fresh ones before </urlset>
s = rd('sitemap.xml')
s = re.sub(r'<url>\s*<loc>https://nivesguru\.in/(?:(?:hi|bn)/)?(?:wishes|[a-z0-9-]+-wishes)</loc>.*?</url>\s*', '', s, flags=re.S)
blocks = ''.join(f'<url>\n  <loc>https://nivesguru.in/{path(l, sl)}</loc>\n  <lastmod>{LASTMOD}</lastmod>\n  <priority>{"0.80" if l == "en" else "0.70"}</priority>\n</url>\n'
                 for sl in SL for l in ALL)
s = s.replace('</urlset>', blocks + '</urlset>'); wr('sitemap.xml', s)

# docs/url-map.txt
s = rd('docs/url-map.txt')
lines = [x for x in s.split('\n') if not re.fullmatch(r'/(?:(?:hi|bn)/)?(?:wishes|[a-z0-9-]+-wishes)', x)]
k = lines.index('/bn/sgb-redemption-calculator') + 1
lines[k:k] = [f'/{path(l, sl)}' for sl in SL for l in ALL]
wr('docs/url-map.txt', '\n'.join(lines))

# src/llms.njk
s = rd('src/llms.njk')
s = re.sub(r'- \[[^\]]+\]\(https://nivesguru\.in/(?:wishes|[a-z0-9-]+-wishes)\)[^\n]*\n', '', s)
new = '- [Festival Wishes & Cards](https://nivesguru.in/wishes): a whole-year calendar of original wishes in English, Hindi and Bengali with a free name card maker\n' + ''.join(
    f'- [{o["h1"][0]}](https://nivesguru.in/{o["slug"]}): original wishes in English, Hindi and Bengali with a free name card maker\n' for o in occ)
m = re.search(r'- \[[^\]]*\]\(https://nivesguru\.in/sgb-redemption-calculator\)[^\n]*\n', s); assert m
s = s[:m.end()] + new + s[m.end():]; wr('src/llms.njk', s)

# assets/js/theme.js search entries
s = rd('assets/js/theme.js')
s = re.sub(r"        \['[^']*', '(?:wishes|[a-z0-9-]+-wishes)', 'Wishes', '[^']*'\],\n", '', s)
KW = {  # extra search words people type (Hindi/Bengali names in Latin letters)
    'christmas-wishes': 'xmas merry christmas bada din 25 december', 'new-year-wishes': 'happy new year naya saal 1 january resolution',
    'lohri-wishes': 'lohri punjabi', 'netaji-jayanti-wishes': 'subhas chandra bose parakram diwas 23 january',
    'national-girl-child-day-wishes': 'girl child day beti 24 january', 'makar-sankranti-wishes': 'pongal uttarayan poush sankranti til gud',
    'republic-day-wishes': '26 january gantantra diwas', 'saraswati-puja-wishes': 'basant panchami saraswati puja',
    'maha-shivratri-wishes': 'shivratri mahashivratri bholenath', 'eid-ul-fitr-wishes': 'eid mubarak ramzan ramadan',
    'womens-day-wishes': 'women day mahila diwas 8 march', 'holi-wishes': 'holi dol jatra dol purnima rang',
    'chaitra-navratri-wishes': 'gudi padwa ugadi hindu new year navratri', 'baisakhi-wishes': 'vaisakhi baisakhi',
    'ambedkar-jayanti-wishes': 'ambedkar jayanti babasaheb 14 april', 'poila-baisakh-wishes': 'pohela boishakh bengali new year shubho noboborsho',
    'ram-navami-wishes': 'ram navami shri ram', 'akshaya-tritiya-wishes': 'akha teej gold akshaya tritiya',
    'mothers-day-wishes': 'mother day maa', 'rabindra-jayanti-wishes': 'tagore jayanti pochise boishakh rabindranath',
    'bakrid-wishes': 'eid al adha bakri eid mubarak', 'fathers-day-wishes': 'father day papa', 'yoga-day-wishes': 'international yoga day 21 june',
    'guru-purnima-wishes': 'guru purnima teacher', 'friendship-day-wishes': 'friendship day dosti', 'independence-day-wishes': '15 august swatantrata diwas',
    'raksha-bandhan-wishes': 'rakhi raksha bandhan brother sister', 'janmashtami-wishes': 'krishna janmashtami', 'ganesh-chaturthi-wishes': 'ganpati ganesh chaturthi vinayak',
    'teachers-day-wishes': 'teachers day shikshak diwas 5 september', 'mahalaya-wishes': 'mahalaya devi paksha', 'navratri-wishes': 'navratri garba dandiya durga',
    'gandhi-jayanti-wishes': 'gandhi jayanti bapu 2 october', 'durga-puja-wishes': 'durga puja pujo sharodiya', 'dussehra-wishes': 'dussehra dasara vijayadashami bijoya',
    'karva-chauth-wishes': 'karwa chauth karva chauth', 'dhanteras-wishes': 'dhanteras dhantrayodashi gold', 'diwali-wishes': 'diwali deepavali kali puja',
    'world-savings-day-wishes': 'world savings day thrift day', 'bhai-dooj-wishes': 'bhai dooj bhai phonta bhaiya dooj', 'chhath-puja-wishes': 'chhath puja',
    'childrens-day-wishes': 'children day bal diwas 14 november',
}


def kw(o):
    words = (o['h1'][0] + ' ' + KW.get(o['slug'], '') + ' ' + o['slug'].replace('-', ' ') + ' wishes messages status card').lower().replace("'", '')
    seen = []
    [seen.append(w) for w in words.split() if w not in seen]
    return ' '.join(seen)
new = "        ['Festival Wishes & Cards', 'wishes', 'Wishes', 'festival wishes cards greetings calendar'],\n" + ''.join(
    f"        ['{o['h1'][0].replace(chr(39), chr(92) + chr(39))}', '{o['slug']}', 'Wishes', '{kw(o)}'],\n" for o in occ)
m = re.search(r"        \['SGB Redemption Calculator'[^\n]*\n", s); assert m
s = s[:m.end()] + new + s[m.end():]; wr('assets/js/theme.js', s)

# sitemap.html: one list per language
s = rd('sitemap.html')
s = re.sub(r'\t\t\t<li class="lpage"><a href="https://nivesguru\.in/(?:(?:hi|bn)/)?(?:wishes|[a-z0-9-]+-wishes)">[^<]*</a></li>\n', '', s)
hub = {'en': 'Festival Wishes & Cards', 'hi': 'त्योहारों की शुभकामनाएं', 'bn': 'উৎসবের শুভেচ্ছা'}
for l in ALL:
    i = ALL.index(l)
    new = f'\t\t\t<li class="lpage"><a href="https://nivesguru.in/{path(l, "wishes")}">{hub[l]}</a></li>\n' + ''.join(
        f'\t\t\t<li class="lpage"><a href="https://nivesguru.in/{path(l, o["slug"])}">{W.esc(o["h1"][i])}</a></li>\n' for o in occ)
    m = re.search(r'\t\t\t<li class="lpage"><a href="https://nivesguru\.in/' + re.escape(path(l, 'sgb-redemption-calculator')) + r'">[^\n]*\n', s); assert m, l
    s = s[:m.end()] + new + s[m.end():]
wr('sitemap.html', s)

# share-image list for og_wishes.cjs
items = [['wishes', 'Festival Wishes & Cards', 'Whole-year calendar · English, हिंदी, বাংলা']] + [
    [o['slug'], f"{o['h1'][0]} {o.get('year', W.YEAR_DEFAULT)}", 'Wishes · WhatsApp status · free card maker'] for o in occ]
json.dump(items, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'og_wishes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('wired', len(SL), 'slugs x 3 languages')
