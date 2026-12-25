"""Check a wishes_data module: python3 validate_wishes.py w_march [w_other ...]  (exit 1 on problems)."""
import datetime, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MOTIFS = {'kite', 'flag', 'lotus', 'flower', 'holi', 'star', 'diya', 'moon', 'heart', 'sun', 'book', 'confetti', 'rakhi'}
DEV, BEN = re.compile('[\u0900-\u097f]'), re.compile('[\u0980-\u09ff]')
LOCAL_DIGITS = re.compile('[\u0966-\u096f\u09e6-\u09ef]')
EXISTING = {'makar-sankranti', 'republic-day', 'saraswati-puja', 'womens-day', 'holi'}


def texts(o, lang):
    out = [o['name'][i] for i in [['en', 'hi', 'bn'].index(lang)]]
    for h, ws in o['sections'][lang]: out += [h] + ws
    out.append(o['money'][lang])
    for q, a in o['faqs'][lang]: out += [q, a]
    return out


def check(mod):
    errs = []
    M = importlib.import_module('wishes_data.' + mod); O = getattr(M, 'O', None) or getattr(M, 'E')
    for k, o in O.items():
        e = lambda m: errs.append(f'{mod}:{k}: {m}')
        for f in (['slug', 'motif'] + ([] if o.get('evergreen') else ['iso']) + ['palettes', 'name', 'card', 'h1', 'date', 'sections', 'money', 'faqs']):
            if f not in o: e(f'missing {f}')
        if errs: continue
        if mod != 'w_march' and k in EXISTING: e('key already used')
        if not re.fullmatch(r'[a-z0-9-]+-wishes', o['slug']): e('slug must be lowercase and end in -wishes')
        if o['motif'] not in MOTIFS: e(f'motif {o["motif"]} not in {sorted(MOTIFS)}')
        if not o.get('evergreen'):
            try: datetime.date.fromisoformat(o['iso'])
            except Exception: e('iso not YYYY-MM-DD')
        elif 'iso' in o: e('evergreen pages have no iso')
        if len(o['palettes']) != 3 or any(len(p) != 4 or not all(re.fullmatch(r'#[0-9a-fA-F]{6}', c) for c in p) for p in o['palettes']): e('palettes must be 3 x 4 hex colours')
        for t in ('name', 'card', 'h1', 'date'):
            if len(o[t]) != 3: e(f'{t} needs (en, hi, bn)')
        for lang in ('en', 'hi', 'bn'):
            secs = o['sections'][lang]
            n = sum(len(ws) for h, ws in secs)
            if len(secs) < 5: e(f'{lang}: needs at least 5 sections, has {len(secs)}')
            if n < 15: e(f'{lang}: needs at least 15 wishes, has {n}')
            for w in secs[0][1] + secs[-1][1]:
                if len(w) > 170: e(f'{lang}: card wish too long ({len(w)} chars): {w[:40]}')
            allw = [w for h, ws in secs for w in ws]
            if len(set(allw)) != len(allw): e(f'{lang}: duplicate wishes')
            if not 3 <= len(o['faqs'][lang]) <= 6: e(f'{lang}: needs 3 to 6 FAQs')
            blob = ' '.join(texts(o, lang)) + ' ' + o['card'][['en', 'hi', 'bn'].index(lang)] + ' ' + o['h1'][['en', 'hi', 'bn'].index(lang)]
            if LOCAL_DIGITS.search(blob): e(f'{lang}: use Western digits only')
            if lang == 'bn' and DEV.search(blob.replace('\u0964', '').replace('\u0965', '')): e('bn: contains Devanagari')
            if lang == 'hi' and BEN.search(blob): e('hi: contains Bengali script')
            if lang == 'en' and (DEV.search(blob.replace('\u0964', '')) or BEN.search(blob)): e('en: contains Indic script')
            if lang == 'hi' and 'शुभकामनाएँ' in blob: e('hi: write शुभकामनाएं (anusvara), not शुभकामनाएँ')
            for href in re.findall(r'href="([^"]+)"', o['money'][lang]):
                if href.startswith('http'): e(f'{lang}: external link {href}'); continue
                if lang != 'en' and not href.startswith('/'): e(f'{lang}: relative link {href} resolves under /{lang}/; start it with /')
                p = href.lstrip('/')
                if p in ('', 'hi/', 'bn/'): continue
                if not os.path.exists(os.path.join(REPO, p + '.html')): e(f'{lang}: broken link {href}')
                if lang != 'en' and not href.startswith(f'/{lang}/') and '(ইংরেজিতে)' not in o['money'][lang] and '(अंग्रेज़ी में)' not in o['money'][lang]:
                    e(f'{lang}: link {href} should be /{lang}/... (or mark an English-only page)')
            if not re.search(r'<h2>', o['money'][lang]): e(f'{lang}: money section needs an <h2>')
    return errs


if __name__ == '__main__':
    allerr = []
    for m in sys.argv[1:]: allerr += check(m)
    print('\n'.join(allerr) if allerr else 'OK')
    sys.exit(1 if allerr else 0)
