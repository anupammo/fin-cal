"""Women's Day and Holi."""
from wish_helpers import YEAR, inr, sip_fv
O = {}

SIP20 = sip_fv(3000, 12, 20)

O['womens-day'] = dict(
    slug='womens-day-wishes', motif='flower', iso=f'{YEAR}-03-08',
    palettes=[['#581c87', '#7e22ce', '#ffffff', '#f9a8d4'], ['#9d174d', '#db2777', '#ffffff', '#fde68a'], ['#134e4a', '#0f766e', '#ffffff', '#c4b5fd']],
    name=("Women's Day", 'महिला दिवस', 'নারী দিবস'),
    card=("Happy Women's Day", 'महिला दिवस की शुभकामनाएं', 'নারী দিবসের শুভেচ্ছা'),
    h1=("Women's Day Wishes", 'महिला दिवस की शुभकामनाएं', 'নারী দিবসের শুভেচ্ছা'),
    date=(f'Monday, 8 March {YEAR}: International Women\'s Day', f'सोमवार, 8 मार्च {YEAR}: अंतरराष्ट्रीय महिला दिवस', f'সোমবার, 8 মার্চ {YEAR}: আন্তর্জাতিক নারী দিবস'),
    sections={
        'en': [("Short Women's Day wishes", [
            "Happy Women's Day! Here's to the women who lead, build, teach, heal and keep going.",
            "To every woman: your dreams deserve as much room as anyone else's. Happy Women's Day.",
            "Strong, kind, curious and unstoppable. Wishing you a very happy Women's Day.",
            "Today and every day, thank you for the difference you make. Happy International Women's Day."]),
            ('For your mother', [
            "Maa, you ran our home like a CEO and loved us like no one else could. Happy Women's Day.",
            "To my mother, my first teacher and my toughest critic: thank you. Happy Women's Day."]),
            ('For your wife, sister or daughter', [
            "To my wife: thank you for being my partner in every plan and every dream. Happy Women's Day.",
            "Didi, you showed me how to be brave. Happy Women's Day!",
            "To my daughter: dream big, ask questions, and never let anyone make you feel small. Happy Women's Day."]),
            ('For colleagues', [
            "To the women on our team: your ideas, leadership and hard work move us forward every day. Happy Women's Day.",
            "Happy Women's Day to the colleague who always asks the right question. Keep leading.",
            "Wishing every woman in our office equal pay, an equal voice and every opportunity she has earned."]),
            ('For customers', [
            "Happy Women's Day to all our women customers. Thank you for trusting us with your plans.",
            "To every woman running a home, a shop or a company: we celebrate you today. Happy Women's Day."]),
            ("Women's Day WhatsApp status", [
            "Her money, her choices, her future. Happy Women's Day.",
            'Strong women plan, build and lift each other up.',
            "Equal today. Equal every day. Happy Women's Day."])],
        'hi': [('छोटी शुभकामनाएं', [
            'महिला दिवस की शुभकामनाएं! उन सभी महिलाओं को सलाम जो नेतृत्व करती हैं, कुछ बनाती हैं, सिखाती हैं और कभी हार नहीं मानतीं।',
            'हर महिला के सपनों को उतनी ही जगह मिले जितनी किसी और के सपनों को। महिला दिवस की शुभकामनाएं।',
            'मज़बूत, दयालु, जिज्ञासु और बेमिसाल। आपको महिला दिवस की ढेर सारी शुभकामनाएं।',
            'आज और हर दिन, आप जो बदलाव लाती हैं उसके लिए धन्यवाद। अंतरराष्ट्रीय महिला दिवस मुबारक।']),
            ('मां के लिए', [
            'मां, आपने घर को किसी CEO की तरह चलाया और हमें सबसे ज़्यादा प्यार दिया। महिला दिवस की शुभकामनाएं।',
            'मेरी पहली टीचर और सबसे सख़्त आलोचक, मेरी मां को धन्यवाद। महिला दिवस मुबारक।']),
            ('पत्नी, बहन या बेटी के लिए', [
            'मेरी पत्नी को: हर योजना और हर सपने में मेरी साथी बनने के लिए धन्यवाद। महिला दिवस की शुभकामनाएं।',
            'दीदी, हिम्मत से जीना आपने ही सिखाया। हैप्पी विमेंस डे!',
            'मेरी बेटी को: बड़े सपने देखो, सवाल पूछो, और किसी को ख़ुद को छोटा महसूस मत कराने दो। महिला दिवस की शुभकामनाएं।']),
            ('साथियों के लिए', [
            'हमारी टीम की सभी महिलाओं को: आपके विचार, नेतृत्व और मेहनत हमें हर दिन आगे बढ़ाते हैं। महिला दिवस की शुभकामनाएं।',
            'हमेशा सही सवाल पूछने वाली साथी को महिला दिवस की शुभकामनाएं। यूं ही आगे बढ़ती रहें।',
            'दफ़्तर की हर महिला को बराबर वेतन, बराबर आवाज़ और हर वो मौक़ा मिले जिसकी वह हक़दार है।']),
            ('ग्राहकों के लिए', [
            'हमारी सभी महिला ग्राहकों को महिला दिवस की शुभकामनाएं। अपनी योजनाओं के लिए हम पर भरोसा करने का शुक्रिया।',
            'घर, दुकान या कंपनी चलाने वाली हर महिला को आज हमारा सलाम। महिला दिवस मुबारक।']),
            ('व्हाट्सऐप स्टेटस', [
            'उसका पैसा, उसके फ़ैसले, उसका भविष्य। महिला दिवस की शुभकामनाएं।',
            'मज़बूत महिलाएं योजना बनाती हैं, आगे बढ़ती हैं और दूसरों को भी साथ लेकर चलती हैं।',
            'आज भी बराबर, हर दिन बराबर। महिला दिवस मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'নারী দিবসের শুভেচ্ছা! যাঁরা নেতৃত্ব দেন, গড়ে তোলেন, শেখান আর কখনো থামেন না, তাঁদের সবাইকে কুর্নিশ।',
            'প্রতিটা মেয়ের স্বপ্ন যেন অন্য সবার মতোই সমান জায়গা পায়। নারী দিবসের শুভেচ্ছা।',
            'দৃঢ়, দয়ালু, কৌতূহলী আর অদম্য। আপনাকে নারী দিবসের অনেক শুভেচ্ছা।',
            'আজ এবং প্রতিদিন, আপনি যে পরিবর্তন আনেন তার জন্য ধন্যবাদ। আন্তর্জাতিক নারী দিবসের শুভেচ্ছা।']),
            ('মায়ের জন্য', [
            'মা, তুমি সংসার চালিয়েছ এক দক্ষ CEO-র মতো, আর ভালোবেসেছ সবার চেয়ে বেশি। নারী দিবসের শুভেচ্ছা।',
            'আমার প্রথম শিক্ষক আর সবচেয়ে কড়া সমালোচক, আমার মাকে ধন্যবাদ। শুভ নারী দিবস।']),
            ('স্ত্রী, দিদি বা মেয়ের জন্য', [
            'আমার স্ত্রীকে: প্রতিটা পরিকল্পনা আর প্রতিটা স্বপ্নে পাশে থাকার জন্য ধন্যবাদ। নারী দিবসের শুভেচ্ছা।',
            'দিদি, সাহস নিয়ে বাঁচতে তুই-ই শিখিয়েছিস। শুভ নারী দিবস!',
            'আমার মেয়েকে: বড় স্বপ্ন দেখ, প্রশ্ন কর, আর কাউকে নিজেকে ছোট ভাবাতে দিস না। নারী দিবসের শুভেচ্ছা।']),
            ('সহকর্মীদের জন্য', [
            'আমাদের টিমের সব মহিলাকে: আপনাদের ভাবনা, নেতৃত্ব আর পরিশ্রম আমাদের রোজ এগিয়ে নিয়ে যায়। নারী দিবসের শুভেচ্ছা।',
            'সবসময় ঠিক প্রশ্নটা করা সহকর্মীকে নারী দিবসের শুভেচ্ছা। এভাবেই এগিয়ে চলুন।',
            'অফিসের প্রতিটা মহিলা পান সমান বেতন, সমান কণ্ঠ আর প্রাপ্য প্রতিটা সুযোগ।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সব মহিলা গ্রাহককে নারী দিবসের শুভেচ্ছা। নিজের পরিকল্পনায় আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ।',
            'সংসার, দোকান বা কোম্পানি — যিনি যা-ই চালান, প্রতিটা মহিলাকে আজ আমাদের কুর্নিশ। শুভ নারী দিবস।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'তাঁর টাকা, তাঁর সিদ্ধান্ত, তাঁর ভবিষ্যৎ। নারী দিবসের শুভেচ্ছা।',
            'সাহসী মেয়েরা পরিকল্পনা করে, এগিয়ে যায়, আর অন্যদেরও সঙ্গে নেয়।',
            'আজও সমান, প্রতিদিন সমান। শুভ নারী দিবস।'])],
    },
    money={
        'en': f'''<h2>The gift that lasts: money of her own</h2>
                    <p>Flowers fade. Savings in her own name keep growing. ₹3,000 a month in a SIP for 20 years grows to about <b>{inr(SIP20)}</b> at an assumed 12% a year (returns are not guaranteed). A few things worth doing this Women's Day:</p>
                    <ul>
                        <li>Start a SIP or a <a href="ppf-calculator">PPF account</a> in her own name. Try amounts in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Plan her retirement separately; women often live longer and take career breaks. The <a href="retirement-calculator">retirement calculator</a> shows how much is needed.</li>
                        <li>For a daughter under 10, see what a <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi account</a> can build.</li>
                        <li>Check that she is the nominee where she should be, and that she knows where every account and policy is.</li>
                    </ul>''',
        'hi': f'''<h2>ऐसा तोहफ़ा जो बढ़ता रहे: उसके अपने नाम का पैसा</h2>
                    <p>फूल मुरझा जाते हैं, उसके नाम की बचत बढ़ती रहती है। 20 साल तक हर महीने ₹3,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(SIP20)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। इस महिला दिवस ये काम करें:</p>
                    <ul>
                        <li>उसके अपने नाम पर SIP या <a href="/hi/ppf-calculator">PPF खाता</a> शुरू करें। रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                        <li>उसके रिटायरमेंट की अलग योजना बनाएं; महिलाएं अक्सर ज़्यादा जीती हैं और करियर में ब्रेक लेती हैं। <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> बताएगा कितना चाहिए।</li>
                        <li>10 साल से छोटी बेटी के लिए देखें <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि खाता</a> कितना बना सकता है।</li>
                        <li>देखें कि जहां होना चाहिए वहां वह नॉमिनी है, और उसे हर खाते और पॉलिसी की जानकारी है।</li>
                    </ul>''',
        'bn': f'''<h2>যে উপহার বাড়তেই থাকে: তাঁর নিজের নামে টাকা</h2>
                    <p>ফুল শুকিয়ে যায়, তাঁর নামের সঞ্চয় বাড়তে থাকে। 20 বছর ধরে মাসে ₹3,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(SIP20)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। এই নারী দিবসে যা করতে পারেন:</p>
                    <ul>
                        <li>তাঁর নিজের নামে SIP বা <a href="/bn/ppf-calculator">PPF অ্যাকাউন্ট</a> খুলুন। অঙ্ক দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>তাঁর অবসরের আলাদা পরিকল্পনা করুন; মেয়েরা প্রায়ই বেশি দিন বাঁচেন আর কেরিয়ারে বিরতি নেন। <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটর</a> দেখাবে কত লাগবে।</li>
                        <li>10 বছরের কম বয়সী মেয়ের জন্য দেখুন <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি অ্যাকাউন্ট</a> কত গড়তে পারে।</li>
                        <li>যেখানে দরকার সেখানে তিনি নমিনি কি না, আর প্রতিটা অ্যাকাউন্ট ও পলিসির খোঁজ তিনি জানেন কি না, দেখে নিন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f"When is Women's Day in {YEAR}?", f"International Women's Day is on Monday, 8 March {YEAR}. It falls on 8 March every year."),
               ("Why is Women's Day celebrated on 8 March?", "It grew out of women workers' movements for fair pay, working hours and the right to vote in the early 1900s. The United Nations began marking 8 March as International Women's Day in 1975."),
               ("What is a good Women's Day gift?", "Something that lasts: a SIP, FD or PPF account in her name, a health insurance policy, or a course she has wanted to take. Pair it with a card made on this page."),
               ("Can I make a Women's Day card with a name?", 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free.')],
        'hi': [(f'{YEAR} में महिला दिवस कब है?', f'अंतरराष्ट्रीय महिला दिवस सोमवार, 8 मार्च {YEAR} को है। यह हर साल 8 मार्च को ही मनाया जाता है।'),
               ('महिला दिवस 8 मार्च को क्यों मनाते हैं?', '1900 के दशक की शुरुआत में बराबर वेतन, काम के घंटे और वोट के अधिकार के लिए महिला कामगारों के आंदोलनों से यह दिन शुरू हुआ। संयुक्त राष्ट्र ने 1975 से 8 मार्च को अंतरराष्ट्रीय महिला दिवस मनाना शुरू किया।'),
               ('महिला दिवस पर अच्छा तोहफ़ा क्या है?', 'जो लंबे समय तक काम आए: उसके नाम पर SIP, FD या PPF खाता, हेल्थ इंश्योरेंस, या कोई कोर्स जो वह करना चाहती हो। साथ में इस पेज से बना कार्ड भेजें।'),
               ('क्या नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है।')],
        'bn': [(f'{YEAR} সালে নারী দিবস কবে?', f'আন্তর্জাতিক নারী দিবস সোমবার, 8 মার্চ {YEAR}। প্রতি বছর 8 মার্চেই পালিত হয়।'),
               ('8 মার্চ নারী দিবস কেন?', '1900-এর দশকের শুরুতে সমান মজুরি, কাজের সময় আর ভোটাধিকারের দাবিতে মহিলা শ্রমিকদের আন্দোলন থেকে এই দিনের শুরু। রাষ্ট্রসংঘ 1975 থেকে 8 মার্চকে আন্তর্জাতিক নারী দিবস হিসেবে পালন করছে।'),
               ('নারী দিবসে ভালো উপহার কী?', 'যা দীর্ঘদিন কাজে লাগে: তাঁর নামে SIP, FD বা PPF অ্যাকাউন্ট, স্বাস্থ্যবিমা, বা তাঁর পছন্দের কোনো কোর্স। সঙ্গে এই পাতা থেকে বানানো কার্ড পাঠান।'),
               ('নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে।')],
    })

O['holi'] = dict(
    slug='holi-wishes', motif='holi', iso=f'{YEAR}-03-22',
    palettes=[['#6d28d9', '#db2777', '#ffffff', '#facc15'], ['#0e7490', '#16a34a', '#ffffff', '#f472b6'], ['#c2410c', '#e11d48', '#ffffff', '#fde047']],
    name=('Holi', 'होली', 'দোলযাত্রা'),
    card=('Happy Holi', 'होली की हार्दिक शुभकामनाएं', 'শুভ দোলযাত্রা'),
    h1=('Holi Wishes', 'होली की शुभकामनाएं', 'দোলযাত্রা ও হোলির শুভেচ্ছা'),
    date=(f'Monday, 22 March {YEAR} (Holika Dahan on Sunday evening, 21 March)', f'सोमवार, 22 मार्च {YEAR} (होलिका दहन रविवार, 21 मार्च की शाम)', f'হোলি সোমবার, 22 মার্চ {YEAR}; দোলযাত্রা পূর্ণিমায়, সাধারণত এক দিন আগে (পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Holi wishes', [
            'Happy Holi! May your life be as bright as the colours on your face today.',
            'Gulal in the air, gujiya on the plate, and the people you love all around. Happy Holi!',
            'Let the colours wash away old quarrels. Wishing you a joyful, colourful Holi.',
            'May this Holi fill your year with every colour of happiness.',
            'Bura na mano, Holi hai! Wishing you a day full of laughter and colour.']),
            ('Wishes for family', [
            'To my family: you are the brightest colours in my life. Happy Holi to all of us.',
            'Maa, Papa, wishing you a Holi of good health, sweet gujiyas and a house full of laughter.',
            'May the colours of Holi keep our family close, cheerful and together.',
            'Missing home this Holi. Save some gulal and a gujiya for me!']),
            ('Wishes for friends', [
            'Water balloons ready, excuses not accepted. Happy Holi, friends!',
            'Friends who play Holi together stay colourful together. Have a great one!',
            'May your Holi be loud, messy and full of people you love.',
            "Here's to colours that come off and memories that never do. Happy Holi!"]),
            ('Wishes for customers and colleagues', [
            'Wishing you and your family a safe, joyful and colourful Holi. Thank you for your trust.',
            'Happy Holi from all of us. May this festival bring new colour to your home and your business.',
            'Warm Holi wishes to our customers and partners. Play safe, and enjoy every colour.']),
            ('Holi WhatsApp status', [
            "Life is colourful. Today, it's official. Happy Holi.",
            'Gulal on the cheeks, gujiya in hand, joy in the heart.',
            'Play with colours, not with feelings. Happy Holi.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'होली की हार्दिक शुभकामनाएं! आपकी ज़िंदगी आज के रंगों जितनी ही चमकदार हो।',
            'हवा में गुलाल, थाली में गुजिया और आसपास अपने लोग। हैप्पी होली!',
            'रंगों के साथ पुराने गिले-शिकवे भी धुल जाएं। आपको रंग-भरी होली की शुभकामनाएं।',
            'यह होली आपके साल को ख़ुशियों के हर रंग से भर दे।',
            'बुरा न मानो, होली है! हंसी और रंगों से भरे दिन की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'मेरे परिवार को: मेरी ज़िंदगी के सबसे गहरे रंग आप ही हैं। हम सबको होली मुबारक।',
            'मां-पापा, आपकी होली अच्छी सेहत, मीठी गुजिया और हंसी से भरे घर वाली हो।',
            'होली के रंग हमारे परिवार को हमेशा पास, ख़ुश और एक साथ रखें।',
            'इस होली घर की बहुत याद आ रही है। मेरे लिए थोड़ा गुलाल और एक गुजिया बचाकर रखना!']),
            ('दोस्तों के लिए', [
            'पिचकारी तैयार, बहाने नहीं चलेंगे। हैप्पी होली दोस्तो!',
            'जो दोस्त साथ होली खेलते हैं, उनकी दोस्ती का रंग कभी नहीं उतरता।',
            'तुम्हारी होली शोर-शराबे, मस्ती और अपनों से भरी हो।',
            'रंग तो उतर जाएंगे, पर ये यादें कभी नहीं। होली मुबारक!']),
            ('ग्राहकों और साथियों के लिए', [
            'आपको और आपके परिवार को सुरक्षित, ख़ुशहाल और रंग-भरी होली की शुभकामनाएं। आपके भरोसे के लिए धन्यवाद।',
            'हम सबकी ओर से होली मुबारक। यह त्योहार आपके घर और कारोबार में नए रंग भरे।',
            'हमारे सभी ग्राहकों और साझेदारों को होली की हार्दिक शुभकामनाएं। सुरक्षित खेलें, हर रंग का मज़ा लें।']),
            ('व्हाट्सऐप स्टेटस', [
            'ज़िंदगी रंगीन है, आज तो पक्का। हैप्पी होली।',
            'गालों पर गुलाल, हाथ में गुजिया, दिल में ख़ुशी।',
            'रंगों से खेलो, जज़्बातों से नहीं। होली मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'দোলযাত্রার অনেক শুভেচ্ছা! আজকের রঙের মতোই রঙিন হোক আপনার জীবন।',
            'বাতাসে আবির, হাতে মিষ্টি আর চারপাশে প্রিয় মানুষ। শুভ দোল!',
            'রঙের সঙ্গে ধুয়ে যাক পুরনো মান-অভিমান। রঙিন দোলের শুভেচ্ছা।',
            'ওরে গৃহবাসী, খোল্ দ্বার খোল্, লাগল যে দোল — শুভ বসন্ত উৎসব।',
            'এই দোল আপনার বছর ভরিয়ে দিক খুশির সব রঙে।']),
            ('পরিবারের জন্য', [
            'বাড়ির সবাইকে: তোমরাই আমার জীবনের সবচেয়ে উজ্জ্বল রং। শুভ দোলযাত্রা।',
            'মা, বাবা, তোমাদের পায়ে আবির দিয়ে প্রণাম। ভালো থেকো, সুস্থ থেকো। শুভ দোল।',
            'দোলের রং আমাদের পরিবারকে রাখুক কাছাকাছি, হাসিখুশি আর একসঙ্গে।',
            'এবার দোলে বাড়ির কথা খুব মনে পড়ছে। আমার জন্য একটু আবির আর মিষ্টি রেখে দিও!']),
            ('বন্ধুদের জন্য', [
            'পিচকারি তৈরি, অজুহাত চলবে না। শুভ দোল বন্ধুরা!',
            'যারা একসঙ্গে রং খেলে, তাদের বন্ধুত্বের রং কখনো ওঠে না।',
            'তোর দোল হোক হইচই, মজা আর প্রিয় মানুষে ভরা।',
            'রং উঠে যাবে, স্মৃতিগুলো থেকে যাবে। শুভ হোলি!']),
            ('গ্রাহক আর সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে নিরাপদ, আনন্দময় আর রঙিন দোলের শুভেচ্ছা। ভরসা রাখার জন্য ধন্যবাদ।',
            'আমাদের সবার পক্ষ থেকে শুভ দোলযাত্রা। এই উৎসব আপনার ঘরে আর ব্যবসায় আনুক নতুন রং।',
            'আমাদের সব গ্রাহক ও সহযোগীকে দোলের আন্তরিক শুভেচ্ছা। সাবধানে খেলুন, প্রতিটা রং উপভোগ করুন।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'জীবন রঙিন, আজ তো বটেই। শুভ দোল।',
            'গালে আবির, হাতে মিষ্টি, মনে খুশি।',
            'রং নিয়ে খেলুন, মন নিয়ে নয়। শুভ হোলি।'])],
    },
    money={
        'en': '''<h2>Holi is nine days before 31 March: finish your year-end money jobs</h2>
                    <p>This financial year ends on <b>31 March</b>. Before the holiday mood takes over, tick off three things:</p>
                    <ul>
                        <li><b>Tax-saving investments</b>, if you use the old regime. The <a href="80c-tax-saving-calculator">tax-saving planner</a> shows what is left, and the <a href="income-tax-calculator">income tax calculator</a> compares both regimes.</li>
                        <li><b>Keep PPF and Sukanya accounts active.</b> A PPF account needs at least ₹500 a year and a Sukanya Samriddhi account at least ₹250, deposited by 31 March. See the <a href="ppf-calculator">PPF</a> and <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya</a> calculators.</li>
                        <li><b>Keep proofs together</b>: rent receipts, insurance premiums and donation receipts, for your employer or your return.</li>
                    </ul>''',
        'hi': '''<h2>होली 31 मार्च से नौ दिन पहले है: साल के आख़िर के पैसे वाले काम निपटा लें</h2>
                    <p>यह वित्त वर्ष <b>31 मार्च</b> को ख़त्म होता है। छुट्टियों के मूड से पहले ये तीन काम कर लें:</p>
                    <ul>
                        <li><b>टैक्स बचत का निवेश</b>, अगर आप पुरानी व्यवस्था में हैं। <a href="/hi/80c-tax-saving-calculator">टैक्स बचत प्लानर</a> बताएगा कितना बाक़ी है, और <a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a> दोनों व्यवस्थाओं की तुलना करता है।</li>
                        <li><b>PPF और सुकन्या खाते चालू रखें।</b> PPF में साल में कम से कम ₹500 और सुकन्या समृद्धि में कम से कम ₹250, 31 मार्च तक जमा करने होते हैं। <a href="/hi/ppf-calculator">PPF</a> और <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या</a> कैलकुलेटर देखें।</li>
                        <li><b>सारे प्रूफ़ एक जगह रखें</b>: किराए की रसीद, बीमा प्रीमियम और दान की रसीदें, अपने दफ़्तर या रिटर्न के लिए।</li>
                    </ul>''',
        'bn': '''<h2>দোল 31 মার্চের ঠিক আগে: বছর শেষের টাকার কাজগুলো সেরে ফেলুন</h2>
                    <p>এই অর্থবর্ষ শেষ হচ্ছে <b>31 মার্চ</b>। ছুটির মেজাজে ঢোকার আগে তিনটে কাজ করে নিন:</p>
                    <ul>
                        <li><b>কর-সাশ্রয়ী বিনিয়োগ</b>, যদি পুরনো ব্যবস্থায় থাকেন। <a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটরে</a> দুই ব্যবস্থা মিলিয়ে দেখুন; কত বিনিয়োগ বাকি তা দেখাবে <a href="/80c-tax-saving-calculator">কর-সাশ্রয় প্ল্যানার</a> (ইংরেজিতে)।</li>
                        <li><b>PPF আর সুকন্যা অ্যাকাউন্ট চালু রাখুন।</b> PPF-এ বছরে অন্তত ₹500 আর সুকন্যা সমৃদ্ধিতে অন্তত ₹250, 31 মার্চের মধ্যে জমা দিতে হয়। দেখুন <a href="/bn/ppf-calculator">PPF</a> আর <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা</a> ক্যালকুলেটর।</li>
                        <li><b>সব প্রমাণপত্র এক জায়গায় রাখুন</b>: বাড়িভাড়ার রসিদ, বিমার প্রিমিয়াম আর দানের রসিদ, অফিস বা রিটার্নের জন্য।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Holi in {YEAR}?', f'Holi, the day of colours, is on Monday, 22 March {YEAR}, with Holika Dahan on the evening of Sunday, 21 March. Dol Jatra in Bengal falls on the full moon, usually a day before; check your local calendar.'),
               ('Why is Holi celebrated?', 'Holi celebrates the arrival of spring and the victory of good over evil: Holika Dahan recalls Prahlad being saved from the fire, and the colours recall Krishna and Radha. In Bengal, Dol Jatra honours Radha-Krishna, and Basanta Utsav at Santiniketan was started by Rabindranath Tagore.'),
               ('How can I play a safe Holi?', 'Use natural or herbal colours, put oil on your skin and hair first, protect your eyes, keep your phone in a zip pouch, and never put colour on anyone, or any animal, who does not want it.'),
               ('Can I make a Holi card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it on WhatsApp. It is free.')],
        'hi': [(f'{YEAR} में होली कब है?', f'रंगों वाली होली सोमवार, 22 मार्च {YEAR} को है, और होलिका दहन रविवार, 21 मार्च की शाम। स्थानीय पंचांग में मुहूर्त ज़रूर देख लें।'),
               ('होली क्यों मनाई जाती है?', 'होली वसंत के आने और बुराई पर अच्छाई की जीत का त्योहार है: होलिका दहन में प्रह्लाद के आग से बच निकलने की कथा याद की जाती है, और रंग राधा-कृष्ण की होली की याद दिलाते हैं।'),
               ('सुरक्षित होली कैसे खेलें?', 'प्राकृतिक या हर्बल रंग इस्तेमाल करें, पहले त्वचा और बालों पर तेल लगाएं, आंखें बचाएं, फ़ोन ज़िप पाउच में रखें, और जो न चाहे उस पर — इंसान हो या जानवर — रंग न डालें।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड करें या व्हाट्सऐप पर शेयर करें। यह मुफ़्त है।')],
        'bn': [(f'{YEAR} সালে দোল আর হোলি কবে?', f'রঙের হোলি সোমবার, 22 মার্চ {YEAR}। বাংলার দোলযাত্রা হয় ফাল্গুনী পূর্ণিমায়, সাধারণত তার এক দিন আগে; সঠিক দিন পঞ্জিকা দেখে নিন।'),
               ('দোলযাত্রা কেন পালন করা হয়?', 'দোলযাত্রা রাধা-কৃষ্ণের উৎসব আর বসন্তের আগমনী। এই দিনই শ্রীচৈতন্যদেবের জন্মতিথি। শান্তিনিকেতনের বসন্ত উৎসব শুরু করেছিলেন রবীন্দ্রনাথ ঠাকুর।'),
               ('নিরাপদে দোল খেলব কীভাবে?', 'প্রাকৃতিক বা ভেষজ আবির ব্যবহার করুন, আগে ত্বকে আর চুলে তেল মাখুন, চোখ বাঁচান, ফোন জিপ-পাউচে রাখুন, আর যে চায় না — মানুষ হোক বা পশু — তাকে রং দেবেন না।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে।')],
    })

