"""Dhanteras, Diwali, World Savings Day, Bhai Dooj, Chhath Puja and Children's Day."""
from wish_helpers import YEAR, inr, sip_fv
O = {}

DHAN_SIP = sip_fv(1000, 12, 15)    # Dhanteras: ₹1,000 a month for 15 years
BONUS_SIP = sip_fv(2000, 12, 10)   # Diwali bonus: ₹2,000 a month for 10 years
SAVE_SIP = sip_fv(1000, 12, 20)    # World Savings Day: ₹1,000 a month for 20 years
SIB_SIP = sip_fv(1000, 12, 10)     # Bhai Dooj: ₹1,000 a month for 10 years
EDU_SIP = sip_fv(2500, 12, 15)     # Children's Day: ₹2,500 a month for 15 years

CARD_FAQ = {
    'en': ('Can I make a card with my name on it?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made right in your browser.'),
    'hi': ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।'),
    'bn': ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরে কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।'),
}

# ---------------------------------------------------------------- Dhanteras
O['dhanteras'] = dict(
    slug='dhanteras-wishes', motif='diya', iso=f'{YEAR}-10-27',
    palettes=[['#7c2d12', '#b45309', '#ffffff', '#fde68a'], ['#4c1d95', '#7e22ce', '#ffffff', '#fcd34d'], ['#064e3b', '#047857', '#ffffff', '#fbbf24']],
    name=('Dhanteras', 'धनतेरस', 'ধনতেরাস'),
    card=('Happy Dhanteras', 'धनतेरस की हार्दिक शुभकामनाएं', 'শুভ ধনতেরাস'),
    h1=('Dhanteras Wishes and What to Buy', 'धनतेरस की शुभकामनाएं और क्या ख़रीदें', 'ধনতেরাসের শুভেচ্ছা ও কী কিনবেন'),
    date=(f'Wednesday, 27 October {YEAR} (Dhantrayodashi; puja timings vary by city, so check a local panchang)',
          f'बुधवार, 27 अक्टूबर {YEAR} (धनत्रयोदशी; पूजा का मुहूर्त शहर के हिसाब से बदलता है, स्थानीय पंचांग देखें)',
          f'বুধবার, 27 অক্টোবর {YEAR} (ধনত্রয়োদশী; পুজোর সময় শহর অনুযায়ী বদলায়, পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Dhanteras wishes', [
            'Happy Dhanteras! May Goddess Lakshmi and Lord Dhanvantari bless your home with health, wealth and peace.',
            'A new diya, a little gold or silver, and a lot of gratitude. Wishing you a bright Dhanteras.',
            'May this Dhanteras bring good health first and good fortune right behind it.',
            'Wishing you a Dhanteras of wise choices, steady savings and a home full of light.',
            'Shubh Dhanteras! May everything you bring home today bring happiness for years.']),
            ('For family', [
            'Maa, Papa, you taught us that real wealth is health, family and honest work. Happy Dhanteras.',
            'To my family: may our home always be full of light, laughter and enough of everything we need. Shubh Dhanteras.',
            'May the shine of new utensils, the glow of diyas and the smell of sweets make our home feel brand new. Happy Dhanteras.']),
            ('For friends', [
            'Happy Dhanteras, friend! May your wallet stay full and your EMIs stay small.',
            'May your savings grow faster than your Diwali shopping list. Happy Dhanteras!',
            'Good health, good luck and good shopping decisions: wishing you all three this Dhanteras.']),
            ('For customers, clients and colleagues', [
            'Wishing you and your family a prosperous Dhanteras and a festive season full of success.',
            'Thank you for your trust this year. May Dhanteras bring growth to your business and joy to your home.',
            'To all our customers: may this Dhanteras open the door to a year of prosperity and peace of mind.']),
            ('Wishes for good health', [
            'Dhanteras is also Dhanvantari Jayanti. May you be blessed with the best wealth of all: good health.',
            'Health first, wealth next. Wishing you and your loved ones a healthy and happy Dhanteras.']),
            ('Dhanteras WhatsApp status', [
            'Light a diya, count your blessings, start a SIP. Happy Dhanteras.',
            'Real dhan: health, family and savings. Shubh Dhanteras.',
            'Buy a little, save a little, share a little. Happy Dhanteras.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'धनतेरस की हार्दिक शुभकामनाएं! मां लक्ष्मी और भगवान धन्वंतरि आपके घर को सेहत, समृद्धि और सुकून से भर दें।',
            'नया दीया, थोड़ा सोना-चांदी और ढेर सारा आभार। आपको शुभ धनतेरस।',
            'इस धनतेरस पहले अच्छी सेहत आए, और उसके पीछे-पीछे ख़ुशहाली। धनतेरस की शुभकामनाएं।',
            'समझदारी भरी ख़रीदारी, लगातार बचत और रोशनी से भरा घर। शुभ धनतेरस!',
            'आज आप जो भी घर लाएं, वह सालों तक ख़ुशियां दे। धनतेरस की बधाई।']),
            ('परिवार के लिए', [
            'मां-पापा, आपने ही सिखाया कि असली धन सेहत, परिवार और ईमानदार मेहनत है। धनतेरस की शुभकामनाएं।',
            'हमारा घर हमेशा रोशनी, हंसी और ज़रूरत की हर चीज़ से भरा रहे। पूरे परिवार को शुभ धनतेरस।',
            'नए बर्तनों की चमक, दीयों की रोशनी और मिठाइयों की ख़ुशबू से घर फिर नया-नया लगे। धनतेरस मुबारक।']),
            ('दोस्तों के लिए', [
            'दोस्त, तुम्हारा बटुआ भरा रहे और EMI हल्की रहे। धनतेरस की शुभकामनाएं!',
            'तुम्हारी बचत तुम्हारी दिवाली शॉपिंग लिस्ट से भी तेज़ बढ़े। हैप्पी धनतेरस!',
            'अच्छी सेहत, अच्छी क़िस्मत और अच्छी ख़रीदारी, तीनों तुम्हारे नाम। शुभ धनतेरस।']),
            ('ग्राहकों और साथियों के लिए', [
            'आपको और आपके परिवार को समृद्ध धनतेरस और सफलता से भरे त्योहारों की शुभकामनाएं।',
            'इस साल आपके भरोसे के लिए धन्यवाद। धनतेरस आपके कारोबार में तरक़्क़ी और घर में ख़ुशियां लाए।',
            'हमारे सभी ग्राहकों को शुभ धनतेरस। आने वाला साल समृद्धि और निश्चिंतता से भरा हो।']),
            ('अच्छी सेहत की शुभकामनाएं', [
            'धनतेरस धन्वंतरि जयंती भी है। आपको सबसे बड़ा धन मिले: अच्छी सेहत।',
            'पहला सुख निरोगी काया। आपको और आपके अपनों को स्वस्थ और ख़ुशहाल धनतेरस की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'दीया जलाएं, आभार जताएं, एक SIP शुरू करें। शुभ धनतेरस।',
            'असली धन: सेहत, परिवार और बचत। धनतेरस की शुभकामनाएं।',
            'थोड़ा ख़रीदें, थोड़ा बचाएं, थोड़ा बांटें। हैप्पी धनतेरस।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ ধনতেরাস! মা লক্ষ্মী আর ধন্বন্তরির আশীর্বাদে আপনার ঘর ভরে উঠুক সুস্বাস্থ্য, সমৃদ্ধি আর শান্তিতে।',
            'নতুন প্রদীপ, একটু সোনা-রুপো আর অনেকটা কৃতজ্ঞতা। ধনতেরাসের আন্তরিক শুভেচ্ছা।',
            'এই ধনতেরাসে আগে আসুক ভালো স্বাস্থ্য, তার পিছু পিছু সৌভাগ্য।',
            'বুঝেশুনে কেনাকাটা, নিয়মিত সঞ্চয় আর আলোয় ভরা ঘর। শুভ ধনতেরাস!',
            'আজ যা ঘরে আনবেন, তা যেন বহু বছর আনন্দ দেয়। ধনতেরাসের শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'মা, বাবা, তোমরাই শিখিয়েছ আসল ধন হলো স্বাস্থ্য, পরিবার আর সৎ পরিশ্রম। শুভ ধনতেরাস।',
            'আমাদের ঘর সবসময় আলো, হাসি আর দরকারের সবকিছুতে ভরা থাকুক। সবাইকে ধনতেরাসের শুভেচ্ছা।',
            'নতুন বাসনের ঝকঝকে ভাব, প্রদীপের শিখা আর মিষ্টির গন্ধে বাড়িটা যেন আবার নতুন হয়ে ওঠে। শুভ ধনতেরাস।']),
            ('বন্ধুদের জন্য', [
            'বন্ধু, তোর মানিব্যাগ ভরা থাকুক আর EMI থাকুক হালকা। শুভ ধনতেরাস!',
            'তোর সঞ্চয় যেন উৎসবের কেনাকাটার লিস্টের চেয়েও তাড়াতাড়ি বাড়ে। ধনতেরাসের শুভেচ্ছা!',
            'ভালো স্বাস্থ্য, ভালো ভাগ্য আর ভালো কেনাকাটা, তিনটেই তোর হোক। শুভ ধনতেরাস।']),
            ('গ্রাহক ও সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে সমৃদ্ধ ধনতেরাস আর সাফল্যে ভরা উৎসবের মরসুমের শুভেচ্ছা।',
            'সারা বছর ভরসা রাখার জন্য ধন্যবাদ। ধনতেরাস আপনার ব্যবসায় উন্নতি আর ঘরে আনন্দ আনুক।',
            'আমাদের সব গ্রাহককে শুভ ধনতেরাস। আগামী বছর হোক সমৃদ্ধি আর নিশ্চিন্তে ভরা।']),
            ('সুস্বাস্থ্যের শুভেচ্ছা', [
            'ধনতেরাস ধন্বন্তরি জয়ন্তীও। আপনি পান সবচেয়ে বড় ধন: সুস্বাস্থ্য।',
            'শরীর ভালো থাকলে সব ভালো। আপনাকে আর আপনার প্রিয়জনদের সুস্থ, আনন্দময় ধনতেরাসের শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'প্রদীপ জ্বালান, কৃতজ্ঞ থাকুন, একটা SIP শুরু করুন। শুভ ধনতেরাস।',
            'আসল ধন: স্বাস্থ্য, পরিবার আর সঞ্চয়। ধনতেরাসের শুভেচ্ছা।',
            'একটু কিনুন, একটু জমান, একটু ভাগ করে নিন। শুভ ধনতেরাস।'])],
    },
    money={
        'en': f'''<h2>What to buy on Dhanteras (without overspending)</h2>
                    <p>Buying something new on Dhanteras is a tradition, not a duty. Buy what you would buy anyway, and if you want the "dhan" to grow, compare the options:</p>
                    <ul>
                        <li><b>Gold coin or jewellery:</b> traditional and physical. Buy hallmarked gold, ask about making charges, and remember that jewellery usually sells back for less than you paid.</li>
                        <li><b>Gold without the locker:</b> gold ETFs and gold mutual funds can be bought in small amounts. No new Sovereign Gold Bonds have been issued since February 2024, but existing SGBs trade on the stock exchange; check what one is worth with the <a href="sgb-calculator">SGB calculator</a>.</li>
                        <li><b>Silver or steel utensils:</b> useful and auspicious. Pick something your kitchen will actually use.</li>
                        <li><b>A modern dhan:</b> start a SIP today. ₹1,000 a month for 15 years grows to about <b>{inr(DHAN_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Try your own numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>धनतेरस पर क्या ख़रीदें (बिना ज़्यादा ख़र्च किए)</h2>
                    <p>धनतेरस पर कुछ नया ख़रीदना परंपरा है, मजबूरी नहीं। वही ख़रीदें जो वैसे भी लेना था, और अगर चाहते हैं कि "धन" बढ़े, तो ये विकल्प देखें:</p>
                    <ul>
                        <li><b>सोने का सिक्का या गहना:</b> पारंपरिक और हाथ में रहने वाला। हॉलमार्क वाला सोना ही लें, मेकिंग चार्ज पूछें, और याद रखें कि गहना बेचने पर आम तौर पर ख़रीद से कम दाम मिलता है।</li>
                        <li><b>बिना लॉकर का सोना:</b> गोल्ड ETF और गोल्ड म्यूचुअल फ़ंड छोटी रकम से भी ख़रीदे जा सकते हैं। फ़रवरी 2024 के बाद कोई नया सॉवरेन गोल्ड बॉन्ड जारी नहीं हुआ है, पर पुराने SGB स्टॉक एक्सचेंज पर ख़रीदे-बेचे जाते हैं; उनकी क़ीमत <a href="/hi/sgb-calculator">SGB कैलकुलेटर</a> में देखें।</li>
                        <li><b>चांदी या स्टील के बर्तन:</b> काम के भी और शुभ भी। वही लें जो रसोई में सच में इस्तेमाल हो।</li>
                        <li><b>आज का धन:</b> आज ही एक SIP शुरू करें। 15 साल तक हर महीने ₹1,000, अनुमानित 12% सालाना पर लगभग <b>{inr(DHAN_SIP)}</b> बन जाते हैं (रिटर्न की गारंटी नहीं है)। अपनी रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                    </ul>''',
        'bn': f'''<h2>ধনতেরাসে কী কিনবেন (বাড়তি খরচ না করে)</h2>
                    <p>ধনতেরাসে নতুন কিছু কেনা রীতি, বাধ্যবাধকতা নয়। যা এমনিতেই কিনতেন তা-ই কিনুন, আর "ধন" বাড়াতে চাইলে বিকল্পগুলো মিলিয়ে দেখুন:</p>
                    <ul>
                        <li><b>সোনার কয়েন বা গয়না:</b> চিরাচরিত, হাতে রাখা যায়। হলমার্ক করা সোনাই কিনুন, মজুরি জেনে নিন, আর মনে রাখুন গয়না বিক্রি করলে সাধারণত কেনা দামের চেয়ে কম পাওয়া যায়।</li>
                        <li><b>লকার ছাড়া সোনা:</b> গোল্ড ETF আর গোল্ড মিউচুয়াল ফান্ড অল্প টাকাতেও কেনা যায়। ফেব্রুয়ারি 2024-এর পর নতুন সভরেন গোল্ড বন্ড আসেনি, তবে পুরোনো SGB স্টক এক্সচেঞ্জে কেনাবেচা হয়; তার মূল্য দেখুন <a href="/bn/sgb-calculator">SGB ক্যালকুলেটরে</a>।</li>
                        <li><b>রুপো বা স্টিলের বাসন:</b> কাজেরও, শুভও। যা রান্নাঘরে সত্যিই কাজে লাগবে, তা-ই কিনুন।</li>
                        <li><b>আজকের ধন:</b> আজই একটা SIP শুরু করুন। 15 বছর ধরে মাসে ₹1,000, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(DHAN_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। নিজের অঙ্ক দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Dhanteras in {YEAR}?', f'Dhanteras is on Wednesday, 27 October {YEAR}, two days before Diwali Lakshmi Puja on Friday, 29 October. It falls on Trayodashi, the thirteenth day of the waning moon in Kartik (Ashwin in the amanta calendar). Puja timings vary by city, so check a local panchang.'),
               ('Why is Dhanteras celebrated?', 'Dhanteras opens the five days of Diwali. Families clean their homes, light diyas and worship Goddess Lakshmi and Lord Kubera. It is also observed as Dhanvantari Jayanti, honouring the god of Ayurveda and health. Buying metal, such as gold, silver or new utensils, is considered auspicious.'),
               ('What should I buy on Dhanteras?', 'Whatever fits your budget. A small gold coin, silver or steel utensils and a new broom are traditional. If you want gold as an investment, gold ETFs or gold funds avoid making charges and storage worries, and existing Sovereign Gold Bonds can be bought on the stock exchange (no new SGBs have been issued since February 2024). Many families now also start a SIP on Dhanteras as a "dhan" that keeps growing.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में धनतेरस कब है?', f'धनतेरस बुधवार, 27 अक्टूबर {YEAR} को है, यानी शुक्रवार 29 अक्टूबर की दिवाली लक्ष्मी पूजा से दो दिन पहले। यह कार्तिक कृष्ण त्रयोदशी (अमांत पंचांग में आश्विन) को पड़ती है। पूजा का मुहूर्त शहर के हिसाब से बदलता है, स्थानीय पंचांग देखें।'),
               ('धनतेरस क्यों मनाते हैं?', 'धनतेरस से दिवाली के पांच दिन शुरू होते हैं। लोग घर साफ़ करते हैं, दीये जलाते हैं और मां लक्ष्मी व कुबेर की पूजा करते हैं। इसे धन्वंतरि जयंती के रूप में भी मनाया जाता है, जो आयुर्वेद और आरोग्य के देवता हैं। इस दिन सोना, चांदी या नए बर्तन ख़रीदना शुभ माना जाता है।'),
               ('धनतेरस पर क्या ख़रीदना चाहिए?', 'जो आपके बजट में हो। छोटा सोने का सिक्का, चांदी या स्टील के बर्तन और नई झाड़ू पारंपरिक हैं। निवेश के लिए सोना चाहिए तो गोल्ड ETF या गोल्ड फ़ंड में मेकिंग चार्ज और रखने की चिंता नहीं होती, और पुराने सॉवरेन गोल्ड बॉन्ड स्टॉक एक्सचेंज पर ख़रीदे जा सकते हैं (फ़रवरी 2024 के बाद नए SGB जारी नहीं हुए)। कई परिवार अब धनतेरस पर SIP भी शुरू करते हैं, ऐसा धन जो बढ़ता रहे।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে ধনতেরাস কবে?', f'ধনতেরাস বুধবার, 27 অক্টোবর {YEAR}, শুক্রবার 29 অক্টোবরের দীপাবলির দু-দিন আগে। কার্তিক কৃষ্ণা ত্রয়োদশীতে (অমান্ত পঞ্জিকায় আশ্বিন) এটি পড়ে। পুজোর সময় শহর অনুযায়ী বদলায়, তাই পঞ্জিকা দেখে নিন।'),
               ('ধনতেরাস কেন পালন করা হয়?', 'ধনতেরাস দিয়েই দীপাবলির পাঁচ দিনের উৎসব শুরু হয়। ঘর পরিষ্কার করে প্রদীপ জ্বালানো হয়, মা লক্ষ্মী ও কুবেরের পুজো হয়। দিনটি ধন্বন্তরি জয়ন্তী হিসেবেও পালিত হয়, যিনি আয়ুর্বেদ ও আরোগ্যের দেবতা। এদিন সোনা, রুপো বা নতুন বাসন কেনা শুভ বলে ধরা হয়।'),
               ('ধনতেরাসে কী কেনা উচিত?', 'যা আপনার বাজেটে আঁটে। ছোট সোনার কয়েন, রুপো বা স্টিলের বাসন আর নতুন ঝাঁটা চিরাচরিত। বিনিয়োগ হিসেবে সোনা চাইলে গোল্ড ETF বা গোল্ড ফান্ডে মজুরি বা রাখার ঝামেলা নেই, আর পুরোনো সভরেন গোল্ড বন্ড স্টক এক্সচেঞ্জে কেনা যায় (ফেব্রুয়ারি 2024-এর পর নতুন SGB আসেনি)। অনেক পরিবার এখন ধনতেরাসে একটা SIP-ও শুরু করেন, এমন ধন যা বাড়তেই থাকে।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- Diwali
O['diwali'] = dict(
    slug='diwali-wishes', motif='diya', iso=f'{YEAR}-10-29',
    palettes=[['#7c2d12', '#c2410c', '#ffffff', '#fde047'], ['#3b0764', '#6d28d9', '#ffffff', '#fbbf24'], ['#881337', '#be123c', '#ffffff', '#fcd34d']],
    name=('Diwali', 'दिवाली', 'দীপাবলি'),
    card=('Happy Diwali', 'शुभ दीपावली', 'শুভ দীপাবলি'),
    h1=('Diwali Wishes', 'दिवाली की शुभकामनाएं', 'দীপাবলি ও কালীপুজোর শুভেচ্ছা'),
    date=(f'Friday, 29 October {YEAR}: Lakshmi Puja (Dhanteras 27 October, Bhai Dooj 31 October; Tamil Nadu marks Deepavali on 28 October)',
          f'शुक्रवार, 29 अक्टूबर {YEAR}: लक्ष्मी पूजा (धनतेरस 27 अक्टूबर, भाई दूज 31 अक्टूबर)',
          f'দীপাবলি শুক্রবার, 29 অক্টোবর {YEAR}; কালীপুজো অমাবস্যার রাতে, বেশিরভাগ পঞ্জিকায় বৃহস্পতিবার 28 অক্টোবর রাতে, কিছুতে 29 অক্টোবর (পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Diwali wishes', [
            'Happy Diwali! May every diya you light today bring a little more peace, health and happiness into your home.',
            'Wishing you a Diwali full of light, laughter, sweets and the people you love most.',
            'May Goddess Lakshmi bless your home with prosperity and your heart with contentment. Happy Diwali.',
            'Let the lights outside remind us to keep the light inside burning too. Shubh Deepavali.',
            'May this Diwali chase away every shadow and begin your best year yet.']),
            ('For family', [
            'To my family: you are the brightest light in my life. Happy Diwali to all of us under one roof.',
            'Maa, Papa, the rangoli, the diyas and your blessings are what make Diwali feel like Diwali. Thank you, and Happy Diwali.',
            'May our home always smell of ghee, fresh marigolds and homemade sweets. Happy Diwali, family!']),
            ('For friends', [
            'Happy Diwali, friend! May your plate stay full of sweets and your phone full of good news.',
            "Here's to card games, late-night chats and friends you will never outgrow. Happy Diwali!",
            "May your Diwali be as bright as your smile and as sweet as the kaju katli you refuse to share."]),
            ('For colleagues', [
            'Wishing you and your family a happy, safe and prosperous Diwali. Enjoy the well-earned break!',
            'To the team that makes every deadline feel lighter: Happy Diwali. See you refreshed after the holidays.']),
            ('For your boss', [
            'Thank you for your guidance and trust this year. Wishing you and your family a very happy Diwali.',
            'May this Diwali bring you good health, continued success and some unhurried time with your family.']),
            ('For employees and your team', [
            'Thank you for everything you put in this year. Wishing you and your family a joyful and prosperous Diwali.',
            'Our growth is built on your hard work. May this Diwali bring your home rest, joy and good fortune.']),
            ('For customers and business partners', [
            'Thank you for choosing us this year. Wishing you and your family a bright and prosperous Diwali.',
            'Shubh Labh! Wishing all our customers and partners a Diwali of good health and good business.',
            'New account books, new hopes. May the year ahead bring growth to your business and peace to your home.']),
            ('For family far away', [
            'Miles apart, but the same diyas and the same prayers. Happy Diwali from far away; see you soon.',
            'Video calls cannot pass the sweets, but they carry all the love. Happy Diwali to everyone back home.']),
            ('Diwali WhatsApp status', [
            'Diyas lit. Hearts full. Happy Diwali.',
            'Light inside, light outside. Shubh Deepavali.',
            'Spend some, save some, share some. Happy Diwali.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'दीपावली की हार्दिक शुभकामनाएं! आज जलाया हर दीया आपके घर में थोड़ा और सुकून, सेहत और ख़ुशी लाए।',
            'रोशनी, हंसी, मिठाइयां और अपनों का साथ। आपको दिवाली की ढेर सारी शुभकामनाएं।',
            'मां लक्ष्मी आपके घर को समृद्धि से और मन को संतोष से भर दें। शुभ दीपावली।',
            'बाहर के दीये याद दिलाएं कि मन का दीया भी जलता रहे। दिवाली मुबारक।',
            'यह दिवाली हर अंधेरा मिटाए और आपके सबसे अच्छे साल की शुरुआत करे।']),
            ('परिवार के लिए', [
            'मेरे परिवार को: मेरी ज़िंदगी की सबसे प्यारी रोशनी आप सब हैं। एक छत के नीचे सबको दिवाली मुबारक।',
            'मां-पापा, रंगोली, दीये और आपका आशीर्वाद, यही तो दिवाली है। धन्यवाद, और शुभ दीपावली।',
            'हमारे घर में हमेशा घी, गेंदे के फूलों और घर की बनी मिठाइयों की ख़ुशबू रहे। परिवार को दिवाली की शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'दोस्त, तुम्हारी थाली मिठाइयों से और फ़ोन अच्छी ख़बरों से भरा रहे। हैप्पी दिवाली!',
            'ताश की बाज़ी, देर रात तक गपशप और वो दोस्त जो कभी पुराने नहीं होते। दिवाली मुबारक, यारों!',
            'तुम्हारी दिवाली तुम्हारी मुस्कान जितनी चमकीली और उस काजू कतली जितनी मीठी हो जो तुम किसी से नहीं बांटते।']),
            ('साथियों के लिए', [
            'आपको और आपके परिवार को ख़ुशहाल, सुरक्षित और समृद्ध दिवाली की शुभकामनाएं। छुट्टियों का पूरा आनंद लें!',
            'उस टीम को जो हर डेडलाइन आसान बना देती है: दिवाली मुबारक। छुट्टियों के बाद तरोताज़ा होकर मिलते हैं।']),
            ('बॉस के लिए', [
            'इस साल आपके मार्गदर्शन और भरोसे के लिए धन्यवाद। आपको और आपके परिवार को दीपावली की हार्दिक शुभकामनाएं।',
            'यह दिवाली आपके लिए अच्छी सेहत, लगातार सफलता और परिवार के साथ सुकून के कुछ पल लाए।']),
            ('कर्मचारियों और टीम के लिए', [
            'इस साल आपकी हर मेहनत के लिए धन्यवाद। आपको और आपके परिवार को ख़ुशियों और समृद्धि भरी दिवाली की शुभकामनाएं।',
            'हमारी तरक़्क़ी आपकी मेहनत से है। यह दिवाली आपके घर में आराम, ख़ुशी और सौभाग्य लाए।']),
            ('ग्राहकों और व्यापार के लिए', [
            'इस साल हमें चुनने के लिए धन्यवाद। आपको और आपके परिवार को रोशन और समृद्ध दिवाली की शुभकामनाएं।',
            'शुभ लाभ! हमारे सभी ग्राहकों और साझेदारों को अच्छी सेहत और अच्छे कारोबार वाली दिवाली की शुभकामनाएं।',
            'नए बही-खाते, नई उम्मीदें। आने वाला साल आपके कारोबार में तरक़्क़ी और घर में शांति लाए।']),
            ('दूर बसे परिवार के लिए', [
            'मीलों दूर हैं, पर दीये वही हैं, दुआएं वही हैं। परदेस से दिवाली मुबारक, जल्दी मिलेंगे।',
            'वीडियो कॉल पर मिठाई नहीं पहुंचती, पर प्यार ज़रूर पहुंचता है। घर पर सबको हैप्पी दिवाली।']),
            ('व्हाट्सऐप स्टेटस', [
            'दीये जले, दिल खिले। शुभ दीपावली।',
            'भीतर भी रोशनी, बाहर भी रोशनी। दिवाली मुबारक।',
            'थोड़ा ख़र्च, थोड़ी बचत, थोड़ा बांटना। हैप्पी दिवाली।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ দীপাবলি! আজ জ্বালানো প্রতিটা প্রদীপ আপনার ঘরে আনুক আরও একটু শান্তি, সুস্বাস্থ্য আর আনন্দ।',
            'আলো, হাসি, মিষ্টি আর প্রিয় মানুষদের সঙ্গ। দীপাবলির অনেক অনেক শুভেচ্ছা।',
            'মা কালীর আশীর্বাদে দূর হোক সব অন্ধকার আর ভয়। শুভ কালীপুজো ও শুভ দীপাবলি।',
            'বাইরের প্রদীপগুলো মনে করিয়ে দিক, মনের প্রদীপটাও যেন জ্বলতে থাকে। শুভ দীপাবলি।',
            'এই দীপাবলি মুছে দিক সব অন্ধকার, শুরু হোক আপনার সেরা বছর।']),
            ('পরিবারের জন্য', [
            'আমার পরিবারকে: আমার জীবনের সবচেয়ে উজ্জ্বল আলো তোমরাই। এক ছাদের নিচে সবাইকে শুভ দীপাবলি।',
            'মা, বাবা, ছাদের কার্নিশে সারি সারি প্রদীপ আর তোমাদের আশীর্বাদ, এটাই তো আমাদের দীপাবলি। ভালো থেকো।',
            'চোদ্দো প্রদীপ থেকে কালীপুজোর রাত, প্রতিটা আলো আমাদের পরিবারকে আরও কাছে আনুক। শুভ দীপাবলি।']),
            ('বন্ধুদের জন্য', [
            'বন্ধু, তোর প্লেট ভরা থাকুক মিষ্টিতে আর ফোন ভরা থাকুক ভালো খবরে। শুভ দীপাবলি!',
            'রাত জেগে প্যান্ডেলে প্যান্ডেলে ঘোরা, জমাটি আড্ডা আর সেই বন্ধুরা যারা কখনো পুরোনো হয় না। শুভ কালীপুজো!',
            'তোর দীপাবলি হোক তোর হাসির মতো উজ্জ্বল আর নলেন গুড়ের সন্দেশের মতো মিষ্টি।']),
            ('সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে আনন্দময়, নিরাপদ আর সমৃদ্ধ দীপাবলির শুভেচ্ছা। ছুটিটা দারুণ কাটুক!',
            'যে টিম প্রতিটা ডেডলাইন হালকা করে দেয়, তাদের সবাইকে শুভ দীপাবলি। ছুটির পর তরতাজা হয়ে দেখা হবে।']),
            ('বসের জন্য', [
            'এই বছর আপনার পরামর্শ আর ভরসার জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে দীপাবলির আন্তরিক শুভেচ্ছা।',
            'এই দীপাবলি আপনার জন্য আনুক সুস্বাস্থ্য, আরও সাফল্য আর পরিবারের সঙ্গে কিছু নিশ্চিন্ত সময়।']),
            ('কর্মী ও টিমের জন্য', [
            'সারা বছরের পরিশ্রমের জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে আনন্দ আর সমৃদ্ধিতে ভরা দীপাবলির শুভেচ্ছা।',
            'আমাদের এগিয়ে চলা আপনাদের পরিশ্রমেই। এই দীপাবলি আপনার ঘরে আনুক বিশ্রাম, আনন্দ আর সৌভাগ্য।']),
            ('গ্রাহক ও ব্যবসার জন্য', [
            'এই বছর আমাদের বেছে নেওয়ার জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে আলোয় ভরা, সমৃদ্ধ দীপাবলির শুভেচ্ছা।',
            'শুভ লাভ! আমাদের সব গ্রাহক ও সহযোগীকে সুস্বাস্থ্য আর ভালো ব্যবসার দীপাবলির শুভেচ্ছা।',
            'আগামী বছর আপনার ব্যবসায় আনুক উন্নতি আর ঘরে শান্তি। শুভ দীপাবলি ও শুভ কালীপুজো।']),
            ('দূরে থাকা পরিবারের জন্য', [
            'অনেক দূরে আছি, কিন্তু প্রদীপ সেই একই, প্রার্থনাও এক। দূর থেকে শুভ দীপাবলি, খুব শিগগিরই দেখা হবে।',
            'ভিডিও কলে মিষ্টি পৌঁছয় না, ভালোবাসা ঠিকই পৌঁছয়। বাড়ির সবাইকে শুভ দীপাবলি।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'প্রদীপ জ্বলুক, মন ভরুক। শুভ দীপাবলি।',
            'ভেতরেও আলো, বাইরেও আলো। শুভ কালীপুজো।',
            'একটু খরচ, একটু সঞ্চয়, একটু ভাগ করে নেওয়া। শুভ দীপাবলি।'])],
    },
    money={
        'en': f'''<h2>Your Diwali bonus: spend, save, invest</h2>
                    <p>A bonus disappears fastest when there is no plan for it. A simple split works for most families: say half to spend, a quarter to save and a quarter to invest. On a ₹40,000 bonus that is ₹20,000 for the festival, ₹10,000 for savings and ₹10,000 to invest.</p>
                    <ul>
                        <li><b>Spend</b> the first part on gifts, sweets and travel, without guilt, because it was planned.</li>
                        <li><b>Save</b> the next part: top up your emergency fund or start a recurring deposit; see the maturity amount in the <a href="rd-calculator">RD calculator</a>.</li>
                        <li><b>Invest</b> the rest, and let it be the first step of a monthly habit. A ₹2,000 a month SIP for 10 years grows to about <b>{inr(BONUS_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Try it in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>, or invest the amount at once with the <a href="lumpsum-calculator-online">lumpsum calculator</a>.</li>
                        <li>Carrying credit card or personal loan dues? Paying them down first is often the best return you can get.</li>
                    </ul>''',
        'hi': f'''<h2>दिवाली बोनस: ख़र्च, बचत और निवेश</h2>
                    <p>बिना योजना के बोनस सबसे जल्दी उड़ता है। ज़्यादातर परिवारों के लिए एक आसान बंटवारा काम करता है: आधा ख़र्च, चौथाई बचत और चौथाई निवेश। ₹40,000 के बोनस में ₹20,000 त्योहार के लिए, ₹10,000 बचत के लिए और ₹10,000 निवेश के लिए।</p>
                    <ul>
                        <li><b>ख़र्च:</b> पहला हिस्सा तोहफ़ों, मिठाइयों और सफ़र पर बेझिझक ख़र्च करें, क्योंकि यह पहले से तय था।</li>
                        <li><b>बचत:</b> अगला हिस्सा इमरजेंसी फ़ंड में डालें या RD शुरू करें; मैच्योरिटी रकम <a href="/hi/rd-calculator">RD कैलकुलेटर</a> में देखें।</li>
                        <li><b>निवेश:</b> बाक़ी हिस्से से हर महीने की आदत शुरू करें। 10 साल तक हर महीने ₹2,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(BONUS_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें, या एक साथ निवेश के लिए <a href="/hi/lumpsum-calculator-online">लंपसम कैलकुलेटर</a> आज़माएं।</li>
                        <li>क्रेडिट कार्ड या पर्सनल लोन बकाया है? पहले उसे चुकाना अक्सर सबसे अच्छा रिटर्न होता है।</li>
                    </ul>''',
        'bn': f'''<h2>পুজোর বোনাস: খরচ, সঞ্চয়, বিনিয়োগ</h2>
                    <p>পরিকল্পনা না থাকলে বোনাস সবচেয়ে তাড়াতাড়ি ফুরোয়। বেশিরভাগ পরিবারের জন্য একটা সহজ ভাগ কাজ করে: অর্ধেক খরচ, এক-চতুর্থাংশ সঞ্চয়, এক-চতুর্থাংশ বিনিয়োগ। ₹40,000 বোনাসে ₹20,000 উৎসবের জন্য, ₹10,000 সঞ্চয়ে আর ₹10,000 বিনিয়োগে।</p>
                    <ul>
                        <li><b>খরচ:</b> প্রথম ভাগটা উপহার, মিষ্টি আর বেড়ানোয় নিশ্চিন্তে খরচ করুন, কারণ এটা আগেই ঠিক করা ছিল।</li>
                        <li><b>সঞ্চয়:</b> পরের ভাগটা ইমার্জেন্সি ফান্ডে রাখুন বা RD শুরু করুন; মেয়াদ শেষের অঙ্ক দেখুন <a href="/bn/rd-calculator">RD ক্যালকুলেটরে</a>।</li>
                        <li><b>বিনিয়োগ:</b> বাকিটা দিয়ে মাসিক অভ্যেস শুরু করুন। 10 বছর ধরে মাসে ₹2,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(BONUS_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>, বা একবারে বিনিয়োগের জন্য <a href="/bn/lumpsum-calculator-online">লামসাম ক্যালকুলেটর</a>।</li>
                        <li>ক্রেডিট কার্ড বা পার্সোনাল লোনের বকেয়া আছে? আগে সেটা মেটানোই প্রায়ই সবচেয়ে ভালো রিটার্ন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Diwali in {YEAR}?', f'Diwali Lakshmi Puja is on Friday, 29 October {YEAR}. The five days run from Dhanteras on Wednesday, 27 October to Bhai Dooj on Sunday, 31 October. Some states, such as Tamil Nadu, celebrate Deepavali on Naraka Chaturdashi, 28 October.'),
               ('Why is Diwali celebrated?', 'Diwali, the festival of lights, celebrates the victory of light over darkness. In much of north India it marks Lord Rama\'s return to Ayodhya, and homes worship Goddess Lakshmi for prosperity. In Bengal, Odisha and Assam the same new-moon night is Kali Puja. Jains mark the nirvana of Lord Mahavira, and Sikhs celebrate Bandi Chhor Divas.'),
               ('What is a thoughtful Diwali gift?', 'Something that lasts beyond the festival: a SIP or RD started in someone\'s name, a health insurance policy for parents, or a useful item for the home. Add a personal card made on this page.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में दिवाली कब है?', f'दिवाली लक्ष्मी पूजा शुक्रवार, 29 अक्टूबर {YEAR} को है। पांच दिन का पर्व बुधवार 27 अक्टूबर (धनतेरस) से रविवार 31 अक्टूबर (भाई दूज) तक चलेगा। तमिलनाडु जैसे कुछ राज्यों में दीपावली नरक चतुर्दशी, 28 अक्टूबर को मनाई जाती है।'),
               ('दिवाली क्यों मनाते हैं?', 'दिवाली रोशनी का पर्व है, अंधकार पर प्रकाश की जीत। उत्तर भारत में यह भगवान राम के अयोध्या लौटने की याद में मनाई जाती है और घरों में मां लक्ष्मी की पूजा होती है। बंगाल, ओडिशा और असम में इसी अमावस्या की रात काली पूजा होती है। जैन समुदाय इस दिन भगवान महावीर का निर्वाण दिवस और सिख समुदाय बंदी छोड़ दिवस मनाता है।'),
               ('दिवाली पर अच्छा तोहफ़ा क्या है?', 'जो त्योहार के बाद भी काम आए: किसी के नाम पर शुरू की गई SIP या RD, माता-पिता के लिए हेल्थ इंश्योरेंस, या घर की कोई काम की चीज़। साथ में इस पेज से बना कार्ड भेजें।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে দীপাবলি কবে?', f'দীপাবলি শুক্রবার, 29 অক্টোবর {YEAR}। পাঁচ দিনের উৎসব চলবে বুধবার 27 অক্টোবর (ধনতেরাস) থেকে রবিবার 31 অক্টোবর (ভাইফোঁটা / ভাই দুজ) পর্যন্ত।'),
               (f'{YEAR} সালে কালীপুজো কবে?', 'কালীপুজো হয় কার্তিক অমাবস্যার রাতে, সাধারণত দীপাবলির রাতেই। 2027-এ বেশিরভাগ পঞ্জিকা অনুযায়ী নিশিপুজো বৃহস্পতিবার, 28 অক্টোবর রাতে, তবে কিছু তালিকায় 29 অক্টোবর দেওয়া আছে। আগের দিন ভূত চতুর্দশীতে চোদ্দো প্রদীপ জ্বালানো হয়। নিজের পঞ্জিকা দেখে নিন।'),
               ('দীপাবলি কেন পালন করা হয়?', 'দীপাবলি আলোর উৎসব, অন্ধকারের ওপর আলোর জয়। উত্তর ভারতে এটি রামচন্দ্রের অযোধ্যায় ফেরার স্মরণে পালিত হয় আর লক্ষ্মীপুজো হয়। বাংলায় এই অমাবস্যার রাতে মা কালীর আরাধনা হয়। জৈনরা এদিন ভগবান মহাবীরের নির্বাণ দিবস আর শিখরা বন্দি ছোড় দিবস পালন করেন।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- World Savings Day
O['world-savings-day'] = dict(
    slug='world-savings-day-wishes', motif='confetti', iso=f'{YEAR}-10-30',
    palettes=[['#065f46', '#059669', '#ffffff', '#fde68a'], ['#1e3a8a', '#2563eb', '#ffffff', '#fcd34d'], ['#7c2d12', '#ea580c', '#ffffff', '#fef08a']],
    name=('World Savings Day', 'विश्व बचत दिवस', 'বিশ্ব সঞ্চয় দিবস'),
    card=('Happy World Savings Day', 'विश्व बचत दिवस की शुभकामनाएं', 'বিশ্ব সঞ্চয় দিবসের শুভেচ্ছা'),
    h1=('World Savings Day Wishes and Messages', 'विश्व बचत दिवस की शुभकामनाएं और संदेश', 'বিশ্ব সঞ্চয় দিবসের শুভেচ্ছা ও বার্তা'),
    date=(f'Saturday, 30 October {YEAR} in India (most other countries mark World Savings Day on 31 October)',
          f'शनिवार, 30 अक्टूबर {YEAR} (भारत में; ज़्यादातर देशों में यह 31 अक्टूबर को मनाया जाता है)',
          f'শনিবার, 30 অক্টোবর {YEAR} (ভারতে; বেশিরভাগ দেশে এটি 31 অক্টোবর পালিত হয়)'),
    sections={
        'en': [('Short World Savings Day wishes', [
            'Happy World Savings Day! Every rupee you save today is a promise kept to your future self.',
            'Small savings, big dreams. Wishing you a happy World Savings Day.',
            'Save a little, worry a little less. Happy World Savings Day!',
            'May your savings grow steadily, and your peace of mind grow with them. Happy World Savings Day.']),
            ('For family', [
            'To Maa, who saved in steel tins and still made sure we never went without: Happy World Savings Day.',
            "This World Savings Day, let's sit together and make one family money plan. Our future selves will thank us.",
            'Papa, your habit of saving first and spending later is the best thing you taught me. Happy World Savings Day.']),
            ('For friends', [
            "Real friends don't let friends spend the whole salary in the first week. Happy World Savings Day!",
            "Let's make a pact: one SIP, one emergency fund and zero regrets. Happy World Savings Day.",
            'Wishing you fat savings, thin EMIs and weekends that never need a loan.']),
            ('For children and students', [
            'To every child with a piggy bank: you are already a saver! Happy World Savings Day.',
            'Students, start small: even ₹100 a week adds up. Happy World Savings Day.',
            'Teach a child to save and you give them a lifetime of choices. Happy World Savings Day.']),
            ('For customers and members', [
            'Happy World Savings Day to everyone who plans their money with us. Thank you for your trust.',
            'This World Savings Day, we wish you clear goals, steady savings and a calm mind about money.',
            'Here is to every household that saves for a rainy day and for a sunny one too. Happy World Savings Day.']),
            ('World Savings Day WhatsApp status', [
            'Pay yourself first. Happy World Savings Day.',
            "Saving isn't about less; it's about later. Happy World Savings Day.",
            "Today's savings, tomorrow's freedom."])],
        'hi': [('छोटी शुभकामनाएं', [
            'विश्व बचत दिवस की शुभकामनाएं! आज बचाया हर रुपया आपके आने वाले कल से किया गया एक वादा है।',
            'छोटी बचत, बड़े सपने। आपको विश्व बचत दिवस की शुभकामनाएं।',
            'थोड़ा बचाइए, थोड़ी कम फ़िक्र कीजिए। विश्व बचत दिवस मुबारक!',
            'आपकी बचत लगातार बढ़े और उसके साथ आपका सुकून भी। विश्व बचत दिवस की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'मां को, जो स्टील के डिब्बों में पैसे बचाती रहीं और फिर भी हमें कभी कमी महसूस नहीं होने दी: बचत दिवस की शुभकामनाएं।',
            'इस बचत दिवस पर चलो साथ बैठकर पूरे परिवार का एक मनी प्लान बनाएं। आने वाला कल हमें धन्यवाद देगा।',
            'पापा, पहले बचत और फिर ख़र्च, आपकी यही आदत मेरी सबसे बड़ी सीख है। विश्व बचत दिवस की शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'सच्चा दोस्त वही जो महीने के पहले हफ़्ते में पूरी सैलरी उड़ाने न दे। विश्व बचत दिवस मुबारक!',
            'चलो वादा करें: एक SIP, एक इमरजेंसी फ़ंड और कोई पछतावा नहीं।',
            'तुम्हारी बचत मोटी हो, EMI पतली हो और वीकेंड के लिए कभी उधार न लेना पड़े।']),
            ('बच्चों और विद्यार्थियों के लिए', [
            'गुल्लक वाले हर बच्चे को: तुम अभी से बचत करने वाले हो! विश्व बचत दिवस की शुभकामनाएं।',
            'विद्यार्थियो, छोटी शुरुआत करो: हफ़्ते के ₹100 भी जुड़कर बड़ी रकम बन जाते हैं।',
            'बच्चे को बचत सिखाइए, आप उसे ज़िंदगी भर के विकल्प दे रहे हैं।']),
            ('ग्राहकों और सदस्यों के लिए', [
            'अपने पैसों की योजना हमारे साथ बनाने वाले सभी लोगों को विश्व बचत दिवस की शुभकामनाएं। भरोसे के लिए धन्यवाद।',
            'इस बचत दिवस पर आपको साफ़ लक्ष्य, नियमित बचत और पैसों को लेकर निश्चिंत मन की शुभकामनाएं।',
            'बुरे वक़्त और अच्छे सपनों, दोनों के लिए बचत करने वाले हर परिवार को सलाम।']),
            ('व्हाट्सऐप स्टेटस', [
            'पहले ख़ुद को भुगतान करें। विश्व बचत दिवस की शुभकामनाएं।',
            'बचत का मतलब कम नहीं, बाद में है।',
            'आज की बचत, कल की आज़ादी।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'বিশ্ব সঞ্চয় দিবসের শুভেচ্ছা! আজ জমানো প্রতিটা টাকা ভবিষ্যতের নিজেকে দেওয়া একটা কথা।',
            'ছোট সঞ্চয়, বড় স্বপ্ন। বিশ্ব সঞ্চয় দিবসের শুভেচ্ছা।',
            'একটু জমান, একটু কম চিন্তা করুন। শুভ সঞ্চয় দিবস!',
            'আপনার সঞ্চয় ধীরে ধীরে বাড়ুক, সঙ্গে বাড়ুক মনের শান্তি।']),
            ('পরিবারের জন্য', [
            'মা, তুমি লক্ষ্মীর ঝাঁপিতে খুচরো জমিয়েও আমাদের কোনোদিন অভাব বুঝতে দাওনি। শুভ সঞ্চয় দিবস।',
            'এই সঞ্চয় দিবসে চলো সবাই মিলে বসে পরিবারের টাকার একটা পরিকল্পনা বানাই।',
            'বাবা, আগে জমাও তারপর খরচ, তোমার এই অভ্যেসটাই আমার সবচেয়ে বড় শিক্ষা।']),
            ('বন্ধুদের জন্য', [
            'আসল বন্ধু সে-ই, যে মাসের প্রথম সপ্তাহেই পুরো মাইনে উড়িয়ে দিতে দেয় না। শুভ সঞ্চয় দিবস!',
            'চল কথা দিই: একটা SIP, একটা ইমার্জেন্সি ফান্ড, আর কোনো আফসোস নয়।',
            'তোর সঞ্চয় মোটা হোক, EMI রোগা হোক, আর উইকেন্ডের জন্য কখনো ধার করতে না হয়।']),
            ('ছোটদের ও ছাত্রছাত্রীদের জন্য', [
            'লক্ষ্মীর ভাঁড়ে পয়সা ফেলা প্রতিটা ছোট্ট বন্ধুকে: তুমি এখনই সঞ্চয়ী! শুভ সঞ্চয় দিবস।',
            'ছাত্রছাত্রীরা, ছোট করে শুরু করো: সপ্তাহে ₹100-ও জমতে জমতে অনেকটা হয়।',
            'শিশুকে সঞ্চয় শেখানো মানে তাকে সারা জীবনের স্বাধীনতা দেওয়া।']),
            ('গ্রাহক ও সদস্যদের জন্য', [
            'যাঁরা আমাদের সঙ্গে টাকার পরিকল্পনা করেন, তাঁদের সবাইকে বিশ্ব সঞ্চয় দিবসের শুভেচ্ছা। ভরসার জন্য ধন্যবাদ।',
            'এই সঞ্চয় দিবসে আপনার জন্য রইল পরিষ্কার লক্ষ্য, নিয়মিত সঞ্চয় আর টাকা নিয়ে নিশ্চিন্ত মন।',
            'দুর্দিনের জন্য আর সুদিনের স্বপ্নের জন্য যে পরিবার সঞ্চয় করে, তাদের সবাইকে কুর্নিশ।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'আগে নিজের জন্য জমান, তারপর খরচ। শুভ সঞ্চয় দিবস।',
            'সঞ্চয় মানে কম নয়, পরে।',
            'আজকের সঞ্চয়, কালকের স্বাধীনতা।'])],
    },
    money={
        'en': f'''<h2>Start one saving habit today</h2>
                    <p>The easiest savings are the ones you never see: set them to leave your account on salary day. Pick one of these and start this week:</p>
                    <ul>
                        <li><b>Emergency fund first:</b> aim for 3 to 6 months of expenses kept somewhere safe and easy to reach.</li>
                        <li><b>A recurring deposit</b> for a goal within a few years, such as a trip or a gadget. See what it becomes in the <a href="rd-calculator">RD calculator</a>.</li>
                        <li><b>A SIP for the long run:</b> ₹1,000 a month for 20 years grows to about <b>{inr(SAVE_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Try it in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Track the whole family's savings and spending in one place with <a href="money-hub">Money Hub</a>.</li>
                    </ul>''',
        'hi': f'''<h2>आज एक बचत की आदत शुरू करें</h2>
                    <p>सबसे आसान बचत वह है जो दिखती ही नहीं: सैलरी वाले दिन ही उसे अपने आप खाते से निकलने दें। इनमें से एक चुनें और इसी हफ़्ते शुरू करें:</p>
                    <ul>
                        <li><b>पहले इमरजेंसी फ़ंड:</b> 3 से 6 महीने का ख़र्च किसी सुरक्षित और आसानी से मिलने वाली जगह रखें।</li>
                        <li><b>रिकरिंग डिपॉज़िट:</b> कुछ सालों के लक्ष्य, जैसे घूमने या कोई सामान ख़रीदने के लिए। रकम <a href="/hi/rd-calculator">RD कैलकुलेटर</a> में देखें।</li>
                        <li><b>लंबे समय के लिए SIP:</b> 20 साल तक हर महीने ₹1,000, अनुमानित 12% सालाना पर लगभग <b>{inr(SAVE_SIP)}</b> बन जाते हैं (रिटर्न की गारंटी नहीं है)। <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                        <li>पूरे परिवार की बचत और ख़र्च एक जगह <a href="/hi/money-hub">मनी हब</a> में देखें।</li>
                    </ul>''',
        'bn': f'''<h2>আজই একটা সঞ্চয়ের অভ্যেস শুরু করুন</h2>
                    <p>সবচেয়ে সহজ সঞ্চয় সেটাই যা চোখেই পড়ে না: মাইনের দিনই টাকাটা নিজে থেকে অ্যাকাউন্ট থেকে সরে যাক। এর মধ্যে একটা বেছে এই সপ্তাহেই শুরু করুন:</p>
                    <ul>
                        <li><b>আগে ইমার্জেন্সি ফান্ড:</b> 3 থেকে 6 মাসের খরচ নিরাপদ আর হাতের কাছে রাখুন।</li>
                        <li><b>রেকারিং ডিপোজিট:</b> কয়েক বছরের লক্ষ্যের জন্য, যেমন বেড়াতে যাওয়া বা কোনো জিনিস কেনা। অঙ্ক দেখুন <a href="/bn/rd-calculator">RD ক্যালকুলেটরে</a>।</li>
                        <li><b>দীর্ঘ মেয়াদের SIP:</b> 20 বছর ধরে মাসে ₹1,000, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(SAVE_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>গোটা পরিবারের সঞ্চয় আর খরচ এক জায়গায় দেখুন <a href="/bn/money-hub">মানি হাবে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is World Savings Day in {YEAR}?', f'In India it is on Saturday, 30 October {YEAR}, the day after Diwali this year. Most other countries mark World Savings Day (also called World Thrift Day) on 31 October.'),
               ('Why does India celebrate it on 30 October?', 'Former Prime Minister Indira Gandhi was assassinated on 31 October 1984, so since then India has observed World Savings Day a day earlier, on 30 October.'),
               ('How did World Savings Day begin?', 'It dates back to the first International Savings Bank Congress, held in Milan, Italy, in October 1924, which set aside a day to promote the habit of saving.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में विश्व बचत दिवस कब है?', f'भारत में यह शनिवार, 30 अक्टूबर {YEAR} को है, इस साल दिवाली के अगले दिन। ज़्यादातर दूसरे देश विश्व बचत दिवस (वर्ल्ड थ्रिफ़्ट डे) 31 अक्टूबर को मनाते हैं।'),
               ('भारत में यह 30 अक्टूबर को क्यों मनाया जाता है?', '31 अक्टूबर 1984 को पूर्व प्रधानमंत्री इंदिरा गांधी की हत्या हुई थी, इसलिए तब से भारत में विश्व बचत दिवस एक दिन पहले, 30 अक्टूबर को मनाया जाता है।'),
               ('विश्व बचत दिवस की शुरुआत कैसे हुई?', 'अक्टूबर 1924 में इटली के मिलान में हुई पहली इंटरनेशनल सेविंग्स बैंक कांग्रेस में बचत की आदत को बढ़ावा देने के लिए एक दिन तय किया गया था।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে বিশ্ব সঞ্চয় দিবস কবে?', f'ভারতে শনিবার, 30 অক্টোবর {YEAR}, এ বছর দীপাবলির পরের দিন। বেশিরভাগ অন্য দেশে বিশ্ব সঞ্চয় দিবস (ওয়ার্ল্ড থ্রিফট ডে) পালিত হয় 31 অক্টোবর।'),
               ('ভারতে 30 অক্টোবর কেন?', '31 অক্টোবর 1984 প্রাক্তন প্রধানমন্ত্রী ইন্দিরা গান্ধী নিহত হন, তাই তখন থেকে ভারতে বিশ্ব সঞ্চয় দিবস এক দিন আগে, 30 অক্টোবর পালিত হয়।'),
               ('বিশ্ব সঞ্চয় দিবস কীভাবে শুরু হলো?', 'অক্টোবর 1924-এ ইতালির মিলানে প্রথম আন্তর্জাতিক সেভিংস ব্যাংক কংগ্রেসে সঞ্চয়ের অভ্যেস ছড়িয়ে দিতে একটা দিন ঠিক করা হয়।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- Bhai Dooj / Bhai Phonta
O['bhai-dooj'] = dict(
    slug='bhai-dooj-wishes', motif='diya', iso=f'{YEAR}-10-31',
    palettes=[['#9a3412', '#db2777', '#ffffff', '#fde68a'], ['#581c87', '#9333ea', '#ffffff', '#fcd34d'], ['#115e59', '#0d9488', '#ffffff', '#fecdd3']],
    name=('Bhai Dooj', 'भाई दूज', 'ভাইফোঁটা'),
    card=('Happy Bhai Dooj', 'भाई दूज की शुभकामनाएं', 'শুভ ভাইফোঁটা'),
    h1=('Bhai Dooj Wishes for Brother and Sister', 'भाई दूज की शुभकामनाएं', 'ভাইফোঁটার শুভেচ্ছা'),
    date=(f'Sunday, 31 October {YEAR} in most calendars (Drik Panchang puts the tilak muhurat on Saturday, 30 October; check your local panchang)',
          f'ज़्यादातर पंचांगों में रविवार, 31 अक्टूबर {YEAR} (कुछ पंचांग, जैसे द्रिक पंचांग, तिलक का मुहूर्त शनिवार 30 अक्टूबर बताते हैं; स्थानीय पंचांग देखें)',
          f'বেশিরভাগ পঞ্জিকায় রবিবার, 31 অক্টোবর {YEAR}; কিছু পঞ্জিকায় শনিবার, 30 অক্টোবর (নিজের পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Bhai Dooj wishes', [
            "Happy Bhai Dooj! May the bond between us stay as bright as the diya on today's thali.",
            'A tilak, a sweet and a promise to always be there. Happy Bhai Dooj.',
            'May every year bring us more laughter, fewer fights and the same old love. Happy Bhai Dooj!',
            'Wishing every brother and sister a Bhai Dooj full of blessings and family time.']),
            ('For your brother', [
            'Bhaiya, you were my first protector and my first partner in mischief. Happy Bhai Dooj.',
            'To my little brother: grow tall, stay kind and keep calling Didi. Happy Bhai Dooj!',
            'May you get everything you wish for, except the last laddoo. That one is mine. Happy Bhai Dooj!',
            'Today I pray for your long life, good health and success in everything you do. Happy Bhai Dooj.']),
            ('For your sister', [
            'Didi, thank you for every tilak, every scolding and every secret you kept for me. Happy Bhai Dooj.',
            'To my sister: you deserve the world, and a better gift than the one I bought last year. Happy Bhai Dooj!',
            "Whatever life brings, you'll always have a brother standing right behind you.",
            'Your blessings today are my strength all year. Happy Bhai Dooj, my dear sister.']),
            ('For siblings far away', [
            'Too far for a tilak this year, but never too far for your blessings. Happy Bhai Dooj.',
            "Put the tilak on over a video call; I'll send a very real gift. Happy Bhai Dooj!",
            'Miles between us, the same love in our hearts. Happy Bhai Dooj.']),
            ('For cousins and the whole family', [
            'To all my cousins: thank you for a childhood full of noise and a lifetime of having each other. Happy Bhai Dooj.',
            'May every brother and sister in our family stay close, whatever the distance. Happy Bhai Dooj to all.']),
            ('Bhai Dooj WhatsApp status', [
            'Tilak, thali, sweets and siblings. Happy Bhai Dooj.',
            'Siblings: first friends, forever friends.',
            'One tilak, a lifetime of love. Happy Bhai Dooj.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'भाई दूज की हार्दिक शुभकामनाएं! हमारा रिश्ता आज की थाली के दीये जैसा हमेशा रोशन रहे।',
            'एक तिलक, एक मिठाई और हमेशा साथ निभाने का वादा। भाई दूज मुबारक।',
            'हर साल ज़्यादा हंसी, कम झगड़े और वही पुराना प्यार। भाई दूज की शुभकामनाएं!',
            'सभी भाई-बहनों को आशीर्वाद और परिवार के साथ बीते प्यारे पलों से भरी भाई दूज की शुभकामनाएं।']),
            ('भाई के लिए', [
            'भैया, तुम मेरे पहले रक्षक भी थे और शरारतों के पहले साथी भी। भाई दूज की शुभकामनाएं।',
            'छोटे भाई को: ख़ूब बड़े हो, अच्छे इंसान बनो और दीदी को फ़ोन करना मत भूलना। भाई दूज मुबारक!',
            'तुम्हें वो सब मिले जो तुम चाहो, बस आख़िरी लड्डू छोड़कर। वो मेरा है। हैप्पी भाई दूज!',
            'आज तिलक लगाते हुए तुम्हारी लंबी उम्र, अच्छी सेहत और हर काम में कामयाबी की दुआ करती हूं।']),
            ('बहन के लिए', [
            'दीदी, हर तिलक, हर डांट और मेरे लिए छुपाए हर राज़ के लिए धन्यवाद। भाई दूज की शुभकामनाएं।',
            'बहना, तुम दुनिया की हर ख़ुशी की हक़दार हो, और पिछले साल से बेहतर तोहफ़े की भी। भाई दूज मुबारक!',
            'ज़िंदगी जो भी लाए, तुम्हारा भाई हमेशा तुम्हारे पीछे खड़ा है।',
            'तुम्हारा आज का आशीर्वाद ही मेरी साल भर की ताक़त है। भाई दूज की शुभकामनाएं, मेरी प्यारी बहन।']),
            ('दूर रहने वाले भाई-बहन के लिए', [
            'इस बार तिलक के लिए पास नहीं, पर तुम्हारे आशीर्वाद से दूर भी नहीं। भाई दूज मुबारक।',
            'वीडियो कॉल पर ही तिलक लगा दो, तोहफ़ा असली भेजूंगा। हैप्पी भाई दूज!',
            'बीच में मीलों की दूरी, दिल में वही अपनापन। भाई दूज की शुभकामनाएं।']),
            ('चचेरे-ममेरे भाई-बहनों और पूरे परिवार के लिए', [
            'सभी कज़िन्स को: शोर-शराबे वाले बचपन और उम्र भर के साथ के लिए धन्यवाद। भाई दूज की शुभकामनाएं।',
            'हमारे परिवार के सभी भाई-बहन चाहे जितनी दूर रहें, दिल से हमेशा पास रहें। सबको भाई दूज मुबारक।']),
            ('व्हाट्सऐप स्टेटस', [
            'तिलक, थाली, मिठाई और भाई-बहन। भाई दूज मुबारक।',
            'भाई-बहन: पहले दोस्त, हमेशा के दोस्त।',
            'एक तिलक, उम्र भर का प्यार। भाई दूज की शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ ভাইফোঁটা! চন্দনের ফোঁটায় ভরে উঠুক তোর জীবন সুস্বাস্থ্য আর আনন্দে।',
            'ভাইয়ের কপালে দিলাম ফোঁটা, যমের দুয়ারে পড়ল কাঁটা। শুভ ভাইফোঁটা।',
            'প্রদীপ, ধান-দূর্বা, মিষ্টি আর অনেকটা ভালোবাসা। সব ভাইবোনকে ভাইফোঁটার শুভেচ্ছা।',
            'প্রতি বছর আরও হাসি, কম ঝগড়া আর সেই একই ভালোবাসা। শুভ ভাইফোঁটা!']),
            ('ভাইয়ের জন্য', [
            'দাদা, তুই ছিলি আমার প্রথম রক্ষাকর্তা আর প্রথম দুষ্টুমির সঙ্গী। শুভ ভাইফোঁটা।',
            'ছোট ভাইটাকে: বড় হ, ভালো থাক, আর দিদিকে ফোন করতে ভুলিস না। শুভ ভাইফোঁটা!',
            'তুই সব পাস যা চাস, শুধু থালার শেষ রসগোল্লাটা ছাড়া। ওটা আমার। শুভ ভাইফোঁটা!',
            'আজ ফোঁটা দিতে দিতে তোর দীর্ঘ আয়ু, সুস্বাস্থ্য আর সব কাজে সাফল্য চাইলাম। ভালো থাকিস, ভাই।']),
            ('দিদি বা বোনের জন্য', [
            'দিদি, প্রতিটা ফোঁটা, প্রতিটা বকুনি আর আমার জন্য লুকিয়ে রাখা প্রতিটা গোপন কথার জন্য ধন্যবাদ। শুভ ভাইফোঁটা।',
            'বোন, তুই পৃথিবীর সেরাটা পাওয়ার যোগ্য, আর গত বছরের চেয়ে ভালো একটা উপহারও। শুভ ভাইফোঁটা!',
            'জীবনে যা-ই আসুক, তোর পেছনে তোর ভাই সবসময় দাঁড়িয়ে আছে।',
            'আজ তোর আশীর্বাদই আমার সারা বছরের শক্তি। শুভ ভাইফোঁটা, দিদি।']),
            ('দূরে থাকা ভাইবোনের জন্য', [
            'এ বছর ফোঁটা দেওয়ার মতো কাছে নেই, কিন্তু আশীর্বাদ পৌঁছনোর মতো দূরেও নেই। শুভ ভাইফোঁটা।',
            'ভিডিও কলেই ফোঁটা দিয়ে দে, উপহারটা কিন্তু সত্যিকারেরই পাঠাব। শুভ ভাইফোঁটা!',
            'মাঝে অনেক মাইল, মনে সেই একই টান। শুভ ভাইফোঁটা।']),
            ('তুতো ভাইবোন আর গোটা পরিবারের জন্য', [
            'সব তুতো ভাইবোনকে: হইহুল্লোড়ের ছোটবেলা আর সারা জীবনের সঙ্গের জন্য ধন্যবাদ। শুভ ভাইফোঁটা।',
            'আমাদের পরিবারের সব ভাইবোন যত দূরেই থাকুক, মনের দিক থেকে যেন সবসময় কাছে থাকে। সবাইকে ভাইফোঁটার শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'চন্দন, প্রদীপ, মিষ্টি আর ভাইবোন। শুভ ভাইফোঁটা।',
            'ভাইবোন মানে প্রথম বন্ধু, চিরকালের বন্ধু।',
            'একটা ফোঁটা, সারা জীবনের ভালোবাসা। শুভ ভাইফোঁটা।'])],
    },
    money={
        'en': f'''<h2>A Bhai Dooj gift that keeps growing</h2>
                    <p>Clothes and chocolates are lovely, but a gift that grows lasts longer. ₹1,000 a month in a SIP for 10 years grows to about <b>{inr(SIB_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Ideas:</p>
                    <ul>
                        <li>Start a recurring deposit or SIP in your sibling's name and hand over the first statement with the sweets. Compare in the <a href="rd-calculator">RD calculator</a> and the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Saving towards something specific, like higher studies or a wedding? Work out the monthly amount with the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>For a younger sibling who just started working, help them set up their first SIP or emergency fund. That habit is worth more than any gift.</li>
                    </ul>''',
        'hi': f'''<h2>भाई दूज का ऐसा तोहफ़ा जो बढ़ता रहे</h2>
                    <p>कपड़े और चॉकलेट अच्छे हैं, पर बढ़ने वाला तोहफ़ा ज़्यादा दिन चलता है। 10 साल तक हर महीने ₹1,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(SIB_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। कुछ सुझाव:</p>
                    <ul>
                        <li>भाई या बहन के नाम पर RD या SIP शुरू करें और मिठाई के साथ पहली स्टेटमेंट दें। <a href="/hi/rd-calculator">RD कैलकुलेटर</a> और <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में तुलना करें।</li>
                        <li>किसी ख़ास लक्ष्य, जैसे आगे की पढ़ाई या शादी के लिए बचत? हर महीने कितना चाहिए, <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> से निकालें।</li>
                        <li>छोटे भाई-बहन ने अभी नौकरी शुरू की है तो उनकी पहली SIP या इमरजेंसी फ़ंड बनवाने में मदद करें। यह आदत किसी भी तोहफ़े से क़ीमती है।</li>
                    </ul>''',
        'bn': f'''<h2>ভাইফোঁটার এমন উপহার যা বাড়তেই থাকে</h2>
                    <p>জামাকাপড় আর চকোলেট ভালো, কিন্তু যে উপহার বাড়ে তা থাকে অনেক দিন। 10 বছর ধরে মাসে ₹1,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(SIB_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। কয়েকটা ভাবনা:</p>
                    <ul>
                        <li>ভাই বা বোনের নামে RD বা SIP শুরু করুন, আর মিষ্টির সঙ্গে প্রথম স্টেটমেন্টটা দিন। মিলিয়ে দেখুন <a href="/bn/rd-calculator">RD ক্যালকুলেটর</a> আর <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>উচ্চশিক্ষা বা বিয়ের মতো নির্দিষ্ট লক্ষ্যের জন্য জমাচ্ছেন? মাসে কত লাগবে, দেখুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                        <li>ছোট ভাই বা বোন সবে চাকরি শুরু করেছে? প্রথম SIP বা ইমার্জেন্সি ফান্ড গড়তে সাহায্য করুন। এই অভ্যেস যে-কোনো উপহারের চেয়ে দামি।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Bhai Dooj in {YEAR}?', f'Most calendars list Bhai Dooj on Sunday, 31 October {YEAR}, two days after Diwali. It falls on Dwitiya, the second day of the bright half of Kartik, and because that tithi begins on 30 October some panchangs, including Drik Panchang, give Saturday, 30 October for the tilak. Check your local panchang.'),
               ('Why is Bhai Dooj celebrated?', 'Sisters put a tilak on their brothers\' foreheads, perform aarti and pray for their long life and well-being; brothers give gifts and promise to stand by them. A popular story tells of Yama, the god of death, visiting his sister Yamuna on this day, which is why it is also called Yama Dwitiya. It is known as Bhai Phonta in Bengal, Bhau Beej in Maharashtra and Bhai Tika in Nepal.'),
               ('What is a good Bhai Dooj gift?', 'Something useful or something that grows: a SIP or RD in your sibling\'s name, a course they want to take, or a health insurance top-up. Add a card made on this page.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में भाई दूज कब है?', f'ज़्यादातर पंचांगों में भाई दूज रविवार, 31 अक्टूबर {YEAR} को है, दिवाली के दो दिन बाद। यह कार्तिक शुक्ल द्वितीया को मनाई जाती है; यह तिथि 30 अक्टूबर को शुरू होने से द्रिक पंचांग जैसे कुछ पंचांग तिलक के लिए शनिवार, 30 अक्टूबर बताते हैं। स्थानीय पंचांग देख लें।'),
               ('भाई दूज क्यों मनाते हैं?', 'बहनें भाई के माथे पर तिलक लगाती हैं, आरती उतारती हैं और उनकी लंबी उम्र की कामना करती हैं; भाई तोहफ़ा देते हैं और हमेशा साथ निभाने का वचन देते हैं। मान्यता है कि इस दिन यमराज अपनी बहन यमुना से मिलने गए थे, इसलिए इसे यम द्वितीया भी कहते हैं।'),
               ('भाई दूज पर अच्छा तोहफ़ा क्या है?', 'कुछ काम का या कुछ ऐसा जो बढ़े: भाई-बहन के नाम पर SIP या RD, कोई कोर्स जो वे करना चाहते हों, या हेल्थ इंश्योरेंस। साथ में इस पेज से बना कार्ड दें।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে ভাইফোঁটা কবে?', f'বেশিরভাগ পঞ্জিকায় ভাইফোঁটা রবিবার, 31 অক্টোবর {YEAR}, কালীপুজো ও দীপাবলির পরে। কার্তিক শুক্লা দ্বিতীয়ায় ভাইফোঁটা হয়; তিথিটি 30 অক্টোবর শুরু হওয়ায় কিছু পঞ্জিকায় শনিবার, 30 অক্টোবর দেওয়া আছে। নিজের পঞ্জিকা দেখে নিন।'),
               ('ভাইফোঁটা কীভাবে পালন করা হয়?', 'বোনেরা ভাইয়ের কপালে চন্দন, দই বা কাজলের ফোঁটা দেয়, ধান-দূর্বা দিয়ে আশীর্বাদ করে আর "ভাইয়ের কপালে দিলাম ফোঁটা, যমের দুয়ারে পড়ল কাঁটা" বলে ভাইয়ের দীর্ঘ আয়ু কামনা করে। তারপর মিষ্টিমুখ আর উপহার দেওয়া-নেওয়া। লোককথা অনুযায়ী এদিন যমুনা তাঁর ভাই যমকে ফোঁটা দিয়েছিলেন, তাই দিনটিকে যম দ্বিতীয়া বা ভ্রাতৃদ্বিতীয়াও বলে।'),
               ('ভাইফোঁটায় ভালো উপহার কী?', 'কাজের কিছু বা এমন কিছু যা বাড়ে: ভাই বা বোনের নামে SIP বা RD, পছন্দের কোনো কোর্স, বা স্বাস্থ্যবিমা। সঙ্গে এই পাতা থেকে বানানো কার্ড দিন।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- Chhath Puja
O['chhath-puja'] = dict(
    slug='chhath-puja-wishes', motif='sun', iso=f'{YEAR}-11-04',
    palettes=[['#9a3412', '#ea580c', '#ffffff', '#fde047'], ['#7c2d12', '#b91c1c', '#ffffff', '#fcd34d'], ['#713f12', '#a16207', '#ffffff', '#fef3c7']],
    name=('Chhath Puja', 'छठ पूजा', 'ছট পুজো'),
    card=('Happy Chhath Puja', 'छठ पूजा की हार्दिक शुभकामनाएं', 'শুভ ছট পুজো'),
    h1=('Chhath Puja Wishes', 'छठ पूजा की शुभकामनाएं', 'ছট পুজোর শুভেচ্ছা'),
    date=(f'Thursday, 4 November {YEAR}: Sandhya Arghya at sunset; Usha Arghya at sunrise on Friday, 5 November (Nahay Khay 2 November, Kharna 3 November)',
          f'गुरुवार, 4 नवंबर {YEAR}: संध्या अर्घ्य; शुक्रवार, 5 नवंबर की सुबह उषा अर्घ्य (नहाय-खाय 2 नवंबर, खरना 3 नवंबर)',
          f'বৃহস্পতিবার, 4 নভেম্বর {YEAR}: সন্ধ্যা অর্ঘ্য; শুক্রবার, 5 নভেম্বর ভোরে ঊষা অর্ঘ্য (নহায়-খায় 2 নভেম্বর, খরনা 3 নভেম্বর)'),
    sections={
        'en': [('Short Chhath Puja wishes', [
            'Happy Chhath Puja! May Surya Dev and Chhathi Maiya bless your family with health, happiness and prosperity.',
            'An offering to the setting sun, a prayer to the rising sun. Wishing you a blessed Chhath.',
            'May the sweetness of thekua and the glow of the ghat stay with you all year. Happy Chhath Puja.',
            'May Chhathi Maiya fulfil every wish of your family. Jai Chhathi Maiya!',
            'Faith, discipline and gratitude: may this Chhath bring all three into your life.']),
            ('For family and the vratis', [
            'Maa, your fast and your faith hold our family together. May Chhathi Maiya keep you strong and healthy.',
            'Mother at the ghat with the soop, the whole family behind her: there is no lovelier sight. Happy Chhath.',
            'Respect to every vrati whose prayers carry the whole family. Happy Chhath Puja.']),
            ('For those away from home', [
            'Far from home, but my heart is at the ghat. Happy Chhath Puja to everyone back home.',
            "Couldn't get a train ticket this year, so please save a box of thekua for me. Jai Chhathi Maiya!",
            'To everyone from Bihar, Jharkhand and Purvanchal celebrating far from home: the ghat lives in our hearts. Happy Chhath.']),
            ('For friends and colleagues', [
            'See you at the ghat, friends! Wishing you a very happy Chhath Puja.',
            'Wishing you and your family a peaceful Chhath. May the Sun God fill your work with fresh energy.',
            'Enjoy the Chhath holidays! Go home, go to the ghat and come back with plenty of thekua.']),
            ('For customers', [
            'Warm Chhath Puja wishes to all our customers. May your home be full of joy and prosperity.',
            'May Chhathi Maiya bless your family with health and your business with growth. Happy Chhath Puja.']),
            ('Chhath WhatsApp status', [
            'Pranam to the rising sun. Jai Chhathi Maiya.',
            'Ghat, soop, diya and thekua. Happy Chhath Puja.',
            'The great festival of faith is here. Happy Chhath.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'छठ पूजा की हार्दिक शुभकामनाएं! सूर्य देव और छठी मइया आपके घर-आंगन को सुख, सेहत और समृद्धि से भर दें।',
            'डूबते सूरज को अर्घ्य, उगते सूरज को प्रणाम। छठ महापर्व की ढेरों शुभकामनाएं।',
            'ठेकुआ की मिठास, घाट की रौनक और छठी मइया का आशीर्वाद सदा आपके साथ रहे।',
            'छठी मइया सबकी मनोकामना पूरी करें। आपको और आपके परिवार को छठ पूजा की बधाई।',
            'आस्था, संयम और शुद्धता का यह पर्व आपके जीवन में नई रोशनी लाए। जय छठी मइया।']),
            ('परिवार और व्रतियों के लिए', [
            'मां, आपके निर्जला व्रत और अटूट श्रद्धा के आगे सिर झुकता है। छठी मइया आपको हमेशा स्वस्थ रखें।',
            'घाट पर सूप लिए खड़ी मां और पीछे पूरा परिवार, इससे सुंदर दृश्य कोई नहीं। छठ पूजा की शुभकामनाएं।',
            'जिनके व्रत से पूरे परिवार का भला होता है, उन सभी व्रतियों को सादर प्रणाम। छठ पूजा की शुभकामनाएं।']),
            ('परदेस में रहने वालों के लिए', [
            'घर से दूर हूं, पर मन तो घाट पर ही है। घर पर सबको छठ पूजा की शुभकामनाएं।',
            'इस बार ट्रेन का टिकट नहीं मिला, पर ठेकुआ का एक डिब्बा मेरे लिए ज़रूर रख देना। जय छठी मइया!',
            'बिहार, झारखंड और पूर्वांचल से दूर रहकर छठ मना रहे हर भाई-बहन को शुभकामनाएं। घाट हमारे दिल में बसता है।']),
            ('दोस्तों और साथियों के लिए', [
            'दोस्तों, घाट पर मिलते हैं! छठ पूजा की हार्दिक शुभकामनाएं।',
            'आपको और आपके परिवार को छठ पूजा की शुभकामनाएं। सूर्य देव आपके हर काम में नई ऊर्जा भरें।',
            'छठ की छुट्टियां मुबारक! घर जाइए, घाट जाइए और ढेर सारा ठेकुआ लेकर लौटिए।']),
            ('ग्राहकों के लिए', [
            'हमारे सभी ग्राहकों को छठ महापर्व की शुभकामनाएं। आपका घर सुख-समृद्धि से भरा रहे।',
            'छठी मइया आपके परिवार को सेहत और आपके कारोबार को तरक़्क़ी दें। छठ पूजा की बधाई।']),
            ('व्हाट्सऐप स्टेटस', [
            'उगते सूरज को प्रणाम। जय छठी मइया।',
            'घाट, सूप, दीया और ठेकुआ। छठ पूजा की शुभकामनाएं।',
            'आस्था का महापर्व छठ, सबको हार्दिक शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ ছট পুজো! সূর্যদেব আর ছঠি মাইয়ার আশীর্বাদে আপনার পরিবার ভরে উঠুক সুস্বাস্থ্য, আনন্দ আর সমৃদ্ধিতে।',
            'অস্তগামী সূর্যকে অর্ঘ্য, উদীয়মান সূর্যকে প্রণাম। ছট পুজোর আন্তরিক শুভেচ্ছা।',
            'ঠেকুয়ার মিষ্টি স্বাদ আর ঘাটের আলো সারা বছর আপনার সঙ্গে থাকুক।',
            'ছঠি মাইয়া আপনার পরিবারের সব মনোবাঞ্ছা পূর্ণ করুন। জয় ছঠি মাইয়া!',
            'বিশ্বাস, সংযম আর কৃতজ্ঞতা, এই ছট পুজো তিনটেই আনুক আপনার জীবনে।']),
            ('পরিবার ও ব্রতীদের জন্য', [
            'মা, তোমার উপবাস আর অটল বিশ্বাসই আমাদের পরিবারকে বেঁধে রাখে। ছঠি মাইয়া তোমায় সুস্থ রাখুন।',
            'হাতে কুলো নিয়ে ঘাটে দাঁড়ানো মা আর পেছনে গোটা পরিবার, এর চেয়ে সুন্দর ছবি নেই। শুভ ছট পুজো।',
            'যাঁদের ব্রতে গোটা পরিবারের মঙ্গল হয়, সেই সব ব্রতীকে সশ্রদ্ধ প্রণাম। ছট পুজোর শুভেচ্ছা।']),
            ('বাড়ি থেকে দূরে যাঁরা', [
            'বাড়ি থেকে দূরে আছি, কিন্তু মনটা পড়ে আছে ঘাটে। বাড়ির সবাইকে ছট পুজোর শুভেচ্ছা।',
            'এবার ট্রেনের টিকিট পাইনি, আমার জন্য এক কৌটো ঠেকুয়া তুলে রেখো। জয় ছঠি মাইয়া!',
            'বিহার, ঝাড়খণ্ড আর পূর্বাঞ্চল থেকে দূরে থেকে যাঁরা ছট পালন করছেন, সবাইকে শুভেচ্ছা। ঘাট আমাদের মনেই আছে।']),
            ('বন্ধু ও সহকর্মীদের জন্য', [
            'বন্ধুরা, ঘাটে দেখা হচ্ছে! শুভ ছট পুজো।',
            'আপনাকে ও আপনার পরিবারকে শান্তিময় ছট পুজোর শুভেচ্ছা। সূর্যদেব আপনার কাজে নতুন শক্তি দিন।',
            'ছটের ছুটি ভালো কাটুক! বাড়ি যান, ঘাটে যান, আর অনেক ঠেকুয়া নিয়ে ফিরুন।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সব গ্রাহককে ছট পুজোর আন্তরিক শুভেচ্ছা। আপনার ঘর ভরে থাকুক আনন্দ আর সমৃদ্ধিতে।',
            'ছঠি মাইয়া আপনার পরিবারকে সুস্বাস্থ্য আর ব্যবসাকে উন্নতি দিন। শুভ ছট পুজো।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'উদীয়মান সূর্যকে প্রণাম। জয় ছঠি মাইয়া।',
            'ঘাট, কুলো, প্রদীপ আর ঠেকুয়া। শুভ ছট পুজো।',
            'বিশ্বাসের মহাপর্ব ছট, সবাইকে শুভেচ্ছা।'])],
    },
    money={
        'en': '''<h2>Chhath is about discipline. So is saving.</h2>
                    <p>The trip home for Chhath is one of the biggest yearly expenses for many families living away from Bihar and Purvanchal: tickets, gifts, puja items and time off. Plan for it once and it stops being a strain:</p>
                    <ul>
                        <li>Start a small recurring deposit right after Chhath for next year's trip; see what it adds up to in the <a href="rd-calculator">RD calculator</a>.</li>
                        <li>For bigger family goals, like a house back home or your parents' care, a monthly SIP gives money more time to grow. Try the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Keep track of festival spending and family savings together in <a href="money-hub">Money Hub</a>.</li>
                    </ul>''',
        'hi': '''<h2>छठ संयम का पर्व है, और बचत भी</h2>
                    <p>बिहार और पूर्वांचल से दूर रहने वाले कई परिवारों के लिए छठ पर घर जाना साल के सबसे बड़े ख़र्चों में से एक है: टिकट, तोहफ़े, पूजा का सामान और छुट्टी। एक बार योजना बना लें, तो यह बोझ नहीं लगेगा:</p>
                    <ul>
                        <li>छठ के तुरंत बाद अगले साल की यात्रा के लिए छोटी-सी RD शुरू करें; रकम कितनी बनेगी, <a href="/hi/rd-calculator">RD कैलकुलेटर</a> में देखें।</li>
                        <li>गांव में घर या माता-पिता की देखभाल जैसे बड़े लक्ष्यों के लिए हर महीने की SIP पैसे को बढ़ने का ज़्यादा समय देती है। <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> आज़माएं।</li>
                        <li>त्योहार का ख़र्च और परिवार की बचत एक साथ <a href="/hi/money-hub">मनी हब</a> में देखें।</li>
                    </ul>''',
        'bn': '''<h2>ছট সংযমের উৎসব, সঞ্চয়ও তাই</h2>
                    <p>বিহার আর পূর্বাঞ্চল থেকে দূরে থাকা অনেক পরিবারের কাছে ছটে বাড়ি ফেরা বছরের সবচেয়ে বড় খরচগুলোর একটা: টিকিট, উপহার, পুজোর সামগ্রী আর ছুটি। একবার পরিকল্পনা করে নিলে আর চাপ লাগে না:</p>
                    <ul>
                        <li>ছটের ঠিক পরেই পরের বছরের যাত্রার জন্য ছোট একটা RD শুরু করুন; কত দাঁড়াবে দেখুন <a href="/bn/rd-calculator">RD ক্যালকুলেটরে</a>।</li>
                        <li>গ্রামের বাড়ি বা বাবা-মায়ের দেখাশোনার মতো বড় লক্ষ্যে মাসিক SIP টাকাকে বাড়ার বেশি সময় দেয়। দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>উৎসবের খরচ আর পরিবারের সঞ্চয় একসঙ্গে দেখুন <a href="/bn/money-hub">মানি হাবে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Chhath Puja in {YEAR}?', f'The four days of Chhath run from Tuesday, 2 November {YEAR} (Nahay Khay) and Wednesday, 3 November (Kharna) to the evening offering, Sandhya Arghya, on Thursday, 4 November and the sunrise offering, Usha Arghya, on Friday, 5 November. Sunrise and sunset times vary by place, so check your local panchang.'),
               ('Why is Chhath Puja celebrated?', 'Chhath honours Surya, the Sun God, and Chhathi Maiya, thanking them for life and asking for the well-being of the family. Devotees, called vratis, keep a strict fast, including a long nirjala fast without water after Kharna, and offer arghya to the setting and rising sun while standing in a river or pond. It is celebrated mainly in Bihar, Jharkhand, eastern Uttar Pradesh and Nepal, and by these communities wherever they live.'),
               ('What is thekua?', 'Thekua is the traditional Chhath prasad: a crisp sweet made from wheat flour, jaggery and ghee, offered in the soop along with fruits and sugarcane.'),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में छठ पूजा कब है?', f'चार दिन का छठ पर्व मंगलवार, 2 नवंबर {YEAR} (नहाय-खाय) और बुधवार, 3 नवंबर (खरना) से शुरू होकर गुरुवार, 4 नवंबर को संध्या अर्घ्य और शुक्रवार, 5 नवंबर को उषा अर्घ्य के साथ पूरा होगा। सूर्योदय और सूर्यास्त का समय जगह के हिसाब से बदलता है, स्थानीय पंचांग देखें।'),
               ('छठ पूजा क्यों मनाई जाती है?', 'छठ में सूर्य देव और छठी मइया की उपासना की जाती है, जीवन के लिए आभार जताया जाता है और परिवार की ख़ुशहाली मांगी जाती है। व्रती कठोर व्रत रखते हैं, जिसमें खरना के बाद लंबा निर्जला उपवास भी शामिल है, और नदी या तालाब में खड़े होकर डूबते और उगते सूरज को अर्घ्य देते हैं। यह मुख्य रूप से बिहार, झारखंड, पूर्वी उत्तर प्रदेश और नेपाल में मनाया जाता है, और इन इलाक़ों के लोग जहां भी रहें, वहां मनाते हैं।'),
               ('ठेकुआ क्या है?', 'ठेकुआ छठ का पारंपरिक प्रसाद है: गेहूं के आटे, गुड़ और घी से बनी कुरकुरी मिठाई, जो फलों और गन्ने के साथ सूप में चढ़ाई जाती है।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে ছট পুজো কবে?', f'চার দিনের ছট শুরু মঙ্গলবার, 2 নভেম্বর {YEAR} (নহায়-খায়) আর বুধবার, 3 নভেম্বর (খরনা) দিয়ে; বৃহস্পতিবার, 4 নভেম্বর সন্ধ্যা অর্ঘ্য আর শুক্রবার, 5 নভেম্বর ভোরে ঊষা অর্ঘ্য দিয়ে শেষ। সূর্যোদয় ও সূর্যাস্তের সময় জায়গা অনুযায়ী বদলায়, পঞ্জিকা দেখে নিন।'),
               ('ছট পুজো কেন পালন করা হয়?', 'ছটে সূর্যদেব আর ছঠি মাইয়ার আরাধনা হয়, জীবনের জন্য কৃতজ্ঞতা জানিয়ে পরিবারের মঙ্গল কামনা করা হয়। ব্রতীরা কঠোর উপবাস রাখেন, খরনার পর দীর্ঘ নির্জলা উপবাসও থাকে, আর নদী বা পুকুরে দাঁড়িয়ে অস্তগামী ও উদীয়মান সূর্যকে অর্ঘ্য দেন। মূলত বিহার, ঝাড়খণ্ড, পূর্ব উত্তরপ্রদেশ আর নেপালে পালিত হয়; কলকাতার গঙ্গার ঘাটেও বহু মানুষ ছট পালন করেন।'),
               ('ঠেকুয়া কী?', 'ঠেকুয়া ছটের চিরাচরিত প্রসাদ: আটা, গুড় আর ঘি দিয়ে তৈরি মুচমুচে মিষ্টি, যা ফল আর আখের সঙ্গে কুলোয় সাজিয়ে নিবেদন করা হয়।'),
               CARD_FAQ['bn']],
    })

# ---------------------------------------------------------------- Children's Day
O['childrens-day'] = dict(
    slug='childrens-day-wishes', motif='kite', iso=f'{YEAR}-11-14',
    palettes=[['#1d4ed8', '#7c3aed', '#ffffff', '#fde047'], ['#0f766e', '#0e7490', '#ffffff', '#fbbf24'], ['#be185d', '#ea580c', '#ffffff', '#fef08a']],
    name=("Children's Day", 'बाल दिवस', 'শিশু দিবস'),
    card=("Happy Children's Day", 'बाल दिवस की शुभकामनाएं', 'শুভ শিশু দিবস'),
    h1=("Children's Day Wishes", 'बाल दिवस की शुभकामनाएं', 'শিশু দিবসের শুভেচ্ছা'),
    date=(f"Sunday, 14 November {YEAR}: Pandit Jawaharlal Nehru's birth anniversary",
          f'रविवार, 14 नवंबर {YEAR}: पंडित जवाहरलाल नेहरू की जयंती',
          f'রবিবার, 14 নভেম্বর {YEAR}: পণ্ডিত জওহরলাল নেহরুর জন্মদিন'),
    sections={
        'en': [("Short Children's Day wishes", [
            "Happy Children's Day! Keep asking questions, keep laughing loudly and keep dreaming big.",
            "To every child: the world is better because you are curious. Happy Children's Day.",
            "May your days be full of play, your books full of wonder and your heart full of joy. Happy Children's Day!",
            "Happy Children's Day to the little ones who teach grown-ups how to be happy."]),
            ('For your child', [
            "To my child: you are my favourite person and my biggest teacher. Happy Children's Day.",
            "Grow at your own pace, love. We are proud of you just the way you are. Happy Children's Day.",
            "Always remember: mistakes are how we learn, and home is where you are loved no matter what.",
            "Today the chocolate is on me, and the homework can wait an hour. Happy Children's Day!"]),
            ('From teachers to students', [
            "To my students: your questions make my day. Happy Children's Day!",
            "Be curious, be kind, and never stop reading. Happy Children's Day, class!",
            'Every one of you has a spark. Keep it shining.']),
            ('For nieces, nephews and the little ones in the family', [
            "To my favourite niece and nephew: stay naughty, stay sweet. Happy Children's Day!",
            "Happy Children's Day to the kids who make every family gathering louder and happier.",
            "To the child in all of us: go and fly a kite today. Happy Children's Day."]),
            ('From schools and businesses', [
            "Happy Children's Day to all our young savers and their families. Small steps today, big dreams tomorrow.",
            "Wishing every child a safe, healthy and happy childhood. Happy Children's Day."]),
            ("Children's Day WhatsApp status", [
            "Let kids be kids. Happy Children's Day.",
            "Curious minds, happy hearts. Happy Children's Day.",
            'Once a child, always a child at heart.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'बाल दिवस की शुभकामनाएं! सवाल पूछते रहो, खुलकर हंसते रहो और बड़े सपने देखते रहो।',
            'हर बच्चे को: तुम्हारी जिज्ञासा से ही दुनिया बेहतर बनती है। बाल दिवस मुबारक।',
            'तुम्हारे दिन खेल से, किताबें अचरज से और दिल ख़ुशी से भरा रहे। बाल दिवस की शुभकामनाएं!',
            'उन नन्हे-मुन्नों को बाल दिवस की शुभकामनाएं, जो बड़ों को ख़ुश रहना सिखाते हैं।']),
            ('अपने बच्चे के लिए', [
            'मेरे बच्चे, तुम मेरे सबसे प्यारे इंसान भी हो और सबसे बड़े टीचर भी। बाल दिवस की शुभकामनाएं।',
            'अपनी रफ़्तार से बढ़ो। तुम जैसे हो, हमें तुम पर वैसे ही गर्व है। बाल दिवस मुबारक।',
            'हमेशा याद रखना: ग़लतियों से ही सीखते हैं, और घर वो जगह है जहां तुम्हें हर हाल में प्यार मिलेगा।',
            'आज चॉकलेट मेरी तरफ़ से, और होमवर्क एक घंटा रुक सकता है। हैप्पी चिल्ड्रन्स डे!']),
            ('शिक्षकों की ओर से विद्यार्थियों को', [
            'मेरे प्यारे विद्यार्थियो, तुम्हारे सवाल ही मेरा दिन बनाते हैं। बाल दिवस की शुभकामनाएं!',
            'जिज्ञासु बनो, दयालु बनो और पढ़ना कभी मत छोड़ो। बाल दिवस मुबारक!',
            'तुम सबमें एक चमक है, उसे यूं ही चमकने दो।']),
            ('परिवार के नन्हे सदस्यों के लिए', [
            'मेरी प्यारी भतीजी और नटखट भांजे को: शरारती रहो, मीठे रहो। बाल दिवस मुबारक!',
            'उन बच्चों को बाल दिवस की शुभकामनाएं जो हर पारिवारिक जमावड़े को और शोर भरा, और ख़ुशहाल बना देते हैं।',
            'हम सबके भीतर छुपे बच्चे को: आज एक पतंग ज़रूर उड़ाइए। बाल दिवस की शुभकामनाएं।']),
            ('स्कूलों और संस्थाओं की ओर से', [
            'हमारे सभी नन्हे बचतकर्ताओं और उनके परिवारों को बाल दिवस की शुभकामनाएं। आज छोटे क़दम, कल बड़े सपने।',
            'हर बच्चे को सुरक्षित, स्वस्थ और ख़ुशहाल बचपन मिले। बाल दिवस की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'बच्चों को बच्चा रहने दें। बाल दिवस मुबारक।',
            'जिज्ञासु मन, ख़ुश दिल। बाल दिवस की शुभकामनाएं।',
            'बचपन कभी जाता नहीं, बस दिल में कहीं छुप जाता है।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শিশু দিবসের শুভেচ্ছা! প্রশ্ন করতে থাকো, প্রাণ খুলে হাসো আর বড় স্বপ্ন দেখো।',
            'প্রতিটা শিশুকে: তোমাদের কৌতূহলেই পৃথিবীটা আরও সুন্দর হয়। শুভ শিশু দিবস।',
            'তোমার দিন ভরুক খেলায়, বই ভরুক বিস্ময়ে আর মন ভরুক আনন্দে। শুভ শিশু দিবস!',
            'যে ছোট্ট সোনারা বড়দের ভালো থাকতে শেখায়, তাদের সবাইকে শিশু দিবসের শুভেচ্ছা।']),
            ('নিজের সন্তানের জন্য', [
            'সোনা, তুই আমার সবচেয়ে প্রিয় মানুষ আর সবচেয়ে বড় শিক্ষকও। শুভ শিশু দিবস।',
            'নিজের গতিতে বড় হ। তুই যেমন, ঠিক তেমনভাবেই আমরা তোকে নিয়ে গর্বিত।',
            'সবসময় মনে রাখিস: ভুল থেকেই শেখা যায়, আর বাড়ি সেই জায়গা যেখানে তুই সবসময় ভালোবাসা পাবি।',
            'আজ চকোলেট আমার তরফ থেকে, হোমওয়ার্ক এক ঘণ্টা অপেক্ষা করতে পারে। শুভ শিশু দিবস!']),
            ('শিক্ষকদের তরফ থেকে ছাত্রছাত্রীদের', [
            'আমার প্রিয় ছাত্রছাত্রীরা, তোমাদের প্রশ্নই আমার দিনটা সুন্দর করে। শুভ শিশু দিবস!',
            'কৌতূহলী হও, সদয় হও, আর পড়া কখনো থামিয়ো না। শুভ শিশু দিবস।',
            'তোমাদের প্রত্যেকের মধ্যে একটা আলো আছে, সেটা জ্বালিয়ে রেখো।']),
            ('পরিবারের ছোটদের জন্য', [
            'আমার আদরের ভাইপো-ভাইঝিকে: দুষ্টু থাকো, মিষ্টি থাকো। শুভ শিশু দিবস!',
            'যে ছোটরা প্রতিটা পারিবারিক আড্ডাকে আরও হইচই আর আনন্দে ভরিয়ে দেয়, তাদের শিশু দিবসের শুভেচ্ছা।',
            'আমাদের সবার ভেতরের শিশুটিকে: আজ একটা ঘুড়ি ওড়ান। শুভ শিশু দিবস।']),
            ('স্কুল ও প্রতিষ্ঠানের তরফ থেকে', [
            'আমাদের সব ছোট্ট সঞ্চয়ী আর তাদের পরিবারকে শিশু দিবসের শুভেচ্ছা। আজ ছোট পা, কাল বড় স্বপ্ন।',
            'প্রতিটা শিশু পাক নিরাপদ, সুস্থ আর আনন্দময় শৈশব। শুভ শিশু দিবস।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ছোটদের ছোট থাকতে দিন। শুভ শিশু দিবস।',
            'কৌতূহলী মন, খুশি হৃদয়। শুভ শিশু দিবস।',
            'শৈশব কখনো চলে যায় না, শুধু মনের কোণে লুকিয়ে থাকে।'])],
    },
    money={
        'en': f'''<h2>Start your child's education fund today</h2>
                    <p>The best Children's Day gift is time, and in investing, time does most of the work. ₹2,500 a month in a SIP for 15 years grows to about <b>{inr(EDU_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Ways to begin:</p>
                    <ul>
                        <li>Find out what college may cost when your child is ready, using the <a href="inflation-calculator-india">inflation calculator</a>, then work back to a monthly amount with the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>For a daughter under 10, see what a <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi account</a> can build.</li>
                        <li>For a safe, long-term base, a <a href="ppf-calculator">PPF account</a> opened by a parent for the child is another option.</li>
                        <li>Let your child see the money grow. A savings goal they can track teaches more than any lecture.</li>
                    </ul>''',
        'hi': f'''<h2>आज ही बच्चे की पढ़ाई का फ़ंड शुरू करें</h2>
                    <p>बाल दिवस का सबसे अच्छा तोहफ़ा है समय, और निवेश में ज़्यादातर काम समय ही करता है। 15 साल तक हर महीने ₹2,500 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(EDU_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। शुरुआत ऐसे करें:</p>
                    <ul>
                        <li>बच्चे के कॉलेज जाने तक पढ़ाई कितनी महंगी होगी, <a href="/hi/inflation-calculator-india">महंगाई कैलकुलेटर</a> से देखें, फिर <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> से हर महीने की रकम निकालें।</li>
                        <li>10 साल से छोटी बेटी के लिए देखें <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि खाता</a> कितना बना सकता है।</li>
                        <li>सुरक्षित, लंबी अवधि के आधार के लिए माता-पिता द्वारा बच्चे के नाम पर खोला गया <a href="/hi/ppf-calculator">PPF खाता</a> भी एक विकल्प है।</li>
                        <li>बच्चे को पैसा बढ़ते हुए दिखाएं। जिस बचत लक्ष्य को वह ख़ुद देख सके, वह किसी भी भाषण से ज़्यादा सिखाता है।</li>
                    </ul>''',
        'bn': f'''<h2>আজই সন্তানের পড়াশোনার ফান্ড শুরু করুন</h2>
                    <p>শিশু দিবসের সেরা উপহার হলো সময়, আর বিনিয়োগে বেশিরভাগ কাজটা সময়ই করে। 15 বছর ধরে মাসে ₹2,500-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(EDU_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। শুরু করতে পারেন এভাবে:</p>
                    <ul>
                        <li>সন্তান কলেজে যাওয়ার সময় পড়াশোনার খরচ কত হতে পারে, দেখুন <a href="/bn/inflation-calculator-india">মূল্যবৃদ্ধি ক্যালকুলেটরে</a>, তারপর <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a> মাসিক অঙ্কটা বের করুন।</li>
                        <li>10 বছরের কম বয়সী মেয়ের জন্য দেখুন <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি অ্যাকাউন্ট</a> কত গড়তে পারে।</li>
                        <li>নিরাপদ, দীর্ঘ মেয়াদের ভিত হিসেবে বাবা-মায়ের খোলা সন্তানের নামে <a href="/bn/ppf-calculator">PPF অ্যাকাউন্ট</a>-ও একটা বিকল্প।</li>
                        <li>সন্তানকে টাকা বাড়তে দেখতে দিন। যে সঞ্চয়ের লক্ষ্য সে নিজে দেখতে পায়, তা যে-কোনো উপদেশের চেয়ে বেশি শেখায়।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f"When is Children's Day in {YEAR}?", f"Children's Day in India is on Sunday, 14 November {YEAR}. It falls on 14 November every year."),
               ("Why is Children's Day celebrated on 14 November?", "14 November is the birth anniversary of Pandit Jawaharlal Nehru, India's first Prime Minister, who was known for his fondness for children and was affectionately called Chacha Nehru. After his death in 1964, India began celebrating his birthday as Children's Day. Universal Children's Day, marked by the United Nations, is on 20 November."),
               ("What is a good Children's Day gift?", "Books, a game to play together, or something that grows with them, like a SIP, PPF or Sukanya Samriddhi account in their name. Pair it with a card made on this page."),
               CARD_FAQ['en']],
        'hi': [(f'{YEAR} में बाल दिवस कब है?', f'भारत में बाल दिवस रविवार, 14 नवंबर {YEAR} को है। यह हर साल 14 नवंबर को मनाया जाता है।'),
               ('बाल दिवस 14 नवंबर को क्यों मनाते हैं?', '14 नवंबर भारत के पहले प्रधानमंत्री पंडित जवाहरलाल नेहरू की जयंती है। बच्चों से उनके लगाव के कारण उन्हें प्यार से चाचा नेहरू कहा जाता था। 1964 में उनके निधन के बाद से भारत उनके जन्मदिन को बाल दिवस के रूप में मनाता है। संयुक्त राष्ट्र का विश्व बाल दिवस 20 नवंबर को होता है।'),
               ('बाल दिवस पर अच्छा तोहफ़ा क्या है?', 'किताबें, साथ खेलने का कोई खेल, या कुछ ऐसा जो उनके साथ बढ़े, जैसे उनके नाम पर SIP, PPF या सुकन्या समृद्धि खाता। साथ में इस पेज से बना कार्ड दें।'),
               CARD_FAQ['hi']],
        'bn': [(f'{YEAR} সালে শিশু দিবস কবে?', f'ভারতে শিশু দিবস রবিবার, 14 নভেম্বর {YEAR}। প্রতি বছর 14 নভেম্বরেই পালিত হয়।'),
               ('14 নভেম্বর শিশু দিবস কেন?', '14 নভেম্বর ভারতের প্রথম প্রধানমন্ত্রী পণ্ডিত জওহরলাল নেহরুর জন্মদিন। ছোটদের প্রতি তাঁর ভালোবাসার জন্য তাঁকে আদর করে চাচা নেহরু বলা হতো। 1964-এ তাঁর মৃত্যুর পর থেকে ভারত তাঁর জন্মদিনকে শিশু দিবস হিসেবে পালন করে। রাষ্ট্রসংঘের বিশ্ব শিশু দিবস 20 নভেম্বর।'),
               ('শিশু দিবসে ভালো উপহার কী?', 'বই, একসঙ্গে খেলার কোনো খেলা, বা এমন কিছু যা ওদের সঙ্গে বাড়ে, যেমন ওদের নামে SIP, PPF বা সুকন্যা সমৃদ্ধি অ্যাকাউন্ট। সঙ্গে এই পাতা থেকে বানানো কার্ড দিন।'),
               CARD_FAQ['bn']],
    })
