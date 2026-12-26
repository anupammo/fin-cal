"""Strategic internal links from wish pages to Nivesguru's calculators (and the Family Money Hub).
Each occasion gets the tools that match its money moment; every link is tracked in GA4 by wish-card.js."""
import os
from base import REPO

T = {  # key: (slug, (en, hi, bn) name, (en, hi, bn) one-line benefit)
 'sip': ('systematic-investment-plan-sip-return-calculator', ('SIP Calculator', 'SIP कैलकुलेटर', 'SIP ক্যালকুলেটর'), ('See what a monthly SIP can grow to', 'हर महीने की SIP कितनी बढ़ सकती है', 'মাসিক SIP কত বড় হতে পারে')),
 'stepup': ('step-up-sip-calculator', ('Step-up SIP Calculator', 'स्टेप-अप SIP कैलकुलेटर', 'স্টেপ-আপ SIP ক্যালকুলেটর'), ('Raise your SIP every year', 'हर साल SIP बढ़ाने का असर', 'প্রতি বছর SIP বাড়ানোর হিসেব')),
 'goal': ('goal-sip-calculator', ('Goal SIP Calculator', 'लक्ष्य SIP कैलकुलेटर', 'লক্ষ্য SIP ক্যালকুলেটর'), ('Monthly amount for any goal', 'किसी भी लक्ष्य के लिए हर महीने कितना', 'যেকোনো লক্ষ্যের জন্য মাসে কত')),
 'fd': ('fixed-deposit-fd-calculator', ('FD Calculator', 'FD कैलकुलेटर', 'FD ক্যালকুলেটর'), ('Maturity value of a fixed deposit', 'फ़िक्स्ड डिपॉज़िट पर कितना मिलेगा', 'ফিক্সড ডিপোজিটে কত পাবেন')),
 'rd': ('rd-calculator', ('RD Calculator', 'RD कैलकुलेटर', 'RD ক্যালকুলেটর'), ('Save a fixed amount every month', 'हर महीने तय रकम की बचत', 'প্রতি মাসে নির্দিষ্ট সঞ্চয়')),
 'ppf': ('ppf-calculator', ('PPF Calculator', 'PPF कैलकुलेटर', 'PPF ক্যালকুলেটর'), ('Tax-free long-term savings', 'टैक्स-फ़्री लंबी बचत', 'করমুক্ত দীর্ঘমেয়াদি সঞ্চয়')),
 'ssy': ('sukanya-samriddhi-yojana-ssy-calculator', ('Sukanya Samriddhi Calculator', 'सुकन्या समृद्धि कैलकुलेटर', 'সুকন্যা সমৃদ্ধি ক্যালকুলেটর'), ("Savings for a daughter's future", 'बेटी के भविष्य की बचत', 'মেয়ের ভবিষ্যতের সঞ্চয়')),
 'home': ('home-loan-emi-calculator', ('Home Loan EMI Calculator', 'होम लोन EMI कैलकुलेटर', 'হোম লোন EMI ক্যালকুলেটর'), ('EMI and total interest on a home loan', 'होम लोन की EMI और कुल ब्याज', 'হোম লোনের EMI আর মোট সুদ')),
 'car': ('car-loan-emi-calculator', ('Car Loan EMI Calculator', 'कार लोन EMI कैलकुलेटर', 'কার লোন EMI ক্যালকুলেটর'), ('Check the EMI before you buy', 'ख़रीदने से पहले EMI देख लें', 'কেনার আগে EMI দেখে নিন')),
 'personal': ('personal-loan-emi-calculator', ('Personal Loan EMI Calculator', 'पर्सनल लोन EMI कैलकुलेटर', 'পার্সোনাল লোন EMI ক্যালকুলেটর'), ('Know the real cost of a festive loan', 'त्योहारी लोन की असली लागत', 'উৎসবের লোনের আসল খরচ')),
 'tax': ('income-tax-calculator', ('Income Tax Calculator', 'इनकम टैक्स कैलकुलेटर', 'ইনকাম ট্যাক্স ক্যালকুলেটর'), ('Your tax under the latest slabs', 'नए स्लैब में आपका टैक्स', 'নতুন স্ল্যাবে আপনার ট্যাক্স')),
 'regime': ('old-vs-new-tax-regime-calculator', ('Old vs New Tax Regime', 'पुरानी बनाम नई टैक्स व्यवस्था', 'পুরনো বনাম নতুন কর ব্যবস্থা'), ('Which regime saves you more', 'किस व्यवस्था में ज़्यादा बचत', 'কোন ব্যবস্থায় বেশি সাশ্রয়')),
 'salary': ('salary-calculator', ('In-hand Salary Calculator', 'इन-हैंड सैलरी कैलकुलेटर', 'ইন-হ্যান্ড স্যালারি ক্যালকুলেটর'), ('CTC to take-home pay', 'CTC से हाथ में आने वाली सैलरी', 'CTC থেকে হাতে পাওয়া বেতন')),
 'retire': ('retirement-calculator', ('Retirement Calculator', 'रिटायरमेंट कैलकुलेटर', 'রিটায়ারমেন্ট ক্যালকুলেটর'), ('How much you need to retire', 'रिटायरमेंट के लिए कितना चाहिए', 'অবসরের জন্য কত দরকার')),
 'nps': ('national-pension-system-nps-calculator', ('NPS Calculator', 'NPS कैलकुलेटर', 'NPS ক্যালকুলেটর'), ('Pension and lump sum from NPS', 'NPS से पेंशन और एकमुश्त रकम', 'NPS থেকে পেনশন আর এককালীন টাকা')),
 'epf': ('epf-calculator', ('EPF Calculator', 'EPF कैलकुलेटर', 'EPF ক্যালকুলেটর'), ('Your provident fund at retirement', 'रिटायरमेंट पर आपका PF', 'অবসরে আপনার PF')),
 'sgb': ('sgb-redemption-calculator', ('Gold Bond (SGB) Calculator', 'गोल्ड बॉन्ड (SGB) कैलकुलेटर', 'গোল্ড বন্ড (SGB) ক্যালকুলেটর'), ('Value of your Sovereign Gold Bonds', 'आपके गोल्ड बॉन्ड की वैल्यू', 'আপনার গোল্ড বন্ডের মূল্য')),
 'lump': ('lumpsum-calculator-online', ('Lump Sum Calculator', 'लम्पसम कैलकुलेटर', 'লাম্পসাম ক্যালকুলেটর'), ('Grow a gift or bonus once invested', 'एक बार निवेश किया तोहफ़ा या बोनस', 'একবার বিনিয়োগ করা উপহার বা বোনাস')),
}
HUB = ('money-hub', ('Family Money Hub', 'फ़ैमिली मनी हब', 'ফ্যামিলি মানি হাব'), ('Free family money plan, private on your phone', 'मुफ़्त पारिवारिक मनी प्लान, आपके फ़ोन में ही', 'বিনামূল্যে পারিবারিক মানি প্ল্যান, আপনার ফোনেই'))

BY_MONTH = {1: ['tax', 'regime', 'ppf', 'sip'], 2: ['tax', 'regime', 'ppf', 'sip'], 3: ['tax', 'regime', 'ppf', 'sip'],
            4: ['regime', 'salary', 'stepup', 'sip'], 5: ['sip', 'goal', 'rd', 'fd'], 6: ['sip', 'goal', 'rd', 'fd'],
            7: ['sip', 'goal', 'rd', 'fd'], 8: ['sip', 'goal', 'rd', 'fd'], 9: ['sip', 'goal', 'rd', 'fd'],
            10: ['sgb', 'car', 'personal', 'sip'], 11: ['sgb', 'car', 'personal', 'sip'], 12: ['goal', 'sip', 'fd', 'tax']}
BY_SLUG = {
 'national-girl-child-day-wishes': ['ssy', 'sip', 'goal', 'ppf'], 'raksha-bandhan-wishes': ['ssy', 'sip', 'rd', 'goal'],
 'bhai-dooj-wishes': ['sip', 'rd', 'lump', 'goal'], 'childrens-day-wishes': ['ssy', 'sip', 'goal', 'ppf'],
 'mothers-day-wishes': ['retire', 'nps', 'sip', 'fd'], 'fathers-day-wishes': ['retire', 'nps', 'epf', 'fd'],
 'teachers-day-wishes': ['retire', 'epf', 'ppf', 'sip'], 'guru-purnima-wishes': ['retire', 'ppf', 'sip', 'goal'],
 'womens-day-wishes': ['sip', 'goal', 'ppf', 'tax'], 'world-savings-day-wishes': ['rd', 'fd', 'ppf', 'sip'],
 'valentines-day-wishes': ['goal', 'home', 'sip', 'regime'], 'karva-chauth-wishes': ['goal', 'home', 'retire', 'sip'],
 'jamai-shashthi-wishes': ['goal', 'home', 'sip', 'rd'], 'anniversary-wishes': ['goal', 'home', 'retire', 'sip'],
 'birthday-wishes': ['ssy', 'sip', 'retire', 'goal'], 'dhanteras-wishes': ['sgb', 'car', 'personal', 'lump'],
 'akshaya-tritiya-wishes': ['sgb', 'sip', 'goal', 'fd'], 'diwali-wishes': ['sgb', 'sip', 'lump', 'personal'],
 'lakshmi-puja-wishes': ['rd', 'sip', 'fd', 'sgb'], 'new-financial-year-wishes': ['regime', 'salary', 'stepup', 'tax'],
 'new-year-wishes': ['goal', 'sip', 'tax', 'regime'], 'christmas-wishes': ['goal', 'sip', 'lump', 'tax'],
 'yoga-day-wishes': ['retire', 'sip', 'goal', 'fd'],
}
ALL = ['en', 'hi', 'bn']


def exists(slug, lang):
    return os.path.exists(os.path.join(REPO, (slug if lang == 'en' else f'{lang}/{slug}') + '.html'))


def href(slug, lang):
    return '/' + (slug if lang == 'en' else f'{lang}/{slug}')


def tools_for(o, lang):
    keys = BY_SLUG.get(o['slug']) or (BY_MONTH[12] if o.get('evergreen') else BY_MONTH[int(o['iso'][5:7])])
    out = []
    for k in keys + ['sip', 'goal', 'tax', 'fd']:
        if len(out) == 5: break
        t = T[k]
        if t not in out and exists(t[0], lang): out.append(t)
    return out + [HUB]
