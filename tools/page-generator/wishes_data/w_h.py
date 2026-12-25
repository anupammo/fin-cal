"""Buddha Purnima, Jamai Shashthi, Onam, Kojagari Lakshmi Puja and Guru Nanak Jayanti.

2027 dates checked against Drik Panchang, Prokerala, OfficeHolidays and the central government 2027 holiday
calendar (via search), plus an astronomical tithi calculation for IST (sunrise at Kolkata).
Lunar dates can differ by a day between panchangs and regions; the date strings say so where it matters.
"""
from wish_helpers import YEAR, inr, sip_fv
O = {}

BP_SIP = sip_fv(1500, 12, 10)
JS_SIP = sip_fv(2000, 12, 5)
ONAM_LUMP = 10000 * 1.12 ** 10
EF_EXPENSE, EF_MONTHS_COVER, EF_SAVE = 30000, 6, 5000
EF_TARGET = EF_EXPENSE * EF_MONTHS_COVER
EF_TIME = -(-EF_TARGET // EF_SAVE)
LP_SIP = sip_fv(2000, 12, 15)
GN_SHARE = 2500
GN_YEAR_GIVE = GN_SHARE * 12
GN_SIP = sip_fv(GN_SHARE, 12, 10)

CARD_FAQ = {
    'en': 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and is made in your browser.',
    'hi': 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।',
    'bn': 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।',
}

# ---------------------------------------------------------------- Buddha Purnima
O['buddha-purnima'] = dict(
    slug='buddha-purnima-wishes', motif='lotus', iso=f'{YEAR}-05-20',
    palettes=[['#1e3a8a', '#3b82f6', '#ffffff', '#fde68a'], ['#7c2d12', '#c2410c', '#ffffff', '#fef3c7'], ['#134e4a', '#0f766e', '#ffffff', '#ccfbf1']],
    name=('Buddha Purnima', 'बुद्ध पूर्णिमा', 'বুদ্ধপূর্ণিমা'),
    card=('Happy Buddha Purnima', 'बुद्ध पूर्णिमा की हार्दिक शुभकामनाएं', 'শুভ বুদ্ধপূর্ণিমা'),
    h1=('Buddha Purnima Wishes', 'बुद्ध पूर्णिमा की शुभकामनाएं', 'বুদ্ধপূর্ণিমার শুভেচ্ছা'),
    date=(f'Thursday, 20 May {YEAR} (Vaishakha Purnima; some calendars outside India show 19 May)',
          f'गुरुवार, 20 मई {YEAR} (वैशाख पूर्णिमा; भारत से बाहर के कुछ कैलेंडर 19 मई बताते हैं)',
          f'বৃহস্পতিবার, 20 মে {YEAR} (বৈশাখী পূর্ণিমা; ভারতের বাইরের কিছু ক্যালেন্ডারে 19 মে)'),
    sections={
        'en': [('Short Buddha Purnima wishes', [
            'Happy Buddha Purnima. May this full moon bring you a quiet mind, a kind heart and a peaceful year.',
            'Wishing you a calm and gentle Buddha Purnima, with light in your home and peace in your thoughts.',
            'On Vesak, may compassion guide your words and patience guide your steps. Happy Buddha Jayanti.',
            'May the full moon of Vaishakha fill your evening with stillness and your days with kindness.']),
            ('For family', [
            'Maa, Papa: thank you for teaching us to be gentle before being right. Wishing you a peaceful Buddha Purnima.',
            'To my family lighting lamps together tonight: may our home stay calm, kind and full of understanding.',
            'Dadi, your quiet patience is the best lesson I have learnt. Wishing you good health and peace this Buddha Purnima.',
            'May this Buddha Purnima help us forgive small hurts at home and hold on to what really matters.']),
            ('For friends', [
            'To the friend who always says "breathe first, then decide": happy Buddha Purnima. Stay this wise.',
            'May this full moon give you a break from the noise and a little time for yourself. Happy Vesak, my friend.',
            'Wishing you less worry, more sleep and a heart lighter than it was last year. Happy Buddha Purnima.']),
            ('For colleagues and your boss', [
            'Wishing you and your family a peaceful Buddha Purnima. May clear thinking and calm teamwork carry us forward.',
            'Happy Buddha Purnima to the team. Here is to fewer rushed decisions and more thoughtful ones.',
            'To my manager: thank you for leading with patience. Wishing you a calm and joyful Buddha Purnima.']),
            ('For customers', [
            'Warm Buddha Purnima wishes to you and your family. Thank you for your trust; may peace and good health be with you.',
            'On this Buddha Purnima, we wish you a calm mind, steady progress and many reasons to smile.']),
            ('Buddha Purnima WhatsApp status', [
            'Full moon, quiet mind. Happy Buddha Purnima.',
            'Be kind. Be patient. Begin again. Happy Vesak.',
            'Light a lamp, let go of a grudge. Buddha Purnima peace to all.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'बुद्ध पूर्णिमा की हार्दिक शुभकामनाएं। यह पूर्णिमा आपके मन में शांति और दिल में करुणा भर दे।',
            'वैशाख की इस पूनम पर आपका घर रोशनी से और मन सुकून से भरा रहे। बुद्ध जयंती की शुभकामनाएं।',
            'करुणा आपकी बोली में हो और धैर्य आपके कदमों में। बुद्ध पूर्णिमा मंगलमय हो।',
            'शांत मन, साफ़ नीयत और सबके लिए दया, यही दुआ है इस बुद्ध पूर्णिमा पर।']),
            ('परिवार के लिए', [
            'मां-पापा, आपने हमें सिखाया कि सही होने से पहले नरम होना ज़रूरी है। बुद्ध पूर्णिमा की ढेरों शुभकामनाएं।',
            'आज शाम साथ बैठकर दीया जलाएंगे। हमारे घर में यूं ही अपनापन और समझदारी बनी रहे।',
            'दादी, आपका शांत धैर्य मेरी सबसे बड़ी सीख है। आपको अच्छी सेहत और सुकून भरी बुद्ध पूर्णिमा की शुभकामनाएं।',
            'इस बुद्ध पूर्णिमा छोटी-छोटी नाराज़गियां भुलाकर उन बातों को थामें जो सच में मायने रखती हैं।']),
            ('दोस्तों के लिए', [
            '"पहले सांस ले, फिर फ़ैसला कर", यह कहने वाले मेरे दोस्त को बुद्ध पूर्णिमा की शुभकामनाएं। ऐसा ही समझदार बना रह।',
            'इस पूर्णिमा तुझे भागदौड़ से थोड़ी फ़ुर्सत और अपने लिए थोड़ा वक़्त मिले। बुद्ध जयंती मुबारक, यार।',
            'कम चिंता, पूरी नींद और पिछले साल से हल्का दिल, तेरे लिए यही दुआ है। बुद्ध पूर्णिमा की शुभकामनाएं।']),
            ('साथियों और बॉस के लिए', [
            'आपको और आपके परिवार को बुद्ध पूर्णिमा की शुभकामनाएं। साफ़ सोच और शांत टीमवर्क से हम आगे बढ़ते रहें।',
            'पूरी टीम को बुद्ध पूर्णिमा की शुभकामनाएं। जल्दबाज़ी के फ़ैसले कम हों और सोचे-समझे फ़ैसले ज़्यादा।',
            'सर, धैर्य से टीम को संभालने के लिए धन्यवाद। आपको शांति और ख़ुशी भरी बुद्ध पूर्णिमा की शुभकामनाएं।']),
            ('ग्राहकों के लिए', [
            'आपको और आपके परिवार को बुद्ध पूर्णिमा की हार्दिक शुभकामनाएं। आपके भरोसे के लिए धन्यवाद, आप सदा स्वस्थ और प्रसन्न रहें।',
            'बुद्ध पूर्णिमा पर हम आपके शांत मन, लगातार तरक़्क़ी और मुस्कुराने की ढेरों वजहों की कामना करते हैं।']),
            ('व्हाट्सऐप स्टेटस', [
            'पूरा चांद, शांत मन। बुद्ध पूर्णिमा की शुभकामनाएं।',
            'दया रखो, धैर्य रखो, फिर से शुरू करो।',
            'एक दीया जलाओ, एक गिला छोड़ो। बुद्ध पूर्णिमा मंगलमय हो।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ বুদ্ধপূর্ণিমা। এই পূর্ণিমা আপনার মনে শান্তি আর হৃদয়ে করুণা এনে দিক।',
            'বৈশাখী পূর্ণিমার আলোয় ঘর ভরে উঠুক, মন থাকুক স্থির। বুদ্ধ জয়ন্তীর শুভেচ্ছা।',
            'কথায় থাকুক করুণা, পায়ে পায়ে ধৈর্য। বুদ্ধপূর্ণিমার আন্তরিক শুভেচ্ছা।',
            'শান্ত মন, পরিষ্কার মনোভাব আর সবার প্রতি দয়া, এই বুদ্ধপূর্ণিমায় এটুকুই কামনা।']),
            ('পরিবারের জন্য', [
            'মা, বাবা: ঠিক হওয়ার আগে নরম হতে শিখিয়েছ তোমরাই। বুদ্ধপূর্ণিমার অনেক শুভেচ্ছা।',
            'আজ সন্ধেয় সবাই মিলে প্রদীপ জ্বালাব। আমাদের বাড়িতে এমনই বোঝাপড়া আর মায়া থাকুক।',
            'ঠাকুমা, তোমার চুপচাপ ধৈর্যই আমার সবচেয়ে বড় শিক্ষা। ভালো থেকো, শুভ বুদ্ধপূর্ণিমা।',
            'এই বুদ্ধপূর্ণিমায় ছোটখাটো অভিমান ভুলে, যা সত্যিই জরুরি সেগুলো আঁকড়ে থাকি।']),
            ('বন্ধুদের জন্য', [
            '"আগে শ্বাস নে, তারপর ঠিক কর" বলা বন্ধুটাকে শুভ বুদ্ধপূর্ণিমা। এমনই বুঝদার থাকিস।',
            'এই পূর্ণিমায় তোর ছুটোছুটির মাঝে একটু অবসর আর নিজের জন্য খানিক সময় মিলুক। শুভেচ্ছা রইল, বন্ধু।',
            'কম দুশ্চিন্তা, ভরপুর ঘুম আর গত বছরের চেয়ে হালকা মন, তোর জন্য এটুকুই চাই। শুভ বুদ্ধপূর্ণিমা।']),
            ('সহকর্মী ও বসের জন্য', [
            'আপনাকে ও আপনার পরিবারকে বুদ্ধপূর্ণিমার শুভেচ্ছা। পরিষ্কার ভাবনা আর শান্ত টিমওয়ার্কে এগিয়ে চলি।',
            'পুরো টিমকে শুভ বুদ্ধপূর্ণিমা। তাড়াহুড়োর সিদ্ধান্ত কমুক, ভেবেচিন্তে নেওয়া সিদ্ধান্ত বাড়ুক।',
            'ধৈর্য নিয়ে টিম সামলানোর জন্য ধন্যবাদ, স্যর। আপনাকে শান্তি আর আনন্দে ভরা বুদ্ধপূর্ণিমার শুভেচ্ছা।']),
            ('গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে বুদ্ধপূর্ণিমার আন্তরিক শুভেচ্ছা। আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ।',
            'বুদ্ধপূর্ণিমায় আপনার সুস্বাস্থ্য, শান্ত মন আর স্থির উন্নতি কামনা করি।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'পূর্ণ চাঁদ, শান্ত মন। শুভ বুদ্ধপূর্ণিমা।',
            'দয়া রাখো, ধৈর্য রাখো, আবার শুরু করো।',
            'একটা প্রদীপ জ্বালাও, একটা অভিমান ছাড়ো। শুভ বুদ্ধপূর্ণিমা।'])],
    },
    money={
        'en': f'''<h2>A calm mind makes calmer money decisions</h2>
                    <p>Buddha Purnima is a day for stillness, and a still mind buys less on impulse. Money you do not spend in a rush can quietly grow instead: ₹1,500 a month in a SIP for 10 years becomes about <b>{inr(BP_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). A few calm habits:</p>
                    <ul>
                        <li>Wait a day before any non-essential purchase. If you still want it tomorrow, it fits the budget.</li>
                        <li>Turn the money you saved into a small monthly SIP. Try your own numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>See how rising prices change what your savings will buy with the <a href="inflation-calculator-india">inflation calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>शांत मन, समझदार ख़र्च</h2>
                    <p>बुद्ध पूर्णिमा ठहराव का दिन है, और ठहरा हुआ मन जल्दबाज़ी में कम ख़रीदता है। जो पैसा जल्दबाज़ी में ख़र्च नहीं होता, वह चुपचाप बढ़ सकता है: 10 साल तक हर महीने ₹1,500 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(BP_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। कुछ शांत आदतें:</p>
                    <ul>
                        <li>किसी भी ग़ैर-ज़रूरी ख़रीद से पहले एक दिन रुकें। कल भी चाहिए लगे, तभी बजट में रखें।</li>
                        <li>बचे हुए पैसे से छोटी मासिक SIP शुरू करें। अपने आंकड़े <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                        <li>बढ़ती महंगाई आपकी बचत की ख़रीदने की ताक़त कितनी घटाती है, यह <a href="/hi/inflation-calculator-india">महंगाई कैलकुलेटर</a> से समझें।</li>
                    </ul>''',
        'bn': f'''<h2>শান্ত মন, বুঝেশুনে খরচ</h2>
                    <p>বুদ্ধপূর্ণিমা স্থিরতার দিন, আর স্থির মন হুটহাট কম কেনে। তাড়াহুড়োয় খরচ না হওয়া টাকা চুপচাপ বাড়তে পারে: 10 বছর ধরে মাসে ₹1,500-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(BP_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। কয়েকটা শান্ত অভ্যেস:</p>
                    <ul>
                        <li>অপ্রয়োজনীয় কিছু কেনার আগে একদিন অপেক্ষা করুন। কালও দরকার মনে হলে তবেই বাজেটে রাখুন।</li>
                        <li>বাঁচানো টাকায় একটা ছোট মাসিক SIP শুরু করুন। নিজের হিসেব দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>দাম বাড়লে সঞ্চয়ের কেনার ক্ষমতা কতটা কমে, দেখে নিন <a href="/bn/inflation-calculator-india">মূল্যস্ফীতি ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Buddha Purnima in {YEAR}?', f'Buddha Purnima is on Thursday, 20 May {YEAR}, the full moon (Purnima) of the month of Vaishakha. In India the Purnima tithi runs from the afternoon of 19 May to the afternoon of 20 May, so some calendars outside India list 19 May.'),
               ('What does Buddha Purnima mark?', 'It marks the birth anniversary of Gautama Buddha. Many Buddhists also remember his enlightenment and his passing on this full moon, which is why it is also called Vesak or Buddha Jayanti.'),
               ('How is Buddha Purnima celebrated?', 'People visit monasteries and viharas, offer flowers and lamps, listen to teachings, meditate and share food and charity. Bodh Gaya, Sarnath, Lumbini and Kushinagar see large gatherings. Many families wear white and keep the day simple.'),
               ('Can I make a Buddha Purnima card with my name?', CARD_FAQ['en'])],
        'hi': [(f'{YEAR} में बुद्ध पूर्णिमा कब है?', f'बुद्ध पूर्णिमा गुरुवार, 20 मई {YEAR} को है, जो वैशाख मास की पूर्णिमा है। भारत में पूर्णिमा तिथि 19 मई की दोपहर से 20 मई की दोपहर तक रहती है, इसलिए भारत से बाहर के कुछ कैलेंडर 19 मई बताते हैं।'),
               ('बुद्ध पूर्णिमा क्यों मनाई जाती है?', 'यह गौतम बुद्ध की जयंती है। बहुत से बौद्ध इसी पूर्णिमा को उनके ज्ञान प्राप्त करने और महापरिनिर्वाण को भी याद करते हैं, इसलिए इसे वेसाक या बुद्ध जयंती भी कहते हैं।'),
               ('बुद्ध पूर्णिमा कैसे मनाई जाती है?', 'लोग विहारों और मठों में जाते हैं, फूल और दीये चढ़ाते हैं, उपदेश सुनते हैं, ध्यान करते हैं और भोजन व दान बांटते हैं। बोधगया, सारनाथ, लुंबिनी और कुशीनगर में बड़ी संख्या में श्रद्धालु आते हैं। कई परिवार सफ़ेद कपड़े पहनकर दिन सादगी से बिताते हैं।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', CARD_FAQ['hi'])],
        'bn': [(f'{YEAR} সালে বুদ্ধপূর্ণিমা কবে?', f'বুদ্ধপূর্ণিমা বৃহস্পতিবার, 20 মে {YEAR}, বৈশাখ মাসের পূর্ণিমায়। ভারতে পূর্ণিমা তিথি 19 মে দুপুর থেকে 20 মে দুপুর পর্যন্ত, তাই ভারতের বাইরের কিছু ক্যালেন্ডারে 19 মে লেখা থাকে।'),
               ('বুদ্ধপূর্ণিমা কেন পালন করা হয়?', 'এটি গৌতম বুদ্ধের জন্মজয়ন্তী। অনেক বৌদ্ধ এই পূর্ণিমায় তাঁর বোধিলাভ ও মহাপরিনির্বাণও স্মরণ করেন, তাই একে বৈশাখী পূর্ণিমা বা বুদ্ধ জয়ন্তীও বলা হয়।'),
               ('বুদ্ধপূর্ণিমা কীভাবে পালন করা হয়?', 'মানুষ বিহার ও মঠে যান, ফুল আর প্রদীপ দেন, উপদেশ শোনেন, ধ্যান করেন, খাবার আর দান ভাগ করে নেন। বুদ্ধগয়া, সারনাথ, লুম্বিনী আর কুশীনগরে বহু মানুষ আসেন। অনেক পরিবার সাদা পোশাক পরে দিনটা সাদামাটা ভাবে কাটান।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', CARD_FAQ['bn'])],
    })

# ---------------------------------------------------------------- Jamai Shashthi
O['jamai-shashthi'] = dict(
    slug='jamai-shashthi-wishes', motif='heart', iso=f'{YEAR}-06-10',
    palettes=[['#9a3412', '#ea580c', '#ffffff', '#fef08a'], ['#831843', '#be185d', '#ffffff', '#fde68a'], ['#14532d', '#15803d', '#ffffff', '#fde047']],
    name=('Jamai Shashthi', 'जमाई षष्ठी', 'জামাইষষ্ঠী'),
    card=('Shubho Jamai Shashthi', 'जमाई षष्ठी की हार्दिक शुभकामनाएं', 'শুভ জামাইষষ্ঠী'),
    h1=('Jamai Shashthi Wishes', 'जमाई षष्ठी की शुभकामनाएं', 'জামাইষষ্ঠীর শুভেচ্ছা'),
    date=(f'Thursday, 10 June {YEAR} (Jyeshtha Shukla Shashthi; one online calendar lists Wednesday, 9 June, so check your Bengali panjika)',
          f'गुरुवार, 10 जून {YEAR} (ज्येष्ठ शुक्ल षष्ठी; एक ऑनलाइन पंचांग बुधवार, 9 जून बताता है, बंगाली पंजिका से मिला लें)',
          f'বৃহস্পতিবার, 10 জুন {YEAR} (জ্যৈষ্ঠ মাসের শুক্লা ষষ্ঠী; একটি অনলাইন পঞ্জিকায় বুধবার, 9 জুন লেখা, তাই বাড়ির পঞ্জিকা মিলিয়ে নিন)'),
    sections={
        'en': [('Short Jamai Shashthi wishes', [
            'Happy Jamai Shashthi! May your plate be full, your in-laws proud and your year sweet as mishti doi.',
            'Wishing our dear jamai a long, healthy life and a heart that always feels at home with us. Shubho Jamai Shashthi.',
            'May Ma Shashthi bless our family with health, laughter and many more long lunches together.',
            'Shubho Jamai Shashthi! Mango season, a full table and family all around: what more could anyone ask?']),
            ('From in-laws to the son-in-law', [
            'Dear son-in-law, you came into our family as a guest and stayed as a son. Happy Jamai Shashthi, beta.',
            'We tied the yellow thread, waved the palm-leaf fan and prayed for your long life. Stay happy, our jamai.',
            'Thank you for taking such good care of our daughter. This Jamai Shashthi, our blessings are as big as the ilish on your plate.',
            'From your shashuri: I have been cooking since dawn, so please eat slowly and leave nothing. Happy Jamai Shashthi!']),
            ('From the son-in-law to his in-laws', [
            'Ma, Baba: thank you for treating me like your own son and feeding me like a king. Pranam on Jamai Shashthi.',
            "No restaurant in the city comes close to Ma's kitchen on Jamai Shashthi. Thank you for the love on every plate.",
            'Today you bless me, but the real blessing is being part of this family. Happy Jamai Shashthi, Ma and Baba.']),
            ('From the wife', [
            "To my husband, on your big day at my parents' home: enjoy the attention, it ends tomorrow! Happy Jamai Shashthi.",
            'Thank you for loving my parents as your own. Ma has been planning your menu for a week. Happy Jamai Shashthi.',
            'We are far from my parents this year, so I made the payesh myself. Happy Jamai Shashthi, my dear jamai.']),
            ('Funny food lines', [
            "Shashuri's menu: ilish bhapa, chingri malaikari, kosha mangsho, payesh and five kinds of mishti. Jamai's plan: no lunch tomorrow.",
            'Dear jamai, the fruits on that platter took Baba three trips to the market. Not one lychee should come back.',
            'Jamai Shashthi rule number one: when Ma says "ar ektu", you say yes. There is no rule number two.']),
            ('Jamai Shashthi WhatsApp status', [
            'Ilish on the plate, mango in the bowl, family at the table. Shubho Jamai Shashthi.',
            'Today the jamai is king. Tomorrow, back to washing dishes.',
            'Blessed with in-laws who feed me like their own. Happy Jamai Shashthi.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'जमाई षष्ठी की हार्दिक शुभकामनाएं! थाली भरी रहे, ससुराल का प्यार बना रहे और साल मिष्टी दोई जैसा मीठा हो।',
            'हमारे प्यारे दामाद को लंबी उम्र और अच्छी सेहत की दुआ। आप हमारे घर में हमेशा अपनापन महसूस करें।',
            'षष्ठी माता हमारे पूरे परिवार को सेहत, हंसी और साथ बैठकर खाने के ढेरों मौके दें।',
            'आम का मौसम, सजी हुई थाली और चारों ओर अपने लोग। शुभो जमाई षष्ठी!']),
            ('सास-ससुर की ओर से दामाद को', [
            'बेटा, आप हमारे घर मेहमान बनकर आए थे और बेटे बनकर रह गए। जमाई षष्ठी की ढेरों शुभकामनाएं।',
            'हल्दी का धागा बांधा, ताड़ के पंखे से हवा की और आपकी लंबी उम्र की प्रार्थना की। सदा ख़ुश रहिए, दामाद जी।',
            'हमारी बेटी का इतना ख़याल रखने के लिए शुक्रिया। आज हमारा आशीर्वाद आपकी थाली की इलिश जितना बड़ा है।',
            'सासू मां की ओर से: सुबह से रसोई में हूं, तो आराम से खाइए और कुछ मत छोड़िए। जमाई षष्ठी मुबारक!']),
            ('दामाद की ओर से ससुराल को', [
            'मां, बाबा, मुझे अपना बेटा मानने और राजा की तरह खिलाने के लिए धन्यवाद। जमाई षष्ठी पर प्रणाम।',
            'शहर का कोई रेस्टोरेंट जमाई षष्ठी पर मां की रसोई का मुक़ाबला नहीं कर सकता। हर निवाले में बसे प्यार के लिए शुक्रिया।',
            'आज आप मुझे आशीर्वाद दे रहे हैं, पर असली आशीर्वाद तो इस परिवार का हिस्सा होना है।']),
            ('पत्नी की ओर से', [
            'मेरे मायके में आज आपका बड़ा दिन है, जी भरकर ख़ातिर करवा लीजिए, कल से फिर वही रूटीन! जमाई षष्ठी की शुभकामनाएं।',
            'मेरे मम्मी-पापा को अपने मम्मी-पापा जैसा प्यार देने के लिए शुक्रिया। मां हफ़्ते भर से आपका मेन्यू बना रही हैं।',
            'इस बार हम मायके से दूर हैं, तो पायेश मैंने ख़ुद बनाई है। जमाई षष्ठी मुबारक हो, मेरे प्यारे दामाद जी।']),
            ('खाने पर मज़ेदार लाइनें', [
            'सासू मां का मेन्यू: इलिश भापा, चिंगड़ी मलाईकारी, कोशा मांगशो, पायेश और पांच तरह की मिठाई। दामाद का प्लान: कल का लंच कैंसल।',
            'दामाद जी, उस फल की थाली के लिए पापा तीन बार बाज़ार गए हैं। एक भी लीची वापस नहीं आनी चाहिए।',
            'जमाई षष्ठी का पहला नियम: सास कहें "थोड़ा और", तो जवाब हां ही है। दूसरा कोई नियम नहीं।']),
            ('व्हाट्सऐप स्टेटस', [
            'थाली में इलिश, कटोरी में आम, साथ में पूरा परिवार। शुभो जमाई षष्ठी।',
            'आज दामाद राजा है, कल फिर बर्तन धोने की बारी।',
            'ऐसा ससुराल मिला है जो अपने बेटे की तरह खिलाता है। जमाई षष्ठी की शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ জামাইষষ্ঠী! পাত ভরা থাকুক, শ্বশুরবাড়ির আদর থাকুক, বছরটা হোক মিষ্টি দইয়ের মতো মিষ্টি।',
            'আমাদের আদরের জামাইয়ের দীর্ঘ আয়ু আর সুস্বাস্থ্য কামনা করি। শুভ জামাইষষ্ঠী।',
            'মা ষষ্ঠী সবাইকে ভালো রাখুন, সংসার ভরে থাকুক হাসি আর একসঙ্গে খাওয়ার আনন্দে।',
            'আমের মরসুম, সাজানো থালা আর চারপাশে আপনজন। জামাইষষ্ঠীর অনেক শুভেচ্ছা।',
            'জ্যৈষ্ঠের গরমে তালপাতার পাখার হাওয়া আর শাশুড়িমায়ের আশীর্বাদ, দুটোই প্রাণ জুড়োয়। শুভ জামাইষষ্ঠী।']),
            ('শ্বশুর-শাশুড়ির তরফে জামাইকে', [
            'বাবা, তুমি এ বাড়িতে এসেছিলে অতিথি হয়ে, থেকে গেলে ছেলে হয়ে। জামাইষষ্ঠীর অনেক আশীর্বাদ রইল।',
            'হলুদ সুতো বেঁধে দিলাম, পাখার বাতাস করলাম, মা ষষ্ঠীর কাছে তোমার দীর্ঘ আয়ু চাইলাম। ভালো থেকো, বাবা।',
            'আমাদের মেয়েকে এত যত্নে রাখার জন্য ধন্যবাদ। আজ আশীর্বাদ তোমার পাতের ইলিশের মতোই বড়।',
            'শাশুড়িমায়ের তরফে: ভোর থেকে রান্নাঘরে আছি, তাই আস্তে আস্তে খাও, কিছু ফেলে রেখো না কিন্তু!',
            'শ্বশুরমশাইয়ের তরফে: বাজারের সেরা ইলিশটা তোমার জন্যই এনেছি। জামাইষষ্ঠীতে প্রাণভরে আশীর্বাদ করি।']),
            ('জামাইয়ের তরফে শ্বশুরবাড়িকে', [
            'মা, বাবা: নিজের ছেলের মতো ভালোবাসার জন্য আর রাজার মতো খাওয়ানোর জন্য ধন্যবাদ। জামাইষষ্ঠীতে প্রণাম নিও।',
            'শহরের কোনো রেস্তোরাঁ জামাইষষ্ঠীর দিনে মায়ের রান্নাঘরের ধারেকাছে আসে না। প্রতিটা পদে যে ভালোবাসা, তার জন্য কৃতজ্ঞ।',
            'আজ আপনারা আমায় আশীর্বাদ করছেন, কিন্তু আসল আশীর্বাদ তো এই পরিবারের একজন হতে পারা।',
            'অফিস থেকে ছুটি নিয়েছি শুধু এই দিনটার জন্য। মা, এবারও কি পাঁচ রকম মিষ্টি? প্রণাম নিও।']),
            ('স্ত্রীর তরফে', [
            'আজ বাপের বাড়িতে তোমার রাজকীয় দিন, যত পারো আদর খেয়ে নাও, কাল থেকে আবার সেই রুটিন! শুভ জামাইষষ্ঠী।',
            'আমার মা-বাবাকে নিজের মা-বাবার মতো ভালোবাসার জন্য ধন্যবাদ। মা এক সপ্তাহ ধরে তোমার মেনু বানাচ্ছে।',
            'এবার আমরা বাপের বাড়ি থেকে অনেক দূরে, তাই পায়েসটা আমিই রেঁধেছি। শুভ জামাইষষ্ঠী, আমার প্রিয় জামাই।']),
            ('খাওয়াদাওয়ার মজার লাইন', [
            'শাশুড়িমায়ের মেনু: ইলিশ ভাপা, চিংড়ির মালাইকারি, কষা মাংস, পায়েস আর পাঁচ রকম মিষ্টি। জামাইয়ের প্ল্যান: কাল দুপুরের খাওয়া বাদ।',
            'জামাই, ওই ফলের থালার জন্য বাবা তিনবার বাজারে গেছে। একটা লিচুও যেন ফেরত না আসে।',
            'জামাইষষ্ঠীর এক নম্বর নিয়ম: শাশুড়ি বললেন "আর একটু", উত্তর হবে "হ্যাঁ"। দু নম্বর নিয়ম নেই।',
            'আম, জাম, কাঁঠাল, লিচু সাজিয়ে বসে আছেন মা। জামাই, আজ ডায়েটের কথা মুখেও আনবে না।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'পাতে ইলিশ, বাটিতে আম, পাশে গোটা পরিবার। শুভ জামাইষষ্ঠী।',
            'আজ জামাই রাজা, কাল আবার বাসন মাজার পালা।',
            'নিজের ছেলের মতো খাওয়ায় এমন শ্বশুরবাড়ি পেয়েছি। শুভ জামাইষষ্ঠী।',
            'তালপাতার পাখা, হলুদ সুতো আর মায়ের আশীর্বাদ। জামাইষষ্ঠী মানেই ভালোবাসা।'])],
    },
    money={
        'en': f'''<h2>A gift that keeps growing</h2>
                    <p>Jamai Shashthi gifts often end up as one more shirt or gadget. A gift with a purpose lasts longer: ₹2,000 a month in a SIP towards a shared family goal grows to about <b>{inr(JS_SIP)}</b> in 5 years at an assumed 12% a year (returns are not guaranteed). Some smart gifting ideas:</p>
                    <ul>
                        <li>Fix a gift budget before you go to the market, for both sides of the family, so the day stays happy and the month stays comfortable.</li>
                        <li>Start a goal together, such as a family trip or a child's education, and work out the monthly amount with the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>Prefer a fixed return? A small <a href="rd-calculator">recurring deposit</a> in the family's name is a simple start.</li>
                        <li>If there is a daughter under 10 in the family, see what a <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi account</a> can build.</li>
                    </ul>''',
        'hi': f'''<h2>ऐसा तोहफ़ा जो बढ़ता रहे</h2>
                    <p>जमाई षष्ठी के तोहफ़े अक्सर एक और शर्ट या गैजेट बनकर रह जाते हैं। मक़सद वाला तोहफ़ा ज़्यादा टिकता है: परिवार के किसी साझा लक्ष्य के लिए हर महीने ₹2,000 की SIP, अनुमानित 12% सालाना पर 5 साल में लगभग <b>{inr(JS_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। समझदारी से तोहफ़े देने के कुछ तरीक़े:</p>
                    <ul>
                        <li>बाज़ार जाने से पहले दोनों परिवारों के तोहफ़ों का बजट तय करें, ताकि दिन भी ख़ुशी से बीते और महीना भी आराम से।</li>
                        <li>साथ मिलकर कोई लक्ष्य शुरू करें, जैसे परिवार की यात्रा या बच्चे की पढ़ाई, और मासिक रक़म <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> से निकालें।</li>
                        <li>तय रिटर्न चाहिए? परिवार के नाम छोटी-सी <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> आसान शुरुआत है।</li>
                        <li>परिवार में 10 साल से छोटी बेटी है, तो देखें कि <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि खाता</a> कितना बना सकता है।</li>
                    </ul>''',
        'bn': f'''<h2>এমন উপহার, যা বাড়তেই থাকে</h2>
                    <p>জামাইষষ্ঠীর উপহার প্রায়ই আরেকটা জামা বা গ্যাজেট হয়ে থেকে যায়। উদ্দেশ্য থাকা উপহার বেশিদিন টেকে: পরিবারের কোনো যৌথ লক্ষ্যের জন্য মাসে ₹2,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে 5 বছরে প্রায় <b>{inr(JS_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। বুঝেশুনে উপহার দেওয়ার কয়েকটা উপায়:</p>
                    <ul>
                        <li>বাজারে যাওয়ার আগেই দুই বাড়ির উপহারের বাজেট ঠিক করে নিন, তাহলে দিনটাও আনন্দে কাটবে, মাসটাও স্বস্তিতে।</li>
                        <li>একসঙ্গে একটা লক্ষ্য শুরু করুন, যেমন পরিবারের বেড়াতে যাওয়া বা বাচ্চার পড়াশোনা, আর মাসিক টাকার হিসেব করুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                        <li>নির্দিষ্ট রিটার্ন চাইলে পরিবারের নামে একটা ছোট <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> সহজ শুরু।</li>
                        <li>বাড়িতে 10 বছরের কম বয়সী মেয়ে থাকলে দেখুন <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি অ্যাকাউন্ট</a> কতটা গড়তে পারে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Jamai Shashthi in {YEAR}?', f'Jamai Shashthi is on Thursday, 10 June {YEAR}, the sixth day (Shashthi) of the bright half of the Bengali month of Jyeshtha. One online calendar lists Wednesday, 9 June, so families usually follow their own Bengali panjika.'),
               ('What is Jamai Shashthi?', 'It is a Bengali festival for sons-in-law. On this day the mother-in-law worships Ma Shashthi, a goddess prayed to for the well-being of children, and then blesses her daughter and son-in-law, who visit the family home.'),
               ('How is Jamai Shashthi celebrated?', 'The mother-in-law often fasts in the morning, ties a turmeric-dyed thread on the jamai\'s wrist, blesses him with paddy and durba grass and fans him with a palm-leaf fan. Then comes a feast: seasonal fruits such as mango, lychee and jackfruit, fish like ilish and prawns, meat, payesh and many sweets. The jamai usually brings gifts too.'),
               ('Can I make a Jamai Shashthi card with my name?', CARD_FAQ['en'])],
        'hi': [(f'{YEAR} में जमाई षष्ठी कब है?', f'जमाई षष्ठी गुरुवार, 10 जून {YEAR} को है, जो ज्येष्ठ मास के शुक्ल पक्ष की षष्ठी है। एक ऑनलाइन पंचांग बुधवार, 9 जून बताता है, इसलिए परिवार आम तौर पर अपनी बंगाली पंजिका मानते हैं।'),
               ('जमाई षष्ठी क्या है?', 'यह बंगाल का एक त्योहार है जो दामाद के सम्मान में मनाया जाता है। इस दिन सास षष्ठी माता की पूजा करती हैं, जिन्हें बच्चों की कुशलता के लिए पूजा जाता है, और फिर घर आए बेटी-दामाद को आशीर्वाद देती हैं।'),
               ('जमाई षष्ठी कैसे मनाई जाती है?', 'सास अक्सर सुबह व्रत रखती हैं, दामाद की कलाई पर हल्दी से रंगा धागा बांधती हैं, धान और दूब से आशीर्वाद देती हैं और ताड़ के पत्ते के पंखे से हवा करती हैं। फिर दावत होती है: आम, लीची, कटहल जैसे मौसमी फल, इलिश और झींगा मछली, मटन, पायेश और ढेर सारी मिठाइयां। दामाद भी तोहफ़े लेकर आते हैं।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', CARD_FAQ['hi'])],
        'bn': [(f'{YEAR} সালে জামাইষষ্ঠী কবে?', f'জামাইষষ্ঠী বৃহস্পতিবার, 10 জুন {YEAR}, জ্যৈষ্ঠ মাসের শুক্লা ষষ্ঠীতে। একটি অনলাইন পঞ্জিকায় বুধবার, 9 জুন দেখানো হয়েছে, তাই বাড়ির পঞ্জিকা মিলিয়ে নেওয়াই ভালো।'),
               ('জামাইষষ্ঠী কী?', 'এটি বাঙালির জামাই আদরের পার্বণ। এদিন শাশুড়িমা মা ষষ্ঠীর পুজো করেন, যিনি সন্তানের মঙ্গলের দেবী, তারপর বাড়িতে আসা মেয়ে-জামাইকে আশীর্বাদ করেন। একে অরণ্যষষ্ঠীও বলা হয়।'),
               ('জামাইষষ্ঠী কীভাবে পালন করা হয়?', 'শাশুড়িমা সকালে উপোস রেখে পুজো করেন, জামাইয়ের হাতে হলুদ সুতো বেঁধে দেন, ধান-দূর্বা দিয়ে আশীর্বাদ করেন আর তালপাতার পাখায় বাতাস করেন। তারপর ভূরিভোজ: আম, জাম, লিচু, কাঁঠালের থালা, ইলিশ, চিংড়ি, মাংস, পায়েস আর নানা রকম মিষ্টি। জামাইও সঙ্গে উপহার নিয়ে আসেন।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', CARD_FAQ['bn'])],
    })

# ---------------------------------------------------------------- Onam
O['onam'] = dict(
    slug='onam-wishes', motif='flower', iso=f'{YEAR}-09-12',
    palettes=[['#14532d', '#16a34a', '#ffffff', '#fde047'], ['#9a3412', '#ea580c', '#ffffff', '#fef9c3'], ['#713f12', '#a16207', '#ffffff', '#fef3c7']],
    name=('Onam', 'ओणम', 'ওনাম'),
    card=('Happy Onam', 'ओणम की हार्दिक शुभकामनाएं', 'শুভ ওনাম'),
    h1=('Onam Wishes: Happy Onam', 'ओणम की शुभकामनाएं', 'ওনামের শুভেচ্ছা'),
    date=(f'Sunday, 12 September {YEAR} (Thiruvonam, the main day; celebrations begin about ten days earlier with Atham)',
          f'रविवार, 12 सितंबर {YEAR} (तिरुवोणम, मुख्य दिन; उत्सव लगभग दस दिन पहले अत्तम से शुरू होता है)',
          f'রবিবার, 12 সেপ্টেম্বর {YEAR} (থিরুওনাম, মূল দিন; উৎসব শুরু হয় প্রায় দশ দিন আগে অত্তম থেকে)'),
    sections={
        'en': [('Short Onam wishes', [
            'Happy Onam! May your pookalam be bright, your sadya be generous and your home full of laughter.',
            'Onashamsakal! Wishing you a harvest of good health, good news and good company this Onam.',
            'May the spirit of King Mahabali bring fairness, plenty and joy to every home. Happy Onam.',
            'A banana leaf, twenty-odd dishes and the people you love. Wishing you a happy, happy Onam.']),
            ('For family', [
            'Amma, Achan: the pookalam is ready and the payasam smells perfect. Thank you for every Onam you made special.',
            'To my family: may our sadya always be this long and our fights over the last pappadam this short. Happy Onam!',
            'Wishing my grandparents a peaceful Onam. Your stories of Onam from long ago are my favourite part of the festival.']),
            ('For friends', [
            'To my friend who eats sadya in the right order and judges everyone else: Happy Onam, you expert.',
            'May this Onam bring you new clothes, old friends and two helpings of payasam. Onashamsakal!',
            'Swing high, laugh loud and save me a seat at the sadya. Happy Onam, my friend.']),
            ('For colleagues and your boss', [
            'Wishing you and your family a joyful Onam. May the year ahead be as rich and well-planned as a good sadya.',
            'Happy Onam to the whole team. Like the oarsmen of a snake boat, may we keep pulling in the same rhythm.',
            'To my boss: thank you for the Onam leave and the team lunch. Wishing you and your family a happy Onam.']),
            ('For customers and business', [
            'Warm Onam wishes to you and your family. Thank you for your trust; may your home be filled with plenty.',
            'This Onam, we wish your business a full harvest and your family many happy moments together.']),
            ('Far from Kerala', [
            "Far from home this Onam, but the payasam in my kitchen tastes just like Amma's. Happy Onam to everyone in Kerala!",
            'To everyone celebrating Onam far from Kerala: may a small pookalam at your door bring the whole of home to you.']),
            ('Onam WhatsApp status', [
            'Pookalam done. Sadya loading. Happy Onam!',
            'Onashamsakal to all. Eat well, share more.',
            'Flowers at the door, payasam on the stove. Onam is here.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'ओणम की हार्दिक शुभकामनाएं! आपका पूक्कलम रंगीन हो, सद्या भरपूर हो और घर हंसी से भरा रहे।',
            'ओणाशंसकल! इस ओणम पर आपको अच्छी सेहत, अच्छी ख़बरों और अपनों के साथ की भरपूर फ़सल मिले।',
            'राजा महाबली की याद में मनाया जाने वाला यह त्योहार हर घर में बराबरी, ख़ुशहाली और आनंद लाए।',
            'केले का पत्ता, बीस से ज़्यादा पकवान और साथ में अपने लोग। ओणम की ढेरों शुभकामनाएं।']),
            ('परिवार के लिए', [
            'अम्मा, अच्चन, पूक्कलम तैयार है और पायसम की ख़ुशबू पूरे घर में है। हर ओणम को ख़ास बनाने के लिए शुक्रिया।',
            'मेरे परिवार को ओणम की शुभकामनाएं। हमारी सद्या यूं ही लंबी रहे और आख़िरी पप्पड़म पर झगड़े यूं ही छोटे।',
            'दादा-दादी, पुराने ओणम के आपके क़िस्से मेरे लिए इस त्योहार का सबसे प्यारा हिस्सा हैं। ओणम मुबारक।']),
            ('दोस्तों के लिए', [
            'सद्या सही क्रम में खाने वाले और बाक़ी सबको टोकने वाले मेरे दोस्त को ओणम की शुभकामनाएं!',
            'इस ओणम तुझे नए कपड़े, पुराने दोस्त और पायसम की दो कटोरियां मिलें। ओणम की शुभकामनाएं, यार।',
            'झूला ऊंचा झूल, खुलकर हंस और सद्या में मेरे लिए एक जगह रख लेना। हैप्पी ओणम!']),
            ('साथियों और बॉस के लिए', [
            'आपको और आपके परिवार को ओणम की शुभकामनाएं। आने वाला साल अच्छी सद्या की तरह भरपूर और सुव्यवस्थित हो।',
            'पूरी टीम को ओणम की शुभकामनाएं। स्नेक बोट के नाविकों की तरह हम भी एक ही लय में आगे बढ़ते रहें।',
            'सर, ओणम की छुट्टी और टीम लंच के लिए धन्यवाद। आपको और आपके परिवार को ओणम की शुभकामनाएं।']),
            ('ग्राहकों और कारोबार के लिए', [
            'आपको और आपके परिवार को ओणम की हार्दिक शुभकामनाएं। हम पर भरोसे के लिए धन्यवाद, आपका घर सदा भरा-पूरा रहे।',
            'इस ओणम आपके कारोबार में भरपूर फ़सल हो और परिवार के साथ ख़ुशी के ढेरों पल मिलें।']),
            ('केरल से दूर रहने वालों के लिए', [
            'इस ओणम घर से दूर हूं, पर मेरी रसोई का पायसम बिल्कुल अम्मा जैसा बना है। केरल के सभी अपनों को ओणम मुबारक!',
            'केरल से दूर ओणम मना रहे सभी लोगों को शुभकामनाएं। दरवाज़े पर एक छोटा-सा पूक्कलम पूरे घर की याद ले आए।']),
            ('व्हाट्सऐप स्टेटस', [
            'पूक्कलम तैयार, सद्या आने वाली है। हैप्पी ओणम!',
            'सबको ओणम की शुभकामनाएं। अच्छा खाओ, ज़्यादा बांटो।',
            'दरवाज़े पर फूल, चूल्हे पर पायसम। ओणम आ गया।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ ওনাম! আপনার পুক্কলম হোক রঙিন, সদ্য হোক ভরপুর, ঘর ভরে উঠুক হাসিতে।',
            'ওনাশংসকল! এই ওনামে আপনার জীবনে আসুক সুস্বাস্থ্য, সুখবর আর প্রিয়জনের সঙ্গ।',
            'রাজা মহাবলীর স্মৃতিতে পালিত এই উৎসব প্রতিটা ঘরে আনুক সমতা, প্রাচুর্য আর আনন্দ।',
            'কলাপাতা, কুড়িরও বেশি পদ আর পাশে প্রিয় মানুষ। ওনামের অনেক শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'আম্মা, আচ্চন: পুক্কলম তৈরি, পায়সমের গন্ধে বাড়ি ম ম করছে। প্রতিটা ওনাম এত সুন্দর করে তোলার জন্য ধন্যবাদ।',
            'আমার পরিবারকে শুভ ওনাম। আমাদের সদ্য এমনই লম্বা থাকুক আর শেষ পাপ্পড়ম নিয়ে ঝগড়া এমনই ছোট।',
            'দাদু, ঠাকুমা: পুরনো দিনের ওনামের গল্পগুলোই আমার কাছে উৎসবের সেরা অংশ। শুভ ওনাম।']),
            ('বন্ধুদের জন্য', [
            'সদ্য ঠিক ক্রমে খায় আর বাকিদের ভুল ধরে, সেই বন্ধুকে শুভ ওনাম!',
            'এই ওনামে তোর জুটুক নতুন জামা, পুরনো বন্ধু আর দু বাটি পায়সম। শুভেচ্ছা রইল।',
            'দোলনায় উঁচুতে দোল, প্রাণ খুলে হাস, আর সদ্যতে আমার জন্য একটা জায়গা রাখিস। শুভ ওনাম!']),
            ('সহকর্মী ও বসের জন্য', [
            'আপনাকে ও আপনার পরিবারকে ওনামের শুভেচ্ছা। আগামী বছর হোক ভালো সদ্যর মতোই ভরপুর আর গোছানো।',
            'পুরো টিমকে শুভ ওনাম। বাইচের নৌকার মাঝিদের মতো আমরাও এক তালে এগিয়ে চলি।',
            'স্যর, ওনামের ছুটি আর টিম লাঞ্চের জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে শুভ ওনাম।']),
            ('গ্রাহক ও ব্যবসার জন্য', [
            'আপনাকে ও আপনার পরিবারকে ওনামের আন্তরিক শুভেচ্ছা। আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ।',
            'এই ওনামে আপনার ব্যবসায় আসুক ভরা ফসল, পরিবারে আসুক আনন্দের মুহূর্ত।']),
            ('কেরালা থেকে দূরে যাঁরা', [
            'এবারের ওনাম বাড়ি থেকে দূরে, তবু আমার রান্নাঘরের পায়সম একদম আম্মার মতো হয়েছে। কেরালার সবাইকে শুভ ওনাম!',
            'কেরালা থেকে দূরে যাঁরা ওনাম পালন করছেন, দরজার ছোট্ট পুক্কলম আপনাদের কাছে গোটা বাড়ির ছোঁয়া এনে দিক।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'পুক্কলম রেডি, সদ্য আসছে। শুভ ওনাম!',
            'সবাইকে ওনামের শুভেচ্ছা। ভালো খাও, বেশি ভাগ করো।',
            'দরজায় ফুল, উনুনে পায়সম। ওনাম এসে গেছে।'])],
    },
    money={
        'en': f'''<h2>Plan the festival, then let part of the bonus grow</h2>
                    <p>Onam is a time of new clothes, a big sadya and, for many in Kerala, a festival bonus. Enjoy it, and let a slice of it work for you: ₹10,000 invested once and left for 10 years becomes about <b>{inr(ONAM_LUMP)}</b> at an assumed 12% a year (returns are not guaranteed). A simple plan:</p>
                    <ul>
                        <li>Write down the festival budget (clothes, sadya, travel, gifts) before the shopping starts, and stick to it.</li>
                        <li>Invest a fixed share of any bonus at once. See what a one-time amount can grow to with the <a href="lumpsum-calculator-online">lumpsum calculator</a>.</li>
                        <li>Money needed within a year or two is safer in a fixed deposit. Check the maturity amount in the <a href="fixed-deposit-fd-calculator">FD calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>त्योहार का बजट बनाएं, बोनस का एक हिस्सा बढ़ने दें</h2>
                    <p>ओणम नए कपड़ों, बड़ी सद्या और केरल में बहुत से लोगों के लिए त्योहार बोनस का समय है। इसका आनंद लें और इसका एक हिस्सा अपने लिए काम पर लगाएं: एक बार ₹10,000 निवेश करके 10 साल छोड़ दें, तो अनुमानित 12% सालाना पर यह लगभग <b>{inr(ONAM_LUMP)}</b> बन जाता है (रिटर्न की गारंटी नहीं है)। आसान योजना:</p>
                    <ul>
                        <li>ख़रीदारी शुरू होने से पहले त्योहार का बजट (कपड़े, सद्या, यात्रा, तोहफ़े) लिख लें और उसी पर टिके रहें।</li>
                        <li>बोनस मिलते ही उसका तय हिस्सा निवेश करें। एकमुश्त रक़म कितनी बढ़ सकती है, यह <a href="/hi/lumpsum-calculator-online">लंपसम कैलकुलेटर</a> में देखें।</li>
                        <li>जो पैसा एक-दो साल में चाहिए, वह फ़िक्स्ड डिपॉज़िट में ज़्यादा सुरक्षित है। मैच्योरिटी रक़म <a href="/hi/fixed-deposit-fd-calculator">FD कैलकुलेटर</a> से जानें।</li>
                    </ul>''',
        'bn': f'''<h2>উৎসবের বাজেট করুন, বোনাসের একটা ভাগ বাড়তে দিন</h2>
                    <p>ওনাম মানে নতুন জামা, বড় সদ্য, আর কেরালায় অনেকের কাছে উৎসবের বোনাস। আনন্দ করুন, আর তার একটা অংশ নিজের জন্য কাজে লাগান: একবার ₹10,000 বিনিয়োগ করে 10 বছর রেখে দিলে, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(ONAM_LUMP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। সহজ পরিকল্পনা:</p>
                    <ul>
                        <li>কেনাকাটা শুরুর আগেই উৎসবের বাজেট (জামাকাপড়, সদ্য, যাতায়াত, উপহার) লিখে ফেলুন, আর সেটা মেনে চলুন।</li>
                        <li>বোনাস পেলেই তার একটা নির্দিষ্ট ভাগ বিনিয়োগ করুন। এককালীন টাকা কতটা বাড়তে পারে, দেখুন <a href="/bn/lumpsum-calculator-online">লামসাম ক্যালকুলেটরে</a>।</li>
                        <li>এক-দু বছরের মধ্যে যে টাকা লাগবে, সেটা ফিক্সড ডিপোজিটে বেশি নিরাপদ। মেয়াদশেষের টাকা দেখুন <a href="/bn/fixed-deposit-fd-calculator">FD ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Onam in {YEAR}?', f'Thiruvonam, the main day of Onam, is on Sunday, 12 September {YEAR}. It falls on the day of the Thiruvonam star in the Malayalam month of Chingam. The festival begins about ten days earlier with Atham, and Kerala usually has holidays around the main days.'),
               ('Why is Onam celebrated?', 'Onam is the harvest festival of Kerala. Popular tradition says it welcomes the yearly visit of King Mahabali, remembered as a generous and just ruler in whose time everyone was treated as equal and no one went hungry.'),
               ('How is Onam celebrated?', 'Families make a pookalam, a carpet of flowers, at the doorstep, wear new clothes and share the Onam sadya, a vegetarian feast of many dishes served on a banana leaf. Snake boat races (vallam kali), Pulikali and the Thiruvathira dance are part of the celebrations, and people of every faith in Kerala join in.'),
               ('Can I make an Onam card with my name?', CARD_FAQ['en'])],
        'hi': [(f'{YEAR} में ओणम कब है?', f'ओणम का मुख्य दिन तिरुवोणम रविवार, 12 सितंबर {YEAR} को है। यह मलयालम महीने चिंगम में तिरुवोणम नक्षत्र वाले दिन आता है। उत्सव लगभग दस दिन पहले अत्तम से शुरू होता है और केरल में मुख्य दिनों के आसपास छुट्टियां रहती हैं।'),
               ('ओणम क्यों मनाया जाता है?', 'ओणम केरल का फ़सल उत्सव है। लोक मान्यता है कि इस समय राजा महाबली हर साल अपनी प्रजा से मिलने आते हैं। उन्हें एक उदार और न्यायप्रिय राजा के रूप में याद किया जाता है, जिनके राज में सब बराबर थे और कोई भूखा नहीं सोता था।'),
               ('ओणम कैसे मनाया जाता है?', 'परिवार दरवाज़े पर फूलों की रंगोली यानी पूक्कलम बनाते हैं, नए कपड़े पहनते हैं और केले के पत्ते पर परोसी जाने वाली कई पकवानों वाली शाकाहारी दावत ओणम सद्या का आनंद लेते हैं। स्नेक बोट रेस (वल्लम कली), पुलिकली और तिरुवातिरा नृत्य भी उत्सव का हिस्सा हैं, और केरल में हर धर्म के लोग इसमें शामिल होते हैं।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', CARD_FAQ['hi'])],
        'bn': [(f'{YEAR} সালে ওনাম কবে?', f'ওনামের মূল দিন থিরুওনাম রবিবার, 12 সেপ্টেম্বর {YEAR}। মালয়ালম চিঙ্গম মাসে থিরুওনাম নক্ষত্রের দিনে এটি পড়ে। উৎসব শুরু হয় প্রায় দশ দিন আগে অত্তম থেকে, আর মূল দিনগুলোর আশপাশে কেরালায় ছুটি থাকে।'),
               ('ওনাম কেন পালন করা হয়?', 'ওনাম কেরালার ফসল কাটার উৎসব। লোকবিশ্বাস, এই সময় রাজা মহাবলী প্রতি বছর তাঁর প্রজাদের দেখতে আসেন। তাঁকে মনে রাখা হয় উদার ও ন্যায়পরায়ণ রাজা হিসেবে, যাঁর রাজত্বে সবাই সমান ছিল আর কেউ অভুক্ত থাকত না।'),
               ('ওনাম কীভাবে পালন করা হয়?', 'বাড়ির দরজায় ফুল দিয়ে পুক্কলম আঁকা হয়, সবাই নতুন জামা পরে, আর কলাপাতায় পরিবেশন করা নানা পদের নিরামিষ ভোজ ওনাম সদ্য খাওয়া হয়। সাপের মতো লম্বা নৌকার বাইচ (ভাল্লম কলি), পুলিকলি আর থিরুভাথিরা নাচও উৎসবের অংশ, আর কেরালায় সব ধর্মের মানুষ এতে যোগ দেন।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', CARD_FAQ['bn'])],
    })

# ---------------------------------------------------------------- Kojagari Lakshmi Puja
O['lakshmi-puja'] = dict(
    slug='lakshmi-puja-wishes', motif='diya', iso=f'{YEAR}-10-14',
    palettes=[['#7f1d1d', '#b91c1c', '#ffffff', '#fde68a'], ['#1e1b4b', '#3730a3', '#ffffff', '#fef3c7'], ['#78350f', '#b45309', '#ffffff', '#fffbeb']],
    name=('Kojagari Lakshmi Puja', 'कोजागरी लक्ष्मी पूजा', 'কোজাগরী লক্ষ্মীপুজো'),
    card=('Shubho Lakshmi Puja', 'लक्ष्मी पूजा की हार्दिक शुभकामनाएं', 'শুভ লক্ষ্মীপুজো'),
    h1=('Kojagari Lakshmi Puja Wishes', 'कोजागरी लक्ष्मी पूजा की शुभकामनाएं', 'কোজাগরী লক্ষ্মীপুজোর শুভেচ্ছা'),
    date=(f'Thursday, 14 October {YEAR} (Ashwin Purnima; the puja is done on the full-moon night, and timings vary by city, so check your panjika)',
          f'गुरुवार, 14 अक्टूबर {YEAR} (आश्विन पूर्णिमा; पूजा पूर्णिमा की रात होती है, समय शहर के हिसाब से बदलता है)',
          f'বৃহস্পতিবার, 14 অক্টোবর {YEAR} (আশ্বিন পূর্ণিমা; পুজো হয় পূর্ণিমার রাতে, সময় শহর অনুযায়ী বদলায়, পঞ্জিকা মিলিয়ে নিন)'),
    sections={
        'en': [('Short Lakshmi Puja wishes', [
            'Shubho Lakshmi Puja! May Ma Lakshmi step into your home on this full-moon night and stay all year.',
            'Wishing you a Kojagari Purnima of soft moonlight, fresh alpona and a home that never runs short.',
            'May the sound of the conch tonight wash away worry and bring peace, plenty and good health to your family.',
            'Khoi, narkel naru and lamps in every corner: may Lakshmi bless your home with sweetness and steady prosperity.']),
            ('For family', [
            'Ma, your alpona at the door is the first thing Lakshmi will see. Thank you for keeping our home this beautiful.',
            'To my family staying awake under the Kojagari moon: may our home stay warm, full and blessed every season.',
            'Thakuma, nobody makes narkel naru like you. May Ma Lakshmi keep you healthy and smiling for many more pujas.',
            'Far from home this Lakshmi Puja, but I drew a small alpona at my door, just as Ma taught me. Missing you all.']),
            ('For friends', [
            'To the friend who comes for the bhog and stays for the adda: Shubho Lakshmi Puja! Save me some khichuri.',
            'May Lakshmi bring you a raise, a reason to celebrate and no surprise expenses this year. Happy Kojagari!',
            'The Bijoya hugs are done; now it is time for naru. Shubho Lakshmi Puja, my friend.']),
            ('For colleagues and business partners', [
            'Wishing you and your family a blessed Lakshmi Puja. May the year bring steady work, fair rewards and good health.',
            'Happy Lakshmi Puja to the team. May our hard work bring prosperity to every home that depends on it.',
            'To our business partners: may Ma Lakshmi bless our shared work with growth and trust. Shubho Lakshmi Puja.']),
            ('For customers', [
            'Warm Kojagari Lakshmi Puja wishes to you and your family. Thank you for your trust; may your home overflow with plenty.',
            'On this Lakshmi Puja, we pray for your health, peace and prosperity. Thank you for being with us.']),
            ('Lakshmi Puja WhatsApp status', [
            'Alpona at the door, moon in the sky. Shubho Lakshmi Puja.',
            'Conch, lamp, khoi and naru. Ma Lakshmi, please come in.',
            'Kojagari night: stay awake, stay grateful.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'कोजागरी लक्ष्मी पूजा की हार्दिक शुभकामनाएं! इस पूर्णिमा की रात मां लक्ष्मी आपके घर आएं और साल भर ठहरें।',
            'शरद पूर्णिमा की चांदनी, दरवाज़े पर नई अल्पना और भरा-पूरा घर, आपको यही शुभकामनाएं।',
            'आज रात शंख की आवाज़ हर चिंता दूर करे और परिवार में सुख, समृद्धि और सेहत लाए।',
            'खील, नारियल के लड्डू और हर कोने में दीया। मां लक्ष्मी आपके घर को मिठास और स्थिर समृद्धि से भर दें।']),
            ('परिवार के लिए', [
            'मां, दरवाज़े पर आपकी बनाई अल्पना ही सबसे पहले लक्ष्मी जी देखेंगी। घर को इतना सुंदर रखने के लिए शुक्रिया।',
            'कोजागरी की चांदनी में जागने वाले मेरे परिवार को शुभकामनाएं। हमारा घर हर मौसम में यूं ही भरा और रोशन रहे।',
            'दादी, आपके जैसे नारियल के लड्डू कोई नहीं बनाता। मां लक्ष्मी आपको हमेशा स्वस्थ और मुस्कुराता रखें।',
            'इस बार लक्ष्मी पूजा पर घर से दूर हूं, पर दरवाज़े पर छोटी-सी अल्पना बना ली है, जैसे मां ने सिखाया था।']),
            ('दोस्तों के लिए', [
            'भोग के लिए आने और अड्डे के लिए रुक जाने वाले मेरे दोस्त को लक्ष्मी पूजा की शुभकामनाएं! मेरे लिए खिचड़ी बचाकर रखना।',
            'मां लक्ष्मी इस साल तुझे इन्क्रीमेंट दें, जश्न की वजह दें और कोई अचानक ख़र्च न दें। हैप्पी कोजागरी!',
            'विजया पर गले मिलना हो गया, अब लड्डू की बारी है। लक्ष्मी पूजा की शुभकामनाएं, दोस्त।']),
            ('साथियों और कारोबारी साझेदारों के लिए', [
            'आपको और आपके परिवार को लक्ष्मी पूजा की शुभकामनाएं। आने वाला साल लगातार काम, उचित फल और अच्छी सेहत लाए।',
            'पूरी टीम को लक्ष्मी पूजा की शुभकामनाएं। हमारी मेहनत उन सब घरों में समृद्धि लाए जो इस पर टिके हैं।',
            'हमारे कारोबारी साथियों को लक्ष्मी पूजा की शुभकामनाएं। मां लक्ष्मी हमारे साझा काम में तरक़्क़ी और भरोसा बनाए रखें।']),
            ('ग्राहकों के लिए', [
            'आपको और आपके परिवार को कोजागरी लक्ष्मी पूजा की हार्दिक शुभकामनाएं। हम पर भरोसे के लिए धन्यवाद।',
            'लक्ष्मी पूजा पर हम आपकी अच्छी सेहत, शांति और समृद्धि की कामना करते हैं। साथ बने रहने के लिए शुक्रिया।']),
            ('व्हाट्सऐप स्टेटस', [
            'दरवाज़े पर अल्पना, आसमान में पूरा चांद। शुभ लक्ष्मी पूजा।',
            'शंख, दीया, खील और लड्डू। पधारो मां लक्ष्मी।',
            'कोजागरी की रात: जागते रहो, शुक्रगुज़ार रहो।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ লক্ষ্মীপুজো! কোজাগরী পূর্ণিমার রাতে মা লক্ষ্মী আপনার ঘরে আসুন, সারা বছর থেকে যান।',
            'চাঁদের আলো, দরজায় নতুন আলপনা আর ভরা সংসার, কোজাগরীতে এটুকুই শুভকামনা।',
            'আজ রাতে শাঁখের আওয়াজে সব দুশ্চিন্তা দূর হোক, সংসারে আসুক সুখ, শান্তি আর স্বাস্থ্য।',
            'খই, নারকেল নাড়ু আর ঘরের কোণে কোণে প্রদীপ। মা লক্ষ্মী আপনার সংসার মিষ্টিতে ভরিয়ে দিন।',
            'কে জেগে আছ? আমরা আছি, মা। শুভ কোজাগরী লক্ষ্মীপুজো।']),
            ('পরিবারের জন্য', [
            'মা, দরজায় তোমার আঁকা আলপনাই লক্ষ্মী ঠাকুর প্রথম দেখবেন। বাড়িটা এত সুন্দর করে রাখার জন্য ধন্যবাদ।',
            'কোজাগরীর জ্যোৎস্নায় জেগে থাকা আমার পরিবারকে শুভেচ্ছা। আমাদের ঘর প্রতিটা ঋতুতে এমনই ভরা থাকুক।',
            'ঠাকুমা, তোমার মতো নারকেল নাড়ু কেউ বানাতে পারে না। মা লক্ষ্মী তোমায় সুস্থ আর হাসিখুশি রাখুন।',
            'বাবা, সারা বছর সংসারটা যত্ন করে আগলে রাখো। লক্ষ্মীপুজোয় তোমার জন্যই প্রথম প্রণাম।',
            'চালের গুঁড়োর আলপনায় লক্ষ্মীর পায়ের ছাপ আঁকতে বসা মায়ের হাতদুটোই আজও সবচেয়ে সুন্দর লাগে। শুভ লক্ষ্মীপুজো।']),
            ('বন্ধুদের জন্য', [
            'ভোগের খিচুড়ি খেতে এসে আড্ডায় থেকে যাওয়া বন্ধুকে শুভ লক্ষ্মীপুজো! আমার জন্য একটু লাবড়া রাখিস।',
            'মা লক্ষ্মী এবছর তোকে ইনক্রিমেন্ট দিন, উৎসবের কারণ দিন, আর কোনো হঠাৎ খরচ যেন না দেন!',
            'বিজয়ার কোলাকুলি শেষ, এবার নাড়ুর পালা। শুভ লক্ষ্মীপুজো, বন্ধু।']),
            ('সহকর্মী ও ব্যবসার সঙ্গীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে লক্ষ্মীপুজোর শুভেচ্ছা। আগামী বছর আসুক নিয়মিত কাজ, ন্যায্য ফল আর সুস্বাস্থ্য।',
            'পুরো টিমকে শুভ লক্ষ্মীপুজো। আমাদের পরিশ্রম যেন প্রতিটা সংসারে সমৃদ্ধি আনে।',
            'দোকানের ক্যাশবাক্সের পাশে আজ লক্ষ্মীর আসন পাতা। সব ব্যবসায়ী বন্ধুর ব্যবসা ফুলে ফেঁপে উঠুক। শুভ লক্ষ্মীপুজো।']),
            ('গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে কোজাগরী লক্ষ্মীপুজোর আন্তরিক শুভেচ্ছা। আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ।',
            'লক্ষ্মীপুজোয় আপনার সুস্বাস্থ্য, শান্তি আর সমৃদ্ধি কামনা করি। পাশে থাকার জন্য কৃতজ্ঞ।']),
            ('দূরে থাকা প্রিয়জনদের জন্য', [
            'এবার লক্ষ্মীপুজোয় বাড়ি ফিরতে পারলাম না, তবু দরজায় ছোট্ট একটা আলপনা দিয়েছি, মা যেমন শিখিয়েছিল।',
            'বিদেশের ফ্ল্যাটে শাঁখ বাজিয়েছি, প্রতিবেশীরা অবাক! মা, তোমাদের সবাইকে শুভ লক্ষ্মীপুজো।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'দরজায় আলপনা, আকাশে পূর্ণিমা। শুভ লক্ষ্মীপুজো।',
            'শাঁখ, প্রদীপ, খই আর নাড়ু। এসো মা লক্ষ্মী।',
            'কোজাগরীর রাত: জেগে থাকো, কৃতজ্ঞ থাকো।',
            'লক্ষ্মী থাকুন ঘরে, সঞ্চয় থাকুক ভাঁড়ে। শুভ কোজাগরী।'])],
    },
    money={
        'en': f'''<h2>Keep Lakshmi in the home: a calm savings habit</h2>
                    <p>Many Bengali homes keep a small savings pot (the lokkhir jhapi) near the altar. The modern version is an emergency fund. Say your household spends ₹{EF_EXPENSE:,} a month: a cushion of {EF_MONTHS_COVER} months is <b>{inr(EF_TARGET)}</b>, and saving ₹{EF_SAVE:,} a month gets you there in about {EF_TIME} months, before any interest (these are example numbers). Then let savings grow: ₹2,000 a month in a SIP for 15 years becomes about <b>{inr(LP_SIP)}</b> at an assumed 12% a year (not guaranteed).</p>
                    <ul>
                        <li>Build the emergency fund first, in a savings account or a <a href="fixed-deposit-fd-calculator">fixed deposit</a> you can break if you must.</li>
                        <li>Automate it with a monthly <a href="rd-calculator">recurring deposit</a> that starts the day after salary day.</li>
                        <li>Once the cushion is ready, start a long-term SIP and check the numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>घर में लक्ष्मी टिकी रहे: बचत की शांत आदत</h2>
                    <p>बंगाल के बहुत से घरों में पूजा के पास बचत की एक छोटी पिटारी (लक्ष्मी की झांपी) रखी जाती है। इसका आज का रूप है इमरजेंसी फ़ंड। मान लीजिए घर का मासिक ख़र्च ₹30,000 है: {EF_MONTHS_COVER} महीने का सहारा <b>{inr(EF_TARGET)}</b> होगा, और हर महीने ₹5,000 बचाने पर ब्याज जोड़े बिना लगभग {EF_TIME} महीने में यह तैयार हो जाएगा (ये उदाहरण के आंकड़े हैं)। फिर बचत को बढ़ने दें: 15 साल तक हर महीने ₹2,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(LP_SIP)}</b> बन जाती है (गारंटी नहीं)।</p>
                    <ul>
                        <li>पहले इमरजेंसी फ़ंड बनाएं, बचत खाते में या ऐसी <a href="/hi/fixed-deposit-fd-calculator">फ़िक्स्ड डिपॉज़िट</a> में जिसे ज़रूरत पड़ने पर तोड़ा जा सके।</li>
                        <li>वेतन के अगले दिन कटने वाली मासिक <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> से इसे अपने-आप चलने दें।</li>
                        <li>सहारा तैयार होते ही लंबी अवधि की SIP शुरू करें और आंकड़े <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                    </ul>''',
        'bn': f'''<h2>ঘরে লক্ষ্মী বাঁধা থাকুক: সঞ্চয়ের শান্ত অভ্যেস</h2>
                    <p>অনেক বাঙালি বাড়িতে ঠাকুরের আসনের পাশে লক্ষ্মীর ঝাঁপি বা ভাঁড় রাখা হয়। তার আজকের রূপ হলো ইমার্জেন্সি ফান্ড। ধরুন সংসারের মাসিক খরচ ₹30,000: {EF_MONTHS_COVER} মাসের ভরসা মানে <b>{inr(EF_TARGET)}</b>, আর মাসে ₹5,000 করে জমালে সুদ ছাড়াই প্রায় {EF_TIME} মাসে তা তৈরি হয়ে যাবে (এগুলো উদাহরণের সংখ্যা)। তারপর সঞ্চয়কে বাড়তে দিন: 15 বছর ধরে মাসে ₹2,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(LP_SIP)}</b> হয় (নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>আগে ইমার্জেন্সি ফান্ড গড়ুন, সেভিংস অ্যাকাউন্টে বা এমন <a href="/bn/fixed-deposit-fd-calculator">ফিক্সড ডিপোজিটে</a> যা দরকারে ভাঙানো যায়।</li>
                        <li>মাইনের পরের দিনই কেটে যায় এমন মাসিক <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> দিয়ে অভ্যেসটা নিজে থেকে চালু রাখুন।</li>
                        <li>ভরসার টাকা তৈরি হলে দীর্ঘমেয়াদি SIP শুরু করুন, হিসেব দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Kojagari Lakshmi Puja in {YEAR}?', f'Kojagari Lakshmi Puja is on Thursday, 14 October {YEAR}, on Ashwin Purnima, the full moon that comes a few days after Durga Puja. The full-moon tithi begins on the evening of 14 October in India and the puja is done that night. Check your panjika for local timings.'),
               ('How is it different from Diwali Lakshmi Puja?', f'Most of India worships Lakshmi on the new-moon night of Diwali, which is on 29 October in {YEAR}. In Bengal, Odisha, Assam and Tripura, many homes hold their main Lakshmi Puja earlier, on the full-moon night of Kojagari Purnima. Many Bengali homes worship Kali on the Diwali night instead.'),
               ('Why is it called Kojagari?', 'The name is linked to the words "ko jagarti", "who is awake?". A popular belief says Lakshmi visits homes on this night and blesses those who stay awake, so families keep the lamps lit and stay up late.'),
               ('How is Kojagari Lakshmi Puja celebrated?', 'Homes are cleaned and decorated with alpona drawn in rice paste, including small footprints of Lakshmi leading inside. The puja is done at home with conch shells, lamps, khoi, narkel naru, fruits and often a bhog of khichuri and labra, shared with neighbours.'),
               ('Can I make a Lakshmi Puja card with my name?', CARD_FAQ['en'])],
        'hi': [(f'{YEAR} में कोजागरी लक्ष्मी पूजा कब है?', f'कोजागरी लक्ष्मी पूजा गुरुवार, 14 अक्टूबर {YEAR} को है, आश्विन पूर्णिमा पर, जो दुर्गा पूजा के कुछ दिन बाद आती है। भारत में पूर्णिमा तिथि 14 अक्टूबर की शाम शुरू होती है और पूजा उसी रात होती है। स्थानीय समय के लिए पंचांग देखें।'),
               ('यह दिवाली की लक्ष्मी पूजा से कैसे अलग है?', f'ज़्यादातर भारत दिवाली की अमावस्या की रात लक्ष्मी पूजा करता है, जो {YEAR} में 29 अक्टूबर को है। बंगाल, ओडिशा, असम और त्रिपुरा के बहुत से घरों में मुख्य लक्ष्मी पूजा पहले, कोजागरी पूर्णिमा की रात होती है। बंगाल के कई घरों में दिवाली की रात काली पूजा होती है।'),
               ('इसे कोजागरी क्यों कहते हैं?', 'यह नाम "को जागर्ति" यानी "कौन जाग रहा है?" से जुड़ा है। लोक मान्यता है कि इस रात लक्ष्मी घर-घर आती हैं और जागने वालों को आशीर्वाद देती हैं, इसलिए परिवार दीये जलाकर देर तक जागते हैं।'),
               ('कोजागरी लक्ष्मी पूजा कैसे मनाई जाती है?', 'घरों की सफ़ाई होती है और चावल के घोल से अल्पना बनाई जाती है, जिसमें घर के भीतर आते लक्ष्मी के छोटे-छोटे पैरों के निशान होते हैं। घर में ही शंख, दीये, खील, नारियल के लड्डू और फलों के साथ पूजा होती है, और अक्सर खिचड़ी-लाबड़ा का भोग पड़ोसियों के साथ बांटा जाता है।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', CARD_FAQ['hi'])],
        'bn': [(f'{YEAR} সালে কোজাগরী লক্ষ্মীপুজো কবে?', f'কোজাগরী লক্ষ্মীপুজো বৃহস্পতিবার, 14 অক্টোবর {YEAR}, আশ্বিন পূর্ণিমায়, দুর্গাপুজোর কয়েক দিন পরে। ভারতে পূর্ণিমা তিথি শুরু হয় 14 অক্টোবর সন্ধেয়, আর পুজো হয় সেই রাতেই। সঠিক সময়ের জন্য পঞ্জিকা দেখে নিন।'),
               ('দীপাবলির লক্ষ্মীপুজোর সঙ্গে তফাত কী?', f'ভারতের বেশিরভাগ জায়গায় দীপাবলির অমাবস্যার রাতে লক্ষ্মীপুজো হয়, যা {YEAR} সালে 29 অক্টোবর। বাংলা, ওড়িশা, অসম আর ত্রিপুরার বহু বাড়িতে মূল লক্ষ্মীপুজো হয় আগে, কোজাগরী পূর্ণিমার রাতে। দীপাবলির রাতে অনেক বাঙালি বাড়িতে হয় কালীপুজো।'),
               ('একে কোজাগরী বলা হয় কেন?', 'নামটা এসেছে "কো জাগর্তি" কথা থেকে, মানে "কে জেগে আছ?"। লোকবিশ্বাস, এই রাতে লক্ষ্মী ঘরে ঘরে আসেন আর যাঁরা জেগে থাকেন তাঁদের আশীর্বাদ করেন, তাই প্রদীপ জ্বেলে অনেক রাত পর্যন্ত জেগে থাকা হয়।'),
               ('কোজাগরী লক্ষ্মীপুজো কীভাবে হয়?', 'ঘর পরিষ্কার করে চালের গুঁড়ো গোলা দিয়ে আলপনা দেওয়া হয়, তাতে ঘরের দিকে এগিয়ে আসা লক্ষ্মীর ছোট ছোট পায়ের ছাপ। বাড়িতেই শাঁখ, প্রদীপ, খই, নারকেল নাড়ু, ফল দিয়ে পুজো হয়, আর অনেক বাড়িতে খিচুড়ি-লাবড়ার ভোগ প্রতিবেশীদের সঙ্গে ভাগ করে খাওয়া হয়।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', CARD_FAQ['bn'])],
    })

# ---------------------------------------------------------------- Guru Nanak Jayanti
O['guru-nanak-jayanti'] = dict(
    slug='guru-nanak-jayanti-wishes', motif='diya', iso=f'{YEAR}-11-14',
    palettes=[['#1e3a8a', '#1d4ed8', '#ffffff', '#fbbf24'], ['#9a3412', '#ea580c', '#ffffff', '#fef3c7'], ['#312e81', '#4338ca', '#ffffff', '#fde68a']],
    name=('Guru Nanak Jayanti', 'गुरु नानक जयंती', 'গুরু নানক জয়ন্তী'),
    card=('Happy Gurpurab', 'गुरपुरब की हार्दिक शुभकामनाएं', 'গুরপুরবের শুভেচ্ছা'),
    h1=('Guru Nanak Jayanti Wishes: Happy Gurpurab', 'गुरु नानक जयंती की शुभकामनाएं', 'গুরু নানক জয়ন্তীর শুভেচ্ছা'),
    date=(f'Sunday, 14 November {YEAR} (Kartik Purnima; some state holiday lists show Saturday, 13 November, so check with your local gurdwara)',
          f'रविवार, 14 नवंबर {YEAR} (कार्तिक पूर्णिमा; कुछ राज्यों की छुट्टी सूची में शनिवार, 13 नवंबर है, अपने गुरुद्वारे से पुष्टि कर लें)',
          f'রবিবার, 14 নভেম্বর {YEAR} (কার্তিক পূর্ণিমা; কিছু রাজ্যের ছুটির তালিকায় শনিবার, 13 নভেম্বর, তাই স্থানীয় গুরুদ্বারে জেনে নিন)'),
    sections={
        'en': [('Short Gurpurab wishes', [
            "Gurpurab diyan lakh lakh vadhaiyan! May Guru Nanak Dev Ji's light fill your home with peace and kindness.",
            'Wishing you a blessed Prakash Parv. May your heart stay humble, your work honest and your table open to all.',
            'On Guru Nanak Jayanti, may every lamp you light remind us that all people are equal. Happy Gurpurab.',
            'May the sound of kirtan and the warmth of langar fill your day with peace. Gurpurab di vadhai!']),
            ('For family', [
            'Biji, Bauji: thank you for teaching us to share before we spend. Gurpurab diyan lakh lakh vadhaiyan.',
            'To my family heading to the gurdwara at dawn: may Waheguru keep us together, healthy and grateful.',
            'Happy Gurpurab to my little ones. May you grow up kind, honest and always ready to help.']),
            ('For friends', [
            'To my friend who never misses a chance to do seva in the langar hall: Gurpurab diyan vadhaiyan, veere.',
            'May this Gurpurab bring you peace of mind, honest success and friends who stand by you. Happy Prakash Parv!',
            'Prabhat pheri at dawn, karah prasad at noon, lights all evening: wishing you a joyful Gurpurab, my friend.']),
            ('For colleagues and your boss', [
            'Wishing you and your family a blessed Guru Nanak Jayanti. May honest work and fair dealing guide all of us.',
            'Happy Gurpurab to the team. May we work honestly, share credit freely and look out for one another.',
            'To my manager: thank you for leading with fairness. Wishing you and your family a peaceful Gurpurab.']),
            ('For customers', [
            'Warm Gurpurab wishes to you and your family. Thank you for your trust; may your home be blessed with peace and plenty.',
            'On Guru Nanak Jayanti, we wish you good health, honest prosperity and many reasons to celebrate together.']),
            ('For the sangat and sevadars', [
            'To everyone serving langar today: your seva feeds thousands and teaches all of us. Gurpurab diyan vadhaiyan.',
            'May the gurdwaras glow, the langar never run short and every visitor leave with a full heart. Happy Prakash Parv.']),
            ('Gurpurab WhatsApp status', [
            'Kirat karo, naam japo, vand chhako. Happy Gurpurab.',
            'Lamps lit, heads covered, hearts open. Gurpurab diyan vadhaiyan.',
            'Serve with joy, share with all. Happy Guru Nanak Jayanti.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'गुरपुरब दियां लख लख वधाइयां! गुरु नानक देव जी का प्रकाश आपके घर को शांति और प्रेम से भर दे।',
            'प्रकाश पर्व की हार्दिक शुभकामनाएं। मन में नम्रता, काम में ईमानदारी और रसोई में सबके लिए जगह बनी रहे।',
            'गुरु नानक जयंती पर जलाया हर दीया हमें याद दिलाए कि सब इंसान बराबर हैं। गुरुपर्व की शुभकामनाएं।',
            'कीर्तन की मधुर आवाज़ और लंगर की गर्माहट से आपका दिन सुकून भरा हो। गुरपुरब दी वधाई!']),
            ('परिवार के लिए', [
            'बीजी, बाऊजी, ख़र्च करने से पहले बांटना सिखाने के लिए शुक्रिया। गुरपुरब दियां लख लख वधाइयां।',
            'सुबह-सुबह गुरुद्वारे जाने वाले मेरे परिवार को शुभकामनाएं। वाहेगुरु हमें साथ, स्वस्थ और शुक्रगुज़ार रखें।',
            'मेरे बच्चों को गुरुपर्व की शुभकामनाएं। तुम हमेशा दयालु, ईमानदार और मदद के लिए तैयार रहो।']),
            ('दोस्तों के लिए', [
            'लंगर हॉल में सेवा का कोई मौक़ा न छोड़ने वाले मेरे दोस्त को गुरपुरब दियां वधाइयां, वीरे।',
            'यह गुरुपर्व तुझे मन की शांति, ईमानदार कामयाबी और साथ निभाने वाले दोस्त दे। प्रकाश पर्व मुबारक!',
            'सुबह प्रभात फेरी, दोपहर कड़ाह प्रसाद, शाम भर रोशनी। तुझे गुरपुरब की ढेरों ख़ुशियां, दोस्त।']),
            ('साथियों और बॉस के लिए', [
            'आपको और आपके परिवार को गुरु नानक जयंती की शुभकामनाएं। ईमानदार मेहनत और सच्चा व्यवहार हम सबकी राह बने।',
            'पूरी टीम को गुरुपर्व की शुभकामनाएं। हम ईमानदारी से काम करें, श्रेय खुलकर बांटें और एक-दूसरे का साथ दें।',
            'सर, निष्पक्षता से टीम चलाने के लिए धन्यवाद। आपको और आपके परिवार को गुरुपर्व की शुभकामनाएं।']),
            ('ग्राहकों के लिए', [
            'आपको और आपके परिवार को गुरपुरब की हार्दिक शुभकामनाएं। हम पर भरोसे के लिए धन्यवाद, आपका घर सुख-शांति से भरा रहे।',
            'गुरु नानक जयंती पर हम आपकी अच्छी सेहत, ईमानदार तरक़्क़ी और साथ मिलकर ख़ुशियां मनाने की कामना करते हैं।']),
            ('संगत और सेवादारों के लिए', [
            'आज लंगर में सेवा करने वाले हर हाथ को सलाम। आपकी सेवा हज़ारों का पेट भरती है और हम सबको सिखाती है।',
            'गुरुद्वारे रोशन रहें, लंगर कभी कम न पड़े और हर आने वाला भरे मन से लौटे। प्रकाश पर्व की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'किरत करो, नाम जपो, वंड छको। गुरपुरब की शुभकामनाएं।',
            'दीये जले, सिर ढके, दिल खुले। गुरपुरब दियां वधाइयां।',
            'ख़ुशी से सेवा, सबके साथ बांटना। गुरु नानक जयंती मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'গুরপুরব দিয়াঁ লখ লখ বধাইয়াঁ! গুরু নানক দেবজির আলোয় আপনার ঘর ভরে উঠুক শান্তি আর ভালোবাসায়।',
            'প্রকাশ পর্বের আন্তরিক শুভেচ্ছা। মনে থাকুক বিনয়, কাজে সততা, আর সবার জন্য খোলা থাকুক রান্নাঘর।',
            'গুরু নানক জয়ন্তীতে জ্বালানো প্রতিটা প্রদীপ মনে করিয়ে দিক, সব মানুষ সমান। গুরপুরবের শুভেচ্ছা।',
            'কীর্তনের সুর আর লঙ্গরের উষ্ণতায় ভরে উঠুক আপনার দিন। শুভ গুরু নানক জয়ন্তী।']),
            ('পরিবারের জন্য', [
            'বাবা, মা: খরচের আগে ভাগ করে নিতে তোমরাই শিখিয়েছ। গুরু নানক জয়ন্তীর অনেক শুভেচ্ছা।',
            'ভোরবেলা গুরুদ্বারে যাওয়া আমার পরিবারকে শুভেচ্ছা। ওয়াহেগুরু আমাদের একসঙ্গে, সুস্থ আর কৃতজ্ঞ রাখুন।',
            'আমার ছোট্টদের গুরপুরবের শুভেচ্ছা। তোমরা সবসময় দয়ালু, সৎ আর অন্যের পাশে দাঁড়ানোর মতো মানুষ হয়ে ওঠো।']),
            ('বন্ধুদের জন্য', [
            'লঙ্গরে সেবার কোনো সুযোগ ছাড়ে না যে বন্ধু, তাকে গুরপুরবের অনেক শুভেচ্ছা।',
            'এই গুরপুরব তোকে দিক মনের শান্তি, সৎ সাফল্য আর পাশে থাকার মতো বন্ধু। শুভ প্রকাশ পর্ব!',
            'ভোরে প্রভাত ফেরি, দুপুরে কড়াহ প্রসাদ, সন্ধেজুড়ে আলো। তোকে গুরপুরবের অনেক আনন্দ, বন্ধু।']),
            ('সহকর্মী ও বসের জন্য', [
            'আপনাকে ও আপনার পরিবারকে গুরু নানক জয়ন্তীর শুভেচ্ছা। সৎ পরিশ্রম আর ন্যায্য ব্যবহারই হোক আমাদের পথ।',
            'পুরো টিমকে গুরপুরবের শুভেচ্ছা। সৎভাবে কাজ করি, কৃতিত্ব খোলা মনে ভাগ করি, একে অপরের পাশে থাকি।',
            'স্যর, ন্যায্যভাবে টিম চালানোর জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে গুরপুরবের শুভেচ্ছা।']),
            ('গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে গুরপুরবের আন্তরিক শুভেচ্ছা। আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ।',
            'গুরু নানক জয়ন্তীতে আপনার সুস্বাস্থ্য, সৎ সমৃদ্ধি আর একসঙ্গে আনন্দ করার অনেক কারণ কামনা করি।']),
            ('সঙ্গত ও সেবাদারদের জন্য', [
            'আজ লঙ্গরে যাঁরা সেবা করছেন, তাঁদের সবাইকে প্রণাম। আপনাদের সেবা হাজার মানুষের পেট ভরায়, আমাদের শেখায়।',
            'গুরুদ্বার আলোয় ঝলমল করুক, লঙ্গর কখনও কম না পড়ুক, প্রত্যেকে ফিরুক ভরা মন নিয়ে। শুভ প্রকাশ পর্ব।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'কিরত করো, নাম জপো, ওয়ান্ড ছকো। গুরপুরবের শুভেচ্ছা।',
            'প্রদীপ জ্বলুক, মাথা ঢাকা, মন খোলা। গুরপুরব দিয়াঁ বধাইয়াঁ।',
            'আনন্দে সেবা, সবার সঙ্গে ভাগ। শুভ গুরু নানক জয়ন্তী।'])],
    },
    money={
        'en': f'''<h2>Share and save, side by side</h2>
                    <p>"Kirat karo, naam japo, vand chhako" (work honestly, remember God, share with others) is how the three principles of Guru Nanak's teaching are often summed up, and many Sikh families follow dasvandh, setting aside a tenth of their earnings for giving. A simple way to make giving and saving a habit: set aside ₹{GN_SHARE:,} a month for seva or charity (₹{GN_YEAR_GIVE:,} a year) and the same amount for your own future. That saving part, in a SIP for 10 years, grows to about <b>{inr(GN_SIP)}</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>Fix the giving share on salary day, before other spending, so it never depends on what is left over.</li>
                        <li>Donations to eligible registered trusts and funds can be deducted under Section 80G, generally only in the old tax regime, so keep receipts and compare both regimes in the <a href="income-tax-calculator">income tax calculator</a>.</li>
                        <li>Put the saving share on autopilot with a monthly SIP and see what it builds in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>बांटना और बचाना, साथ-साथ</h2>
                    <p>"किरत करो, नाम जपो, वंड छको" (ईमानदारी से कमाओ, प्रभु को याद करो, मिलकर बांटो) को अक्सर गुरु नानक देव जी की शिक्षा के तीन सिद्धांतों का सार बताया जाता है, और बहुत से सिख परिवार दसवंध यानी अपनी कमाई का दसवां हिस्सा दान के लिए अलग रखने की परंपरा निभाते हैं। देने और बचाने को आदत बनाने का आसान तरीक़ा: हर महीने ₹2,500 सेवा या दान के लिए (साल में ₹30,000) और उतने ही अपने भविष्य के लिए अलग रखें। बचत वाला हिस्सा 10 साल SIP में रहे तो अनुमानित 12% सालाना पर लगभग <b>{inr(GN_SIP)}</b> बन जाता है (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>देने वाला हिस्सा वेतन के दिन ही, बाक़ी ख़र्चों से पहले अलग करें, ताकि वह बचे-खुचे पैसों पर निर्भर न रहे।</li>
                        <li>मान्य पंजीकृत ट्रस्टों और कोषों को दिया दान धारा 80G के तहत घटाया जा सकता है, आम तौर पर सिर्फ़ पुरानी टैक्स व्यवस्था में। रसीदें संभालकर रखें और दोनों व्यवस्थाओं की तुलना <a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a> में करें।</li>
                        <li>बचत वाले हिस्से को मासिक SIP से अपने-आप चलने दें और देखें कि यह <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में कितना बनता है।</li>
                    </ul>''',
        'bn': f'''<h2>ভাগ করা আর জমানো, পাশাপাশি</h2>
                    <p>"কিরত করো, নাম জপো, ওয়ান্ড ছকো" (সৎভাবে উপার্জন করো, ঈশ্বরকে স্মরণ করো, সবার সঙ্গে ভাগ করো) কথাটিকে প্রায়ই গুরু নানক দেবজির শিক্ষার তিনটি মূল নীতির সারকথা বলা হয়, আর অনেক শিখ পরিবার দসবন্ধ মেনে উপার্জনের দশ ভাগের এক ভাগ দানের জন্য আলাদা রাখেন। দান আর সঞ্চয়কে অভ্যেস করার সহজ উপায়: মাসে ₹2,500 সেবা বা দানের জন্য (বছরে ₹30,000) আর ঠিক ততটাই নিজের ভবিষ্যতের জন্য সরিয়ে রাখুন। সঞ্চয়ের অংশটা 10 বছর SIP-এ থাকলে আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(GN_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>দানের ভাগটা মাইনের দিনেই, অন্য খরচের আগে আলাদা করুন, যাতে সেটা বাকি থাকা টাকার ওপর নির্ভর না করে।</li>
                        <li>স্বীকৃত রেজিস্টার্ড ট্রাস্ট ও তহবিলে দেওয়া দান ধারা 80G-তে বাদ পাওয়া যায়, সাধারণত শুধু পুরনো ট্যাক্স ব্যবস্থায়। রসিদ রেখে দিন আর দুই ব্যবস্থার তুলনা করুন <a href="/bn/income-tax-calculator">ইনকাম ট্যাক্স ক্যালকুলেটরে</a>।</li>
                        <li>সঞ্চয়ের ভাগটা মাসিক SIP দিয়ে নিজে থেকে চালু রাখুন, আর দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a> তা কতটা হয়।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Guru Nanak Jayanti in {YEAR}?', f'Guru Nanak Jayanti (Gurpurab) is on Sunday, 14 November {YEAR}, on Kartik Purnima, the full moon of Kartik. The central government calendar lists 14 November, while some state holiday lists show Saturday, 13 November, because the full moon begins on the morning of 13 November. Check with your local gurdwara.'),
               ('Why is Guru Nanak Jayanti celebrated?', 'It marks the birth anniversary of Guru Nanak Dev Ji, the first Sikh Guru, born in 1469 at Talwandi, now Nankana Sahib in Pakistan. It is also called Prakash Parv or Prakash Purab, the festival of light.'),
               ('How is Gurpurab celebrated?', 'Gurdwaras hold an Akhand Path, a continuous reading of the Guru Granth Sahib that ends on the day. Early-morning prabhat pheris and a nagar kirtan procession fill the streets, gurdwaras are lit up, and langar is served free to everyone, whatever their faith.'),
               ('Can I make a Gurpurab card with my name?', CARD_FAQ['en'])],
        'hi': [(f'{YEAR} में गुरु नानक जयंती कब है?', f'गुरु नानक जयंती (गुरपुरब) रविवार, 14 नवंबर {YEAR} को है, कार्तिक पूर्णिमा पर। केंद्र सरकार के कैलेंडर में 14 नवंबर है, जबकि कुछ राज्यों की छुट्टी सूची में शनिवार, 13 नवंबर है, क्योंकि पूर्णिमा 13 नवंबर की सुबह शुरू हो जाती है। अपने नज़दीकी गुरुद्वारे से पुष्टि कर लें।'),
               ('गुरु नानक जयंती क्यों मनाई जाती है?', 'यह सिखों के पहले गुरु, गुरु नानक देव जी की जयंती है। उनका जन्म 1469 में तलवंडी में हुआ था, जो अब पाकिस्तान में ननकाना साहिब कहलाता है। इसे प्रकाश पर्व या प्रकाश पुरब भी कहते हैं।'),
               ('गुरपुरब कैसे मनाया जाता है?', 'गुरुद्वारों में अखंड पाठ होता है, यानी गुरु ग्रंथ साहिब का लगातार पाठ, जो इसी दिन पूरा होता है। सुबह-सुबह प्रभात फेरियां और नगर कीर्तन निकलते हैं, गुरुद्वारे रोशनी से सजते हैं और हर धर्म के लोगों के लिए मुफ़्त लंगर चलता है।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', CARD_FAQ['hi'])],
        'bn': [(f'{YEAR} সালে গুরু নানক জয়ন্তী কবে?', f'গুরু নানক জয়ন্তী (গুরপুরব) রবিবার, 14 নভেম্বর {YEAR}, কার্তিক পূর্ণিমায়। কেন্দ্রীয় সরকারের ক্যালেন্ডারে 14 নভেম্বর, তবে কিছু রাজ্যের ছুটির তালিকায় শনিবার, 13 নভেম্বর, কারণ পূর্ণিমা শুরু হয় 13 নভেম্বর সকালেই। স্থানীয় গুরুদ্বারে জেনে নিন।'),
               ('গুরু নানক জয়ন্তী কেন পালন করা হয়?', 'এটি শিখ ধর্মের প্রথম গুরু, গুরু নানক দেবজির জন্মজয়ন্তী। তাঁর জন্ম 1469 সালে তলবন্দিতে, যা এখন পাকিস্তানের ননকানা সাহিব। একে প্রকাশ পর্ব বা প্রকাশ পুরবও বলা হয়।'),
               ('গুরপুরব কীভাবে পালন করা হয়?', 'গুরুদ্বারে অখণ্ড পাঠ হয়, অর্থাৎ গুরু গ্রন্থ সাহিবের টানা পাঠ, যা এই দিনে শেষ হয়। ভোরে প্রভাত ফেরি আর নগর কীর্তনের শোভাযাত্রা বেরোয়, গুরুদ্বার আলোয় সাজানো হয়, আর সব ধর্মের মানুষের জন্য বিনামূল্যে লঙ্গর চলে।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', CARD_FAQ['bn'])],
    })
