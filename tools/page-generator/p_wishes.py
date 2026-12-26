"""Festival wish pages with a free card maker (en/hi/bn), plus the /wishes hub.

Each occasion page has original wishes by section (copy / use on card), a money tip that links a calculator, FAQs and a
card maker (assets/js/wish-card.js) that draws a Nivesguru-branded card in the browser. URLs carry no year, so the pages
are refreshed every season: update DATE / the year in the titles and add a few new wishes.

    cd tools/page-generator && NG_DATE=2026-12-25 python3 p_wishes.py
"""
import glob, importlib, json, os, re, sys
from base import page, esc, REPO, SITE, TODAY
from wish_links import tools_for, href as tool_href
from p_bankfd import L

ALL = ['en', 'hi', 'bn']
from wish_helpers import YEAR, sip_fv, inr
YEAR_DEFAULT = YEAR

SIP15 = sip_fv(2000, 12, 15)
GOAL_M = 2000000 / sip_fv(1, 12, 15)


O = {}

O['makar-sankranti'] = dict(
    slug='makar-sankranti-wishes', motif='kite', iso=f'{YEAR}-01-15',
    palettes=[['#0f4c81', '#1a7fc1', '#ffffff', '#ffb703'], ['#9a3412', '#ea580c', '#ffffff', '#fde68a'], ['#14532d', '#15803d', '#ffffff', '#facc15']],
    name=('Makar Sankranti', 'मकर संक्रांति', 'পৌষ সংক্রান্তি'),
    card=('Happy Makar Sankranti', 'मकर संक्रांति की शुभकामनाएं', 'পৌষ সংক্রান্তির শুভেচ্ছা'),
    h1=('Makar Sankranti Wishes', 'मकर संक्रांति की शुभकामनाएं', 'পৌষ সংক্রান্তি ও মকর সংক্রান্তির শুভেচ্ছা'),
    date=(f'Friday, 15 January {YEAR} (some calendars mark it on 14 January)', f'शुक्रवार, 15 जनवरी {YEAR} (कुछ पंचांगों में 14 जनवरी)', f'শুক্রবার, 15 জানুয়ারি {YEAR} (কিছু পঞ্জিকায় 14 জানুয়ারি)'),
    sections={
        'en': [('Short Makar Sankranti wishes', [
            "Happy Makar Sankranti! May the sun's turn north bring warmth, light and fresh beginnings to your home.",
            'Til-gud, sunshine and kites in a clear sky. Wishing you a joyful Makar Sankranti.',
            'May your kite fly high and your worries stay on the ground. Happy Sankranti!',
            'As the days grow longer, may your happiness grow with them. Happy Makar Sankranti.',
            'Sweet as til-gud, bright as the winter sun: that is my wish for your year ahead.']),
            ('Wishes for family and parents', [
            'To my family: thank you for every warm meal and every shared laugh. Happy Makar Sankranti to all of us.',
            'Maa, Papa, may this harvest festival bring you good health and peaceful days. Happy Sankranti.',
            'Wishing our whole family a Sankranti full of khichdi, kites and togetherness.',
            'May the blessings of Surya Dev keep our home healthy, happy and full of light.']),
            ('Wishes for friends', [
            "Rooftop, kites and you lot: that's my idea of a perfect Sankranti. Happy Makar Sankranti, friends!",
            "Let's cut kites, not friendships. Happy Uttarayan!",
            'May this Sankranti bring you new goals, and the courage to chase them.',
            "Here's to a year that rises like the January sun: slow, steady and bright."]),
            ('Wishes for customers and colleagues', [
            'Thank you for your trust through the year. Wishing you and your family a prosperous Makar Sankranti.',
            'May the new harvest season bring growth to your business and happiness to your home. Happy Sankranti from all of us.',
            'Warm Makar Sankranti wishes to our customers. May your year be as bright as the winter sun.']),
            ('Makar Sankranti WhatsApp status', [
            'New sun. New season. New goals. Happy Makar Sankranti.',
            'Til-gud in hand, kite in the sky, gratitude in the heart.',
            'Uttarayan: the day the sun turns towards longer days. May your good days grow longer too.'])],
        'hi': [('छोटी और प्यारी शुभकामनाएं', [
            'मकर संक्रांति की हार्दिक शुभकामनाएं! सूर्य देव आपके घर में नई रोशनी, गर्माहट और ख़ुशियां लाएं।',
            'तिल-गुड़ की मिठास, पतंगों की उड़ान और धूप की गर्माहट — आपको मकर संक्रांति की ढेर सारी बधाई।',
            'आपकी पतंग ऊंची उड़े और परेशानियां ज़मीन पर रह जाएं। हैप्पी संक्रांति!',
            'जैसे-जैसे दिन लंबे हों, वैसे-वैसे आपकी ख़ुशियां भी बढ़ें। मकर संक्रांति मुबारक।',
            'तिल-गुड़ खाओ, मीठा-मीठा बोलो। मकर संक्रांति की शुभकामनाएं!']),
            ('परिवार और माता-पिता के लिए', [
            'पूरे परिवार को मकर संक्रांति की शुभकामनाएं — खिचड़ी, पतंग और साथ बैठकर हंसी-ठिठोली से भरा दिन हो।',
            'मां-पापा, यह संक्रांति आपके लिए अच्छी सेहत और सुकून भरे दिन लेकर आए।',
            'सूर्य देव की कृपा से हमारा घर हमेशा स्वस्थ, सुखी और रोशन रहे।',
            'दादी के हाथ के तिल के लड्डू और पूरे घर का साथ — यही असली संक्रांति है।']),
            ('दोस्तों के लिए', [
            'छत, पतंग, मांझा और तुम सब — इससे अच्छी संक्रांति क्या होगी! हैप्पी मकर संक्रांति दोस्तो।',
            'पेंच लड़ाएंगे पतंगों के, दोस्ती के नहीं। संक्रांति मुबारक!',
            'इस संक्रांति नए लक्ष्य बनाओ और उन्हें पूरा करने की हिम्मत भी पाओ।',
            'जनवरी की धूप जैसा हो तुम्हारा साल — धीरे-धीरे, पर लगातार चमकता हुआ।']),
            ('ग्राहकों और साथियों के लिए', [
            'साल भर आपके भरोसे के लिए धन्यवाद। आपको और आपके परिवार को मकर संक्रांति की हार्दिक शुभकामनाएं।',
            'नई फ़सल का यह पर्व आपके कारोबार में बढ़ोतरी और घर में ख़ुशहाली लाए।',
            'हमारे सभी ग्राहकों को मकर संक्रांति की शुभकामनाएं। आपका साल सर्दियों की धूप जैसा उजला हो।']),
            ('व्हाट्सऐप स्टेटस', [
            'नया सूरज, नया मौसम, नए इरादे। मकर संक्रांति की शुभकामनाएं।',
            'हाथ में तिल-गुड़, आसमान में पतंग, दिल में शुक्राना।',
            'उत्तरायण — जिस दिन सूरज लंबे दिनों की ओर मुड़ता है। आपके अच्छे दिन भी लंबे हों।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'পৌষ সংক্রান্তির অনেক শুভেচ্ছা! নতুন ধান, পিঠে-পুলি আর শীতের রোদে ভরে উঠুক আপনার ঘর।',
            'পিঠের মিষ্টি, নলেন গুড়ের গন্ধ আর ঘুড়ির রঙে কাটুক এবারের মকর সংক্রান্তি।',
            'আপনার ঘুড়ি উঁচুতে উড়ুক, দুশ্চিন্তা থাকুক মাটিতে। শুভ মকর সংক্রান্তি!',
            'দিন যত বড় হবে, আনন্দও যেন তত বাড়ে। সংক্রান্তির শুভেচ্ছা।']),
            ('পরিবার আর মা-বাবার জন্য', [
            'বাড়ির সবাইকে পৌষ সংক্রান্তির শুভেচ্ছা — পাটিসাপটা, দুধপুলি আর একসঙ্গে বসে গল্পে কাটুক দিনটা।',
            'মা, বাবা, এই সংক্রান্তি তোমাদের জন্য আনুক ভালো স্বাস্থ্য আর শান্তির দিন।',
            'সূর্যদেবের আশীর্বাদে আমাদের ঘর থাকুক সুস্থ, সুখী আর আলোয় ভরা।',
            'মায়ের হাতের পিঠে আর সবার একসঙ্গে থাকা — এটাই আসল সংক্রান্তি।']),
            ('বন্ধুদের জন্য', [
            'ছাদ, ঘুড়ি, মাঞ্জা আর তোরা — এর চেয়ে ভালো সংক্রান্তি হয় না! শুভ সংক্রান্তি বন্ধুরা।',
            'ঘুড়ির প্যাঁচ চলুক, বন্ধুত্বের নয়। সংক্রান্তির শুভেচ্ছা!',
            'এই সংক্রান্তিতে নতুন লক্ষ্য ঠিক কর, আর সেটা পূরণের সাহসও পা।',
            'তোর বছরটা হোক জানুয়ারির রোদের মতো — ধীরে, কিন্তু টানা উজ্জ্বল।']),
            ('গ্রাহক আর সহকর্মীদের জন্য', [
            'সারা বছর আপনার ভরসার জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে পৌষ সংক্রান্তির আন্তরিক শুভেচ্ছা।',
            'নতুন ফসলের এই উৎসব আপনার ব্যবসায় আনুক বৃদ্ধি আর ঘরে আনুক খুশি।',
            'আমাদের সব গ্রাহককে মকর সংক্রান্তির শুভেচ্ছা। আপনার বছর হোক শীতের রোদের মতো ঝলমলে।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'নতুন সূর্য, নতুন ঋতু, নতুন স্বপ্ন। শুভ মকর সংক্রান্তি।',
            'হাতে পিঠে, আকাশে ঘুড়ি, মনে কৃতজ্ঞতা।',
            'উত্তরায়ণ — যেদিন সূর্য বড় দিনের দিকে ফেরে। আপনার ভালো দিনগুলোও বড় হোক।'])],
    },
    money={
        'en': f'''<h2>A Sankranti money habit: give, then start something new</h2>
                    <p>Makar Sankranti is about <b>daan</b> (giving) and fresh starts as the sun turns north. Two simple ways to carry that into your money this year:</p>
                    <ul>
                        <li><b>Start or step up a SIP.</b> ₹2,000 a month for 15 years grows to about <b>{inr(SIP15)}</b> at an assumed 12% a year (returns are not guaranteed). Try your own numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a> or plan for a target with the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li><b>Give with a receipt.</b> In the old tax regime, donations to approved charities can be claimed as a deduction, so keep the receipt with the charity's registration details. The <a href="80c-tax-saving-calculator">tax-saving planner</a> helps you finish your tax planning before 31 March.</li>
                    </ul>''',
        'hi': f'''<h2>संक्रांति की एक पैसे वाली आदत: दान करें, फिर कुछ नया शुरू करें</h2>
                    <p>मकर संक्रांति <b>दान</b> और नई शुरुआत का पर्व है। इस साल इसे अपने पैसों में भी उतारिए:</p>
                    <ul>
                        <li><b>SIP शुरू करें या बढ़ाएं।</b> 15 साल तक हर महीने ₹2,000, अनुमानित 12% सालाना रिटर्न पर लगभग <b>{inr(SIP15)}</b> बन जाते हैं (रिटर्न की गारंटी नहीं है)। अपने आंकड़े <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें या लक्ष्य के लिए <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> आज़माएं।</li>
                        <li><b>दान की रसीद रखें।</b> पुरानी टैक्स व्यवस्था में मान्यता प्राप्त संस्थाओं को दिए दान पर छूट मिल सकती है, इसलिए संस्था के रजिस्ट्रेशन वाली रसीद संभालकर रखें। 31 मार्च से पहले टैक्स प्लानिंग के लिए <a href="/hi/80c-tax-saving-calculator">टैक्स बचत प्लानर</a> देखें।</li>
                    </ul>''',
        'bn': f'''<h2>সংক্রান্তির একটা টাকার অভ্যাস: দান করুন, তারপর নতুন কিছু শুরু করুন</h2>
                    <p>মকর সংক্রান্তি <b>দান</b> আর নতুন শুরুর উৎসব। এ বছর সেটা আপনার টাকার হিসেবেও আনুন:</p>
                    <ul>
                        <li><b>SIP শুরু করুন বা বাড়ান।</b> 15 বছর ধরে মাসে ₹2,000, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(SIP15)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। নিজের অঙ্ক <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a> দেখুন, বা লক্ষ্যের জন্য <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটর</a>।</li>
                        <li><b>দানের রসিদ রাখুন।</b> পুরনো কর ব্যবস্থায় অনুমোদিত সংস্থায় দানে ছাড় পাওয়া যেতে পারে, তাই সংস্থার রেজিস্ট্রেশন লেখা রসিদ রেখে দিন। 31 মার্চের আগে কোন কর ব্যবস্থা ভালো, দেখে নিন <a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Makar Sankranti in {YEAR}?', f'Most calendars mark Makar Sankranti on Friday, 15 January {YEAR}; some show 14 January. The festival follows the sun entering Makara (Capricorn), so its date stays almost fixed every year.'),
               ('Why is Makar Sankranti celebrated?', 'It marks the sun moving into Capricorn and the start of Uttarayan, the sun\'s journey north, with longer days and the winter harvest. It is called Pongal in Tamil Nadu, Uttarayan in Gujarat, Magh Bihu in Assam and Poush Sankranti in Bengal, and Lohri is celebrated the night before in Punjab.'),
               ('What do people eat and do on Makar Sankranti?', 'Til-gud and til laddoos, khichdi, and pithe-puli in Bengal. People fly kites, take a holy dip, and give food, clothes or money to those in need.'),
               ('Can I make a Makar Sankranti card with my name?', 'Yes. Type your name in the card maker at the top of this page, pick a wish and a design, then download or share it. It is free and the card is made in your browser.')],
        'hi': [(f'{YEAR} में मकर संक्रांति कब है?', f'ज़्यादातर पंचांगों में मकर संक्रांति शुक्रवार, 15 जनवरी {YEAR} को है; कुछ में 14 जनवरी। यह सूर्य के मकर राशि में जाने पर मनाई जाती है, इसलिए इसकी तारीख़ हर साल लगभग एक ही रहती है।'),
               ('मकर संक्रांति क्यों मनाई जाती है?', 'इस दिन सूर्य मकर राशि में प्रवेश करते हैं और उत्तरायण शुरू होता है — दिन लंबे होने लगते हैं और रबी की फ़सल का मौसम आता है। तमिलनाडु में इसे पोंगल, गुजरात में उत्तरायण, असम में माघ बिहू और बंगाल में पौष संक्रांति कहते हैं।'),
               ('मकर संक्रांति पर क्या खाते और करते हैं?', 'तिल-गुड़, तिल के लड्डू और खिचड़ी। लोग पतंग उड़ाते हैं, पवित्र स्नान करते हैं और ज़रूरतमंदों को अन्न, कपड़े या पैसे दान करते हैं।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। इस पेज पर ऊपर कार्ड मेकर में अपना नाम लिखें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और कार्ड आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে মকর সংক্রান্তি কবে?', f'বেশিরভাগ পঞ্জিকায় মকর সংক্রান্তি শুক্রবার, 15 জানুয়ারি {YEAR}; কিছুতে 14 জানুয়ারি। সূর্য মকর রাশিতে প্রবেশ করলে এই দিন পালন হয়, তাই তারিখ প্রায় প্রতি বছর একই থাকে।'),
               ('পৌষ সংক্রান্তি কেন পালন করা হয়?', 'এই দিন সূর্য মকর রাশিতে যায় আর উত্তরায়ণ শুরু হয় — দিন বড় হতে থাকে, শীতের ফসল ঘরে ওঠে। বাংলায় পৌষ সংক্রান্তি বা পৌষ পার্বণ, তামিলনাড়ুতে পোঙ্গল, অসমে মাঘ বিহু আর গুজরাতে উত্তরায়ণ।'),
               ('পৌষ সংক্রান্তিতে কী খাওয়া হয়?', 'পাটিসাপটা, দুধপুলি, ভাপা পিঠে, নলেন গুড়ের মিষ্টি। অনেকে গঙ্গাসাগরে স্নান করেন, ঘুড়ি ওড়ান আর দান করেন।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরে কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর কার্ড তৈরি হয় আপনার ব্রাউজারেই।')],
    })

O['republic-day'] = dict(
    slug='republic-day-wishes', motif='flag', iso=f'{YEAR}-01-26',
    palettes=[['#0b1f4d', '#1e3a8a', '#ffffff', '#FF9933'], ['#7c2d12', '#c2410c', '#ffffff', '#ffffff'], ['#064e3b', '#047857', '#ffffff', '#ffffff']],
    name=('Republic Day', 'गणतंत्र दिवस', 'প্রজাতন্ত্র দিবস'),
    card=('Happy Republic Day', 'गणतंत्र दिवस की शुभकामनाएं', 'শুভ প্রজাতন্ত্র দিবস'),
    h1=('Republic Day Wishes', 'गणतंत्र दिवस की शुभकामनाएं', 'প্রজাতন্ত্র দিবসের শুভেচ্ছা'),
    date=(f'Tuesday, 26 January {YEAR}: the 78th Republic Day', f'मंगलवार, 26 जनवरी {YEAR}: 78वां गणतंत्र दिवस', f'মঙ্গলবার, 26 জানুয়ারি {YEAR}: 78তম প্রজাতন্ত্র দিবস'),
    sections={
        'en': [('Short Republic Day wishes', [
            "Happy Republic Day! Let's honour the Constitution that gives every one of us an equal voice.",
            'Proud to be Indian today and every day. Wishing you a happy 78th Republic Day.',
            'Freedom came in 1947; our rules for living free together came on 26 January 1950. Happy Republic Day.',
            'May the tricolour keep flying high, and our hearts keep beating for India. Jai Hind!']),
            ('Wishes for family', [
            'Wishing our family a Republic Day of the parade on TV, hot jalebis and pride in our hearts.',
            'To my family: thank you for teaching me to respect every person, the way our Constitution does. Happy Republic Day.',
            'To the elders who built this country with their hard work: thank you. Happy Republic Day.']),
            ('Wishes for friends and colleagues', [
            "Happy Republic Day, friends. Let's be the citizens our Constitution hoped for: fair, curious and kind.",
            "Wishing my colleagues a proud Republic Day. Here's to building things that last, together.",
            "Let's celebrate our rights today, and remember our duties tomorrow too. Happy Republic Day!"]),
            ('Wishes for customers and partners', [
            'On this Republic Day, we thank you for being part of our journey. Wishing you and your family pride and prosperity.',
            'Warm Republic Day wishes to all our customers and partners. Jai Hind.',
            'Happy Republic Day from all of us. Thank you for trusting a business built in India.']),
            ('Republic Day WhatsApp status', [
            'One Constitution. One country. 140 crore stories. Happy Republic Day.',
            'Saffron for courage, white for truth, green for growth. Jai Hind.',
            '26 January: the day India chose to govern itself. Celebrate it.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'गणतंत्र दिवस की हार्दिक शुभकामनाएं! आइए उस संविधान का सम्मान करें जो हम सबको बराबरी का हक़ देता है।',
            'आज और हर दिन भारतीय होने पर गर्व है। 78वें गणतंत्र दिवस की शुभकामनाएं।',
            'आज़ादी 1947 में मिली, और साथ मिलकर जीने के नियम 26 जनवरी 1950 को। गणतंत्र दिवस मुबारक।',
            'तिरंगा यूं ही ऊंचा लहराता रहे और दिल यूं ही भारत के लिए धड़कता रहे। जय हिंद!']),
            ('परिवार के लिए', [
            'परिवार को गणतंत्र दिवस की शुभकामनाएं — टीवी पर परेड, गरम जलेबी और दिल में गर्व।',
            'हर इंसान की इज़्ज़त करना सिखाने के लिए धन्यवाद, जैसा हमारा संविधान सिखाता है। गणतंत्र दिवस मुबारक।',
            'अपनी मेहनत से यह देश बनाने वाले हमारे बड़ों को सलाम। गणतंत्र दिवस की शुभकामनाएं।']),
            ('दोस्तों और साथियों के लिए', [
            'दोस्तो, गणतंत्र दिवस की बधाई। चलो वैसे नागरिक बनें जैसा हमारे संविधान ने सपना देखा था — ईमानदार, जिज्ञासु और दयालु।',
            'सभी साथियों को गणतंत्र दिवस की शुभकामनाएं। मिलकर कुछ ऐसा बनाएं जो लंबे समय तक टिके।',
            'आज अपने अधिकारों का जश्न मनाएं, और कल से अपने कर्तव्य भी याद रखें। जय हिंद!']),
            ('ग्राहकों और साझेदारों के लिए', [
            'गणतंत्र दिवस पर हमारे सफ़र का हिस्सा बनने के लिए धन्यवाद। आपको और आपके परिवार को गर्व और समृद्धि की शुभकामनाएं।',
            'हमारे सभी ग्राहकों और साझेदारों को गणतंत्र दिवस की हार्दिक शुभकामनाएं। जय हिंद।',
            'हम सबकी ओर से गणतंत्र दिवस मुबारक। भारत में बने इस कारोबार पर भरोसा करने के लिए शुक्रिया।']),
            ('व्हाट्सऐप स्टेटस', [
            'एक संविधान, एक देश, 140 करोड़ कहानियां। गणतंत्र दिवस की शुभकामनाएं।',
            'केसरिया हिम्मत का, सफ़ेद सच का, हरा तरक़्क़ी का। जय हिंद।',
            '26 जनवरी — जिस दिन भारत ने अपना शासन ख़ुद संभाला। गर्व से मनाइए।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'প্রজাতন্ত্র দিবসের আন্তরিক শুভেচ্ছা! যে সংবিধান আমাদের সবাইকে সমান অধিকার দেয়, আসুন তাকে সম্মান করি।',
            'আজ এবং প্রতিদিন ভারতীয় হিসেবে গর্বিত। 78তম প্রজাতন্ত্র দিবসের শুভেচ্ছা।',
            'স্বাধীনতা এসেছিল 1947-এ, আর একসঙ্গে বাঁচার নিয়ম এল 26 জানুয়ারি 1950-এ। শুভ প্রজাতন্ত্র দিবস।',
            'তেরঙা এভাবেই উঁচুতে উড়ুক, আর মন এভাবেই ভারতের জন্য বাজুক। জয় হিন্দ!']),
            ('পরিবারের জন্য', [
            'বাড়ির সবাইকে প্রজাতন্ত্র দিবসের শুভেচ্ছা — টিভিতে প্যারেড, গরম জিলিপি আর বুকভরা গর্ব।',
            'প্রতিটা মানুষকে সম্মান করতে শেখানোর জন্য ধন্যবাদ, ঠিক যেমন আমাদের সংবিধান শেখায়। শুভ প্রজাতন্ত্র দিবস।',
            'নিজেদের পরিশ্রমে এই দেশ গড়া বড়দের প্রণাম। প্রজাতন্ত্র দিবসের শুভেচ্ছা।']),
            ('বন্ধু আর সহকর্মীদের জন্য', [
            'বন্ধুরা, প্রজাতন্ত্র দিবসের শুভেচ্ছা। চল, সংবিধান যেমন নাগরিকের স্বপ্ন দেখেছিল তেমন হই — সৎ, কৌতূহলী আর দয়ালু।',
            'সব সহকর্মীকে প্রজাতন্ত্র দিবসের শুভেচ্ছা। একসঙ্গে এমন কিছু গড়ি যা টিকে থাকে।',
            'আজ অধিকারের উৎসব, কাল থেকে কর্তব্যটাও মনে রাখি। জয় হিন্দ!']),
            ('গ্রাহক আর সহযোগীদের জন্য', [
            'প্রজাতন্ত্র দিবসে আমাদের পথচলার সঙ্গী হওয়ার জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে গর্ব আর সমৃদ্ধির শুভেচ্ছা।',
            'আমাদের সব গ্রাহক ও সহযোগীকে প্রজাতন্ত্র দিবসের আন্তরিক শুভেচ্ছা। জয় হিন্দ।',
            'আমাদের সবার পক্ষ থেকে শুভ প্রজাতন্ত্র দিবস। ভারতে গড়া এই ব্যবসার ওপর ভরসা রাখার জন্য ধন্যবাদ।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'এক সংবিধান, এক দেশ, 140 কোটি গল্প। শুভ প্রজাতন্ত্র দিবস।',
            'গেরুয়া সাহসের, সাদা সত্যের, সবুজ এগিয়ে চলার। জয় হিন্দ।',
            '26 জানুয়ারি — যেদিন ভারত নিজের শাসনভার নিজের হাতে নিল। গর্বের সঙ্গে পালন করুন।'])],
    },
    money={
        'en': '''<h2>Your own independence plan: two months to the tax deadline</h2>
                    <p>Republic Day falls about two months before <b>31 March</b>, the last day to make tax-saving investments for this financial year. A good day to check three things:</p>
                    <ul>
                        <li><b>Which tax regime suits you.</b> Compare both in the <a href="income-tax-calculator">income tax calculator</a>.</li>
                        <li><b>If you use the old regime, what is left to invest.</b> The <a href="80c-tax-saving-calculator">tax-saving planner</a> shows the gap.</li>
                        <li><b>A safe, government-backed habit.</b> A <a href="ppf-calculator">PPF account</a> is a slow, steady way to build long-term savings.</li>
                    </ul>''',
        'hi': '''<h2>अपनी आर्थिक आज़ादी की योजना: टैक्स की आख़िरी तारीख़ में दो महीने</h2>
                    <p>गणतंत्र दिवस <b>31 मार्च</b> से लगभग दो महीने पहले आता है — इस वित्त वर्ष के टैक्स-बचत निवेश की आख़िरी तारीख़। आज ये तीन चीज़ें देख लें:</p>
                    <ul>
                        <li><b>कौन-सी टैक्स व्यवस्था आपके लिए ठीक है।</b> <a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a> में दोनों की तुलना करें।</li>
                        <li><b>पुरानी व्यवस्था में हैं तो कितना निवेश बाक़ी है।</b> <a href="/hi/80c-tax-saving-calculator">टैक्स बचत प्लानर</a> बताएगा।</li>
                        <li><b>सरकार की गारंटी वाली बचत की आदत।</b> <a href="/hi/ppf-calculator">PPF खाता</a> लंबी अवधि की बचत का धीमा पर पक्का तरीक़ा है।</li>
                    </ul>''',
        'bn': '''<h2>নিজের আর্থিক স্বাধীনতার পরিকল্পনা: করের শেষ তারিখে আর দু'মাস</h2>
                    <p>প্রজাতন্ত্র দিবস আসে <b>31 মার্চের</b> প্রায় দু'মাস আগে — এই অর্থবর্ষের কর-সাশ্রয়ী বিনিয়োগের শেষ দিন। আজ তিনটে জিনিস দেখে নিন:</p>
                    <ul>
                        <li><b>কোন কর ব্যবস্থা আপনার জন্য ভালো।</b> <a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটরে</a> দুটো মিলিয়ে দেখুন।</li>
                        <li><b>পুরনো ব্যবস্থায় থাকলে কত বিনিয়োগ বাকি।</b> <a href="/80c-tax-saving-calculator">কর-সাশ্রয় প্ল্যানার</a> (ইংরেজিতে) দেখাবে।</li>
                        <li><b>সরকারি নিশ্চয়তার সঞ্চয়ের অভ্যাস।</b> <a href="/bn/ppf-calculator">PPF অ্যাকাউন্ট</a> দীর্ঘমেয়াদি সঞ্চয়ের ধীর কিন্তু নিশ্চিত পথ।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'Which Republic Day is it in {YEAR}?', f'26 January {YEAR}, a Tuesday, is India\'s 78th Republic Day. The first was on 26 January 1950, when the Constitution came into force.'),
               ('Why is Republic Day celebrated on 26 January?', 'The Constitution of India came into force on 26 January 1950, making India a republic. The date was chosen because on 26 January 1930 the Congress had declared Purna Swaraj, complete independence.'),
               ('What is the difference between Independence Day and Republic Day?', 'Independence Day (15 August) marks freedom from British rule in 1947. Republic Day (26 January) marks the day India began to govern itself under its own Constitution, in 1950.'),
               ('Can I make a Republic Day card with my name?', 'Yes. Use the card maker at the top of this page: type your name, choose a wish and a design, then download it or share it on WhatsApp. It is free.')],
        'hi': [(f'{YEAR} में कौन-सा गणतंत्र दिवस है?', f'26 जनवरी {YEAR}, मंगलवार को भारत का 78वां गणतंत्र दिवस है। पहला गणतंत्र दिवस 26 जनवरी 1950 को था, जब संविधान लागू हुआ।'),
               ('गणतंत्र दिवस 26 जनवरी को ही क्यों मनाते हैं?', 'भारत का संविधान 26 जनवरी 1950 को लागू हुआ और भारत गणराज्य बना। यह तारीख़ इसलिए चुनी गई क्योंकि 26 जनवरी 1930 को कांग्रेस ने पूर्ण स्वराज का ऐलान किया था।'),
               ('स्वतंत्रता दिवस और गणतंत्र दिवस में क्या फ़र्क़ है?', 'स्वतंत्रता दिवस (15 अगस्त) 1947 में अंग्रेज़ी राज से आज़ादी का दिन है। गणतंत्र दिवस (26 जनवरी) 1950 में अपने संविधान के तहत शासन शुरू होने का दिन है।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम लिखें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड करें या व्हाट्सऐप पर शेयर करें। यह मुफ़्त है।')],
        'bn': [(f'{YEAR} সালে কততম প্রজাতন্ত্র দিবস?', f'26 জানুয়ারি {YEAR}, মঙ্গলবার, ভারতের 78তম প্রজাতন্ত্র দিবস। প্রথমটা ছিল 26 জানুয়ারি 1950, যেদিন সংবিধান কার্যকর হয়।'),
               ('26 জানুয়ারিই কেন প্রজাতন্ত্র দিবস?', 'ভারতের সংবিধান 26 জানুয়ারি 1950-এ কার্যকর হয় আর ভারত প্রজাতন্ত্র হয়। এই তারিখ বাছা হয়েছিল কারণ 26 জানুয়ারি 1930-এ কংগ্রেস পূর্ণ স্বরাজ ঘোষণা করেছিল।'),
               ('স্বাধীনতা দিবস আর প্রজাতন্ত্র দিবসের পার্থক্য কী?', 'স্বাধীনতা দিবস (15 আগস্ট) 1947-এ ব্রিটিশ শাসন থেকে মুক্তির দিন। প্রজাতন্ত্র দিবস (26 জানুয়ারি) 1950-এ নিজের সংবিধানে দেশ চালানো শুরুর দিন।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে।')],
    })

O['saraswati-puja'] = dict(
    slug='saraswati-puja-wishes', motif='lotus', iso=f'{YEAR}-02-11',
    palettes=[['#92400e', '#d97706', '#ffffff', '#fff3c4'], ['#713f12', '#a16207', '#ffffff', '#fde68a'], ['#831843', '#be185d', '#ffffff', '#fde68a']],
    name=('Saraswati Puja', 'वसंत पंचमी', 'সরস্বতী পূজা'),
    card=('Happy Saraswati Puja', 'वसंत पंचमी की शुभकामनाएं', 'শুভ সরস্বতী পূজা'),
    h1=('Saraswati Puja and Vasant Panchami Wishes', 'वसंत पंचमी और सरस्वती पूजा की शुभकामनाएं', 'সরস্বতী পূজার শুভেচ্ছা'),
    date=(f'Thursday, 11 February {YEAR}', f'गुरुवार, 11 फ़रवरी {YEAR}', f'বৃহস্পতিবার, 11 ফেব্রুয়ারি {YEAR}'),
    sections={
        'en': [('Short Vasant Panchami wishes', [
            'Happy Vasant Panchami! May Maa Saraswati bless you with wisdom, focus and a mind that never stops learning.',
            'Yellow flowers, new books and fresh hopes. Wishing you a joyful Saraswati Puja.',
            'May every page you read this year teach you something that lasts. Happy Basant Panchami.',
            'Spring is here. May your ideas bloom with it. Happy Vasant Panchami!']),
            ('Wishes for students and children', [
            'To every student: may Maa Saraswati sharpen your pen and calm your exam nerves. Happy Saraswati Puja.',
            'May your curiosity grow faster than your pile of books. Happy Vasant Panchami.',
            'Wishing you clear thinking, good teachers and the patience to keep practising. Happy Saraswati Puja.',
            'To the little ones writing their first letters today: may learning always feel like play.']),
            ('Wishes for family and friends', [
            'Wishing my family a spring full of music, books and yellow sweets. Happy Basant Panchami.',
            'May the season of mustard fields bring colour and calm to your home.',
            'Wear yellow, learn something new and share something sweet. Happy Vasant Panchami!']),
            ('Wishes for teachers', [
            'To my teachers: thank you for every lesson, the easy ones and the hard ones. Happy Saraswati Puja.',
            'On Vasant Panchami, I bow to every teacher who believed in me before I did.']),
            ('Wishes for customers', [
            'Warm Vasant Panchami wishes to our customers. May this spring bring new learning and new growth.',
            'Happy Saraswati Puja from all of us. Wishing your family wisdom, health and steady progress.']),
            ('Saraswati Puja WhatsApp status', [
            'Books by the idol, pens down for a day, heart full of hope. Happy Saraswati Puja.',
            'Wear yellow. Read something new. Happy Vasant Panchami.',
            'Knowledge is the one wealth that grows when you share it.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'वसंत पंचमी की हार्दिक शुभकामनाएं! मां सरस्वती आपको ज्ञान, एकाग्रता और हमेशा सीखते रहने की लगन दें।',
            'पीले फूल, नई किताबें और नई उम्मीदें। सरस्वती पूजा की ढेर सारी शुभकामनाएं।',
            'इस साल आप जो भी पढ़ें, वह कुछ ऐसा सिखाए जो हमेशा साथ रहे। बसंत पंचमी मुबारक।',
            'बसंत आ गया है, आपके विचार भी उसके साथ खिलें। वसंत पंचमी की शुभकामनाएं!']),
            ('विद्यार्थियों और बच्चों के लिए', [
            'सभी विद्यार्थियों को: मां सरस्वती आपकी क़लम तेज़ करें और परीक्षा का डर दूर करें। सरस्वती पूजा की शुभकामनाएं।',
            'तुम्हारी जिज्ञासा तुम्हारी किताबों के ढेर से भी तेज़ बढ़े। वसंत पंचमी मुबारक।',
            'साफ़ सोच, अच्छे शिक्षक और लगातार अभ्यास का धैर्य मिले। सरस्वती पूजा की शुभकामनाएं।',
            'आज जो नन्हे बच्चे पहला अक्षर लिख रहे हैं, उनके लिए पढ़ाई हमेशा खेल जैसी मज़ेदार रहे।']),
            ('परिवार और दोस्तों के लिए', [
            'परिवार को बसंत पंचमी की शुभकामनाएं — संगीत, किताबों और पीली मिठाइयों से भरा वसंत हो।',
            'सरसों के खेतों का यह मौसम आपके घर में रंग और सुकून लाए।',
            'आज पीला पहनें, कुछ नया सीखें और सबको मीठा खिलाएं। वसंत पंचमी की शुभकामनाएं!']),
            ('शिक्षकों के लिए', [
            'मेरे सभी शिक्षकों को धन्यवाद — आसान और मुश्किल, हर सबक़ के लिए। सरस्वती पूजा की शुभकामनाएं।',
            'वसंत पंचमी पर उन सभी गुरुओं को प्रणाम, जिन्होंने मुझ पर मुझसे पहले भरोसा किया।']),
            ('ग्राहकों के लिए', [
            'हमारे सभी ग्राहकों को वसंत पंचमी की हार्दिक शुभकामनाएं। यह वसंत नई सीख और नई तरक़्क़ी लाए।',
            'हम सबकी ओर से सरस्वती पूजा की शुभकामनाएं। आपके परिवार को ज्ञान, सेहत और लगातार प्रगति मिले।']),
            ('व्हाट्सऐप स्टेटस', [
            'मां के चरणों में किताबें, एक दिन क़लम को आराम, दिल में उम्मीद। सरस्वती पूजा की शुभकामनाएं।',
            'पीला पहनो, कुछ नया पढ़ो। वसंत पंचमी मुबारक।',
            'ज्ञान ही ऐसा धन है जो बांटने से बढ़ता है।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'সরস্বতী পূজার অনেক শুভেচ্ছা! মা সরস্বতী আপনাকে দিন জ্ঞান, মনোযোগ আর শেখার অফুরন্ত ইচ্ছে।',
            'বাসন্তী রং, নতুন বই আর নতুন আশা — শুভ সরস্বতী পূজা।',
            'এ বছর যা পড়বেন, তা যেন এমন কিছু শেখায় যা সারাজীবন থাকে। শুভ বসন্ত পঞ্চমী।',
            'বসন্ত এসে গেছে, আপনার ভাবনাও ফুটে উঠুক তার সঙ্গে। সরস্বতী পূজার শুভেচ্ছা!']),
            ('ছাত্রছাত্রী আর ছোটদের জন্য', [
            'সব ছাত্রছাত্রীকে: মা সরস্বতী তোমাদের কলম ধারালো করুন আর পরীক্ষার ভয় কাটিয়ে দিন। শুভ সরস্বতী পূজা।',
            'তোর কৌতূহল যেন বইয়ের স্তূপের চেয়েও তাড়াতাড়ি বাড়ে। সরস্বতী পূজার শুভেচ্ছা।',
            'পরিষ্কার চিন্তা, ভালো শিক্ষক আর রোজ অভ্যাসের ধৈর্য — এই কামনা রইল। শুভ সরস্বতী পূজা।',
            'আজ যে ছোটরা হাতেখড়ি দিচ্ছে, তাদের কাছে পড়াশোনা যেন সবসময় খেলার মতো আনন্দের হয়।']),
            ('পরিবার আর বন্ধুদের জন্য', [
            'বাড়ির সবাইকে সরস্বতী পূজার শুভেচ্ছা — খিচুড়ি ভোগ, কুলের চাটনি আর হলুদ শাড়ি-পাঞ্জাবিতে ভরে উঠুক দিনটা।',
            'স্কুলের বন্ধুরা, অঞ্জলির আগে লুকিয়ে কুল খাওয়ার কথা মনে আছে? শুভ সরস্বতী পূজা!',
            'সর্ষে ফুলের এই ঋতু আপনার ঘরে আনুক রং আর শান্তি।']),
            ('শিক্ষকদের জন্য', [
            'আমার সব শিক্ষককে প্রণাম — সহজ-কঠিন প্রতিটা পাঠের জন্য। সরস্বতী পূজার শুভেচ্ছা।',
            'বসন্ত পঞ্চমীতে সেই সব শিক্ষককে প্রণাম, যাঁরা আমার ওপর আমার আগে ভরসা রেখেছিলেন।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সব গ্রাহককে সরস্বতী পূজার আন্তরিক শুভেচ্ছা। এই বসন্ত আনুক নতুন শেখা আর নতুন উন্নতি।',
            'আমাদের সবার পক্ষ থেকে শুভ সরস্বতী পূজা। আপনার পরিবারের জন্য রইল জ্ঞান, সুস্বাস্থ্য আর এগিয়ে চলার কামনা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ঠাকুরের পায়ে বই, এক দিন কলমের ছুটি, মনভরা আশা। শুভ সরস্বতী পূজা।',
            'হলুদ পরো, নতুন কিছু পড়ো। শুভ বসন্ত পঞ্চমী।',
            'জ্ঞানই একমাত্র সম্পদ যা ভাগ করলে বাড়ে।'])],
    },
    money={
        'en': f'''<h2>The best gift for a student: a plan for their education</h2>
                    <p>College costs rise faster than most prices, so the earlier you start, the smaller the monthly amount. To have <b>₹20 lakh</b> for a child's higher studies in 15 years, you would need to invest about <b>{inr(GOAL_M)} a month</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>Work out your own target with the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>For a daughter under 10, see what a <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi account</a> can build.</li>
                        <li>A <a href="ppf-calculator">PPF account</a> is a safe, government-backed base for the long term.</li>
                    </ul>''',
        'hi': f'''<h2>विद्यार्थी के लिए सबसे अच्छा तोहफ़ा: उसकी पढ़ाई की योजना</h2>
                    <p>कॉलेज की फ़ीस ज़्यादातर चीज़ों से तेज़ बढ़ती है, इसलिए जितनी जल्दी शुरुआत, उतनी कम मासिक रकम। 15 साल में बच्चे की उच्च शिक्षा के लिए <b>₹20 लाख</b> चाहिए तो अनुमानित 12% सालाना पर हर महीने लगभग <b>{inr(GOAL_M)}</b> निवेश करना होगा (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>अपना लक्ष्य <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में तय करें।</li>
                        <li>10 साल से छोटी बेटी के लिए देखें <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि खाता</a> कितना बना सकता है।</li>
                        <li><a href="/hi/ppf-calculator">PPF खाता</a> लंबी अवधि के लिए सरकार की गारंटी वाला सुरक्षित आधार है।</li>
                    </ul>''',
        'bn': f'''<h2>ছাত্রছাত্রীর জন্য সেরা উপহার: তার পড়াশোনার পরিকল্পনা</h2>
                    <p>কলেজের খরচ বেশিরভাগ জিনিসের চেয়ে দ্রুত বাড়ে, তাই যত আগে শুরু, মাসিক অঙ্ক তত কম। 15 বছরে সন্তানের উচ্চশিক্ষার জন্য <b>₹20 লাখ</b> চাইলে আনুমানিক বছরে 12% রিটার্নে মাসে প্রায় <b>{inr(GOAL_M)}</b> বিনিয়োগ করতে হবে (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>নিজের লক্ষ্য ঠিক করুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                        <li>10 বছরের কম বয়সী মেয়ের জন্য দেখুন <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি অ্যাকাউন্ট</a> কত গড়তে পারে।</li>
                        <li><a href="/bn/ppf-calculator">PPF অ্যাকাউন্ট</a> দীর্ঘমেয়াদে সরকারি নিশ্চয়তার নিরাপদ ভিত।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Saraswati Puja / Vasant Panchami in {YEAR}?', f'Vasant Panchami and Saraswati Puja fall on Thursday, 11 February {YEAR}, the fifth day of the bright half of Magha. The puja muhurat differs a little by city, so check your local panchang.'),
               ('Why do people wear yellow on Vasant Panchami?', 'Yellow is the colour of spring and of the mustard fields in bloom, and it is linked with Maa Saraswati. People wear yellow, offer yellow flowers and make yellow sweets or saffron rice.'),
               ('What is haate khori?', 'In Bengal, small children write their first letters on Saraswati Puja, a ceremony called haate khori. In other parts of India it is called Vidyarambh or Akshar Abhyasam.'),
               ('Can I make a Saraswati Puja card with my name?', 'Yes. Use the card maker at the top of this page to add your name, pick a wish and a design, then download or share it. It is free.')],
        'hi': [(f'{YEAR} में वसंत पंचमी कब है?', f'वसंत पंचमी और सरस्वती पूजा गुरुवार, 11 फ़रवरी {YEAR} को है — माघ शुक्ल पंचमी। पूजा का मुहूर्त शहर के हिसाब से थोड़ा बदलता है, इसलिए स्थानीय पंचांग देख लें।'),
               ('वसंत पंचमी पर पीला क्यों पहनते हैं?', 'पीला वसंत और खिले सरसों के खेतों का रंग है, और मां सरस्वती से भी जुड़ा है। लोग पीले कपड़े पहनते हैं, पीले फूल चढ़ाते हैं और पीली मिठाई या केसरिया चावल बनाते हैं।'),
               ('विद्यारंभ क्या है?', 'वसंत पंचमी पर छोटे बच्चे पहली बार अक्षर लिखते हैं, इसे विद्यारंभ या अक्षर अभ्यास कहते हैं। बंगाल में इसे हाते खड़ी कहते हैं।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है।')],
        'bn': [(f'{YEAR} সালে সরস্বতী পূজা কবে?', f'সরস্বতী পূজা বা বসন্ত পঞ্চমী বৃহস্পতিবার, 11 ফেব্রুয়ারি {YEAR} — মাঘ মাসের শুক্লা পঞ্চমী। পূজার সময় শহরভেদে একটু আলাদা, তাই স্থানীয় পঞ্জিকা দেখে নিন।'),
               ('সরস্বতী পূজায় হলুদ পরা হয় কেন?', 'হলুদ বসন্তের আর ফুটে থাকা সর্ষে খেতের রং, মা সরস্বতীর সঙ্গেও জড়িত। তাই বাসন্তী শাড়ি-পাঞ্জাবি, হলুদ ফুল আর হলুদ মিষ্টি।'),
               ('হাতেখড়ি কী?', 'সরস্বতী পূজার দিন ছোটরা প্রথম অক্ষর লেখে, একে হাতেখড়ি বলে। দেশের অন্য জায়গায় একে বিদ্যারম্ভ বলা হয়।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে।')],
    })

# More occasions live in wishes_data/*.py, each defining O = {key: dict(...)} in the same shape as above.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LIVE = ['w_march', 'w_a', 'w_b', 'w_c', 'w_d', 'w_e', 'w_f', 'w_g', 'w_h']  # add a module here once validate_wishes.py passes on it
for _m in LIVE:
    O.update(importlib.import_module('wishes_data.' + _m).O)
O = dict(sorted(O.items(), key=lambda kv: kv[1]['iso']))
# Evergreen pages (birthday, anniversary): same shape, evergreen=True, no date. Kept out of the calendar, .ics and home banner.
EVER_LIVE = ['w_ever']  # add 'w_ever' once validate_wishes.py passes on it
EVER = {}
for _m in EVER_LIVE:
    EVER.update(importlib.import_module('wishes_data.' + _m).E)
O_BY_SLUG = {o["slug"]: o for o in list(O.values()) + list(EVER.values())}
ANYDAY = {'en': 'Any day', 'hi': 'किसी भी दिन', 'bn': 'যেকোনো দিন'}

UI = {
    'en': dict(maker='Make your own card', name='Your name (printed on the card)', ph='e.g. The Sharma family', wish='Choose a wish', design='Design',
               tall='Tall card for WhatsApp status and stories', down='Download card', share='Share', note='The card is made in your browser. Nothing you type is uploaded.',
               copy='Copy', copied='Copied', use='Use on card', tagline='Free money calculators', shareLine='Make your own card:', more='More wishes and cards',
               money_h='', cards_alt='Wish card preview'),
    'hi': dict(maker='अपना कार्ड बनाएं', name='आपका नाम (कार्ड पर छपेगा)', ph='जैसे शर्मा परिवार', wish='शुभकामना चुनें', design='डिज़ाइन',
               tall='व्हाट्सऐप स्टेटस के लिए लंबा कार्ड', down='कार्ड डाउनलोड करें', share='शेयर करें', note='कार्ड आपके ब्राउज़र में बनता है। आप जो लिखते हैं वह कहीं अपलोड नहीं होता।',
               copy='कॉपी करें', copied='कॉपी हो गया', use='कार्ड पर लगाएं', tagline='मुफ़्त मनी कैलकुलेटर', shareLine='अपना कार्ड बनाएं:', more='और शुभकामनाएं और कार्ड',
               money_h='', cards_alt='शुभकामना कार्ड'),
    'bn': dict(maker='নিজের কার্ড বানান', name='আপনার নাম (কার্ডে ছাপা হবে)', ph='যেমন দত্ত পরিবার', wish='শুভেচ্ছা বাছুন', design='ডিজাইন',
               tall='হোয়াটসঅ্যাপ স্ট্যাটাসের জন্য লম্বা কার্ড', down='কার্ড ডাউনলোড করুন', share='শেয়ার করুন', note='কার্ড তৈরি হয় আপনার ব্রাউজারেই। আপনি যা লেখেন তা কোথাও আপলোড হয় না।',
               copy='কপি করুন', copied='কপি হয়েছে', use='কার্ডে বসান', tagline='বিনামূল্যে টাকার ক্যালকুলেটর', shareLine='নিজের কার্ড বানান:', more='আরও শুভেচ্ছা আর কার্ড',
               money_h='', cards_alt='শুভেচ্ছা কার্ড'),
}

CSS = '''    <style>
        /* Wish pages: built only from theme v3 tokens (assets/css/theme.css), so light and dark mode both follow the site. */
        h1.lead.fs-3 { font-size: clamp(1.9rem, 1.2rem + 2.6vw, 3rem) !important; font-weight: 800 !important; letter-spacing: -.025em; line-height: 1.08; margin-bottom: .5rem !important; }
        .wp-hero { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem .75rem; margin: .25rem 0 1.25rem; }
        .wp-hero .ng-eyebrow { color: var(--ng-text); border-radius: 16px; line-height: 1.45; padding: .4rem .9rem; }
        .wp-hero .ng-eyebrow i { flex: none; }
        .wp-hero .ng-eyebrow i { background: var(--wp-accent); box-shadow: 0 0 0 4px color-mix(in srgb, var(--wp-accent) 22%, transparent); }
        .wp-jump { display: flex; gap: .5rem; overflow-x: auto; scrollbar-width: none; margin: 0 -12px 1.75rem; padding: 8px 12px; position: sticky; top: var(--ng-hdr, 62px); z-index: 1010; background: color-mix(in srgb, var(--ng-bg) 88%, transparent); -webkit-backdrop-filter: blur(12px); backdrop-filter: blur(12px); -webkit-mask-image: linear-gradient(90deg, #000 92%, transparent); mask-image: linear-gradient(90deg, #000 92%, transparent); }
        .wp-jump::-webkit-scrollbar { display: none; }
        .wp-jump .ng-chip { flex: none; white-space: nowrap; }
        .wp-jump .ng-chip[aria-current="true"] { background: var(--ng-primary); border-color: var(--ng-primary); color: #fff; }
        .wp-tools { margin: 2.25rem 0; }
        .ng-content .wp-tools ul, .wp-tools ul { list-style: none !important; padding-left: 0 !important; }
        .ng-content .wp-tools li, .wp-tools li { margin: 0 !important; padding: 0 !important; text-align: left; }
        .wp-tools li::marker, .wp-tools li::before { content: none !important; display: none !important; }
        .ng-content .wp-tools a, .wp-tools a { text-decoration: none !important; text-align: left; box-shadow: none; }
        .ng-content .wp-tools small, .wp-tools small { text-align: left; font-size: .85rem; line-height: 1.35; }
        .ng-content .wp-tools p a.wp-all, .wp-tools p a.wp-all { display: inline-flex; height: auto; padding: 0; border: 0; background: none; font-weight: 650; color: var(--ng-primary); }
        .ng-content .wp-inline a, .ng-content .wp-next a { text-decoration: none !important; }
        .ng-content .wp-tools a, .wp-tools a { padding: 1rem 1.15rem 1.05rem !important; }
        .ng-content .wp-rel, .wp-rel { list-style: none !important; padding-left: 0 !important; }
        .ng-content .wp-rel li, .wp-rel li { margin: 0 !important; padding: 0 !important; }
        .wp-rel li::marker, .wp-rel li::before { content: none !important; display: none !important; }
        .ng-content .wp-rel a, .wp-rel a { text-decoration: none !important; text-align: left; }
        .ng-content .wp-rel small, .wp-rel small { text-align: left !important; }
        .ng-content .wp-tools p a.wp-all, .wp-tools p a.wp-all { padding: 0 !important; border: 0 !important; background: none !important; }
        .wp-tools ul { list-style: none; padding: 0; margin: 0 0 .9rem; display: grid; gap: .7rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 250px), 1fr)); }
        .wp-tools a { display: block; height: 100%; padding: .95rem 1.1rem; border-radius: var(--ng-radius); background: var(--ng-surface); border: 1px solid var(--ng-border); text-decoration: none; color: var(--ng-heading); transition: border-color .2s, transform .2s; }
        .wp-tools a:hover { border-color: var(--ng-primary); transform: translateY(-2px); }
        .wp-tools b { display: block; font-weight: 700; }
        .wp-tools small { display: block; color: var(--ng-muted); margin-top: .2rem; }
        .wp-tools a.is-hub { background: linear-gradient(135deg, var(--ng-primary-soft), var(--ng-green-soft)); }
        .wp-inline { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem 1rem; margin: 2rem 0 0; padding: .85rem 1.1rem; border-radius: var(--ng-radius); background: var(--ng-surface-2); border: 1px dashed var(--ng-border-strong, var(--ng-border)); }
        .wp-inline span { font-weight: 650; color: var(--ng-heading); }
        .wp-inline a { font-weight: 650; text-decoration: none; min-height: 32px; display: inline-flex; align-items: center; }
        .wp-next { margin: 1rem 0 0; padding: .85rem 1rem; border-radius: var(--ng-radius-sm, 12px); background: var(--ng-green-soft); display: flex; flex-wrap: wrap; gap: .35rem 1rem; align-items: center; }
        .wp-next b { width: 100%; color: var(--ng-heading); }
        .wp-next a { font-weight: 650; text-decoration: none; min-height: 32px; display: inline-flex; align-items: center; }
        @media (prefers-reduced-motion: reduce) { .wp-tools a { transition: none; } .wp-tools a:hover { transform: none; } }
        .wp-fs { border: 0; border-top: 1px solid var(--ng-border); margin: 0; padding: 1.1rem 0 1.25rem; min-width: 0; }
        .wp-fs legend { float: none; display: flex; align-items: center; font-size: 1rem; font-weight: 700; color: var(--ng-heading); margin-bottom: .75rem; }
        .wp-fs-last { padding-bottom: 0; }
        .wp-back { display: block; margin: .9rem auto 0; min-height: 44px; font-weight: 600; }
        .wp-dock { position: fixed; left: 12px; right: 12px; bottom: calc(12px + env(safe-area-inset-bottom)); z-index: 1030; display: flex; align-items: center; gap: .6rem; padding: .5rem .6rem; border-radius: 20px; background: var(--ng-surface); border: 1px solid var(--ng-border); box-shadow: var(--ng-shadow-lg); transform: translateY(140%); transition: transform .25s var(--ng-ease, ease); }
        .wp-dock.is-on { transform: none; }
        .wp-dock canvas { width: 52px; height: 52px; border-radius: 12px; flex: none; background: var(--ng-surface-2); }
        .wp-dock .wd-t { flex: 1; min-width: 0; border: 0; background: none; text-align: left; color: var(--ng-heading); font-weight: 700; line-height: 1.2; padding: 0; min-height: 44px; }
        .wp-dock .wd-t small { display: block; font-weight: 500; color: var(--ng-primary); }
        .wp-dock .btn { width: 46px; height: 46px; padding: 0; border-radius: 50%; display: inline-grid; place-items: center; flex: none; }
        .wp-dock .btn svg { width: 20px; height: 20px; margin: 0; }
        @media (min-width: 992px) { .wp-dock { display: none; } }
        @media (prefers-reduced-motion: reduce) { .wp-dock { transition: none; } }
        .wp-maker { display: grid; gap: 1.5rem; grid-template-columns: minmax(0, 1fr); align-items: start; scroll-margin-top: calc(var(--ng-hdr, 62px) + 64px); }
        .wp-stage { scroll-margin-top: calc(var(--ng-hdr, 62px) + 64px); }
        @media (min-width: 992px) { .wp-maker { grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); } .wp-stage { position: sticky; top: calc(var(--ng-hdr, 62px) + 68px); } }
        .wp-stage { background: var(--ng-surface); border: 1px solid var(--ng-border); border-radius: var(--ng-radius-lg); padding: clamp(.75rem, 2vw, 1.25rem); box-shadow: var(--ng-shadow); }
        .wc-cv { display: block; width: auto; height: auto; max-width: 100%; max-height: 70vh; margin: 0 auto; border-radius: var(--ng-radius); box-shadow: var(--ng-shadow-lg); }
        .wp-panel { background: var(--ng-surface); border: 1px solid var(--ng-border); border-radius: var(--ng-radius-lg); padding: clamp(1.25rem, 3vw, 2rem); box-shadow: var(--ng-shadow); }
        .wp-panel h2 { font-size: 1.25rem; font-weight: 750; margin: 0 0 1.1rem; }
        .wp-step { display: inline-grid; place-items: center; width: 1.6rem; height: 1.6rem; border-radius: 50%; background: var(--ng-primary-soft); color: var(--ng-primary); font-size: .8rem; font-weight: 750; margin-right: .45rem; }
        .wc-sw { width: 46px; height: 46px; border-radius: 50%; border: 3px solid var(--ng-surface); box-shadow: 0 0 0 1px var(--ng-border-strong), var(--ng-shadow-sm); cursor: pointer; transition: transform .18s var(--ng-ease); }
        .wc-sw:hover { transform: scale(1.06); }
        .wc-sw[aria-pressed=true] { box-shadow: 0 0 0 3px var(--ng-primary); }
        .wp-actions { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: .6rem; }
        .wp-actions .btn { white-space: nowrap; }
        .wp-actions .btn { min-height: 48px; font-weight: 650; display: inline-flex; align-items: center; justify-content: center; gap: .45rem; }
        .wp-actions .btn-success { background: #1f8f4e; border-color: #1f8f4e; }
        .wp-actions svg { width: 20px; height: 20px; flex: none; }
        .wp-private { display: flex; gap: .5rem; align-items: flex-start; color: var(--ng-muted); font-size: .82rem; margin: .9rem 0 0; }
        .wp-sec { margin-top: 2.75rem; scroll-margin-top: calc(var(--ng-hdr, 62px) + 64px); }
        #money, #faq { scroll-margin-top: calc(var(--ng-hdr, 62px) + 64px); }
        .wp-sec-h { display: flex; align-items: center; gap: .6rem; margin: 0 0 1rem; font-size: clamp(1.2rem, 1rem + .8vw, 1.55rem); font-weight: 750; letter-spacing: -.01em; }
        .wp-count { font-size: .78rem; font-weight: 650; color: var(--ng-muted); background: var(--ng-fill-1, var(--ng-surface-2)); border-radius: 999px; padding: .15rem .6rem; }
        .ng-wishes { list-style: none; padding: 0; margin: 0; display: grid; gap: .85rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 420px), 1fr)); }
        .ng-wish { position: relative; display: flex; flex-direction: column; gap: .9rem; background: var(--ng-surface); border: 1px solid var(--ng-border); border-radius: var(--ng-radius); padding: 1.15rem 1.15rem .95rem 1.35rem; box-shadow: var(--ng-shadow-sm); transition: transform .2s var(--ng-ease), box-shadow .2s var(--ng-ease); }
        .ng-wish::before { content: ""; position: absolute; left: 0; top: 1rem; bottom: 1rem; width: 4px; border-radius: 0 4px 4px 0; background: var(--wp-accent); opacity: .85; }
        .ng-wish:hover { transform: translateY(-2px); box-shadow: var(--ng-shadow); }
        .ng-wish .ng-wt { margin: 0; font-size: 1.04rem; line-height: 1.55; color: var(--ng-text); flex: 1; }
        .wp-btns { display: flex; flex-wrap: wrap; gap: .4rem; }
        .wp-btns .btn { min-height: 38px; display: inline-flex; align-items: center; gap: .35rem; font-size: .85rem; font-weight: 600; border-radius: 999px; padding: .3rem .85rem; border: 0; background: var(--ng-fill-1, var(--ng-surface-2)); color: var(--ng-text); }
        .wp-btns .btn:hover { background: var(--ng-primary-soft); color: var(--ng-primary); }
        .wp-btns .ng-wa { color: #1f8f4e; }
        .wp-btns .ng-wa:hover { background: rgba(37, 211, 102, .14); color: #1f8f4e; }
        [data-bs-theme="dark"] .wp-btns .ng-wa, [data-bs-theme="dark"] .wp-btns .ng-wa:hover { color: #4ade80; }
        .wp-btns .is-done { background: var(--ng-green-soft); color: var(--ng-green); }
        .wp-btns svg { width: 16px; height: 16px; flex: none; }
        .wp-money { position: relative; overflow: hidden; background: var(--ng-surface); border: 1px solid var(--ng-border); border-radius: var(--ng-radius-lg); padding: clamp(1.25rem, 3vw, 2rem); box-shadow: var(--ng-shadow); margin: 2.5rem 0; }
        .wp-money::after { content: ""; position: absolute; right: -80px; top: -80px; width: 240px; height: 240px; border-radius: 50%; background: radial-gradient(circle, var(--ng-glow-2), transparent 70%); pointer-events: none; }
        .wp-money .wp-tag { display: inline-block; font-size: .75rem; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: var(--ng-saffron); margin-bottom: .35rem; }
        .wp-money h2 { margin-top: 0 !important; }
        .wp-money ul { margin-bottom: .5rem; }
        .wp-rel { display: grid; gap: .6rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 230px), 1fr)); margin: 1rem 0 2.5rem; padding: 0; list-style: none; }
        .wp-rel a { display: flex; flex-direction: column; gap: .1rem; height: 100%; padding: .8rem 1rem; border-radius: var(--ng-radius-sm); background: var(--ng-surface); border: 1px solid var(--ng-border); text-decoration: none !important; color: var(--ng-text) !important; transition: border-color .15s, transform .18s var(--ng-ease); }
        .wp-rel a:hover { border-color: var(--ng-primary); transform: translateY(-1px); }
        .wp-rel b { font-size: .95rem; font-weight: 650; }
        .wp-rel small { color: var(--ng-muted); font-size: .8rem; }
        .wp-cd { display: inline-flex; align-items: center; padding: .35rem .8rem; border-radius: 999px; background: var(--ng-primary-soft); color: var(--ng-primary); font-size: .82rem; font-weight: 700; }
        .wp-ics { min-height: 36px !important; padding: .3rem .85rem !important; font-size: .84rem !important; }
        .wp-greet { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: .5rem 1rem; padding: 1rem 1.25rem; margin: 0 0 1.25rem; border-radius: var(--ng-radius); background: linear-gradient(135deg, var(--ng-primary-soft), var(--ng-green-soft)); border: 1px solid var(--ng-border); }
        .wp-greet b { font-size: 1.15rem; color: var(--ng-heading); }
        .wp-greet span { color: var(--ng-primary); font-weight: 650; font-size: .92rem; }
        #wcPoster { aspect-ratio: 1 / 1; height: auto; }
        .wc-cv[hidden] { display: none !important; }
        .wp-seg { display: inline-flex; padding: 4px; gap: 4px; border-radius: 999px; background: var(--ng-surface-2); border: 1px solid var(--ng-border); }
        .wp-seg button { border: 0; background: transparent; color: var(--ng-text); font-weight: 600; min-height: 38px; padding: 0 1.1rem; border-radius: 999px; }
        .wp-seg button[aria-pressed="true"] { background: var(--ng-surface); color: var(--ng-primary); box-shadow: var(--ng-shadow-sm); }
        .wp-media { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
        .wp-media .btn { min-height: 42px; display: inline-flex; align-items: center; font-weight: 600; }
        .wp-media label:focus-within { outline: 2px solid var(--ng-primary); outline-offset: 2px; }
        @media (prefers-reduced-motion: reduce) { .ng-wish, .wp-rel a, .wc-sw { transition: none; } .ng-wish:hover { transform: none; } }
    </style>
'''

HUB_CSS = '''    <style>
        h1.lead.fs-3 { font-size: clamp(2rem, 1.2rem + 3vw, 3.25rem) !important; font-weight: 800 !important; letter-spacing: -.03em; line-height: 1.05; }
        .wh-lead { font-size: 1.1rem; color: var(--ng-muted); max-width: 44rem; margin: 0 0 1.5rem; }
        .wh-jump { display: flex; gap: .5rem; overflow-x: auto; scrollbar-width: none; padding: 2px 2px 6px; margin-bottom: 1.5rem; }
        .wh-jump::-webkit-scrollbar { display: none; }
        .wh-jump .ng-chip { flex: none; white-space: nowrap; }
        .wh-next { background: var(--ng-surface); border: 1px solid var(--ng-border); border-radius: var(--ng-radius-lg); padding: clamp(1rem, 3vw, 1.5rem); box-shadow: var(--ng-shadow); margin-bottom: 1rem; }
        .wh-next h2 { font-size: 1.1rem; font-weight: 750; margin: 0 0 .9rem; display: flex; align-items: center; gap: .5rem; }
        .wh-next h2 i { width: 8px; height: 8px; border-radius: 50%; background: var(--ng-green); box-shadow: 0 0 0 4px var(--ng-green-soft); }
        .wh-m { font-size: 1.2rem; font-weight: 750; margin: 2.25rem 0 .9rem; scroll-margin-top: 84px; }
        .wh-grid { display: grid; gap: .85rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 280px), 1fr)); list-style: none; margin: 0; padding: 0; }
        .wh-card { display: flex; gap: .9rem; align-items: center; height: 100%; padding: .9rem 1rem; border-radius: var(--ng-radius); background: var(--ng-surface); border: 1px solid var(--ng-border); box-shadow: var(--ng-shadow-sm); text-decoration: none !important; color: var(--ng-text) !important; transition: transform .2s var(--ng-ease), box-shadow .2s var(--ng-ease); }
        .wh-card:hover { transform: translateY(-2px); box-shadow: var(--ng-shadow); }
        .wh-dot { flex: none; width: 52px; height: 52px; border-radius: 14px; display: grid; place-items: center; color: #fff; font-weight: 800; font-size: 1.05rem; line-height: 1; text-align: center; }
        .wh-dot small { display: block; font-size: .62rem; font-weight: 700; letter-spacing: .04em; opacity: .9; margin-top: 2px; }
        .wh-card b { display: block; font-size: 1rem; font-weight: 650; line-height: 1.3; }
        .wh-card span.wh-d { display: block; color: var(--ng-muted); font-size: .82rem; margin-top: .15rem; }
        .wh-card.is-past { opacity: .62; }
        @media (prefers-reduced-motion: reduce) { .wh-card { transition: none; } .wh-card:hover { transform: none; } }
    </style>
'''

ICON = {
    'copy': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>',
    'card': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="m3 16 5-5 4 4 3-3 6 6"/></svg>',
    'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3Z"/></svg>',
    'dl': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0-4.5-4.5M12 15l4.5-4.5M4 19h16"/></svg>',
    'share': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3m0 0L7.5 7.5M12 3l4.5 4.5M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>',
    'img': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="margin-right:.4rem"><rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="9" cy="9" r="2"/><path d="M21 15l-5-5L5 21"/></svg>',
    'shop': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="margin-right:.4rem"><path d="M3 9l1.5-5h15L21 9M3 9v11h18V9M3 9h18M9 20v-6h6v6"/></svg>',
    'video': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="5" width="14" height="14" rx="3"/><path d="M16 10l6-4v12l-6-4z"/></svg>',
    'cal': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="margin-right:.35rem"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></svg>',
    'lock': '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none;margin-top:2px"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
}
EXTRA_UI = {
    'en': dict(tools_h='Free money calculators for {n}', tools_all='All free calculators', inline='Planning money around {n}?', next_h='Card ready! One more useful thing:',
               st_personal='Personalise', st_wish='Choose a wish', st_design='Design', st_send='Save or send', all_n='{n} wishes', dock='Your card', back_wish='Back to the wish', added='Wish added to your card', see_card='See card',
               style='Style', bold='Bold', light='Light', photo='Add photo', logo='Add logo', remove='Remove', video='Video card', recording='Making video…',
               media_note='Your photo or shop logo stays on your device.', to='Send to (optional)', to_ph='e.g. Riya', to_note='Add a name and Share sends a personal link that greets them.',
               greetBoth='{to}, {from} sent you this card', greetFrom='{from} sent you this card', greetTo='{to}, this card is for you', greet_cta='Make your own card and send one back',
               forName='For {to}', openLine='Open your card:', today='Today', tomorrow='Tomorrow', inDays='In {n} days', ics='Add to calendar', ics_all='Add all festival dates to your calendar',
               policy='How we write and check these pages', jump_card='Make a card', jump_money='Money tip', jump_faq='FAQs', wa='WhatsApp', tip='Money tip', open_calc='Open the calculator',
               s1='Your name', s2='Pick a wish', s3='Pick a design', upnext='Coming up next', past='this year'),
    'hi': dict(tools_h='{n} पर काम आने वाले मुफ़्त मनी कैलकुलेटर', tools_all='सभी मुफ़्त कैलकुलेटर', inline='{n} पर पैसों की प्लानिंग?', next_h='कार्ड तैयार! एक और काम की चीज़:',
               st_personal='अपना बनाएं', st_wish='शुभकामना चुनें', st_design='डिज़ाइन', st_send='सेव करें या भेजें', all_n='{n} शुभकामनाएं', dock='आपका कार्ड', back_wish='शुभकामना पर वापस जाएं', added='शुभकामना कार्ड पर लग गई', see_card='कार्ड देखें',
               style='स्टाइल', bold='रंगीन', light='हल्का', photo='फ़ोटो जोड़ें', logo='लोगो जोड़ें', remove='हटाएं', video='वीडियो कार्ड', recording='वीडियो बन रहा है…',
               media_note='आपकी फ़ोटो या दुकान का लोगो आपके फ़ोन में ही रहता है।', to='किसे भेजना है (ज़रूरी नहीं)', to_ph='जैसे रिया', to_note='नाम जोड़ें, तो शेयर करने पर उन्हें उनके नाम वाला लिंक जाएगा।',
               greetBoth='{to}, {from} ने आपको यह कार्ड भेजा है', greetFrom='{from} ने आपको यह कार्ड भेजा है', greetTo='{to}, यह कार्ड आपके लिए है', greet_cta='अपना कार्ड बनाएं और जवाब में भेजें',
               forName='{to} के लिए', openLine='अपना कार्ड खोलें:', today='आज', tomorrow='कल', inDays='{n} दिन बाद', ics='कैलेंडर में जोड़ें', ics_all='सभी त्योहारों की तारीख़ें अपने कैलेंडर में जोड़ें',
               policy='ये पेज हम कैसे लिखते और जांचते हैं', jump_card='कार्ड बनाएं', jump_money='पैसे की बात', jump_faq='सवाल-जवाब', wa='व्हाट्सऐप', tip='पैसे की काम की बात', open_calc='कैलकुलेटर खोलें',
               s1='आपका नाम', s2='शुभकामना चुनें', s3='डिज़ाइन चुनें', upnext='आगे आने वाले त्योहार', past='इस साल'),
    'bn': dict(tools_h='{n}-এ কাজে লাগবে এমন বিনামূল্যে টাকার ক্যালকুলেটর', tools_all='সব বিনামূল্যে ক্যালকুলেটর', inline='{n}-এ টাকার পরিকল্পনা?', next_h='কার্ড তৈরি! আরও একটা কাজের জিনিস:',
               st_personal='নিজের মতো করুন', st_wish='শুভেচ্ছা বাছুন', st_design='ডিজাইন', st_send='সেভ করুন বা পাঠান', all_n='{n}টি শুভেচ্ছা', dock='আপনার কার্ড', back_wish='শুভেচ্ছায় ফিরে যান', added='শুভেচ্ছাটি কার্ডে বসানো হয়েছে', see_card='কার্ড দেখুন',
               style='স্টাইল', bold='রঙিন', light='হালকা', photo='ছবি যোগ করুন', logo='লোগো যোগ করুন', remove='সরান', video='ভিডিও কার্ড', recording='ভিডিও তৈরি হচ্ছে…',
               media_note='আপনার ছবি বা দোকানের লোগো আপনার ফোনেই থাকে।', to='কাকে পাঠাবেন (ঐচ্ছিক)', to_ph='যেমন রিয়া', to_note='নাম লিখলে শেয়ার করার সময় তাঁর নামে একটা লিংক যাবে।',
               greetBoth='{to}, {from} আপনাকে এই কার্ডটা পাঠিয়েছেন', greetFrom='{from} আপনাকে এই কার্ডটা পাঠিয়েছেন', greetTo='{to}, এই কার্ডটা আপনার জন্য', greet_cta='নিজের কার্ড বানিয়ে উত্তরে পাঠান',
               forName='{to}-এর জন্য', openLine='আপনার কার্ড খুলুন:', today='আজ', tomorrow='কাল', inDays='আর {n} দিন', ics='ক্যালেন্ডারে যোগ করুন', ics_all='সব উৎসবের তারিখ নিজের ক্যালেন্ডারে যোগ করুন',
               policy='এই পাতাগুলো আমরা কীভাবে লিখি ও যাচাই করি', jump_card='কার্ড বানান', jump_money='টাকার কথা', jump_faq='প্রশ্নোত্তর', wa='হোয়াটসঅ্যাপ', tip='টাকার কাজের কথা', open_calc='ক্যালকুলেটর খুলুন',
               s1='আপনার নাম', s2='শুভেচ্ছা বাছুন', s3='ডিজাইন বাছুন', upnext='সামনে যে উৎসবগুলো', past='এ বছর'),
}


def sample_path(o, lang):
    return f'res/wishes/{o["slug"]}{"" if lang == "en" else "-" + lang}.webp'


def ics_path(slug, lang):
    return f'res/wishes/ics/{slug}{"" if lang == "en" else "-" + lang}.ics'


def ics_text(items, lang, cal_name):
    """All-day events with a reminder the evening before. items = list of occasions."""
    i = ALL.index(lang); pre = '' if lang == 'en' else lang + '/'
    def esc_ics(t): return str(t).replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')
    def fold(line):
        b = line.encode('utf-8'); out = []
        while len(b) > 74:
            k = 74
            while (b[k] & 0xC0) == 0x80: k -= 1
            out.append(b[:k].decode('utf-8')); b = b[k:]
        out.append(b.decode('utf-8')); return '\r\n '.join(out)
    import datetime as _dt
    lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Nivesguru//Festival wishes//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'X-WR-CALNAME:' + esc_ics(cal_name)]
    stamp = TODAY.replace('-', '') + 'T000000Z'
    for o in items:
        d = _dt.date.fromisoformat(o['iso']); d2 = d + _dt.timedelta(days=1); url = SITE + pre + o['slug']
        lines += ['BEGIN:VEVENT', f'UID:{o["slug"]}-{o["iso"]}-{lang}@nivesguru.in', 'DTSTAMP:' + stamp,
                  'DTSTART;VALUE=DATE:' + d.strftime('%Y%m%d'), 'DTEND;VALUE=DATE:' + d2.strftime('%Y%m%d'),
                  'SUMMARY:' + esc_ics(o['name'][i]), 'DESCRIPTION:' + esc_ics(o['date'][i] + '\n' + o['h1'][i] + ': ' + url),
                  'URL:' + url, 'TRANSP:TRANSPARENT',
                  'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc_ics(o['name'][i]), 'TRIGGER:-PT6H', 'END:VALARM', 'END:VEVENT']
    lines.append('END:VCALENDAR')
    return '\r\n'.join(fold(l) for l in lines) + '\r\n'


def write_ics():
    os.makedirs(os.path.join(REPO, 'res/wishes/ics'), exist_ok=True)
    names = {'en': 'Nivesguru festival dates', 'hi': 'Nivesguru त्योहार कैलेंडर', 'bn': 'Nivesguru উৎসবের ক্যালেন্ডার'}
    for lang in ALL:
        for o in O.values():
            open(os.path.join(REPO, ics_path(o['slug'], lang)), 'w', encoding='utf-8', newline='').write(ics_text([o], lang, o['h1'][ALL.index(lang)]))
        open(os.path.join(REPO, ics_path('festivals', lang)), 'w', encoding='utf-8', newline='').write(ics_text(list(O.values()), lang, names[lang]))


def add_ld(lang, slug, obj):
    f = os.path.join(REPO, (slug if lang == 'en' else f'{lang}/{slug}') + '.html')
    h = open(f, encoding='utf-8').read()
    blk = '    <script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n    </script>\n'
    h = h.replace('</head>', blk + '</head>', 1)
    open(f, 'w', encoding='utf-8').write(h)


def O_BY_SLUG_K(k):
    return O[k] if k in O else EVER[k]


def short_date(o, lang):
    if o.get('evergreen'): return ANYDAY[lang]
    d, m = int(o['iso'][8:10]), int(o['iso'][5:7])
    return f'{d} {MONTHS[lang][m - 1]}'


def maker_html(o, lang):
    u = UI[lang]; x = EXTRA_UI[lang]; i = ALL.index(lang)
    card_wishes = [w for h, ws in o['sections'][lang] for w in ws]  # every wish, in page order (index = ?w= in personal links)
    groups, n0 = [], 0
    for h, ws in o['sections'][lang]: groups.append([h, n0, len(ws)]); n0 += len(ws)
    cfg = dict(slug=o['slug'], path=('' if lang == 'en' else lang + '/') + o['slug'], motif=o['motif'], title=o['card'][i],
               wishes=card_wishes, groups=groups, palettes=o['palettes'], tagline=u['tagline'], shareLine=u['shareLine'],
               iso=o.get('iso', ''), labels=dict(design=u['design'], copied=u['copied'], **{k: x[k] for k in ('greetBoth', 'greetFrom', 'greetTo', 'forName', 'openLine', 'today', 'tomorrow', 'inDays', 'recording', 'dock', 'back_wish', 'added', 'see_card')}, down=u['down'], share=u['share']))
    img = sample_path(o, lang); tl = tools_for(o, lang)
    return f'''                        <div class="wp-greet" id="wcGreet" hidden><b></b><span>{x['greet_cta']} ↓</span></div>
                        <div class="wp-maker" id="wcMaker">
                            <div class="wp-stage"><img id="wcPoster" class="wc-cv" src="/{img}" width="1080" height="1080" alt="{esc(o['card'][i])}: {esc(card_wishes[0])}" fetchpriority="high" decoding="async"><canvas id="wcCanvas" class="wc-cv" width="1080" height="1080" role="img" tabindex="-1" aria-label="{esc(u['cards_alt'])}: {esc(o['card'][i])}" hidden></canvas><button type="button" class="btn btn-outline-primary rounded-pill wp-back" id="wcBack" hidden>↑ {x['back_wish']}</button><p class="visually-hidden" id="wcLive" aria-live="polite"></p></div>
                            <div class="wp-panel">
                                <h2>{u['maker']}</h2>
                                <fieldset class="wp-fs"><legend><span class="wp-step">1</span>{x['st_personal']}</legend>
                                <div class="mb-3"><label class="form-label fw-semibold" for="wcName">{u['name']}</label><input class="form-control form-control-lg" id="wcName" maxlength="40" autocomplete="off" placeholder="{esc(u['ph'])}"></div>
                                <div class="mb-3"><label class="form-label fw-semibold" for="wcTo">{x['to']}</label><input class="form-control" id="wcTo" maxlength="40" autocomplete="off" placeholder="{esc(x['to_ph'])}" aria-describedby="wcToH"><div class="form-text" id="wcToH">{x['to_note']}</div></div>
                                <div class="wp-media"><label class="btn btn-outline-secondary rounded-pill">{ICON['img']}{x['photo']}<input type="file" accept="image/*" id="wcPhoto" class="visually-hidden"></label><button type="button" class="btn btn-link btn-sm" id="wcPhotoX" hidden>{x['remove']}</button>
                                    <label class="btn btn-outline-secondary rounded-pill">{ICON['shop']}{x['logo']}<input type="file" accept="image/*" id="wcLogo" class="visually-hidden"></label><button type="button" class="btn btn-link btn-sm" id="wcLogoX" hidden>{x['remove']}</button></div>
                                <p class="form-text mt-2 mb-0">{x['media_note']}</p>
                                </fieldset>
                                <fieldset class="wp-fs"><legend><span class="wp-step">2</span>{x['st_wish']}</legend>
                                <label class="visually-hidden" for="wcWish">{u['wish']}</label><select class="form-select form-select-lg" id="wcWish"></select>
                                <div class="form-text">{x['all_n'].replace('{n}', str(len(card_wishes)))}</div>
                                </fieldset>
                                <fieldset class="wp-fs"><legend><span class="wp-step">3</span>{x['st_design']}</legend>
                                <div class="d-flex gap-3 mb-3" id="wcDesigns" role="group" aria-label="{esc(u['design'])}"></div>
                                <div class="mb-3"><div class="wp-seg" id="wcStyles" role="group" aria-label="{esc(x['style'])}"><button type="button" data-s="0">{x['bold']}</button><button type="button" data-s="1">{x['light']}</button></div></div>
                                <div class="form-check form-switch mb-0"><input class="form-check-input" type="checkbox" role="switch" id="wcTall"><label class="form-check-label" for="wcTall">{u['tall']}</label></div>
                                </fieldset>
                                <fieldset class="wp-fs wp-fs-last"><legend><span class="wp-step">4</span>{x['st_send']}</legend>
                                <div class="wp-actions"><button type="button" class="btn btn-primary rounded-pill" id="wcDown">{ICON['dl']}{u['down']}</button><button type="button" class="btn btn-success rounded-pill" id="wcShare">{ICON['share']}{u['share']}</button><button type="button" class="btn btn-outline-primary rounded-pill" id="wcVideo" hidden>{ICON['video']}<span>{x['video']}</span></button></div>
                                <div class="wp-next" id="wcNext" hidden><b>{x['next_h']}</b>{''.join(f'<a href="{tool_href(t[0], lang)}">{esc(t[1][i])} →</a>' for t in (tl[0], tl[-1]))}</div>
                                <p class="wp-private">{ICON['lock']}<span>{u['note']}</span></p>
                                </fieldset>
                            </div>
                        </div>
                        <script type="application/json" id="ng-wish-cfg">{json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')}</script>
'''


def wish_list(ws, lang, url):
    from urllib.parse import quote
    u = UI[lang]; x = EXTRA_UI[lang]
    return '<ul class="ng-wishes">' + ''.join(
        f'<li class="ng-wish"><p class="ng-wt">{esc(w)}</p><div class="wp-btns">'
        f'<button type="button" class="btn ng-copy">{ICON["copy"]}<span class="ng-bl">{u["copy"]}</span></button>'
        f'<button type="button" class="btn ng-use">{ICON["card"]}<span>{u["use"]}</span></button>'
        f'<a class="btn ng-wa" href="https://wa.me/?text={quote(w + chr(10) + chr(10) + url + '?utm_source=whatsapp&utm_medium=wish_text&utm_campaign=' + url.rsplit('/', 1)[1])}" target="_blank" rel="noopener">{ICON["wa"]}<span>{x["wa"]}</span></a>'
        f'</div></li>' for w in ws) + '</ul>'


def occ_page(key, lang):
    o = O[key] if key in O else EVER[key]; ev = bool(o.get('evergreen'))
    i = ALL.index(lang); u = UI[lang]; x = EXTRA_UI[lang]; pre = '' if lang == 'en' else f'/{lang}/'
    YEAR = o.get('year', YEAR_DEFAULT)
    url = SITE + ('' if lang == 'en' else lang + '/') + o['slug']
    secs = o['sections'][lang]
    n = sum(len(s[1]) for s in secs)
    accent = o['palettes'][0][0]
    jump = ''.join([f'<a class="ng-chip" href="#wcMaker">{x["jump_card"]}</a>'] +
                   [f'<a class="ng-chip" href="#w{k + 1}">{esc(h)}</a>' for k, (h, ws) in enumerate(secs)] +
                   [f'<a class="ng-chip" href="#money">{x["jump_money"]}</a>', f'<a class="ng-chip" href="#faq">{x["jump_faq"]}</a>'])
    tl = tools_for(o, lang); nm0 = o['name'][i]
    inline = (f'                        <aside class="wp-inline" aria-label="{esc(x["tools_all"])}"><span>{esc(x["inline"].replace("{n}", nm0))}</span>'
              f'<a href="{tool_href(tl[0][0], lang)}">{esc(tl[0][1][i])} →</a><a href="{tool_href(tl[1][0], lang)}">{esc(tl[1][1][i])} →</a></aside>\n')
    wishes = ''.join(f'''                        <section class="wp-sec" id="w{k + 1}" aria-labelledby="w{k + 1}h">
                            <h2 class="wp-sec-h" id="w{k + 1}h">{esc(h)} <span class="wp-count">{len(ws)}</span></h2>
                            {wish_list(ws, lang, url)}
                        </section>
''' + (inline if k == 1 else '') for k, (h, ws) in enumerate(secs))
    tools = (f'''                    <section class="wp-tools" aria-labelledby="wpToolsH"><h2 id="wpToolsH">{esc(x['tools_h'].replace('{n}', nm0))}</h2><ul>'''
             + ''.join(f'<li><a href="{tool_href(t[0], lang)}"{" class=\"is-hub\"" if t[0] == "money-hub" else ""}><b>{esc(t[1][i])}</b><small>{esc(t[2][i])}</small></a></li>' for t in tl)
             + f'''</ul><p class="mb-0"><a class="wp-all" href="{'/' if lang == 'en' else f'/{lang}/'}">{x['tools_all']} →</a></p></section>\n''')
    app = (f'''                        <div class="wp-hero" style="--wp-accent:{accent}"><span class="ng-eyebrow"><i></i>{esc(o['date'][i])}</span>{'' if ev else f'<span class="wp-cd" id="wcCount" hidden></span><a class="ng-chip wp-ics" href="/{ics_path(o["slug"], lang)}" download>{ICON["cal"]}{x["ics"]}</a>'}</div>
                        <nav class="wp-jump" aria-label="{L(lang, 'On this page', 'इस पेज पर', 'এই পাতায়')}">{jump}</nav>
''' + maker_html(o, lang) + f'<div style="--wp-accent:{accent}">\n' + wishes + '</div>\n')
    m = re.search(r'href="([^"]+)"', o['money'][lang])
    cta = f'<a class="btn btn-primary rounded-pill px-4 mt-2" href="{m.group(1)}">{x["open_calc"]} →</a>' if m else ''
    ks = list(O)
    if ev:  # the next festivals from the build date, then the other evergreen pages
        j = next((n for n, k in enumerate(ks) if O[k]['iso'] >= TODAY), 0)
        nxt = [ks[(j + d) % len(ks)] for d in range(0, 7)] + [k for k in EVER if k != key]
    else:
        j = ks.index(key); nxt = [ks[(j + d) % len(ks)] for d in range(1, min(9, len(ks)))] + list(EVER)
    rel = ''.join(f'<li><a href="{pre}{O_BY_SLUG_K(k)["slug"]}"><b>{esc(O_BY_SLUG_K(k)["h1"][i])}</b><small>{short_date(O_BY_SLUG_K(k), lang)}</small></a></li>' for k in nxt)
    content = (f'''                    <div class="wp-money" id="money"><span class="wp-tag">{x['tip']}</span>
                    {o['money'][lang].strip()}
                    {cta}
                    </div>
{tools}                    <h2>{u["more"]}</h2>
                    <ul class="wp-rel">{rel}</ul>
                    <p><a class="btn btn-outline-primary rounded-pill px-4" href="{pre}wishes">{L(lang, "All festival wishes", "सभी त्योहारों की शुभकामनाएं", "সব উৎসবের শুভেচ্ছা")} →</a></p>
''')
    nm = o['name'][i]
    if ev:
        title = L(lang, f'{o["h1"][0]}: {n} Messages, Status & Free Card Maker with Name | Nivesguru',
                  f'{o["h1"][1]}: {n} संदेश, स्टेटस और नाम वाला मुफ़्त कार्ड | Nivesguru',
                  f'{o["h1"][2]}: {n}টি বার্তা, স্ট্যাটাস আর নামসহ বিনামূল্যে কার্ড | Nivesguru')
        desc = L(lang, f'{n} original {nm} wishes for family, partner, friends and colleagues, WhatsApp status lines, and a free card maker: add your name or a photo and share.',
                 f'{nm} की {n} नई शुभकामनाएं — परिवार, जीवनसाथी, दोस्तों और सहकर्मियों के लिए, व्हाट्सऐप स्टेटस, और मुफ़्त कार्ड मेकर: अपना नाम या फ़ोटो जोड़ें और शेयर करें।',
                 f'{nm}-এর {n}টি নতুন শুভেচ্ছা — পরিবার, জীবনসঙ্গী, বন্ধু আর সহকর্মীদের জন্য, হোয়াটসঅ্যাপ স্ট্যাটাস, আর বিনামূল্যে কার্ড মেকার: নিজের নাম বা ছবি দিয়ে শেয়ার করুন।')
    title0 = L(lang, f'{o["h1"][0]} {YEAR}: {n} Messages, Status & Free Card Maker | Nivesguru',
              f'{o["h1"][1]} {YEAR}: {n} संदेश, स्टेटस और अपना कार्ड बनाएं | Nivesguru',
              f'{o["h1"][2]} {YEAR}: {n}টি বার্তা, স্ট্যাটাস আর নিজের কার্ড | Nivesguru')
    desc0 = L(lang, f'{n} original {nm} wishes for family, friends, teachers and customers, WhatsApp status lines, and a free card maker: add your name and share. {nm} {YEAR} is on {o["date"][0].split(" (")[0].split(":")[0]}.',
             f'{nm} की {n} नई शुभकामनाएं — परिवार, दोस्तों, शिक्षकों और ग्राहकों के लिए, व्हाट्सऐप स्टेटस, और मुफ़्त कार्ड मेकर: अपना नाम जोड़ें और शेयर करें। {YEAR} में {nm}: {o["date"][1].split(" (")[0].split(":")[0]}।',
             f'{nm}-র {n}টি নতুন শুভেচ্ছা — পরিবার, বন্ধু, শিক্ষক আর গ্রাহকদের জন্য, হোয়াটসঅ্যাপ স্ট্যাটাস, আর বিনামূল্যে কার্ড মেকার: নিজের নাম দিয়ে শেয়ার করুন। {YEAR}-এ {nm}: {o["date"][2].split(" (")[0].split(":")[0]}।')
    if not ev: title, desc = title0, desc0
    basis = (L(lang, 'Wishes written for Nivesguru', 'शुभकामनाएं Nivesguru के लिए लिखी गईं', 'শুভেচ্ছাগুলো Nivesguru-র জন্য লেখা') if ev else
             L(lang, 'Date as given by most calendars; check your local panchang', 'तारीख़ ज़्यादातर पंचांगों के अनुसार; स्थानीय पंचांग देख लें', 'তারিখ বেশিরভাগ পঞ্জিকা অনুযায়ী; স্থানীয় পঞ্জিকা দেখে নিন'))
    return dict(lang=lang, alternates=ALL, slug=o['slug'], image=SITE + 'res/meta/' + o['slug'] + '.png', title=title, description=desc,
                app_name=o['h1'][i], h1=o['h1'][i] + ('' if ev else f' {YEAR}'), crumb=o['h1'][i],
                tagline=L(lang, f'{n} wishes · copy or make a card with your name · free', f'{n} शुभकामनाएं · कॉपी करें या अपने नाम का कार्ड बनाएं · मुफ़्त', f'{n}টি শুভেচ্ছা · কপি করুন বা নিজের নামে কার্ড বানান · বিনামূল্যে'),
                basis=basis + f' · <a href="{pre}editorial-policy">{x["policy"]}</a>',
                form='', result='', script='', app_html=app, extra_head=CSS, scripts=['/assets/js/wish-card.js'], defer=True,
                content=content, faqs=o['faqs'][lang])


MONTHS = {'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
          'hi': ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'],
          'bn': ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর']}
COMING = {'en': 'Dates for lunar festivals move every year; we update this calendar before each new year.',
          'hi': 'चंद्र तिथि वाले त्योहारों की तारीख़ हर साल बदलती है; हम हर नए साल से पहले यह कैलेंडर अपडेट करते हैं।',
          'bn': 'তিথি-নির্ভর উৎসবের তারিখ প্রতি বছর বদলায়; প্রতি নতুন বছরের আগে আমরা এই ক্যালেন্ডার আপডেট করি।'}


def hub(lang):
    i = ALL.index(lang); pre = '' if lang == 'en' else f'/{lang}/'
    x = EXTRA_UI[lang]
    groups = {}
    for o in O.values():
        groups.setdefault((int(o['iso'][:4]), int(o['iso'][5:7])), []).append(o)
    SHORT = {'en': [m[:3] for m in MONTHS['en']], 'hi': MONTHS['hi'], 'bn': MONTHS['bn']}
    cards, jump = '', ''
    if EVER:
        jump += f'<a class="ng-chip" href="#anyday">{ANYDAY[lang]}</a>'
        cards += f'                        <h2 class="wh-m" id="anyday">{L(lang, "Any day of the year", "साल के किसी भी दिन", "বছরের যেকোনো দিন")}</h2>\n                        <ul class="wh-grid">\n'
        for o in EVER.values():
            p0 = o['palettes'][0]
            cards += (f'                            <li><a class="wh-card" href="{pre}{o["slug"]}">'
                      f'<span class="wh-dot" style="background:linear-gradient(135deg,{p0[0]},{p0[1]})">✦</span>'
                      f'<span><b>{esc(o["h1"][i])}</b><span class="wh-d">{esc(o["date"][i])}</span></span></a></li>\n')
        cards += '                        </ul>\n'
    for (y, m), os_ in groups.items():
        gid = f'm{y}-{m:02d}'
        jump += f'<a class="ng-chip" href="#{gid}">{SHORT[lang][m - 1]}</a>'
        cards += f'                        <h2 class="wh-m" id="{gid}">{MONTHS[lang][m - 1]} {y}</h2>\n                        <ul class="wh-grid">\n'
        for o in os_:
            p0 = o['palettes'][0]
            cards += (f'                            <li><a class="wh-card" href="{pre}{o["slug"]}" data-iso="{o["iso"]}">'
                      f'<span class="wh-dot" style="background:linear-gradient(135deg,{p0[0]},{p0[1]})">{int(o["iso"][8:10])}<small>{SHORT[lang][m - 1][:3] if lang == "en" else ""}</small></span>'
                      f'<span><b>{esc(o["h1"][i])}</b><span class="wh-d">{esc(o["date"][i])}</span></span></a></li>\n')
        cards += '                        </ul>\n'
    nav_label = L(lang, 'Jump to month', 'महीने पर जाएं', 'মাসে যান')
    t = L(lang, 'Festival Wishes and Cards', 'त्योहारों की शुभकामनाएं और कार्ड', 'উৎসবের শুভেচ্ছা আর কার্ড')
    intro = L(lang, 'Original wishes for every big day of the year, in English, Hindi and Bengali, with a free card maker that puts your name on a card you can share.',
              'साल के हर बड़े दिन के लिए नई शुभकामनाएं, हिंदी, अंग्रेज़ी और बांग्ला में — साथ में मुफ़्त कार्ड मेकर, जो आपके नाम वाला कार्ड बनाता है।',
              'বছরের প্রতিটা বড় দিনের জন্য নতুন শুভেচ্ছা, বাংলা, হিন্দি আর ইংরেজিতে — সঙ্গে বিনামূল্যে কার্ড মেকার, যা আপনার নামে কার্ড বানায়।')
    app = f'''                        <p class="wh-lead">{intro}</p>
                        <nav class="wh-jump" aria-label="{nav_label}">{jump}</nav>
                        <p class="mb-3"><a class="btn btn-outline-primary rounded-pill px-4" href="/{ics_path('festivals', lang)}" download>{ICON['cal']}{x['ics_all']}</a></p>
                        <div class="wh-next" id="whNext" hidden><h2><i></i>{x['upnext']}</h2><ul class="wh-grid"></ul></div>
{cards}                        <p class="small text-body-secondary mt-4">{COMING[lang]}</p>
                        <script>
                        (function () {{
                            var t = new Date(); t.setHours(0, 0, 0, 0); var up = [];
                            document.querySelectorAll('.wh-card[data-iso]').forEach(function (a) {{
                                var d = new Date(a.dataset.iso + 'T00:00:00');
                                if (d < t) a.classList.add('is-past'); else if (up.length < 3) up.push(a);
                            }});
                            if (!up.length) return;
                            var box = document.getElementById('whNext'), ul = box.querySelector('ul');
                            up.forEach(function (a) {{ var li = document.createElement('li'); var c = a.cloneNode(true); c.removeAttribute('data-iso'); li.appendChild(c); ul.appendChild(li); }});
                            box.hidden = false;
                        }})();
                        </script>'''
    content = f'''                    <h2>{L(lang, 'Money tips for every festival', 'हर त्योहार के साथ पैसे की एक काम की बात', 'প্রতিটা উৎসবের সঙ্গে টাকার একটা কাজের কথা')}</h2>
                    <p>{L(lang, 'Each wish page also has one practical money tip linked to a free calculator: a SIP for a fresh start at New Year, tax planning before 31 March around Holi, gold choices on Akshaya Tritiya and Dhanteras, and where to put a Puja or Diwali bonus.',
                         'हर शुभकामना पेज पर पैसे की एक काम की बात भी है, जो एक मुफ़्त कैलकुलेटर से जुड़ी है: नए साल पर SIP की शुरुआत, होली के आसपास 31 मार्च से पहले टैक्स प्लानिंग, अक्षय तृतीया और धनतेरस पर सोने के विकल्प, और दिवाली बोनस कहां लगाएं।',
                         'প্রতিটা শুভেচ্ছার পাতায় টাকার একটা কাজের কথাও আছে, একটা বিনামূল্যের ক্যালকুলেটরের সঙ্গে: নতুন বছরে SIP শুরু, দোলের আশেপাশে 31 মার্চের আগে কর পরিকল্পনা, অক্ষয় তৃতীয়া আর ধনতেরাসে সোনার বিকল্প, আর পুজোর বোনাস কোথায় রাখবেন।')}</p>
                    <p><a href="{pre or '/'}money-hub">{L(lang, 'Family Money Hub', 'फ़ैमिली मनी हब', 'ফ্যামিলি মানি হাব')}</a> · <a href="{pre}sip-mutual-fund-calculators">{L(lang, 'SIP calculators', 'SIP कैलकुलेटर', 'SIP ক্যালকুলেটর')}</a> · <a href="{pre}tax-calculators">{L(lang, 'Tax calculators', 'टैक्स कैलकुलेटर', 'কর ক্যালকুলেটর')}</a></p>
'''
    faqs = [(L(lang, 'Are the wishes and cards free to use?', 'क्या शुभकामनाएं और कार्ड मुफ़्त हैं?', 'শুভেচ্ছা আর কার্ড কি বিনামূল্যে?'),
             L(lang, 'Yes. Copy any wish or make a card with your name and share it anywhere. Cards are made in your browser and nothing you type is uploaded.',
               'हां। कोई भी शुभकामना कॉपी करें या अपने नाम का कार्ड बनाकर कहीं भी शेयर करें। कार्ड आपके ब्राउज़र में बनते हैं और आप जो लिखते हैं वह अपलोड नहीं होता।',
               'হ্যাঁ। যেকোনো শুভেচ্ছা কপি করুন বা নিজের নামে কার্ড বানিয়ে যেখানে খুশি শেয়ার করুন। কার্ড তৈরি হয় আপনার ব্রাউজারে, আপনি যা লেখেন তা আপলোড হয় না।'))]
    return dict(lang=lang, alternates=ALL, slug='wishes', image=SITE + 'res/meta/wishes.png',
                title=L(lang, f'Festival Wishes Calendar {YEAR}: Wishes in English, Hindi & Bengali + Free Card Maker | Nivesguru', f'त्योहारों की शुभकामनाएं {YEAR}: पूरे साल का कैलेंडर, संदेश और मुफ़्त कार्ड मेकर | Nivesguru', f'উৎসবের শুভেচ্ছা {YEAR}: সারা বছরের ক্যালেন্ডার, বার্তা আর বিনামূল্যে কার্ড | Nivesguru'),
                description=intro, app_name=t, h1=t, crumb=t,
                tagline=L(lang, f'{len(O)} festivals and days · whole-year calendar · free card maker', f'{len(O)} त्योहार और ख़ास दिन · पूरे साल का कैलेंडर · मुफ़्त कार्ड मेकर', f'{len(O)}টি উৎসব ও বিশেষ দিন · সারা বছরের ক্যালেন্ডার · বিনামূল্যে কার্ড মেকার'),
                basis=L(lang, f'Dates for {YEAR}', f'{YEAR} की तारीख़ें', f'{YEAR}-এর তারিখ'),
                form='', result='', script='', app_html=app, extra_head=HUB_CSS, content=content, faqs=faqs)


def drop_webapp(lang, slug):
    """Wish pages are articles, not apps: remove the generic WebApplication block."""
    f = os.path.join(REPO, (slug if lang == 'en' else f'{lang}/{slug}') + '.html')
    h = open(f, encoding='utf-8').read()
    h2, k = re.subn(r'\s*<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "WebApplication".*?\n\s*\}\s*</script>', '', h, count=1, flags=re.S)
    assert k == 1, f
    open(f, 'w', encoding='utf-8').write(h2)


if __name__ == '__main__':
    for lang in ALL:
        for k in list(O) + list(EVER):
            p = occ_page(k, lang); page(p); drop_webapp(lang, p['slug']); print('built', lang, p['slug'])
        p = hub(lang); page(p); drop_webapp(lang, 'wishes'); print('built', lang, 'wishes')
        pre = '' if lang == 'en' else lang + '/'
        add_ld(lang, 'wishes', {'@context': 'https://schema.org', '@type': 'ItemList', 'name': p['h1'], 'numberOfItems': len(O),
                                'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'url': SITE + pre + o['slug'], 'name': o['h1'][ALL.index(lang)]}
                                                    for n, o in enumerate(O.values())]})
    write_ics(); print('wrote calendar files')
