"""Shared data and labels for the government-schemes section (p_schemes.py, schemes_validate.py, schemes_wire.py).

Data: one JSON file per scheme in schemes_data/central/<slug>.json (Government of India) or
schemes_data/states/<state-key>/<slug>.json (a state or UT government; the folder is the scheme's `state`). The file format is documented in schemes_data/README.md.

Text fields are English at the top level (`benefits`) with the Hindi and Bengali versions in the same file under the
same name plus a language suffix (`benefits_hi`, `benefits_bn`); names use name_en / name_hi / name_bn. `text(d, f, lang)`
reads one.
"""
import glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
DATA = os.path.join(HERE, 'schemes_data')
LANGS = ('en', 'hi', 'bn')
SITE = 'https://nivesguru.in/'

PAGE_SUFFIX = '-scheme-guide'            # /atal-pension-yojana-scheme-guide (flat URL, see schemes_data/README.md)
HUB = 'government-schemes'
FINDER = 'scheme-finder'
STATE_HUB_SUFFIX = '-government-schemes'  # /west-bengal-government-schemes: one hub per state that has a state scheme

# Text fields, in page order. Lists of plain-text strings, except how_to_apply ({"online": [...], "offline": [...]})
# and faqs ([{"q": ..., "a": ...}]). A string is accepted where a list is expected (status_check, helpline).
LIST_FIELDS = ('benefits', 'eligibility', 'exclusions', 'documents', 'status_check', 'helpline')
TEXT_FIELDS = ('summary', 'ministry') + LIST_FIELDS + ('how_to_apply', 'faqs')
OPTIONAL_TEXT = ('finder_note',)

CATEGORIES = {  # key (as written in the JSON, the plan's wording) -> (en, hi, bn)
    'social security': ('Social security & insurance', 'सामाजिक सुरक्षा और बीमा', 'সামাজিক সুরক্ষা ও বিমা'),
    'health': ('Health', 'स्वास्थ्य', 'স্বাস্থ্য'),
    'housing': ('Housing', 'आवास', 'আবাসন'),
    'agriculture': ('Farming', 'खेती-किसानी', 'কৃষি'),
    'women and girls': ('Women & girls', 'महिलाएँ और बेटियाँ', 'মহিলা ও মেয়েরা'),
    'children and education': ('Children & education', 'बच्चे और पढ़ाई', 'শিশু ও পড়াশোনা'),
    'employment and business': ('Jobs & business', 'रोज़गार और कारोबार', 'কাজ ও ব্যবসা'),
    'pension': ('Pension', 'पेंशन', 'পেনশন'),
    'food': ('Food & ration', 'भोजन और राशन', 'খাদ্য ও রেশন'),
    'energy': ('Energy & fuel', 'ऊर्जा और ईंधन', 'বিদ্যুৎ ও জ্বালানি'),
    'savings': ('Savings', 'बचत', 'সঞ্চয়'),
    'disability': ('Disability', 'दिव्यांगता', 'প্রতিবন্ধিতা'),
    'minorities': ('Minorities', 'अल्पसंख्यक', 'সংখ্যালঘু'),
    'others': ('Others', 'अन्य', 'অন্যান্য'),
}
AUDIENCES = {  # "who it's for" filter chips on the hub
    'all': ('Everyone', 'सभी के लिए', 'সবার জন্য'),
    'women': ('Women', 'महिलाएँ', 'মহিলা'),
    'girls': ('Girls', 'बेटियाँ', 'মেয়েরা'),
    'children': ('Children', 'बच्चे', 'শিশু'),
    'students': ('Students', 'छात्र', 'ছাত্রছাত্রী'),
    'farmers': ('Farmers', 'किसान', 'কৃষক'),
    'workers': ('Workers', 'कामगार', 'শ্রমিক'),
    'seniors': ('Senior citizens', 'वरिष्ठ नागरिक', 'প্রবীণ নাগরিক'),
    'disability': ('People with disability', 'दिव्यांगजन', 'প্রতিবন্ধী মানুষ'),
    'families': ('Families', 'परिवार', 'পরিবার'),
}
OCCUPATIONS = {  # scheme finder; 'any' in a scheme's finder.occupation means open to all
    'farmer': ('Farmer', 'किसान', 'কৃষক'),
    'worker': ('Worker (unorganised sector)', 'असंगठित क्षेत्र का कामगार', 'অসংগঠিত ক্ষেত্রের শ্রমিক'),
    'salaried': ('Salaried', 'नौकरीपेशा (वेतन वाले)', 'চাকরিজীবী (বেতনভোগী)'),
    'self-employed': ('Self-employed / small business', 'स्वरोज़गार / छोटा कारोबार', 'স্বনিযুক্ত / ছোট ব্যবসা'),
    'student': ('Student', 'छात्र / छात्रा', 'ছাত্র / ছাত্রী'),
    'homemaker': ('Homemaker', 'गृहिणी / घर सँभालने वाले', 'গৃহিণী / সংসার সামলান'),
    'senior': ('Senior citizen / retired', 'वरिष्ठ नागरिक / रिटायर', 'প্রবীণ নাগরিক / অবসরপ্রাপ্ত'),
    'disability': ('Person with disability', 'दिव्यांग व्यक्ति', 'প্রতিবন্ধী ব্যক্তি'),
}
# Free-text occupations the research notes use, mapped to the keys above (anything else fails validation).
OCC_SYNONYMS = {
    'any non-taxpayer': 'any', 'anyone': 'any', 'all': 'any',
    'unorganised worker': 'worker', 'unorganized worker': 'worker', 'street vendor': 'worker', 'domestic worker': 'worker',
    'construction worker': 'worker', 'agricultural labourer': 'worker', 'labourer': 'worker', 'gig worker': 'worker',
    'fisher': 'farmer', 'fisherman': 'farmer', 'animal husbandry': 'farmer', 'dairy farmer': 'farmer',
    'artisan': 'self-employed', 'small business': 'self-employed', 'entrepreneur': 'self-employed', 'shopkeeper': 'self-employed',
    'retired': 'senior', 'senior citizen': 'senior', 'person with disability': 'disability',
}
AGE_BANDS = [  # key, low, high (inclusive), labels
    ('u18', 0, 17, ('Below 18', '18 से कम', '18-র কম')),
    ('18-25', 18, 25, ('18 to 25', '18 से 25', '18 থেকে 25')),
    ('26-40', 26, 40, ('26 to 40', '26 से 40', '26 থেকে 40')),
    ('41-50', 41, 50, ('41 to 50', '41 से 50', '41 থেকে 50')),
    ('51-59', 51, 59, ('51 to 59', '51 से 59', '51 থেকে 59')),
    ('60-70', 60, 70, ('60 to 70', '60 से 70', '60 থেকে 70')),
    ('71+', 71, 120, ('71 or above', '71 या उससे ज़्यादा', '71 বা তার বেশি')),
]
INCOME_BANDS = [  # annual family income, key, low, high (rupees)
    ('i1', 0, 100000, ('Up to ₹1 lakh', '₹1 लाख तक', '₹1 লাখ পর্যন্ত')),
    ('i2', 100000, 250000, ('₹1 lakh to ₹2.5 lakh', '₹1 लाख से ₹2.5 लाख', '₹1 লাখ থেকে ₹2.5 লাখ')),
    ('i3', 250000, 500000, ('₹2.5 lakh to ₹5 lakh', '₹2.5 लाख से ₹5 लाख', '₹2.5 লাখ থেকে ₹5 লাখ')),
    ('i4', 500000, 1000000, ('₹5 lakh to ₹10 lakh', '₹5 लाख से ₹10 लाख', '₹5 লাখ থেকে ₹10 লাখ')),
    ('i5', 1000000, None, ('Above ₹10 lakh', '₹10 लाख से ज़्यादा', '₹10 লাখের বেশি')),
]
GENDERS = {'female': ('Female', 'महिला', 'মহিলা'), 'male': ('Male', 'पुरुष', 'পুরুষ'),
           'transgender': ('Transgender', 'ट्रांसजेंडर', 'রূপান্তরকামী')}
RESIDENCE = {'rural': ('Village (rural)', 'गाँव (ग्रामीण)', 'গ্রাম'), 'urban': ('Town or city (urban)', 'शहर या क़स्बा (शहरी)', 'শহর বা মফস্বল')}
STATES = [  # all 28 states and 8 union territories: key, en, hi, bn
    ('andhra-pradesh', 'Andhra Pradesh', 'आंध्र प्रदेश', 'অন্ধ্রপ্রদেশ'),
    ('arunachal-pradesh', 'Arunachal Pradesh', 'अरुणाचल प्रदेश', 'অরুণাচলপ্রদেশ'),
    ('assam', 'Assam', 'असम', 'অসম'),
    ('bihar', 'Bihar', 'बिहार', 'বিহার'),
    ('chhattisgarh', 'Chhattisgarh', 'छत्तीसगढ़', 'ছত্তিশগড়'),
    ('goa', 'Goa', 'गोवा', 'গোয়া'),
    ('gujarat', 'Gujarat', 'गुजरात', 'গুজরাট'),
    ('haryana', 'Haryana', 'हरियाणा', 'হরিয়ানা'),
    ('himachal-pradesh', 'Himachal Pradesh', 'हिमाचल प्रदेश', 'হিমাচলপ্রদেশ'),
    ('jharkhand', 'Jharkhand', 'झारखंड', 'ঝাড়খণ্ড'),
    ('karnataka', 'Karnataka', 'कर्नाटक', 'কর্ণাটক'),
    ('kerala', 'Kerala', 'केरल', 'কেরালা'),
    ('madhya-pradesh', 'Madhya Pradesh', 'मध्य प्रदेश', 'মধ্যপ্রদেশ'),
    ('maharashtra', 'Maharashtra', 'महाराष्ट्र', 'মহারাষ্ট্র'),
    ('manipur', 'Manipur', 'मणिपुर', 'মণিপুর'),
    ('meghalaya', 'Meghalaya', 'मेघालय', 'মেঘালয়'),
    ('mizoram', 'Mizoram', 'मिज़ोरम', 'মিজোরাম'),
    ('nagaland', 'Nagaland', 'नगालैंड', 'নাগাল্যান্ড'),
    ('odisha', 'Odisha', 'ओडिशा', 'ওড়িশা'),
    ('punjab', 'Punjab', 'पंजाब', 'পাঞ্জাব'),
    ('rajasthan', 'Rajasthan', 'राजस्थान', 'রাজস্থান'),
    ('sikkim', 'Sikkim', 'सिक्किम', 'সিকিম'),
    ('tamil-nadu', 'Tamil Nadu', 'तमिलनाडु', 'তামিলনাড়ু'),
    ('telangana', 'Telangana', 'तेलंगाना', 'তেলেঙ্গানা'),
    ('tripura', 'Tripura', 'त्रिपुरा', 'ত্রিপুরা'),
    ('uttar-pradesh', 'Uttar Pradesh', 'उत्तर प्रदेश', 'উত্তরপ্রদেশ'),
    ('uttarakhand', 'Uttarakhand', 'उत्तराखंड', 'উত্তরাখণ্ড'),
    ('west-bengal', 'West Bengal', 'पश्चिम बंगाल', 'পশ্চিমবঙ্গ'),
    ('andaman-nicobar', 'Andaman and Nicobar Islands', 'अंडमान और निकोबार द्वीप समूह', 'আন্দামান ও নিকোবর দ্বীপপুঞ্জ'),
    ('chandigarh', 'Chandigarh', 'चंडीगढ़', 'চণ্ডীগড়'),
    ('dnh-dd', 'Dadra and Nagar Haveli and Daman and Diu', 'दादरा और नगर हवेली और दमन और दीव', 'দাদরা ও নগর হাভেলি এবং দমন ও দিউ'),
    ('delhi', 'Delhi', 'दिल्ली', 'দিল্লি'),
    ('jammu-kashmir', 'Jammu and Kashmir', 'जम्मू और कश्मीर', 'জম্মু ও কাশ্মীর'),
    ('ladakh', 'Ladakh', 'लद्दाख', 'লাদাখ'),
    ('lakshadweep', 'Lakshadweep', 'लक्षद्वीप', 'লাক্ষাদ্বীপ'),
    ('puducherry', 'Puducherry', 'पुडुचेरी', 'পুদুচেরি'),
]
STATE_KEYS = {s[0] for s in STATES}
STATE_NAMES = {s[0]: s[1:] for s in STATES}  # key -> (en, hi, bn)
CONFIDENCE = {
    'verified': ('Verified against the official source', 'आधिकारिक स्रोत से मिलाया गया', 'সরকারি সূত্রের সঙ্গে মেলানো'),
    'partly verified': ('Partly verified: confirm the details on the official site before you apply',
                        'आंशिक रूप से मिलाया गया: आवेदन से पहले आधिकारिक साइट पर जानकारी पक्की कर लें',
                        'আংশিকভাবে মেলানো: আবেদনের আগে সরকারি সাইটে তথ্য মিলিয়ে নিন'),
    'to be confirmed': ('To be confirmed: some details may have changed; check the official site',
                        'पुष्टि बाक़ी: कुछ बातें बदल चुकी हो सकती हैं; आधिकारिक साइट देखें',
                        'যাচাই বাকি: কিছু তথ্য বদলে থাকতে পারে; সরকারি সাইট দেখুন'),
}
MONTHS = {
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    'hi': ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
    'bn': ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর'],
}


def li(lang):
    return LANGS.index(lang)


def date_text(iso, lang):
    y, m, d = (int(x) for x in iso.split('-'))
    return f'{d} {MONTHS[lang][m - 1]} {y}'


def text(d, field, lang):
    """A text field in one language: English at `field`, Hindi at `field_hi`, Bengali at `field_bn`."""
    if field == 'name':
        return d.get('name_' + lang)
    return d.get(field if lang == 'en' else f'{field}_{lang}')


def as_list(v):
    if v is None:
        return []
    return [v] if isinstance(v, str) else list(v)


def steps(d, lang):
    """how_to_apply as (online steps, offline steps); a plain list counts as offline/general steps."""
    v = text(d, 'how_to_apply', lang)
    if isinstance(v, dict):
        return as_list(v.get('online')), as_list(v.get('offline'))
    return [], as_list(v)


def norm_occ(o):
    o = o.strip().lower()
    return OCC_SYNONYMS.get(o, o)


def residence(d):
    r = d.get('finder', {}).get('residence', 'any')
    r = as_list(r)
    return ['rural', 'urban'] if not r or 'any' in r else r


def page_slug(d):
    return d['slug'] + PAGE_SUFFIX


def state_name(key, lang):
    return STATE_NAMES[key][li(lang)]


def state_hub_slug(key):
    """The flat URL of a state's hub page: west-bengal -> west-bengal-government-schemes."""
    return key + STATE_HUB_SUFFIX


def scheme_states(schemes):
    """State keys that have at least one state scheme, in STATES order (the states that get a hub page)."""
    have = {d.get('state') for d in schemes if d.get('level') == 'state'}
    return [s[0] for s in STATES if s[0] in have]


def rel(lang, slug):
    return slug if lang == 'en' else f'{lang}/{slug}'


# A calculator whose Hindi/Bengali page has a different file name from the English one.
CALC_ALIAS = {'post-office-monthly-income-scheme-calculator': {'hi': 'post-office-monthly-income-scheme-mis-calculator',
                                                                'bn': 'post-office-monthly-income-scheme-mis-calculator'}}


def calc(lang, slug):
    """The file slug of a related calculator in one language (English slug in, same-language slug out)."""
    return CALC_ALIAS.get(slug, {}).get(lang, slug)


def href(lang, slug):
    return ('/' if lang == 'en' else f'/{lang}/') + slug


def files():
    return sorted(glob.glob(os.path.join(DATA, 'central', '*.json')) + glob.glob(os.path.join(DATA, 'states', '*', '*.json')))


def load_all():
    """Every scheme, sorted: central first (by English name), then state schemes by state key and English name."""
    out = []
    for f in files():
        d = json.load(open(f, encoding='utf-8'))
        d['_file'] = os.path.relpath(f, HERE)
        out.append(d)
    return sorted(out, key=lambda d: (d.get('level') != 'central', str(d.get('state') or '') if d.get('level') != 'central' else '',
                                      (d.get('name_en') or '').lower()))
