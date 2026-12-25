"""Pongal, Valentine's Day, Easter, New Financial Year and Bohag Bihu."""
from wish_helpers import YEAR, inr, sip_fv
O = {}

FY = f'{YEAR}-{str(YEAR + 1)[-2:]}'          # 2027-28
PREV_FY = f'{YEAR - 1}-{str(YEAR)[-2:]}'     # 2026-27


def step_up_fv(m, step, r, yrs):
    """Monthly SIP of m, raised by step% every year, at r% a year (start-of-month deposits)."""
    i, fv, amt = r / 1200, 0.0, m
    for y in range(yrs):
        for _ in range(12):
            fv = (fv + amt) * (1 + i)
        amt *= 1 + step / 100
    return fv


PONGAL_SIP = sip_fv(3000, 12, 15)          # Pongal: ₹3,000 a month for 15 years
COUPLE_SIP = sip_fv(10000, 12, 10)         # Valentine's: ₹5,000 each (₹10,000 together) for 10 years
EASTER_SIP = sip_fv(2000, 12, 10)          # Easter: ₹2,000 a month for 10 years
FY_FLAT = sip_fv(5000, 12, 15)             # New FY: ₹5,000 a month, flat, 15 years
FY_STEP = step_up_fv(5000, 10, 12, 15)     # New FY: ₹5,000 a month, +10% a year, 15 years
BIHU_SIP = sip_fv(2500, 12, 15)            # Bohag Bihu: ₹2,500 a month for 15 years

CARD_FAQ = {
    'en': ('Can I make a card with my name on it?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made right in your browser.'),
    'hi': ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।'),
    'bn': ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরে কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।'),
}

# ---------------------------------------------------------------- Pongal
O['pongal'] = dict(
    slug='pongal-wishes', motif='sun', iso=f'{YEAR}-01-15',
    palettes=[['#7c2d12', '#c2410c', '#ffffff', '#fde047'], ['#14532d', '#15803d', '#ffffff', '#fde68a'], ['#78350f', '#b45309', '#ffffff', '#fef3c7']],
    name=('Pongal', 'पोंगल', 'পোঙ্গল'),
    card=('Happy Pongal', 'पोंगल की हार्दिक शुभकामनाएं', 'শুভ পোঙ্গল'),
    h1=('Pongal Wishes', 'पोंगल की शुभकामनाएं', 'পোঙ্গলের শুভেচ্ছা'),
    date=(f'Friday, 15 January {YEAR}: Thai Pongal (Bhogi on Thursday 14 January, Mattu Pongal on Saturday 16 January, Kaanum Pongal on Sunday 17 January; some calendars, especially outside India, list Pongal on 14 January)',
          f'शुक्रवार, 15 जनवरी {YEAR}: थाई पोंगल (भोगी गुरुवार 14 जनवरी, मट्टू पोंगल शनिवार 16 जनवरी, कानुम पोंगल रविवार 17 जनवरी; कुछ कैलेंडर, ख़ासकर विदेशों में, पोंगल 14 जनवरी को बताते हैं)',
          f'শুক্রবার, 15 জানুয়ারি {YEAR}: থাই পোঙ্গল (ভোগি বৃহস্পতিবার 14 জানুয়ারি, মাট্টু পোঙ্গল শনিবার 16 জানুয়ারি, কানুম পোঙ্গল রবিবার 17 জানুয়ারি; কিছু ক্যালেন্ডারে, বিশেষ করে বিদেশে, পোঙ্গল 14 জানুয়ারি)'),
    sections={
        'en': [('Short Pongal wishes', [
            'Pongalo Pongal! May your pot overflow with sweet pongal and your home with good news this Thai month.',
            'Iniya Pongal Nalvazhthukkal! Wishing you a harvest of health, laughter and full granaries.',
            'Fresh rice, new jaggery, sugarcane by the door and the morning sun on the kolam. Happy Pongal!',
            'May the Sun that ripens the fields bring warmth and plenty to your family. Happy Thai Pongal.']),
            ('For family', [
            'Amma, the moment the milk boils over and we all shout "Pongalo Pongal" is my favourite part of the year. Happy Pongal to our whole family.',
            'Appa, thank you for teaching us that a good harvest begins with patient work. Wishing you a peaceful, plentiful Pongal.',
            'To Paati, whose kolam is still the neatest on the street: may this Pongal bring you good health and many more mornings in the sun.']),
            ('For friends', [
            'To the friend who always grabs the biggest piece of sugarcane: may your year be as sweet as it is crunchy. Happy Pongal!',
            'Bhogi bonfire, sweet pongal, cows with painted horns and a Kaanum Pongal picnic. Save me a seat for all four days, friend!',
            'Far from home this Pongal? Make a small pot of sakkarai pongal tonight; the taste of home travels well. Iniya Pongal Nalvazhthukkal!']),
            ('For colleagues and clients', [
            'Wishing you and your family a joyful Pongal. May the new season bring steady growth and good results to all of us.',
            'Happy Pongal to the whole team. Like the farmers we honour today, may our patient work turn into a rich harvest.',
            'Warm Pongal greetings to you and your family. Thank you for your trust; we look forward to growing together this year.']),
            ('For farmers and the harvest', [
            'On Thai Pongal, a heartfelt thank you to every farmer whose early mornings fill our plates. May your fields stay green.',
            'May the rains be kind, the soil rich and the prices fair. Pongal wishes to every farming family.',
            "Mattu Pongal greetings! Here is to the cattle who share the farmer's work. May they be garlanded, rested and well fed today."]),
            ('Pongal WhatsApp status', [
            'Pongalo Pongal! Sweet pot, sweet year.',
            'Kolam at the door, sugarcane in hand. Happy Pongal.',
            'Let the old go in the Bhogi fire. Welcome, Thai!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'पोंगल की हार्दिक शुभकामनाएं! जैसे मिट्टी के बर्तन में पोंगल उफनता है, वैसे ही आपके घर में ख़ुशियां उमड़ती रहें।',
            'नया चावल, नया गुड़, दरवाज़े पर गन्ना और आंगन में सजा कोलम। आपको पोंगल की ढेरों शुभकामनाएं।',
            'सूर्य देव आपके जीवन में गर्माहट, सेहत और भरपूर अन्न लाएं। थाई पोंगल मुबारक हो।',
            'फ़सल के इस त्योहार पर आपकी मेहनत का हर दाना सोना बने। पोंगलो पोंगल!']),
            ('परिवार के लिए', [
            'अम्मा, जब दूध उफनता है और हम सब एक साथ "पोंगलो पोंगल" पुकारते हैं, वही साल का सबसे प्यारा पल होता है। पूरे परिवार को पोंगल की शुभकामनाएं।',
            'अप्पा, आपने सिखाया कि अच्छी फ़सल धीरज वाली मेहनत से आती है। आपको सुख-समृद्धि भरा पोंगल मुबारक।',
            'पाट्टी, आपका कोलम आज भी पूरी गली में सबसे सुंदर है। यह पोंगल आपके लिए अच्छी सेहत और धूप भरी सुबहें लाए।']),
            ('दोस्तों के लिए', [
            'गन्ने का सबसे बड़ा टुकड़ा हमेशा तू ही उठा लेता है! तेरा साल भी उतना ही मीठा और रसीला हो। हैप्पी पोंगल, दोस्त।',
            'भोगी की आग, मीठा पोंगल, रंगे सींगों वाली गायें और कानुम पोंगल की पिकनिक। चारों दिन मेरे लिए जगह रखना!',
            'इस बार घर से दूर हो? आज रात छोटे बर्तन में ही सही, शक्करई पोंगल बना लेना। घर का स्वाद साथ चलता है। पोंगल की शुभकामनाएं।']),
            ('साथियों और क्लाइंट्स के लिए', [
            'आपको और आपके परिवार को पोंगल की हार्दिक शुभकामनाएं। नया मौसम हम सबके काम में बढ़त और अच्छे नतीजे लाए।',
            'पूरी टीम को पोंगल मुबारक। जिन किसानों का आज हम सम्मान करते हैं, उन्हीं की तरह हमारी मेहनत भी भरपूर फ़सल बने।',
            'आपके भरोसे के लिए धन्यवाद। पोंगल पर आपके घर-परिवार की ख़ुशहाली की कामना करते हैं, इस साल साथ मिलकर और आगे बढ़ें।']),
            ('किसानों और फ़सल के लिए', [
            'थाई पोंगल पर हर उस किसान को दिल से धन्यवाद, जिसकी भोर की मेहनत से हमारी थाली भरती है। आपके खेत हरे-भरे रहें।',
            'बारिश मेहरबान रहे, मिट्टी उपजाऊ रहे और फ़सल का सही दाम मिले। हर किसान परिवार को पोंगल की शुभकामनाएं।',
            'मट्टू पोंगल की शुभकामनाएं! खेतों में साथ निभाने वाले गाय-बैलों को आज माला, आराम और भरपेट चारा मिले।']),
            ('व्हाट्सऐप स्टेटस', [
            'पोंगलो पोंगल! मीठा बर्तन, मीठा साल।',
            'दरवाज़े पर कोलम, हाथ में गन्ना। हैप्पी पोंगल।',
            'पुराना भोगी की आग में, नया थाई के स्वागत में।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'পোঙ্গলের আন্তরিক শুভেচ্ছা! মাটির হাঁড়িতে যেমন পোঙ্গল উথলে ওঠে, তেমনই আপনার ঘর ভরে উঠুক আনন্দে।',
            'নতুন চাল, নতুন গুড়, দরজায় আখ আর উঠোনে কোলমের আলপনা। শুভ পোঙ্গল।',
            'সূর্যদেব আপনার জীবনে আনুন উষ্ণতা, সুস্বাস্থ্য আর ভরা গোলা। শুভ থাই পোঙ্গল।',
            'ফসলের এই উৎসবে আপনার পরিশ্রমের প্রতিটা দানা সোনা হয়ে উঠুক। পোঙ্গালো পোঙ্গল!']),
            ('পরিবারের জন্য', [
            'মা, দুধ উথলে উঠলেই সবাই মিলে "পোঙ্গালো পোঙ্গল" বলে চেঁচিয়ে ওঠা — বছরের সবচেয়ে প্রিয় মুহূর্ত ওটাই। পুরো পরিবারকে শুভ পোঙ্গল।',
            'বাবা, তুমিই শিখিয়েছ ভালো ফসল আসে ধৈর্যের পরিশ্রমে। তোমার পোঙ্গল সুখে-শান্তিতে ভরে উঠুক।',
            'ঠাকুমা, তোমার কোলম আজও পাড়ার সবচেয়ে সুন্দর। এই পোঙ্গল তোমার জন্য আনুক সুস্বাস্থ্য আর রোদ-ঝলমলে সকাল।']),
            ('বন্ধুদের জন্য', [
            'আখের সবচেয়ে বড় টুকরোটা সবসময় তুই-ই নিস! তোর বছরটাও তেমনই মিষ্টি আর রসালো হোক। শুভ পোঙ্গল, বন্ধু।',
            'ভোগির আগুন, মিষ্টি পোঙ্গল, রং-করা শিংয়ের গরু আর কানুম পোঙ্গলের পিকনিক। চারটে দিনই আমার জন্য জায়গা রাখিস!',
            'এবার বাড়ি থেকে দূরে? আজ রাতে ছোট্ট হাঁড়িতে হলেও একটু শক্করই পোঙ্গল রেঁধে নিস। বাড়ির স্বাদ সঙ্গেই থাকে। শুভ পোঙ্গল।']),
            ('সহকর্মী ও ক্লায়েন্টদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে পোঙ্গলের আন্তরিক শুভেচ্ছা। নতুন মরসুম আমাদের সবার কাজে আনুক উন্নতি আর ভালো ফল।',
            'পুরো টিমকে শুভ পোঙ্গল। আজ যে চাষিদের আমরা সম্মান জানাই, তাঁদের মতোই আমাদের পরিশ্রমও ভরা ফসল হয়ে উঠুক।',
            'আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ। পোঙ্গলে আপনার পরিবারের মঙ্গল কামনা করি, এ বছর একসঙ্গে আরও এগিয়ে যাই।']),
            ('চাষি আর ফসলের জন্য', [
            'থাই পোঙ্গলে সেই প্রত্যেক চাষিকে আন্তরিক ধন্যবাদ, যাঁর ভোরের পরিশ্রমে আমাদের থালা ভরে। আপনার খেত সবুজ থাকুক।',
            'বৃষ্টি সদয় হোক, মাটি উর্বর থাকুক, ফসলের ন্যায্য দাম মিলুক। প্রতিটি কৃষক পরিবারকে পোঙ্গলের শুভেচ্ছা।',
            'মাট্টু পোঙ্গলের শুভেচ্ছা! খেতের কাজে যারা পাশে থাকে, সেই গরু-বলদেরা আজ পাক মালা, বিশ্রাম আর পেট ভরা খাবার।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'পোঙ্গালো পোঙ্গল! মিষ্টি হাঁড়ি, মিষ্টি বছর।',
            'দরজায় কোলম, হাতে আখ। শুভ পোঙ্গল।',
            'পুরোনো যাক ভোগির আগুনে, স্বাগত থাই মাস।'])],
    },
    money={
        'en': f'''<h2>Let your savings boil over too</h2>
                    <p>The pongal pot is allowed to overflow as a sign of plenty. Savings overflow the same way when you give them time. ₹3,000 a month in a SIP for 15 years grows to about <b>{inr(PONGAL_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Ideas for the new season:</p>
                    <ul>
                        <li>Start a monthly SIP in the harvest month and leave it alone. Try your own numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Raise it a little every year as income grows; the <a href="step-up-sip-calculator">step-up SIP calculator</a> shows the difference.</li>
                        <li>For a known cost a year away, such as school fees or next season's seeds, a <a href="rd-calculator">recurring deposit</a> keeps the money safe and separate.</li>
                    </ul>''',
        'hi': f'''<h2>बचत को भी उफनने दें</h2>
                    <p>पोंगल का बर्तन जान-बूझकर उफनने दिया जाता है, यह भरपूरी का शगुन है। बचत भी समय देने पर ऐसे ही बढ़ती है। 15 साल तक हर महीने ₹3,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(PONGAL_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। नए मौसम के लिए कुछ सुझाव:</p>
                    <ul>
                        <li>फ़सल के महीने में मासिक SIP शुरू करें और उसे छेड़ें नहीं। अपने आंकड़े <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                        <li>आमदनी बढ़ने के साथ हर साल SIP थोड़ी बढ़ाएं; <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> फ़र्क़ दिखाएगा।</li>
                        <li>साल भर बाद आने वाले तय ख़र्च, जैसे स्कूल फ़ीस या अगले मौसम के बीज, के लिए <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> पैसे को सुरक्षित और अलग रखता है।</li>
                    </ul>''',
        'bn': f'''<h2>সঞ্চয়ও উথলে উঠুক</h2>
                    <p>পোঙ্গলের হাঁড়ি ইচ্ছে করেই উথলে উঠতে দেওয়া হয়, এটা প্রাচুর্যের শুভ লক্ষণ। সময় দিলে সঞ্চয়ও এভাবেই বাড়ে। 15 বছর ধরে মাসে ₹3,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(PONGAL_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। নতুন মরসুমের জন্য কয়েকটা ভাবনা:</p>
                    <ul>
                        <li>ফসলের মাসেই একটা মাসিক SIP শুরু করুন, তারপর আর হাত দেবেন না। নিজের হিসেব দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>আয় বাড়লে প্রতি বছর SIP-ও একটু বাড়ান; <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটর</a> তফাতটা দেখাবে।</li>
                        <li>এক বছর পরের নির্দিষ্ট খরচ, যেমন স্কুলের ফি বা পরের মরসুমের বীজ, তার জন্য <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> টাকা নিরাপদ আর আলাদা রাখে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Pongal in {YEAR}?', f'Thai Pongal, the main day, is on Friday, 15 January {YEAR} in Indian panchangs, because the Sun enters Makara (Capricorn) after sunset on 14 January. Bhogi is on Thursday 14 January, Mattu Pongal on Saturday 16 January and Kaanum Pongal on Sunday 17 January. Some calendars, especially outside India, show Pongal on 14 January, so check your local calendar.'),
               ('Why is Pongal celebrated?', 'Pongal is the harvest festival of Tamil Nadu and Tamil communities around the world. It marks the start of the Tamil month of Thai and gives thanks to the Sun, the rain, the land and the cattle for the harvest. The name comes from the dish pongal, fresh rice cooked with milk and jaggery until it boils over, a sign of plenty.'),
               ('What happens on the four days of Pongal?', 'On Bhogi, families clear out old things, clean their homes and light bonfires. On Thai Pongal, pongal is cooked, often outdoors facing the sun, and kolams are drawn at the door. Mattu Pongal honours cattle, which are bathed, decorated and fed. Kaanum Pongal is for visiting relatives and going out together.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में पोंगल कब है?', f'मुख्य दिन थाई पोंगल भारतीय पंचांगों के अनुसार शुक्रवार, 15 जनवरी {YEAR} को है, क्योंकि सूर्य 14 जनवरी को सूर्यास्त के बाद मकर राशि में प्रवेश करते हैं। भोगी गुरुवार 14 जनवरी, मट्टू पोंगल शनिवार 16 जनवरी और कानुम पोंगल रविवार 17 जनवरी को है। कुछ कैलेंडर, ख़ासकर विदेशों में, पोंगल 14 जनवरी को दिखाते हैं, इसलिए स्थानीय कैलेंडर देख लें।'),
               ('पोंगल क्यों मनाया जाता है?', 'पोंगल तमिलनाडु और दुनिया भर के तमिल समुदाय का फ़सल उत्सव है। यह तमिल महीने थाई की शुरुआत है, जिसमें अच्छी फ़सल के लिए सूर्य, बारिश, धरती और मवेशियों का आभार माना जाता है। नाम पोंगल पकवान से आया है: नया चावल, दूध और गुड़ जिसे उफनने तक पकाया जाता है, जो भरपूरी का प्रतीक है।'),
               ('पोंगल के चार दिनों में क्या होता है?', 'भोगी पर पुरानी चीज़ें हटाई जाती हैं, घर साफ़ होते हैं और अलाव जलता है। थाई पोंगल पर अक्सर खुले में सूर्य की ओर मुंह करके पोंगल पकाया जाता है और दरवाज़े पर कोलम बनता है। मट्टू पोंगल पर गाय-बैलों को नहलाकर सजाया और खिलाया जाता है। कानुम पोंगल रिश्तेदारों से मिलने और साथ घूमने का दिन है।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে পোঙ্গল কবে?', f'মূল দিন থাই পোঙ্গল ভারতীয় পঞ্জিকা অনুযায়ী শুক্রবার, 15 জানুয়ারি {YEAR}, কারণ সূর্য 14 জানুয়ারি সূর্যাস্তের পরে মকর রাশিতে প্রবেশ করে। ভোগি বৃহস্পতিবার 14 জানুয়ারি, মাট্টু পোঙ্গল শনিবার 16 জানুয়ারি আর কানুম পোঙ্গল রবিবার 17 জানুয়ারি। কিছু ক্যালেন্ডারে, বিশেষ করে বিদেশে, পোঙ্গল 14 জানুয়ারি দেখানো হয়, তাই স্থানীয় ক্যালেন্ডার দেখে নিন।'),
               ('পোঙ্গল কেন পালন করা হয়?', 'পোঙ্গল তামিলনাড়ু আর সারা বিশ্বের তামিল মানুষের ফসলের উৎসব। এটি তামিল থাই মাসের শুরু, যেখানে ভালো ফসলের জন্য সূর্য, বৃষ্টি, মাটি আর গবাদি পশুকে কৃতজ্ঞতা জানানো হয়। নামটা এসেছে পোঙ্গল নামের খাবার থেকে: নতুন চাল, দুধ আর গুড় উথলে ওঠা পর্যন্ত রান্না করা হয়, যা প্রাচুর্যের প্রতীক।'),
               ('পোঙ্গলের চার দিনে কী হয়?', 'ভোগির দিন পুরোনো জিনিস সরানো হয়, ঘর পরিষ্কার হয়, আগুন জ্বালানো হয়। থাই পোঙ্গলে অনেকে খোলা জায়গায় সূর্যের দিকে মুখ করে পোঙ্গল রাঁধেন, দরজায় কোলম আঁকা হয়। মাট্টু পোঙ্গলে গরু-বলদকে স্নান করিয়ে সাজানো আর খাওয়ানো হয়। কানুম পোঙ্গল আত্মীয়দের সঙ্গে দেখা করা আর একসঙ্গে বেড়ানোর দিন।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- Valentine's Day
O['valentines-day'] = dict(
    slug='valentines-day-wishes', motif='heart', iso=f'{YEAR}-02-14',
    palettes=[['#881337', '#e11d48', '#ffffff', '#fecdd3'], ['#7f1d1d', '#b91c1c', '#ffffff', '#fda4af'], ['#581c87', '#a21caf', '#ffffff', '#f9a8d4']],
    name=("Valentine's Day", 'वैलेंटाइन डे', 'ভ্যালেন্টাইনস ডে'),
    card=("Happy Valentine's Day", 'हैप्पी वैलेंटाइन डे', 'হ্যাপি ভ্যালেন্টাইনস ডে'),
    h1=("Valentine's Day Wishes", 'वैलेंटाइन डे की शुभकामनाएं', 'ভ্যালেন্টাইনস ডে-র শুভেচ্ছা'),
    date=(f'Sunday, 14 February {YEAR} (the date is the same every year)',
          f'रविवार, 14 फ़रवरी {YEAR} (हर साल यही तारीख़ रहती है)',
          f'রবিবার, 14 ফেব্রুয়ারি {YEAR} (প্রতি বছর একই তারিখ)'),
    sections={
        'en': [("Short Valentine's Day wishes", [
            "Happy Valentine's Day to the one who makes ordinary days feel like a celebration. Thank you for choosing me, every day.",
            "You are my favourite hello and the reason I smile at my phone. Happy Valentine's Day, my love.",
            "Two cups of chai, one shared blanket and a lifetime of little jokes. Happy Valentine's Day to us.",
            "Love is not just roses today; it is how you remember my small things all year. Happy Valentine's Day."]),
            ('For your husband or wife', [
            "To my husband, who still saves me the last bite: after all these years you still make my heart race. Happy Valentine's Day.",
            "To my wife, who turns a rented flat into a home and a bad day into a funny story. I would choose you again, every single time.",
            "Through EMIs, school runs and late-night fevers, our love has only grown quieter and stronger. Happy Valentine's Day, partner."]),
            ('For your partner', [
            "Our first date felt too short, and so has every one since. Happy Valentine's Day to my favourite person.",
            "You make me braver, kinder and a little sillier. Thank you for being mine. Happy Valentine's Day.",
            "I do not need a grand gesture; your hand in mine on a long evening walk is enough. Happy Valentine's Day, love."]),
            ('For a long-distance love', [
            "Miles between us, yet you are my first good-morning text and my last good-night call. Happy Valentine's Day, my love.",
            "Different time zones, same heartbeat. Counting the days until I can say Happy Valentine's Day in person.",
            "Until the next airport hug, here is a virtual one that lasts all day. Missing you, loving you. Happy Valentine's Day."]),
            ('For friends and for yourself', [
            "To my friends who show up with snacks and honest advice: you are a love story too. Happy Valentine's Day!",
            "Single, taken or it's complicated, you deserve flowers today. Buy yourself some, and Happy Valentine's Day.",
            "This Valentine's Day, be gentle with yourself. Rest, eat well, call someone who loves you and smile at the mirror."]),
            ("Valentine's Day WhatsApp status", [
            "You + me = my favourite story. Happy Valentine's Day.",
            "Loved, lucky and grateful. Happy Valentine's Day.",
            'Love yourself first, then share it generously.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'उस इंसान को वैलेंटाइन डे की शुभकामनाएं, जिसकी वजह से हर आम दिन भी ख़ास लगता है। हर रोज़ मुझे चुनने के लिए शुक्रिया।',
            'तुम्हारा मैसेज आते ही चेहरे पर जो मुस्कान आती है, वही मेरा सबसे प्यारा पल है। हैप्पी वैलेंटाइन डे, जान।',
            'दो कप चाय, एक कंबल और ज़िंदगी भर के छोटे-छोटे मज़ाक। हम दोनों को हैप्पी वैलेंटाइन डे।',
            'प्यार सिर्फ़ आज के गुलाब में नहीं, तुम्हारी उन छोटी-छोटी परवाहों में है जो साल भर साथ रहती हैं। वैलेंटाइन डे मुबारक।']),
            ('पति या पत्नी के लिए', [
            'मेरे पति के नाम, जो आज भी आख़िरी निवाला मेरे लिए छोड़ देते हैं। इतने साल बाद भी दिल वैसे ही धड़कता है। हैप्पी वैलेंटाइन डे।',
            'मेरी पत्नी के नाम, जो किराए के मकान को घर बना देती है और बुरे दिन को हंसी का क़िस्सा। हर बार तुम्हें ही चुनूंगा। हैप्पी वैलेंटाइन डे।',
            'EMI, स्कूल की भागदौड़ और रात भर के बुख़ार के बीच हमारा प्यार और गहरा, और मज़बूत हुआ है। वैलेंटाइन डे की शुभकामनाएं, हमसफ़र।']),
            ('पार्टनर के लिए', [
            'हमारी पहली मुलाक़ात बहुत छोटी लगी थी, और उसके बाद की हर मुलाक़ात भी। मेरे सबसे प्यारे इंसान को हैप्पी वैलेंटाइन डे।',
            'तुम्हारे साथ मैं थोड़ा ज़्यादा हिम्मती, थोड़ा ज़्यादा नरम और थोड़ा ज़्यादा पागल हो जाता हूं। मेरा बनने के लिए शुक्रिया।',
            'मुझे बड़े-बड़े तोहफ़े नहीं चाहिए, शाम की लंबी सैर पर तुम्हारा हाथ थामे रहना ही काफ़ी है। हैप्पी वैलेंटाइन डे।']),
            ('दूर रहने वाले प्यार के लिए', [
            'हमारे बीच मीलों की दूरी है, फिर भी सुबह का पहला मैसेज और रात की आख़िरी कॉल तुम्हारी ही होती है। हैप्पी वैलेंटाइन डे।',
            'टाइम ज़ोन अलग हैं, पर दिल की धड़कन एक। उस दिन का इंतज़ार है जब आमने-सामने वैलेंटाइन डे विश करूंगा।',
            'अगली एयरपोर्ट वाली झप्पी तक, यह वर्चुअल झप्पी पूरे दिन के लिए रख लो। तुम्हारी बहुत याद आ रही है। हैप्पी वैलेंटाइन डे।']),
            ('दोस्तों और ख़ुद के लिए', [
            'स्नैक्स और खरी-खरी सलाह लेकर हमेशा हाज़िर रहने वाले दोस्तों, तुम भी मेरी एक प्रेम कहानी हो। हैप्पी वैलेंटाइन डे!',
            'सिंगल हो, किसी के साथ हो या मामला उलझा हुआ है, आज फूल तो बनते हैं। ख़ुद के लिए ख़रीद लो और मुस्कुराओ।',
            'इस वैलेंटाइन डे ख़ुद से भी प्यार करें। आराम करें, अच्छा खाएं, किसी अपने को फ़ोन करें और आईने में मुस्कुराएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'तुम और मैं, मेरी सबसे प्यारी कहानी।',
            'प्यार मिला, साथ मिला, शुक्रिया ज़िंदगी। हैप्पी वैलेंटाइन डे।',
            'पहले ख़ुद से प्यार, फिर दिल खोलकर बांटो।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'যার জন্য সাধারণ দিনগুলোও উৎসব মনে হয়, তাকে ভ্যালেন্টাইনস ডে-র শুভেচ্ছা। রোজ আমাকে বেছে নেওয়ার জন্য ধন্যবাদ।',
            'তোমার মেসেজ এলেই ফোনের দিকে তাকিয়ে যে হাসিটা আসে, সেটাই আমার প্রিয় মুহূর্ত। হ্যাপি ভ্যালেন্টাইনস ডে।',
            'দু-কাপ চা, একটা চাদর আর সারাজীবনের ছোট ছোট খুনসুটি। আমাদের দুজনকে হ্যাপি ভ্যালেন্টাইনস ডে।',
            'ভালোবাসা শুধু আজকের গোলাপে নয়, সারা বছর তোমার ছোট ছোট খেয়াল রাখায়। শুভ ভ্যালেন্টাইনস ডে।']),
            ('স্বামী বা স্ত্রীর জন্য', [
            'আমার বরকে, যে আজও শেষ গ্রাসটা আমার জন্য রেখে দেয়। এত বছর পরেও বুকটা একই রকম ধুকপুক করে। হ্যাপি ভ্যালেন্টাইনস ডে।',
            'আমার বউকে, যে ভাড়াবাড়িকেও ঘর বানিয়ে ফেলে আর খারাপ দিনকে হাসির গল্প। যতবার সুযোগ পাব, তোমাকেই বেছে নেব।',
            'EMI, স্কুলের দৌড়ঝাঁপ আর রাত জেগে জ্বর সামলানোর মধ্যেও আমাদের ভালোবাসা আরও গভীর হয়েছে। শুভ ভ্যালেন্টাইনস ডে, জীবনসঙ্গী।']),
            ('প্রিয় মানুষের জন্য', [
            'আমাদের প্রথম দেখাটা খুব ছোট মনে হয়েছিল, তারপরের প্রতিটাও তাই। আমার সবচেয়ে প্রিয় মানুষকে হ্যাপি ভ্যালেন্টাইনস ডে।',
            'তোমার পাশে আমি একটু বেশি সাহসী, একটু বেশি নরম আর একটু বেশি পাগল। আমার হয়ে থাকার জন্য ধন্যবাদ।',
            'বড়সড় উপহার চাই না, সন্ধের লম্বা হাঁটায় তোমার হাতটা ধরে থাকলেই যথেষ্ট। শুভ ভ্যালেন্টাইনস ডে।']),
            ('দূরে থাকা ভালোবাসার জন্য', [
            'আমাদের মাঝে অনেক মাইলের দূরত্ব, তবু সকালের প্রথম মেসেজ আর রাতের শেষ ফোনটা তোমারই। হ্যাপি ভ্যালেন্টাইনস ডে।',
            'টাইম জোন আলাদা, কিন্তু হৃদস্পন্দন একই। সামনাসামনি শুভেচ্ছা জানানোর দিনটার অপেক্ষায় আছি।',
            'পরের বার এয়ারপোর্টে জড়িয়ে ধরা পর্যন্ত এই ভার্চুয়াল আলিঙ্গনটা সারাদিনের জন্য রেখে দাও। খুব মনে পড়ছে তোমায়।']),
            ('বন্ধুদের আর নিজের জন্য', [
            'স্ন্যাকস আর সোজাসাপটা পরামর্শ নিয়ে সবসময় হাজির বন্ধুরা, তোরাও আমার এক ভালোবাসার গল্প। হ্যাপি ভ্যালেন্টাইনস ডে!',
            'সিঙ্গল, কারও সঙ্গে, নাকি ব্যাপারটা জটিল — আজ ফুল তোমার পাওনা। নিজের জন্যই কিনে নাও আর হাসো।',
            'এই ভ্যালেন্টাইনস ডে-তে নিজেকেও একটু ভালোবাসুন। বিশ্রাম নিন, ভালো খান, প্রিয় কাউকে ফোন করুন, আয়নায় হাসুন।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'তুমি আর আমি, আমার প্রিয় গল্প।',
            'ভালোবাসায়, কৃতজ্ঞতায় ভরা দিন। হ্যাপি ভ্যালেন্টাইনস ডে।',
            'আগে নিজেকে ভালোবাসো, তারপর মন খুলে বিলিয়ে দাও।'])],
    },
    money={
        'en': f'''<h2>Love grows faster with a shared plan</h2>
                    <p>Money talk is not unromantic; it is one of the kindest things a couple can do together. If you each put ₹5,000 a month (₹10,000 together) into a SIP for a shared goal, it grows to about <b>{inr(COUPLE_SIP)}</b> in 10 years at an assumed 12% a year (returns are not guaranteed). A few things to plan together:</p>
                    <ul>
                        <li>Write down two or three shared goals, such as a home, a trip or a child's education, and see the monthly amount each needs in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>Thinking of a home? Check what EMI you can both live with comfortably in the <a href="home-loan-emi-calculator">home loan EMI calculator</a> before you visit sites.</li>
                        <li>Build a joint emergency fund of a few months of expenses; a <a href="rd-calculator">recurring deposit</a> is a simple way to start.</li>
                        <li>Each partner can compare the old and new tax regimes for their own salary in the <a href="old-vs-new-tax-regime-calculator">tax regime calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>साझा योजना से प्यार और पक्का होता है</h2>
                    <p>पैसों की बात करना बेरुख़ी नहीं, बल्कि एक-दूसरे की सबसे बड़ी परवाह है। अगर आप दोनों हर महीने ₹5,000-₹5,000 (कुल ₹10,000) किसी साझा लक्ष्य के लिए SIP में डालें, तो अनुमानित 12% सालाना पर 10 साल में यह लगभग <b>{inr(COUPLE_SIP)}</b> बन जाता है (रिटर्न की गारंटी नहीं है)। साथ बैठकर ये योजनाएं बनाएं:</p>
                    <ul>
                        <li>दो-तीन साझा लक्ष्य लिखें, जैसे घर, घूमने की यात्रा या बच्चे की पढ़ाई, और <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में देखें कि हर लक्ष्य के लिए महीने में कितना चाहिए।</li>
                        <li>घर लेने का सोच रहे हैं? साइट देखने से पहले <a href="/hi/home-loan-emi-calculator">होम लोन EMI कैलकुलेटर</a> में देखें कि दोनों आराम से कितनी EMI भर सकते हैं।</li>
                        <li>कुछ महीनों के ख़र्च जितना साझा इमरजेंसी फ़ंड बनाएं; <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> से शुरुआत आसान है।</li>
                        <li>दोनों अपनी-अपनी सैलरी के लिए पुरानी और नई टैक्स व्यवस्था की तुलना <a href="/hi/old-vs-new-tax-regime-calculator">टैक्स रिजीम कैलकुलेटर</a> में करें।</li>
                    </ul>''',
        'bn': f'''<h2>একসঙ্গে পরিকল্পনায় ভালোবাসা আরও পোক্ত</h2>
                    <p>টাকাপয়সা নিয়ে কথা বলা মোটেই নীরস নয়, বরং একে অপরের প্রতি সবচেয়ে বড় যত্ন। দুজনে মাসে ₹5,000 করে (মোট ₹10,000) কোনো যৌথ লক্ষ্যের জন্য SIP-এ রাখলে, আনুমানিক বছরে 12% রিটার্নে 10 বছরে তা প্রায় <b>{inr(COUPLE_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। একসঙ্গে বসে যা ঠিক করবেন:</p>
                    <ul>
                        <li>দু-তিনটে যৌথ লক্ষ্য লিখে ফেলুন, যেমন বাড়ি, বেড়াতে যাওয়া বা সন্তানের পড়াশোনা, আর <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a> দেখুন প্রতিটার জন্য মাসে কত লাগবে।</li>
                        <li>বাড়ি কেনার কথা ভাবছেন? ফ্ল্যাট দেখতে যাওয়ার আগে <a href="/bn/home-loan-emi-calculator">হোম লোন EMI ক্যালকুলেটরে</a> দেখে নিন দুজনে স্বচ্ছন্দে কত EMI দিতে পারবেন।</li>
                        <li>কয়েক মাসের খরচের সমান একটা যৌথ জরুরি তহবিল গড়ুন; <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> দিয়ে শুরু করা সহজ।</li>
                        <li>দুজনেই নিজের মাইনের জন্য পুরোনো আর নতুন কর ব্যবস্থার তুলনা করুন <a href="/bn/old-vs-new-tax-regime-calculator">ট্যাক্স রেজিম ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f"When is Valentine's Day in {YEAR}?", f"Valentine's Day is on Sunday, 14 February {YEAR}. It falls on 14 February every year."),
               ("Why is Valentine's Day celebrated?", "The day is named after Saint Valentine, and over the centuries it became a day for expressing love. Today people around the world, including in India, use it to show affection to a partner, and many also celebrate friends and family."),
               ("How can couples celebrate Valentine's Day without overspending?", 'Cook a meal together, write a handwritten note, revisit the place you first met or plan a shared goal over coffee. A thoughtful message or a personalised card from this page often means more than an expensive gift.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में वैलेंटाइन डे कब है?', f'वैलेंटाइन डे रविवार, 14 फ़रवरी {YEAR} को है। यह हर साल 14 फ़रवरी को ही आता है।'),
               ('वैलेंटाइन डे क्यों मनाया जाता है?', 'यह दिन संत वैलेंटाइन के नाम पर है, और सदियों में यह प्यार जताने का दिन बन गया। आज भारत समेत दुनिया भर में लोग इस दिन अपने पार्टनर से प्यार जताते हैं, और बहुत से लोग दोस्तों और परिवार को भी याद करते हैं।'),
               ('बिना ज़्यादा ख़र्च किए वैलेंटाइन डे कैसे मनाएं?', 'साथ मिलकर खाना बनाएं, हाथ से लिखी चिट्ठी दें, पहली मुलाक़ात वाली जगह फिर जाएं या कॉफ़ी पर बैठकर कोई साझा लक्ष्य तय करें। दिल से लिखा मैसेज या इस पेज से बना नाम वाला कार्ड अक्सर महंगे तोहफ़े से ज़्यादा मायने रखता है।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে ভ্যালেন্টাইনস ডে কবে?', f'ভ্যালেন্টাইনস ডে রবিবার, 14 ফেব্রুয়ারি {YEAR}। প্রতি বছর 14 ফেব্রুয়ারিতেই পড়ে।'),
               ('ভ্যালেন্টাইনস ডে কেন পালন করা হয়?', 'দিনটির নাম সেন্ট ভ্যালেন্টাইনের নামে, আর বহু শতাব্দী ধরে এটি ভালোবাসা জানানোর দিন হয়ে উঠেছে। আজ ভারতসহ সারা বিশ্বে মানুষ এই দিনে প্রিয় মানুষকে ভালোবাসা জানান, অনেকে বন্ধু আর পরিবারকেও মনে করেন।'),
               ('বেশি খরচ না করে ভ্যালেন্টাইনস ডে কীভাবে কাটাবেন?', 'একসঙ্গে রান্না করুন, হাতে লেখা চিঠি দিন, প্রথম দেখা হওয়ার জায়গায় আবার যান, কিংবা কফি নিয়ে বসে একটা যৌথ লক্ষ্য ঠিক করুন। মন থেকে লেখা মেসেজ বা এই পাতা থেকে বানানো নাম লেখা কার্ড অনেক সময় দামি উপহারের চেয়ে বেশি ছুঁয়ে যায়।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- Easter
O['easter'] = dict(
    slug='easter-wishes', motif='flower', iso=f'{YEAR}-03-28',
    palettes=[['#4c1d95', '#7c3aed', '#ffffff', '#fde68a'], ['#065f46', '#059669', '#ffffff', '#fef9c3'], ['#9d174d', '#db2777', '#ffffff', '#fce7f3']],
    name=('Easter', 'ईस्टर', 'ইস্টার'),
    card=('Happy Easter', 'ईस्टर की हार्दिक शुभकामनाएं', 'শুভ ইস্টার'),
    h1=('Easter Wishes', 'ईस्टर की शुभकामनाएं', 'ইস্টারের শুভেচ্ছা'),
    date=(f'Sunday, 28 March {YEAR} (Western churches; Good Friday is on 26 March; Orthodox Easter is on 2 May {YEAR})',
          f'रविवार, 28 मार्च {YEAR} (पश्चिमी चर्च; गुड फ़्राइडे 26 मार्च को; ऑर्थोडॉक्स ईस्टर 2 मई {YEAR} को)',
          f'রবিবার, 28 মার্চ {YEAR} (পশ্চিমি চার্চ; গুড ফ্রাইডে 26 মার্চ; অর্থোডক্স ইস্টার 2 মে {YEAR})'),
    sections={
        'en': [('Short Easter wishes', [
            'He is risen! Wishing you and your family a blessed and joyful Easter Sunday.',
            'May the hope of Easter morning fill your home with peace, light and new beginnings. Happy Easter.',
            'Church bells, spring flowers, painted eggs and a table full of family. Wishing you a happy Easter.',
            'May the joy of Easter stay with you long after the last hot cross bun is gone. Happy Easter!']),
            ('For family', [
            'Mum and Dad, thank you for every Easter morning in our best clothes and every Sunday lunch that followed. Happy Easter to you both.',
            'To my family gathering after the morning service: may this Easter bring us closer and keep us grateful.',
            'Grandma, your Easter cake is still the best part of the season. Wishing you good health and a joyful Easter.']),
            ('For friends', [
            'Happy Easter, friend! May your basket be full of chocolate eggs and your heart full of good news.',
            'After the quiet weeks of Lent and the hush of Good Friday, may Easter bring you laughter and light.',
            'Wherever you celebrate this year, may Easter bring you peace, good company and a fresh start.']),
            ('For children', [
            'Happy Easter, little one! Hope you find every hidden egg and share a few with your cousins.',
            'Bunny ears on, baskets ready, the egg hunt begins! Have the happiest Easter, sweetheart.',
            'May Easter fill your day with games, giggles and something sweet. Happy Easter, champ!']),
            ('For colleagues and customers', [
            'Wishing you and your family a peaceful Easter. May the season bring hope, rest and renewed energy.',
            'Happy Easter to our customers and their families. Thank you for your trust; may this season bring you joy.',
            'Easter greetings to the team. Enjoy the long weekend with the people you love, and come back refreshed.']),
            ('Easter WhatsApp status', [
            'He is risen! Happy Easter.',
            'Hope blooms on Easter morning.',
            'New light, new hope, new beginnings. Happy Easter.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'प्रभु जी उठे हैं! आपको और आपके परिवार को ईस्टर की हार्दिक शुभकामनाएं।',
            'ईस्टर की सुबह की आशा आपके घर को शांति, रोशनी और नई शुरुआत से भर दे। हैप्पी ईस्टर।',
            'चर्च की घंटियां, बसंत के फूल, रंगे हुए अंडे और परिवार से भरी मेज़। आपको ईस्टर मुबारक।',
            'आख़िरी हॉट क्रॉस बन ख़त्म होने के बाद भी ईस्टर की ख़ुशी आपके साथ बनी रहे। हैप्पी ईस्टर!']),
            ('परिवार के लिए', [
            'मम्मी-पापा, हर ईस्टर की सुबह नए कपड़ों में चर्च जाना और फिर साथ बैठकर दोपहर का खाना, उन सब यादों के लिए शुक्रिया। आप दोनों को हैप्पी ईस्टर।',
            'सुबह की प्रार्थना के बाद इकट्ठा होने वाले मेरे परिवार को ईस्टर की शुभकामनाएं। यह पर्व हमें और क़रीब लाए और आभारी बनाए रखे।',
            'नानी, आपका ईस्टर केक आज भी इस मौसम की सबसे प्यारी चीज़ है। आपकी अच्छी सेहत और ख़ुशियों की कामना करते हैं।']),
            ('दोस्तों के लिए', [
            'हैप्पी ईस्टर, दोस्त! तेरी टोकरी चॉकलेट अंडों से और दिल अच्छी ख़बरों से भरा रहे।',
            'लेंट के शांत हफ़्तों और गुड फ़्राइडे की ख़ामोशी के बाद, ईस्टर तेरे जीवन में हंसी और उजाला लाए।',
            'इस साल जहां भी ईस्टर मनाओ, वहां शांति, अच्छी संगत और एक नई शुरुआत मिले।']),
            ('बच्चों के लिए', [
            'हैप्पी ईस्टर, नन्हे दोस्त! हर छुपा हुआ अंडा ढूंढ लेना और कुछ अपने भाई-बहनों के साथ बांट लेना।',
            'खरगोश वाले कान लगाओ, टोकरी तैयार करो, अंडों की खोज शुरू! सबसे प्यारा ईस्टर मनाओ।',
            'ईस्टर का दिन खेल, खिलखिलाहट और कुछ मीठे से भरा रहे। हैप्पी ईस्टर, चैंपियन!']),
            ('साथियों और ग्राहकों के लिए', [
            'आपको और आपके परिवार को ईस्टर की शुभकामनाएं। यह मौसम आशा, आराम और नई ऊर्जा लेकर आए।',
            'हमारे सभी ग्राहकों और उनके परिवारों को हैप्पी ईस्टर। भरोसे के लिए धन्यवाद, यह पर्व आपके लिए ख़ुशियां लाए।',
            'पूरी टीम को ईस्टर की शुभकामनाएं। लंबे वीकेंड का आनंद अपनों के साथ लें और तरोताज़ा होकर लौटें।']),
            ('व्हाट्सऐप स्टेटस', [
            'प्रभु जी उठे हैं! हैप्पी ईस्टर।',
            'ईस्टर की सुबह, आशा की नई कली।',
            'नई रोशनी, नई उम्मीद, नई शुरुआत। हैप्पी ईस्टर।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'প্রভু পুনরুত্থিত হয়েছেন! আপনাকে ও আপনার পরিবারকে ইস্টারের আন্তরিক শুভেচ্ছা।',
            'ইস্টারের ভোরের আশা আপনার ঘর ভরে দিক শান্তি, আলো আর নতুন শুরুতে। শুভ ইস্টার।',
            'গির্জার ঘণ্টা, বসন্তের ফুল, রং-করা ডিম আর পরিবারে ভরা খাবার টেবিল। হ্যাপি ইস্টার।',
            'শেষ হট ক্রস বানটা ফুরিয়ে গেলেও ইস্টারের আনন্দ থেকে যাক অনেকদিন। শুভ ইস্টার!']),
            ('পরিবারের জন্য', [
            'মা, বাবা: প্রতি ইস্টারের সকালে নতুন জামায় গির্জায় যাওয়া আর তারপর একসঙ্গে দুপুরের খাওয়া — সেই সব স্মৃতির জন্য ধন্যবাদ। তোমাদের শুভ ইস্টার।',
            'সকালের প্রার্থনার পর একসঙ্গে জড়ো হওয়া আমার পরিবারকে ইস্টারের শুভেচ্ছা। এই উৎসব আমাদের আরও কাছে আনুক, কৃতজ্ঞ রাখুক।',
            'দিদিমা, তোমার ইস্টার কেকই এই মরসুমের সেরা জিনিস। তোমার সুস্বাস্থ্য আর আনন্দ কামনা করি।']),
            ('বন্ধুদের জন্য', [
            'হ্যাপি ইস্টার, বন্ধু! তোর ঝুড়ি ভরে উঠুক চকোলেট ডিমে আর মন ভরে উঠুক ভালো খবরে।',
            'লেন্টের শান্ত সপ্তাহগুলো আর গুড ফ্রাইডের নীরবতার পর, ইস্টার তোর জীবনে হাসি আর আলো আনুক।',
            'এ বছর যেখানেই ইস্টার পালন করিস, সেখানে পাস শান্তি, ভালো সঙ্গ আর নতুন শুরু।']),
            ('ছোটদের জন্য', [
            'হ্যাপি ইস্টার, ছোট্ট সোনা! লুকোনো সব ডিম খুঁজে বের করো আর কয়েকটা ভাইবোনদের সঙ্গে ভাগ করে নিও।',
            'খরগোশের কান পরে নাও, ঝুড়ি তৈরি, ডিম খোঁজা শুরু! সবচেয়ে মজার ইস্টার কাটুক।',
            'ইস্টারের দিনটা ভরে উঠুক খেলা, খিলখিল হাসি আর মিষ্টিতে। শুভ ইস্টার, চ্যাম্পিয়ন!']),
            ('সহকর্মী ও গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে ইস্টারের শুভেচ্ছা। এই মরসুম আনুক আশা, বিশ্রাম আর নতুন উদ্যম।',
            'আমাদের সব গ্রাহক ও তাঁদের পরিবারকে শুভ ইস্টার। ভরসার জন্য ধন্যবাদ, এই উৎসব আপনার জীবনে আনন্দ আনুক।',
            'পুরো টিমকে ইস্টারের শুভেচ্ছা। লম্বা উইকএন্ডটা প্রিয়জনদের সঙ্গে উপভোগ করুন, তরতাজা হয়ে ফিরুন।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'প্রভু পুনরুত্থিত! শুভ ইস্টার।',
            'ইস্টারের ভোরে ফোটে আশার কুঁড়ি।',
            'নতুন আলো, নতুন আশা, নতুন শুরু। শুভ ইস্টার।'])],
    },
    money={
        'en': f'''<h2>Easter week is also financial year-end week</h2>
                    <p>In {YEAR}, Easter falls just days before 31 March, the last day of FY {PREV_FY}. It is a good moment for a fresh start with money too. Starting with just ₹2,000 a month in a SIP from April, you could build about <b>{inr(EASTER_SIP)}</b> in 10 years at an assumed 12% a year (returns are not guaranteed). Before the year closes:</p>
                    <ul>
                        <li>If you use the old tax regime, check whether your 80C-type tax-saving investments for FY {PREV_FY} are complete in the <a href="/80c-tax-saving-calculator">80C calculator</a>.</li>
                        <li>Not sure which regime suits you for next year? Compare both in the <a href="old-vs-new-tax-regime-calculator">old vs new tax regime calculator</a>.</li>
                        <li>Begin the new year with a small monthly SIP; try your own numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>ईस्टर का हफ़्ता, वित्त वर्ष का आख़िरी हफ़्ता</h2>
                    <p>{YEAR} में ईस्टर 31 मार्च से कुछ ही दिन पहले है, जो FY {PREV_FY} का आख़िरी दिन है। पैसों के मामले में भी नई शुरुआत का यह अच्छा मौक़ा है। अप्रैल से सिर्फ़ ₹2,000 महीने की SIP से अनुमानित 12% सालाना पर 10 साल में लगभग <b>{inr(EASTER_SIP)}</b> बन सकते हैं (रिटर्न की गारंटी नहीं है)। साल ख़त्म होने से पहले:</p>
                    <ul>
                        <li>अगर आप पुरानी टैक्स व्यवस्था चुनते हैं, तो <a href="/hi/80c-tax-saving-calculator">80C कैलकुलेटर</a> में देखें कि FY {PREV_FY} के लिए 80C वाला टैक्स-सेविंग निवेश पूरा हुआ या नहीं।</li>
                        <li>अगले साल के लिए कौन-सी व्यवस्था सही है, यह <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई टैक्स व्यवस्था कैलकुलेटर</a> में तुलना करके देखें।</li>
                        <li>नए साल की शुरुआत छोटी मासिक SIP से करें; अपने आंकड़े <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                    </ul>''',
        'bn': f'''<h2>ইস্টারের সপ্তাহই অর্থবর্ষের শেষ সপ্তাহ</h2>
                    <p>{YEAR} সালে ইস্টার পড়ছে 31 মার্চের কয়েকদিন আগে, যেটা FY {PREV_FY}-এর শেষ দিন। টাকাপয়সার ক্ষেত্রেও নতুন শুরুর এটা ভালো সময়। এপ্রিল থেকে মাসে মাত্র ₹2,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে 10 বছরে প্রায় <b>{inr(EASTER_SIP)}</b> হতে পারে (রিটার্নের নিশ্চয়তা নেই)। বছর শেষ হওয়ার আগে:</p>
                    <ul>
                        <li>পুরোনো কর ব্যবস্থায় থাকলে দেখে নিন FY {PREV_FY}-এর 80C ধরনের কর-সাশ্রয়ী বিনিয়োগ পুরো হয়েছে কি না, <a href="/80c-tax-saving-calculator">80C ক্যালকুলেটরে</a> (ইংরেজিতে)।</li>
                        <li>সামনের বছরে কোন ব্যবস্থা ভালো, তুলনা করুন <a href="/bn/old-vs-new-tax-regime-calculator">পুরোনো বনাম নতুন কর ব্যবস্থা ক্যালকুলেটরে</a>।</li>
                        <li>নতুন বছর শুরু করুন ছোট একটা মাসিক SIP দিয়ে; নিজের হিসেব দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Easter in {YEAR}?', f'Easter Sunday is on 28 March {YEAR} for Western churches, including most churches in India. Good Friday is on 26 March {YEAR}. Orthodox churches celebrate Easter on 2 May {YEAR}.'),
               ('Why is Easter celebrated?', 'Christians celebrate Easter as the day Jesus Christ rose from the dead. It comes at the end of Lent, the season of prayer and fasting, and Holy Week, which includes Good Friday.'),
               ('How is Easter celebrated in India?', 'Many Christian families attend church services, some at midnight or at sunrise, and then share a festive meal with family and friends. Eggs, a symbol of new life, are painted or given as chocolate treats, and children often enjoy egg hunts.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में ईस्टर कब है?', f'पश्चिमी चर्चों के लिए, जिनमें भारत के ज़्यादातर चर्च शामिल हैं, ईस्टर संडे 28 मार्च {YEAR} को है। गुड फ़्राइडे 26 मार्च {YEAR} को है। ऑर्थोडॉक्स चर्च 2 मई {YEAR} को ईस्टर मनाते हैं।'),
               ('ईस्टर क्यों मनाया जाता है?', 'ईसाई समुदाय ईस्टर को उस दिन के रूप में मनाता है जब प्रभु यीशु मसीह मृतकों में से जी उठे। यह लेंट, यानी प्रार्थना और उपवास के मौसम, और पवित्र सप्ताह के बाद आता है, जिसमें गुड फ़्राइडे भी शामिल है।'),
               ('भारत में ईस्टर कैसे मनाया जाता है?', 'बहुत से ईसाई परिवार चर्च की प्रार्थना सभा में जाते हैं, कुछ आधी रात या सूर्योदय के समय, और फिर परिवार व दोस्तों के साथ त्योहार का खाना खाते हैं। नए जीवन के प्रतीक अंडों को रंगा जाता है या चॉकलेट के रूप में दिया जाता है, और बच्चे अंडे ढूंढने का खेल खेलते हैं।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে ইস্টার কবে?', f'পশ্চিমি চার্চগুলির জন্য, যার মধ্যে ভারতের বেশিরভাগ চার্চ আছে, ইস্টার সানডে 28 মার্চ {YEAR}। গুড ফ্রাইডে 26 মার্চ {YEAR}। অর্থোডক্স চার্চ ইস্টার পালন করে 2 মে {YEAR}।'),
               ('ইস্টার কেন পালন করা হয়?', 'খ্রিস্টানরা ইস্টার পালন করেন সেই দিন হিসেবে, যেদিন যিশুখ্রিস্ট মৃত্যু থেকে পুনরুত্থিত হয়েছিলেন। এটি আসে লেন্ট, অর্থাৎ প্রার্থনা ও উপবাসের সময়, আর গুড ফ্রাইডে-সহ পবিত্র সপ্তাহের পরে।'),
               ('ভারতে ইস্টার কীভাবে পালিত হয়?', 'অনেক খ্রিস্টান পরিবার গির্জার প্রার্থনায় যান, কেউ মাঝরাতে, কেউ ভোরে, তারপর পরিবার-বন্ধুদের সঙ্গে উৎসবের খাওয়াদাওয়া হয়। নতুন জীবনের প্রতীক ডিম রং করা হয় বা চকোলেট হিসেবে দেওয়া হয়, আর ছোটরা ডিম খোঁজার খেলায় মাতে।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- New Financial Year
O['new-financial-year'] = dict(
    slug='new-financial-year-wishes', motif='confetti', iso=f'{YEAR}-04-01',
    palettes=[['#0f172a', '#1e3a8a', '#ffffff', '#fbbf24'], ['#064e3b', '#047857', '#ffffff', '#a7f3d0'], ['#312e81', '#6d28d9', '#ffffff', '#fde68a']],
    name=('New Financial Year', 'नया वित्त वर्ष', 'নতুন অর্থবর্ষ'),
    card=('Happy New Financial Year', 'नए वित्त वर्ष की शुभकामनाएं', 'শুভ নতুন অর্থবর্ষ'),
    h1=('New Financial Year Wishes', 'नए वित्त वर्ष की हार्दिक शुभकामनाएं', 'নতুন অর্থবর্ষের শুভেচ্ছা'),
    date=(f'Thursday, 1 April {YEAR}: start of FY {FY} in India (runs to 31 March {YEAR + 1})',
          f'गुरुवार, 1 अप्रैल {YEAR}: भारत में FY {FY} की शुरुआत (31 मार्च {YEAR + 1} तक)',
          f'বৃহস্পতিবার, 1 এপ্রিল {YEAR}: ভারতে FY {FY}-এর শুরু (চলবে 31 মার্চ {YEAR + 1} পর্যন্ত)'),
    sections={
        'en': [('Short new financial year wishes', [
            f'Happy New Financial Year! May FY {FY} bring clean books, steady growth and fewer last-minute rushes.',
            'New ledger, new targets, same old determination. Wishing you a profitable new financial year.',
            '1 April is here: fresh budgets, fresh goals and a fresh chance to do better. Happy New Financial Year!',
            'May your cash flow stay healthy, your invoices get paid on time and your savings keep growing. Happy FY start!']),
            ('For business owners and partners', [
            'To every shopkeeper opening a new khata today: may your counter stay busy and your accounts balance with a smile.',
            f'Wishing my business partner a strong start to FY {FY}. Last year taught us a lot; this year let us put it to work.',
            'May the new financial year bring your business loyal customers, reliable suppliers and the courage to grow.']),
            ('For customers and clients', [
            f'Thank you for being with us through the last financial year. We look forward to serving you even better in FY {FY}.',
            'Warm wishes for the new financial year to you and your team. Here is to another year of trust and good work together.',
            'As the books close on one year and open on another, we are grateful for your support. Happy New Financial Year!']),
            ('For employees and the team', [
            'To our team: thank you for every late evening at year-end closing. May the new financial year bring you growth, recognition and a little rest.',
            f'New targets are on the board, but so is our faith in this team. Let us make FY {FY} our best year yet.',
            'Happy New Financial Year to the accounts team, who survived March and are still smiling. You are the real heroes of 1 April.']),
            ('For friends and family', [
            'New financial year, new resolution: save first, spend later. Wishing you a richer, calmer year ahead.',
            'Papa, your old habit of writing every expense in a notebook finally makes sense. Happy New Financial Year to my first money teacher.',
            'To my friend who just filed their first investment declaration at work: welcome to adulting! Wishing you a great financial year.']),
            ('New financial year WhatsApp status', [
            'New FY, new goals. Let us begin.',
            'Fresh books, fresh start. Happy New Financial Year.',
            f'Save first, spend later. Hello, FY {FY}!'])],
        'hi': [('छोटी शुभकामनाएं', [
            f'नए वित्त वर्ष की शुभकामनाएं! FY {FY} में साफ़-सुथरे खाते, लगातार बढ़त और आख़िरी वक़्त की कम भागदौड़ हो।',
            'नया बही-खाता, नए लक्ष्य, वही पुराना जोश। आपको मुनाफ़े भरा नया वित्त वर्ष मुबारक।',
            '1 अप्रैल आ गया: नया बजट, नए इरादे और बेहतर करने का एक और मौक़ा। नए वित्त वर्ष की शुभकामनाएं!',
            'आपका कैश फ़्लो मज़बूत रहे, बिलों का भुगतान समय पर हो और बचत बढ़ती रहे। नया वित्त वर्ष शुभ हो।']),
            ('कारोबारियों और पार्टनर्स के लिए', [
            'आज नया खाता खोलने वाले हर दुकानदार को शुभकामनाएं: काउंटर पर रौनक रहे और हिसाब मुस्कान के साथ बराबर हो।',
            f'मेरे बिज़नेस पार्टनर को FY {FY} की मज़बूत शुरुआत की शुभकामनाएं। पिछले साल ने बहुत कुछ सिखाया, इस साल उसे काम में लाएं।',
            'नया वित्त वर्ष आपके कारोबार में वफ़ादार ग्राहक, भरोसेमंद सप्लायर और आगे बढ़ने की हिम्मत लाए।']),
            ('ग्राहकों और क्लाइंट्स के लिए', [
            f'पिछले वित्त वर्ष में हमारे साथ बने रहने के लिए धन्यवाद। FY {FY} में हम आपकी और बेहतर सेवा के लिए तैयार हैं।',
            'आपको और आपकी टीम को नए वित्त वर्ष की शुभकामनाएं। भरोसे और अच्छे काम का एक और साल साथ मिलकर बिताएं।',
            'एक साल के खाते बंद हुए, दूसरे के खुले, और हम आपके साथ के लिए दिल से आभारी हैं। नया वित्त वर्ष मुबारक!']),
            ('कर्मचारियों और टीम के लिए', [
            'हमारी टीम को: साल के आख़िर की क्लोज़िंग में हर देर शाम के लिए शुक्रिया। नया वित्त वर्ष आपके लिए तरक़्क़ी, पहचान और थोड़ा आराम लाए।',
            f'बोर्ड पर नए टारगेट हैं, पर इस टीम पर भरोसा भी उतना ही पक्का है। FY {FY} को अब तक का सबसे अच्छा साल बनाएं।',
            'मार्च पार करके भी मुस्कुराने वाली अकाउंट्स टीम को नए वित्त वर्ष की शुभकामनाएं। 1 अप्रैल के असली हीरो आप हैं।']),
            ('दोस्तों और परिवार के लिए', [
            'नया वित्त वर्ष, नया संकल्प: पहले बचत, फिर ख़र्च। आने वाला साल ज़्यादा समृद्ध और सुकून भरा हो।',
            'पापा, हर ख़र्च डायरी में लिखने की आपकी पुरानी आदत अब जाकर समझ आई। मेरे पहले मनी टीचर को नए वित्त वर्ष की शुभकामनाएं।',
            'दफ़्तर में पहली बार इन्वेस्टमेंट डिक्लेरेशन भरने वाले मेरे दोस्त, बड़ों की दुनिया में स्वागत है! तेरा वित्त वर्ष शानदार रहे।']),
            ('व्हाट्सऐप स्टेटस', [
            'नया वित्त वर्ष, नए लक्ष्य। चलो शुरू करें।',
            'नए खाते, नई शुरुआत। नया वित्त वर्ष मुबारक।',
            f'पहले बचत, फिर ख़र्च। स्वागत है FY {FY}!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            f'নতুন অর্থবর্ষের শুভেচ্ছা! FY {FY}-এ হিসেব থাকুক পরিষ্কার, উন্নতি থাকুক স্থির, আর শেষ মুহূর্তের দৌড় থাকুক কম।',
            'নতুন খাতা, নতুন লক্ষ্য, পুরোনো সেই জেদ। আপনার নতুন অর্থবর্ষ লাভে ভরে উঠুক।',
            '1 এপ্রিল এসে গেল: নতুন বাজেট, নতুন ইচ্ছে আর আরও ভালো করার নতুন সুযোগ। শুভ নতুন অর্থবর্ষ!',
            'ক্যাশ ফ্লো থাকুক সুস্থ, বিল মিটুক সময়ে, সঞ্চয় বাড়ুক রোজ। নতুন অর্থবর্ষের শুভেচ্ছা।']),
            ('ব্যবসায়ী ও পার্টনারদের জন্য', [
            'আজ যাঁরা নতুন খাতা খুলছেন, সেই সব দোকানদারকে শুভেচ্ছা: কাউন্টারে ভিড় থাকুক আর হিসেব মিলুক হাসিমুখে।',
            f'আমার বিজনেস পার্টনারকে FY {FY}-এর জোরালো শুরুর শুভেচ্ছা। গত বছর অনেক শিখিয়েছে, এ বছর সেটা কাজে লাগাই।',
            'নতুন অর্থবর্ষ আপনার ব্যবসায় আনুক বিশ্বস্ত ক্রেতা, নির্ভরযোগ্য সাপ্লায়ার আর এগিয়ে যাওয়ার সাহস।']),
            ('গ্রাহক ও ক্লায়েন্টদের জন্য', [
            f'গত অর্থবর্ষে আমাদের পাশে থাকার জন্য ধন্যবাদ। FY {FY}-এ আরও ভালো পরিষেবা দেওয়ার অপেক্ষায় আছি।',
            'আপনাকে ও আপনার টিমকে নতুন অর্থবর্ষের শুভেচ্ছা। ভরসা আর ভালো কাজের আরও একটা বছর একসঙ্গে কাটুক।',
            'একটা বছরের খাতা বন্ধ হল, আরেকটার খুলল, আর আপনার সমর্থনের জন্য আমরা কৃতজ্ঞ। শুভ নতুন অর্থবর্ষ!']),
            ('কর্মী ও টিমের জন্য', [
            'আমাদের টিমকে: বছর শেষের ক্লোজিংয়ে প্রতিটা দেরি করা সন্ধের জন্য ধন্যবাদ। নতুন অর্থবর্ষ আনুক উন্নতি, স্বীকৃতি আর একটু বিশ্রাম।',
            f'বোর্ডে নতুন টার্গেট, কিন্তু এই টিমের ওপর ভরসাও ততটাই পাকা। চলো, FY {FY}-কে এখনও পর্যন্ত সেরা বছর বানাই।',
            'মার্চ পার করেও যাঁরা হাসছেন, সেই অ্যাকাউন্টস টিমকে নতুন অর্থবর্ষের শুভেচ্ছা। 1 এপ্রিলের আসল নায়ক আপনারাই।']),
            ('বন্ধু ও পরিবারের জন্য', [
            'নতুন অর্থবর্ষ, নতুন প্রতিজ্ঞা: আগে সঞ্চয়, পরে খরচ। সামনের বছরটা হোক আরও সচ্ছল আর নিশ্চিন্ত।',
            'বাবা, প্রতিটা খরচ খাতায় লিখে রাখার তোমার পুরোনো অভ্যেসটা এতদিনে বুঝলাম। আমার প্রথম টাকার শিক্ষককে নতুন অর্থবর্ষের শুভেচ্ছা।',
            'অফিসে প্রথমবার ইনভেস্টমেন্ট ডিক্লারেশন জমা দেওয়া বন্ধু, বড়দের দুনিয়ায় স্বাগত! তোর অর্থবর্ষ দারুণ কাটুক।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'নতুন অর্থবর্ষ, নতুন লক্ষ্য। শুরু করা যাক।',
            'নতুন খাতা, নতুন শুরু। শুভ নতুন অর্থবর্ষ।',
            f'আগে সঞ্চয়, পরে খরচ। স্বাগত FY {FY}!'])],
    },
    money={
        'en': f'''<h2>Your FY {FY} money checklist</h2>
                    <p>April is the easiest month to set up a calm financial year. A ₹5,000 monthly SIP kept flat for 15 years grows to about <b>{inr(FY_FLAT)}</b>, but raising it by 10% every April takes it to about <b>{inr(FY_STEP)}</b>, both at an assumed 12% a year (returns are not guaranteed). Three things to do this month:</p>
                    <ul>
                        <li>Choose your tax regime and tell your employer, so the right TDS is cut from the first salary. Compare both in the <a href="old-vs-new-tax-regime-calculator">old vs new tax regime calculator</a>.</li>
                        <li>If you stay with the old regime, spread 80C-type investments such as PPF or ELSS across the year from April instead of rushing in March. Plan it in the <a href="/80c-tax-saving-calculator">80C calculator</a>.</li>
                        <li>Step up your SIP with this year's increment. See the difference in the <a href="step-up-sip-calculator">step-up SIP calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>FY {FY} की मनी चेकलिस्ट</h2>
                    <p>शांत और व्यवस्थित वित्त वर्ष की तैयारी के लिए अप्रैल सबसे आसान महीना है। ₹5,000 महीने की SIP अगर 15 साल तक उतनी ही रहे तो लगभग <b>{inr(FY_FLAT)}</b> बनती है, पर हर अप्रैल 10% बढ़ाने पर लगभग <b>{inr(FY_STEP)}</b> तक पहुंचती है, दोनों अनुमानित 12% सालाना पर (रिटर्न की गारंटी नहीं है)। इस महीने ये तीन काम करें:</p>
                    <ul>
                        <li>अपनी टैक्स व्यवस्था चुनकर एम्प्लॉयर को बताएं, ताकि पहली सैलरी से ही सही TDS कटे। दोनों की तुलना <a href="/hi/old-vs-new-tax-regime-calculator">पुरानी बनाम नई टैक्स व्यवस्था कैलकुलेटर</a> में करें।</li>
                        <li>पुरानी व्यवस्था में रहें तो PPF या ELSS जैसे 80C वाले निवेश मार्च की भागदौड़ के बजाय अप्रैल से पूरे साल में बांटें। योजना <a href="/hi/80c-tax-saving-calculator">80C कैलकुलेटर</a> में बनाएं।</li>
                        <li>इस साल के इंक्रीमेंट के साथ SIP भी बढ़ाएं। फ़र्क़ <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> में देखें।</li>
                    </ul>''',
        'bn': f'''<h2>FY {FY}-এর টাকার চেকলিস্ট</h2>
                    <p>নিশ্চিন্ত একটা অর্থবর্ষ গোছানোর সবচেয়ে সহজ মাস এপ্রিল। মাসে ₹5,000-এর SIP 15 বছর একই রাখলে প্রায় <b>{inr(FY_FLAT)}</b> হয়, কিন্তু প্রতি এপ্রিলে 10% বাড়ালে পৌঁছয় প্রায় <b>{inr(FY_STEP)}</b>-তে, দুটোই আনুমানিক বছরে 12% রিটার্নে (রিটার্নের নিশ্চয়তা নেই)। এই মাসে তিনটে কাজ:</p>
                    <ul>
                        <li>কর ব্যবস্থা বেছে নিয়োগকর্তাকে জানিয়ে দিন, যাতে প্রথম মাইনে থেকেই সঠিক TDS কাটে। দুটোর তুলনা করুন <a href="/bn/old-vs-new-tax-regime-calculator">পুরোনো বনাম নতুন কর ব্যবস্থা ক্যালকুলেটরে</a>।</li>
                        <li>পুরোনো ব্যবস্থায় থাকলে PPF বা ELSS-এর মতো 80C ধরনের বিনিয়োগ মার্চের তাড়াহুড়োর বদলে এপ্রিল থেকেই সারা বছরে ভাগ করে নিন। পরিকল্পনা করুন <a href="/80c-tax-saving-calculator">80C ক্যালকুলেটরে</a> (ইংরেজিতে)।</li>
                        <li>এ বছরের ইনক্রিমেন্টের সঙ্গে SIP-ও বাড়ান। তফাত দেখুন <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When does the new financial year {FY} start?', f'FY {FY} starts on Thursday, 1 April {YEAR} and ends on 31 March {YEAR + 1}. In India the financial year used for income tax, government budgets and most company accounts runs from 1 April to 31 March.'),
               ('Why do people send new financial year wishes?', 'For many businesses, 1 April is when new account books open, targets reset and old dues are settled. Owners greet customers, suppliers and staff to thank them for the past year and wish them well for the new one. Many traders also open new books on their own festival, such as Diwali or Poila Baisakh.'),
               ('What should salaried people do at the start of the financial year?', 'Decide which tax regime you want and tell your employer, since the new regime applies by default if you make no choice. If you use the old regime, plan tax-saving investments from April. It is also a good time to raise your SIPs and review insurance.'),
               CARD_FAQ['en']],
        'hi': [(f'नया वित्त वर्ष {FY} कब शुरू होता है?', f'FY {FY} गुरुवार, 1 अप्रैल {YEAR} से शुरू होकर 31 मार्च {YEAR + 1} को ख़त्म होगा। भारत में इनकम टैक्स, सरकारी बजट और ज़्यादातर कंपनियों के खाते 1 अप्रैल से 31 मार्च के वित्त वर्ष पर चलते हैं।'),
               ('लोग नए वित्त वर्ष की शुभकामनाएं क्यों भेजते हैं?', 'बहुत से कारोबारों के लिए 1 अप्रैल को नए खाते खुलते हैं, टारगेट नए होते हैं और पुराने हिसाब निपटते हैं। मालिक ग्राहकों, सप्लायरों और कर्मचारियों को बीते साल के लिए धन्यवाद और नए साल की शुभकामनाएं देते हैं। कई व्यापारी अपने त्योहार, जैसे दिवाली, पर भी नए बही-खाते खोलते हैं।'),
               ('वित्त वर्ष की शुरुआत में नौकरीपेशा लोग क्या करें?', 'तय करें कि कौन-सी टैक्स व्यवस्था चाहिए और एम्प्लॉयर को बताएं, क्योंकि कोई विकल्प न चुनने पर नई व्यवस्था अपने-आप लागू होती है। पुरानी व्यवस्था चुनें तो टैक्स-सेविंग निवेश अप्रैल से ही प्लान करें। SIP बढ़ाने और बीमा की समीक्षा का भी यह अच्छा समय है।'),
               CARD_FAQ['hi']],
        'bn': [(f'নতুন অর্থবর্ষ {FY} কবে শুরু?', f'FY {FY} শুরু বৃহস্পতিবার, 1 এপ্রিল {YEAR}, শেষ 31 মার্চ {YEAR + 1}। ভারতে আয়কর, সরকারি বাজেট আর বেশিরভাগ কোম্পানির হিসেব 1 এপ্রিল থেকে 31 মার্চের অর্থবর্ষ মেনে চলে।'),
               ('মানুষ নতুন অর্থবর্ষের শুভেচ্ছা পাঠান কেন?', 'অনেক ব্যবসার জন্য 1 এপ্রিল মানে নতুন খাতা, নতুন টার্গেট আর পুরোনো হিসেব মেটানো। মালিকরা গ্রাহক, সাপ্লায়ার আর কর্মীদের গত বছরের জন্য ধন্যবাদ আর নতুন বছরের শুভেচ্ছা জানান। বাংলায় অনেক ব্যবসায়ী পয়লা বৈশাখে হালখাতাও করেন।'),
               ('অর্থবর্ষের শুরুতে চাকরিজীবীরা কী করবেন?', 'কোন কর ব্যবস্থা চান ঠিক করে নিয়োগকর্তাকে জানান, কারণ কিছু না বাছলে নতুন ব্যবস্থাই নিজে থেকে প্রযোজ্য হয়। পুরোনো ব্যবস্থায় থাকলে কর-সাশ্রয়ী বিনিয়োগ এপ্রিল থেকেই পরিকল্পনা করুন। SIP বাড়ানো আর বিমা খতিয়ে দেখারও এটা ভালো সময়।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- Bohag Bihu
O['bohag-bihu'] = dict(
    slug='bohag-bihu-wishes', motif='flower', iso=f'{YEAR}-04-14',
    palettes=[['#7f1d1d', '#b91c1c', '#ffffff', '#fef3c7'], ['#14532d', '#166534', '#ffffff', '#fecaca'], ['#713f12', '#a16207', '#ffffff', '#fee2e2']],
    name=('Bohag Bihu', 'बोहाग बिहू', 'বহাগ বিহু'),
    card=('Happy Bohag Bihu', 'बोहाग बिहू की हार्दिक शुभकामनाएं', 'শুভ বহাগ বিহু'),
    h1=('Bohag Bihu Wishes', 'बोहाग बिहू की शुभकामनाएं', 'বহাগ বিহুর শুভেচ্ছা'),
    date=(f'Begins Wednesday, 14 April {YEAR}; many calendars mark Thursday, 15 April as the Assamese New Year (Manuh Bihu). Holiday lists differ between 14 and 15 April, so check the Assam government list. Celebrations go on for about a week.',
          f'शुरुआत बुधवार, 14 अप्रैल {YEAR} से; कई कैलेंडर गुरुवार, 15 अप्रैल को असमिया नया साल (मानुह बिहू) बताते हैं। छुट्टियों की सूचियों में 14 और 15 अप्रैल का फ़र्क़ है, इसलिए असम सरकार की सूची देख लें। उत्सव लगभग एक हफ़्ता चलता है।',
          f'শুরু বুধবার, 14 এপ্রিল {YEAR}; অনেক ক্যালেন্ডারে বৃহস্পতিবার, 15 এপ্রিল অসমিয়া নববর্ষ (মানুহ বিহু)। ছুটির তালিকায় 14 আর 15 এপ্রিলের তফাত আছে, তাই আসাম সরকারের তালিকা দেখে নিন। উৎসব চলে প্রায় এক সপ্তাহ।'),
    sections={
        'en': [('Short Bohag Bihu wishes', [
            'Bohag Bihur Xubhessa! May the new Assamese year bring you green fields, full granaries and endless dhol beats.',
            'Fresh pitha, a new gamosa and the first koel song of spring. Happy Rongali Bihu!',
            'May this Bohag fill your home with music, laru and the laughter of the whole village. Happy Bohag Bihu.',
            'As the dhol, pepa and gogona call out, may every new beginning this year be a joyful one. Happy Rongali Bihu!']),
            ('For family', [
            'Aai, the smell of your til pitha on the pan is how I know Bihu has arrived. Wishing you a healthy, happy new year.',
            'Deuta, the new gamosa you give me every Bohag carries all your blessings. Happy Bihu to the best father.',
            "To our whole family gathering for Manuh Bihu: may we seek the elders' blessings, share pitha and stay this close all year."]),
            ('For friends', [
            'Bihu dance practice, husori evenings and pitha raids at every friend\'s house. Ready for Bohag, bondhu?',
            'To my friend dancing at the Bihutoli tonight: may your steps be light and your year even lighter. Happy Rongali Bihu!',
            'Far from Assam this Bohag? Wear your gamosa proudly, play some Bihu geet and call home. Bohag Bihur Xubhessa!']),
            ('For colleagues and customers', [
            'Wishing you and your family a joyful Rongali Bihu. May the new year bring good health, steady growth and success.',
            'Happy Bohag Bihu to our customers in Assam and everywhere. Thank you for your trust; may your new year be prosperous.',
            'Happy Bihu to the team! May the energy of the Bihu dance carry into every project this year.']),
            ('For elders and the village', [
            'Goru Bihu greetings! May the cattle bathed in the river today stay healthy and strong all year.',
            'To the elders who bless us with a gamosa this Bohag: your wisdom is our real wealth. Happy Bihu.',
            'May the husori singers bring blessings to every courtyard and the new seeds find good rain. Happy Rongali Bihu.']),
            ('Bohag Bihu WhatsApp status', [
            'Bohag Bihur Xubhessa! Dhol, pepa, pitha.',
            'New gamosa, new year, same love for Assam.',
            'Happy Rongali Bihu. Let the dhol begin!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'बोहाग बिहू की हार्दिक शुभकामनाएं! असमिया नया साल हरे खेत, भरे भंडार और ढोल की थाप लेकर आए।',
            'ताज़ा पीठा, नया गमोसा और बसंत की पहली कोयल की कूक। रंगाली बिहू मुबारक!',
            'यह बोहाग आपके घर को संगीत, लारू और पूरे गांव की हंसी से भर दे। बोहाग बिहू की शुभकामनाएं।',
            'ढोल, पेपा और गगना की आवाज़ के साथ इस साल की हर नई शुरुआत ख़ुशियों भरी हो। हैप्पी रंगाली बिहू!']),
            ('परिवार के लिए', [
            'आई, तवे पर तिल पीठा की ख़ुशबू से ही पता चल जाता है कि बिहू आ गया। आपको स्वस्थ और ख़ुशहाल नए साल की शुभकामनाएं।',
            'देउता, हर बोहाग आप जो नया गमोसा देते हैं, उसमें आपका सारा आशीर्वाद होता है। दुनिया के सबसे अच्छे पिता को हैप्पी बिहू।',
            'मानुह बिहू पर इकट्ठा पूरे परिवार को शुभकामनाएं: बड़ों का आशीर्वाद लें, पीठा बांटें और साल भर यूं ही साथ रहें।']),
            ('दोस्तों के लिए', [
            'बिहू नाच की प्रैक्टिस, हुसोरी वाली शामें और हर दोस्त के घर पीठा पर धावा। बोहाग के लिए तैयार है, दोस्त?',
            'आज रात बिहुतोली में नाचने वाले मेरे दोस्त को शुभकामनाएं: तेरे क़दम हल्के रहें और साल उससे भी हल्का। हैप्पी रंगाली बिहू!',
            'इस बोहाग असम से दूर हो? गर्व से गमोसा पहनो, बिहू गीत बजाओ और घर फ़ोन करो। बोहाग बिहू की शुभकामनाएं!']),
            ('साथियों और ग्राहकों के लिए', [
            'आपको और आपके परिवार को रंगाली बिहू की शुभकामनाएं। नया साल अच्छी सेहत, लगातार तरक़्क़ी और कामयाबी लाए।',
            'असम और देश भर के हमारे ग्राहकों को बोहाग बिहू की शुभकामनाएं। भरोसे के लिए धन्यवाद, आपका नया साल समृद्ध हो।',
            'पूरी टीम को हैप्पी बिहू! बिहू नाच जैसी ऊर्जा इस साल के हर प्रोजेक्ट में दिखे।']),
            ('बड़ों और गांव के लिए', [
            'गोरु बिहू की शुभकामनाएं! आज नदी में नहलाए गए गाय-बैल पूरे साल स्वस्थ और मज़बूत रहें।',
            'इस बोहाग गमोसा देकर आशीर्वाद देने वाले बड़ों को प्रणाम: आपकी सीख ही हमारी असली दौलत है।',
            'हुसोरी गाने वाले हर आंगन में आशीर्वाद लाएं और नए बीजों को अच्छी बारिश मिले। रंगाली बिहू की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'बोहाग बिहू की शुभकामनाएं! ढोल, पेपा, पीठा।',
            'नया गमोसा, नया साल, असम से वही प्यार।',
            'हैप्पी रंगाली बिहू। ढोल बजने दो!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'বহাগ বিহুর আন্তরিক শুভেচ্ছা! অসমিয়া নববর্ষ নিয়ে আসুক সবুজ খেত, ভরা ভাঁড়ার আর ঢোলের বোল।',
            'টাটকা পিঠা, নতুন গামোছা আর বসন্তের প্রথম কোকিলের ডাক। শুভ রঙালি বিহু!',
            'এই বহাগ আপনার ঘর ভরিয়ে দিক গানে, লাড়ুতে আর গোটা গ্রামের হাসিতে। বহাগ বিহুর শুভেচ্ছা।',
            'ঢোল, পেঁপা আর গগনার সুরে এ বছরের প্রতিটা নতুন শুরু হোক আনন্দের। রঙালি বিহুর শুভেচ্ছা!']),
            ('পরিবারের জন্য', [
            'মা, তাওয়ায় তিল পিঠার গন্ধ পেলেই বুঝে যাই বিহু এসে গেছে। তোমাকে সুস্থ, আনন্দের নতুন বছরের শুভেচ্ছা।',
            'বাবা, প্রতি বহাগে তুমি যে নতুন গামোছাটা দাও, তাতে তোমার সব আশীর্বাদ জড়িয়ে থাকে। শুভ বিহু।',
            'মানুহ বিহুতে একসঙ্গে জড়ো হওয়া গোটা পরিবারকে শুভেচ্ছা: বড়দের আশীর্বাদ নিই, পিঠা ভাগ করি, সারা বছর এভাবেই কাছে থাকি।']),
            ('বন্ধুদের জন্য', [
            'বিহু নাচের মহড়া, হুচরির সন্ধে আর প্রত্যেক বন্ধুর বাড়িতে পিঠার জন্য হানা। বহাগের জন্য তৈরি তো, বন্ধু?',
            'আজ রাতে বিহুতলিতে যে বন্ধু নাচবে, তাকে শুভেচ্ছা: পা থাকুক হালকা, বছর থাকুক আরও হালকা। শুভ রঙালি বিহু!',
            'এই বহাগে আসাম থেকে দূরে? গর্ব করে গামোছা পর, বিহুগীত চালা আর বাড়িতে ফোন কর। বহাগ বিহুর শুভেচ্ছা!']),
            ('সহকর্মী ও গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে রঙালি বিহুর শুভেচ্ছা। নতুন বছর আনুক সুস্বাস্থ্য, স্থির উন্নতি আর সাফল্য।',
            'আসাম ও দেশজুড়ে আমাদের সব গ্রাহককে বহাগ বিহুর শুভেচ্ছা। ভরসার জন্য ধন্যবাদ, নতুন বছর সমৃদ্ধ হোক।',
            'পুরো টিমকে শুভ বিহু! বিহু নাচের সেই উদ্যম এ বছরের প্রতিটা প্রজেক্টে থাকুক।']),
            ('গুরুজন আর গ্রামের জন্য', [
            'গরু বিহুর শুভেচ্ছা! আজ নদীতে স্নান করানো গরুরা সারা বছর সুস্থ আর সবল থাকুক।',
            'এই বহাগে গামোছা দিয়ে যাঁরা আশীর্বাদ করেন, সেই গুরুজনদের প্রণাম: আপনাদের শিক্ষাই আমাদের আসল সম্পদ।',
            'হুচরির দল প্রতিটা উঠোনে আশীর্বাদ নিয়ে যাক, নতুন বীজ পাক ভালো বৃষ্টি। রঙালি বিহুর শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ৰঙালী বিহুৰ শুভেচ্ছা! ঢোল, পেঁপা, পিঠা।',
            'নতুন গামোছা, নতুন বছর, আসামের জন্য সেই একই ভালোবাসা।',
            'শুভ রঙালি বিহু। ঢোল বাজুক!'])],
    },
    money={
        'en': f'''<h2>A new year, a new savings habit</h2>
                    <p>Bohag Bihu opens the Assamese year and the sowing season: the right time to plant a savings habit too. ₹2,500 a month in a SIP for 15 years grows to about <b>{inr(BIHU_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Ways to begin this Bohag:</p>
                    <ul>
                        <li>Pick one goal for the new year, such as a child's education or a home repair, and work out the monthly amount in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>For safe, long-term savings, see what a <a href="ppf-calculator">PPF account</a> can build over its 15-year term.</li>
                        <li>Put aside a little every month for next Bihu's clothes, gifts and travel home with a <a href="rd-calculator">recurring deposit</a>.</li>
                    </ul>''',
        'hi': f'''<h2>नया साल, बचत की नई आदत</h2>
                    <p>बोहाग बिहू से असमिया नया साल और बुवाई का मौसम शुरू होता है, बचत की आदत बोने का भी यही सही समय है। 15 साल तक हर महीने ₹2,500 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(BIHU_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। इस बोहाग ऐसे शुरुआत करें:</p>
                    <ul>
                        <li>नए साल के लिए एक लक्ष्य चुनें, जैसे बच्चे की पढ़ाई या घर की मरम्मत, और <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में मासिक रक़म निकालें।</li>
                        <li>सुरक्षित और लंबी बचत के लिए देखें कि <a href="/hi/ppf-calculator">PPF खाता</a> अपनी 15 साल की अवधि में कितना बना सकता है।</li>
                        <li>अगले बिहू के कपड़ों, तोहफ़ों और घर जाने के किराए के लिए <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> में हर महीने थोड़ा अलग रखें।</li>
                    </ul>''',
        'bn': f'''<h2>নতুন বছর, সঞ্চয়ের নতুন অভ্যেস</h2>
                    <p>বহাগ বিহু দিয়ে শুরু হয় অসমিয়া নববর্ষ আর বোনার মরসুম, সঞ্চয়ের অভ্যেস বোনারও এটাই ঠিক সময়। 15 বছর ধরে মাসে ₹2,500-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(BIHU_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। এই বহাগে শুরু করার কয়েকটা উপায়:</p>
                    <ul>
                        <li>নতুন বছরের জন্য একটা লক্ষ্য বাছুন, যেমন সন্তানের পড়াশোনা বা বাড়ি সারানো, আর <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a> মাসিক অঙ্কটা বের করুন।</li>
                        <li>নিরাপদ, দীর্ঘমেয়াদি সঞ্চয়ের জন্য দেখুন <a href="/bn/ppf-calculator">PPF অ্যাকাউন্ট</a> তার 15 বছরের মেয়াদে কত গড়তে পারে।</li>
                        <li>পরের বিহুর জামাকাপড়, উপহার আর বাড়ি ফেরার ভাড়ার জন্য <a href="/bn/rd-calculator">রেকারিং ডিপোজিটে</a> প্রতি মাসে একটু করে সরিয়ে রাখুন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Bohag Bihu in {YEAR}?', f'Bohag Bihu begins on Wednesday, 14 April {YEAR}. Many calendars mark Thursday, 15 April {YEAR} as the first day of the Assamese month of Bohag and the Assamese New Year. Holiday lists differ between the two dates, so check the Assam government holiday list. Celebrations continue for about a week.'),
               ('Why is Bohag Bihu celebrated?', 'Bohag Bihu, also called Rongali Bihu, is the Assamese New Year and marks the arrival of spring and the start of the farming season. It is the most festive of the three Bihus in the year; the other two are Kati Bihu and Magh Bihu.'),
               ('How is Rongali Bihu celebrated?', 'On Goru Bihu, cattle are bathed and honoured. On Manuh Bihu, people wear new clothes, seek blessings from elders and give each other the gamosa, a woven cotton towel. Homes make pitha and laru, young people perform the Bihu dance to the dhol and pepa, and husori groups go from house to house singing and blessing families.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में बोहाग बिहू कब है?', f'बोहाग बिहू बुधवार, 14 अप्रैल {YEAR} से शुरू होता है। कई कैलेंडर गुरुवार, 15 अप्रैल {YEAR} को असमिया महीने बोहाग का पहला दिन और असमिया नया साल मानते हैं। छुट्टियों की सूचियों में दोनों तारीख़ें मिलती हैं, इसलिए असम सरकार की सूची देख लें। उत्सव लगभग एक हफ़्ता चलता है।'),
               ('बोहाग बिहू क्यों मनाया जाता है?', 'बोहाग बिहू, जिसे रंगाली बिहू भी कहते हैं, असमिया नया साल है और बसंत के आने व खेती के मौसम की शुरुआत का त्योहार है। साल के तीन बिहू में यह सबसे रौनक वाला है; बाक़ी दो काती बिहू और माघ बिहू हैं।'),
               ('रंगाली बिहू कैसे मनाया जाता है?', 'गोरु बिहू पर गाय-बैलों को नहलाकर उनका सम्मान किया जाता है। मानुह बिहू पर लोग नए कपड़े पहनते हैं, बड़ों का आशीर्वाद लेते हैं और एक-दूसरे को गमोसा, यानी बुना हुआ सूती गमछा, भेंट करते हैं। घरों में पीठा और लारू बनते हैं, युवा ढोल और पेपा पर बिहू नाचते हैं, और हुसोरी दल घर-घर जाकर गीत गाते और आशीर्वाद देते हैं।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে বহাগ বিহু কবে?', f'বহাগ বিহু শুরু বুধবার, 14 এপ্রিল {YEAR}। অনেক ক্যালেন্ডারে বৃহস্পতিবার, 15 এপ্রিল {YEAR} অসমিয়া বহাগ মাসের প্রথম দিন আর অসমিয়া নববর্ষ। ছুটির তালিকায় দুটো তারিখই পাওয়া যায়, তাই আসাম সরকারের তালিকা দেখে নিন। উৎসব চলে প্রায় এক সপ্তাহ।'),
               ('বহাগ বিহু কেন পালন করা হয়?', 'বহাগ বিহু, যাকে রঙালি বিহুও বলে, অসমিয়া নববর্ষ, বসন্তের আগমন আর চাষের মরসুম শুরুর উৎসব। বছরের তিনটে বিহুর মধ্যে এটাই সবচেয়ে জমজমাট; বাকি দুটো কাতি বিহু আর মাঘ বিহু।'),
               ('রঙালি বিহু কীভাবে পালিত হয়?', 'গরু বিহুতে গরুকে স্নান করিয়ে সম্মান জানানো হয়। মানুহ বিহুতে সবাই নতুন জামা পরেন, বড়দের আশীর্বাদ নেন আর একে অপরকে গামোছা, অর্থাৎ হাতে বোনা সুতির গামছা, উপহার দেন। ঘরে ঘরে পিঠা আর লাড়ু হয়, তরুণরা ঢোল-পেঁপার তালে বিহু নাচেন, আর হুচরির দল বাড়ি বাড়ি গিয়ে গান গেয়ে আশীর্বাদ করে।'),
               CARD_FAQ['bn']],
    })
