"""Akshaya Tritiya, Mother's Day, Rabindra Jayanti, Bakrid (Eid al-Adha), Father's Day, Yoga Day and Guru Purnima."""
from wish_helpers import YEAR, inr, sip_fv
O = {}

# Guru Purnima example: ₹5,000 a month till 60, started at 25 vs 35 (assumed 12% a year).
EARLY = sip_fv(5000, 12, 35)
LATE = sip_fv(5000, 12, 25)
EARLY_IN, LATE_IN = 5000 * 12 * 35, 5000 * 12 * 25

# ---------------------------------------------------------------- Akshaya Tritiya
O['akshaya-tritiya'] = dict(
    slug='akshaya-tritiya-wishes', motif='diya', iso=f'{YEAR}-05-09',
    palettes=[['#92400e', '#d97706', '#ffffff', '#fde68a'], ['#7c2d12', '#b91c1c', '#ffffff', '#fcd34d'], ['#14532d', '#a16207', '#ffffff', '#fef08a']],
    name=('Akshaya Tritiya', 'अक्षय तृतीया', 'অক্ষয় তৃতীয়া'),
    card=('Happy Akshaya Tritiya', 'अक्षय तृतीया की हार्दिक शुभकामनाएं', 'শুভ অক্ষয় তৃতীয়া'),
    h1=('Akshaya Tritiya Wishes', 'अक्षय तृतीया की शुभकामनाएं', 'অক্ষয় তৃতীয়ার শুভেচ্ছা'),
    date=(f'Sunday, 9 May {YEAR} (Vaishakha Shukla Tritiya; muhurat timings vary by city, check your local panchang)',
          f'रविवार, 9 मई {YEAR} (वैशाख शुक्ल तृतीया; मुहूर्त का समय शहर के हिसाब से बदलता है, स्थानीय पंचांग देखें)',
          f'রবিবার, 9 মে {YEAR} (বৈশাখ শুক্লা তৃতীয়া; শুভ সময় শহর অনুযায়ী বদলায়, পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Akshaya Tritiya wishes', [
            'Happy Akshaya Tritiya! May the good things you begin today never run out.',
            'May your home be blessed with health, peace and prosperity that never fades. Happy Akshaya Tritiya.',
            'A good day to begin something new. Wishing you a bright and blessed Akshaya Tritiya.',
            'May every good deed you do today come back to you many times over. Happy Akshaya Tritiya.',
            'Wishing you lasting joy, lasting health and lasting success this Akshaya Tritiya.']),
            ('For family', [
            'Maa, Papa, may this Akshaya Tritiya bring you good health and a home that always feels full. Pranam.',
            'To my family: our real treasure is each other. Wishing us all a happy Akshaya Tritiya.',
            'May the blessings of this day stay with our family long after the puja thali is put away.']),
            ('For friends', [
            'Starting the gym, a SIP or a new hobby? Today is a good day for it. Happy Akshaya Tritiya, friend!',
            'May your friendships, like the blessings of this day, never run short. Happy Akshaya Tritiya.',
            "Here's to new beginnings and old friends. Have a lovely Akshaya Tritiya!"]),
            ('For customers and business partners', [
            'Thank you for trusting us. May this Akshaya Tritiya open new doors of growth for your family and business.',
            'Wishing our customers a prosperous Akshaya Tritiya and a year of steady, honest growth.',
            'May the partnerships we begin today grow stronger every year. Happy Akshaya Tritiya from all of us.']),
            ('For colleagues', [
            'Happy Akshaya Tritiya to the team! May every project we start this season end in success.',
            'Wishing you and your family a peaceful, prosperous Akshaya Tritiya.']),
            ('Akshaya Tritiya WhatsApp status', [
            'Good beginnings, lasting blessings. Happy Akshaya Tritiya.',
            'The richest gold is good health and a happy home.',
            'Begin today. Let it grow forever. Akshaya Tritiya wishes!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'अक्षय तृतीया की हार्दिक शुभकामनाएं! आज जो भी अच्छा शुरू करें, वह कभी कम न हो।',
            'आपके घर में सेहत, सुकून और ऐसी समृद्धि आए जो कभी न घटे। अक्षय तृतीया मुबारक।',
            'नई शुरुआत का शुभ दिन। आपको अक्षय तृतीया की ढेर सारी शुभकामनाएं।',
            'आज किया हर अच्छा काम कई गुना होकर लौटे। अक्षय तृतीया की शुभकामनाएं।',
            'अक्षय सुख, अक्षय सेहत और अक्षय सफलता की कामना के साथ, शुभ अक्षय तृतीया।']),
            ('परिवार के लिए', [
            'मां-पापा, यह अक्षय तृतीया आपको अच्छी सेहत दे और घर हमेशा भरा-भरा रहे। प्रणाम।',
            'मेरे परिवार को: हमारा असली ख़ज़ाना हम सब एक-दूसरे के लिए हैं। अक्षय तृतीया की शुभकामनाएं।',
            'पूजा की थाली समेटने के बाद भी इस दिन का आशीर्वाद हमारे घर में बना रहे।']),
            ('दोस्तों के लिए', [
            'जिम, SIP या कोई नया शौक़ शुरू करना है? आज से बढ़िया दिन नहीं। अक्षय तृतीया मुबारक, दोस्त!',
            'इस दिन के आशीर्वाद की तरह हमारी दोस्ती भी कभी कम न हो। शुभ अक्षय तृतीया।',
            'नई शुरुआतों और पुराने दोस्तों के नाम। अक्षय तृतीया की शुभकामनाएं!']),
            ('ग्राहकों और कारोबारी साथियों के लिए', [
            'हम पर भरोसा करने के लिए धन्यवाद। यह अक्षय तृतीया आपके परिवार और कारोबार के लिए तरक़्क़ी के नए रास्ते खोले।',
            'हमारे सभी ग्राहकों को समृद्ध अक्षय तृतीया और साल भर ईमानदार, स्थिर तरक़्क़ी की शुभकामनाएं।',
            'आज जो साझेदारी शुरू हो, वह हर साल और मज़बूत हो। हम सबकी ओर से अक्षय तृतीया की शुभकामनाएं।']),
            ('साथियों के लिए', [
            'पूरी टीम को अक्षय तृतीया की शुभकामनाएं! इस मौसम में शुरू हुआ हर प्रोजेक्ट कामयाब हो।',
            'आपको और आपके परिवार को शांति और समृद्धि से भरी अक्षय तृतीया की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'अच्छी शुरुआत, अक्षय आशीर्वाद। शुभ अक्षय तृतीया।',
            'सबसे क़ीमती सोना है अच्छी सेहत और ख़ुशहाल घर।',
            'आज शुरू करें, हमेशा बढ़ता रहे। अक्षय तृतीया मुबारक!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ অক্ষয় তৃতীয়া! আজ যা কিছু ভালো শুরু করবেন, তা যেন কখনো ফুরিয়ে না যায়।',
            'আপনার ঘরে আসুক সুস্বাস্থ্য, শান্তি আর এমন সমৃদ্ধি যা কোনোদিন কমে না। অক্ষয় তৃতীয়ার শুভেচ্ছা।',
            'নতুন কিছু শুরু করার শুভ দিন। আপনাকে অক্ষয় তৃতীয়ার অনেক শুভেচ্ছা।',
            'আজকের প্রতিটা ভালো কাজ বহুগুণ হয়ে ফিরে আসুক। শুভ অক্ষয় তৃতীয়া।',
            'অক্ষয় হোক সুখ, অক্ষয় হোক স্বাস্থ্য, অক্ষয় হোক সাফল্য। অক্ষয় তৃতীয়ার শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'মা, বাবা, এই অক্ষয় তৃতীয়া তোমাদের ভালো রাখুক, আর সংসার থাকুক ভরা ভরা। প্রণাম নিও।',
            'আমার পরিবারকে: আমাদের আসল সম্পদ আমরা একে অপরের জন্য। শুভ অক্ষয় তৃতীয়া।',
            'পুজোর থালা তুলে রাখার পরেও এই দিনের আশীর্বাদ যেন আমাদের ঘরে থেকে যায়।']),
            ('বন্ধুদের জন্য', [
            'জিম, SIP বা নতুন কোনো শখ শুরু করবি ভাবছিস? আজকের চেয়ে ভালো দিন নেই। শুভ অক্ষয় তৃতীয়া, বন্ধু!',
            'এই দিনের আশীর্বাদের মতো আমাদের বন্ধুত্বও যেন অক্ষয় থাকে। অক্ষয় তৃতীয়ার শুভেচ্ছা।',
            'নতুন শুরু আর পুরোনো বন্ধুদের জন্য — শুভ অক্ষয় তৃতীয়া!']),
            ('গ্রাহক ও ব্যবসায়িক সঙ্গীদের জন্য', [
            'আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ। এই অক্ষয় তৃতীয়া আপনার পরিবার ও ব্যবসায় উন্নতির নতুন দরজা খুলে দিক।',
            'আমাদের সব গ্রাহককে সমৃদ্ধ অক্ষয় তৃতীয়া আর সারা বছর সৎ, স্থির উন্নতির শুভেচ্ছা।',
            'আজ যে সম্পর্ক শুরু হলো, তা প্রতি বছর আরও মজবুত হোক। আমাদের সবার পক্ষ থেকে শুভ অক্ষয় তৃতীয়া।']),
            ('সহকর্মীদের জন্য', [
            'পুরো টিমকে অক্ষয় তৃতীয়ার শুভেচ্ছা! এই মরসুমে শুরু হওয়া প্রতিটা কাজ সফল হোক।',
            'আপনাকে ও আপনার পরিবারকে শান্তি আর সমৃদ্ধিতে ভরা অক্ষয় তৃতীয়ার শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ভালো শুরু, অক্ষয় আশীর্বাদ। শুভ অক্ষয় তৃতীয়া।',
            'সবচেয়ে দামি সোনা হলো সুস্বাস্থ্য আর হাসিখুশি সংসার।',
            'আজ শুরু হোক, চিরকাল বাড়ুক। অক্ষয় তৃতীয়ার শুভেচ্ছা!'])],
    },
    money={
        'en': '''<h2>Buying gold this Akshaya Tritiya? Compare first</h2>
                    <p>Gold is a tradition on this day, but you do not have to buy it, and it works best as a small part of your savings, not all of it. If you do buy, compare the three common ways:</p>
                    <ul>
                        <li><b>Jewellery and coins:</b> you pay making charges and GST, and get less back when you sell. Buy only hallmarked gold and keep the bill.</li>
                        <li><b>Gold ETFs and gold mutual funds:</b> no making charges or locker worries, and you can buy small amounts. ETFs need a demat account; check the fund's expense ratio.</li>
                        <li><b>Sovereign Gold Bonds:</b> no new SGBs have been issued since February 2024, but existing bonds trade on the stock exchange. Check the price and the years left before buying, and see what an SGB is worth in the <a href="sgb-calculator">SGB calculator</a>.</li>
                        <li>If you would rather start something that keeps growing, a monthly SIP is another good "akshaya" beginning. Try the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                    </ul>''',
        'hi': '''<h2>इस अक्षय तृतीया सोना ख़रीद रहे हैं? पहले तुलना करें</h2>
                    <p>इस दिन सोना ख़रीदना परंपरा है, पर ज़रूरी नहीं। सोना आपकी बचत का छोटा हिस्सा हो, पूरी बचत नहीं। ख़रीदें तो इन तीन तरीक़ों की तुलना करें:</p>
                    <ul>
                        <li><b>गहने और सिक्के:</b> मेकिंग चार्ज और GST लगता है, और बेचने पर कम मिलता है। सिर्फ़ हॉलमार्क वाला सोना लें और बिल संभालकर रखें।</li>
                        <li><b>गोल्ड ETF और गोल्ड म्यूचुअल फ़ंड:</b> न मेकिंग चार्ज, न लॉकर की चिंता, और थोड़ी रकम से भी ख़रीद सकते हैं। ETF के लिए डीमैट खाता चाहिए; फ़ंड का ख़र्च अनुपात (expense ratio) देखें।</li>
                        <li><b>सॉवरेन गोल्ड बॉन्ड:</b> फ़रवरी 2024 के बाद नए SGB जारी नहीं हुए, पर पुराने बॉन्ड स्टॉक एक्सचेंज पर ख़रीदे-बेचे जाते हैं। ख़रीदने से पहले भाव और बची हुई अवधि देखें, और <a href="/hi/sgb-calculator">SGB कैलकुलेटर</a> में हिसाब लगाएं।</li>
                        <li>अगर कुछ ऐसा शुरू करना हो जो बढ़ता ही रहे, तो हर महीने की SIP भी एक "अक्षय" शुरुआत है। <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> आज़माएं।</li>
                    </ul>''',
        'bn': '''<h2>এই অক্ষয় তৃতীয়ায় সোনা কিনছেন? আগে তুলনা করুন</h2>
                    <p>এই দিনে সোনা কেনা রীতি, কিন্তু বাধ্যতামূলক নয়। সোনা থাকুক সঞ্চয়ের ছোট একটা অংশ হয়ে, পুরোটা নয়। কিনলে তিনটে উপায় মিলিয়ে দেখুন:</p>
                    <ul>
                        <li><b>গয়না আর কয়েন:</b> মজুরি (মেকিং চার্জ) আর GST লাগে, বিক্রির সময় কম ফেরত পাওয়া যায়। শুধু হলমার্ক করা সোনা কিনুন, বিলটা রেখে দিন।</li>
                        <li><b>গোল্ড ETF ও গোল্ড মিউচুয়াল ফান্ড:</b> মজুরি নেই, লকারের ঝামেলা নেই, অল্প টাকাতেও কেনা যায়। ETF-এর জন্য ডিম্যাট অ্যাকাউন্ট লাগে; ফান্ডের খরচের হার (expense ratio) দেখে নিন।</li>
                        <li><b>সভরেন গোল্ড বন্ড:</b> ফেব্রুয়ারি 2024-এর পর নতুন SGB আর ছাড়া হয়নি, তবে পুরোনো বন্ড স্টক এক্সচেঞ্জে কেনাবেচা হয়। কেনার আগে দাম আর বাকি মেয়াদ দেখুন, আর <a href="/bn/sgb-calculator">SGB ক্যালকুলেটরে</a> হিসেব করে নিন।</li>
                        <li>যদি এমন কিছু শুরু করতে চান যা বাড়তেই থাকবে, মাসিক SIP-ও একটা "অক্ষয়" শুরু। <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটর</a> চালিয়ে দেখুন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Akshaya Tritiya in {YEAR}?', f'Akshaya Tritiya is on Sunday, 9 May {YEAR}. It falls on the third lunar day (tritiya) of the bright half of Vaishakha, so the date changes every year. Puja and muhurat timings differ by city; check a local panchang.'),
               ('What does Akshaya Tritiya mean?', '"Akshaya" means "that which never diminishes". The day is considered auspicious for new beginnings, charity and buying gold or property, in the belief that what is started on this day keeps growing. Jains also mark the day, remembering Lord Rishabhadeva breaking his long fast with sugarcane juice.'),
               ('Is it necessary to buy gold on Akshaya Tritiya?', 'No. Buying gold is a popular custom, not a rule. Many families mark the day with a puja, charity or starting a savings plan instead. If you buy gold, compare jewellery, gold funds and Sovereign Gold Bonds first.'),
               ('Can I make an Akshaya Tritiya card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it on WhatsApp. It is free and works in your browser.')],
        'hi': [(f'{YEAR} में अक्षय तृतीया कब है?', f'अक्षय तृतीया रविवार, 9 मई {YEAR} को है। यह वैशाख शुक्ल पक्ष की तृतीया को पड़ती है, इसलिए तारीख़ हर साल बदलती है। पूजा और मुहूर्त का समय शहर के हिसाब से अलग होता है; स्थानीय पंचांग देखें।'),
               ('अक्षय तृतीया का मतलब क्या है?', '"अक्षय" का मतलब है "जो कभी कम न हो"। यह दिन नई शुरुआत, दान और सोना या संपत्ति ख़रीदने के लिए शुभ माना जाता है, इस विश्वास के साथ कि आज शुरू किया काम बढ़ता ही रहता है। जैन समाज भी इस दिन को मनाता है, जब भगवान ऋषभदेव ने लंबे उपवास के बाद गन्ने के रस से पारणा किया था।'),
               ('क्या अक्षय तृतीया पर सोना ख़रीदना ज़रूरी है?', 'नहीं। सोना ख़रीदना लोकप्रिय रिवाज है, नियम नहीं। कई परिवार पूजा, दान या कोई बचत योजना शुरू करके यह दिन मनाते हैं। सोना लें तो पहले गहने, गोल्ड फ़ंड और सॉवरेन गोल्ड बॉन्ड की तुलना कर लें।'),
               ('क्या अपने नाम वाला अक्षय तृतीया कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम लिखें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड करें या व्हाट्सऐप पर शेयर करें। यह मुफ़्त है और ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে অক্ষয় তৃতীয়া কবে?', f'অক্ষয় তৃতীয়া রবিবার, 9 মে {YEAR}। এটি বৈশাখ মাসের শুক্লপক্ষের তৃতীয়া তিথিতে পড়ে, তাই তারিখ প্রতি বছর বদলায়। পুজোর সময় শহর অনুযায়ী আলাদা; পঞ্জিকা দেখে নিন।'),
               ('অক্ষয় তৃতীয়া কথার মানে কী?', '"অক্ষয়" মানে "যার ক্ষয় নেই"। নতুন কাজ শুরু, দান আর সোনা বা সম্পত্তি কেনার জন্য দিনটিকে শুভ মনে করা হয়, এই বিশ্বাসে যে আজ শুরু করা কাজ বাড়তেই থাকে। জৈনরাও দিনটি পালন করেন, ভগবান ঋষভদেবের দীর্ঘ উপবাস শেষে আখের রস দিয়ে পারণের স্মরণে।'),
               ('অক্ষয় তৃতীয়ায় কি সোনা কিনতেই হবে?', 'না। সোনা কেনা জনপ্রিয় রীতি, নিয়ম নয়। অনেক পরিবার পুজো, দান বা কোনো সঞ্চয় শুরু করে দিনটি পালন করেন। সোনা কিনলে আগে গয়না, গোল্ড ফান্ড আর সভরেন গোল্ড বন্ড মিলিয়ে দেখুন।'),
               ('নিজের নাম দিয়ে অক্ষয় তৃতীয়ার কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে, ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- Mother's Day
O['mothers-day'] = dict(
    slug='mothers-day-wishes', motif='heart', iso=f'{YEAR}-05-09',
    palettes=[['#9d174d', '#e11d48', '#ffffff', '#fecdd3'], ['#6b21a8', '#c026d3', '#ffffff', '#fbcfe8'], ['#7f1d1d', '#c2410c', '#ffffff', '#fed7aa']],
    name=("Mother's Day", 'मदर्स डे', 'মাতৃ দিবস'),
    card=("Happy Mother's Day", 'मदर्स डे की शुभकामनाएं', 'শুভ মাতৃ দিবস'),
    h1=("Mother's Day Wishes", 'मदर्स डे की शुभकामनाएं और संदेश', 'মাতৃ দিবসের শুভেচ্ছা'),
    date=(f"Sunday, 9 May {YEAR} (second Sunday of May)", f'रविवार, 9 मई {YEAR} (मई का दूसरा रविवार)', f'রবিবার, 9 মে {YEAR} (মে মাসের দ্বিতীয় রবিবার)'),
    sections={
        'en': [("Short Mother's Day wishes", [
            "Happy Mother's Day, Maa. Everything good in me started with you.",
            "You gave me roots and wings. Thank you, and Happy Mother's Day.",
            "To the woman who never takes a day off: today is yours. Happy Mother's Day!",
            "Your love is my safest place. Happy Mother's Day, Mom.",
            "No calculator can measure what you have given me. Happy Mother's Day."]),
            ('From a son or daughter', [
            "Maa, you said no to so many things for yourself so we could say yes to ours. Thank you. Happy Mother's Day.",
            "I still call you first with every good news and every bad day. Never stop picking up, Maa.",
            "Living far from home has taught me how much you did without us ever noticing. Happy Mother's Day.",
            'Today, please let us cook, clean and fuss over you. Just for once, rest.']),
            ('For a new mother, wife or friend', [
            "Happy first Mother's Day! The sleepless nights are real, and so is the love. You are doing beautifully.",
            "To my wife: watching you be a mother makes me love you more every day. Happy Mother's Day.",
            "To every friend raising little humans with patience and humour: Happy Mother's Day."]),
            ('For grandmother and mother-in-law', [
            "Nani, your stories and your pickles made my childhood. Happy Mother's Day to the mother of my mother.",
            "To my mother-in-law: thank you for welcoming me as your own. Happy Mother's Day.",
            "Dadi, your blessings are the first thing I want on every big day. Happy Mother's Day."]),
            ("Mother's Day WhatsApp status", [
            'Home is wherever my mother is.',
            'Her love, my strength. Happy Mother\'s Day.',
            'First teacher, first friend, forever Maa.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'हैप्पी मदर्स डे, मां। मुझमें जो कुछ अच्छा है, उसकी शुरुआत आपसे हुई।',
            'आपने मुझे जड़ें भी दीं और पंख भी। शुक्रिया मां, मदर्स डे मुबारक।',
            'जिसकी कभी छुट्टी नहीं होती, आज का दिन उसी के नाम। हैप्पी मदर्स डे, मां!',
            'आपकी गोद आज भी मेरी सबसे सुरक्षित जगह है। मदर्स डे की शुभकामनाएं।',
            'आपने जो दिया, उसका हिसाब कोई कैलकुलेटर नहीं लगा सकता। हैप्पी मदर्स डे।']),
            ('बेटे या बेटी की ओर से', [
            'मां, आपने अपने लिए कितनी चीज़ों को ना कहा ताकि हम अपने सपनों को हां कह सकें। शुक्रिया, हैप्पी मदर्स डे।',
            'हर ख़ुशख़बरी और हर बुरे दिन पर आज भी सबसे पहले आपको ही फ़ोन करता हूं। बस यूं ही फ़ोन उठाती रहना, मां।',
            'घर से दूर रहकर समझ आया कि आप बिना बताए कितना कुछ करती थीं। मदर्स डे की शुभकामनाएं।',
            'आज खाना हम बनाएंगे, काम हम करेंगे, आप बस आराम कीजिए। हैप्पी मदर्स डे, मां।']),
            ('नई मां, पत्नी या सहेली के लिए', [
            'पहला मदर्स डे मुबारक! रातों की नींद भले कम हो, प्यार कहीं ज़्यादा है। तुम बहुत अच्छा कर रही हो।',
            'मेरी पत्नी को: तुम्हें मां बनते देखकर तुमसे रोज़ और प्यार हो जाता है। हैप्पी मदर्स डे।',
            'धैर्य और हंसी के साथ बच्चों को बड़ा कर रही हर सहेली को मदर्स डे की शुभकामनाएं।']),
            ('नानी, दादी और सास के लिए', [
            'नानी, आपकी कहानियों और अचार ने मेरा बचपन बनाया। मां की मां को हैप्पी मदर्स डे।',
            'मम्मीजी, मुझे अपनी बेटी की तरह अपनाने के लिए धन्यवाद। मदर्स डे की शुभकामनाएं।',
            'दादी, हर बड़े दिन पर सबसे पहले आपका आशीर्वाद चाहिए। हैप्पी मदर्स डे।']),
            ('व्हाट्सऐप स्टेटस', [
            'जहां मां है, वहीं घर है।',
            'उसका प्यार, मेरी ताक़त। हैप्पी मदर्स डे।',
            'पहली टीचर, पहली दोस्त, हमेशा की मां।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ মাতৃ দিবস, মা। আমার মধ্যে যা কিছু ভালো, তার শুরু তোমার কাছ থেকেই।',
            'তুমি আমাকে শিকড়ও দিয়েছ, ডানাও দিয়েছ। ধন্যবাদ মা, শুভ মাতৃ দিবস।',
            'যার কোনোদিন ছুটি নেই, আজকের দিনটা তার। শুভ মাতৃ দিবস, মা!',
            'তোমার কোলই আজও আমার সবচেয়ে নিরাপদ জায়গা। মাতৃ দিবসের শুভেচ্ছা।',
            'তুমি যা দিয়েছ, তার হিসেব কোনো ক্যালকুলেটর কষতে পারবে না। শুভ মাতৃ দিবস।']),
            ('ছেলে বা মেয়ের পক্ষ থেকে', [
            'মা, নিজের কত কিছুতে তুমি "না" বলেছ, যাতে আমরা নিজেদের স্বপ্নে "হ্যাঁ" বলতে পারি। ধন্যবাদ, শুভ মাতৃ দিবস।',
            'ভালো খবর হোক বা খারাপ দিন, আজও সবার আগে তোমাকেই ফোন করি। এভাবেই ফোনটা ধরো, মা।',
            'বাড়ি থেকে দূরে এসে বুঝেছি, না বলে তুমি কত কিছু করতে। মাতৃ দিবসের শুভেচ্ছা।',
            'আজ রান্না আমরা করব, কাজও আমরা সামলাব। তুমি শুধু একটু বিশ্রাম নাও, মা।']),
            ('নতুন মা, স্ত্রী বা বন্ধুর জন্য', [
            'প্রথম মাতৃ দিবসের শুভেচ্ছা! রাতের ঘুম কমেছে ঠিকই, ভালোবাসা বেড়েছে তার চেয়ে অনেক বেশি। তুমি দারুণ করছ।',
            'আমার স্ত্রীকে: তোমাকে মা হয়ে উঠতে দেখে রোজ নতুন করে ভালোবাসি। শুভ মাতৃ দিবস।',
            'ধৈর্য আর হাসিমুখে ছোট্ট মানুষগুলোকে বড় করছে যে বন্ধুরা, তাদের সবাইকে মাতৃ দিবসের শুভেচ্ছা।']),
            ('দিদিমা, ঠাকুমা আর শাশুড়ি মায়ের জন্য', [
            'দিদা, তোমার গল্প আর আচারেই আমার ছেলেবেলা। মায়ের মাকে শুভ মাতৃ দিবস।',
            'মা, আমাকে নিজের মেয়ের মতো আপন করে নেওয়ার জন্য ধন্যবাদ। শুভ মাতৃ দিবস।',
            'ঠাম্মা, জীবনের প্রতিটা বড় দিনে সবার আগে তোমার আশীর্বাদ চাই। মাতৃ দিবসের শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'যেখানে মা, সেখানেই বাড়ি।',
            'মায়ের ভালোবাসাই আমার শক্তি। শুভ মাতৃ দিবস।',
            'প্রথম শিক্ষক, প্রথম বন্ধু, চিরকালের মা।'])],
    },
    money={
        'en': '''<h2>A gift that lasts: financial security for Maa</h2>
                    <p>Flowers and cake are lovely. This year, also make sure your mother has money of her own and is protected if she falls ill.</p>
                    <ul>
                        <li>If she is 60 or older, look at the Senior Citizens' Savings Scheme for steady income. See what she would receive in the <a href="senior-citizens-savings-scheme-scss-calculator">SCSS calculator</a>.</li>
                        <li>A fixed deposit in her name keeps money safe and easy to reach. Compare tenures in the <a href="fixed-deposit-fd-calculator">FD calculator</a>.</li>
                        <li>Check that she has her own health insurance, not just cover through someone's job, and that she knows how to make a claim.</li>
                        <li>Make sure she is a nominee where she should be and knows where every account and policy is kept.</li>
                    </ul>''',
        'hi': '''<h2>ऐसा तोहफ़ा जो काम आए: मां की आर्थिक सुरक्षा</h2>
                    <p>फूल और केक अच्छे हैं। इस साल यह भी पक्का करें कि मां के पास अपना पैसा हो और बीमारी में वे सुरक्षित रहें।</p>
                    <ul>
                        <li>अगर मां 60 साल या उससे ज़्यादा की हैं, तो नियमित आमदनी के लिए सीनियर सिटिज़न्स सेविंग्स स्कीम देखें। <a href="/hi/senior-citizens-savings-scheme-scss-calculator">SCSS कैलकुलेटर</a> में देखें कितना मिलेगा।</li>
                        <li>उनके नाम की FD पैसा सुरक्षित और ज़रूरत पर आसानी से उपलब्ध रखती है। अवधि की तुलना <a href="/hi/fixed-deposit-fd-calculator">FD कैलकुलेटर</a> में करें।</li>
                        <li>देखें कि उनका अपना हेल्थ इंश्योरेंस हो, सिर्फ़ किसी की नौकरी वाला कवर नहीं, और उन्हें क्लेम करना आता हो।</li>
                        <li>पक्का करें कि जहां ज़रूरी हो वहां वे नॉमिनी हैं और उन्हें हर खाते और पॉलिसी की जानकारी है।</li>
                    </ul>''',
        'bn': '''<h2>যে উপহার কাজে লাগে: মায়ের আর্থিক নিরাপত্তা</h2>
                    <p>ফুল আর কেক তো থাকবেই। এ বছর এটাও নিশ্চিত করুন যে মায়ের নিজের টাকা আছে, আর অসুখবিসুখে তিনি সুরক্ষিত।</p>
                    <ul>
                        <li>মায়ের বয়স 60 বা তার বেশি হলে নিয়মিত আয়ের জন্য সিনিয়র সিটিজেনস সেভিংস স্কিম দেখুন। কত পাবেন, দেখুন <a href="/bn/senior-citizens-savings-scheme-scss-calculator">SCSS ক্যালকুলেটরে</a>।</li>
                        <li>তাঁর নামে FD টাকা নিরাপদ রাখে, দরকারে হাতের কাছেও থাকে। মেয়াদ মিলিয়ে দেখুন <a href="/bn/fixed-deposit-fd-calculator">FD ক্যালকুলেটরে</a>।</li>
                        <li>দেখে নিন তাঁর নিজের স্বাস্থ্যবিমা আছে কি না, শুধু কারও অফিসের কভারের ওপর ভরসা নয়, আর ক্লেম কীভাবে করতে হয় তিনি জানেন কি না।</li>
                        <li>যেখানে দরকার সেখানে তিনি নমিনি কি না, আর প্রতিটা অ্যাকাউন্ট ও পলিসির খোঁজ তিনি জানেন কি না, মিলিয়ে নিন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f"When is Mother's Day in {YEAR}?", f"Mother's Day in India is on Sunday, 9 May {YEAR}. It is celebrated on the second Sunday of May, so the date changes every year."),
               ("How did Mother's Day start?", "The modern Mother's Day began in the United States, where Anna Jarvis campaigned for a day to honour mothers after her own mother's death. It became an official US holiday in 1914, and India follows the same second-Sunday-of-May date."),
               ("What is a thoughtful Mother's Day gift?", "Time together, a handwritten note, or something that protects her: a health insurance policy, an FD in her name, or help organising her accounts. Add a card made on this page."),
               ("Can I make a Mother's Day card with my name?", 'Yes. Use the card maker at the top of this page: add your name or hers, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में मदर्स डे कब है?', f'भारत में मदर्स डे रविवार, 9 मई {YEAR} को है। यह मई के दूसरे रविवार को मनाया जाता है, इसलिए तारीख़ हर साल बदलती है।'),
               ('मदर्स डे की शुरुआत कैसे हुई?', 'आज का मदर्स डे अमेरिका से शुरू हुआ, जहां ऐना जार्विस ने अपनी मां के निधन के बाद माताओं के सम्मान में एक दिन के लिए अभियान चलाया। 1914 में यह अमेरिका में आधिकारिक छुट्टी बना, और भारत में भी मई का दूसरा रविवार ही मनाया जाता है।'),
               ('मदर्स डे पर अच्छा तोहफ़ा क्या हो?', 'साथ बिताया समय, हाथ से लिखी चिट्ठी, या कुछ ऐसा जो उन्हें सुरक्षित रखे: हेल्थ इंश्योरेंस, उनके नाम की FD, या उनके खाते-काग़ज़ व्यवस्थित करने में मदद। साथ में इस पेज से बना कार्ड भेजें।'),
               ('क्या अपने नाम वाला मदर्स डे कार्ड बना सकते हैं?', 'हां। ऊपर दिए कार्ड मेकर में अपना या मां का नाम लिखें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और ब्राउज़र में बनता है।')],
        'bn': [(f'{YEAR} সালে মাতৃ দিবস কবে?', f'ভারতে মাতৃ দিবস রবিবার, 9 মে {YEAR}। মে মাসের দ্বিতীয় রবিবার পালিত হয়, তাই তারিখ প্রতি বছর বদলায়।'),
               ('মাতৃ দিবসের শুরু কীভাবে?', 'আজকের মাতৃ দিবসের শুরু আমেরিকায়। অ্যানা জার্ভিস নিজের মায়ের মৃত্যুর পর মায়েদের সম্মানে একটি দিনের দাবিতে প্রচার করেছিলেন। 1914 সালে এটি আমেরিকায় সরকারি ছুটির দিন হয়, আর ভারতেও মে মাসের দ্বিতীয় রবিবারই পালিত হয়।'),
               ('মাতৃ দিবসে কী উপহার দেওয়া যায়?', 'একসঙ্গে কাটানো সময়, হাতে লেখা চিঠি, বা এমন কিছু যা তাঁকে সুরক্ষিত রাখে: স্বাস্থ্যবিমা, তাঁর নামে FD, বা তাঁর অ্যাকাউন্ট-কাগজপত্র গুছিয়ে দেওয়া। সঙ্গে এই পাতা থেকে বানানো কার্ড পাঠান।'),
               ('নিজের নাম দিয়ে মাতৃ দিবসের কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে আপনার বা মায়ের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- Rabindra Jayanti
O['rabindra-jayanti'] = dict(
    slug='rabindra-jayanti-wishes', motif='book', iso=f'{YEAR}-05-09',
    palettes=[['#7c2d12', '#b45309', '#ffffff', '#fde68a'], ['#1e3a8a', '#4338ca', '#ffffff', '#fef3c7'], ['#14532d', '#15803d', '#ffffff', '#fde047']],
    name=('Rabindra Jayanti', 'रवींद्र जयंती', 'রবীন্দ্র জয়ন্তী'),
    card=('Happy Rabindra Jayanti', 'रवींद्र जयंती की शुभकामनाएं', 'শুভ পঁচিশে বৈশাখ'),
    h1=('Rabindra Jayanti Wishes', 'रवींद्र जयंती की शुभकामनाएं', 'রবীন্দ্র জয়ন্তী ও পঁচিশে বৈশাখের শুভেচ্ছা'),
    date=(f'25 Boishakh: Sunday, 9 May {YEAR} in West Bengal (Tagore was born on 7 May 1861; some places mark 7 May)',
          f'25 बैशाख: पश्चिम बंगाल में रविवार, 9 मई {YEAR} (टैगोर का जन्म 7 मई 1861 को हुआ था; कुछ जगह 7 मई को मनाते हैं)',
          f'পঁচিশে বৈশাখ: রবিবার, 9 মে {YEAR} (পঞ্জিকা অনুযায়ী 8 বা 9 মে হতে পারে; ইংরেজি ক্যালেন্ডারে জন্মদিন 7 মে 1861)'),
    sections={
        'en': [('Short Rabindra Jayanti wishes', [
            'Happy Rabindra Jayanti! May the songs of Gurudev keep our hearts open and our minds free.',
            'On 25 Boishakh, we remember the poet who taught India to sing. Shubho Rabindra Jayanti.',
            'May your life have the music, courage and gentleness Tagore wrote about. Happy Rabindra Jayanti.',
            'A poem in the morning, a song in the evening: that is how we celebrate Gurudev. Happy Rabindra Jayanti.',
            'Remembering Rabindranath Tagore, whose words still feel like they were written for today.']),
            ('Tribute messages', [
            'Poet, painter, composer, teacher and thinker. Rabindranath Tagore showed that one life can hold many worlds.',
            'He gave India its national anthem and Bangladesh its own. Few writers have meant so much to so many.',
            'Tagore believed learning should happen under open skies, not only inside walls. Santiniketan still carries that dream.',
            '"Where the mind is without fear and the head is held high": may we keep working for the country he imagined.']),
            ('For family and friends', [
            'Remember the Rabindra Jayanti programmes at school, the dance practice and the borrowed dhuti? Happy 25 Boishakh, friend!',
            'Maa, thank you for filling our home with Rabindrasangeet every Sunday morning. Shubho Rabindra Jayanti.',
            'May our children grow up with Tagore on their bookshelves and his songs on their lips.']),
            ('For students, teachers and colleagues', [
            "To every teacher who made us read Tagore slowly and feel every word: Happy Rabindra Jayanti.",
            'Happy Rabindra Jayanti to the team. Here is to curiosity, creativity and the courage to walk alone when needed.',
            'May we learn, like Gurudev, to keep questioning and keep creating.']),
            ('Rabindra Jayanti WhatsApp status', [
            'Today the whole of Bengal sings. Happy 25 Boishakh.',
            'Gurudev lives on in every song we hum without thinking.',
            'A free mind, a fearless heart. Happy Rabindra Jayanti.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'रवींद्र जयंती की शुभकामनाएं! गुरुदेव के गीत हमारे दिलों को खुला और मन को आज़ाद रखें।',
            '25 बैशाख को उस कवि को नमन, जिसने भारत को गाना सिखाया। रवींद्र जयंती की शुभकामनाएं।',
            'आपके जीवन में वही संगीत, हिम्मत और कोमलता हो, जिसके बारे में टैगोर ने लिखा। शुभ रवींद्र जयंती।',
            'सुबह एक कविता, शाम को एक गीत: यही है गुरुदेव को याद करने का सबसे सुंदर तरीक़ा।',
            'रवींद्रनाथ टैगोर को याद करते हुए, जिनके शब्द आज भी आज के लिए लिखे लगते हैं।']),
            ('श्रद्धांजलि संदेश', [
            'कवि, चित्रकार, संगीतकार, शिक्षक और विचारक। रवींद्रनाथ टैगोर ने दिखाया कि एक जीवन में कई दुनिया समा सकती हैं।',
            'उन्होंने भारत को राष्ट्रगान दिया और बांग्लादेश को भी। बहुत कम लेखक इतने लोगों के लिए इतना मायने रखते हैं।',
            'टैगोर मानते थे कि पढ़ाई सिर्फ़ दीवारों के भीतर नहीं, खुले आसमान के नीचे भी हो। शांतिनिकेतन आज भी वह सपना संजोए है।',
            'जहां मन भय से मुक्त हो और सिर ऊंचा रहे, गुरुदेव के सपनों का वह देश बनाने में हम सब लगे रहें।']),
            ('परिवार और दोस्तों के लिए', [
            'स्कूल का रवींद्र जयंती कार्यक्रम, नाच की रिहर्सल और उधार की धोती याद है? शुभ रवींद्र जयंती, दोस्त!',
            'मां, हर रविवार सुबह घर को रवींद्र संगीत से भर देने के लिए शुक्रिया। रवींद्र जयंती की शुभकामनाएं।',
            'हमारे बच्चों की किताबों की अलमारी में टैगोर हों और होंठों पर उनके गीत।']),
            ('विद्यार्थियों, शिक्षकों और साथियों के लिए', [
            'हर उस शिक्षक को, जिसने टैगोर को धीरे-धीरे पढ़ना और हर शब्द महसूस करना सिखाया: रवींद्र जयंती की शुभकामनाएं।',
            'पूरी टीम को रवींद्र जयंती की शुभकामनाएं। जिज्ञासा, रचनात्मकता और ज़रूरत पड़ने पर अकेले चल पड़ने की हिम्मत के नाम।',
            'गुरुदेव की तरह हम भी सवाल पूछते रहें और कुछ नया रचते रहें।']),
            ('व्हाट्सऐप स्टेटस', [
            'आज पूरा बंगाल गा रहा है। रवींद्र जयंती की शुभकामनाएं।',
            'गुरुदेव हर उस गीत में ज़िंदा हैं जिसे हम अनजाने में गुनगुनाते हैं।',
            'आज़ाद मन, निडर दिल। रवींद्र जयंती की शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ পঁচিশে বৈশাখ! কবিগুরুর গান আমাদের মন খোলা আর ভাবনা মুক্ত রাখুক।',
            'যে কবি আমাদের গাইতে শিখিয়েছেন, পঁচিশে বৈশাখে তাঁকে প্রণাম। শুভ রবীন্দ্র জয়ন্তী।',
            'রবীন্দ্রনাথের লেখার মতো সুর, সাহস আর কোমলতা থাকুক আপনার জীবনে। রবীন্দ্র জয়ন্তীর শুভেচ্ছা।',
            'সকালে একটা কবিতা, সন্ধেয় একটা গান — এভাবেই কবিগুরুকে মনে রাখি। শুভ পঁচিশে বৈশাখ।',
            'রবি ঠাকুরের জন্মদিনে প্রণাম, যাঁর কথা আজও মনে হয় আজকের জন্যই লেখা।',
            'আজ ঘরে ঘরে গীতবিতান খোলা, গলায় গলায় রবীন্দ্রসংগীত। শুভ রবীন্দ্র জয়ন্তী।']),
            ('শ্রদ্ধার্ঘ্য', [
            'কবি, চিত্রশিল্পী, সুরকার, শিক্ষক, দার্শনিক — রবীন্দ্রনাথ দেখিয়েছেন, একটা জীবনে কত পৃথিবী ধরে।',
            'ভারতের জাতীয় সংগীত তাঁর লেখা, বাংলাদেশের "আমার সোনার বাংলা"-ও। এত মানুষের এত আপন আর কোন লেখক?',
            'চার দেওয়ালের বাইরে, খোলা আকাশের নিচে শেখার স্বপ্ন দেখেছিলেন তিনি। শান্তিনিকেতন আজও সেই স্বপ্ন বয়ে চলে।',
            'সুখে-দুঃখে, প্রেমে-বিরহে, পুজোয়-প্রকৃতিতে — যে মুহূর্তেই থাকি, তাঁর একটা গান ঠিক খুঁজে পাই। প্রণাম কবিগুরু।',
            'নোবেলজয়ী প্রথম এশীয় সাহিত্যিক, অথচ আমাদের কাছে তিনি ঘরের মানুষ, আমাদের রবি ঠাকুর।']),
            ('পরিবার ও বন্ধুদের জন্য', [
            'মনে আছে স্কুলের পঁচিশে বৈশাখ, নাচের মহড়া, ধার করা ধুতি-শাড়ি আর ভুলে যাওয়া আবৃত্তি? শুভ রবীন্দ্র জয়ন্তী, বন্ধু!',
            'মা, প্রতি রবিবার সকালে ঘর রবীন্দ্রসংগীতে ভরিয়ে রাখার জন্য ধন্যবাদ। শুভ পঁচিশে বৈশাখ।',
            'আমাদের ছোটদের বইয়ের তাকে থাকুক সহজ পাঠ আর শিশু ভোলানাথ, মুখে থাকুক রবি ঠাকুরের গান।',
            'পাড়ার মঞ্চে আজ আবার "যদি তোর ডাক শুনে কেউ না আসে তবে একলা চলো রে" — শুভেচ্ছা রইল সব শিল্পীকে।']),
            ('ছাত্রছাত্রী, শিক্ষক ও সহকর্মীদের জন্য', [
            'যে শিক্ষকেরা রবীন্দ্রনাথকে ধীরে পড়তে আর প্রতিটা শব্দ অনুভব করতে শিখিয়েছেন, তাঁদের সবাইকে পঁচিশে বৈশাখের প্রণাম।',
            'পুরো টিমকে রবীন্দ্র জয়ন্তীর শুভেচ্ছা। কৌতূহল, সৃষ্টিশীলতা আর দরকারে একলা চলার সাহস থাকুক আমাদের সবার।',
            'কবিগুরুর মতো আমরাও যেন প্রশ্ন করা আর নতুন কিছু গড়া থামিয়ে না দিই।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'আজ সারা বাংলা গান গাইছে। শুভ পঁচিশে বৈশাখ।',
            'যে গান না ভেবেই গুনগুন করি, কবিগুরু বেঁচে আছেন তার মধ্যেই।',
            'মুক্ত মন, নির্ভয় হৃদয়। শুভ রবীন্দ্র জয়ন্তী।',
            'বৈশাখের রোদে রবির আলো। প্রণাম কবিগুরু।'])],
    },
    money={
        'en': '''<h2>A Tagore lesson for your money: walk your own path</h2>
                    <p>Tagore built Santiniketan slowly, with patience and a long view. Good money habits work the same way: small, steady steps that you keep taking even when no one is watching.</p>
                    <ul>
                        <li>Fund what you love: if music, art or books matter to you or your child, set a monthly goal for them. The <a href="goal-sip-calculator">goal SIP calculator</a> shows how much to save.</li>
                        <li>Start small and raise it every year as your income grows. See the difference in the <a href="step-up-sip-calculator">step-up SIP calculator</a>.</li>
                        <li>Keep long-term savings like the <a href="ppf-calculator">PPF</a> going year after year; patience does most of the work.</li>
                    </ul>''',
        'hi': '''<h2>पैसे के लिए टैगोर की सीख: अपनी राह ख़ुद चुनें</h2>
                    <p>टैगोर ने शांतिनिकेतन धीरे-धीरे, धैर्य और दूर की सोच के साथ बनाया। पैसे की अच्छी आदतें भी ऐसी ही होती हैं: छोटे, लगातार क़दम, जो कोई देखे या न देखे, आप उठाते रहें।</p>
                    <ul>
                        <li>जो पसंद है उसके लिए बचाएं: संगीत, कला या किताबें आपके या बच्चे के लिए अहम हैं, तो उनके लिए हर महीने का लक्ष्य तय करें। <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> बताएगा कितना बचाना है।</li>
                        <li>छोटी रकम से शुरू करें और आमदनी बढ़ने पर हर साल बढ़ाएं। फ़र्क़ <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> में देखें।</li>
                        <li><a href="/hi/ppf-calculator">PPF</a> जैसी लंबी बचत साल-दर-साल चलाते रहें; ज़्यादातर काम धैर्य ही करता है।</li>
                    </ul>''',
        'bn': '''<h2>টাকার ব্যাপারে রবীন্দ্রনাথের শিক্ষা: নিজের পথে চলো</h2>
                    <p>রবীন্দ্রনাথ শান্তিনিকেতন গড়েছিলেন ধীরে, ধৈর্য ধরে, অনেক দূরের কথা ভেবে। টাকার ভালো অভ্যেসও তেমনই: ছোট ছোট, নিয়মিত পা ফেলা, কেউ দেখুক বা না দেখুক।</p>
                    <ul>
                        <li>যা ভালোবাসেন, তার জন্য জমান: গান, ছবি আঁকা বা বই যদি আপনার বা সন্তানের কাছে জরুরি হয়, তার জন্য মাসিক লক্ষ্য ঠিক করুন। কত জমাতে হবে দেখাবে <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটর</a>।</li>
                        <li>অল্প দিয়ে শুরু করুন, আয় বাড়লে প্রতি বছর বাড়ান। তফাতটা দেখুন <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটরে</a>।</li>
                        <li><a href="/bn/ppf-calculator">PPF</a>-এর মতো দীর্ঘমেয়াদি সঞ্চয় বছরের পর বছর চালিয়ে যান; বেশিরভাগ কাজটা ধৈর্যই করে দেয়।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Rabindra Jayanti in {YEAR}?', f'In West Bengal, Rabindra Jayanti is celebrated on 25 Boishakh of the Bengali calendar, which falls on Sunday, 9 May {YEAR}. Tagore was born on 7 May 1861, so some places mark 7 May. Check your local calendar.'),
               ('Who was Rabindranath Tagore?', 'Rabindranath Tagore (1861 to 1941) was a poet, writer, composer, painter and educator from Kolkata. He won the Nobel Prize in Literature in 1913 for Gitanjali, the first non-European to do so. He wrote Jana Gana Mana, India\'s national anthem, and Amar Shonar Bangla, the national anthem of Bangladesh, and founded Visva-Bharati at Santiniketan.'),
               ('How is Rabindra Jayanti celebrated?', 'With songs (Rabindrasangeet), dance dramas, recitations and plays in schools, neighbourhoods and homes, especially across West Bengal, Tripura and Bangladesh. Many people also visit Santiniketan and Jorasanko Thakurbari, the house where he was born.'),
               ('Can I make a Rabindra Jayanti card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a message and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में रवींद्र जयंती कब है?', f'पश्चिम बंगाल में रवींद्र जयंती बांग्ला कैलेंडर की 25 बैशाख को मनाई जाती है, जो {YEAR} में रविवार, 9 मई को है। टैगोर का जन्म 7 मई 1861 को हुआ था, इसलिए कुछ जगह 7 मई को मनाते हैं। स्थानीय कैलेंडर देख लें।'),
               ('रवींद्रनाथ टैगोर कौन थे?', 'रवींद्रनाथ टैगोर (1861 से 1941) कोलकाता के कवि, लेखक, संगीतकार, चित्रकार और शिक्षाविद थे। 1913 में "गीतांजलि" के लिए उन्हें साहित्य का नोबेल पुरस्कार मिला; यह पाने वाले वे पहले ग़ैर-यूरोपीय थे। भारत का राष्ट्रगान "जन गण मन" और बांग्लादेश का राष्ट्रगान "आमार सोनार बांग्ला" उन्होंने ही लिखा, और शांतिनिकेतन में विश्वभारती की स्थापना की।'),
               ('रवींद्र जयंती कैसे मनाई जाती है?', 'स्कूलों, मोहल्लों और घरों में रवींद्र संगीत, नृत्य-नाटिका, कविता पाठ और नाटकों के साथ, ख़ासकर पश्चिम बंगाल, त्रिपुरा और बांग्लादेश में। बहुत से लोग शांतिनिकेतन और जोड़ासांको ठाकुरबाड़ी भी जाते हैं, जहां उनका जन्म हुआ था।'),
               ('क्या अपने नाम वाला रवींद्र जयंती कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम लिखें, संदेश और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और ब्राउज़र में बनता है।')],
        'bn': [(f'{YEAR} সালে পঁচিশে বৈশাখ কবে?', f'বাংলা ক্যালেন্ডারের পঁচিশে বৈশাখ {YEAR} সালে পড়ছে রবিবার, 9 মে (পঞ্জিকা অনুযায়ী এক দিন এদিক-ওদিক হতে পারে)। ইংরেজি ক্যালেন্ডারে রবীন্দ্রনাথের জন্ম 7 মে 1861, তাই কোথাও কোথাও 7 মে পালিত হয়।'),
               ('রবীন্দ্রনাথ ঠাকুর কে ছিলেন?', 'রবীন্দ্রনাথ ঠাকুর (1861 থেকে 1941) ছিলেন কলকাতার জোড়াসাঁকোর কবি, লেখক, সুরকার, চিত্রশিল্পী ও শিক্ষাবিদ। "গীতাঞ্জলি"-র জন্য 1913 সালে সাহিত্যে নোবেল পান, প্রথম অ-ইউরোপীয় হিসেবে। ভারতের জাতীয় সংগীত "জনগণমন" আর বাংলাদেশের জাতীয় সংগীত "আমার সোনার বাংলা" তাঁরই লেখা। শান্তিনিকেতনে বিশ্বভারতী প্রতিষ্ঠা করেন তিনি।'),
               ('পঁচিশে বৈশাখ কীভাবে পালিত হয়?', 'স্কুলে, পাড়ায়, বাড়িতে রবীন্দ্রসংগীত, নৃত্যনাট্য, আবৃত্তি আর নাটক দিয়ে — বিশেষ করে পশ্চিমবঙ্গ, ত্রিপুরা আর বাংলাদেশে। ভোরবেলা প্রভাতফেরি হয় অনেক জায়গায়, আর বহু মানুষ যান শান্তিনিকেতন ও জোড়াসাঁকো ঠাকুরবাড়িতে।'),
               ('নিজের নাম দিয়ে পঁচিশে বৈশাখের কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নাম লিখুন, বার্তা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে, ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- Eid al-Adha (Bakrid)
O['eid-al-adha'] = dict(
    slug='bakrid-wishes', motif='moon', iso=f'{YEAR}-05-17',
    palettes=[['#064e3b', '#047857', '#ffffff', '#fde68a'], ['#1e3a8a', '#0f766e', '#ffffff', '#fcd34d'], ['#312e81', '#6d28d9', '#ffffff', '#a7f3d0']],
    name=('Bakrid', 'बकरीद', 'ঈদুল আজহা'),
    card=('Eid al-Adha Mubarak', 'बकरीद मुबारक', 'ঈদ মোবারক'),
    h1=('Bakrid (Eid al-Adha) Wishes', 'बकरीद (ईद-उल-अज़हा) की मुबारकबाद', 'ঈদুল আজহার শুভেচ্ছা'),
    date=(f'Expected Monday, 17 May {YEAR} in India (depends on moon sighting; may shift by a day)',
          f'भारत में संभावित सोमवार, 17 मई {YEAR} (चांद दिखने पर निर्भर; एक दिन आगे-पीछे हो सकती है)',
          f'ভারতে সম্ভাব্য সোমবার, 17 মে {YEAR} (চাঁদ দেখার ওপর নির্ভর করে; এক দিন এদিক-ওদিক হতে পারে)'),
    sections={
        'en': [('Short Eid al-Adha wishes', [
            'Eid al-Adha Mubarak! May your faith be strong, your home peaceful and your heart generous.',
            'Bakrid Mubarak to you and your family. May Allah accept your prayers and sacrifices.',
            'Wishing you an Eid of faith, gratitude and a table shared with many. Eid Mubarak!',
            'May this Eid bring peace to your home and kindness to every heart. Bakrid Mubarak.',
            'Eid Mubarak! May the spirit of sacrifice and sharing stay with us all year.']),
            ('For family', [
            'Ammi, Abbu, Eid Mubarak. May Allah bless you with health and keep our family together, always.',
            'To my family: may our home be full of laughter, guests and blessings this Bakrid.',
            'Far from home this Eid, but my duas are with all of you. Eid al-Adha Mubarak.']),
            ('For friends and neighbours', [
            'Eid Mubarak, my friend! Save me a plate and a seat at your table, as always.',
            'To our neighbours: thank you for sharing your festivals with us. Wishing you a blessed Bakrid.',
            'May this Eid bring you closer to the people you love and to the peace you pray for. Eid Mubarak!']),
            ('For colleagues and customers', [
            'Eid al-Adha Mubarak to you and your family. Wishing you peace, prosperity and a joyful holiday.',
            'Warm Bakrid wishes to all our customers celebrating today. Thank you for being with us.',
            'Eid Mubarak to the team! May the days ahead bring blessings and good health to you and yours.']),
            ('Eid al-Adha WhatsApp status', [
            'Faith, sacrifice, sharing. Eid al-Adha Mubarak.',
            'More plates shared, more blessings counted. Bakrid Mubarak!',
            'May every dua today be answered. Eid Mubarak.'])],
        'hi': [('छोटी मुबारकबाद', [
            'ईद-उल-अज़हा मुबारक! आपका ईमान मज़बूत रहे, घर में सुकून रहे और दिल हमेशा बड़ा रहे।',
            'आपको और आपके पूरे परिवार को बकरीद मुबारक। अल्लाह आपकी दुआएं और क़ुर्बानी क़ुबूल करे।',
            'ईमान, शुक्र और मिल-बांटकर खाने की इस ईद की ढेर सारी मुबारकबाद। ईद मुबारक!',
            'यह ईद आपके घर में अमन और हर दिल में मोहब्बत लाए। बकरीद मुबारक।',
            'ईद मुबारक! क़ुर्बानी और बांटने का यह जज़्बा साल भर हमारे साथ रहे।']),
            ('परिवार के लिए', [
            'अम्मी, अब्बू, ईद मुबारक। अल्लाह आपको सेहत दे और हमारा परिवार हमेशा साथ रहे।',
            'मेरे परिवार को: इस बकरीद हमारा घर हंसी, मेहमानों और बरकतों से भरा रहे।',
            'इस ईद घर से दूर हूं, पर मेरी दुआएं आप सबके साथ हैं। ईद-उल-अज़हा मुबारक।']),
            ('दोस्तों और पड़ोसियों के लिए', [
            'ईद मुबारक, दोस्त! हमेशा की तरह मेरे लिए एक प्लेट और दस्तरख़्वान पर एक जगह रखना।',
            'हमारे पड़ोसियों को: अपने त्योहारों में हमें शामिल करने के लिए शुक्रिया। बकरीद मुबारक।',
            'यह ईद आपको अपनों के और क़रीब लाए, और वह सुकून दे जिसकी आप दुआ करते हैं। ईद मुबारक!']),
            ('साथियों और ग्राहकों के लिए', [
            'आपको और आपके परिवार को ईद-उल-अज़हा मुबारक। अमन, ख़ुशहाली और ख़ुशियों भरी छुट्टी की दुआ।',
            'आज ईद मना रहे हमारे सभी ग्राहकों को बकरीद की दिली मुबारकबाद। हमारे साथ रहने का शुक्रिया।',
            'पूरी टीम को ईद मुबारक! आने वाले दिन आपके और आपके अपनों के लिए बरकत और सेहत लाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'ईमान, क़ुर्बानी, बांटना। ईद-उल-अज़हा मुबारक।',
            'जितनी ज़्यादा थालियां बंटें, उतनी ज़्यादा बरकत। बकरीद मुबारक!',
            'आज की हर दुआ क़ुबूल हो। ईद मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'ঈদুল আজহা মোবারক! ঈমান থাকুক মজবুত, ঘরে থাকুক শান্তি, মন থাকুক উদার।',
            'আপনাকে ও আপনার পরিবারকে ঈদ মোবারক। আল্লাহ আপনার দোয়া আর কোরবানি কবুল করুন।',
            'ঈমান, কৃতজ্ঞতা আর সবার সঙ্গে ভাগ করে খাওয়ার ঈদ — ঈদ মোবারক!',
            'এই ঈদ আপনার ঘরে শান্তি আর প্রতিটা মনে ভালোবাসা আনুক। ঈদুল আজহার শুভেচ্ছা।',
            'ঈদ মোবারক! ত্যাগ আর ভাগ করে নেওয়ার এই মন সারা বছর আমাদের সঙ্গে থাকুক।']),
            ('পরিবারের জন্য', [
            'আম্মা, আব্বা, ঈদ মোবারক। আল্লাহ তোমাদের সুস্থ রাখুন, আর আমাদের পরিবার যেন সবসময় একসঙ্গে থাকে।',
            'আমার পরিবারকে: এই ঈদে আমাদের ঘর ভরে উঠুক হাসি, অতিথি আর বরকতে।',
            'এবারের ঈদে বাড়ি থেকে দূরে, কিন্তু দোয়া রইল তোমাদের সবার জন্য। ঈদুল আজহা মোবারক।']),
            ('বন্ধু ও প্রতিবেশীদের জন্য', [
            'ঈদ মোবারক, বন্ধু! বরাবরের মতো আমার জন্য এক প্লেট আর দস্তরখানে একটা জায়গা রাখিস।',
            'আমাদের প্রতিবেশীদের: উৎসবে আমাদের আপন করে নেওয়ার জন্য ধন্যবাদ। ঈদুল আজহার শুভেচ্ছা।',
            'এই ঈদ আপনাকে প্রিয়জনদের আরও কাছে আনুক, আর দিক সেই শান্তি যার জন্য দোয়া করেন। ঈদ মোবারক!']),
            ('সহকর্মী ও গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে ঈদুল আজহা মোবারক। শান্তি, সমৃদ্ধি আর আনন্দে কাটুক ছুটির দিন।',
            'আজ যাঁরা ঈদ পালন করছেন, আমাদের সেই সব গ্রাহককে আন্তরিক শুভেচ্ছা। পাশে থাকার জন্য ধন্যবাদ।',
            'পুরো টিমকে ঈদ মোবারক! সামনের দিনগুলো আপনার ও আপনার প্রিয়জনদের জন্য বরকত আর সুস্বাস্থ্য আনুক।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ঈমান, ত্যাগ, ভাগ করে নেওয়া। ঈদুল আজহা মোবারক।',
            'যত বেশি ভাগ, তত বেশি বরকত। ঈদ মোবারক!',
            'আজকের প্রতিটা দোয়া কবুল হোক। ঈদ মোবারক।'])],
    },
    money={
        'en': '''<h2>Share generously, plan wisely</h2>
                    <p>Eid al-Adha is about sharing with family, neighbours and people in need. A little planning lets you give with an open heart without straining the household budget.</p>
                    <ul>
                        <li>Set a giving budget at the start of the year for charity, Eid expenses and gifts, so the festival month does not surprise you.</li>
                        <li>Save for it month by month in a recurring deposit; see how a small monthly amount adds up in the <a href="rd-calculator">RD calculator</a>.</li>
                        <li>Keep festival spending separate from your emergency savings, and avoid taking loans for celebrations.</li>
                        <li>Use the <a href="money-hub">family money app</a> to track what comes in, what goes out and what you set aside to give.</li>
                    </ul>''',
        'hi': '''<h2>दिल खोलकर बांटें, समझदारी से योजना बनाएं</h2>
                    <p>ईद-उल-अज़हा परिवार, पड़ोसियों और ज़रूरतमंदों के साथ बांटने का त्योहार है। थोड़ी योजना से आप घर का बजट बिगाड़े बिना खुले दिल से दे सकते हैं।</p>
                    <ul>
                        <li>साल की शुरुआत में ही सदक़ा-ख़ैरात, ईद के ख़र्च और तोहफ़ों का बजट तय कर लें, ताकि त्योहार का महीना अचानक भारी न पड़े।</li>
                        <li>इसके लिए हर महीने रिकरिंग डिपॉज़िट में थोड़ा-थोड़ा जोड़ें; छोटी मासिक रकम कितनी बनती है, <a href="/hi/rd-calculator">RD कैलकुलेटर</a> में देखें।</li>
                        <li>त्योहार का ख़र्च इमरजेंसी फ़ंड से अलग रखें, और जश्न के लिए क़र्ज़ लेने से बचें।</li>
                        <li><a href="/hi/money-hub">फ़ैमिली मनी ऐप</a> से हिसाब रखें कि क्या आया, क्या गया और देने के लिए कितना अलग रखा।</li>
                    </ul>''',
        'bn': '''<h2>মন খুলে ভাগ করুন, বুঝেশুনে পরিকল্পনা করুন</h2>
                    <p>ঈদুল আজহা পরিবার, প্রতিবেশী আর অভাবী মানুষের সঙ্গে ভাগ করে নেওয়ার উৎসব। একটু পরিকল্পনা থাকলে সংসারের বাজেটে চাপ না দিয়েও খোলা মনে দেওয়া যায়।</p>
                    <ul>
                        <li>বছরের শুরুতেই দান-খয়রাত, ঈদের খরচ আর উপহারের জন্য একটা বাজেট ঠিক করুন, যাতে উৎসবের মাসে হঠাৎ টান না পড়ে।</li>
                        <li>এর জন্য প্রতি মাসে রেকারিং ডিপোজিটে অল্প অল্প জমান; ছোট মাসিক অঙ্ক কত হয়, দেখুন <a href="/bn/rd-calculator">RD ক্যালকুলেটরে</a>।</li>
                        <li>উৎসবের খরচ জরুরি তহবিল থেকে আলাদা রাখুন, আর উৎসবের জন্য ধার নেওয়া এড়িয়ে চলুন।</li>
                        <li><a href="/bn/money-hub">ফ্যামিলি মানি অ্যাপে</a> হিসেব রাখুন কী এল, কী গেল আর দেওয়ার জন্য কত আলাদা রাখলেন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Bakrid (Eid al-Adha) in {YEAR}?', f'In India, Eid al-Adha is expected on Monday, 17 May {YEAR}. It falls on the 10th day of Dhul Hijjah in the Islamic lunar calendar, so the final date is confirmed only after the moon is sighted and may shift by a day.'),
               ('Why is Eid al-Adha celebrated?', 'Eid al-Adha, the "festival of sacrifice", remembers the Prophet Ibrahim\'s willingness to sacrifice his son in obedience to God. It comes at the time of the Hajj pilgrimage. Families offer Eid prayers, perform qurbani where they can, and share the meat with relatives, friends and people in need.'),
               ('What do people say on Bakrid?', '"Eid Mubarak" or "Eid al-Adha Mubarak", which means "blessed Eid". Many people in India also say "Bakrid Mubarak", and in Bengal the festival is often called Eid-ul-Azha or Korbanir Eid.'),
               ('Can I make a Bakrid card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it on WhatsApp. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में बकरीद कब है?', f'भारत में ईद-उल-अज़हा सोमवार, 17 मई {YEAR} को होने की संभावना है। यह इस्लामी चंद्र कैलेंडर के ज़िलहिज्जा महीने की 10 तारीख़ को होती है, इसलिए पक्की तारीख़ चांद दिखने के बाद ही तय होती है और एक दिन आगे-पीछे हो सकती है।'),
               ('ईद-उल-अज़हा क्यों मनाई जाती है?', 'ईद-उल-अज़हा यानी "क़ुर्बानी की ईद" हज़रत इब्राहीम की उस तत्परता की याद में मनाई जाती है, जब वे अल्लाह के हुक्म पर अपने बेटे की क़ुर्बानी देने को तैयार हो गए थे। यह हज के दिनों में आती है। लोग ईद की नमाज़ पढ़ते हैं, जहां संभव हो क़ुर्बानी करते हैं, और गोश्त रिश्तेदारों, दोस्तों और ज़रूरतमंदों में बांटते हैं।'),
               ('बकरीद पर क्या कहते हैं?', '"ईद मुबारक" या "ईद-उल-अज़हा मुबारक", यानी "मुबारक ईद"। बहुत से लोग "बकरीद मुबारक" भी कहते हैं।'),
               ('क्या अपने नाम वाला बकरीद कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम लिखें, मुबारकबाद और डिज़ाइन चुनें, फिर डाउनलोड करें या व्हाट्सऐप पर शेयर करें। यह मुफ़्त है और ब्राउज़र में बनता है।')],
        'bn': [(f'{YEAR} সালে ঈদুল আজহা কবে?', f'ভারতে ঈদুল আজহা সম্ভবত সোমবার, 17 মে {YEAR}। এটি ইসলামি চান্দ্র ক্যালেন্ডারের জিলহজ মাসের 10 তারিখে হয়, তাই চূড়ান্ত তারিখ চাঁদ দেখার পরেই ঠিক হয় এবং এক দিন এদিক-ওদিক হতে পারে।'),
               ('ঈদুল আজহা কেন পালন করা হয়?', 'ঈদুল আজহা বা "কোরবানির ঈদ" হজরত ইব্রাহিমের সেই আত্মত্যাগের স্মরণে, যখন তিনি আল্লাহর আদেশে নিজের ছেলেকে কোরবানি দিতে প্রস্তুত হয়েছিলেন। হজের সময়েই এই ঈদ আসে। মানুষ ঈদের নামাজ পড়েন, সামর্থ্য থাকলে কোরবানি দেন, আর মাংস আত্মীয়, বন্ধু ও অভাবী মানুষের সঙ্গে ভাগ করে নেন।'),
               ('ঈদুল আজহায় কী বলে শুভেচ্ছা জানানো হয়?', '"ঈদ মোবারক" বা "ঈদুল আজহা মোবারক", মানে "বরকতময় ঈদ"। অনেকে একে কোরবানির ঈদ বা বকরি ঈদও বলেন।'),
               ('নিজের নাম দিয়ে ঈদের কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে, ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- Father's Day
O['fathers-day'] = dict(
    slug='fathers-day-wishes', motif='heart', iso=f'{YEAR}-06-20',
    palettes=[['#1e3a8a', '#1d4ed8', '#ffffff', '#fbbf24'], ['#0f172a', '#334155', '#ffffff', '#38bdf8'], ['#14532d', '#0f766e', '#ffffff', '#fde68a']],
    name=("Father's Day", 'फादर्स डे', 'পিতৃ দিবস'),
    card=("Happy Father's Day", 'फादर्स डे की शुभकामनाएं', 'শুভ পিতৃ দিবস'),
    h1=("Father's Day Wishes", 'फादर्स डे की शुभकामनाएं और संदेश', 'পিতৃ দিবসের শুভেচ্ছা'),
    date=(f'Sunday, 20 June {YEAR} (third Sunday of June)', f'रविवार, 20 जून {YEAR} (जून का तीसरा रविवार)', f'রবিবার, 20 জুন {YEAR} (জুন মাসের তৃতীয় রবিবার)'),
    sections={
        'en': [("Short Father's Day wishes", [
            "Happy Father's Day, Papa. You made hard things look easy so we could grow up worry-free.",
            "My first hero, my forever guide. Happy Father's Day!",
            "Thank you for every early morning, every late night and every 'I'll handle it'. Happy Father's Day.",
            'You taught me to ride, to save and to stand up straight. Happy Father\'s Day, Dad.',
            "Strong hands, soft heart. Happy Father's Day, Papa."]),
            ('From a son or daughter', [
            "Papa, I finally understand why you checked the gas cylinder twice and kept every bill. Thank you. Happy Father's Day.",
            "You never said 'I love you' much, but you showed it every single day. Happy Father's Day.",
            "Whatever I achieve, your quiet sacrifices are part of it. Happy Father's Day, Papa.",
            'Dad, take today off from worrying about us. We are fine because of you.']),
            ('For a new dad, husband or friend', [
            "Happy first Father's Day! Welcome to the best job in the world, with no salary and endless rewards.",
            "To my husband: watching you with our children is my favourite thing. Happy Father's Day.",
            "To every friend learning to be a dad one diaper at a time: Happy Father's Day!"]),
            ('For grandfather and father-in-law', [
            "Dadaji, your stories and your walking stick are part of every childhood memory. Happy Father's Day.",
            "Papaji, thank you for treating me like your own child. Happy Father's Day.",
            "Nanaji, you taught two generations how to live honestly. Happy Father's Day."]),
            ("Father's Day WhatsApp status", [
            'Behind every confident child is a father who believed first.',
            "My dad, my bank, my bodyguard, my best advisor. Happy Father's Day.",
            "Papa, you're still my hero. Happy Father's Day."])],
        'hi': [('छोटी शुभकामनाएं', [
            'हैप्पी फादर्स डे, पापा। आपने मुश्किलें आसान दिखाईं ताकि हम बेफ़िक्र बड़े हो सकें।',
            'मेरे पहले हीरो, मेरे हमेशा के मार्गदर्शक। फादर्स डे की शुभकामनाएं!',
            'हर सुबह जल्दी उठने, हर रात देर तक जागने और हर "मैं देख लूंगा" के लिए शुक्रिया। हैप्पी फादर्स डे।',
            'साइकिल चलाना, पैसे बचाना और सीधा खड़ा होना, सब आपने सिखाया। फादर्स डे मुबारक, पापा।',
            'मज़बूत हाथ, नरम दिल। हैप्पी फादर्स डे, पापा।']),
            ('बेटे या बेटी की ओर से', [
            'पापा, अब समझ आया कि आप गैस सिलेंडर दो बार क्यों जांचते थे और हर बिल क्यों संभालते थे। शुक्रिया, हैप्पी फादर्स डे।',
            'आपने "आई लव यू" कम ही कहा, पर हर दिन करके दिखाया। फादर्स डे की शुभकामनाएं।',
            'मैं जो कुछ भी हासिल करूं, उसमें आपकी चुपचाप की गई क़ुर्बानियां शामिल हैं। हैप्पी फादर्स डे, पापा।',
            'पापा, आज हमारी फ़िक्र से छुट्टी ले लीजिए। हम ठीक हैं, आपकी वजह से।']),
            ('नए पापा, पति या दोस्त के लिए', [
            'पहला फादर्स डे मुबारक! दुनिया की सबसे अच्छी नौकरी में स्वागत है: तनख़्वाह नहीं, पर इनाम बेहिसाब।',
            'मेरे पति को: बच्चों के साथ आपको देखना मुझे सबसे अच्छा लगता है। हैप्पी फादर्स डे।',
            'एक-एक डायपर बदलते हुए पापा बनना सीख रहे हर दोस्त को फादर्स डे की शुभकामनाएं!']),
            ('दादाजी, नानाजी और ससुरजी के लिए', [
            'दादाजी, आपकी कहानियां और आपकी छड़ी हमारे बचपन की हर याद में हैं। हैप्पी फादर्स डे।',
            'पापाजी, मुझे अपने बच्चे की तरह अपनाने के लिए धन्यवाद। फादर्स डे की शुभकामनाएं।',
            'नानाजी, आपने दो पीढ़ियों को ईमानदारी से जीना सिखाया। हैप्पी फादर्स डे।']),
            ('व्हाट्सऐप स्टेटस', [
            'हर आत्मविश्वासी बच्चे के पीछे एक पिता होता है, जिसने सबसे पहले भरोसा किया।',
            'मेरे पापा: मेरा बैंक, मेरे बॉडीगार्ड, मेरे सबसे अच्छे सलाहकार। हैप्पी फादर्स डे।',
            'पापा, आप आज भी मेरे हीरो हैं। फादर्स डे मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ পিতৃ দিবস, বাবা। কঠিন কাজগুলো তুমি সহজ করে দেখিয়েছ, যাতে আমরা নিশ্চিন্তে বড় হতে পারি।',
            'আমার প্রথম হিরো, চিরকালের পথপ্রদর্শক। পিতৃ দিবসের শুভেচ্ছা!',
            'প্রতিটা ভোরে ওঠা, প্রতিটা রাত জাগা আর প্রতিটা "আমি দেখে নেব"-র জন্য ধন্যবাদ। শুভ পিতৃ দিবস।',
            'সাইকেল চালানো, টাকা জমানো আর মাথা উঁচু করে দাঁড়ানো — সবই তোমার শেখানো। শুভ পিতৃ দিবস, বাবা।',
            'শক্ত হাত, নরম মন। শুভ পিতৃ দিবস, বাবা।']),
            ('ছেলে বা মেয়ের পক্ষ থেকে', [
            'বাবা, এখন বুঝি কেন তুমি গ্যাসের সিলিন্ডার দুবার দেখতে আর প্রতিটা বিল যত্ন করে রাখতে। ধন্যবাদ, শুভ পিতৃ দিবস।',
            'মুখে "ভালোবাসি" খুব একটা বলোনি, কিন্তু রোজ করে দেখিয়েছ। পিতৃ দিবসের শুভেচ্ছা।',
            'যা কিছু অর্জন করি, তার মধ্যে তোমার চুপচাপ ত্যাগগুলো মিশে আছে। শুভ পিতৃ দিবস, বাবা।',
            'বাবা, আজ আমাদের নিয়ে চিন্তা থেকে একটু ছুটি নাও। আমরা ভালো আছি তোমার জন্যই।']),
            ('নতুন বাবা, স্বামী বা বন্ধুর জন্য', [
            'প্রথম পিতৃ দিবসের শুভেচ্ছা! পৃথিবীর সেরা চাকরিতে স্বাগত: মাইনে নেই, কিন্তু পুরস্কার অফুরন্ত।',
            'আমার স্বামীকে: বাচ্চাদের সঙ্গে তোমাকে দেখাটাই আমার সবচেয়ে প্রিয়। শুভ পিতৃ দিবস।',
            'একটা একটা ডায়াপার বদলাতে বদলাতে বাবা হতে শিখছে যে বন্ধুরা, তাদের পিতৃ দিবসের শুভেচ্ছা!']),
            ('দাদু ও শ্বশুরমশাইয়ের জন্য', [
            'দাদু, তোমার গল্প আর লাঠিটা আমাদের ছেলেবেলার প্রতিটা স্মৃতিতে আছে। শুভ পিতৃ দিবস।',
            'বাবা, আমাকে নিজের সন্তানের মতো আপন করে নেওয়ার জন্য ধন্যবাদ। পিতৃ দিবসের শুভেচ্ছা।',
            'দাদু, তুমি দুই প্রজন্মকে সৎভাবে বাঁচতে শিখিয়েছ। শুভ পিতৃ দিবস।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'প্রতিটা আত্মবিশ্বাসী সন্তানের পেছনে থাকেন এক বাবা, যিনি সবার আগে বিশ্বাস করেছিলেন।',
            'বাবা মানে আমার ব্যাঙ্ক, আমার বডিগার্ড, আমার সেরা পরামর্শদাতা। শুভ পিতৃ দিবস।',
            'বাবা, তুমি আজও আমার হিরো। শুভ পিতৃ দিবস।'])],
    },
    money={
        'en': '''<h2>Return the favour: help Papa plan a worry-free retirement</h2>
                    <p>Our fathers spent years planning for us. This Father's Day, sit with him and check whether his own future is planned as well.</p>
                    <ul>
                        <li>Work out together how much he will need after he stops working, allowing for rising prices. The <a href="retirement-calculator">retirement calculator</a> does the maths.</li>
                        <li>If he is still working, see what regular pension savings could build in the <a href="national-pension-system-nps-calculator">NPS calculator</a>.</li>
                        <li>If you are now an earning member, a simple term insurance plan on your own life protects your parents if something happens to you.</li>
                        <li>Make sure his health insurance is active and his nominees are up to date.</li>
                    </ul>''',
        'hi': '''<h2>अब हमारी बारी: पापा के बेफ़िक्र रिटायरमेंट की योजना</h2>
                    <p>पापा ने सालों हमारे लिए योजना बनाई। इस फादर्स डे उनके साथ बैठकर देखें कि उनका अपना भविष्य भी उतना ही सुरक्षित है या नहीं।</p>
                    <ul>
                        <li>मिलकर हिसाब लगाएं कि काम छोड़ने के बाद बढ़ती महंगाई के साथ उन्हें कितना चाहिए। <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> यह गणित कर देगा।</li>
                        <li>अगर वे अभी काम कर रहे हैं, तो नियमित पेंशन बचत कितनी बन सकती है, <a href="/hi/national-pension-system-nps-calculator">NPS कैलकुलेटर</a> में देखें।</li>
                        <li>अगर अब आप कमाने वाले सदस्य हैं, तो अपने नाम पर एक सादा टर्म इंश्योरेंस प्लान लें, ताकि आपको कुछ हो तो माता-पिता सुरक्षित रहें।</li>
                        <li>देखें कि उनका हेल्थ इंश्योरेंस चालू है और नॉमिनी की जानकारी अपडेट है।</li>
                    </ul>''',
        'bn': '''<h2>এবার আমাদের পালা: বাবার নিশ্চিন্ত অবসরের পরিকল্পনা</h2>
                    <p>বাবা বছরের পর বছর আমাদের জন্য পরিকল্পনা করেছেন। এই পিতৃ দিবসে তাঁর সঙ্গে বসে দেখুন, তাঁর নিজের ভবিষ্যৎও ততটাই গোছানো কি না।</p>
                    <ul>
                        <li>একসঙ্গে হিসেব করুন, কাজ ছাড়ার পর বাড়তে থাকা দামের কথা মাথায় রেখে তাঁর কত লাগবে। অঙ্কটা কষে দেবে <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটর</a>।</li>
                        <li>তিনি এখনও কাজ করলে, নিয়মিত পেনশন সঞ্চয় কত দাঁড়াতে পারে দেখুন <a href="/bn/national-pension-system-nps-calculator">NPS ক্যালকুলেটরে</a>।</li>
                        <li>আপনি এখন রোজগেরে হলে নিজের নামে একটা সাধারণ টার্ম ইনশিওরেন্স নিন, যাতে আপনার কিছু হলে মা-বাবা সুরক্ষিত থাকেন।</li>
                        <li>তাঁর স্বাস্থ্যবিমা চালু আছে কি না আর নমিনির তথ্য ঠিক আছে কি না, দেখে নিন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f"When is Father's Day in {YEAR}?", f"Father's Day in India is on Sunday, 20 June {YEAR}. It is celebrated on the third Sunday of June, so the date changes every year."),
               ("How did Father's Day start?", "The modern Father's Day began in the United States. Sonora Smart Dodd, raised by her widowed father, organised a celebration in Spokane, Washington in 1910. India follows the same third-Sunday-of-June date."),
               ("What is a useful Father's Day gift?", "Time with him, a health check-up, or help with his money: reviewing his retirement savings, health cover and nominees. Add a card made on this page."),
               ("Can I make a Father's Day card with my name?", 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में फादर्स डे कब है?', f'भारत में फादर्स डे रविवार, 20 जून {YEAR} को है। यह जून के तीसरे रविवार को मनाया जाता है, इसलिए तारीख़ हर साल बदलती है।'),
               ('फादर्स डे की शुरुआत कैसे हुई?', 'आज का फादर्स डे अमेरिका से शुरू हुआ। सोनोरा स्मार्ट डॉड, जिन्हें उनके पिता ने अकेले पाला था, ने 1910 में स्पोकेन, वॉशिंगटन में पहली बार यह दिन मनाया। भारत में भी जून का तीसरा रविवार ही मनाया जाता है।'),
               ('फादर्स डे पर कौन-सा तोहफ़ा काम का है?', 'उनके साथ समय, हेल्थ चेक-अप, या पैसों में मदद: उनकी रिटायरमेंट बचत, हेल्थ कवर और नॉमिनी की जांच। साथ में इस पेज से बना कार्ड भेजें।'),
               ('क्या अपने नाम वाला फादर्स डे कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम लिखें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और ब्राउज़र में बनता है।')],
        'bn': [(f'{YEAR} সালে পিতৃ দিবস কবে?', f'ভারতে পিতৃ দিবস রবিবার, 20 জুন {YEAR}। জুন মাসের তৃতীয় রবিবার পালিত হয়, তাই তারিখ প্রতি বছর বদলায়।'),
               ('পিতৃ দিবসের শুরু কীভাবে?', 'আজকের পিতৃ দিবসের শুরু আমেরিকায়। বিপত্নীক বাবার কাছে বড় হওয়া সোনোরা স্মার্ট ডড 1910 সালে ওয়াশিংটনের স্পোকেনে প্রথম এই দিনটি পালনের আয়োজন করেন। ভারতেও জুনের তৃতীয় রবিবারই পালিত হয়।'),
               ('পিতৃ দিবসে কী উপহার কাজে লাগে?', 'তাঁর সঙ্গে সময় কাটানো, স্বাস্থ্য পরীক্ষা, বা টাকাপয়সার ব্যাপারে সাহায্য: তাঁর অবসরের সঞ্চয়, স্বাস্থ্যবিমা আর নমিনি মিলিয়ে দেখা। সঙ্গে এই পাতা থেকে বানানো কার্ড পাঠান।'),
               ('নিজের নাম দিয়ে পিতৃ দিবসের কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- International Day of Yoga
O['yoga-day'] = dict(
    slug='yoga-day-wishes', motif='sun', iso=f'{YEAR}-06-21',
    palettes=[['#c2410c', '#ea580c', '#ffffff', '#fef08a'], ['#0f766e', '#0891b2', '#ffffff', '#fde68a'], ['#4c1d95', '#be185d', '#ffffff', '#fdba74']],
    name=('Yoga Day', 'योग दिवस', 'যোগ দিবস'),
    card=('Happy International Yoga Day', 'अंतरराष्ट्रीय योग दिवस की शुभकामनाएं', 'আন্তর্জাতিক যোগ দিবসের শুভেচ্ছা'),
    h1=('International Yoga Day Wishes', 'योग दिवस की शुभकामनाएं', 'যোগ দিবসের শুভেচ্ছা'),
    date=(f'Monday, 21 June {YEAR}: International Day of Yoga', f'सोमवार, 21 जून {YEAR}: अंतरराष्ट्रीय योग दिवस', f'সোমবার, 21 জুন {YEAR}: আন্তর্জাতিক যোগ দিবস'),
    sections={
        'en': [('Short Yoga Day wishes', [
            'Happy International Yoga Day! Breathe deep, stretch wide and be kind to your body.',
            'A calm mind, a strong body and a happy heart. Wishing you a healthy Yoga Day.',
            'Roll out the mat, switch off the phone and give yourself 20 quiet minutes. Happy Yoga Day!',
            'May yoga bring you balance on the mat and in life. Happy International Day of Yoga.',
            'Health is the real wealth. Start today. Happy Yoga Day!']),
            ('For family', [
            'Maa, Papa, let us start the mornings together with a few simple asanas. Your health is our biggest blessing. Happy Yoga Day.',
            'To my family: fewer screens, more stretches, longer walks. Happy Yoga Day to all of us.',
            'Dadaji has done his pranayam every morning for forty years. Today we join him. Happy Yoga Day!']),
            ('For friends', [
            'Yoga Day challenge: one week of morning surya namaskar. Are you in? Happy Yoga Day, friend!',
            'May your back stop complaining and your mind stop racing. Happy Yoga Day!',
            "To my gym buddy turned yoga buddy: here's to flexibility in body and plans. Happy Yoga Day."]),
            ('For colleagues and customers', [
            'Happy Yoga Day to the team! Stand up, stretch and take a deep breath between meetings today.',
            'Wishing all our customers good health, a calm mind and a balanced life this Yoga Day.',
            'A healthy team is a happy team. Happy International Day of Yoga to everyone at work.']),
            ('Yoga Day WhatsApp status', [
            'Inhale peace. Exhale stress. Happy Yoga Day.',
            'Balance is not found, it is practised.',
            'My mat, my morning, my me-time. Happy Yoga Day!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'अंतरराष्ट्रीय योग दिवस की शुभकामनाएं! गहरी सांस लें, खुलकर स्ट्रेच करें और अपने शरीर का ख़याल रखें।',
            'शांत मन, मज़बूत शरीर और ख़ुश दिल। आपको स्वस्थ योग दिवस की शुभकामनाएं।',
            'मैट बिछाइए, फ़ोन बंद कीजिए और ख़ुद को 20 शांत मिनट दीजिए। योग दिवस मुबारक!',
            'योग आपको मैट पर भी संतुलन दे और ज़िंदगी में भी। अंतरराष्ट्रीय योग दिवस की शुभकामनाएं।',
            'सेहत ही असली दौलत है। आज से शुरुआत करें। हैप्पी योग दिवस!']),
            ('परिवार के लिए', [
            'मां-पापा, चलिए सुबह की शुरुआत साथ में कुछ आसान आसनों से करें। आपकी सेहत ही हमारा सबसे बड़ा आशीर्वाद है। योग दिवस की शुभकामनाएं।',
            'मेरे परिवार को: स्क्रीन कम, स्ट्रेच ज़्यादा, सैर लंबी। हम सबको योग दिवस की शुभकामनाएं।',
            'दादाजी चालीस साल से हर सुबह प्राणायाम करते हैं। आज हम भी उनके साथ बैठेंगे। हैप्पी योग दिवस!']),
            ('दोस्तों के लिए', [
            'योग दिवस चैलेंज: एक हफ़्ता रोज़ सुबह सूर्य नमस्कार। तू तैयार है? योग दिवस मुबारक, दोस्त!',
            'तुम्हारी कमर शिकायत करना छोड़ दे और दिमाग़ दौड़ना। हैप्पी योग दिवस!',
            'जिम वाले दोस्त से योग वाले दोस्त बने साथी को: शरीर और प्लान, दोनों में लचीलापन बना रहे। योग दिवस की शुभकामनाएं।']),
            ('साथियों और ग्राहकों के लिए', [
            'पूरी टीम को योग दिवस की शुभकामनाएं! आज मीटिंगों के बीच उठिए, स्ट्रेच कीजिए और एक लंबी सांस लीजिए।',
            'हमारे सभी ग्राहकों को इस योग दिवस पर अच्छी सेहत, शांत मन और संतुलित जीवन की शुभकामनाएं।',
            'स्वस्थ टीम, ख़ुश टीम। दफ़्तर के सभी साथियों को अंतरराष्ट्रीय योग दिवस की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'सांस में सुकून, छोड़ो तनाव। हैप्पी योग दिवस।',
            'संतुलन मिलता नहीं, रोज़ के अभ्यास से बनता है।',
            'मेरी मैट, मेरी सुबह, मेरा अपना वक़्त। योग दिवस मुबारक!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'আন্তর্জাতিক যোগ দিবসের শুভেচ্ছা! গভীর শ্বাস নিন, শরীরটা টানটান করুন, আর নিজের যত্ন নিন।',
            'শান্ত মন, মজবুত শরীর, খুশি মন। আপনাকে সুস্থ যোগ দিবসের শুভেচ্ছা।',
            'ম্যাট পাতুন, ফোন বন্ধ করুন, আর নিজেকে 20 মিনিট শান্ত সময় দিন। শুভ যোগ দিবস!',
            'যোগ আপনাকে ম্যাটেও ভারসাম্য দিক, জীবনেও। আন্তর্জাতিক যোগ দিবসের শুভেচ্ছা।',
            'স্বাস্থ্যই আসল সম্পদ। আজ থেকেই শুরু হোক। শুভ যোগ দিবস!']),
            ('পরিবারের জন্য', [
            'মা, বাবা, চলো সকালগুলো একসঙ্গে কয়েকটা সহজ আসন দিয়ে শুরু করি। তোমাদের সুস্থ থাকাই আমাদের সবচেয়ে বড় আশীর্বাদ।',
            'আমার পরিবারকে: স্ক্রিন কম, স্ট্রেচ বেশি, হাঁটা আরও লম্বা। আমাদের সবাইকে যোগ দিবসের শুভেচ্ছা।',
            'দাদু চল্লিশ বছর ধরে রোজ সকালে প্রাণায়াম করেন। আজ আমরাও পাশে বসব। শুভ যোগ দিবস!']),
            ('বন্ধুদের জন্য', [
            'যোগ দিবসের চ্যালেঞ্জ: এক সপ্তাহ রোজ সকালে সূর্য নমস্কার। রাজি তো? শুভ যোগ দিবস, বন্ধু!',
            'তোর কোমর নালিশ থামাক, মাথাও একটু শান্ত হোক। শুভ যোগ দিবস!',
            'জিমের বন্ধু থেকে যোগের বন্ধু হয়ে ওঠা সঙ্গীকে: শরীরে আর প্ল্যানে, দুটোতেই নমনীয়তা থাকুক। যোগ দিবসের শুভেচ্ছা।']),
            ('সহকর্মী ও গ্রাহকদের জন্য', [
            'পুরো টিমকে যোগ দিবসের শুভেচ্ছা! আজ মিটিংয়ের ফাঁকে উঠে দাঁড়ান, একটু স্ট্রেচ করুন, একটা লম্বা শ্বাস নিন।',
            'আমাদের সব গ্রাহককে এই যোগ দিবসে সুস্বাস্থ্য, শান্ত মন আর ভারসাম্যের জীবনের শুভেচ্ছা।',
            'সুস্থ টিম মানেই খুশি টিম। অফিসের সবাইকে আন্তর্জাতিক যোগ দিবসের শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'শ্বাসে শান্তি, ছেড়ে দাও চিন্তা। শুভ যোগ দিবস।',
            'ভারসাম্য খুঁজে পাওয়া যায় না, রোজের অভ্যেসে গড়ে ওঠে।',
            'আমার ম্যাট, আমার সকাল, আমার নিজের সময়। শুভ যোগ দিবস!'])],
    },
    money={
        'en': '''<h2>Financial fitness: health cover and an emergency fund</h2>
                    <p>Yoga keeps the body and mind steady. Two money habits keep your household steady when health or work surprises you.</p>
                    <ul>
                        <li><b>Health insurance for everyone in the family</b>, including parents. A single hospital stay can wipe out years of savings, and cover is easier to get while you are healthy.</li>
                        <li><b>An emergency fund</b> of several months of household expenses, kept somewhere safe and easy to reach. Build it month by month with a recurring deposit; see the <a href="rd-calculator">RD calculator</a>, or park a lump sum using the <a href="fixed-deposit-fd-calculator">FD calculator</a>.</li>
                        <li>Track your monthly spending in the <a href="money-hub">family money app</a> so you know how big your emergency fund should be.</li>
                    </ul>''',
        'hi': '''<h2>पैसों की फ़िटनेस: हेल्थ कवर और इमरजेंसी फ़ंड</h2>
                    <p>योग शरीर और मन को स्थिर रखता है। पैसों की दो आदतें आपके घर को तब स्थिर रखती हैं, जब सेहत या नौकरी अचानक झटका दे।</p>
                    <ul>
                        <li><b>परिवार के हर सदस्य का हेल्थ इंश्योरेंस</b>, माता-पिता समेत। अस्पताल का एक बड़ा बिल सालों की बचत ख़त्म कर सकता है, और सेहतमंद रहते हुए कवर लेना आसान होता है।</li>
                        <li><b>इमरजेंसी फ़ंड</b>, जिसमें घर के कई महीनों का ख़र्च हो और जो सुरक्षित व आसानी से मिलने वाली जगह रखा हो। इसे रिकरिंग डिपॉज़िट से हर महीने बनाएं; <a href="/hi/rd-calculator">RD कैलकुलेटर</a> देखें, या एकमुश्त रकम के लिए <a href="/hi/fixed-deposit-fd-calculator">FD कैलकुलेटर</a>।</li>
                        <li><a href="/hi/money-hub">फ़ैमिली मनी ऐप</a> में हर महीने का ख़र्च दर्ज करें, ताकि पता रहे इमरजेंसी फ़ंड कितना बड़ा होना चाहिए।</li>
                    </ul>''',
        'bn': '''<h2>টাকার ফিটনেস: স্বাস্থ্যবিমা আর জরুরি তহবিল</h2>
                    <p>যোগ শরীর আর মনকে স্থির রাখে। টাকার দুটো অভ্যেস সংসারকে স্থির রাখে, যখন শরীর বা চাকরি হঠাৎ ধাক্কা দেয়।</p>
                    <ul>
                        <li><b>পরিবারের প্রত্যেকের স্বাস্থ্যবিমা</b>, মা-বাবাকে নিয়ে। হাসপাতালের একটা বড় বিল বছরের পর বছরের সঞ্চয় শেষ করে দিতে পারে, আর সুস্থ থাকতেই বিমা নেওয়া সহজ।</li>
                        <li><b>জরুরি তহবিল</b>, যাতে সংসারের কয়েক মাসের খরচ থাকে, নিরাপদ আর হাতের কাছের জায়গায়। রেকারিং ডিপোজিটে মাসে মাসে গড়ে তুলুন; দেখুন <a href="/bn/rd-calculator">RD ক্যালকুলেটর</a>, বা একসঙ্গে রাখতে <a href="/bn/fixed-deposit-fd-calculator">FD ক্যালকুলেটর</a>।</li>
                        <li><a href="/bn/money-hub">ফ্যামিলি মানি অ্যাপে</a> প্রতি মাসের খরচ লিখে রাখুন, তাহলে বুঝবেন জরুরি তহবিল কত বড় হওয়া দরকার।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is International Yoga Day in {YEAR}?', f'International Day of Yoga is on Monday, 21 June {YEAR}. It falls on 21 June every year.'),
               ('Why is Yoga Day celebrated on 21 June?', 'India proposed the day at the United Nations General Assembly in 2014, and the UN declared 21 June the International Day of Yoga that December. It was first observed in 2015. 21 June is the summer solstice, the longest day of the year in the Northern Hemisphere.'),
               ('How can I celebrate Yoga Day at home?', 'Do a short session of simple asanas and breathing with your family, join a local or online group session, or commit to a few minutes of yoga every morning for a month. If you have a health condition, check with a doctor first.'),
               ('Can I make a Yoga Day card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में योग दिवस कब है?', f'अंतरराष्ट्रीय योग दिवस सोमवार, 21 जून {YEAR} को है। यह हर साल 21 जून को ही मनाया जाता है।'),
               ('योग दिवस 21 जून को क्यों मनाते हैं?', 'भारत ने 2014 में संयुक्त राष्ट्र महासभा में यह प्रस्ताव रखा, और उसी साल दिसंबर में संयुक्त राष्ट्र ने 21 जून को अंतरराष्ट्रीय योग दिवस घोषित किया। पहला योग दिवस 2015 में मनाया गया। 21 जून उत्तरी गोलार्ध में साल का सबसे लंबा दिन होता है।'),
               ('घर पर योग दिवस कैसे मनाएं?', 'परिवार के साथ कुछ आसान आसन और प्राणायाम करें, किसी स्थानीय या ऑनलाइन ग्रुप सेशन से जुड़ें, या एक महीने तक रोज़ सुबह कुछ मिनट योग करने का संकल्प लें। कोई बीमारी हो तो पहले डॉक्टर से पूछ लें।'),
               ('क्या अपने नाम वाला योग दिवस कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम लिखें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और ब्राउज़र में बनता है।')],
        'bn': [(f'{YEAR} সালে যোগ দিবস কবে?', f'আন্তর্জাতিক যোগ দিবস সোমবার, 21 জুন {YEAR}। প্রতি বছর 21 জুনই পালিত হয়।'),
               ('21 জুন যোগ দিবস কেন?', 'ভারত 2014 সালে রাষ্ট্রসংঘের সাধারণ সভায় এই প্রস্তাব দেয়, আর সেই বছরের ডিসেম্বরে রাষ্ট্রসংঘ 21 জুনকে আন্তর্জাতিক যোগ দিবস ঘোষণা করে। প্রথম যোগ দিবস পালিত হয় 2015 সালে। 21 জুন উত্তর গোলার্ধে বছরের দীর্ঘতম দিন।'),
               ('বাড়িতে কীভাবে যোগ দিবস পালন করা যায়?', 'পরিবারের সঙ্গে কয়েকটা সহজ আসন আর প্রাণায়াম করুন, পাড়ার বা অনলাইন কোনো দলের সঙ্গে যোগ দিন, বা এক মাস রোজ সকালে কয়েক মিনিট যোগ করার সংকল্প নিন। কোনো অসুখ থাকলে আগে ডাক্তারের পরামর্শ নিন।'),
               ('নিজের নাম দিয়ে যোগ দিবসের কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- Guru Purnima
O['guru-purnima'] = dict(
    slug='guru-purnima-wishes', motif='book', iso=f'{YEAR}-07-18',
    palettes=[['#7c2d12', '#c2410c', '#ffffff', '#fde68a'], ['#1e1b4b', '#4338ca', '#ffffff', '#fcd34d'], ['#713f12', '#a16207', '#ffffff', '#fef9c3']],
    name=('Guru Purnima', 'गुरु पूर्णिमा', 'গুরু পূর্ণিমা'),
    card=('Happy Guru Purnima', 'गुरु पूर्णिमा की हार्दिक शुभकामनाएं', 'শুভ গুরু পূর্ণিমা'),
    h1=('Guru Purnima Wishes', 'गुरु पूर्णिमा की शुभकामनाएं', 'গুরু পূর্ণিমার শুভেচ্ছা'),
    date=(f'Sunday, 18 July {YEAR} (Ashadha Purnima; the full-moon tithi begins on the evening of 17 July, check your local panchang)',
          f'रविवार, 18 जुलाई {YEAR} (आषाढ़ पूर्णिमा; पूर्णिमा तिथि 17 जुलाई की शाम से शुरू, स्थानीय पंचांग देखें)',
          f'রবিবার, 18 জুলাই {YEAR} (আষাঢ় পূর্ণিমা; পূর্ণিমা তিথি শুরু 17 জুলাই সন্ধ্যায়, পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Guru Purnima wishes', [
            'Happy Guru Purnima! A heartfelt thank you to every teacher who lit a lamp in my life.',
            'To the guru who showed me the way when I could not see it: pranam. Happy Guru Purnima.',
            'May the light of knowledge guide your path, today and always. Happy Guru Purnima.',
            'Teachers open the door; we walk through it. Thank you, and Happy Guru Purnima.',
            'On this full moon, remembering every person who taught me something worth knowing.']),
            ('For teachers and mentors', [
            'Sir, you taught us much more than the syllabus: you taught us how to think. Happy Guru Purnima.',
            "Ma'am, your patience with my endless questions shaped who I am today. Pranam on Guru Purnima.",
            'To my first boss and best mentor: thank you for every hard lesson and every second chance. Happy Guru Purnima.',
            'To my music teacher: every note I play still carries your guidance. Happy Guru Purnima.']),
            ('For parents, our first gurus', [
            'Maa, Papa, you were my first teachers and are still my best ones. Happy Guru Purnima.',
            'Before any school, you taught me honesty, hard work and kindness. Pranam on Guru Purnima.',
            'Dadi taught me prayers, Papa taught me maths, Maa taught me courage. Happy Guru Purnima to my family of gurus.']),
            ('For students, friends and colleagues', [
            'To my students: you teach me as much as I teach you. Happy Guru Purnima.',
            'To the friend who explained everything the night before every exam: you were my guru too. Happy Guru Purnima!',
            'Happy Guru Purnima to the colleague who always takes time to explain. The team is better because of you.']),
            ('Guru Purnima WhatsApp status', [
            'Gratitude to every guru who lit a lamp in my life.',
            'Behind every success is a teacher who believed. Happy Guru Purnima.',
            'Guru: the one who turns darkness into light.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'गुरु पूर्णिमा की हार्दिक शुभकामनाएं! मेरे जीवन में दीप जलाने वाले हर गुरु को दिल से धन्यवाद।',
            'जब रास्ता नहीं दिखता था, तब राह दिखाने वाले गुरु को प्रणाम। शुभ गुरु पूर्णिमा।',
            'ज्ञान का प्रकाश आज और हमेशा आपका मार्ग रोशन करे। गुरु पूर्णिमा की शुभकामनाएं।',
            'गुरु दरवाज़ा खोलते हैं, चलना हमें होता है। धन्यवाद गुरुजी, शुभ गुरु पूर्णिमा।',
            'इस पूर्णिमा पर हर उस इंसान को याद करते हुए, जिसने मुझे कुछ सार्थक सिखाया।']),
            ('शिक्षकों और मार्गदर्शकों के लिए', [
            'सर, आपने सिलेबस से कहीं ज़्यादा सिखाया: सोचना सिखाया। गुरु पूर्णिमा की शुभकामनाएं।',
            'मैडम, मेरे अनगिनत सवालों पर आपके धैर्य ने मुझे वह बनाया जो मैं आज हूं। गुरु पूर्णिमा पर प्रणाम।',
            'मेरे पहले बॉस और सबसे अच्छे मेंटर को: हर कड़े सबक़ और हर दूसरे मौक़े के लिए धन्यवाद। शुभ गुरु पूर्णिमा।',
            'मेरे संगीत गुरु को: मेरे हर सुर में आज भी आपकी सीख है। गुरु पूर्णिमा की शुभकामनाएं।']),
            ('माता-पिता, हमारे पहले गुरु', [
            'मां-पापा, आप मेरे पहले गुरु थे और आज भी सबसे अच्छे हैं। गुरु पूर्णिमा की शुभकामनाएं।',
            'स्कूल से पहले ही आपने ईमानदारी, मेहनत और दया सिखा दी। गुरु पूर्णिमा पर प्रणाम।',
            'दादी ने प्रार्थना सिखाई, पापा ने गणित, मां ने हिम्मत। मेरे गुरुओं के परिवार को शुभ गुरु पूर्णिमा।']),
            ('विद्यार्थियों, दोस्तों और साथियों के लिए', [
            'मेरे विद्यार्थियों को: जितना मैं तुम्हें सिखाता हूं, उतना ही तुमसे सीखता हूं। गुरु पूर्णिमा की शुभकामनाएं।',
            'हर परीक्षा से पहली रात सब कुछ समझाने वाले दोस्त को: तू भी मेरा गुरु था। शुभ गुरु पूर्णिमा!',
            'हमेशा समय निकालकर समझाने वाले साथी को गुरु पूर्णिमा की शुभकामनाएं। आपकी वजह से टीम बेहतर है।']),
            ('व्हाट्सऐप स्टेटस', [
            'मेरे जीवन में दीप जलाने वाले हर गुरु को नमन।',
            'हर सफलता के पीछे एक गुरु का भरोसा होता है। शुभ गुरु पूर्णिमा।',
            'गुरु वही, जो अंधेरे को रोशनी में बदल दे।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ গুরু পূর্ণিমা! জীবনে আলো জ্বালিয়েছেন যে শিক্ষকেরা, তাঁদের সবাইকে অন্তর থেকে ধন্যবাদ।',
            'যখন পথ দেখতে পাইনি, তখন পথ দেখিয়েছেন যে গুরু, তাঁকে প্রণাম। শুভ গুরু পূর্ণিমা।',
            'জ্ঞানের আলো আজ এবং চিরকাল আপনার পথ আলোকিত করুক। গুরু পূর্ণিমার শুভেচ্ছা।',
            'গুরু দরজা খুলে দেন, হাঁটতে হয় আমাদেরই। ধন্যবাদ, শুভ গুরু পূর্ণিমা।',
            'এই পূর্ণিমায় মনে পড়ছে সেই সব মানুষকে, যাঁরা আমাকে জানার মতো কিছু শিখিয়েছেন।']),
            ('শিক্ষক ও পথপ্রদর্শকদের জন্য', [
            'স্যার, সিলেবাসের চেয়ে অনেক বেশি শিখিয়েছেন: ভাবতে শিখিয়েছেন। গুরু পূর্ণিমার প্রণাম।',
            'দিদিমণি, আমার অফুরন্ত প্রশ্নে আপনার ধৈর্যই আমাকে আজকের আমি করেছে। শুভ গুরু পূর্ণিমা।',
            'আমার প্রথম বস আর সেরা মেন্টরকে: প্রতিটা কঠিন শিক্ষা আর প্রতিটা দ্বিতীয় সুযোগের জন্য ধন্যবাদ। শুভ গুরু পূর্ণিমা।',
            'আমার গানের গুরুকে: আমার প্রতিটা সুরে আজও আপনার শিক্ষা। গুরু পূর্ণিমার প্রণাম।']),
            ('মা-বাবা, আমাদের প্রথম গুরু', [
            'মা, বাবা, তোমরাই আমার প্রথম শিক্ষক, আর আজও সেরা। শুভ গুরু পূর্ণিমা।',
            'স্কুলে যাওয়ার আগেই তোমরা সততা, পরিশ্রম আর দয়া শিখিয়েছ। গুরু পূর্ণিমায় প্রণাম নিও।',
            'ঠাকুমা শিখিয়েছেন প্রার্থনা, বাবা অঙ্ক, মা সাহস। আমার গুরুদের পরিবারকে শুভ গুরু পূর্ণিমা।']),
            ('ছাত্রছাত্রী, বন্ধু ও সহকর্মীদের জন্য', [
            'আমার ছাত্রছাত্রীদের: তোমাদের যতটা শেখাই, ততটাই তোমাদের থেকে শিখি। শুভ গুরু পূর্ণিমা।',
            'প্রতিটা পরীক্ষার আগের রাতে সব বুঝিয়ে দেওয়া বন্ধুকে: তুইও আমার গুরু ছিলি। শুভ গুরু পূর্ণিমা!',
            'সবসময় সময় নিয়ে বুঝিয়ে দেন যে সহকর্মী, তাঁকে গুরু পূর্ণিমার শুভেচ্ছা। আপনার জন্যই টিমটা আরও ভালো।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'জীবনে আলো জ্বেলেছেন যে গুরুরা, তাঁদের সবাইকে প্রণাম।',
            'প্রতিটা সাফল্যের পেছনে থাকে এক গুরুর বিশ্বাস। শুভ গুরু পূর্ণিমা।',
            'গুরু তিনিই, যিনি অন্ধকারকে আলোয় বদলে দেন।'])],
    },
    money={
        'en': f'''<h2>The best money lesson from good teachers: start early</h2>
                    <p>Ask anyone who has managed money well and they will tell you the same thing: time matters more than timing. Say you invest ₹5,000 a month in an equity SIP until age 60, at an assumed 12% a year (returns are not guaranteed):</p>
                    <ul>
                        <li>Start at 25: you put in {inr(EARLY_IN)} and could end up with about <b>{inr(EARLY)}</b>.</li>
                        <li>Start at 35: you put in {inr(LATE_IN)} and could end up with about <b>{inr(LATE)}</b>. Ten years less of compounding makes a very large difference.</li>
                        <li>Try your own numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>, and see how raising your SIP every year helps in the <a href="step-up-sip-calculator">step-up SIP calculator</a>.</li>
                        <li>Pass the lesson on: teach your children to save a little from every gift and pocket money.</li>
                    </ul>''',
        'hi': f'''<h2>अच्छे गुरुओं की पैसों पर सबसे बड़ी सीख: जल्दी शुरू करें</h2>
                    <p>जिसने भी पैसा अच्छी तरह संभाला हो, वह यही कहेगा: सही समय ढूंढने से ज़्यादा ज़रूरी है समय देना। मान लीजिए आप 60 साल की उम्र तक हर महीने ₹5,000 की इक्विटी SIP करते हैं, अनुमानित 12% सालाना पर (रिटर्न की गारंटी नहीं है):</p>
                    <ul>
                        <li>25 की उम्र में शुरू करें: आप {inr(EARLY_IN)} लगाते हैं और लगभग <b>{inr(EARLY)}</b> बन सकते हैं।</li>
                        <li>35 की उम्र में शुरू करें: आप {inr(LATE_IN)} लगाते हैं और लगभग <b>{inr(LATE)}</b> बन सकते हैं। कंपाउंडिंग के दस साल कम होने से बहुत बड़ा फ़र्क़ पड़ता है।</li>
                        <li>अपनी रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं, और हर साल SIP बढ़ाने का असर <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> में देखें।</li>
                        <li>यह सीख आगे बढ़ाएं: बच्चों को हर तोहफ़े और जेबख़र्च में से थोड़ा बचाना सिखाएं।</li>
                    </ul>''',
        'bn': f'''<h2>ভালো গুরুদের সবচেয়ে বড় টাকার শিক্ষা: তাড়াতাড়ি শুরু করো</h2>
                    <p>যিনি টাকা ভালোভাবে সামলেছেন, তিনিই বলবেন: ঠিক সময় খোঁজার চেয়ে সময় দেওয়াটা বেশি জরুরি। ধরুন আপনি 60 বছর বয়স পর্যন্ত মাসে ₹5,000 করে ইকুইটি SIP করছেন, আনুমানিক বছরে 12% রিটার্নে (রিটার্নের নিশ্চয়তা নেই):</p>
                    <ul>
                        <li>25 বছরে শুরু করলে: জমা দেবেন {inr(EARLY_IN)}, হতে পারে প্রায় <b>{inr(EARLY)}</b>।</li>
                        <li>35 বছরে শুরু করলে: জমা দেবেন {inr(LATE_IN)}, হতে পারে প্রায় <b>{inr(LATE)}</b>। কম্পাউন্ডিংয়ের দশ বছর কম মানে বিরাট তফাত।</li>
                        <li>নিজের অঙ্ক বসিয়ে দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>, আর প্রতি বছর SIP বাড়ালে কী হয় দেখুন <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটরে</a>।</li>
                        <li>শিক্ষাটা এগিয়ে দিন: ছোটদের শেখান, প্রতিটা উপহার আর হাতখরচ থেকে একটু করে জমাতে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Guru Purnima in {YEAR}?', f'Guru Purnima is on Sunday, 18 July {YEAR}, the full moon (purnima) of the month of Ashadha. The purnima tithi begins on the evening of 17 July, so check a local panchang for exact timings.'),
               ('Why is Guru Purnima celebrated?', 'It is a day to honour teachers and spiritual guides. It is also called Vyasa Purnima, as it is traditionally observed as the birth anniversary of Maharishi Ved Vyasa. Buddhists mark the same full moon as the day the Buddha gave his first sermon at Sarnath.'),
               ('How do people celebrate Guru Purnima?', 'By visiting or calling their teachers and mentors, touching their feet or offering flowers, attending prayers at ashrams and temples, and thanking parents as their first gurus. Many students and music and dance learners hold special programmes for their gurus.'),
               ('Can I make a Guru Purnima card with my name?', 'Yes. Use the card maker at the top of this page: add your name or your teacher\'s, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में गुरु पूर्णिमा कब है?', f'गुरु पूर्णिमा रविवार, 18 जुलाई {YEAR} को है, जो आषाढ़ महीने की पूर्णिमा है। पूर्णिमा तिथि 17 जुलाई की शाम से शुरू होती है, इसलिए सही समय के लिए स्थानीय पंचांग देखें।'),
               ('गुरु पूर्णिमा क्यों मनाई जाती है?', 'यह शिक्षकों और आध्यात्मिक गुरुओं के सम्मान का दिन है। इसे व्यास पूर्णिमा भी कहते हैं, क्योंकि परंपरा से इसे महर्षि वेदव्यास की जयंती के रूप में मनाया जाता है। बौद्ध धर्म में इसी पूर्णिमा को भगवान बुद्ध के सारनाथ में पहले उपदेश का दिन माना जाता है।'),
               ('गुरु पूर्णिमा कैसे मनाते हैं?', 'अपने शिक्षकों और मार्गदर्शकों से मिलकर या फ़ोन करके, उनके पैर छूकर या फूल भेंट करके, आश्रमों और मंदिरों में पूजा में शामिल होकर, और माता-पिता को पहले गुरु के रूप में धन्यवाद देकर। संगीत और नृत्य सीखने वाले कई विद्यार्थी अपने गुरु के लिए विशेष कार्यक्रम करते हैं।'),
               ('क्या अपने नाम वाला गुरु पूर्णिमा कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना या अपने गुरु का नाम लिखें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और ब्राउज़र में बनता है।')],
        'bn': [(f'{YEAR} সালে গুরু পূর্ণিমা কবে?', f'গুরু পূর্ণিমা রবিবার, 18 জুলাই {YEAR}, আষাঢ় মাসের পূর্ণিমা। পূর্ণিমা তিথি শুরু হয় 17 জুলাই সন্ধ্যায়, তাই সঠিক সময়ের জন্য পঞ্জিকা দেখে নিন।'),
               ('গুরু পূর্ণিমা কেন পালন করা হয়?', 'শিক্ষক আর আধ্যাত্মিক গুরুদের সম্মান জানানোর দিন এটি। একে ব্যাস পূর্ণিমাও বলা হয়, কারণ ঐতিহ্য অনুযায়ী দিনটি মহর্ষি বেদব্যাসের জন্মতিথি। বৌদ্ধরা এই পূর্ণিমাকে সারনাথে বুদ্ধদেবের প্রথম উপদেশের দিন হিসেবে পালন করেন।'),
               ('গুরু পূর্ণিমা কীভাবে পালিত হয়?', 'শিক্ষক আর পথপ্রদর্শকদের সঙ্গে দেখা করে বা ফোন করে, প্রণাম করে বা ফুল দিয়ে, আশ্রম ও মন্দিরে প্রার্থনায় যোগ দিয়ে, আর প্রথম গুরু হিসেবে মা-বাবাকে ধন্যবাদ জানিয়ে। গান আর নাচের অনেক শিক্ষার্থী গুরুর জন্য বিশেষ অনুষ্ঠান করেন।'),
               ('নিজের নাম দিয়ে গুরু পূর্ণিমার কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে আপনার বা গুরুর নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, ব্রাউজারেই তৈরি হয়।')],
    })
