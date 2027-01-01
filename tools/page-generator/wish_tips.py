"""Occasion-aware "money tip" card shown right after the card maker on every wish page (en/hi/bn).

One short, relevant line in the page language + 1-2 same-language calculator links. Copy rules: no rates or numbers,
no guarantees, no religious claims. Links are tracked by wish-card.js as GA4 `wish_to_calculator` with
placement=occtip and tip=<tip key>. Rendered by p_wishes.py (occ_tip); mapping documented in docs/WISH-PAGES-HANDOFF.md."""
from html import escape
from wish_links import exists, href

CALC = {  # key: (slug, (en, hi, bn) link label)
    'goal': ('goal-sip-calculator', ('Goal SIP Calculator', 'लक्ष्य SIP कैलकुलेटर', 'লক্ষ্য SIP ক্যালকুলেটর')),
    'sip': ('systematic-investment-plan-sip-return-calculator', ('SIP Calculator', 'SIP कैलकुलेटर', 'SIP ক্যালকুলেটর')),
    'hub': ('money-hub', ('Family Money Hub', 'फ़ैमिली मनी हब', 'ফ্যামিলি মানি হাব')),
    'sgb': ('sgb-calculator', ('Gold Bond (SGB) Calculator', 'गोल्ड बॉन्ड (SGB) कैलकुलेटर', 'গোল্ড বন্ড (SGB) ক্যালকুলেটর')),
    'rd': ('rd-calculator', ('RD Calculator', 'RD कैलकुलेटर', 'RD ক্যালকুলেটর')),
    'fd': ('fixed-deposit-fd-calculator', ('FD Calculator', 'FD कैलकुलेटर', 'FD ক্যালকুলেটর')),
    'kvp': ('kvp-calculator', ('Kisan Vikas Patra Calculator', 'किसान विकास पत्र कैलकुलेटर', 'কিষাণ বিকাশ পত্র ক্যালকুলেটর')),
    'ssy': ('sukanya-samriddhi-yojana-ssy-calculator', ('Sukanya Samriddhi Calculator', 'सुकन्या समृद्धि कैलकुलेटर', 'সুকন্যা সমৃদ্ধি ক্যালকুলেটর')),
    'ppf': ('ppf-calculator', ('PPF Calculator', 'PPF कैलकुलेटर', 'PPF ক্যালকুলেটর')),
    'nps': ('national-pension-system-nps-calculator', ('NPS Calculator', 'NPS कैलकुलेटर', 'NPS ক্যালকুলেটর')),
    'retire': ('retirement-calculator', ('Retirement Calculator', 'रिटायरमेंट कैलकुलेटर', 'রিটায়ারমেন্ট ক্যালকুলেটর')),
    'pmjjby': ('pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator', ('PMJJBY Life Cover Calculator', 'PMJJBY जीवन बीमा कैलकुलेटर', 'PMJJBY জীবন বিমা ক্যালকুলেটর')),
    'pmsby': ('pradhan-mantri-suraksha-bima-yojana-pmsby-calculator', ('PMSBY Accident Cover Calculator', 'PMSBY दुर्घटना बीमा कैलकुलेटर', 'PMSBY দুর্ঘটনা বিমা ক্যালকুলেটর')),
    'regime': ('old-vs-new-tax-regime-calculator', ('Old vs New Tax Regime', 'पुरानी बनाम नई टैक्स व्यवस्था', 'পুরনো বনাম নতুন কর ব্যবস্থা')),
    'tax': ('income-tax-calculator', ('Income Tax Calculator', 'इनकम टैक्स कैलकुलेटर', 'ইনকাম ট্যাক্স ক্যালকুলেটর')),
}

TIP = {  # key: ((en, hi, bn) one line, [calculator keys])
    'newyear': (('New year, one clear money goal: work out the monthly amount it needs, or see your family\'s whole money picture in one place.',
                 'नए साल में पैसों का एक साफ़ लक्ष्य तय करें: देखें उसके लिए हर महीने कितना चाहिए, या परिवार की पूरी मनी तस्वीर एक जगह देखें।',
                 'নতুন বছরে টাকার একটা স্পষ্ট লক্ষ্য ঠিক করুন: দেখুন তার জন্য মাসে কত লাগবে, বা পরিবারের পুরো টাকার ছবি এক জায়গায় দেখুন।'), ['goal', 'hub']),
    'gold': (('Thinking of gold this season? Before you buy, see how gold bonds and a monthly SIP each work over the years.',
              'इस मौसम में सोना लेने की सोच रहे हैं? ख़रीदने से पहले देख लें कि गोल्ड बॉन्ड और हर महीने की SIP सालों में कैसे काम करते हैं।',
              'এই মরসুমে সোনা কেনার কথা ভাবছেন? কেনার আগে দেখে নিন গোল্ড বন্ড আর মাসিক SIP বছরের পর বছর কীভাবে কাজ করে।'), ['sgb', 'sip']),
    'gift': (('Plan next year\'s gift for your sibling now: see what a small monthly RD adds up to, or plan for a bigger goal.',
              'भाई-बहन के लिए अगले साल का तोहफ़ा अभी से प्लान करें: देखें हर महीने की छोटी RD कितनी बनती है, या किसी बड़े लक्ष्य की प्लानिंग करें।',
              'ভাইবোনের জন্য পরের বছরের উপহার এখন থেকেই প্ল্যান করুন: দেখুন মাসে অল্প RD কত হয়, বা বড় কোনো লক্ষ্যের প্ল্যান করুন।'), ['rd', 'goal']),
    'child': (('Saving for a child\'s education? See the monthly amount a study goal needs, and Sukanya Samriddhi if you have a daughter.',
               'बच्चे की पढ़ाई के लिए बचत? देखें पढ़ाई के लक्ष्य के लिए हर महीने कितना चाहिए, और बेटी हो तो सुकन्या समृद्धि भी देखें।',
               'সন্তানের পড়াশোনার জন্য সঞ্চয়? দেখুন পড়ার লক্ষ্যে মাসে কত লাগবে, আর মেয়ে থাকলে সুকন্যা সমৃদ্ধিও দেখে নিন।'), ['goal', 'ssy']),
    'girl': (('For a daughter\'s future, see how Sukanya Samriddhi, a government savings scheme, adds up, or plan any goal for her.',
              'बेटी के भविष्य के लिए देखें कि सरकारी बचत योजना सुकन्या समृद्धि कैसे बढ़ती है, या उसके किसी भी लक्ष्य की प्लानिंग करें।',
              'মেয়ের ভবিষ্যতের জন্য দেখুন সরকারি সঞ্চয় প্রকল্প সুকন্যা সমৃদ্ধি কীভাবে বাড়ে, বা তার যেকোনো লক্ষ্যের প্ল্যান করুন।'), ['ssy', 'goal']),
    'parents': (('The best gift can be peace of mind: sit with your parents and check whether their retirement savings are on track.',
                 'सबसे अच्छा तोहफ़ा बेफ़िक्री भी हो सकती है: माता-पिता के साथ बैठकर देखें कि उनकी रिटायरमेंट की बचत सही राह पर है या नहीं।',
                 'সবচেয়ে ভালো উপহার হতে পারে নিশ্চিন্তি: বাবা-মায়ের সঙ্গে বসে দেখে নিন তাঁদের অবসরের সঞ্চয় ঠিক পথে আছে কি না।'), ['retire', 'nps']),
    'couple': (('Plan money as a team: set one shared goal, and check that the family has basic life cover.',
                'पैसों की प्लानिंग साथ मिलकर करें: एक साझा लक्ष्य तय करें, और देख लें कि परिवार के पास बुनियादी जीवन बीमा है।',
                'টাকার পরিকল্পনা একসঙ্গে করুন: একটা যৌথ লক্ষ্য ঠিক করুন, আর দেখে নিন পরিবারের ন্যূনতম জীবন বিমা আছে কি না।'), ['goal', 'pmjjby']),
    'nation': (('Build long-term savings through government schemes: see how PPF and NPS grow over the years.',
                'सरकारी योजनाओं से लंबी अवधि की बचत बनाएं: देखें PPF और NPS सालों में कैसे बढ़ते हैं।',
                'সরকারি প্রকল্পে দীর্ঘমেয়াদি সঞ্চয় গড়ুন: দেখুন PPF আর NPS বছরের পর বছর কীভাবে বাড়ে।'), ['ppf', 'nps']),
    'teacher': (('A lesson worth passing on: steady, long-term saving adds up. See how it works in PPF, or plan for retirement.',
                 'आगे बढ़ाने लायक एक सबक: नियमित, लंबी बचत धीरे-धीरे बड़ी बनती है। PPF में इसे देखें, या रिटायरमेंट की प्लानिंग करें।',
                 'ছড়িয়ে দেওয়ার মতো একটা শিক্ষা: নিয়মিত, দীর্ঘমেয়াদি সঞ্চয় ধীরে ধীরে বড় হয়। PPF-এ দেখে নিন, বা অবসরের পরিকল্পনা করুন।'), ['ppf', 'retire']),
    'harvest': (('Harvest season is a good time to set some money aside. Compare a fixed deposit with Kisan Vikas Patra, a post office scheme.',
                 'फ़सल का मौसम कुछ पैसे अलग रखने का अच्छा समय है। फ़िक्स्ड डिपॉज़िट और पोस्ट ऑफिस की योजना किसान विकास पत्र की तुलना करें।',
                 'ফসলের মরসুম কিছু টাকা আলাদা করে রাখার ভালো সময়। ফিক্সড ডিপোজিট আর পোস্ট অফিসের প্রকল্প কিষাণ বিকাশ পত্র মিলিয়ে দেখুন।'), ['fd', 'kvp']),
    'fy': (('New financial year: compare the old and new tax regimes early, then check your tax for the year.',
            'नया वित्त वर्ष: पुरानी और नई टैक्स व्यवस्था की तुलना पहले ही कर लें, फिर साल भर का टैक्स देख लें।',
            'নতুন অর্থবর্ষ: পুরনো আর নতুন কর ব্যবস্থা আগেভাগেই মিলিয়ে নিন, তারপর সারা বছরের ট্যাক্স দেখে নিন।'), ['regime', 'tax']),
    'women': (('Her money, her plan: set a goal of your own and see the monthly SIP it needs.',
               'अपना पैसा, अपनी प्लानिंग: अपना एक लक्ष्य तय करें और देखें उसके लिए हर महीने कितनी SIP चाहिए।',
               'নিজের টাকা, নিজের পরিকল্পনা: নিজের একটা লক্ষ্য ঠিক করুন আর দেখুন তার জন্য মাসে কত SIP লাগবে।'), ['goal', 'sip']),
    'savings': (('Start a saving habit today: see what a fixed amount every month can add up to.',
                 'आज से बचत की आदत शुरू करें: देखें हर महीने तय रकम कितनी बन सकती है।',
                 'আজ থেকেই সঞ্চয়ের অভ্যাস শুরু করুন: দেখুন প্রতি মাসে নির্দিষ্ট টাকা কত হতে পারে।'), ['rd', 'sip']),
    'health': (('Look after your money\'s health too: get your family\'s free money health score, and check basic accident cover.',
                'पैसों की सेहत का भी ध्यान रखें: परिवार का मुफ़्त मनी हेल्थ स्कोर देखें, और बुनियादी दुर्घटना बीमा जांच लें।',
                'টাকার স্বাস্থ্যেরও যত্ন নিন: পরিবারের বিনামূল্যে মানি হেলথ স্কোর দেখুন, আর ন্যূনতম দুর্ঘটনা বিমা আছে কি না দেখে নিন।'), ['hub', 'pmsby']),
    'friends': (('Planning a trip with friends? Work out how much to save each month to make it happen.',
                 'दोस्तों के साथ घूमने का प्लान? देखें उसके लिए हर महीने कितना बचाना होगा।',
                 'বন্ধুদের সঙ্গে বেড়াতে যাওয়ার প্ল্যান? দেখুন তার জন্য মাসে কত জমাতে হবে।'), ['goal', 'rd']),
    'birthday': (('A birthday is a good day to start a goal: see the monthly amount it needs, or Sukanya Samriddhi for a daughter.',
                  'जन्मदिन एक नया लक्ष्य शुरू करने का अच्छा दिन है: देखें उसके लिए हर महीने कितना चाहिए, या बेटी के लिए सुकन्या समृद्धि।',
                  'জন্মদিন নতুন লক্ষ্য শুরু করার ভালো দিন: দেখুন তার জন্য মাসে কত লাগবে, বা মেয়ের জন্য সুকন্যা সমৃদ্ধি।'), ['goal', 'ssy']),
    'festive': (('Celebrations cost a little more each year. Put aside a small amount every month and next year\'s festival is already planned.',
                 'हर साल त्योहार का ख़र्च थोड़ा बढ़ जाता है। हर महीने थोड़ी रकम अलग रखें, तो अगले साल का त्योहार पहले से प्लान रहेगा।',
                 'প্রতি বছর উৎসবের খরচ একটু বাড়ে। প্রতি মাসে অল্প টাকা আলাদা রাখুন, পরের বছরের উৎসব আগে থেকেই গোছানো থাকবে।'), ['rd', 'goal']),
    'habit': (('One small step for your money today: see what a regular monthly SIP can grow to over time.',
               'आज पैसों के लिए एक छोटा कदम: देखें हर महीने की नियमित SIP समय के साथ कितनी बढ़ सकती है।',
               'আজ টাকার জন্য ছোট্ট একটা পদক্ষেপ: দেখুন নিয়মিত মাসিক SIP সময়ের সঙ্গে কত বাড়তে পারে।'), ['sip', 'hub']),
}

BY_SLUG = {  # occasion slug -> tip key; anything not listed gets DEFAULT
    'new-year-wishes': 'newyear', 'poila-baisakh-wishes': 'newyear',
    'dhanteras-wishes': 'gold', 'diwali-wishes': 'gold', 'akshaya-tritiya-wishes': 'gold',
    'raksha-bandhan-wishes': 'gift', 'bhai-dooj-wishes': 'gift',
    'childrens-day-wishes': 'child', 'saraswati-puja-wishes': 'child', 'national-girl-child-day-wishes': 'girl',
    'mothers-day-wishes': 'parents', 'fathers-day-wishes': 'parents',
    'anniversary-wishes': 'couple', 'valentines-day-wishes': 'couple', 'karva-chauth-wishes': 'couple', 'jamai-shashthi-wishes': 'couple',
    'republic-day-wishes': 'nation', 'independence-day-wishes': 'nation', 'netaji-jayanti-wishes': 'nation',
    'teachers-day-wishes': 'teacher', 'guru-purnima-wishes': 'teacher',
    'pongal-wishes': 'harvest', 'makar-sankranti-wishes': 'harvest', 'lohri-wishes': 'harvest', 'bohag-bihu-wishes': 'harvest',
    'onam-wishes': 'harvest', 'baisakhi-wishes': 'harvest',
    'new-financial-year-wishes': 'fy', 'womens-day-wishes': 'women',
    'world-savings-day-wishes': 'savings', 'lakshmi-puja-wishes': 'savings',
    'yoga-day-wishes': 'health', 'friendship-day-wishes': 'friends', 'birthday-wishes': 'birthday',
    'rabindra-jayanti-wishes': 'habit', 'gandhi-jayanti-wishes': 'habit', 'ambedkar-jayanti-wishes': 'habit',
    'buddha-purnima-wishes': 'habit', 'mahalaya-wishes': 'habit', 'maha-shivratri-wishes': 'habit', 'ram-navami-wishes': 'habit',
}
DEFAULT = 'festive'  # Holi, Eid, Bakrid, Christmas, Easter, Durga Puja, Navratri, Dussehra, Ganesh Chaturthi, Janmashtami, ...
LABEL = {'en': 'Money tip', 'hi': 'पैसे की काम की बात', 'bn': 'টাকার কাজের কথা'}
ALL = ['en', 'hi', 'bn']


def tip_for(slug, lang):
    """(tip key, line, [(href, label)]) for this occasion, keeping only calculators that exist in `lang` (max 2)."""
    key = BY_SLUG.get(slug, DEFAULT); i = ALL.index(lang); line, keys = TIP[key]
    links = [(href(CALC[k][0], lang), CALC[k][1][i]) for k in keys if exists(CALC[k][0], lang)][:2]
    return key, line[i], links or [(href('money-hub', lang), CALC['hub'][1][i])]


def occ_tip(slug, lang):
    key, line, links = tip_for(slug, lang)
    return (f'                        <aside class="wp-occtip" data-tip="{key}" aria-label="{LABEL[lang]}"><p class="wp-occtip-t">'
            f'<span class="wp-occtip-k">{LABEL[lang]}</span>{escape(line, quote=False)}</p><p class="wp-occtip-l">'
            + ''.join(f'<a href="{h}">{escape(t, quote=False)} <span aria-hidden="true">→</span></a>' for h, t in links) + '</p></aside>\n')
