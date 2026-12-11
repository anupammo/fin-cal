"""Replace leftover English / mixed-language UI text on Hindi and Bengali pages with natural wording.

Only visible text nodes inside <body> are touched (never attributes, scripts or styles), and only when the
whole text node matches a known phrase, so running it again changes nothing. Usage:
    python3 tools/localize-chrome.py            # all hi/ and bn/ pages
    python3 tools/localize-chrome.py hi/x.html  # selected pages
"""
import glob, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

COMMON = {
    'hi': {
        'Skip to content': 'मुख्य जानकारी पर जाएँ', 'Search': 'खोजें',
        'Investment कैलकुलेटर': 'निवेश योजनाएँ', 'Finance कैलकुलेटर': 'लोन और टैक्स', 'Savings कैलकुलेटर': 'बैंक बचत',
        'More कैलकुलेटर': 'और कैलकुलेटर', 'Compound Interest कैलकुलेटर': 'चक्रवृद्धि ब्याज कैलकुलेटर',
        'Simple Interest कैलकुलेटर': 'साधारण ब्याज कैलकुलेटर', 'Inflation कैलकुलेटर': 'महँगाई कैलकुलेटर',
        'Lumpsum कैलकुलेटर': 'एकमुश्त निवेश कैलकुलेटर', 'HRA कैलकुलेटर': 'HRA कैलकुलेटर',
        'About': 'जानकारी', 'About us': 'हमारे बारे में', 'About Us': 'हमारे बारे में',
        'Contact us': 'संपर्क करें', 'Contact Us': 'संपर्क करें', 'FAQ': 'सवाल-जवाब',
        'Home': 'होम', '🏠 Home': '🏠 होम', 'Calculate': 'हिसाब लगाएँ', 'Total Investment': 'कुल जमा राशि',
        'Rate of interest': 'ब्याज दर', 'Rate of interest :': 'ब्याज दर :', 'Interest Rate': 'ब्याज दर', 'Interest Rate :': 'ब्याज दर :',
        'Time': 'अवधि', 'Duration': 'अवधि', 'Author :': 'लेखक :', 'Anupam Mondal': 'अनुपम मंडल',
        'Homepage': 'होम पेज', 'FAQ page': 'सवाल-जवाब', 'Privacy policy': 'प्राइवेसी पॉलिसी', 'Terms & condition': 'नियम और शर्तें',
        'Investment make': 'निवेश हुआ आसान', 'easy with Nivesguru': 'Nivesguru के साथ',
        'HTML Sitemap': 'HTML साइटमैप', 'XML Sitemap': 'XML साइटमैप',
        'Designed & Developed by : Team': 'डिज़ाइन और डेवलपमेंट: टीम',
        '🇮🇳 Nivesguru © 2026 | Co-Sponserd -': '🇮🇳 Nivesguru © 2026 | सह-प्रायोजक -',
        'Table of Contents': 'इस लेख में', 'Outline': 'इस लेख में', 'Know more ...': 'और जानें …',
        'Principal Amount': 'मूल राशि', 'Years': 'वर्ष', 'year(s)': 'वर्ष', 'Year': 'वर्ष', '18 Year': '18 वर्ष', 'Lac': 'लाख',
        'Yearly': 'सालाना', 'Half Yearly': 'छमाही', 'Quaterly': 'तिमाही', 'Quarterly': 'तिमाही', 'Monthly': 'मासिक',
        'Frequency': 'ब्याज जुड़ने का अंतराल', 'Starting Age:': 'शुरू करने की उम्र:', 'Tenure / Time :': 'अवधि :',
        'Premium / Year : ₹': 'प्रीमियम / साल : ₹', 'Sum Assured :': 'बीमा राशि :',
        'Amount of Investment / Year :': 'सालाना निवेश :', 'Amount / Year :': 'राशि / साल :', 'Year of Contribution :': 'कितने साल जमा करेंगे :',
        '📞 Call for support': '📞 मदद के लिए कॉल करें', '🌏 Portfolio Link': '🌏 पोर्टफ़ोलियो',
        'Try other Investment कैलकुलेटर for Retirement': 'रिटायरमेंट की तैयारी के लिए ये कैलकुलेटर भी देखें',
        'Try some popular Investment कैलकुलेटर': 'कुछ लोकप्रिय निवेश कैलकुलेटर',
        '🇮🇳 Nivesguru &copy 2026 | Co-Sponserd -': '🇮🇳 Nivesguru &copy; 2026 | सह-प्रायोजक -',
        'Last Date :': 'आख़िरी तारीख :', 'Pension/month': 'पेंशन / महीना', 'Starting Age': 'शुरू करने की उम्र',
        'Monthly investment : ₹': 'मासिक निवेश : ₹', 'Amount of Investment': 'निवेश राशि', 'Tenure': 'अवधि', 'months': 'महीने',
        'Premium for Months': 'किन महीनों का प्रीमियम', 'Renew up to :': 'रिन्यू की आख़िरी तारीख :', 'Current Amount': 'आज की राशि',
        'Inflation Rate (Year)': 'महँगाई दर (सालाना)', 'Time (Duration)': 'अवधि', 'EMI Duration': 'EMI की अवधि',
        'BOB SB Calulator': 'BOB SB कैलकुलेटर', 'PMJJBY Calulator': 'PMJJBY कैलकुलेटर', 'Bank Balance Check': 'बैंक बैलेंस चेक',
        'Jun - Aug': 'जून – अगस्त', 'Sep - Nov': 'सितंबर – नवंबर', 'Dec - Feb': 'दिसंबर – फ़रवरी', 'Mar - May': 'मार्च – मई',
        'Post Office Monthly Income Scheme': 'पोस्ट ऑफिस मंथली इनकम स्कीम (MIS)', 'Post Office Time Deposit Scheme': 'पोस्ट ऑफिस टाइम डिपॉज़िट (TD)',
        'Post Office Time Deposit': 'पोस्ट ऑफिस टाइम डिपॉज़िट (TD)', 'Senior Citizens Savings Scheme': 'सीनियर सिटीज़न सेविंग्स स्कीम (SCSS)',
        'Atal Pension Yojana': 'अटल पेंशन योजना', 'National Pension System': 'नेशनल पेंशन सिस्टम (NPS)',
        'Mahila Samman Savings Certificate': 'महिला सम्मान बचत पत्र',
    },
    'bn': {
        'Skip to content': 'মূল অংশে যান', 'Search': 'খুঁজুন',
        'Investment ক্যালকুলেটর': 'বিনিয়োগ প্রকল্প', 'Finance ক্যালকুলেটর': 'লোন ও ট্যাক্স', 'Savings ক্যালকুলেটর': 'ব্যাংক সঞ্চয়',
        'More ক্যালকুলেটর': 'আরও ক্যালকুলেটর', 'Compound Interest ক্যালকুলেটর': 'চক্রবৃদ্ধি সুদ ক্যালকুলেটর',
        'Simple Interest ক্যালকুলেটর': 'সরল সুদ ক্যালকুলেটর', 'Inflation ক্যালকুলেটর': 'মূল্যবৃদ্ধি ক্যালকুলেটর',
        'Lumpsum ক্যালকুলেটর': 'এককালীন বিনিয়োগ ক্যালকুলেটর',
        'About': 'আমাদের কথা', 'About us': 'আমাদের সম্পর্কে', 'About Us': 'আমাদের সম্পর্কে',
        'Contact us': 'যোগাযোগ', 'Contact Us': 'যোগাযোগ', 'FAQ': 'প্রশ্নোত্তর',
        'FAQ - প্রায়শই জিজ্ঞাসিত প্রশ্ন': 'প্রশ্নোত্তর', 'প্রায়শই জিজ্ঞাসিত প্রশ্ন (FAQs)': 'প্রশ্নোত্তর',
        'Home': 'হোম', '🏠 Home': '🏠 হোম', 'Calculate': 'হিসাব করুন', 'Total Investment': 'মোট জমা',
        'Rate of interest': 'সুদের হার', 'Rate of interest :': 'সুদের হার :', 'Interest Rate': 'সুদের হার', 'Interest Rate :': 'সুদের হার :',
        'Time': 'মেয়াদ', 'Duration': 'মেয়াদ', 'Author :': 'লেখক :', 'Anupam Mondal': 'অনুপম মণ্ডল',
        'Homepage': 'হোম পেজ', 'FAQ page': 'প্রশ্নোত্তর', 'Privacy policy': 'গোপনীয়তা নীতি', 'Terms & condition': 'শর্তাবলি',
        'Investment make': 'বিনিয়োগ হোক সহজ', 'easy with Nivesguru': 'Nivesguru-র সঙ্গে',
        'HTML Sitemap': 'HTML সাইটম্যাপ', 'XML Sitemap': 'XML সাইটম্যাপ',
        'Designed & Developed by : Team': 'ডিজাইন ও ডেভেলপমেন্ট: টিম',
        '🇮🇳 Nivesguru © 2026 | Co-Sponserd -': '🇮🇳 Nivesguru © 2026 | সহযোগী -',
        'Table of Contents': 'এই লেখায় যা আছে', 'Outline': 'এই লেখায় যা আছে', 'Know more ...': 'আরও জানুন …',
        'Principal Amount': 'আসল টাকা', 'Years': 'বছর', 'year(s)': 'বছর', 'Year': 'বছর', '18 Year': '১৮ বছর', 'Lac': 'লাখ',
        'Yearly': 'বার্ষিক', 'Half Yearly': 'ষাণ্মাসিক', 'Quaterly': 'ত্রৈমাসিক', 'Quarterly': 'ত্রৈমাসিক', 'Monthly': 'মাসিক',
        'Frequency': 'সুদ যোগ হওয়ার ব্যবধান', 'Starting Age:': 'শুরুর বয়স:', 'Tenure / Time :': 'মেয়াদ :',
        'Premium / Year : ₹': 'প্রিমিয়াম / বছর : ₹', 'Sum Assured :': 'বিমার অঙ্ক :',
        'Amount of Investment / Year :': 'বছরে বিনিয়োগ :', 'Amount / Year :': 'টাকা / বছর :', 'Year of Contribution :': 'কত বছর জমা করবেন :',
        '📞 Call for support': '📞 সাহায্যের জন্য ফোন করুন', '🌏 Portfolio Link': '🌏 পোর্টফোলিও',
        'Try other Investment ক্যালকুলেটর for Retirement': 'অবসরের প্রস্তুতির জন্য এই ক্যালকুলেটরগুলিও দেখুন',
        'Try some popular Investment ক্যালকুলেটর': 'কয়েকটি জনপ্রিয় বিনিয়োগ ক্যালকুলেটর',
        '🇮🇳 Nivesguru &copy 2026 | Co-Sponserd -': '🇮🇳 Nivesguru &copy; 2026 | সহযোগী -',
        'Last Date :': 'শেষ তারিখ :', 'Pension/month': 'পেনশন / মাস', 'Starting Age': 'শুরুর বয়স',
        'Monthly investment : ₹': 'মাসিক বিনিয়োগ : ₹', 'Amount of Investment': 'বিনিয়োগের টাকা', 'Tenure': 'মেয়াদ', 'months': 'মাস',
        'Premium for Months': 'কোন মাসের প্রিমিয়াম', 'Renew up to :': 'রিনিউয়ের শেষ তারিখ :', 'Current Amount': 'আজকের টাকা',
        'Inflation Rate (Year)': 'মূল্যবৃদ্ধির হার (বার্ষিক)', 'Time (Duration)': 'মেয়াদ', 'EMI Duration': 'EMI-র মেয়াদ',
        'BOB SB Calulator': 'BOB SB ক্যালকুলেটর', 'PMJJBY Calulator': 'PMJJBY ক্যালকুলেটর', 'Bank Balance Check': 'ব্যাংক ব্যালান্স চেক',
        'Jun - Aug': 'জুন – আগস্ট', 'Sep - Nov': 'সেপ্টেম্বর – নভেম্বর', 'Dec - Feb': 'ডিসেম্বর – ফেব্রুয়ারি', 'Mar - May': 'মার্চ – মে',
        'Post Office Monthly Income Scheme': 'পোস্ট অফিস মান্থলি ইনকাম স্কিম (MIS)', 'Post Office Time Deposit Scheme': 'পোস্ট অফিস টাইম ডিপোজিট (TD)',
        'Post Office Time Deposit': 'পোস্ট অফিস টাইম ডিপোজিট (TD)', 'Senior Citizens Savings Scheme': 'সিনিয়র সিটিজেন সেভিংস স্কিম (SCSS)',
        'Atal Pension Yojana': 'অটল পেনশন যোজনা', 'National Pension System': 'ন্যাশনাল পেনশন সিস্টেম (NPS)',
        'Mahila Samman Savings Certificate': 'মহিলা সম্মান সেভিংস সার্টিফিকেট',
    },
}
MONTHS = {
    'hi': ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
    'bn': ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর'],
}
DATE_WORDS = {
    'hi': {'Published': 'प्रकाशित', 'Updated on': 'अपडेट', 'Updated': 'अपडेट', 'Modified': 'संशोधित'},
    'bn': {'Published': 'প্রকাশিত', 'Updated on': 'আপডেট', 'Updated': 'আপডেট', 'Modified': 'সংশোধিত'},
}
EN_MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
DATE_RE = re.compile(r'^(Published|Updated on|Updated|Modified)\s*:\s*([A-Z][a-z]{2})[a-z]*\.? (\d{1,2}), (\d{4})$')
SPLIT = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S)


def localize(h, lang):
    table = COMMON[lang]
    i = h.find('<body')
    if i < 0:
        return h, 0
    head, body = h[:i], h[i:]
    parts = SPLIT.split(body)
    n = 0
    for k in range(0, len(parts), 2):          # even indexes are text between tags
        raw = parts[k]
        key = ' '.join(raw.split())
        if not key:
            continue
        new = table.get(key)
        if new is None:
            m = DATE_RE.match(key)
            y = re.match(r'^(\d+) Years?$', key)
            if y:
                new = y.group(1) + (' वर्ष' if lang == 'hi' else ' বছর')
            if m and m.group(2) in EN_MON:
                new = f"{DATE_WORDS[lang][m.group(1)]}: {int(m.group(3))} {MONTHS[lang][EN_MON.index(m.group(2))]} {m.group(4)}"
        if new is not None and new != key:
            lead = raw[:len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            parts[k] = lead + new + trail
            n += 1
    return head + ''.join(parts), n


def main(files):
    total = 0
    for f in files:
        lang = f.split('/')[0]
        if lang not in COMMON:
            continue
        h = open(f, encoding='utf-8', newline='').read()
        out, n = localize(h, lang)
        if n:
            open(f, 'w', encoding='utf-8', newline='').write(out)
            total += n
    print('localized', total, 'text items in', len(files), 'files')


if __name__ == '__main__':
    main(sys.argv[1:] or sorted(glob.glob('hi/*.html') + glob.glob('bn/*.html')))
