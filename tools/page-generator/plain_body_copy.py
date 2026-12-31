"""Legacy English pages mark up their article copy as `.lead.fs-6` (a typography hack from the old theme; the v3
theme only neutralises it). This turns that body copy back into plain <p>/<ul>/<li>/<table> markup.

Left alone on purpose:
  - the FAQ (from id="faqs", or id="faq", to the end of that <section>): tools/sync-faq-schema.py builds the FAQPage
    JSON-LD from its <p>question</p><p class="lead fs-6">answer</p> pairs, and the *_deep.py scripts find answers by it;
  - any `lead fs-6` answer that directly follows a question paragraph/heading elsewhere (same reason, belt and braces);
  - everything before </header> (calculator UI), comments, scripts and styles;
  - links, cards and other non-text elements (their colour/spacing comes from these classes).

Older pipeline steps (interest_deep.py, savings_deep.py, loan_deep.py, ...) still emit `lead fs-6` inside their marker
blocks on every run, so this runs at the end of build_taxseason.sh. Idempotent; safe to re-run.
"""
import os, re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

PAGES = '''apy-calculator capital-gain-tax-calculator compound-interest-calculator fixed-deposit-fd-calculator index
inflation-calculator-india kvp-calculator lumpsum-calculator-online mahila-samman-savings-certificate-mssc-calculator
national-pension-system-nps-calculator national-savings-certificate-nsc-calculator post-office-monthly-income-scheme-calculator
post-office-monthly-income-scheme-mis-calculator post-office-time-deposit-td-calculator ppf-calculator
pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator pradhan-mantri-suraksha-bima-yojana-pmsby-calculator rd-calculator
sb-calculator scss-interest-rate-calculator senior-citizens-savings-scheme-scss-calculator sgb-calculator
simple-interest-calculator sovereign-gold-bond-calculator sukanya-samriddhi-yojana-ssy-calculator swp-calculator-online
systematic-investment-plan-sip-return-calculator tds-calculator terms-and-conditions'''.split()
# about-us / contact-us are left out: their page CSS styles `.lead` on purpose.

TAGS = ('p', 'ul', 'ol', 'li', 'table', 'tbody', 'td', 'address')
OPEN = re.compile(r'<(%s)\b([^>]*?)\bclass="([^"]*)"' % '|'.join(TAGS))
QUESTION = re.compile(r'<(p|h3)(?: class="fs-6")?>\s*(?:<strong>Q : </strong>)?[^<]*(?:<(?!/?(?:p|h3)\b)[^>]*>[^<]*)*\?\s*</\1>\s*$', re.S)


def protected(s):
    """(start, end) ranges that must keep `lead fs-6`."""
    r = [(0, max(s.find('</header>'), 0))]
    r += [(m.start(), m.end()) for m in re.finditer(r'<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>', s, re.S)]
    i = s.find('id="faqs"')
    if i < 0:
        i = s.find('id="faq"')
    if i >= 0:
        j = s.find('</section>', i)
        r.append((i, j if j > 0 else len(s)))
    return r


def tidy(s):
    zones = protected(s)
    out, last = [], 0
    for m in OPEN.finditer(s):
        cls = m.group(3).split()
        if 'lead' not in cls or 'fs-6' not in cls:
            continue
        if any(a <= m.start() < b for a, b in zones):
            continue
        if m.group(1) == 'p' and QUESTION.search(s[max(0, m.start() - 600):m.start()]):
            continue          # an answer after a question: FAQ-style pair, leave it
        rest = ' '.join(c for c in cls if c not in ('lead', 'fs-6'))
        attr = f'class="{rest}"' if rest else ''
        before = m.group(2) if rest else m.group(2).rstrip() + (' ' if m.group(2).strip() else '')
        new = f'<{m.group(1)}{before}{attr}'
        new = re.sub(r'\s+$', '', new) if not rest else new
        out.append(s[last:m.start()]); out.append(new); last = m.end()
    out.append(s[last:])
    return ''.join(out)


changed = 0
for slug in PAGES:
    f = slug + '.html'
    s = open(f, encoding='utf-8', newline='').read()
    t = tidy(s)
    if t != s:
        open(f, 'w', encoding='utf-8', newline='').write(t); changed += 1
print(f'plain_body_copy: {changed} page(s) updated')
