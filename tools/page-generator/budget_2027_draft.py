#!/usr/bin/env python3
"""DRAFT page: "Budget 2027: what changed for your income tax" in English, Hindi and Bengali. NOT PUBLISHED.

    cd tools/page-generator && python3 budget_2027_draft.py          # drafts/budget-2027.html, drafts/hi/..., drafts/bn/...
    cd tools/page-generator && python3 budget_2027_draft.py hi       # one language only
    cd tools/page-generator && ./budget_day.sh                       # Budget day: publish all three and wire them in

The page compares two rule sets of the same shape:
  BEFORE      = tax_rules.CURRENT  (FY 2026-27, what every calculator uses today)
  BUDGET_2027 = the rules announced on Budget day. Until then it is a copy of CURRENT, so the
                draft shows "no change" everywhere. Never fill it with guessed numbers.
Every sentence is in S (English, Hindi, Bengali); all three pages share the same tables and logic.

README: Budget-day steps (1 February 2027). Checklist with sources: docs/BUDGET-DAY.md
-----------------------------------------------------------------------------------------
 1. Edit BUDGET_2027 below with the announced values (slabs, std deduction, 87A rebate limit and
    maximum, cess, surcharge bands, 80C/80D/80CCD(1B)/24(b) limits). Set 'fy' to '2027-28' and 'ay' to
    '2028-29' and move the 'advance' dates one year on if the changes are for FY 2027-28. If the Budget
    is not presented on 1 February, change BUDGET_DATE (and run budget_day.sh with NG_DATE=that day).
 2. Check the drafts: python3 budget_2027_draft.py, open drafts/budget-2027.html, drafts/hi/budget-2027.html
    and drafts/bn/budget-2027.html and check every number against the Budget speech / Finance Bill.
    --publish (and budget_day.sh) refuse while BUDGET_2027 still equals CURRENT, and once CURRENT is no
    longer FY 2026-27 (BEFORE_FY).
 3. Publish:  cd tools/page-generator && ./budget_day.sh --verify      (NG_DATE defaults to 2027-02-01)
    It writes budget-2027.html, hi/budget-2027.html, bn/budget-2027.html (hreflang en/hi/bn + x-default),
    runs build_taxseason.sh three times (menus, theme, logo, PWA tags, share images via og_images.py;
    the third run must change nothing), and budget_wire.py in that pipeline adds the "What Budget 2027
    changed" card to tax-calculators.html and income-tax-calculator.html (en/hi/bn) and the three URLs to
    sitemap.xml, docs/url-map.txt, sitemap.html and src/llms.njk. It then runs node scripts/migrate-page.mjs
    on every changed page and, with --verify, npm run check, verify-migration, sync-faq-schema and
    check-pages. Re-running it is safe. It does not commit, and it does NOT touch the calculators.
    Not automated: the site-search entry in assets/js/theme.js (add by hand if wanted).
 4. Review git status / git diff, then commit and push.
 5. Switch the calculators to the new rules when they apply (normally from 1 April 2027, FY 2027-28;
    until then FY 2026-27 users still need the old rules): copy BUDGET_2027's values into
    tax_rules.CURRENT, then from the repo root
       python3 tools/page-generator/tax_apply.py        # tax-rules.js, calc-core.js fallback, pages, service worker
       python3 tools/page-generator/tax_apply.py        # second run must report 0 files changed
       node scripts/migrate-page.mjs <pages it lists>
    and fix by hand every line it lists under "Old values still quoted" (FAQs, examples, form labels,
    the FAQ JSON-LD in <head>, FY labels in titles). Bump VERSION in serviceWorker.js.
    After that, BEFORE = the new rules: budget_day.sh and --publish refuse (BEFORE_FY), so the published
    articles are never regenerated with a wrong "before" column. The calculator card then reads
    "uses the FY 2027-28 rules" by itself on the next pipeline run. To take the cards down, set
    SHOW_CARDS = False in budget_wire.py and rebuild.
 6. Verify: npm run check (ALL CLEAN), node scripts/verify-migration.mjs (0 failed), open the tax
    calculators at ₹7, 12, 12.75, 20 and 50 lakh in both regimes, and
       scripts/build-pages.sh _x && python3 scripts/check-pages.py _x && rm -rf _x
"""
import copy, os, sys

os.environ.setdefault('NG_DATE', '2027-02-01')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import base  # noqa: E402
import tax_rules  # noqa: E402
import tax_blocks as B  # noqa: E402

BEFORE = tax_rules.CURRENT
BEFORE_FY = '2026-27'        # the "before" column must be these rules: see README step 5
BUDGET_DATE = '2027-02-01'   # the day the Budget was presented (quoted on the page); change if it moves

# Placeholder: identical to CURRENT until the Budget is presented. Edit on Budget day (step 1).
BUDGET_2027 = copy.deepcopy(tax_rules.CURRENT)

SALARIES = [800000, 1200000, 1500000, 2000000, 3000000]
OLD_80D = 25000  # assumed health-insurance premium for the old-regime column (an example, not a limit)
LANGS = ('en', 'hi', 'bn')
SLUG = 'budget-2027'

# Every sentence of the page in English, Hindi and Bengali. {placeholders} are filled from the rules.
S = {
    # rule table
    'r_new_slabs': ('New regime slabs', 'नई व्यवस्था के स्लैब', 'নতুন ব্যবস্থার স্ল্যাব'),
    'r_new_std': ('New regime standard deduction', 'नई व्यवस्था में स्टैंडर्ड डिडक्शन', 'নতুন ব্যবস্থায় স্ট্যান্ডার্ড ডিডাকশন'),
    'r_new_87a': ('New regime 87A rebate', 'नई व्यवस्था में 87A रिबेट', 'নতুন ব্যবস্থায় 87A রিবেট'),
    'v_new_87a': ('up to {mx}; no tax up to {lim} of taxable income',
                  'ज़्यादा से ज़्यादा {mx}; {lim} तक की टैक्सेबल आय पर कोई टैक्स नहीं',
                  'সর্বোচ্চ {mx}; {lim} পর্যন্ত করযোগ্য আয়ে কোনো কর নেই'),
    'r_zero': ('Zero-tax salary (new regime)', 'कितनी सैलरी तक टैक्स शून्य (नई व्यवस्था)', 'কত মাইনে পর্যন্ত কর শূন্য (নতুন ব্যবস্থা)'),
    'r_old_slabs': ('Old regime slabs (below 60)', 'पुरानी व्यवस्था के स्लैब (60 से कम उम्र)', 'পুরনো ব্যবস্থার স্ল্যাব (বয়স 60-এর কম)'),
    'r_old_std': ('Old regime standard deduction', 'पुरानी व्यवस्था में स्टैंडर्ड डिडक्शन', 'পুরনো ব্যবস্থায় স্ট্যান্ডার্ড ডিডাকশন'),
    'r_old_87a': ('Old regime 87A rebate', 'पुरानी व्यवस्था में 87A रिबेट', 'পুরনো ব্যবস্থায় 87A রিবেট'),
    'v_old_87a': ('up to {mx}; no tax up to {lim}', 'ज़्यादा से ज़्यादा {mx}; {lim} तक कोई टैक्स नहीं',
                  'সর্বোচ্চ {mx}; {lim} পর্যন্ত কোনো কর নেই'),
    'r_cess': ('Health and education cess', 'हेल्थ और एजुकेशन सेस', 'স্বাস্থ্য ও শিক্ষা সেস'),
    'r_sur_new': ('Surcharge, new regime', 'सरचार्ज, नई व्यवस्था', 'সারচার্জ, নতুন ব্যবস্থা'),
    'r_sur_old': ('Surcharge, old regime', 'सरचार्ज, पुरानी व्यवस्था', 'সারচার্জ, পুরনো ব্যবস্থা'),
    'v_sur': ('{p} above {a}', '{a} से ऊपर {p}', '{a}-এর বেশি আয়ে {p}'),
    'r_80c': ('Section 80C', 'धारा 80C', 'ধারা 80C'),
    'r_80d': ('Section 80D (self / parents, below 60)', 'धारा 80D (ख़ुद / माता-पिता, 60 से कम)', 'ধারা 80D (নিজে / বাবা-মা, 60-এর কম)'),
    'r_80d_sr': ('Section 80D (60+)', 'धारा 80D (60+)', 'ধারা 80D (60+)'),
    'r_nps': ('NPS 80CCD(1B)', 'NPS 80CCD(1B)', 'NPS 80CCD(1B)'),
    'r_24b': ('Home-loan interest 24(b)', 'होम लोन का ब्याज 24(b)', 'হোম লোনের সুদ 24(b)'),
    'r_adv': ('Advance tax instalments', 'एडवांस टैक्स की किस्तें', 'অ্যাডভান্স ট্যাক্সের কিস্তি'),
    'v_adv': ('{p} by {d}', '{d} तक {p}', '{d}-এর মধ্যে {p}'),
    # slab text
    'upto': ('up to {a}', '{a} तक', '{a} পর্যন্ত'),
    'above': ('above {a}', '{a} से ऊपर', '{a}-এর বেশি'),
    'nil': ('nil', 'शून्य', 'শূন্য'),
    # tables
    'h_changed': ('What changed', 'क्या बदला', 'কী বদলাল'),
    'th_rule': ('Rule', 'नियम', 'নিয়ম'),
    'th_before': ('FY {fy} (before)', 'FY {fy} (पहले)', 'FY {fy} (আগে)'),
    'th_after_fy': ('After Budget 2027 (FY {fy})', 'बजट 2027 के बाद (FY {fy})', 'বাজেট 2027-এর পরে (FY {fy})'),
    'no_change_cell': ('No change', 'कोई बदलाव नहीं', 'কোনো বদল নেই'),
    'h_salary': ('Tax on your salary: {r}, before and after', 'आपकी सैलरी पर टैक्स: {r}, पहले और बाद में',
                 'আপনার মাইনেতে কর: {r}, আগে ও পরে'),
    'reg_new': ('new regime', 'नई व्यवस्था', 'নতুন ব্যবস্থা'),
    'reg_old': ('old regime', 'पुरानी व्यवस्था', 'পুরনো ব্যবস্থা'),
    'th_salary': ('Salary', 'सैलरी', 'মাইনে'),
    'th_fy': ('FY {fy}', 'FY {fy}', 'FY {fy}'),
    'th_after': ('After Budget 2027', 'बजट 2027 के बाद', 'বাজেট 2027-এর পরে'),
    'th_change': ('Change', 'फ़र्क़', 'পার্থক্য'),
    'note_new': ('Salaried, below 60, standard deduction only.', 'वेतनभोगी, उम्र 60 से कम, सिर्फ़ स्टैंडर्ड डिडक्शन।',
                 'চাকরিজীবী, বয়স 60-এর কম, শুধু স্ট্যান্ডার্ড ডিডাকশন।'),
    'note_old': ('Salaried, below 60, standard deduction, full 80C and {d} of 80D.',
                 'वेतनभोगी, उम्र 60 से कम, स्टैंडर्ड डिडक्शन, पूरा 80C और {d} का 80D।',
                 'চাকরিজীবী, বয়স 60-এর কম, স্ট্যান্ডার্ড ডিডাকশন, পুরো 80C আর 80D-তে {d}।'),
    'note_cess': ('Tax includes surcharge and {c} cess.', 'टैक्स में सरचार्ज और {c} सेस जुड़ा है।',
                  'করের মধ্যে সারচার্জ আর {c} সেস ধরা আছে।'),
    'ch_none': ('no change', 'कोई बदलाव नहीं', 'কোনো বদল নেই'),
    'ch_less': ('saves {a}', '{a} की बचत', '{a} কম'),
    'ch_more': ('costs {a} more', '{a} ज़्यादा', '{a} বেশি'),
    # who gains
    'h_gains': ('Who gains', 'किसे फ़ायदा होगा', 'কার লাভ'),
    'in_new': ('in the new regime', 'नई व्यवस्था में', 'নতুন ব্যবস্থায়'),
    'in_old': ('in the old regime', 'पुरानी व्यवस्था में', 'পুরনো ব্যবস্থায়'),
    'gain_less': ('At {g} {r} you pay {a} less a year ({m} a month).',
                  '{g} की सैलरी पर {r} आप साल में {a} कम टैक्स देंगे (महीने में {m})।',
                  '{g} মাইনেতে {r} বছরে {a} কম কর দেবেন (মাসে {m})।'),
    'gain_more': ('At {g} {r} you pay {a} more a year.',
                  '{g} की सैलरी पर {r} आप साल में {a} ज़्यादा टैक्स देंगे।',
                  '{g} মাইনেতে {r} বছরে {a} বেশি কর দেবেন।'),
    'be': ('At {g} the old regime now needs {b} of deductions to match the new one (it was {a}).',
           '{g} पर पुरानी व्यवस्था को नई के बराबर लाने के लिए अब {b} की कटौतियाँ चाहिए (पहले {a} चाहिए थीं)।',
           '{g}-এ পুরনো ব্যবস্থাকে নতুনের সমান করতে এখন {b} ছাড় লাগবে (আগে লাগত {a})।'),
    'na': ('n/a', 'लागू नहीं', 'প্রযোজ্য নয়'),
    'nothing': ('Nothing changes for salaried people at these incomes: the slabs, rebate, standard '
                'deduction and deduction limits are the same as before.',
                'इन आय वाले वेतनभोगियों के लिए कुछ नहीं बदला: स्लैब, रिबेट, स्टैंडर्ड डिडक्शन और '
                'कटौतियों की सीमाएँ पहले जैसी ही हैं।',
                'এই আয়ের চাকরিজীবীদের জন্য কিছুই বদলায়নি: স্ল্যাব, রিবেট, স্ট্যান্ডার্ড ডিডাকশন আর '
                'ছাড়ের সীমা আগের মতোই আছে।'),
    'h_own': ('Work out your own tax', 'अपना टैक्स ख़ुद निकालें', 'নিজের কর নিজেই হিসাব করুন'),
    'draft': ('DRAFT: the Budget 2027 values have not been entered yet, so this page shows no changes.',
              'ड्राफ़्ट: बजट 2027 के आँकड़े अभी भरे नहीं गए हैं, इसलिए इस पेज पर कोई बदलाव नहीं दिखता।',
              'খসড়া: বাজেট 2027-এর সংখ্যা এখনও বসানো হয়নি, তাই এই পাতায় কোনো বদল দেখা যাচ্ছে না।'),
    # page
    'title': ('Budget 2027 Income Tax Changes: Old vs New Slabs, Tax on Your Salary | Nivesguru',
              'बजट 2027 में इनकम टैक्स के बदलाव: पुराने बनाम नए स्लैब, आपकी सैलरी पर टैक्स | Nivesguru',
              'বাজেট 2027-এ আয়করের বদল: পুরনো বনাম নতুন স্ল্যাব, আপনার মাইনেতে কর | Nivesguru'),
    'description': ('What Budget 2027 changed for your income tax: slabs, 87A rebate, standard deduction and 80C/80D limits, '
                    'with tax on ₹8–30 lakh salaries before and after, in both regimes.',
                    'बजट 2027 ने आपके इनकम टैक्स में क्या बदला: स्लैब, 87A रिबेट, स्टैंडर्ड डिडक्शन और 80C/80D की सीमा, '
                    'साथ में ₹8–30 लाख की सैलरी पर दोनों व्यवस्थाओं में पहले और बाद का टैक्स।',
                    'বাজেট 2027 আপনার আয়করে কী বদলাল: স্ল্যাব, 87A রিবেট, স্ট্যান্ডার্ড ডিডাকশন আর 80C/80D-র সীমা, '
                    'সঙ্গে ₹8–30 লাখ মাইনেতে দুই ব্যবস্থায় আগের ও পরের কর।'),
    'app_name': ('Budget 2027 income tax changes', 'बजट 2027: इनकम टैक्स के बदलाव', 'বাজেট 2027: আয়করের বদল'),
    'h1': ('Budget 2027: what changed for your income tax', 'बजट 2027: आपके इनकम टैक्स में क्या बदला',
           'বাজেট 2027: আপনার আয়করে কী বদলাল'),
    'crumb': ('Budget 2027 income tax', 'बजट 2027 इनकम टैक्स', 'বাজেট 2027 আয়কর'),
    'tagline': ('FY {fy} vs Budget 2027 · new and old regime · tax on ₹8–30 lakh',
                'FY {fy} बनाम बजट 2027 · नई और पुरानी व्यवस्था · ₹8–30 लाख पर टैक्स',
                'FY {fy} বনাম বাজেট 2027 · নতুন ও পুরনো ব্যবস্থা · ₹8–30 লাখে কর'),
    'basis': ('Before: {basis}. After: Budget 2027 as presented on {d}',
              'पहले: FY {fy} के नियम। बाद में: {d} को पेश बजट 2027',
              'আগে: FY {fy}-এর নিয়ম। পরে: {d}-এ পেশ হওয়া বাজেট 2027'),
    'kpi_zero': ('Zero-tax salary, new regime:', 'नई व्यवस्था में टैक्स-फ़्री सैलरी:', 'নতুন ব্যবস্থায় করমুক্ত মাইনে:'),
    'kpi_std': ('Standard deduction:', 'स्टैंडर्ड डिडक्शन:', 'স্ট্যান্ডার্ড ডিডাকশন:'),
    'faq1_q': ('When do the Budget 2027 income tax changes apply?', 'बजट 2027 के इनकम टैक्स बदलाव कब से लागू होंगे?',
               'বাজেট 2027-এর আয়করের বদল কবে থেকে চালু হবে?'),
    'faq1_a': ('Changes to slabs, rebate and deductions normally apply from 1 April 2027, to income of FY 2027-28, once the '
               'Finance Bill is passed. Tax for FY 2026-27 (the year ending 31 March 2027) uses the earlier rules.',
               'स्लैब, रिबेट और कटौतियों के बदलाव आम तौर पर फ़ाइनेंस बिल पास होने के बाद 1 अप्रैल 2027 से, यानी FY 2027-28 की '
               'आय पर लागू होते हैं। FY 2026-27 (31 मार्च 2027 को ख़त्म होने वाला साल) का टैक्स पहले वाले नियमों से ही लगेगा।',
               'স্ল্যাব, রিবেট আর ছাড়ের বদল সাধারণত ফিনান্স বিল পাস হওয়ার পর 1 এপ্রিল 2027 থেকে, অর্থাৎ FY 2027-28-এর আয়ে '
               'চালু হয়। FY 2026-27-এর (যে বছর 31 মার্চ 2027-এ শেষ হচ্ছে) কর আগের নিয়মেই হবে।'),
    'faq2_q': ('Should I switch tax regime after the Budget?', 'क्या बजट के बाद मुझे टैक्स व्यवस्था बदलनी चाहिए?',
               'বাজেটের পরে কি কর ব্যবস্থা বদলানো উচিত?'),
    'faq2_a': ('Compare both regimes with your own salary and deductions in the old vs new regime calculator. Salaried '
               'people can choose the regime every year.',
               'अपनी सैलरी और कटौतियाँ डालकर पुरानी बनाम नई व्यवस्था कैलकुलेटर में दोनों की तुलना कर लें। वेतनभोगी हर साल '
               'अपनी व्यवस्था चुन सकते हैं।',
               'নিজের মাইনে আর ছাড় বসিয়ে পুরনো বনাম নতুন ব্যবস্থা ক্যালকুলেটরে দুটো মিলিয়ে দেখুন। চাকরিজীবীরা প্রতি বছর '
               'ব্যবস্থা বেছে নিতে পারেন।'),
}

# "Work out your own tax" links: (slug, English, Hindi, Bengali)
LINKS = [
    ('income-tax-calculator', 'Income tax calculator', 'इनकम टैक्स कैलकुलेटर', 'আয়কর ক্যালকুলেটর'),
    ('old-vs-new-tax-regime-calculator', 'Old vs new regime calculator', 'पुरानी बनाम नई व्यवस्था कैलकुलेटर',
     'পুরনো বনাম নতুন ব্যবস্থা ক্যালকুলেটর'),
    ('80c-tax-saving-calculator', '80C tax-saving planner', '80C टैक्स बचत प्लानर', '80C কর সাশ্রয় প্ল্যানার'),
    ('advance-tax-calculator', 'Advance tax calculator', 'एडवांस टैक्स कैलकुलेटर', 'অ্যাডভান্স ট্যাক্স ক্যালকুলেটর'),
    ('salary-calculator', 'In-hand salary calculator', 'इन-हैंड सैलरी कैलकुलेटर', 'ইন-হ্যান্ড মাইনের ক্যালকুলেটর'),
    ('tds-calculator', 'TDS calculator', 'TDS कैलकुलेटर', 'TDS ক্যালকুলেটর'),
]


def t(lang, key, **kw):
    return S[key][LANGS.index(lang)].format(**kw)


def href(lang, slug):
    return slug if lang == 'en' else f'/{lang}/{slug}'


def slabs_text(rules, regime, lang='en'):
    rows, lo = [], 0
    pairs = B.new_slabs(rules) if regime == 'new' else B.old_slabs(rules)
    for hi, r in pairs:
        band = (t(lang, 'upto', a=B.lakh(hi, lang)) if lo == 0 else
                (t(lang, 'above', a=B.lakh(lo, lang)) if hi == B.INF else f'{B.lakh(lo, lang)}–{B.lakh(hi, lang)}'))
        rows.append(f'{band}: {B.pct(r) if r else t(lang, "nil")}')
        lo = hi
    return '; '.join(rows)


def surcharge_text(rules, col, lang='en'):
    return ', '.join(t(lang, 'v_sur', p=B.pct(b[col]), a=B.lakh(b[0], lang)) for b in rules['surcharge'])


def items(rules, lang='en'):
    N, O, L = rules['new'], rules['old'], rules['limits']
    return [
        (t(lang, 'r_new_slabs'), slabs_text(rules, 'new', lang)),
        (t(lang, 'r_new_std'), B.inr(N['std_deduction'])),
        (t(lang, 'r_new_87a'), t(lang, 'v_new_87a', mx=B.inr(N['rebate_max']), lim=B.lakh(N['rebate_limit'], lang))),
        (t(lang, 'r_zero'), B.lakh(N['rebate_limit'] + N['std_deduction'], lang)),
        (t(lang, 'r_old_slabs'), slabs_text(rules, 'old', lang)),
        (t(lang, 'r_old_std'), B.inr(O['std_deduction'])),
        (t(lang, 'r_old_87a'), t(lang, 'v_old_87a', mx=B.inr(O['rebate_max']), lim=B.lakh(O['rebate_limit'], lang))),
        (t(lang, 'r_cess'), B.pct(rules['cess'])),
        (t(lang, 'r_sur_new'), surcharge_text(rules, 1, lang)),
        (t(lang, 'r_sur_old'), surcharge_text(rules, 2, lang)),
        (t(lang, 'r_80c'), B.inr(L['c80'])),
        (t(lang, 'r_80d'), f'{B.inr(L["d80_self"])} / {B.inr(L["d80_parents"])}'),
        (t(lang, 'r_80d_sr'), B.inr(L['d80_self_senior'])),
        (t(lang, 'r_nps'), B.inr(L['ccd1b'])),
        (t(lang, 'r_24b'), B.inr(L['home_loan'])),
        (t(lang, 'r_adv'), ' · '.join(t(lang, 'v_adv', p=B.pct(p), d=B.date_text(d, lang)) for d, p in
                                      zip(rules['advance']['due'], rules['advance']['pct']))),
    ]


def tax(rules, regime, g):
    if regime == 'new':
        return B.compute_tax(rules, 'new', gross=g)['total']
    return B.compute_tax(rules, 'old', gross=g, ded80C=rules['limits']['c80'], ded80D=OLD_80D)['total']


def change(a, b, lang='en'):
    d = b - a
    return t(lang, 'ch_none') if d == 0 else (t(lang, 'ch_less', a=B.inr(-d)) if d < 0 else t(lang, 'ch_more', a=B.inr(d)))


def content(before, after, lang='en'):
    fyb, fya = before['fy'], after['fy']
    same = before == after
    out = []
    out.append(f'''                    <h2>{t(lang, 'h_changed')}</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>{t(lang, 'th_rule')}</th><th>{t(lang, 'th_before', fy=fyb)}</th><th>{t(lang, 'th_after_fy', fy=fya)}</th></tr></thead>
                        <tbody>''')
    for (k, a), (_, b) in zip(items(before, lang), items(after, lang)):
        mark = '' if a == b else ' class="table-warning"'
        out.append(f'                            <tr{mark}><td>{k}</td><td>{a}</td><td>{b if a != b else t(lang, "no_change_cell")}</td></tr>')
    out.append('''                        </tbody>
                    </table></div>''')

    for regime, note in (('new', t(lang, 'note_new')), ('old', t(lang, 'note_old', d=B.inr(OLD_80D)))):
        out.append(f'''
                    <h2>{t(lang, 'h_salary', r=t(lang, 'reg_' + regime))}</h2>
                    <div class="table-responsive"><table class="table table-bordered">
                        <thead><tr><th>{t(lang, 'th_salary')}</th><th>{t(lang, 'th_fy', fy=fyb)}</th><th>{t(lang, 'th_after')}</th><th>{t(lang, 'th_change')}</th></tr></thead>
                        <tbody>''')
        for g in SALARIES:
            a, b = tax(before, regime, g), tax(after, regime, g)
            out.append(f'                            <tr><td>{B.lakh(g, lang)}</td><td>{B.inr(a)}</td><td>{B.inr(b)}</td><td>{change(a, b, lang)}</td></tr>')
        out.append(f'''                        </tbody>
                    </table></div>
                    <p class="small">{note} {t(lang, 'note_cess', c=B.pct(after["cess"]))}</p>''')

    gains = []
    for g in SALARIES:
        for regime in ('new', 'old'):
            d = tax(before, regime, g) - tax(after, regime, g)
            r = t(lang, 'in_' + regime)
            if d > 0:
                gains.append(f'<li>{t(lang, "gain_less", g=B.lakh(g, lang), r=r, a=B.inr(d), m=B.inr(d / 12))}</li>')
            elif d < 0:
                gains.append(f'<li>{t(lang, "gain_more", g=B.lakh(g, lang), r=r, a=B.inr(-d))}</li>')
    be = []
    for g in (1500000, 2000000):
        a, b = B.break_even(before, g, exact=True)[1], B.break_even(after, g, exact=True)[1]
        if a != b:
            be.append(f'<li>{t(lang, "be", g=B.lakh(g, lang), b=B.inr(b) if b else t(lang, "na"), a=B.inr(a) if a else t(lang, "na"))}</li>')
    out.append(f'''
                    <h2>{t(lang, 'h_gains')}</h2>''')
    if gains or be:
        out.append('                    <ul>\n' + '\n'.join('                        ' + x for x in gains + be) + '\n                    </ul>')
    else:
        out.append(f'                    <p>{t(lang, "nothing")}</p>')
    i = LANGS.index(lang) + 1
    a = [f'<a href="{href(lang, x[0])}">{x[i]}</a>' for x in LINKS]
    out.append(f'''
                    <h2>{t(lang, 'h_own')}</h2>
                    <p>{' · '.join(a[:2])} ·
                        {' · '.join(a[2:4])} ·
                        {' · '.join(a[4:])}</p>''')
    if same:
        out.insert(0, f'                    <div class="alert alert-warning">{t(lang, "draft")}</div>')
    return '\n'.join(out) + '\n'


def build(before=BEFORE, after=BUDGET_2027, lang='en'):
    zero_b = before['new']['rebate_limit'] + before['new']['std_deduction']
    zero_a = after['new']['rebate_limit'] + after['new']['std_deduction']
    return dict(
        lang=lang, alternates=list(LANGS), slug=SLUG, image='https://nivesguru.in/res/meta/income-tax-calculator.png',
        title=t(lang, 'title'), description=t(lang, 'description'), app_name=t(lang, 'app_name'), h1=t(lang, 'h1'),
        crumb=t(lang, 'crumb'), tagline=t(lang, 'tagline', fy=before['fy']),
        basis=t(lang, 'basis', basis=before['basis'], fy=before['fy'], d=B.date_text(BUDGET_DATE, lang)),
        app_html=f'''                        <div class="card shadow border-0"><div class="card-body p-4">
                            <p class="mb-1"><b>{t(lang, 'kpi_zero')}</b> {B.lakh(zero_b, lang)} → {B.lakh(zero_a, lang)}</p>
                            <p class="mb-0"><b>{t(lang, 'kpi_std')}</b> {B.inr(before["new"]["std_deduction"])} → {B.inr(after["new"]["std_deduction"])}</p>
                        </div></div>''',
        content=content(before, after, lang),
        faqs=[(t(lang, 'faq1_q'), t(lang, 'faq1_a')), (t(lang, 'faq2_q'), t(lang, 'faq2_a'))])


def check_publish(before=BEFORE, after=BUDGET_2027):
    """Why --publish must refuse, or None. Also used by budget_day.sh."""
    if after == before:
        return 'BUDGET_2027 still equals tax_rules.CURRENT: enter the Budget values before publishing.'
    if before['fy'] != BEFORE_FY:
        return (f'tax_rules.CURRENT is for FY {before["fy"]}, not FY {BEFORE_FY}: the calculators have already been '
                'switched to the new rules, so the "before" column would be wrong. Do not regenerate budget-2027.html '
                '(see README step 5).')
    return None


def write(langs=LANGS, publish=False):
    out_dir = os.path.abspath(os.path.join(HERE, '..', '..')) if publish else os.path.join(HERE, 'drafts')
    saved = base.REPO
    base.REPO = out_dir          # base.page() writes {REPO}/{lang/}{slug}.html
    written = []
    try:
        for lang in langs:
            os.makedirs(out_dir if lang == 'en' else os.path.join(out_dir, lang), exist_ok=True)
            base.page(build(lang=lang))
            written.append(os.path.join(out_dir, ('' if lang == 'en' else lang + '/') + SLUG + '.html'))
    finally:
        base.REPO = saved
    return written


if __name__ == '__main__':
    publish = '--publish' in sys.argv
    langs = [a for a in sys.argv[1:] if a in LANGS] or list(LANGS)
    if publish:
        why = check_publish()
        if why:
            sys.exit(why)
    for f in write(langs, publish):
        print('wrote', os.path.relpath(f))
