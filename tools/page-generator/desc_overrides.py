#!/usr/bin/env python3
"""Plain, factual meta descriptions for older pages (English, Hindi, Bengali).

Older generators and hand-written pages left marketing-style, over-long or out-of-date
descriptions ("Explore the significance of...", a 2024 SGB issue date, "October–December 2026
rates" after the quarter ended). The description also feeds the share-preview image
(og_images.py) and the hub-page cards (p_hubs.py), so build_taxseason.sh runs this once before
p_hubs.py and again just before og_images.py. Sets <meta name=description>, og:description and
twitter:description; idempotent.

Rates: every rate quoted below comes from RATES. When the Ministry of Finance announces the next
quarter's small-savings rates (or EPF/DA change), update RATES together with the pages' own
"Current rate" / "मौजूदा ब्याज दर" / "বর্তমান সুদের হার" lines, and all three languages follow.
"""
import html, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

# One place for every rate quoted in a description. Must match the page's own rate line.
RATES = {
    'ppf': '7.1%',     # PPF
    'ssy': '8.2%',     # Sukanya Samriddhi
    'nsc': '7.7%',     # NSC, compounded yearly
    'mis': '7.4%',     # Post Office Monthly Income Scheme
    'scss': '8.2%',    # Senior Citizens Savings Scheme
    'kvp': '7.5%',     # Kisan Vikas Patra
    'kvp_months': '115',  # KVP doubling period in months at the rate above
    'td1': '6.9%', 'td2': '7.0%', 'td3': '7.1%', 'td5': '7.5%',  # Post Office Time Deposit, 1/2/3/5 years
    'po_rd': '6.7%',   # Post Office RD (5 years)
    'mssc': '7.5%',    # Mahila Samman (existing certificates only)
    'epf': '8.25%',    # EPF, FY rate
    'da': '63%',       # central DA, from July 2026
    'da_from_hi': 'जुलाई 2026', 'da_from_bn': 'জুলাই 2026',
    'sgb': '2.5%',     # SGB fixed coupon
}

EN = {
 'index': "Free money calculators for India: income tax, salary, SIP, PPF, FD, EMI, EPF and post office schemes. In English, Hindi and Bengali, with no sign-up.",
 'about-us': "About Nivesguru: free money calculators for India in English, Hindi and Bengali. No sign-up, no fees, and every calculation runs in your browser.",
 'contact-us': "Contact Nivesguru: send a question, feedback or a correction about any of our free money calculators for India.",
 'faq-page': "Answers to common questions about Nivesguru: what the calculators do, how accurate the results are, what is free and how your data is handled.",
 'services': "Services from the Nivesguru team: website development, SEO and digital marketing for businesses in India.",
 'terms-and-conditions': "Terms and conditions for using nivesguru.in and its free money calculators for India.",
 'privacy-policy': "How nivesguru.in handles your data: every calculation runs in your browser, plus what Google Analytics and AdSense collect and how to opt out.",
 'sitemap': "HTML sitemap of nivesguru.in: every calculator and guide in English, Hindi and Bengali on one page.",
 'capital-gain-tax-calculator': "Capital gains tax calculator for shares, mutual funds and property: short- or long-term, the tax under the rules from 23 July 2024, and ways to reduce it.",
 'compound-interest-calculator': "Compound interest calculator: how any amount grows with yearly, half-yearly, quarterly or monthly compounding, with the formula and a year-by-year table.",
 'simple-interest-calculator': "Simple interest calculator in rupees: interest and total amount for any principal, rate and period, with the formula and worked examples.",
 'inflation-calculator-india': "Inflation calculator for India: what today's money will be worth in future, how much you will need to keep the same buying power, and your real return.",
 'lumpsum-calculator-online': "Lumpsum calculator: what a one-time mutual fund investment may grow to at an assumed return, with a year-by-year table and how it compares with a SIP.",
 'systematic-investment-plan-sip-return-calculator': "SIP calculator: what a monthly mutual fund SIP may grow to at an assumed return, total invested versus gains, and a year-by-year table.",
 'swp-calculator-online': "SWP calculator: how long a lump sum lasts with monthly withdrawals, or how much you can take out each month, at an assumed return, year by year.",
 'tds-calculator': "TDS calculator: tax deducted at source on salary, FD interest, rent and other payments, the common TDS sections and rates, and how to get a refund.",
 'national-pension-system-nps-calculator': "NPS calculator: estimate your pension corpus at 60, the lump sum you can take, the monthly pension from the annuity, and 80CCD tax benefits.",
 'ppf-calculator': "PPF calculator: maturity value and interest on ₹500 to ₹1.5 lakh a year at {ppf} for 15 years, with extensions, a year-by-year table and the 80C deduction.",
 'sukanya-samriddhi-yojana-ssy-calculator': "Sukanya Samriddhi Yojana calculator: maturity value for your daughter at {ssy} a year on ₹250 to ₹1.5 lakh a year, with a yearly table and the 80C benefit.",
 'national-savings-certificate-nsc-calculator': "NSC calculator: maturity value and interest on National Savings Certificate at {nsc} a year, compounded yearly over 5 years, and the 80C deduction.",
 'post-office-monthly-income-scheme-mis-calculator': "Post Office MIS calculator: monthly income, total interest and maturity at {mis} a year, paid monthly. Single account up to ₹9 lakh, joint up to ₹15 lakh.",
 'mahila-samman-savings-certificate-mssc-calculator': "Mahila Samman Savings Certificate calculator: maturity and interest at {mssc} a year on existing certificates. New deposits closed on 31 March 2025.",
 'pradhan-mantri-suraksha-bima-yojana-pmsby-calculator': "PMSBY calculator: ₹2 lakh accident cover for ₹20 a year for anyone aged 18 to 70 with a bank account. What it pays, who can join and how to claim.",
 'sovereign-gold-bond-calculator': "Sovereign Gold Bond calculator for existing holders: redemption value at today's gold price, {sgb} yearly interest and total return. No new issue since 2024.",
}

# ---------------------------------------------------------------- Hindi
HI_BANKS = {'sbi': 'SBI', 'pnb': 'PNB', 'bob': 'बैंक ऑफ़ बड़ौदा',
            'boi': 'बैंक ऑफ़ इंडिया', 'ubi': 'यूनियन बैंक'}
HI_BANK_T = {
 'fd': "{b} FD कैलकुलेटर: रकम, ब्याज दर और अवधि डालें, देखें मैच्योरिटी पर कितना मिलेगा, कुल ब्याज और हर साल की बढ़त। वरिष्ठ नागरिकों की दर का विकल्प भी।",
 'rd': "{b} RD कैलकुलेटर: हर महीने की किस्त, ब्याज दर और अवधि डालें, देखें मैच्योरिटी पर कितना मिलेगा और कुल ब्याज कितना बनेगा। साल-दर-साल हिसाब और टैक्स भी।",
 'sb': "{b} बचत खाता कैलकुलेटर: बैलेंस और ब्याज दर डालें, देखें साल भर में कितना ब्याज बनता है और वही पैसा FD में होता तो कितना मिलता। स्वीप-इन और 80TTA भी।",
}
HI = {
 'post-office-rd-calculator': "पोस्ट ऑफिस RD कैलकुलेटर: हर महीने की जमा डालें और देखें 5 साल में {po_rd} की दर पर, हर तिमाही चक्रवृद्धि से, कितनी मैच्योरिटी रकम और ब्याज बनेगा।",
 'privacy-policy': "Nivesguru आपकी जानकारी कैसे संभालता है: हर हिसाब आपके ब्राउज़र में होता है; Google Analytics और AdSense क्या लेते हैं और उनसे बाहर कैसे रहें।",
 'terms-and-conditions': "nivesguru.in और उसके मुफ़्त मनी कैलकुलेटर इस्तेमाल करने के नियम और शर्तें: कुकी, सामग्री का लाइसेंस, लिंक करने के नियम और अस्वीकरण।",
 'about-us': "Nivesguru कोलकाता की एक छोटी टीम है, जो बचत, निवेश, पेंशन और टैक्स के मुफ़्त कैलकुलेटर हिंदी, बांग्ला और अंग्रेज़ी में बनाती है। जानिए हम हिसाब कैसे करते हैं।",
 'index': "PPF, सुकन्या, SIP, FD, RD, NPS, अटल पेंशन, पोस्ट ऑफ़िस योजनाओं और इनकम टैक्स के मुफ़्त कैलकुलेटर, आसान हिंदी में। सरकारी दरों के साथ, बिना साइन-अप।",
 'faq-page': "बचत खाता, FD, RD, PPF, सुकन्या, NSC, NPS और अटल पेंशन से जुड़े आम सवालों के सीधे जवाब, आसान हिंदी में, मौजूदा ब्याज दरों और नियमों के साथ।",
 'services': "Nivesguru टीम छोटे कारोबारों, दुकानों और संस्थाओं के लिए वेबसाइट, SEO और डिजिटल मार्केटिंग का काम करती है, हिंदी, बांग्ला और अंग्रेज़ी में। काम के बारे में जानें।",
 'bank-balance-check': "मिस्ड कॉल या SMS से बैंक बैलेंस जानने के नंबर: SBI, केनरा बैंक, इंडियन बैंक, PNB, UCO बैंक, बैंक ऑफ़ इंडिया और दूसरे बैंक। PFMS से जुड़े खाते का बैलेंस भी।",
 'bank-fd-calculator': "11 बैंकों का FD कैलकुलेटर: SBI, HDFC, ICICI, PNB, बैंक ऑफ़ बड़ौदा समेत अपना बैंक चुनें, दर डालें और देखें मैच्योरिटी, ब्याज और TDS।",
 'loan-emi-calculators': "होम, कार और पर्सनल लोन के कैलकुलेटर: हर महीने की EMI, कुल ब्याज, और प्रीपेमेंट से कितना ब्याज बचेगा, सब एक जगह।",
 'apy-calculator': "अटल पेंशन योजना (APY) कैलकुलेटर: उम्र और ₹1,000 से ₹5,000 की मासिक पेंशन चुनें, सरकारी चार्ट से देखें हर महीने कितना जमा करना होगा और नॉमिनी को कितना मिलेगा।",
 'cagr-calculator': "CAGR कैलकुलेटर: शुरुआती रकम, आज की वैल्यू और साल डालें, देखें निवेश हर साल औसतन कितना बढ़ा, कुल रिटर्न कितना रहा और पैसा कितने साल में दोगुना होगा।",
 'capital-gain-tax-calculator': "कैपिटल गेन टैक्स कैलकुलेटर: क्या बेचा, ख़रीद-बिक्री की क़ीमत और कितने महीने रखा, डालें और देखें फ़ायदा शॉर्ट टर्म है या लॉन्ग टर्म, दर क्या है और टैक्स कितना बनेगा।",
 'da-calculator': "DA कैलकुलेटर: {da_from_hi} से लागू {da} महँगाई भत्ते पर हर महीने की बढ़त और एरियर, HRA, और किसी भी फ़िटमेंट फ़ैक्टर पर 8वें वेतन आयोग की सैलरी का अनुमान।",
 'emi-calculator-online': "EMI कैलकुलेटर: लोन की रकम, ब्याज दर और अवधि डालें, देखें हर महीने की किस्त, कुल ब्याज और हर साल के बाद बचा हुआ लोन। होम, कार और पर्सनल लोन के लिए।",
 'epf-calculator': "EPF कैलकुलेटर: बेसिक सैलरी, उम्र और मौजूदा बैलेंस डालें, देखें {epf} ब्याज पर रिटायरमेंट तक PF में कितना जमा होगा, आपका और कंपनी का हिस्सा और हर साल का बैलेंस।",
 'fixed-deposit-fd-calculator': "FD कैलकुलेटर: रकम, ब्याज दर और अवधि डालें, देखें मैच्योरिटी पर कितना मिलेगा और कितना ब्याज बनेगा, तिमाही चक्रवृद्धि से। वरिष्ठ नागरिकों की दर, TDS और टैक्स भी।",
 'gratuity-calculator': "ग्रेच्युटी कैलकुलेटर: आख़िरी बेसिक सैलरी और नौकरी के साल डालें, 15/26 फ़ॉर्मूले से देखें कितनी ग्रेच्युटी मिलेगी। 5 साल का नियम और ₹20 लाख की टैक्स-फ़्री सीमा भी।",
 'home-loan-emi-calculator': "होम लोन EMI कैलकुलेटर: लोन, ब्याज दर और अवधि डालें, देखें हर महीने की EMI और कुल ब्याज, और थोड़ी ज़्यादा किस्त या एकमुश्त प्रीपेमेंट से कितना ब्याज बचेगा।",
 'hra-calculator': "HRA छूट कैलकुलेटर: बेसिक सैलरी, HRA, किराया और शहर डालें, तीनों नियमों से देखें HRA का कितना हिस्सा टैक्स-फ़्री है। 2026-27 से आठ शहरों पर लागू 50% नियम के साथ।",
 'kvp-calculator': "किसान विकास पत्र (KVP) कैलकुलेटर: रकम डालें और देखें {kvp} ब्याज पर पैसा {kvp_months} महीने में दोगुना होकर किस तारीख़ को मिलेगा। नियम, टैक्स और समय से पहले निकासी भी।",
 'lumpsum-calculator-online': "लमसम कैलकुलेटर: एक बार में लगाई रकम, अनुमानित रिटर्न और साल डालें, देखें पैसा आगे कितना बन सकता है। ₹1 लाख से ₹10 लाख की तालिका और लमसम बनाम SIP भी।",
 'mahila-samman-savings-certificate-mssc-calculator': "महिला सम्मान बचत पत्र (MSSC) कैलकुलेटर: जमा रकम डालें, देखें {mssc} ब्याज पर 2 साल बाद कितना मिलेगा। नई जमा 31 मार्च 2025 से बंद है, यह मौजूदा सर्टिफिकेट के लिए है।",
 'national-pension-system-nps-calculator': "NPS कैलकुलेटर: हर महीने की जमा, उम्र और अनुमानित रिटर्न डालें, देखें 60 की उम्र पर कुल फ़ंड, एक साथ कितना निकाल सकेंगे और हर महीने कितनी पेंशन मिलेगी।",
 'national-savings-certificate-nsc-calculator': "राष्ट्रीय बचत पत्र (NSC) कैलकुलेटर: रकम डालें, देखें {nsc} सालाना ब्याज पर 5 साल बाद कितना मिलेगा, हर साल कितना ब्याज जुड़ेगा और 80C में कितनी छूट मिलेगी।",
 'post-office-monthly-income-scheme-mis-calculator': "पोस्ट ऑफिस मंथली इनकम स्कीम (MIS) कैलकुलेटर: जमा रकम डालें, देखें {mis} ब्याज पर हर महीने कितनी आमदनी होगी। सिंगल खाते में ₹9 लाख, जॉइंट में ₹15 लाख तक।",
 'post-office-time-deposit-td-calculator': "पोस्ट ऑफ़िस टाइम डिपॉज़िट (TD) कैलकुलेटर: रकम और अवधि चुनें, देखें हर साल कितना ब्याज मिलेगा। दरें: 1 साल {td1}, 2 साल {td2}, 3 साल {td3}, 5 साल {td5}।",
 'ppf-calculator': "PPF कैलकुलेटर: हर साल की जमा डालें, देखें {ppf} ब्याज पर 15, 20 या 25 साल में कितनी टैक्स-फ़्री रकम बनेगी। साल-दर-साल तालिका, लोन और निकासी के नियम भी।",
 'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator': "PMJJBY कैलकुलेटर: उम्र और जुड़ने का महीना चुनें, देखें पहले साल का प्रीमियम, 55 की उम्र तक कुल प्रीमियम और परिवार के लिए ₹2 लाख का कवर। नियम और दावा भी।",
 'pradhan-mantri-suraksha-bima-yojana-pmsby-calculator': "PMSBY कैलकुलेटर: उम्र और परिवार के कितने लोगों का बीमा है, यह डालें, देखें सालाना प्रीमियम, 70 की उम्र तक कुल प्रीमियम और दुर्घटना होने पर कितना मिलेगा।",
 'rd-calculator': "RD कैलकुलेटर: हर महीने की किस्त, ब्याज दर और अवधि डालें, देखें मैच्योरिटी पर कितना मिलेगा। पोस्ट ऑफिस RD पर अभी {po_rd} ब्याज है, बैंक RD के लिए अपने बैंक की दर डालें।",
 'retirement-calculator': "रिटायरमेंट कैलकुलेटर: उम्र, आज का घर ख़र्च और महँगाई डालें, देखें रिटायरमेंट पर कितना फ़ंड चाहिए और कमी पूरी करने के लिए आज से हर महीने कितनी SIP करनी होगी।",
 'salary-calculator': "सैलरी कैलकुलेटर: CTC डालें और देखें PF, प्रोफ़ेशनल टैक्स, ग्रेच्युटी और इनकम टैक्स कटने के बाद हर महीने हाथ में कितनी सैलरी आएगी, नई या पुरानी व्यवस्था में।",
 'sb-calculator': "बचत खाता ब्याज कैलकुलेटर: बैलेंस और ब्याज दर डालें, देखें साल भर में कितना ब्याज मिलेगा और FD में रखने पर कितना ज़्यादा मिलता। 80TTA छूट और स्वीप-इन भी।",
 'senior-citizens-savings-scheme-scss-calculator': "वरिष्ठ नागरिक बचत योजना (SCSS) कैलकुलेटर: जमा रकम डालें, देखें {scss} ब्याज पर हर तिमाही और हर महीने कितना मिलेगा। ₹30 लाख तक जमा, TDS, फ़ॉर्म 15H और 80C भी।",
 'sgb-calculator': "सॉवरेन गोल्ड बॉन्ड (SGB) कैलकुलेटर: ग्राम, ख़रीद भाव और आज का भाव डालें, देखें भुनाने पर कितना मिलेगा, {sgb} ब्याज कितना बना और कुल फ़ायदा। पुराने बॉन्ड के लिए।",
 'step-up-sip-calculator': "स्टेप-अप SIP कैलकुलेटर: शुरुआती SIP, हर साल की बढ़ोतरी, अनुमानित रिटर्न और साल डालें, देखें आख़िर में कितनी रकम बन सकती है और सीधी SIP से कितनी ज़्यादा।",
 'sukanya-samriddhi-yojana-ssy-calculator': "सुकन्या समृद्धि योजना (SSY) कैलकुलेटर: सालाना जमा और बेटी की उम्र डालें, देखें {ssy} ब्याज पर 21 साल में कितनी टैक्स-फ़्री रकम बनेगी। साल-दर-साल तालिका और नियम भी।",
 'swp-calculator-online': "SWP कैलकुलेटर: जमा रकम, हर महीने की निकासी और अनुमानित रिटर्न डालें, देखें पैसा कितने साल चलेगा और आख़िर में कितना बचेगा। ₹20 लाख पर निकासी की तालिका भी।",
 'systematic-investment-plan-sip-return-calculator': "SIP कैलकुलेटर: हर महीने की रकम, अनुमानित रिटर्न और साल डालें, चाहें तो स्टेप-अप भी, और देखें आगे चलकर कितनी रकम बन सकती है। ₹2,000 से ₹25,000 की तालिका भी।",
 'tds-calculator': "TDS कैलकुलेटर: भुगतान का प्रकार और रकम चुनें, देखें कितना TDS कटेगा, कौन-सी दर लगेगी और किस सीमा के बाद कटता है। फ़ॉर्म 15G/15H, 26AS और रिफ़ंड भी।",
 'xirr-calculator': "XIRR कैलकुलेटर: अलग-अलग तारीख़ों पर लगाई SIP, एकमुश्त रकम और निकासी का असली सालाना रिटर्न निकालें। SIP की सारी किस्तें एक साथ अपने-आप भर सकते हैं।",
}
HI.update({f'{b}-{k}-calculator': t.format(b=n) for b, n in HI_BANKS.items() for k, t in HI_BANK_T.items()})

# ---------------------------------------------------------------- Bengali
BN_BANKS = {'sbi': 'SBI', 'pnb': 'PNB', 'bob': 'ব্যাংক অফ বরোদা',
            'boi': 'ব্যাংক অফ ইন্ডিয়া', 'ubi': 'ইউনিয়ন ব্যাংক'}
BN_BANK_T = {
 'fd': "{b} FD ক্যালকুলেটর: টাকা, সুদের হার আর মেয়াদ বসান, দেখুন মেয়াদ শেষে কত পাবেন, মোট সুদ আর বছরে বছরে বৃদ্ধি। প্রবীণ নাগরিকদের বাড়তি হারের অপশনও।",
 'rd': "{b} RD ক্যালকুলেটর: মাসিক কিস্তি, সুদের হার আর মেয়াদ বসান, দেখুন মেয়াদ শেষে কত পাবেন আর মোট সুদ কত হবে। বছরে বছরে হিসেব, নিয়ম আর করের কথাও।",
 'sb': "{b} সেভিংস অ্যাকাউন্ট ক্যালকুলেটর: ব্যালান্স আর সুদের হার বসান, দেখুন বছরে কত সুদ হয় আর সেই টাকা FD-তে রাখলে কত পেতেন। সুইপ-ইন আর 80TTA-র কথাও।",
}
BN = {
 'post-office-rd-calculator': "পোস্ট অফিস RD ক্যালকুলেটর: মাসিক জমা বসিয়ে দেখুন 5 বছরে {po_rd} হারে, প্রতি ত্রৈমাসিকে চক্রবৃদ্ধিতে, কত ম্যাচিওরিটির টাকা আর সুদ হবে।",
 'privacy-policy': "Nivesguru আপনার তথ্য কীভাবে সামলায়: সব হিসেব আপনার ব্রাউজারেই হয়; Google Analytics আর AdSense কী পায় আর কীভাবে তার বাইরে থাকবেন।",
 'terms-and-conditions': "nivesguru.in আর তার বিনামূল্যের মানি ক্যালকুলেটর ব্যবহারের নিয়ম ও শর্ত: কুকি, লেখার লাইসেন্স, লিংক করার নিয়ম আর দায়মুক্তি।",
 'about-us': "Nivesguru কলকাতার একটা ছোট টিম। আমরা সঞ্চয়, বিনিয়োগ, পেনশন আর করের বিনামূল্যে ক্যালকুলেটর বানাই বাংলা, হিন্দি আর ইংরেজিতে। জানুন হিসেব কীভাবে করি।",
 'index': "PPF, সুকন্যা, SIP, FD, RD, NPS, অটল পেনশন আর পোস্ট অফিসের প্রকল্পের বিনামূল্যে ক্যালকুলেটর, সহজ বাংলায়। সরকারি হারে হিসেব, কোনো সাইন-আপ ছাড়াই।",
 'faq-page': "সেভিংস অ্যাকাউন্ট, FD, RD, PPF, সুকন্যা, NSC, NPS আর অটল পেনশন নিয়ে চেনা প্রশ্নের সোজা উত্তর, সহজ বাংলায়, চালু সুদের হার আর নিয়ম মেনে।",
 'services': "Nivesguru টিম ছোট ব্যবসা, দোকান আর প্রতিষ্ঠানের জন্য ওয়েবসাইট, SEO আর ডিজিটাল মার্কেটিংয়ের কাজ করে, বাংলা, হিন্দি আর ইংরেজিতে। কাজের কথা জানুন।",
 'bank-balance-check': "মিসড কল বা SMS-এ ব্যাংক ব্যালেন্স জানার নম্বর: SBI, কানাড়া ব্যাংক, ইন্ডিয়ান ব্যাংক, PNB, UCO ব্যাংক, ব্যাংক অফ ইন্ডিয়া আর অন্যান্য ব্যাংক। PFMS অ্যাকাউন্টের কথাও।",
 'bank-fd-calculator': "11টা ব্যাংকের FD ক্যালকুলেটর: SBI, HDFC, ICICI, PNB, ব্যাংক অফ বরোদা সহ নিজের ব্যাংক বাছুন, হার বসান আর দেখুন ম্যাচিউরিটি, সুদ আর TDS।",
 'bank-rd-calculator': "11টা ব্যাংকের RD ক্যালকুলেটর: SBI, HDFC, ICICI, PNB, ব্যাংক অফ বরোদা সহ নিজের ব্যাংক বাছুন, মাসিক কিস্তি থেকে দেখুন ম্যাচিউরিটি, প্রবীণ হার আর TDS।",
 'loan-emi-calculators': "হোম, গাড়ি আর পার্সোনাল লোনের ক্যালকুলেটর: মাসিক EMI, মোট সুদ আর আগাম শোধে কত সুদ বাঁচে, সব এক জায়গায়।",
 'advance-tax-calculator': "FY 2026-27-এর অ্যাডভান্স ট্যাক্সের কিস্তি, 15 মার্চ 2027-এর মধ্যে কত দিতে হবে আর 234B/234C-র সুদ হিসেব করুন। নতুন ও পুরনো ব্যবস্থা, 44AD/44ADA সহ।",
 'cagr-calculator': "CAGR ক্যালকুলেটর: শুরুর টাকা, আজকের মূল্য আর বছর বসান, দেখুন বিনিয়োগ বছরে গড়ে কত হারে বেড়েছে, মোট রিটার্ন কত আর টাকা কত বছরে দ্বিগুণ হবে।",
 'capital-gain-tax-calculator': "ক্যাপিটাল গেন ট্যাক্স ক্যালকুলেটর: কী বেচলেন, কেনা-বেচার দাম আর কত মাস রেখেছিলেন বসান, দেখুন লাভ শর্ট টার্ম না লং টার্ম, কোন হার লাগবে আর কত কর দিতে হবে।",
 'compound-interest-calculator': "চক্রবৃদ্ধি মুনাফা বা সুদ ক্যালকুলেটর: আসল টাকা, হার, বছর আর সুদ যোগের ধরন (বার্ষিক, ত্রৈমাসিক, মাসিক) বেছে দেখুন মোট টাকা, সুদ আর সরল সুদের চেয়ে কত বেশি।",
 'da-calculator': "DA ক্যালকুলেটর: {da_from_bn} থেকে চালু {da} হারে মহার্ঘ ভাতা, মাসিক বৃদ্ধি আর এরিয়ার, HRA, আর যেকোনো ফিটমেন্ট ফ্যাক্টরে অষ্টম বেতন কমিশনের বেতনের অনুমান।",
 'emi-calculator-online': "EMI ক্যালকুলেটর: লোনের টাকা, সুদের হার আর মেয়াদ বসান, দেখুন মাসিক কিস্তি, মোট সুদ আর প্রতি বছর শেষে কত লোন বাকি থাকে। হোম, গাড়ি আর পার্সোনাল লোনের জন্য।",
 'epf-calculator': "EPF ক্যালকুলেটর: বেসিক মাইনে, বয়স আর এখনকার ব্যালান্স বসান, দেখুন {epf} সুদে অবসর পর্যন্ত PF-এ কত জমবে, আপনার আর কোম্পানির ভাগ আর বছরে বছরে ব্যালান্স।",
 'hra-calculator': "HRA ছাড় ক্যালকুলেটর: বেসিক মাইনে, HRA, ভাড়া আর শহর বসান, তিনটে নিয়মে দেখুন HRA-র কতটা করমুক্ত। 2026-27 থেকে আটটা শহরে চালু 50% নিয়ম সমেত।",
 'kvp-calculator': "কিষাণ বিকাশ পত্র (KVP) ক্যালকুলেটর: টাকার অঙ্ক বসান, দেখুন {kvp} সুদে টাকা {kvp_months} মাসে দ্বিগুণ হয়ে কোন তারিখে কত পাবেন। নিয়ম, কর আর আগে ভাঙানোর কথাও।",
 'lumpsum-calculator-online': "লামসাম ক্যালকুলেটর: একবারে রাখা টাকা, আনুমানিক রিটার্ন আর বছর বসান, দেখুন পরে কত হতে পারে। ₹1 লাখ থেকে ₹10 লাখের টেবিল আর লামসাম বনাম SIP-এর তুলনাও।",
 'mahila-samman-savings-certificate-mssc-calculator': "মহিলা সম্মান সঞ্চয় পত্র (MSSC) ক্যালকুলেটর: জমার টাকা বসান, দেখুন {mssc} সুদে 2 বছর পরে কত পাবেন। 31 মার্চ 2025 থেকে নতুন জমা বন্ধ, এটি চালু সার্টিফিকেটের জন্য।",
 'national-pension-system-nps-calculator': "NPS ক্যালকুলেটর: মাসিক জমা, বয়স আর আনুমানিক রিটার্ন বসান, দেখুন 60 বছরে মোট তহবিল কত হবে, একসঙ্গে কত তুলতে পারবেন আর মাসে কত পেনশন পাবেন।",
 'national-savings-certificate-nsc-calculator': "জাতীয় সঞ্চয় পত্র (NSC) ক্যালকুলেটর: টাকা বসান, দেখুন বছরে {nsc} সুদে 5 বছর পরে কত পাবেন, প্রতি বছর কত সুদ জমে আর 80C-তে কত ছাড় মেলে।",
 'post-office-monthly-income-scheme-mis-calculator': "পোস্ট অফিস মান্থলি ইনকাম স্কিম (MIS) ক্যালকুলেটর: জমার টাকা বসান, দেখুন {mis} সুদে প্রতি মাসে কত আয় হবে। সিঙ্গল অ্যাকাউন্টে ₹9 লাখ, জয়েন্টে ₹15 লাখ পর্যন্ত।",
 'post-office-time-deposit-td-calculator': "পোস্ট অফিস টাইম ডিপোজিট (TD) ক্যালকুলেটর: টাকা আর মেয়াদ বাছুন, দেখুন প্রতি বছর কত সুদ পাবেন। হার: 1 বছরে {td1}, 2 বছরে {td2}, 3 বছরে {td3}, 5 বছরে {td5}।",
 'ppf-calculator': "PPF ক্যালকুলেটর: বছরের জমা বসান, দেখুন {ppf} সুদে 15, 20 বা 25 বছরে কত করমুক্ত টাকা দাঁড়ায়। বছরভিত্তিক টেবিল, লোন আর টাকা তোলার নিয়মও।",
 'pradhan-mantri-jeevan-jyoti-bima-yojana-pmjjby-calculator': "PMJJBY ক্যালকুলেটর: বয়স আর যোগ দেওয়ার মাস বাছুন, দেখুন প্রথম বছরের প্রিমিয়াম, 55 বছর পর্যন্ত মোট প্রিমিয়াম আর পরিবারের জন্য ₹2 লাখের কভার। নিয়ম আর দাবিও।",
 'pradhan-mantri-suraksha-bima-yojana-pmsby-calculator': "PMSBY ক্যালকুলেটর: বয়স আর পরিবারের কতজনের বিমা বসান, দেখুন বছরের প্রিমিয়াম, 70 বছর পর্যন্ত মোট প্রিমিয়াম আর দুর্ঘটনায় কত টাকা পাবেন।",
 'rd-calculator': "RD ক্যালকুলেটর: মাসের কিস্তি, সুদের হার আর মেয়াদ বসান, দেখুন মেয়াদ শেষে কত পাবেন। পোস্ট অফিস RD-তে এখন {po_rd} সুদ, ব্যাংক RD-র জন্য নিজের ব্যাংকের হার বসান।",
 'salary-calculator': "স্যালারি ক্যালকুলেটর: CTC বসান আর দেখুন PF, প্রফেশনাল ট্যাক্স, গ্র্যাচুইটি আর আয়কর কেটে মাসে হাতে কত মাইনে আসবে, নতুন বা পুরনো কর ব্যবস্থায়।",
 'sb-calculator': "সেভিংস অ্যাকাউন্ট সুদ ক্যালকুলেটর: ব্যালান্স আর হার বসান, দেখুন বছরে কত সুদ পাবেন আর FD-তে রাখলে কত বেশি পেতেন। 80TTA ছাড় আর সুইপ-ইনের সহজ কথাও।",
 'senior-citizens-savings-scheme-scss-calculator': "সিনিয়র সিটিজেন সেভিংস স্কিম (SCSS) ক্যালকুলেটর: জমার টাকা বসান, দেখুন {scss} সুদে প্রতি তিন মাসে আর প্রতি মাসে কত পাবেন। ₹30 লাখ সীমা, TDS, ফর্ম 15H আর 80C।",
 'sgb-calculator': "সভরেন গোল্ড বন্ড (SGB) ক্যালকুলেটর: গ্রাম, কেনার দাম আর আজকের সোনার দাম বসান, দেখুন ভাঙালে কত পাবেন, {sgb} সুদে কত হলো আর মোট লাভ। পুরনো বন্ডধারীদের জন্য।",
 'step-up-sip-calculator': "স্টেপ-আপ SIP ক্যালকুলেটর: শুরুর SIP, প্রতি বছরের বৃদ্ধি, আনুমানিক রিটার্ন আর বছর বসান, দেখুন শেষে কত টাকা হতে পারে আর সাধারণ SIP-এর চেয়ে কত বেশি।",
 'sukanya-samriddhi-yojana-ssy-calculator': "সুকন্যা সমৃদ্ধি যোজনা (SSY) ক্যালকুলেটর: বছরের জমা আর মেয়ের বয়স বসান, দেখুন {ssy} সুদে 21 বছরে কত করমুক্ত টাকা পাবেন। বছরভিত্তিক টেবিল আর টাকা তোলার নিয়মও।",
 'tds-calculator': "TDS ক্যালকুলেটর: পেমেন্টের ধরন আর টাকা বাছুন, দেখুন কত TDS কাটবে, কোন হার লাগবে আর কত টাকার পর কাটা শুরু হয়। ফর্ম 15G/15H, 26AS আর রিফান্ডের কথাও।",
 'xirr-calculator': "XIRR ক্যালকুলেটর: আলাদা আলাদা তারিখে রাখা SIP, এককালীন টাকা আর তোলা টাকার আসল বার্ষিক রিটার্ন বের করুন। SIP-এর সব কিস্তি একবারে নিজে থেকেই বসানো যায়।",
}
BN.update({f'{b}-{k}-calculator': t.format(b=n) for b, n in BN_BANKS.items() for k, t in BN_BANK_T.items()})

# Government schemes hub and scheme finder (p_schemes.py uses the same text; scheme guides use each JSON file's summary)
EN.update({
 'government-schemes': "Government of India schemes explained: what each gives, who can apply, how to apply on the official site and the documents needed. Search and filter.",
 'scheme-finder': "Find government schemes to look at from a few optional questions: age, state, work, gender and income. Runs in your browser; nothing is stored or sent.",
})
HI.update({
 'government-schemes': "भारत सरकार की योजनाएँ आसान भाषा में: हर योजना में क्या मिलता है, कौन आवेदन कर सकता है, आधिकारिक साइट पर आवेदन कैसे करें और कौन-से दस्तावेज़ लगेंगे।",
 'scheme-finder': "कुछ वैकल्पिक सवालों से देखें कौन-सी सरकारी योजनाएँ आपके काम की हैं: उम्र, राज्य, काम, लिंग और आमदनी। सब ब्राउज़र में चलता है, कुछ सेव या भेजा नहीं जाता।",
})
BN.update({
 'government-schemes': "ভারত সরকারের প্রকল্প সহজ ভাষায়: প্রতিটা প্রকল্পে কী মেলে, কারা আবেদন করতে পারেন, সরকারি সাইটে কীভাবে আবেদন করবেন আর কোন নথি লাগবে।",
 'scheme-finder': "কয়েকটা ঐচ্ছিক প্রশ্নে দেখুন কোন সরকারি প্রকল্প আপনার কাজে লাগতে পারে: বয়স, রাজ্য, কাজ, লিঙ্গ আর আয়। সবই ব্রাউজারে চলে, কিছু সেভ বা পাঠানো হয় না।",
})

# path (without .html) -> description, rates filled in
D = {k: v.format(**RATES) for k, v in EN.items()}
D.update({f'hi/{k}': v.format(**RATES) for k, v in HI.items()})
D.update({f'bn/{k}': v.format(**RATES) for k, v in BN.items()})


def esc(s): return html.escape(s, quote=False).replace('"', "&quot;")

def apply(path, desc):
    s = open(path, encoding='utf-8').read(); o = s; e = esc(desc)
    s, n = re.subn(r'<meta\s+name="description"\s+content="[^"]*"\s*/?>', f'<meta name="description" content="{e}">', s, count=1)
    if not n:
        s = s.replace('</title>', f'</title>\n    <meta name="description" content="{e}">', 1)
    s = re.sub(r'(<meta\s+property="og:description"\s+content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s)
    s = re.sub(r'(<meta\s+name="twitter:description"\s+content=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), s)
    if s != o: open(path, 'w', encoding='utf-8').write(s); return 1
    return 0

if __name__ == '__main__':
    bad = [k for k, v in D.items() if not 70 <= len(v) <= 165]
    bad += [k for k, v in D.items() if re.search('[०-९০-৯{}]', v)]   # Western digits only; no unfilled rate
    if bad: sys.exit('too long, too short or non-Western digits: %s' % bad)
    n = sum(apply(os.path.join(ROOT, k + '.html'), v) for k, v in D.items())
    print(f'desc_overrides: {len(D)} pages, {n} updated')
