#!/usr/bin/env python3
"""Keep FAQ structured data in step with the FAQ a visitor can see.

Google ignores (and can penalise) FAQPage markup whose questions are not on the page. Legacy English pages show
their FAQ inside <section id="faqs"> as a question paragraph or <h3> followed by <p class="lead fs-6"> answer(s).

  python3 tools/sync-faq-schema.py            # report pages whose markup asks something the page doesn't show
  python3 tools/sync-faq-schema.py --fix A.html B.html   # rebuild those pages' FAQPage markup from the visible FAQ
"""
import html, json, re, sys, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LD = re.compile(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', re.S)


def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).replace(' ,', ',').replace(' .', '.').strip()


def visible_faq(s):
    i = s.find('id="faqs"')
    if i < 0:
        i = s.find('id="faq"')
    if i < 0:
        return []
    seg = s[i:s.find('</section>', i)]
    seg = re.sub(r'<!--.*?-->', '', seg, flags=re.S)
    pairs = []
    for m in re.finditer(r'<(p|h3)(?: class="fs-6")?>\s*(?:<strong>Q : </strong>)?(.*?)</\1>\s*<p class="lead fs-6">(.*?)</p>', seg, re.S):
        q, a = clean(m.group(2)), clean(m.group(3))
        if q.endswith('?') and a:
            pairs.append((q, a))
    return pairs


def page_text(s):
    return clean(re.sub(r'<script.*?</script>', ' ', s, flags=re.S))


def faq_blocks(s):
    for m in LD.finditer(s):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            continue
        if isinstance(d, dict) and d.get('@type') == 'FAQPage':
            yield m, d


def report():
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        s = open(f, encoding='utf-8').read()
        text = page_text(s)
        for _, d in faq_blocks(s):
            miss = [x['name'] for x in d.get('mainEntity', []) if clean(x['name']) not in text]
            if miss:
                bad.append((os.path.basename(f), miss))
    for f, miss in bad:
        print(f, '|', len(miss), 'not on page:', '; '.join(miss)[:200])
    print(len(bad), 'page(s) with FAQ markup the visitor cannot see')
    return bad


def fix(name):
    f = os.path.join(ROOT, name)
    s = open(f, encoding='utf-8').read()
    pairs = visible_faq(s)
    if not pairs:
        print(name, ': no visible FAQ found, left alone'); return
    for m, d in list(faq_blocks(s))[:1]:
        d['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]
        ind = re.search(r'\n([ \t]*)$', s[:m.start()])
        pad = ind.group(1) if ind else ''
        body = json.dumps(d, ensure_ascii=False, indent=4).replace('\n', '\n' + pad)
        s = s[:m.start(2)] + '\n' + pad + body + '\n' + pad + s[m.end(2):]
        open(f, 'w', encoding='utf-8').write(s)
        print(name, ':', len(pairs), 'questions now match the page')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--fix':
        for n in sys.argv[2:]:
            fix(n)
    else:
        sys.exit(1 if report() else 0)
