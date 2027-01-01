#!/usr/bin/env python3
"""Check every scheme file in schemes_data/ before any scheme page is built. Pipeline step (build_taxseason.sh runs it
before p_schemes.py; set -e stops the build on a failure).

    python3 tools/page-generator/schemes_validate.py          # exit 1 and list the problems, if any

Fails when a scheme
  - lacks sources, official_url or last_checked, or has an empty required field in English, Hindi or Bengali;
  - has Hindi or Bengali text that is not in Hindi or Bengali (a copy of the English);
  - uses Devanagari (०-९) or Bengali (০-৯) digits anywhere (the site writes 0-9 in every language);
  - has any http:// (non-https) link, or an official_url / apply_url / source that is not on the official allowlist below;
  - has an unknown category, audience, occupation, gender, residence or state, a bad date, or a slug that is not its
    file name, or a related calculator that does not exist;
  - is in the wrong folder: central/ holds level "central" with state null; states/<key>/ holds level "state" with
    state == <key> (a key of schemes_common.STATES), and finder.states may only be ["all"] or [<key>];
  - would overwrite a page that is not its own: a scheme guide (<slug>-scheme-guide.html) or a state hub
    (<state-key>-government-schemes.html) whose file exists without the generator's marker.
Warns (does not fail) when last_checked is more than 180 days old, when the languages have different numbers of FAQs,
or when a related calculator is missing in one language.

Official allowlist (hosts; a host matches itself and its sub-domains):
  - any *.gov.in or *.nic.in site (ministries, myscheme.gov.in, india.gov.in, indiapost.gov.in, pib.gov.in, state portals);
  - OFFICIAL_HOSTS: regulators and official bodies that are not on gov.in (PFRDA, RBI, the NPS/APY central record-keeping
    agency, LIC, NABARD, SIDBI and its MUDRA / Stand-Up India portals);
  - BANK_HOSTS: public-sector banks, allowed only for a scheme whose JSON says "run_by": "bank" (a bank-run scheme);
  - STATE_OFFICIAL_HOSTS: a state or UT government's own portals that are not on gov.in / nic.in (for example a state
    scheme site on its own domain). Keyed by state key, and allowed only for that state's schemes. Empty for now.
Add a host here only after checking that it is the scheme's own official site, with a comment saying why.
"""
import datetime, os, re, sys
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schemes_common as C  # noqa: E402

OFFICIAL_SUFFIXES = ('gov.in', 'nic.in')
OFFICIAL_HOSTS = {
    'pfrda.org.in',          # Pension Fund Regulatory and Development Authority: NPS and Atal Pension Yojana
    'npscra.nsdl.co.in',     # NPS / APY central record-keeping agency (PRAN, statements)
    'rbi.org.in',            # Reserve Bank of India
    'licindia.in',           # Life Insurance Corporation of India (insurer for several government schemes)
    'nabard.org',            # National Bank for Agriculture and Rural Development
    'sidbi.in',              # Small Industries Development Bank of India
    'mudra.org.in',          # MUDRA (SIDBI subsidiary): PM Mudra Yojana
    'standupmitra.in',       # SIDBI's Stand-Up India portal
}
BANK_HOSTS = {  # public-sector banks, for bank-run schemes only ("run_by": "bank")
    'sbi.co.in', 'onlinesbi.sbi', 'pnbindia.in', 'bankofbaroda.in', 'bankofindia.co.in', 'unionbankofindia.co.in',
    'canarabank.com', 'indianbank.in', 'centralbankofindia.co.in', 'iob.in', 'ucobank.com', 'bankofmaharashtra.in',
    'punjabandsindbank.co.in',
}
# State/UT government portals outside gov.in / nic.in, per state key: {'west-bengal': {'example.org': 'why it is official'}}.
# A host listed here is accepted only for schemes of that state (states/<key>/*.json), never for central schemes or
# other states. Add one only after confirming on the state's gov.in / nic.in site that it links to the portal as its own.
STATE_OFFICIAL_HOSTS = {
    # MSEDCL (Mahavitaran), the Government of Maharashtra's power distribution company; the Energy Department
    # links its pages as the application portal for the solar-pump and farm-power schemes.
    'maharashtra': {'mahadiscom.in'},
    # BSPHCL, the Government of Bihar's power holding company, which runs the free-electricity scheme.
    'bihar': {'bsphcl.co.in'},
}
REQUIRED_TOP = ('slug', 'level', 'category', 'official_url', 'sources', 'last_checked', 'confidence', 'finder')
LOCAL_DIGITS = re.compile('[०-९০-৯]')
DEVANAGARI = re.compile('[\u0900-\u097f]')
BENGALI = re.compile('[\u0980-\u09ff]')
ISO = re.compile(r'^\d{4}-\d{2}-\d{2}$')
TODAY = datetime.date.fromisoformat(os.environ.get('NG_DATE') or datetime.date.today().isoformat())
STALE_DAYS = 180


def host_ok(url, bank_ok=False, state=None):
    u = urlsplit(url)
    h = (u.hostname or '').lower()
    if u.scheme != 'https' or not h:
        return False
    match = lambda d: h == d or h.endswith('.' + d)
    if any(match(s) for s in OFFICIAL_SUFFIXES) or any(match(s) for s in OFFICIAL_HOSTS):
        return True
    if state and any(match(s) for s in STATE_OFFICIAL_HOSTS.get(state, {})):
        return True
    return bank_ok and any(match(s) for s in BANK_HOSTS)


def strings(v, path=''):
    """Every string in a JSON value, with its path."""
    if isinstance(v, str):
        yield path, v
    elif isinstance(v, dict):
        for k, x in v.items():
            yield from strings(x, f'{path}.{k}' if path else k)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from strings(x, f'{path}[{i}]')


def date_ok(s):
    if not isinstance(s, str) or not ISO.match(s):
        return None
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


def check(d, existing):
    err, warn = [], []
    E = err.append
    f = d.get('_file', '?')
    for k in REQUIRED_TOP:
        if d.get(k) in (None, '', [], {}):
            E(f'missing {k}')
    if os.path.basename(f)[:-5] != d.get('slug'):
        E(f'slug {d.get("slug")!r} is not the file name')
    if d.get('slug') and not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', d['slug']):
        E('slug must be lower-case letters, digits and hyphens')
    if d.get('level') not in ('central', 'state'):
        E('level must be "central" or "state"')
    if d.get('level') == 'state' and d.get('state') not in C.STATE_KEYS:
        E(f'state scheme needs a state key from schemes_common.STATES, got {d.get("state")!r}')
    if d.get('level') == 'central' and d.get('state') not in (None, ''):
        E(f'central scheme must have "state": null, got {d.get("state")!r}')
    # the folder decides the level: central/<slug>.json or states/<state-key>/<slug>.json
    parts = os.path.normpath(f).split(os.sep)
    if len(parts) >= 3 and parts[-3] == 'states':
        if d.get('level') != 'state':
            E(f'files in states/{parts[-2]}/ must have "level": "state"')
        if parts[-2] != d.get('state'):
            E(f'folder states/{parts[-2]}/ does not match "state": {d.get("state")!r}')
    elif len(parts) >= 2 and parts[-2] == 'central' and d.get('level') != 'central':
        E('files in central/ must have "level": "central" (state schemes go in states/<state-key>/)')
    if d.get('category') not in C.CATEGORIES:
        E(f'unknown category {d.get("category")!r} (use one of: {", ".join(C.CATEGORIES)})')
    for a in d.get('audience') or ['all']:
        if a not in C.AUDIENCES:
            E(f'unknown audience {a!r}')
    if d.get('confidence') not in C.CONFIDENCE:
        E(f'confidence must be one of {list(C.CONFIDENCE)}')
    # names and text, all three languages
    for lang in C.LANGS:
        if not (C.text(d, 'name', lang) or '').strip():
            E(f'empty name_{lang}')
        for fld in C.TEXT_FIELDS:
            v = C.text(d, fld, lang)
            key = fld if lang == 'en' else f'{fld}_{lang}'
            if fld == 'how_to_apply':
                on, off = C.steps(d, lang)
                if not [x for x in on + off if x.strip()]:
                    E(f'empty {key} (needs online or offline steps)')
                if any(not x.strip() for x in on + off):
                    E(f'empty step in {key}')
            elif fld == 'faqs':
                if not v:
                    E(f'empty {key}')
                for i, qa in enumerate(v or []):
                    if not isinstance(qa, dict) or not (qa.get('q') or '').strip() or not (qa.get('a') or '').strip():
                        E(f'{key}[{i}] needs a non-empty q and a')
            elif fld in C.LIST_FIELDS:
                items = C.as_list(v)
                if not items or any(not isinstance(x, str) or not x.strip() for x in items):
                    E(f'empty {key}' if not items else f'empty item in {key}')
            elif not isinstance(v, str) or not v.strip():
                E(f'empty {key}')
        s = C.text(d, 'summary', lang) or ''
        if s and not 70 <= len(s) <= 165:
            E(f'summary{"" if lang == "en" else "_" + lang} is {len(s)} characters; keep it 70-165 (it is the page description)')
        # Hindi/Bengali fields must actually be in Hindi/Bengali
        if lang != 'en':
            script = DEVANAGARI if lang == 'hi' else BENGALI
            for fld in ('name', 'summary', 'benefits', 'eligibility', 'faqs'):
                blob = ' '.join(x for _, x in strings(C.text(d, fld, lang)))
                if blob and not script.search(blob):
                    E(f'{fld}_{lang} is not written in {"Hindi" if lang == "hi" else "Bengali"}')
    # digits, links
    for path, s in strings({k: v for k, v in d.items() if not k.startswith('_')}):
        if LOCAL_DIGITS.search(s):
            E(f'{path}: use 0-9 digits, not Devanagari/Bengali digits')
        if re.search(r'http://', s, re.I):
            E(f'{path}: http:// link; use the https:// address')
    bank_ok = d.get('run_by') == 'bank'
    st = d.get('state') if d.get('level') == 'state' else None
    if d.get('official_url') and not host_ok(d['official_url'], bank_ok, st):
        E(f'official_url {d["official_url"]} is not https on an official domain (see the allowlist)')
    if d.get('apply_url') and not host_ok(d['apply_url'], bank_ok, st):
        E(f'apply_url {d["apply_url"]} is not https on an official domain (see the allowlist)')
    srcs = d.get('sources') or []
    if not isinstance(srcs, list):
        E('sources must be a list'); srcs = []
    for i, s in enumerate(srcs):
        if not isinstance(s, dict) or not s.get('url') or not s.get('title') or not s.get('accessed'):
            E(f'sources[{i}] needs url, title and accessed'); continue
        if not host_ok(s['url'], bank_ok, st):
            E(f'sources[{i}] {s["url"]} is not https on an official domain')
        if not date_ok(s['accessed']):
            E(f'sources[{i}].accessed must be YYYY-MM-DD')
    lc = date_ok(d.get('last_checked'))
    if d.get('last_checked') and not lc:
        E('last_checked must be YYYY-MM-DD')
    if lc and lc > TODAY:
        E(f'last_checked {lc} is in the future')
    if lc and (TODAY - lc).days > STALE_DAYS:
        warn.append(f'last_checked {lc} is more than {STALE_DAYS} days old: review the scheme')
    # finder tags
    fd = d.get('finder') or {}
    for k in ('age_min', 'age_max'):
        v = fd.get(k)
        if v is not None and (not isinstance(v, int) or not 0 <= v <= 120):
            E(f'finder.{k} must be a whole number of years or null')
    if isinstance(fd.get('age_min'), int) and isinstance(fd.get('age_max'), int) and fd['age_min'] > fd['age_max']:
        E('finder.age_min is above finder.age_max')
    if fd.get('gender', 'any') not in ('any',) + tuple(C.GENDERS):
        E(f'finder.gender must be any/{"/".join(C.GENDERS)}')
    for o in C.as_list(fd.get('occupation') or ['any']):
        if C.norm_occ(o) not in ('any',) + tuple(C.OCCUPATIONS):
            E(f'finder.occupation {o!r} is not one of any/{"/".join(C.OCCUPATIONS)} (or a synonym in schemes_common.OCC_SYNONYMS)')
    for r in C.as_list(fd.get('residence', 'any')):
        if r not in ('any', 'rural', 'urban'):
            E(f'finder.residence {r!r} must be any/rural/urban')
    for s in C.as_list(fd.get('states') or ['all']):
        if s != 'all' and s not in C.STATE_KEYS:
            E(f'finder.states {s!r} is not a state key')
    if st and [s for s in C.as_list(fd.get('states') or ['all']) if s not in ('all', st)]:
        E(f'finder.states of a {st} scheme may only be ["all"] or ["{st}"] (a state scheme matches only its own state)')
    if fd.get('income_max') is not None and not isinstance(fd['income_max'], int):
        E('finder.income_max must be rupees a year (whole number) or null')
    # related pages
    for s in d.get('related_calculators') or []:
        have = [lang for lang in C.LANGS if os.path.exists(os.path.join(C.REPO, C.rel(lang, C.calc(lang, s)) + '.html'))]
        if 'en' not in have:
            E(f'related calculator {s!r} does not exist')
        elif len(have) < 3:
            warn.append(f'related calculator {s!r} exists only in {have}')
    for s in d.get('related_schemes') or []:
        if s not in existing:
            warn.append(f'related scheme {s!r} has no data file yet (not linked)')
    n = {lang: len(C.text(d, 'faqs', lang) or []) for lang in C.LANGS}
    if len(set(n.values())) > 1:
        warn.append(f'different numbers of FAQs per language: {n}')
    # a page slug must never take over an existing non-scheme page
    if d.get('slug'):
        for lang in C.LANGS:
            p = os.path.join(C.REPO, C.rel(lang, C.page_slug(d)) + '.html')
            if os.path.exists(p) and 'data-ng-scheme=' not in open(p, encoding='utf-8').read():
                E(f'{C.rel(lang, C.page_slug(d))}.html exists and is not a scheme page')
    return err, warn


def state_hubs_ok(schemes):
    """A state hub page must never take over a page that is not a state hub (state hubs carry data-ng-state-hub=)."""
    err = []
    for key in C.scheme_states(schemes):
        slug = C.state_hub_slug(key)
        for lang in C.LANGS:
            p = os.path.join(C.REPO, C.rel(lang, slug) + '.html')
            if os.path.exists(p) and 'data-ng-state-hub=' not in open(p, encoding='utf-8').read():
                err.append(f'{C.rel(lang, slug)}.html exists and is not a state hub page')
    slugs = {C.page_slug(d) for d in schemes if d.get('slug')}
    for key in C.STATE_KEYS:
        if C.state_hub_slug(key) in slugs or C.state_hub_slug(key) in (C.HUB, C.FINDER):
            err.append(f'state hub slug {C.state_hub_slug(key)} clashes with another schemes page')
    return err


def main():
    schemes = C.load_all()
    if not schemes:
        sys.exit('schemes_validate: no scheme files in schemes_data/')
    existing = {d.get('slug') for d in schemes}
    bad = 0
    for e in state_hubs_ok(schemes):
        print(f'  x {e}')
        bad += 1
    seen = set()
    for d in schemes:
        err, warn = check(d, existing)
        if d.get('slug') in seen:
            err.append('duplicate slug')
        seen.add(d.get('slug'))
        for w in warn:
            print(f'  ! {d["_file"]}: {w}')
        for e in err:
            print(f'  x {d["_file"]}: {e}')
        bad += bool(err)
    states = C.scheme_states(schemes)
    print(f'schemes_validate: {len(schemes)} scheme(s)' + (f' ({len(states)} state(s) with state schemes)' if states else '')
          + ', ' + (f'{bad} with problems' if bad else 'all valid'))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
