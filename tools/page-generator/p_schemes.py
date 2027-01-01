"""Government schemes section, in English, Hindi and Bengali: one guide page per scheme, the hub and the scheme finder.

    cd tools/page-generator && python3 schemes_validate.py && NG_DATE=2027-01-01 python3 p_schemes.py

Reads every schemes_data/**/<slug>.json (format: schemes_data/README.md) and writes
  /<slug>-scheme-guide, /hi/<slug>-scheme-guide, /bn/<slug>-scheme-guide   one guide per scheme
  /government-schemes (+ hi, bn)                                              hub: search + category / audience (/ level) filters
  /<state-key>-government-schemes (+ hi, bn)                                 one hub per state with a state scheme
  /scheme-finder (+ hi, bn)                                                   on-device finder, nothing stored or sent
as bare pages through base.page(); build_taxseason.sh then runs the theme/menu pipeline over them, schemes_wire.py adds
the menus, home cards, calculator links, sitemaps and llms.txt entries, and og_images.py draws the share images.
Text comes only from the JSON files (the facts) and the fixed wording below (labels, the safety note, FAQs about the
site itself). Nothing about a scheme is written here.
"""
import html, json, os, re, sys
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import page, esc, ld, REPO  # noqa: E402
import schemes_common as C  # noqa: E402
import desc_overrides  # noqa: E402

PUBLISHED = '2027-01-01T10:00:00+05:30'
SITE = C.SITE


def L(lang, en, hi, bn):
    return {'en': en, 'hi': hi, 'bn': bn}[lang]


T = {
    'en': dict(what='What you get', who='Who can apply', whonot='Who cannot apply', how='How to apply',
               online='Online', offline='At a branch or office', only_official='Use only the official website:',
               apply_btn='Apply on the official portal', docs='Documents you need', status='Check your status',
               help='Helpline and where to ask', related='Related calculators and schemes', sources='Sources and last checked',
               official='Official website', checked='Last checked', source='Source', sources_pl='Sources', run_by='Run by',
               central='Central scheme: all states and union territories', crumb_hub='Government schemes',
               fraud_h='Stay safe from fraud',
               fraud='Apply only on the official portal or at the official office or branch. No agent or fee is needed to apply. '
                     'Never share your OTP, PIN or password with anyone.',
               stale='This page was last checked more than 180 days ago and the rules may have changed. Confirm on the official website before you apply.',
               finder_cta='Not sure which schemes fit you?', finder_link='Try the scheme finder',
               hub_link='All government schemes', guide='Read the guide', accessed='checked',
               gov_of='Government of {s}', state_hub='{s} government schemes'),
    'hi': dict(what='क्या मिलता है', who='कौन आवेदन कर सकता है', whonot='कौन आवेदन नहीं कर सकता', how='आवेदन कैसे करें',
               online='ऑनलाइन', offline='शाखा या दफ़्तर में', only_official='सिर्फ़ आधिकारिक वेबसाइट का इस्तेमाल करें:',
               apply_btn='आधिकारिक पोर्टल पर आवेदन करें', docs='ज़रूरी दस्तावेज़', status='स्टेटस कैसे देखें',
               help='हेल्पलाइन और कहाँ पूछें', related='इनसे जुड़े कैलकुलेटर और योजनाएँ', sources='स्रोत और आख़िरी जाँच',
               official='आधिकारिक वेबसाइट', checked='आख़िरी बार जाँचा गया', source='स्रोत', sources_pl='स्रोत', run_by='योजना',
               central='केंद्र सरकार की योजना: सभी राज्यों और केंद्र शासित प्रदेशों में', crumb_hub='सरकारी योजनाएँ',
               fraud_h='धोखाधड़ी से बचें',
               fraud='आवेदन सिर्फ़ आधिकारिक पोर्टल पर या सरकारी दफ़्तर/बैंक शाखा में करें। आवेदन के लिए किसी एजेंट या फ़ीस की ज़रूरत नहीं है। '
                     'अपना OTP, PIN या पासवर्ड कभी किसी को न बताएँ।',
               stale='यह पेज 180 दिन से ज़्यादा पहले जाँचा गया था, नियम बदल चुके हो सकते हैं। आवेदन से पहले आधिकारिक वेबसाइट पर पक्का कर लें।',
               finder_cta='पता नहीं कौन-सी योजना आपके काम की है?', finder_link='योजना खोजक आज़माएँ',
               hub_link='सभी सरकारी योजनाएँ', guide='पूरी जानकारी पढ़ें', accessed='जाँचा',
               gov_of='{s} सरकार', state_hub='{s} सरकार की योजनाएँ'),
    'bn': dict(what='কী পাবেন', who='কারা আবেদন করতে পারেন', whonot='কারা আবেদন করতে পারেন না', how='কীভাবে আবেদন করবেন',
               online='অনলাইনে', offline='শাখা বা অফিসে', only_official='শুধু সরকারি ওয়েবসাইট ব্যবহার করুন:',
               apply_btn='সরকারি পোর্টালে আবেদন করুন', docs='যে নথি লাগবে', status='স্ট্যাটাস কীভাবে দেখবেন',
               help='হেল্পলাইন আর কোথায় জিজ্ঞেস করবেন', related='সম্পর্কিত ক্যালকুলেটর ও প্রকল্প', sources='সূত্র ও শেষ যাচাই',
               official='সরকারি ওয়েবসাইট', checked='শেষ যাচাই', source='সূত্র', sources_pl='সূত্র', run_by='প্রকল্প',
               central='কেন্দ্রীয় প্রকল্প: সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে', crumb_hub='সরকারি প্রকল্প',
               fraud_h='প্রতারণা থেকে সাবধান',
               fraud='আবেদন করুন শুধু সরকারি পোর্টালে বা সরকারি অফিস/ব্যাংক শাখায়। আবেদনের জন্য কোনো এজেন্ট বা ফি লাগে না। '
                     'নিজের OTP, PIN বা পাসওয়ার্ড কখনো কাউকে বলবেন না।',
               stale='এই পাতা 180 দিনেরও আগে যাচাই করা, নিয়ম বদলে থাকতে পারে। আবেদনের আগে সরকারি ওয়েবসাইটে মিলিয়ে নিন।',
               finder_cta='কোন প্রকল্প আপনার কাজে লাগবে বুঝতে পারছেন না?', finder_link='প্রকল্প খোঁজার টুল ব্যবহার করুন',
               hub_link='সব সরকারি প্রকল্প', guide='পুরো তথ্য পড়ুন', accessed='যাচাই',
               gov_of='{s} সরকার', state_hub='{s} সরকারের প্রকল্প'),
}

STYLE = '''    <style>
        .ng-sch-meta { display: flex; flex-wrap: wrap; gap: .4rem; margin: 0 0 1rem; padding: 0; list-style: none; }
        .ng-sch-meta li { background: var(--ng-surface-2); border-radius: 999px; padding: .2rem .75rem; font-size: .85rem; }
        .ng-sch-safe { border-left: 4px solid var(--ng-saffron); }
        .ng-sch-chips { display: flex; flex-wrap: wrap; gap: .5rem; margin: .5rem 0 1rem; }
        .ng-sch-chips .ng-chip[aria-pressed="true"] { background: var(--ng-primary); color: var(--ng-on-primary) !important; }
        .ng-sch-why { list-style: none; padding-left: 0; margin: .5rem 0; }
        .ng-sch-why li { padding-left: 1.5rem; position: relative; margin: .15rem 0; }
        .ng-sch-why li::before { position: absolute; left: 0; font-weight: 700; }
        .ng-sch-why .ok::before { content: "✓"; color: var(--ng-green); }
        .ng-sch-why .chk::before { content: "!"; color: var(--ng-saffron); left: .3rem; }
        .ng-sch-card h2, .ng-sch-card h3 { margin-top: 0; }
    </style>
'''

FRAUD_ICON = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true" class="me-1 align-text-bottom"><path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/>'
              '<path d="M12 8v5"/><path d="M12 16h.01"/></svg>')


def tx(s):
    """Escape text for an HTML text node (quotes stay as they are, so FAQ JSON-LD matches the visible answer)."""
    return html.escape(s, quote=False)


def host(url):
    h = urlsplit(url).hostname or url
    return h[4:] if h.startswith('www.') else h


def ext_link(url, text):
    return f'<a href="{esc(url)}" rel="noopener" target="_blank">{esc(text)}</a>'


def page_name(lang, slug):
    """A calculator's or hub's name in one language: its menu label, else its h1 up to the first dash/colon."""
    p = os.path.join(REPO, C.rel(lang, slug) + '.html')
    if not os.path.exists(p):
        return None
    home = open(os.path.join(REPO, 'index.html' if lang == 'en' else f'{lang}/index.html'), encoding='utf-8').read()
    m = re.search(r'class="dropdown-item"\s+href="' + re.escape(slug) + r'">([^<]+)</a>', home)
    if m:
        return re.sub(r'\s+', ' ', html.unescape(m.group(1))).strip()
    h = open(p, encoding='utf-8').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))).strip() if m else slug
    return re.split(r' [–—:-] |: ', t)[0]


def ul(items, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<ul{c}>\n' + ''.join(f'                        <li>{tx(x)}</li>\n' for x in items) + '                    </ul>'


def ol(items):
    return '<ol>\n' + ''.join(f'                        <li>{tx(x)}</li>\n' for x in items) + '                    </ol>'


def sources_line(d, lang):
    t = T[lang]
    srcs = d['sources']
    names = ', '.join(ext_link(s['url'], host(s['url'])) for s in srcs)
    return f'{t["checked"]} {C.date_text(d["last_checked"], lang)} · {t["source"] if len(srcs) == 1 else t["sources_pl"]}: {names}'


def fraud_box(lang):
    t = T[lang]
    return (f'<div class="alert alert-light ng-sch-safe my-3" role="note"><strong>{FRAUD_ICON}{t["fraud_h"]}.</strong> '
            f'{t["fraud"]}</div>')


def stale_script(iso):
    return ("(function(){var d=new Date('" + iso + "T00:00:00+05:30');var e=document.getElementById('ng-sch-stale');"
            "if(e&&Date.now()-d.getTime()>180*864e5)e.hidden=false;})();")


def fix_head(out, lang, slug, service=None, crumbs=None, collection=None):
    """Swap base.page()'s WebApplication block (and its 2-step breadcrumb) for what the page really is."""
    def sub_block(s, typ, new):
        s2, k = re.subn(r'    <script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "' + typ
                        + r'".*?\n    </script>\n', lambda m: new, s, count=1, flags=re.S)
        assert k == 1, (slug, typ)
        return s2
    if service is not None:
        out = sub_block(out, 'WebApplication', ld(service))
    if collection is not None:
        out = sub_block(out, 'WebApplication', ld(collection))
    if crumbs is not None:
        out = sub_block(out, 'BreadcrumbList', ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}))
    return out


def hub_crumb(out, lang, state=None):
    """Visible breadcrumb: Home › Government schemes › [state hub ›] this page."""
    li = f'<li class="breadcrumb-item"><a href="{C.href(lang, C.HUB)}">{T[lang]["crumb_hub"]}</a></li>\n'
    if state:
        li += (f'                                <li class="breadcrumb-item"><a href="{C.href(lang, C.state_hub_slug(state))}">'
               f'{esc(C.state_name(state, lang))}</a></li>\n')
    li += '                                <li class="breadcrumb-item active" aria-current="page">'
    out, k = re.subn(r'<li class="breadcrumb-item active" aria-current="page">', lambda m: li, out, count=1)
    assert k == 1
    return out


def level_label(lang, d):
    """'Central scheme: all states…' or 'Government of <State>' (the plan's neutral wording)."""
    if d['level'] == 'central':
        return T[lang]['central']
    return T[lang]['gov_of'].format(s=C.state_name(d['state'], lang))


def finder_href(lang, state=None):
    return C.href(lang, C.FINDER) + (f'?state={state}' if state else '')


def write(lang, slug, out):
    with open(os.path.join(REPO, C.rel(lang, slug) + '.html'), 'w', encoding='utf-8') as f:
        f.write(out)


# ---------------------------------------------------------------- one scheme
def scheme_page(d, lang, by_slug):
    t = T[lang]
    name = C.text(d, 'name', lang)
    slug = C.page_slug(d)
    url = SITE + C.rel(lang, slug)
    cat = C.CATEGORIES[d['category']][C.li(lang)]
    level = level_label(lang, d)
    st = d['state'] if d['level'] == 'state' else None
    on, off = C.steps(d, lang)
    how = ''
    if on:
        how += f'                    <h3>{t["online"]}</h3>\n                    {ol(on)}\n'
    if off:
        how += f'                    <h3>{t["offline"]}</h3>\n                    {ol(off)}\n'
    how += f'                    <p>{t["only_official"]} {ext_link(d["official_url"], host(d["official_url"]))}'
    if d.get('apply_url'):
        how += f' · {ext_link(d["apply_url"], host(d["apply_url"]))}'
    how += '</p>\n'
    if d.get('apply_url'):
        how += (f'                    <p><a class="btn btn-primary rounded-pill px-4" href="{esc(d["apply_url"])}" rel="noopener" '
                f'target="_blank">{t["apply_btn"]} ↗</a></p>\n')
    rel_links = []
    for s in d.get('related_calculators') or []:
        s = C.calc(lang, s)
        n = page_name(lang, s)
        if n:
            rel_links.append(f'<a href="{C.href(lang, s)}">{esc(n)}</a>')
    for s in d.get('related_schemes') or []:
        if s in by_slug:
            rel_links.append(f'<a href="{C.href(lang, C.page_slug(by_slug[s]))}">{esc(C.text(by_slug[s], "name", lang))}</a>')
    if st:
        rel_links.append(f'<a href="{C.href(lang, C.state_hub_slug(st))}">{esc(t["state_hub"].format(s=C.state_name(st, lang)))}</a>')
    rel_links.append(f'<a href="{C.href(lang, C.HUB)}">{t["hub_link"]}</a>')
    src_items = ''.join(f'                        <li>{ext_link(s["url"], s["title"])} ({esc(host(s["url"]))}) · {t["accessed"]} '
                        f'{C.date_text(s["accessed"], lang)}</li>\n' for s in d['sources'])
    conf = C.CONFIDENCE[d['confidence']][C.li(lang)]
    content = f'''                    <h2 id="what-you-get">{t["what"]}</h2>
                    {ul(C.as_list(C.text(d, "benefits", lang)))}
                    <h2 id="who-can-apply">{t["who"]}</h2>
                    {ul(C.as_list(C.text(d, "eligibility", lang)))}
                    <h2 id="who-cannot-apply">{t["whonot"]}</h2>
                    {ul(C.as_list(C.text(d, "exclusions", lang)))}
                    <h2 id="how-to-apply">{t["how"]}</h2>
{how}                    {fraud_box(lang)}
                    <h2 id="documents">{t["docs"]}</h2>
                    {ul(C.as_list(C.text(d, "documents", lang)))}
                    <h2 id="status">{t["status"]}</h2>
                    {ul(C.as_list(C.text(d, "status_check", lang)))}
                    <h2 id="helpline">{t["help"]}</h2>
                    {ul(C.as_list(C.text(d, "helpline", lang)))}
                    <h2 id="related">{t["related"]}</h2>
                    <p>{" · ".join(rel_links)}</p>
                    <p>{t["finder_cta"]} <a href="{esc(finder_href(lang, st))}">{t["finder_link"]} →</a></p>
                    <h2 id="sources">{t["sources"]}</h2>
                    <ul>
{src_items}                    </ul>
                    <p class="small">{t["checked"]}: <time datetime="{d["last_checked"]}">{C.date_text(d["last_checked"], lang)}</time> · {esc(conf)}.</p>
'''
    app = f'''                        <div data-ng-scheme="{d["slug"]}">
                        <p class="lead fs-6 mb-3">{esc(C.text(d, "summary", lang))}</p>
                        <ul class="ng-sch-meta">
                            <li>{esc(cat)}</li>
                            <li>{esc(level)}</li>
                            <li>{t["run_by"]}: {esc(C.text(d, "ministry", lang))}</li>
                        </ul>
                        <p class="mb-3"><a class="btn btn-primary rounded-pill px-4" href="{esc(d["official_url"])}" rel="noopener" target="_blank">{t["official"]}: {esc(host(d["official_url"]))} ↗</a></p>
                        {fraud_box(lang)}
                        <p class="small text-body-secondary mb-1">{sources_line(d, lang)}</p>
                        <p class="small alert alert-warning py-2 px-3" id="ng-sch-stale" hidden>{t["stale"]}</p>
                        </div>'''
    faqs = [(q['q'], tx(q['a'])) for q in C.text(d, 'faqs', lang)]
    p = dict(lang=lang, alternates=list(C.LANGS), published=PUBLISHED, slug=slug,
             image=f'{SITE}res/og/{lang}/{slug}.jpg',
             title=L(lang, f'{name}: Benefits, Eligibility & How to Apply | Nivesguru',
                     f'{name}: लाभ, पात्रता और आवेदन का तरीक़ा | Nivesguru',
                     f'{name}: সুবিধা, যোগ্যতা ও আবেদনের উপায় | Nivesguru'),
             description=C.text(d, 'summary', lang), app_name=name,
             h1=L(lang, f'{name}: benefits, eligibility and how to apply', f'{name}: लाभ, पात्रता और आवेदन', f'{name}: সুবিধা, যোগ্যতা ও আবেদন'),
             crumb=name, tagline=f'{esc(cat)} · {esc(level)}',
             basis=f'{t["checked"]} {C.date_text(d["last_checked"], lang)}',
             form='', result='', script=stale_script(d['last_checked']), scripts=['/calc-core.js'],
             app_html=app, content=content, faqs=faqs, extra_head=STYLE)
    out = page(p)
    service = {"@context": "https://schema.org", "@type": "GovernmentService", "name": name,
               "description": C.text(d, 'summary', lang), "url": d['official_url'], "serviceType": cat,
               "provider": {"@type": "GovernmentOrganization", "name": L(lang, 'Government of India', 'भारत सरकार', 'ভারত সরকার')
                            if d['level'] == 'central' else level},
               "areaServed": {"@type": "Country", "name": "India"} if d['level'] == 'central' else {"@type": "State", "name": C.state_name(st, lang)},
               "availableChannel": {"@type": "ServiceChannel", "serviceUrl": d.get('apply_url') or d['official_url']},
               "mainEntityOfPage": url, "inLanguage": {'en': 'en-IN', 'hi': 'hi-IN', 'bn': 'bn-IN'}[lang]}
    crumbs = [(L(lang, 'Home', 'होम', 'হোম'), SITE + ('' if lang == 'en' else lang + '/')), (T[lang]['crumb_hub'], SITE + C.rel(lang, C.HUB))]
    if st:
        crumbs.append((C.state_name(st, lang), SITE + C.rel(lang, C.state_hub_slug(st))))
    out = fix_head(out, lang, slug, service=service, crumbs=crumbs + [(name, url)])
    write(lang, slug, hub_crumb(out, lang, st))


# ---------------------------------------------------------------- index used by the hub and the finder
def index(schemes, lang):
    out = []
    for d in schemes:
        fd = d.get('finder') or {}
        occ = sorted({C.norm_occ(o) for o in C.as_list(fd.get('occupation') or ['any'])})
        out.append({
            's': C.page_slug(d), 'n': C.text(d, 'name', lang), 'en': d['name_en'], 'd': C.text(d, 'summary', lang),
            'c': d['category'], 'a': d.get('audience') or ['all'], 'l': d['level'], 'st': d.get('state') or '',
            'amin': fd.get('age_min') or 0, 'amax': fd.get('age_max'), 'g': fd.get('gender', 'any'),
            'o': ['any'] if 'any' in occ else occ, 'r': C.residence(d), 'sts': C.as_list(fd.get('states') or ['all']),
            'inc': fd.get('income_max'), 'x': C.text(d, 'finder_note', lang) or '',
            'cl': 1 if d.get('status') == 'closed' else 0, 'u': d.get('apply_url') or d['official_url'], 'h': host(d.get('apply_url') or d['official_url'])})
    return out


def json_script(id_, obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    return f'<script type="application/json" id="{id_}">{s}</script>'


def card(lang, e, level_label):
    cat = C.CATEGORIES[e['c']][C.li(lang)]
    return (f'''                        <div class="col-12 col-md-6 col-lg-4" data-s="{e["s"]}"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="{C.href(lang, e["s"])}">
                            <div class="card-body"><h2 class="h6 mb-1">{esc(e["n"])}</h2><p class="small text-body-secondary mb-2">{esc(e["d"])}</p>'''
            f'<p class="small mb-0"><span class="badge text-bg-light">{esc(cat)}</span> <span class="badge text-bg-light">{esc(level_label)}</span></p></div></a></div>')


HUB_TXT = {
    'en': dict(h1='Government schemes for Indian families',
               intro='What each Government of India scheme gives, who can apply, how to apply through the official route only, and the documents you need. '
                     'Every page shows when it was last checked and its official source.',
               search='Search schemes', ph='Search, e.g. pension, insurance, daughter', cat='Category', aud='Who it is for', all='All',
               count='{n} of {t} schemes shown', none='No scheme matches. Clear the search or pick another filter.',
               central='Central',
               state_h='State government schemes are coming',
               state='Schemes of each state and union territory will be added state by state, starting with the largest states. '
                     'The central schemes listed here apply in every state and UT.',
               finder='Answer a few optional questions to see which schemes to look at. Nothing you select is stored or sent.',
               finder_btn='Open the scheme finder',
               intro_s='What each government scheme gives, from the Government of India and the state governments, who can apply, how to apply '
                       'through the official route only, and the documents you need. Every page shows when it was last checked and its official source.',
               lvl='Central or state', by_state_h='Schemes by state',
               by_state='Pick your state to see its own schemes together with the central schemes you can use there. More states are being added.',
               faq_s=('Which states are covered?',
                      'State government schemes are listed for {list}. More states are being added; the central schemes here apply in every state and union territory.')),
    'hi': dict(h1='भारतीय परिवारों के लिए सरकारी योजनाएँ',
               intro='भारत सरकार की हर योजना में क्या मिलता है, कौन आवेदन कर सकता है, सिर्फ़ आधिकारिक रास्ते से आवेदन कैसे करें और कौन-से दस्तावेज़ लगते हैं। '
                     'हर पेज पर लिखा है कि जानकारी आख़िरी बार कब जाँची गई और उसका आधिकारिक स्रोत क्या है।',
               search='योजना खोजें', ph='खोजें, जैसे पेंशन, बीमा, बेटी', cat='श्रेणी', aud='किसके लिए', all='सभी',
               count='{t} में से {n} योजनाएँ', none='कोई योजना नहीं मिली। खोज साफ़ करें या दूसरा फ़िल्टर चुनें।',
               central='केंद्र',
               state_h='राज्य सरकारों की योजनाएँ जल्द आ रही हैं',
               state='हर राज्य और केंद्र शासित प्रदेश की योजनाएँ एक-एक करके जोड़ी जाएँगी, शुरुआत बड़े राज्यों से। '
                     'यहाँ दी गई केंद्र सरकार की योजनाएँ हर राज्य और केंद्र शासित प्रदेश में लागू हैं।',
               finder='कुछ सवालों के जवाब दें (सब वैकल्पिक) और देखें कि कौन-सी योजनाएँ आपके काम की हो सकती हैं। आप जो चुनते हैं वह न सेव होता है, न कहीं भेजा जाता है।',
               finder_btn='योजना खोजक खोलें',
               intro_s='भारत सरकार और राज्य सरकारों की हर योजना में क्या मिलता है, कौन आवेदन कर सकता है, सिर्फ़ आधिकारिक रास्ते से आवेदन कैसे करें और कौन-से दस्तावेज़ लगते हैं। '
                       'हर पेज पर लिखा है कि जानकारी आख़िरी बार कब जाँची गई और उसका आधिकारिक स्रोत क्या है।',
               lvl='केंद्र या राज्य', by_state_h='राज्यों की योजनाएँ',
               by_state='अपना राज्य चुनें और उसकी अपनी योजनाएँ, साथ में वहाँ मिलने वाली केंद्र की योजनाएँ देखें। और राज्य जोड़े जा रहे हैं।',
               faq_s=('किन राज्यों की योजनाएँ हैं?',
                      'अभी इन राज्यों की योजनाएँ दी गई हैं: {list}। और राज्य जोड़े जा रहे हैं; यहाँ दी गई केंद्र की योजनाएँ हर राज्य और केंद्र शासित प्रदेश में लागू हैं।')),
    'bn': dict(h1='ভারতের পরিবারগুলোর জন্য সরকারি প্রকল্প',
               intro='ভারত সরকারের প্রতিটা প্রকল্পে কী মেলে, কারা আবেদন করতে পারেন, শুধু সরকারি পথে কীভাবে আবেদন করবেন আর কোন নথি লাগে। '
                     'প্রতিটা পাতায় লেখা আছে তথ্য শেষ কবে যাচাই হয়েছে আর তার সরকারি সূত্র কী।',
               search='প্রকল্প খুঁজুন', ph='খুঁজুন, যেমন পেনশন, বিমা, মেয়ে', cat='বিভাগ', aud='কাদের জন্য', all='সব',
               count='{t}টির মধ্যে {n}টি প্রকল্প', none='কোনো প্রকল্প মেলেনি। খোঁজা মুছে দিন বা অন্য ফিল্টার বাছুন।',
               central='কেন্দ্রীয়',
               state_h='রাজ্য সরকারের প্রকল্প শিগগিরই আসছে',
               state='প্রতিটা রাজ্য ও কেন্দ্রশাসিত অঞ্চলের প্রকল্প একে একে যোগ হবে, শুরু বড় রাজ্যগুলো দিয়ে। '
                     'এখানে দেওয়া কেন্দ্রীয় প্রকল্পগুলো সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে চালু।',
               finder='কয়েকটা প্রশ্নের উত্তর দিন (সবই ঐচ্ছিক) আর দেখুন কোন প্রকল্পগুলো আপনার কাজে লাগতে পারে। আপনি যা বাছেন তা সেভ হয় না, কোথাও পাঠানোও হয় না।',
               finder_btn='প্রকল্প খোঁজার টুল খুলুন',
               intro_s='ভারত সরকার আর রাজ্য সরকারগুলোর প্রতিটা প্রকল্পে কী মেলে, কারা আবেদন করতে পারেন, শুধু সরকারি পথে কীভাবে আবেদন করবেন আর কোন নথি লাগে। '
                       'প্রতিটা পাতায় লেখা আছে তথ্য শেষ কবে যাচাই হয়েছে আর তার সরকারি সূত্র কী।',
               lvl='কেন্দ্র না রাজ্য', by_state_h='রাজ্যের প্রকল্প',
               by_state='আপনার রাজ্য বাছুন আর দেখুন তার নিজস্ব প্রকল্প, সঙ্গে সেখানে পাওয়া যায় এমন কেন্দ্রীয় প্রকল্প। আরও রাজ্য যোগ হচ্ছে।',
               faq_s=('কোন কোন রাজ্যের প্রকল্প আছে?',
                      'এখন এই রাজ্যগুলোর প্রকল্প দেওয়া আছে: {list}। আরও রাজ্য যোগ হচ্ছে; এখানকার কেন্দ্রীয় প্রকল্পগুলো সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে চালু।')),
}

HUB_JS = r'''(function () {
    var idx = JSON.parse(document.getElementById('ng-sch-index').textContent);
    var txt = JSON.parse(document.getElementById('ng-sch-txt').textContent);
    var q = document.getElementById('schQ'), out = document.getElementById('schCount'), none = document.getElementById('schNone');
    var state = { c: '', a: '', l: '' };
    function norm(s) { return (s || '').toLowerCase().normalize('NFC'); }
    function run() {
        var words = norm(q.value).split(/\s+/).filter(Boolean), shown = 0;
        idx.forEach(function (e) {
            var hay = norm([e.n, e.en, e.d, txt.cat[e.c] || '', e.c].concat(e.a.map(function (a) { return txt.aud[a] || a; })).join(' '));
            var ok = (!state.c || e.c === state.c) && (!state.a || e.a.indexOf(state.a) >= 0 || e.a.indexOf('all') >= 0)
                && (!state.l || e.l === state.l)
                && words.every(function (w) { return hay.indexOf(w) >= 0; });
            var el = document.querySelector('[data-s="' + e.s + '"]');
            if (el) el.hidden = !ok;
            if (ok) shown++;
        });
        out.textContent = txt.count.replace('{n}', shown).replace('{t}', idx.length);
        none.hidden = shown > 0;
    }
    document.querySelectorAll('[data-f]').forEach(function (b) {
        b.addEventListener('click', function () {
            var k = b.getAttribute('data-f');
            state[k] = b.getAttribute('data-v');
            document.querySelectorAll('[data-f="' + k + '"]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
            run();
        });
    });
    q.addEventListener('input', run);
    run();
})();'''


LEVELS = {'central': ('Central government', 'केंद्र सरकार', 'কেন্দ্র সরকার'), 'state': ('State government', 'राज्य सरकार', 'রাজ্য সরকার')}


def list_text(names, lang):
    """'A, B and C' in one language."""
    if len(names) < 2:
        return ''.join(names)
    return ', '.join(names[:-1]) + L(lang, ' and ', ' और ', ' আর ') + names[-1]


def state_chips(lang, states, current=None):
    return ''.join(f'<a class="ng-chip" href="{C.href(lang, C.state_hub_slug(k))}">{esc(C.state_name(k, lang))}</a>'
                   for k in states if k != current)


def chips(lang, key, values, labels, all_label):
    b = [f'<button type="button" class="ng-chip" data-f="{key}" data-v="" aria-pressed="true">{all_label}</button>']
    b += [f'<button type="button" class="ng-chip" data-f="{key}" data-v="{esc(v)}" aria-pressed="false">{esc(labels[v][C.li(lang)])}</button>'
          for v in values]
    return ''.join(b)


def hub_tagline(lang, idx):
    nc = sum(e['l'] == 'central' for e in idx)
    ns = len(idx) - nc
    if not ns:
        return L(lang, f'{nc} central schemes · official sources · English, Hindi and Bengali',
                 f'केंद्र की {nc} योजनाएँ · आधिकारिक स्रोत · हिंदी, अंग्रेज़ी और बांग्ला में',
                 f'{nc}টি কেন্দ্রীয় প্রকল্প · সরকারি সূত্র · বাংলা, হিন্দি আর ইংরেজিতে')
    return L(lang, f'{nc} central and {ns} state schemes · official sources · English, Hindi and Bengali',
             f'केंद्र की {nc} और राज्यों की {ns} योजनाएँ · आधिकारिक स्रोत · हिंदी, अंग्रेज़ी और बांग्ला में',
             f'{nc}টি কেন্দ্রীয় ও {ns}টি রাজ্যের প্রকল্প · সরকারি সূত্র · বাংলা, হিন্দি আর ইংরেজিতে')


def hub_page(schemes, lang):
    h = HUB_TXT[lang]
    idx = index(schemes, lang)
    cats = [c for c in C.CATEGORIES if any(e['c'] == c for e in idx)]
    auds = [a for a in C.AUDIENCES if a != 'all' and any(a in e['a'] for e in idx)]
    states = C.scheme_states(schemes)
    level = lambda e: h['central'] if e['l'] == 'central' else C.state_name(e['st'], lang)
    cards = '\n'.join(card(lang, e, level(e)) for e in idx)
    txt = {'count': h['count'], 'cat': {c: C.CATEGORIES[c][C.li(lang)] for c in C.CATEGORIES},
           'aud': {a: C.AUDIENCES[a][C.li(lang)] for a in C.AUDIENCES}}
    if states:  # a "Schemes by state" box and a Central/State filter, once any state scheme exists
        by_state = f'''                        <div class="card border-0 shadow-sm mb-3" data-ng-states><div class="card-body">
                            <h2 class="h6 mb-1">{h["by_state_h"]}</h2>
                            <p class="small mb-2">{h["by_state"]}</p>
                            <div class="ng-sch-chips mb-0">{state_chips(lang, states)}</div>
                        </div></div>
'''
        lvl_filter = (f'''                        <p class="small fw-semibold mb-0" id="schLvlL">{h["lvl"]}</p>
                        <div class="ng-sch-chips" role="group" aria-labelledby="schLvlL">{chips(lang, "l", list(LEVELS), LEVELS, h["all"])}</div>
''')
        coming = ''
    else:
        by_state = lvl_filter = ''
        coming = f'''                        <div class="card border-0 shadow-sm mb-3"><div class="card-body">
                            <h2 class="h6 mb-1">{h["state_h"]}</h2>
                            <p class="small mb-0">{h["state"]}</p>
                        </div></div>
'''
    app = f'''                        <p class="lead fs-6 mb-3">{h["intro_s" if states else "intro"]}</p>
                        {fraud_box(lang)}
{by_state}                        <div class="mb-2">
                            <label class="form-label fw-semibold" for="schQ">{h["search"]}</label>
                            <input type="search" class="form-control" id="schQ" placeholder="{esc(h["ph"])}" autocomplete="off">
                        </div>
                        <p class="small fw-semibold mb-0" id="schCatL">{h["cat"]}</p>
                        <div class="ng-sch-chips" role="group" aria-labelledby="schCatL">{chips(lang, "c", cats, C.CATEGORIES, h["all"])}</div>
                        <p class="small fw-semibold mb-0" id="schAudL">{h["aud"]}</p>
                        <div class="ng-sch-chips" role="group" aria-labelledby="schAudL">{chips(lang, "a", auds, C.AUDIENCES, h["all"])}</div>
{lvl_filter}                        <p class="small text-body-secondary" id="schCount" aria-live="polite"></p>
                        <div class="row g-3 mb-3">
{cards}
                        </div>
                        <p class="alert alert-light" id="schNone" hidden>{h["none"]}</p>
{coming}                        <div class="card border-0 shadow-sm mb-3"><div class="card-body">
                            <h2 class="h6 mb-1">{T[lang]["finder_cta"]}</h2>
                            <p class="small mb-2">{h["finder"]}</p>
                            <a class="btn btn-primary rounded-pill px-4" href="{C.href(lang, C.FINDER)}">{h["finder_btn"]} →</a>
                        </div></div>
                        {json_script("ng-sch-index", [{k: e[k] for k in ("s", "n", "en", "d", "c", "a") + (("l",) if states else ())} for e in idx])}
                        {json_script("ng-sch-txt", txt)}'''
    faqs = {
        'en': [('Are these government websites?',
                'No. Nivesguru is not a government website and does not take applications. Each page explains a Government of India scheme and links only to its official website.'),
               ('Do I have to pay anyone to apply for a scheme?',
                'No. Apply only on the official portal or at the official office or bank branch; no agent or fee is needed. Never share your OTP, PIN or password.'),
               ('When will state schemes be added?',
                'State government schemes will be added state by state, starting with the largest states. The central schemes here apply in every state and union territory.'),
               ('How up to date is this information?',
                'Every scheme page shows the date it was last checked and its official source. Rules change, so confirm on the official website before you apply.')],
        'hi': [('क्या ये सरकारी वेबसाइट हैं?',
                'नहीं। Nivesguru सरकारी वेबसाइट नहीं है और कोई आवेदन नहीं लेता। हर पेज भारत सरकार की एक योजना समझाता है और सिर्फ़ उसकी आधिकारिक वेबसाइट का लिंक देता है।'),
               ('क्या योजना में आवेदन के लिए किसी को पैसे देने होते हैं?',
                'नहीं। आवेदन सिर्फ़ आधिकारिक पोर्टल पर या सरकारी दफ़्तर/बैंक शाखा में करें; किसी एजेंट या फ़ीस की ज़रूरत नहीं। अपना OTP, PIN या पासवर्ड कभी किसी को न बताएँ।'),
               ('राज्यों की योजनाएँ कब जुड़ेंगी?',
                'राज्य सरकारों की योजनाएँ एक-एक राज्य करके जोड़ी जाएँगी, शुरुआत बड़े राज्यों से। यहाँ दी गई केंद्र की योजनाएँ हर राज्य और केंद्र शासित प्रदेश में लागू हैं।'),
               ('यह जानकारी कितनी ताज़ा है?',
                'हर योजना के पेज पर आख़िरी जाँच की तारीख़ और आधिकारिक स्रोत लिखा है। नियम बदलते रहते हैं, इसलिए आवेदन से पहले आधिकारिक वेबसाइट पर पक्का कर लें।')],
        'bn': [('এগুলো কি সরকারি ওয়েবসাইট?',
                'না। Nivesguru সরকারি ওয়েবসাইট নয় আর কোনো আবেদন নেয় না। প্রতিটা পাতা ভারত সরকারের একটা প্রকল্প বুঝিয়ে দেয় আর শুধু তার সরকারি ওয়েবসাইটের লিংক দেয়।'),
               ('প্রকল্পে আবেদনের জন্য কি কাউকে টাকা দিতে হয়?',
                'না। আবেদন করুন শুধু সরকারি পোর্টালে বা সরকারি অফিস/ব্যাংক শাখায়; কোনো এজেন্ট বা ফি লাগে না। নিজের OTP, PIN বা পাসওয়ার্ড কখনো কাউকে বলবেন না।'),
               ('রাজ্যের প্রকল্প কবে যোগ হবে?',
                'রাজ্য সরকারের প্রকল্প একে একে রাজ্য ধরে যোগ হবে, শুরু বড় রাজ্যগুলো দিয়ে। এখানকার কেন্দ্রীয় প্রকল্পগুলো সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে চালু।'),
               ('এই তথ্য কতটা হালনাগাদ?',
                'প্রতিটা প্রকল্পের পাতায় শেষ যাচাইয়ের তারিখ আর সরকারি সূত্র লেখা আছে। নিয়ম বদলায়, তাই আবেদনের আগে সরকারি ওয়েবসাইটে মিলিয়ে নিন।')],
    }[lang]
    if states:
        q, a = h['faq_s']
        faqs[2] = (q, a.format(list=list_text([C.state_name(k, lang) for k in states], lang)))
    content = f'''                    <h2>{L(lang, 'How to use these guides', 'इन गाइड को कैसे पढ़ें', 'এই গাইডগুলো কীভাবে পড়বেন')}</h2>
                    <p>{L(lang, 'Each guide follows the same order: what you get, who can and cannot apply, how to apply, the documents, how to check your status, where to ask, and the official sources. '
                          'Where a scheme has a calculator on this site (pension, insurance premium or savings), the guide links to it.',
                          'हर गाइड एक ही क्रम में है: क्या मिलता है, कौन आवेदन कर सकता है और कौन नहीं, आवेदन कैसे करें, दस्तावेज़, स्टेटस कैसे देखें, कहाँ पूछें और आधिकारिक स्रोत। '
                          'जिस योजना का कैलकुलेटर इस साइट पर है (पेंशन, बीमा प्रीमियम या बचत), गाइड में उसका लिंक है।',
                          'প্রতিটা গাইড একই ক্রমে: কী পাবেন, কারা আবেদন করতে পারেন আর কারা পারেন না, কীভাবে আবেদন, নথি, স্ট্যাটাস কীভাবে দেখবেন, কোথায় জিজ্ঞেস করবেন আর সরকারি সূত্র। '
                          'যে প্রকল্পের ক্যালকুলেটর এই সাইটে আছে (পেনশন, বিমার প্রিমিয়াম বা সঞ্চয়), গাইডে তার লিংক দেওয়া আছে।')}</p>
'''
    slug = C.HUB
    d = desc_overrides.D[C.rel(lang, slug)]
    p = dict(lang=lang, alternates=list(C.LANGS), published=PUBLISHED, slug=slug, image=f'{SITE}res/og/{lang}/{slug}.jpg',
             title=L(lang, 'Government Schemes in India: Benefits, Eligibility & How to Apply | Nivesguru',
                     'सरकारी योजनाएँ: लाभ, पात्रता और आवेदन का तरीक़ा | Nivesguru',
                     'সরকারি প্রকল্প: সুবিধা, যোগ্যতা ও আবেদনের উপায় | Nivesguru'),
             description=d, app_name=h['h1'], h1=h['h1'], crumb=T[lang]['crumb_hub'],
             tagline=hub_tagline(lang, idx),
             basis=L(lang, 'Each scheme shows its own last-checked date', 'हर योजना पर उसकी आख़िरी जाँच की तारीख़ लिखी है', 'প্রতিটা প্রকল্পে তার শেষ যাচাইয়ের তারিখ লেখা'),
             form='', result='', script=HUB_JS, scripts=['/calc-core.js'], app_html=app, content=content,
             faqs=[(q, tx(a)) for q, a in faqs], extra_head=STYLE)
    out = page(p)
    pre = SITE + ('' if lang == 'en' else lang + '/')
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h['h1'], "url": pre + slug,
            "inLanguage": {'en': 'en-IN', 'hi': 'hi-IN', 'bn': 'bn-IN'}[lang],
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": e['n'], "url": pre + e['s']} for i, e in enumerate(idx)]}}
    write(lang, slug, fix_head(out, lang, slug, collection=coll))


# ---------------------------------------------------------------- one state's hub
STATE_TXT = {
    'en': dict(h1='{s} government schemes',
               title='{s} Government Schemes: Benefits, Eligibility & How to Apply | Nivesguru',
               desc='{s} government schemes explained: what each gives, who can apply and how to apply on the official site, plus central schemes you can use.',
               desc_short='{s} government schemes: what each gives, who can apply and how to apply officially, plus central schemes.',
               intro='Schemes of the Government of {s}: what each gives, who can apply and how to apply through the official route only. '
                     'The Government of India schemes further down also apply in {s}.',
               own_h='Schemes of the Government of {s}',
               central_h='Central schemes you can also use in {s}',
               central_p='These Government of India schemes apply in every state and union territory, including {s}. Each has its own rules.',
               finder='Answer a few optional questions, with {s} already chosen, to see which schemes to look at. Nothing you select is stored or sent.',
               finder_btn='Open the scheme finder for {s}', other='Other states',
               tagline='{n} state schemes · {m} central schemes · official sources',
               basis='Each scheme shows its own last-checked date',
               how_h='How to use this page',
               how='Open a scheme to read what you get, who can and cannot apply, how to apply, the documents, how to check your status and the official sources. '
                   'Apply only on the official portal or at the official office.',
               faqs=[('Who runs these {s} schemes?',
                      'The schemes in the first list are run by the Government of {s} and its departments. Each guide names the department and links only to its '
                      'official website. Nivesguru is not a government website and does not take applications.'),
                     ('Can I also use central schemes in {s}?',
                      'Yes. Government of India schemes, such as the pension, insurance and savings schemes listed on this page, apply in {s} as in every state, '
                      'subject to each scheme’s own rules.'),
                     ('Do I have to pay anyone to apply?',
                      'No. Apply only on the official portal or at the official office or bank branch; no agent or fee is needed. Never share your OTP, PIN or password.')]),
    'hi': dict(h1='{s} सरकार की योजनाएँ',
               title='{s} सरकार की योजनाएँ: लाभ, पात्रता और आवेदन का तरीक़ा | Nivesguru',
               desc='{s} सरकार की योजनाएँ आसान भाषा में: क्या मिलता है, कौन आवेदन कर सकता है, आधिकारिक साइट पर आवेदन कैसे करें, साथ में केंद्र की योजनाएँ।',
               desc_short='{s} सरकार की योजनाएँ: क्या मिलता है, कौन आवेदन कर सकता है, आवेदन कैसे करें, साथ में केंद्र की योजनाएँ।',
               intro='{s} सरकार की योजनाएँ: हर योजना में क्या मिलता है, कौन आवेदन कर सकता है और सिर्फ़ आधिकारिक रास्ते से आवेदन कैसे करें। '
                     'नीचे दी गई भारत सरकार की योजनाएँ भी {s} में लागू हैं।',
               own_h='{s} सरकार की अपनी योजनाएँ',
               central_h='{s} में आप केंद्र की ये योजनाएँ भी ले सकते हैं',
               central_p='भारत सरकार की ये योजनाएँ {s} समेत हर राज्य और केंद्र शासित प्रदेश में लागू हैं। हर योजना के अपने नियम हैं।',
               finder='{s} पहले से चुना हुआ है: कुछ वैकल्पिक सवालों के जवाब दें और देखें कौन-सी योजनाएँ आपके काम की हो सकती हैं। आप जो चुनते हैं वह न सेव होता है, न कहीं भेजा जाता है।',
               finder_btn='{s} के लिए योजना खोजक खोलें', other='दूसरे राज्य',
               tagline='राज्य की {n} योजनाएँ · केंद्र की {m} योजनाएँ · आधिकारिक स्रोत',
               basis='हर योजना पर उसकी आख़िरी जाँच की तारीख़ लिखी है',
               how_h='इस पेज को कैसे पढ़ें',
               how='किसी योजना को खोलें और पढ़ें कि क्या मिलता है, कौन आवेदन कर सकता है और कौन नहीं, आवेदन कैसे करें, दस्तावेज़, स्टेटस कैसे देखें और आधिकारिक स्रोत। '
                   'आवेदन सिर्फ़ आधिकारिक पोर्टल पर या सरकारी दफ़्तर में करें।',
               faqs=[('{s} की ये योजनाएँ कौन चलाता है?',
                      'पहली सूची की योजनाएँ {s} सरकार और उसके विभाग चलाते हैं। हर गाइड में विभाग का नाम है और सिर्फ़ उसकी आधिकारिक वेबसाइट का लिंक है। '
                      'Nivesguru सरकारी वेबसाइट नहीं है और कोई आवेदन नहीं लेता।'),
                     ('क्या {s} में केंद्र की योजनाएँ भी मिलती हैं?',
                      'हाँ। भारत सरकार की योजनाएँ, जैसे इस पेज पर दी गई पेंशन, बीमा और बचत योजनाएँ, हर राज्य की तरह {s} में भी लागू हैं, हर योजना के अपने नियमों के हिसाब से।'),
                     ('क्या आवेदन के लिए किसी को पैसे देने होते हैं?',
                      'नहीं। आवेदन सिर्फ़ आधिकारिक पोर्टल पर या सरकारी दफ़्तर/बैंक शाखा में करें; किसी एजेंट या फ़ीस की ज़रूरत नहीं। अपना OTP, PIN या पासवर्ड कभी किसी को न बताएँ।')]),
    'bn': dict(h1='{s} সরকারের প্রকল্প',
               title='{s} সরকারের প্রকল্প: সুবিধা, যোগ্যতা ও আবেদনের উপায় | Nivesguru',
               desc='{s} সরকারের প্রকল্প সহজ ভাষায়: কী মেলে, কারা আবেদন করতে পারেন, সরকারি সাইটে কীভাবে আবেদন করবেন, সঙ্গে কেন্দ্রের প্রকল্পও।',
               desc_short='{s} সরকারের প্রকল্প: কী মেলে, কারা আবেদন করতে পারেন, কীভাবে আবেদন করবেন, সঙ্গে কেন্দ্রের প্রকল্পও।',
               intro='{s} সরকারের প্রকল্প: প্রতিটায় কী মেলে, কারা আবেদন করতে পারেন আর শুধু সরকারি পথে কীভাবে আবেদন করবেন। '
                     'নিচের ভারত সরকারের প্রকল্পগুলোও {s}-এ চালু।',
               own_h='{s} সরকারের নিজস্ব প্রকল্প',
               central_h='{s}-এ কেন্দ্রের যে প্রকল্পগুলোও নিতে পারেন',
               central_p='ভারত সরকারের এই প্রকল্পগুলো {s} সহ সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে চালু। প্রতিটার নিজের নিয়ম আছে।',
               finder='{s} আগে থেকেই বাছা আছে: কয়েকটা ঐচ্ছিক প্রশ্নের উত্তর দিন আর দেখুন কোন প্রকল্পগুলো আপনার কাজে লাগতে পারে। আপনি যা বাছেন তা সেভ হয় না, কোথাও পাঠানোও হয় না।',
               finder_btn='{s}-এর জন্য প্রকল্প খোঁজার টুল খুলুন', other='অন্য রাজ্য',
               tagline='রাজ্যের {n}টি প্রকল্প · কেন্দ্রের {m}টি প্রকল্প · সরকারি সূত্র',
               basis='প্রতিটা প্রকল্পে তার শেষ যাচাইয়ের তারিখ লেখা',
               how_h='এই পাতা কীভাবে পড়বেন',
               how='কোনো প্রকল্প খুলে পড়ুন কী পাবেন, কারা আবেদন করতে পারেন আর কারা পারেন না, কীভাবে আবেদন, নথি, স্ট্যাটাস কীভাবে দেখবেন আর সরকারি সূত্র। '
                   'আবেদন করুন শুধু সরকারি পোর্টালে বা সরকারি অফিসে।',
               faqs=[('{s} সরকারের এই প্রকল্পগুলো কারা চালায়?',
                      'প্রথম তালিকার প্রকল্পগুলো চালায় {s} সরকার ও তার দফতরগুলো। প্রতিটা গাইডে দফতরের নাম আর শুধু তার সরকারি ওয়েবসাইটের লিংক আছে। '
                      'Nivesguru সরকারি ওয়েবসাইট নয় আর কোনো আবেদন নেয় না।'),
                     ('{s}-এ কি কেন্দ্রের প্রকল্পও পাওয়া যায়?',
                      'হ্যাঁ। ভারত সরকারের প্রকল্প, যেমন এই পাতায় দেওয়া পেনশন, বিমা আর সঞ্চয় প্রকল্প, সব রাজ্যের মতো {s}-এও চালু, প্রতিটা প্রকল্পের নিজের নিয়ম মেনে।'),
                     ('আবেদনের জন্য কি কাউকে টাকা দিতে হয়?',
                      'না। আবেদন করুন শুধু সরকারি পোর্টালে বা সরকারি অফিস/ব্যাংক শাখায়; কোনো এজেন্ট বা ফি লাগে না। নিজের OTP, PIN বা পাসওয়ার্ড কখনো কাউকে বলবেন না।')]),
}

STATE_STYLE = '''    <style>
        .ng-sch-list { list-style: none; padding-left: 0; margin: 0 0 1rem; }
        .ng-sch-list li { padding: .35rem 0; border-bottom: 1px solid var(--ng-border, rgba(127, 127, 127, .2)); }
        .ng-sch-list li:last-child { border-bottom: 0; }
        @media (min-width: 768px) { .ng-sch-list { columns: 2; column-gap: 2rem; } .ng-sch-list li { break-inside: avoid; } }
    </style>
'''


def state_desc(lang, name):
    t = STATE_TXT[lang]
    dsc = t['desc'].format(s=name)
    if len(dsc) > 165:
        dsc = t['desc_short'].format(s=name)
    assert 70 <= len(dsc) <= 165, (lang, name, len(dsc))
    return dsc


def state_hub_page(schemes, key, lang, states):
    """/<state-key>-government-schemes: the state's own schemes, then every central scheme, finder link with the state set."""
    t = STATE_TXT[lang]
    name = C.state_name(key, lang)
    F = lambda x: x.format(s=name)
    slug = C.state_hub_slug(key)
    idx = index(schemes, lang)
    own = [e for e in idx if e['l'] == 'state' and e['st'] == key]
    central = [e for e in idx if e['l'] == 'central']
    cards = '\n'.join(card(lang, e, name) for e in own)
    items = ''.join(f'                            <li><a href="{C.href(lang, e["s"])}">{esc(e["n"])}</a> '
                    f'<span class="small text-body-secondary">· {esc(C.CATEGORIES[e["c"]][C.li(lang)])}</span></li>\n' for e in central)
    others = [k for k in states if k != key]
    other = (f'''                        <h2 class="h6 mt-3 mb-1">{t["other"]}</h2>
                        <div class="ng-sch-chips">{state_chips(lang, others, key)}</div>
''' if others else '')
    app = f'''                        <div data-ng-state-hub="{key}">
                        <p class="lead fs-6 mb-3">{esc(F(t["intro"]))}</p>
                        {fraud_box(lang)}
                        <h2 class="h5 mt-3 mb-2">{esc(F(t["own_h"]))}</h2>
                        <div class="row g-3 mb-3">
{cards}
                        </div>
                        <div class="card border-0 shadow-sm mb-3"><div class="card-body">
                            <h2 class="h6 mb-1">{T[lang]["finder_cta"]}</h2>
                            <p class="small mb-2">{esc(F(t["finder"]))}</p>
                            <a class="btn btn-primary rounded-pill px-4" href="{esc(finder_href(lang, key))}">{esc(F(t["finder_btn"]))} →</a>
                        </div></div>
                        <h2 class="h5 mt-3 mb-1">{esc(F(t["central_h"]))}</h2>
                        <p class="small text-body-secondary mb-2">{esc(F(t["central_p"]))}</p>
                        <ul class="ng-sch-list">
{items}                        </ul>
{other}                        <p class="small"><a href="{C.href(lang, C.HUB)}">{T[lang]["hub_link"]} →</a></p>
                        </div>'''
    content = f'''                    <h2>{t["how_h"]}</h2>
                    <p>{t["how"]}</p>
'''
    faqs = [(F(q), tx(F(a))) for q, a in t['faqs']]
    h1 = F(t['h1'])
    p = dict(lang=lang, alternates=list(C.LANGS), published=PUBLISHED, slug=slug, image=f'{SITE}res/og/{lang}/{slug}.jpg',
             title=F(t['title']), description=state_desc(lang, name), app_name=h1, h1=h1, crumb=name,
             tagline=t['tagline'].format(n=len(own), m=len(central)), basis=t['basis'],
             form='', result='', script='', scripts=['/calc-core.js'], app_html=app, content=content,
             faqs=faqs, extra_head=STYLE + STATE_STYLE)
    out = page(p)
    pre = SITE + ('' if lang == 'en' else lang + '/')
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "url": pre + slug,
            "inLanguage": {'en': 'en-IN', 'hi': 'hi-IN', 'bn': 'bn-IN'}[lang],
            "about": {"@type": "State", "name": name},
            "mainEntity": {"@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": e['n'], "url": pre + e['s']} for i, e in enumerate(own + central)]}}
    out = fix_head(out, lang, slug, collection=coll, crumbs=[
        (L(lang, 'Home', 'होम', 'হোম'), pre), (T[lang]['crumb_hub'], SITE + C.rel(lang, C.HUB)), (name, pre + slug)])
    write(lang, slug, hub_crumb(out, lang))


# ---------------------------------------------------------------- finder
FIND_TXT = {
    'en': dict(h1='Government scheme finder',
               intro='Answer any of these questions, all optional, to see which government schemes to look at, why each one matched and its official link.',
               privacy='Nothing you select is stored or sent. The matching runs only in your browser, and we never ask for your name, Aadhaar, phone or bank details.',
               age='Your age', state='State or union territory', gender='Gender', occ='What you do', res='Where you live', inc='Annual family income',
               skip='Skip', states='States', uts='Union territories', show='Show matching schemes', clear='Clear',
               found='{n} scheme(s) to look at', all='You did not answer any question, so all {n} schemes are listed.',
               none='No scheme in this guide matches these answers yet. More schemes, and state schemes, are being added.',
               decide='This is a list of schemes to look at, not a decision: the official office decides who is eligible.',
               r_age='Age limit {a} fits your age', r_agep='Check the age limit: {a}', r_g='Open to your gender', r_gfor='Only for: {g}',
               r_oany='Open to every occupation', r_o='For your occupation', r_ofor='For: {o}', r_rany='Rural and urban areas',
               r_r='Available where you live', r_rfor='Only in: {r}', r_st='Central scheme: available in {s}', r_stall='Central scheme: every state and UT',
               r_inc='Income limit: up to {i} a year', r_incp='Check the income limit: up to {i} a year',
               years='{a} to {b}', years_up='{a} or above', official='Official site', guide='Read the guide',
               state_note='State government schemes are coming; this finder covers central schemes for now.',
               r_sown='{s} government scheme: for residents of {s}', g_c='Central government schemes', g_s='{s} government schemes',
               all_st='All {s} government schemes →',
               state_note_s='State government schemes are included for {list}: choose your state to see them. More states are being added.',
               faq_s=('Which state schemes does the finder include?',
                      'It includes the state government schemes in this guide, for {list}, and shows them only when you choose that state. '
                      'More states are being added; central schemes apply in every state and union territory.')),
    'hi': dict(h1='सरकारी योजना खोजक',
               intro='इनमें से किसी भी सवाल का जवाब दें (सब वैकल्पिक) और देखें कि कौन-सी सरकारी योजनाएँ आपके काम की हो सकती हैं, हर योजना क्यों मिली और उसका आधिकारिक लिंक।',
               privacy='आप जो चुनते हैं वह न सेव होता है, न कहीं भेजा जाता है। मिलान सिर्फ़ आपके ब्राउज़र में होता है, और हम आपका नाम, आधार, फ़ोन या बैंक की जानकारी कभी नहीं माँगते।',
               age='आपकी उम्र', state='राज्य या केंद्र शासित प्रदेश', gender='लिंग', occ='आप क्या करते हैं', res='आप कहाँ रहते हैं', inc='परिवार की सालाना आमदनी',
               skip='छोड़ें', states='राज्य', uts='केंद्र शासित प्रदेश', show='मिलती योजनाएँ दिखाएँ', clear='साफ़ करें',
               found='देखने लायक {n} योजनाएँ', all='आपने किसी सवाल का जवाब नहीं दिया, इसलिए सभी {n} योजनाएँ दिखाई गई हैं।',
               none='इन जवाबों से इस गाइड की कोई योजना अभी मेल नहीं खाती। और योजनाएँ, और राज्यों की योजनाएँ, जोड़ी जा रही हैं।',
               decide='यह देखने लायक योजनाओं की सूची है, फ़ैसला नहीं: पात्रता आधिकारिक दफ़्तर तय करता है।',
               r_age='उम्र सीमा {a} आपकी उम्र से मेल खाती है', r_agep='उम्र सीमा जाँच लें: {a}', r_g='आपके लिंग के लिए खुली', r_gfor='सिर्फ़: {g}',
               r_oany='हर काम-धंधे वालों के लिए खुली', r_o='आपके काम-धंधे के लिए', r_ofor='इनके लिए: {o}', r_rany='गाँव और शहर दोनों में',
               r_r='जहाँ आप रहते हैं वहाँ उपलब्ध', r_rfor='सिर्फ़: {r}', r_st='केंद्र की योजना: {s} में उपलब्ध', r_stall='केंद्र की योजना: हर राज्य और केंद्र शासित प्रदेश में',
               r_inc='आमदनी सीमा: साल में {i} तक', r_incp='आमदनी सीमा जाँच लें: साल में {i} तक',
               years='{a} से {b} साल', years_up='{a} साल या उससे ज़्यादा', official='आधिकारिक साइट', guide='पूरी जानकारी',
               state_note='राज्य सरकारों की योजनाएँ जल्द आ रही हैं; अभी यह खोजक केंद्र की योजनाएँ दिखाता है।',
               r_sown='{s} सरकार की योजना: {s} के निवासियों के लिए', g_c='केंद्र सरकार की योजनाएँ', g_s='{s} सरकार की योजनाएँ',
               all_st='{s} सरकार की सभी योजनाएँ →',
               state_note_s='इन राज्यों की योजनाएँ भी शामिल हैं: {list}; उन्हें देखने के लिए अपना राज्य चुनें। और राज्य जोड़े जा रहे हैं।',
               faq_s=('खोजक में किन राज्यों की योजनाएँ हैं?',
                      'इसमें इस गाइड की राज्य सरकारों की योजनाएँ हैं, इन राज्यों की: {list}; ये तभी दिखती हैं जब आप वह राज्य चुनते हैं। '
                      'और राज्य जोड़े जा रहे हैं; केंद्र की योजनाएँ हर राज्य और केंद्र शासित प्रदेश में लागू हैं।')),
    'bn': dict(h1='সরকারি প্রকল্প খোঁজার টুল',
               intro='এই প্রশ্নগুলোর যে কোনোটার উত্তর দিন (সবই ঐচ্ছিক) আর দেখুন কোন সরকারি প্রকল্পগুলো আপনার কাজে লাগতে পারে, প্রতিটা কেন মিলল আর তার সরকারি লিংক।',
               privacy='আপনি যা বাছেন তা সেভ হয় না, কোথাও পাঠানোও হয় না। মেলানো হয় শুধু আপনার ব্রাউজারে, আর আমরা কখনো আপনার নাম, আধার, ফোন বা ব্যাংকের তথ্য চাই না।',
               age='আপনার বয়স', state='রাজ্য বা কেন্দ্রশাসিত অঞ্চল', gender='লিঙ্গ', occ='আপনি কী করেন', res='কোথায় থাকেন', inc='পরিবারের বছরের আয়',
               skip='বাদ দিন', states='রাজ্য', uts='কেন্দ্রশাসিত অঞ্চল', show='মিলে যাওয়া প্রকল্প দেখান', clear='মুছে দিন',
               found='দেখার মতো {n}টি প্রকল্প', all='আপনি কোনো প্রশ্নের উত্তর দেননি, তাই সব {n}টি প্রকল্প দেখানো হলো।',
               none='এই উত্তরগুলোর সঙ্গে এই গাইডের কোনো প্রকল্প এখনও মেলে না। আরও প্রকল্প, রাজ্যের প্রকল্পও, যোগ হচ্ছে।',
               decide='এটা দেখার মতো প্রকল্পের তালিকা, সিদ্ধান্ত নয়: যোগ্যতা ঠিক করে সরকারি অফিস।',
               r_age='বয়সসীমা {a} আপনার বয়সের সঙ্গে মেলে', r_agep='বয়সসীমা দেখে নিন: {a}', r_g='আপনার লিঙ্গের জন্য খোলা', r_gfor='শুধু: {g}',
               r_oany='সব পেশার মানুষের জন্য খোলা', r_o='আপনার পেশার জন্য', r_ofor='এঁদের জন্য: {o}', r_rany='গ্রাম আর শহর দুই জায়গাতেই',
               r_r='আপনি যেখানে থাকেন সেখানে পাওয়া যায়', r_rfor='শুধু: {r}', r_st='কেন্দ্রীয় প্রকল্প: {s}-এ পাওয়া যায়', r_stall='কেন্দ্রীয় প্রকল্প: সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে',
               r_inc='আয়ের সীমা: বছরে {i} পর্যন্ত', r_incp='আয়ের সীমা দেখে নিন: বছরে {i} পর্যন্ত',
               years='{a} থেকে {b} বছর', years_up='{a} বছর বা তার বেশি', official='সরকারি সাইট', guide='পুরো তথ্য',
               state_note='রাজ্য সরকারের প্রকল্প শিগগিরই আসছে; আপাতত এই টুল কেন্দ্রীয় প্রকল্প দেখায়।',
               r_sown='{s} সরকারের প্রকল্প: {s}-এর বাসিন্দাদের জন্য', g_c='কেন্দ্র সরকারের প্রকল্প', g_s='{s} সরকারের প্রকল্প',
               all_st='{s} সরকারের সব প্রকল্প →',
               state_note_s='এই রাজ্যগুলোর প্রকল্পও আছে: {list}; দেখতে হলে আপনার রাজ্য বাছুন। আরও রাজ্য যোগ হচ্ছে।',
               faq_s=('এই টুলে কোন কোন রাজ্যের প্রকল্প আছে?',
                      'এতে আছে এই গাইডের রাজ্য সরকারের প্রকল্প, এই রাজ্যগুলোর: {list}; সেগুলো দেখায় শুধু যখন আপনি সেই রাজ্য বাছেন। '
                      'আরও রাজ্য যোগ হচ্ছে; কেন্দ্রীয় প্রকল্প সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে চালু।')),
}

FINDER_JS = r'''(function () {
    var idx = JSON.parse(document.getElementById('ng-sf-index').textContent);
    var T = JSON.parse(document.getElementById('ng-sf-txt').textContent);
    var form = document.getElementById('sfForm'), out = document.getElementById('sfOut');
    function val(id) { return document.getElementById(id).value; }
    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    function f(s, o) { return s.replace(/\{(\w)\}/g, function (m, k) { return o[k]; }); }
    function lakh(n) { return '₹' + (n >= 100000 ? (n / 100000) + ' ' + T.lakh : n.toLocaleString('en-IN')); }
    function yrs(e) { return e.amax == null ? f(T.years_up, { a: e.amin }) : f(T.years, { a: e.amin, b: e.amax }); }
    function match(e, q) {
        var ok = [], chk = [];
        if (q.age) {
            var b = T.ages[q.age], hi = e.amax == null ? 200 : e.amax;
            if (b[1] < e.amin || b[0] > hi) return null;
            if (b[0] >= e.amin && b[1] <= hi) ok.push(f(T.r_age, { a: yrs(e) })); else chk.push(f(T.r_agep, { a: yrs(e) }));
        } else if (e.amin > 0 || e.amax != null) chk.push(f(T.r_agep, { a: yrs(e) }));
        if (e.g !== 'any') {
            if (q.g && q.g !== e.g) return null;
            if (q.g) ok.push(T.r_g); else chk.push(f(T.r_gfor, { g: T.genders[e.g] }));
        }
        if (e.o.indexOf('any') >= 0) { if (q.o) ok.push(T.r_oany); }
        else if (q.o) { if (e.o.indexOf(q.o) < 0) return null; ok.push(T.r_o); }
        else chk.push(f(T.r_ofor, { o: e.o.map(function (o) { return T.occs[o]; }).join(', ') }));
        if (e.r.length < 2) {
            if (q.r && e.r.indexOf(q.r) < 0) return null;
            if (q.r) ok.push(T.r_r); else chk.push(f(T.r_rfor, { r: T.res[e.r[0]] }));
        } else if (q.r) ok.push(T.r_rany);
        if (e.l === 'state') { if (q.st !== e.st) return null; ok.push(f(T.r_sown, { s: T.states[e.st] })); }
        else if (e.sts.indexOf('all') >= 0) ok.push(q.st ? f(T.r_st, { s: T.states[q.st] }) : T.r_stall);
        else if (q.st) { if (e.sts.indexOf(q.st) < 0) return null; ok.push(f(T.r_st, { s: T.states[q.st] })); }
        if (e.inc != null) {
            var ib = T.incs[q.i];
            if (ib && ib[0] >= e.inc) return null;
            if (ib && ib[1] != null && ib[1] <= e.inc) ok.push(f(T.r_inc, { i: lakh(e.inc) })); else chk.push(f(T.r_incp, { i: lakh(e.inc) }));
        }
        if (e.x) chk.push(e.x);
        return { ok: ok, chk: chk };
    }
    function show(ev) {
        if (ev) ev.preventDefault();
        var q = { age: val('sfAge'), st: val('sfState'), g: val('sfGender'), o: val('sfOcc'), r: val('sfRes'), i: val('sfInc') };
        var any = Object.keys(q).some(function (k) { return q[k]; });
        var rows = [];
        idx.forEach(function (e) { if (e.cl) return; var m = match(e, q); if (m) rows.push([e, m]); });
        var h = '<h2 class="h5 mt-4">' + esc(f(T.found, { n: rows.length })) + '</h2>';
        if (!any) h += '<p class="small">' + esc(f(T.all, { n: rows.length })) + '</p>';
        if (!rows.length) h += '<p class="alert alert-light">' + esc(T.none) + '</p>';
        var nst = rows.filter(function (r) { return r[0].l === 'state'; }).length;
        if (nst) rows = rows.filter(function (r) { return r[0].l === 'state'; }).concat(rows.filter(function (r) { return r[0].l !== 'state'; }));
        rows.forEach(function (r, i) {
            var e = r[0], m = r[1];
            if (nst && (i === 0 || r[0].l !== rows[i - 1][0].l))
                h += '<h3 class="h6 mt-3 mb-2">' + esc(e.l === 'state' ? f(T.g_s, { s: T.states[e.st] }) : T.g_c) + '</h3>'
                    + (e.l === 'state' && T.hubs.indexOf(e.st) >= 0 ? '<p class="small mb-2"><a href="' + esc(T.base + e.st + T.hubsfx) + '">'
                    + esc(f(T.all_st, { s: T.states[e.st] })) + '</a></p>' : '');
            h += '<div class="card border-0 shadow-sm mb-3 ng-sch-card"><div class="card-body">'
                + '<h3 class="h6 mb-1"><a href="' + esc(T.base + e.s) + '">' + esc(e.n) + '</a></h3>'
                + '<p class="small text-body-secondary mb-1">' + esc(e.d) + '</p><ul class="ng-sch-why small">'
                + m.ok.map(function (x) { return '<li class="ok">' + esc(x) + '</li>'; }).join('')
                + m.chk.map(function (x) { return '<li class="chk">' + esc(x) + '</li>'; }).join('')
                + '</ul><a class="btn btn-primary btn-sm rounded-pill px-3 me-2" href="' + esc(e.u) + '" rel="noopener" target="_blank">'
                + esc(T.official) + ': ' + esc(e.h) + ' ↗</a><a class="btn btn-outline-secondary btn-sm rounded-pill px-3" href="'
                + esc(T.base + e.s) + '">' + esc(T.guide) + ' →</a></div></div>';
        });
        h += '<p class="small text-body-secondary">' + esc(T.decide) + ' ' + esc(T.state_note) + '</p>';
        out.innerHTML = h;
        if (ev) {
            try { if (window.gtag) gtag('event', 'scheme_finder_result', { count: rows.length }); } catch (x) { }
            out.querySelector('h2').setAttribute('tabindex', '-1'); out.querySelector('h2').focus();
        }
    }
    form.addEventListener('submit', show);
    form.addEventListener('reset', function () { setTimeout(function () { out.innerHTML = ''; }, 0); });
    // ?state=<state-key> (from a state hub): preselect that state and list the matches; unknown values are ignored
    var ps = (/[?&]state=([a-z-]+)(?:&|$)/.exec(location.search) || [])[1], sel = document.getElementById('sfState');
    if (ps && Object.prototype.hasOwnProperty.call(T.states, ps) && sel.querySelector('option[value="' + ps + '"]')) { sel.value = ps; show(); }
})();'''


def options(pairs, skip):
    return f'<option value="">{skip}</option>' + ''.join(f'<option value="{esc(k)}">{esc(v)}</option>' for k, v in pairs)


def sel(id_, label, opts):
    return f'''                            <div class="col-12 col-md-6 col-lg-4">
                                <label class="form-label" for="{id_}">{label}</label>
                                <select class="form-select" id="{id_}">{opts}</select>
                            </div>'''


def finder_page(schemes, lang):
    h = FIND_TXT[lang]
    i = C.li(lang)
    idx = index(schemes, lang)
    states = C.scheme_states(schemes)
    st_list = list_text([C.state_name(k, lang) for k in states], lang)
    st_opts = (f'<option value="">{h["skip"]}</option><optgroup label="{h["states"]}">'
               + ''.join(f'<option value="{s[0]}">{esc(s[1 + i])}</option>' for s in C.STATES[:28])
               + f'</optgroup><optgroup label="{h["uts"]}">'
               + ''.join(f'<option value="{s[0]}">{esc(s[1 + i])}</option>' for s in C.STATES[28:]) + '</optgroup>')
    form = '\n'.join([
        sel('sfAge', h['age'], options([(b[0], b[3][i]) for b in C.AGE_BANDS], h['skip'])),
        sel('sfState', h['state'], st_opts),
        sel('sfGender', h['gender'], options([(k, v[i]) for k, v in C.GENDERS.items()], h['skip'])),
        sel('sfOcc', h['occ'], options([(k, v[i]) for k, v in C.OCCUPATIONS.items()], h['skip'])),
        sel('sfRes', h['res'], options([(k, v[i]) for k, v in C.RESIDENCE.items()], h['skip'])),
        sel('sfInc', h['inc'], options([(b[0], b[3][i]) for b in C.INCOME_BANDS], h['skip'])),
    ])
    txt = {k: h[k] for k in ('found', 'all', 'none', 'decide', 'r_age', 'r_agep', 'r_g', 'r_gfor', 'r_oany', 'r_o', 'r_ofor', 'r_rany',
                             'r_r', 'r_rfor', 'r_st', 'r_stall', 'r_inc', 'r_incp', 'years', 'years_up', 'official', 'guide', 'state_note',
                             'r_sown', 'g_c', 'g_s', 'all_st')}
    if states:
        txt['state_note'] = h['state_note_s'].format(list=st_list)
    txt.update(base=C.href(lang, ''), lakh=L(lang, 'lakh', 'लाख', 'লাখ'),
               ages={b[0]: [b[1], b[2]] for b in C.AGE_BANDS}, incs={b[0]: [b[1], b[2]] for b in C.INCOME_BANDS},
               genders={k: v[i] for k, v in C.GENDERS.items()}, occs={k: v[i] for k, v in C.OCCUPATIONS.items()},
               res={k: v[i] for k, v in C.RESIDENCE.items()}, states={s[0]: s[1 + i] for s in C.STATES},
               hubs=states, hubsfx=C.STATE_HUB_SUFFIX)
    lock = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'aria-hidden="true" class="me-1 align-text-bottom"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>')
    app = f'''                        <p class="lead fs-6 mb-3">{h["intro"]}</p>
                        <p class="alert alert-light mb-3" role="note"><strong>{lock}{h["privacy"]}</strong></p>
                        <form id="sfForm" class="ng-calc" novalidate>
                        <div class="row g-3 mb-3">
{form}
                        </div>
                        <button type="submit" class="btn btn-primary rounded-pill px-4 me-2">{h["show"]}</button>
                        <button type="reset" class="btn btn-outline-secondary rounded-pill px-4">{h["clear"]}</button>
                        </form>
                        <div id="sfOut" aria-live="polite"></div>
                        {fraud_box(lang)}
                        {json_script("ng-sf-index", idx)}
                        {json_script("ng-sf-txt", txt)}'''
    faqs = {
        'en': [('Is the scheme finder’s answer final?',
                'No. It lists schemes worth looking at from a few broad answers. The official office or portal decides who is eligible, so read each scheme’s rules and apply only through the official route.'),
               ('What happens to my answers?',
                'Nothing leaves your device. The answers are not stored or sent anywhere, and the finder never asks for your name, Aadhaar, phone number or bank details.'),
               ('Why are state schemes not listed?',
                'State government schemes are being added state by state. For now the finder covers central schemes, which apply in every state and union territory.')],
        'hi': [('क्या योजना खोजक का नतीजा अंतिम है?',
                'नहीं। यह कुछ मोटे जवाबों से देखने लायक योजनाएँ बताता है। पात्रता आधिकारिक दफ़्तर या पोर्टल तय करता है, इसलिए हर योजना के नियम पढ़ें और सिर्फ़ आधिकारिक रास्ते से आवेदन करें।'),
               ('मेरे जवाबों का क्या होता है?',
                'कुछ भी आपके डिवाइस से बाहर नहीं जाता। जवाब न सेव होते हैं, न कहीं भेजे जाते हैं, और खोजक कभी आपका नाम, आधार, फ़ोन नंबर या बैंक की जानकारी नहीं माँगता।'),
               ('राज्यों की योजनाएँ क्यों नहीं दिख रहीं?',
                'राज्य सरकारों की योजनाएँ एक-एक राज्य करके जोड़ी जा रही हैं। अभी खोजक केंद्र की योजनाएँ दिखाता है, जो हर राज्य और केंद्र शासित प्रदेश में लागू हैं।')],
        'bn': [('প্রকল্প খোঁজার টুলের উত্তর কি চূড়ান্ত?',
                'না। কয়েকটা মোটামুটি উত্তর থেকে এটা দেখার মতো প্রকল্পের তালিকা দেয়। যোগ্যতা ঠিক করে সরকারি অফিস বা পোর্টাল, তাই প্রতিটা প্রকল্পের নিয়ম পড়ুন আর শুধু সরকারি পথে আবেদন করুন।'),
               ('আমার উত্তরগুলোর কী হয়?',
                'কিছুই আপনার ডিভাইসের বাইরে যায় না। উত্তর সেভ হয় না, কোথাও পাঠানোও হয় না, আর এই টুল কখনো আপনার নাম, আধার, ফোন নম্বর বা ব্যাংকের তথ্য চায় না।'),
               ('রাজ্যের প্রকল্প দেখাচ্ছে না কেন?',
                'রাজ্য সরকারের প্রকল্প একে একে রাজ্য ধরে যোগ হচ্ছে। আপাতত এই টুল কেন্দ্রীয় প্রকল্প দেখায়, যেগুলো সব রাজ্য ও কেন্দ্রশাসিত অঞ্চলে চালু।')],
    }[lang]
    if states:
        q, a = h['faq_s']
        faqs[2] = (q, a.format(list=st_list))
    content = f'''                    <h2>{L(lang, 'How the finder matches', 'खोजक कैसे मिलान करता है', 'টুলটা কীভাবে মেলায়')}</h2>
                    <p>{L(lang, 'Each scheme in this guide has simple tags from its official rules: the age limits, who it is for, rural or urban areas, the states where it runs and any income limit. '
                          'A scheme is left out only when one of your answers clearly rules it out; anything your answers cannot settle is shown with a “!” so you can check it.',
                          'इस गाइड की हर योजना पर उसके आधिकारिक नियमों से कुछ सीधे टैग लगे हैं: उम्र सीमा, किसके लिए है, गाँव या शहर, किन राज्यों में चलती है और कोई आमदनी सीमा। '
                          'कोई योजना तभी हटाई जाती है जब आपका कोई जवाब उसे साफ़ तौर पर बाहर कर दे; जो बात आपके जवाबों से तय नहीं होती, वह “!” के साथ दिखती है ताकि आप जाँच लें।',
                          'এই গাইডের প্রতিটা প্রকল্পে তার সরকারি নিয়ম থেকে কয়েকটা সহজ ট্যাগ আছে: বয়সসীমা, কাদের জন্য, গ্রাম না শহর, কোন রাজ্যে চালু আর কোনো আয়ের সীমা। '
                          'কোনো প্রকল্প তখনই বাদ যায় যখন আপনার কোনো উত্তর সেটাকে স্পষ্টভাবে বাদ দেয়; যা আপনার উত্তরে ঠিক হয় না, তা “!” চিহ্ন দিয়ে দেখানো হয় যাতে আপনি মিলিয়ে নিতে পারেন।')}</p>
                    <p><a href="{C.href(lang, C.HUB)}">{T[lang]["hub_link"]} →</a></p>
'''
    slug = C.FINDER
    p = dict(lang=lang, alternates=list(C.LANGS), published=PUBLISHED, slug=slug, image=f'{SITE}res/og/{lang}/{slug}.jpg',
             title=L(lang, 'Government Scheme Finder: Which Schemes Can You Apply For? | Nivesguru',
                     'सरकारी योजना खोजक: आप किन योजनाओं में आवेदन कर सकते हैं? | Nivesguru',
                     'সরকারি প্রকল্প খোঁজার টুল: কোন প্রকল্পে আবেদন করতে পারেন? | Nivesguru'),
             description=desc_overrides.D[C.rel(lang, slug)], app_name=h['h1'], h1=h['h1'], crumb=h['h1'],
             tagline=L(lang, 'Optional questions · runs in your browser · nothing stored or sent',
                       'सब सवाल वैकल्पिक · आपके ब्राउज़र में चलता है · कुछ भी सेव या भेजा नहीं जाता',
                       'সব প্রশ্ন ঐচ্ছিক · আপনার ব্রাউজারেই চলে · কিছুই সেভ বা পাঠানো হয় না'),
             basis=L(lang, 'Central schemes in this guide', 'इस गाइड की केंद्र सरकार की योजनाएँ', 'এই গাইডের কেন্দ্রীয় প্রকল্প') if not states else
             L(lang, 'Central and state schemes in this guide', 'इस गाइड की केंद्र और राज्य सरकारों की योजनाएँ', 'এই গাইডের কেন্দ্র ও রাজ্যের প্রকল্প'),
             form='', result='', script=FINDER_JS, scripts=['/calc-core.js'], app_html=app, content=content,
             faqs=[(q, tx(a)) for q, a in faqs], extra_head=STYLE)
    out = page(p)
    out = fix_head(out, lang, slug, crumbs=[(L(lang, 'Home', 'होम', 'হোম'), SITE + ('' if lang == 'en' else lang + '/')),
                                            (T[lang]['crumb_hub'], SITE + C.rel(lang, C.HUB)), (h['h1'], SITE + C.rel(lang, slug))])
    write(lang, slug, hub_crumb(out, lang))


def main():
    schemes = C.load_all()
    by_slug = {d['slug']: d for d in schemes}
    states = C.scheme_states(schemes)
    for lang in C.LANGS:
        for d in schemes:
            scheme_page(d, lang, by_slug)
        hub_page(schemes, lang)
        for key in states:
            state_hub_page(schemes, key, lang, states)
        finder_page(schemes, lang)
    print(f'p_schemes: {len(schemes)} scheme guides + hub' + (f' + {len(states)} state hub(s)' if states else '')
          + f' + finder, in {len(C.LANGS)} languages')


if __name__ == '__main__':
    main()
