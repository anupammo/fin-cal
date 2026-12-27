"""Remove copies that older, non-idempotent pipeline steps piled up (Dec 2026): repeated "other bank" link paragraphs,
repeated home-page cards and chips. Runs at the end of build_taxseason.sh. Safe to re-run."""
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
n = {}
for f in glob.glob('*.html') + glob.glob('hi/*.html') + glob.glob('bn/*.html'):
    h = open(f, encoding='utf-8', newline='').read(); o = h
    # identical consecutive "<p><b>Label:</b> links</p>" lines
    h = re.sub(r'(\n[ \t]*<p><b>[^<]{3,80}:</b>[^\n]*</p>)(?:\1)+', r'\1', h)
    if os.path.basename(f) == 'index.html':
        seen = set()

        def card(m):
            k = m.group(2)
            if k in seen:
                return ''
            seen.add(k); return m.group(0)
        h = re.sub(r'([ \t]*<div class="col-lg-3 col-md-4 col-6">\s*<div class="card shadow-sm h-100 p-3 border-0">\s*'
                   r'<h3 class="card-title h6 mb-1"><a class="stretched-link" href="([^"]+)">.*?</div>\s*</div>\n)', card, h, flags=re.S)
        parts = h.split('<section')
        for i, p in enumerate(parts):
            seen2 = set()

            def card2(m):
                if m.group(2) in seen2:
                    return ''
                seen2.add(m.group(2)); return m.group(0)
            parts[i] = re.sub(r'(\n[ \t]*<div class="col-12 col-md-6 col-lg-4"><a class="card h-100 border-0 shadow-sm text-decoration-none" href="([^"]+)">.*?</a></div>)', card2, p, flags=re.S)
        h = '<section'.join(parts)
        h = re.sub(r'(\n[ \t]*<a class="ng-chip" href="[^"]+">[^<]*</a>)(?:\1)+', r'\1', h)
        h = re.sub(r'\n[ \t]+(?=\n[ \t]+\n)', '', h)
    if h != o:
        open(f, 'w', encoding='utf-8', newline='').write(h); n[f] = 1
print('dedupe:', len(n), 'files')
