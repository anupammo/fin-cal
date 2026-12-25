"""Maha Shivratri, Eid ul-Fitr, Chaitra Navratri (Gudi Padwa, Ugadi), Baisakhi, Ambedkar Jayanti, Poila Baisakh and Ram Navami."""
from wish_helpers import YEAR, inr, sip_fv
O = {}

SIP15 = sip_fv(2000, 12, 15)
EIDI10 = sip_fv(1000, 12, 10)
NY10 = sip_fv(5000, 12, 10)
HARVEST25 = sip_fv(3000, 12, 25)

O['maha-shivratri'] = dict(
    slug='maha-shivratri-wishes', motif='moon', iso=f'{YEAR}-03-06',
    palettes=[['#1e1b4b', '#3730a3', '#ffffff', '#93c5fd'], ['#0f172a', '#334155', '#ffffff', '#fbbf24'], ['#164e63', '#0e7490', '#ffffff', '#e0f2fe']],
    name=('Maha Shivratri', 'महाशिवरात्रि', 'মহাশিবরাত্রি'),
    card=('Happy Maha Shivratri', 'महाशिवरात्रि की हार्दिक शुभकामनाएं', 'শুভ মহাশিবরাত্রি'),
    h1=('Maha Shivratri Wishes', 'महाशिवरात्रि की शुभकामनाएं', 'মহাশিবরাত্রির শুভেচ্ছা'),
    date=(f'Saturday, 6 March {YEAR} (night worship on 6 March; the fast is usually broken on the morning of 7 March; timings vary by city)',
          f'शनिवार, 6 मार्च {YEAR} (रात्रि पूजा 6 मार्च की रात; व्रत का पारण आम तौर पर 7 मार्च की सुबह; समय शहर के हिसाब से बदलता है)',
          f'শনিবার, 6 মার্চ {YEAR} (রাতের পুজো 6 মার্চ; উপবাস ভাঙা হয় সাধারণত 7 মার্চ সকালে; সময় শহর অনুযায়ী বদলায়)'),
    sections={
        'en': [('Short Maha Shivratri wishes', [
            'Har Har Mahadev! May Lord Shiva bless you with calm, courage and good health this Maha Shivratri.',
            'On this holy night, may every prayer you offer bring peace to your heart. Happy Maha Shivratri.',
            'Om Namah Shivaya. Wishing you a Maha Shivratri full of devotion, strength and quiet joy.',
            'May Bholenath take away your worries and fill your home with peace. Happy Maha Shivratri.']),
            ('For family', [
            'Maa, Papa: may Mahadev keep you healthy and our home full of peace, this Shivratri and always.',
            "To my family keeping the night vigil together: may Shiva's blessings stay with us all year.",
            'Wishing my grandparents a peaceful Maha Shivratri. Your faith taught us patience and kindness.']),
            ('For friends', [
            'To my friend who never misses the temple queue on Shivratri: may Bholenath grant every wish on your list!',
            'May this Maha Shivratri give you the strength to drop what weighs you down and begin again. Har Har Mahadev, dost.',
            'Fasting, chanting and staying up all night: may your devotion come back to you as a year of good news.']),
            ('For colleagues', [
            'Wishing you and your family a peaceful Maha Shivratri. May the year ahead bring focus and success.',
            'Happy Maha Shivratri to the whole team. May calm minds and steady effort carry us through every deadline.']),
            ('For customers', [
            'Warm Maha Shivratri wishes to you and your family. Thank you for trusting us. May Mahadev bless your home.',
            'On Maha Shivratri, we pray for your health, peace and prosperity. Thank you for being with us.']),
            ('Maha Shivratri WhatsApp status', [
            'Har Har Mahadev. Calm mind, steady heart.',
            'Om Namah Shivaya. Happy Maha Shivratri.',
            'Keep the faith, keep the patience. Mahadev is watching over you.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'हर हर महादेव! महाशिवरात्रि पर भोलेनाथ आपको सुख, शांति और अच्छी सेहत दें।',
            'इस पावन रात आपकी हर प्रार्थना पूरी हो और मन को सुकून मिले। महाशिवरात्रि की हार्दिक शुभकामनाएं।',
            'ॐ नमः शिवाय। महादेव की कृपा से आपका जीवन भक्ति, शक्ति और ख़ुशी से भरा रहे।',
            'भोले बाबा आपकी सारी चिंताएं हर लें और घर में शांति बनी रहे। महाशिवरात्रि की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'मां-पापा, महादेव आपको हमेशा स्वस्थ रखें और हमारे घर में यूं ही सुख-शांति बनी रहे। महाशिवरात्रि की शुभकामनाएं।',
            'साथ बैठकर जागरण करने वाले मेरे परिवार को महाशिवरात्रि की शुभकामनाएं। शिव जी का आशीर्वाद पूरे साल हमारे साथ रहे।',
            'दादी-दादाजी, आपकी आस्था ने हमें धैर्य और दया सिखाई। आपको महाशिवरात्रि की ढेरों शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'शिवरात्रि पर मंदिर की लाइन में सबसे आगे खड़े रहने वाले मेरे दोस्त को शुभकामनाएं! भोलेनाथ तेरी हर मुराद पूरी करें।',
            'जो बोझ मन पर है, इस शिवरात्रि उसे महादेव को सौंप दे और नई शुरुआत कर। हर हर महादेव, यार।',
            'व्रत, जाप और रात भर का जागरण, तेरी भक्ति का फल पूरे साल अच्छी ख़बरों के रूप में मिले।']),
            ('साथियों के लिए', [
            'आपको और आपके परिवार को महाशिवरात्रि की शुभकामनाएं। आने वाला साल एकाग्रता और सफलता लेकर आए।',
            'पूरी टीम को महाशिवरात्रि की शुभकामनाएं। शांत मन और लगातार मेहनत से हर डेडलाइन पार हो।']),
            ('ग्राहकों के लिए', [
            'आपको और आपके परिवार को महाशिवरात्रि की हार्दिक शुभकामनाएं। हम पर भरोसे के लिए धन्यवाद, महादेव आपका घर ख़ुशियों से भर दें।',
            'महाशिवरात्रि पर हम आपकी अच्छी सेहत, शांति और समृद्धि की कामना करते हैं। हमारे साथ बने रहने के लिए शुक्रिया।']),
            ('व्हाट्सऐप स्टेटस', [
            'हर हर महादेव। शांत मन, अडिग विश्वास।',
            'ॐ नमः शिवाय। महाशिवरात्रि की शुभकामनाएं।',
            'धैर्य रखो, भरोसा रखो, भोलेनाथ सब देख रहे हैं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'হর হর মহাদেব! মহাশিবরাত্রিতে ভোলেবাবা আপনাকে শান্তি, সাহস আর সুস্বাস্থ্য দিন।',
            'এই পুণ্য রাতে আপনার প্রতিটা প্রার্থনা পূর্ণ হোক, মন শান্ত থাকুক। শুভ মহাশিবরাত্রি।',
            'ওঁ নমঃ শিবায়। মহাদেবের আশীর্বাদে জীবন ভরে উঠুক ভক্তি, শক্তি আর আনন্দে।',
            'ভোলানাথ সব দুশ্চিন্তা দূর করুন, ঘরে শান্তি থাকুক। মহাশিবরাত্রির শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'মা, বাবা: মহাদেব তোমাদের সুস্থ রাখুন আর আমাদের সংসারে সুখ-শান্তি বজায় থাকুক। শুভ মহাশিবরাত্রি।',
            'মা আজ সারাদিন উপোস করে শিবের মাথায় জল ঢালবে, সেই পুণ্যে আমাদের সবার মঙ্গল হোক। শুভ শিবরাত্রি।',
            'ঠাকুমা, দাদু: তোমাদের বিশ্বাসই আমাদের ধৈর্য আর মমতা শিখিয়েছে। মহাশিবরাত্রির অনেক শুভেচ্ছা।']),
            ('বন্ধুদের জন্য', [
            'শিবরাত্রিতে মন্দিরের লাইনে সবার আগে দাঁড়ানো বন্ধুকে শুভেচ্ছা! ভোলেবাবা তোর সব ইচ্ছে পূরণ করুন।',
            'মনের যত ভার, এই শিবরাত্রিতে মহাদেবের কাছে রেখে নতুন করে শুরু কর। হর হর মহাদেব, বন্ধু।',
            'উপোস, জপ আর রাত জাগা — তোর ভক্তির ফল সারা বছর ভালো খবর হয়ে আসুক।']),
            ('সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে মহাশিবরাত্রির শুভেচ্ছা। আগামী দিনগুলো মনোযোগ আর সাফল্যে ভরে উঠুক।',
            'পুরো টিমকে শুভ মহাশিবরাত্রি। শান্ত মাথা আর একটানা পরিশ্রমে প্রতিটা ডেডলাইন পার হোক।']),
            ('গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে মহাশিবরাত্রির আন্তরিক শুভেচ্ছা। আমাদের ওপর ভরসা রাখার জন্য ধন্যবাদ।',
            'মহাশিবরাত্রিতে আপনার সুস্বাস্থ্য, শান্তি আর সমৃদ্ধি কামনা করি। পাশে থাকার জন্য কৃতজ্ঞ।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'হর হর মহাদেব। শান্ত মন, অটল বিশ্বাস।',
            'ওঁ নমঃ শিবায়। শুভ মহাশিবরাত্রি।',
            'ধৈর্য রাখো, ভরসা রাখো, ভোলানাথ সব দেখছেন।'])],
    },
    money={
        'en': f'''<h2>Patience is a money skill too</h2>
                    <p>Shivratri is a night of patience and steady devotion, and that is exactly how long-term savings grow. ₹2,000 a month in a SIP for 15 years grows to about <b>{inr(SIP15)}</b> at an assumed 12% a year (returns are not guaranteed). A few ways to practise patience with money:</p>
                    <ul>
                        <li>Start a small monthly SIP and keep it going when markets fall. See the numbers in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Raise the SIP a little every year with your salary. The <a href="step-up-sip-calculator">step-up SIP calculator</a> shows how much difference it makes.</li>
                        <li>For safe, slow and steady savings, see what a <a href="ppf-calculator">PPF account</a> can build over its 15-year term.</li>
                    </ul>''',
        'hi': f'''<h2>धैर्य पैसों का भी गुण है</h2>
                    <p>शिवरात्रि धैर्य और लगातार भक्ति की रात है, और लंबी बचत भी ठीक ऐसे ही बढ़ती है। 15 साल तक हर महीने ₹2,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(SIP15)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। पैसों में धैर्य ऐसे रखें:</p>
                    <ul>
                        <li>छोटी मासिक SIP शुरू करें और बाज़ार गिरने पर भी उसे चालू रखें। आंकड़े <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                        <li>हर साल वेतन बढ़ने पर SIP भी थोड़ी बढ़ाएं। <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> बताएगा इससे कितना फ़र्क़ पड़ता है।</li>
                        <li>सुरक्षित और धीमी-स्थिर बचत के लिए देखें कि <a href="/hi/ppf-calculator">PPF खाता</a> अपनी 15 साल की अवधि में कितना बना सकता है।</li>
                    </ul>''',
        'bn': f'''<h2>ধৈর্য টাকারও গুণ</h2>
                    <p>শিবরাত্রি ধৈর্য আর একটানা ভক্তির রাত, আর দীর্ঘমেয়াদি সঞ্চয়ও ঠিক এভাবেই বাড়ে। 15 বছর ধরে মাসে ₹2,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(SIP15)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। টাকার ব্যাপারে ধৈর্য রাখার কয়েকটা উপায়:</p>
                    <ul>
                        <li>ছোট একটা মাসিক SIP শুরু করুন, বাজার পড়লেও চালু রাখুন। হিসেব দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>প্রতি বছর মাইনে বাড়লে SIP-ও একটু বাড়ান। <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটর</a> দেখাবে তাতে কতটা তফাত হয়।</li>
                        <li>নিরাপদ, ধীর কিন্তু স্থির সঞ্চয়ের জন্য দেখুন <a href="/bn/ppf-calculator">PPF অ্যাকাউন্ট</a> তার 15 বছরের মেয়াদে কত গড়তে পারে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Maha Shivratri in {YEAR}?', f'Maha Shivratri is on Saturday, 6 March {YEAR}. The main worship is through the night of 6 March, and the fast is usually broken on the morning of 7 March. Exact timings vary by city, so check a local panchang.'),
               ('How is the date of Maha Shivratri decided?', 'It falls on the 14th day (Chaturdashi) of the waning moon in the month of Phalguna, which some calendars call Magha. Because it follows the lunar calendar, the date changes every year.'),
               ('How is Maha Shivratri celebrated?', 'The night is dedicated to Lord Shiva. Devotees fast, stay awake through the night, chant Om Namah Shivaya and offer water, milk and bel leaves to the Shiva linga. Many believe it marks the marriage of Shiva and Parvati.'),
               ('Can I make a Maha Shivratri card with my name?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and is made in your browser.')],
        'hi': [(f'{YEAR} में महाशिवरात्रि कब है?', f'महाशिवरात्रि शनिवार, 6 मार्च {YEAR} को है। मुख्य पूजा 6 मार्च की रात होगी और व्रत का पारण आम तौर पर 7 मार्च की सुबह होता है। सही समय शहर के हिसाब से बदलता है, इसलिए स्थानीय पंचांग देख लें।'),
               ('महाशिवरात्रि की तारीख़ कैसे तय होती है?', 'यह फाल्गुन मास (कुछ पंचांगों में माघ) के कृष्ण पक्ष की चतुर्दशी को आती है। चंद्र पंचांग पर आधारित होने से इसकी तारीख़ हर साल बदलती है।'),
               ('महाशिवरात्रि कैसे मनाई जाती है?', 'यह रात भगवान शिव को समर्पित है। भक्त व्रत रखते हैं, रात भर जागरण करते हैं, ॐ नमः शिवाय का जाप करते हैं और शिवलिंग पर जल, दूध और बेलपत्र चढ़ाते हैं। बहुत से लोग मानते हैं कि इसी दिन शिव और पार्वती का विवाह हुआ था।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে মহাশিবরাত্রি কবে?', f'মহাশিবরাত্রি শনিবার, 6 মার্চ {YEAR}। মূল পুজো 6 মার্চ রাতে, আর উপবাস সাধারণত ভাঙা হয় 7 মার্চ সকালে। সঠিক সময় শহর অনুযায়ী বদলায়, তাই স্থানীয় পঞ্জিকা দেখে নিন।'),
               ('মহাশিবরাত্রির তারিখ কীভাবে ঠিক হয়?', 'ফাল্গুন মাসের (কিছু পঞ্জিকায় মাঘ) কৃষ্ণপক্ষের চতুর্দশীতে এটি পড়ে। চান্দ্র পঞ্জিকা মেনে চলে বলে তারিখ প্রতি বছর বদলায়।'),
               ('মহাশিবরাত্রি কীভাবে পালন করা হয়?', 'এই রাত ভগবান শিবের। ভক্তরা উপোস করেন, সারা রাত জাগেন, ওঁ নমঃ শিবায় জপ করেন আর শিবলিঙ্গে জল, দুধ ও বেলপাতা দেন। অনেকে বিশ্বাস করেন এই দিনেই শিব-পার্বতীর বিয়ে হয়েছিল।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['eid-ul-fitr'] = dict(
    slug='eid-ul-fitr-wishes', motif='moon', iso=f'{YEAR}-03-10',
    palettes=[['#064e3b', '#047857', '#ffffff', '#fde68a'], ['#1e3a8a', '#1d4ed8', '#ffffff', '#fcd34d'], ['#3b0764', '#6b21a8', '#ffffff', '#f5d0fe']],
    name=('Eid ul-Fitr', 'ईद-उल-फ़ित्र', 'ঈদুল ফিতর'),
    card=('Eid Mubarak', 'ईद मुबारक', 'ঈদ মোবারক'),
    h1=('Eid ul-Fitr Wishes: Eid Mubarak', 'ईद मुबारक: ईद-उल-फ़ित्र की शुभकामनाएं', 'ঈদ মোবারক: ঈদুল ফিতরের শুভেচ্ছা'),
    date=(f'Wednesday, 10 March {YEAR} (expected; depends on the moon sighting, and some calendars say Tuesday, 9 March)',
          f'बुधवार, 10 मार्च {YEAR} (संभावित; चांद दिखने पर निर्भर, कुछ कैलेंडर मंगलवार, 9 मार्च बताते हैं)',
          f'বুধবার, 10 মার্চ {YEAR} (সম্ভাব্য; চাঁদ দেখার ওপর নির্ভর করে, কিছু ক্যালেন্ডারে মঙ্গলবার, 9 মার্চ)'),
    sections={
        'en': [('Short Eid Mubarak wishes', [
            'Eid Mubarak! May Allah accept your fasts and prayers and fill your home with peace and joy.',
            'After a month of patience and prayer, may Eid bring you sweetness, family and full hearts. Eid Mubarak!',
            'Wishing you sheer khurma, warm hugs and happy faces all around. Eid Mubarak!',
            'May this Eid bring blessings to your home and ease to every difficulty. Eid ul-Fitr Mubarak.']),
            ('For family', [
            'Ammi, Abbu: your duas carry us through every year. Eid Mubarak, and thank you for everything.',
            'To my family: may our dastarkhwan always be this full and our hearts this close. Eid Mubarak!',
            "To my little ones: here's your Eidi, and a promise to save part of it for your big dreams. Eid Mubarak!"]),
            ('For friends', [
            "Eid Mubarak, my friend! Keep a big bowl of sevaiyan aside for me, I'll be there by evening.",
            "To the friend who always wishes me first: this year I'm first. Eid Mubarak!",
            'May this Eid bring you good news, new beginnings and many reasons to smile. Eid Mubarak, yaar.']),
            ('For colleagues', [
            'Eid Mubarak to you and your family. May the coming year bring health, success and peace.',
            'To our colleagues who fasted through Ramadan: wishing you a joyful Eid with the people you love.']),
            ('For customers', [
            'Warm Eid Mubarak wishes from all of us. Thank you for your trust; may your home be full of happiness.',
            'On Eid ul-Fitr, we wish you and your family peace, prosperity and togetherness. Eid Mubarak.']),
            ('Eid WhatsApp status', [
            'Eid Mubarak! Peace in the heart, sweetness on the table.',
            'Chaand Raat done, sevaiyan ready. Eid Mubarak to all!',
            'Grateful for every blessing. Eid Mubarak.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'ईद मुबारक! अल्लाह आपके रोज़े और इबादत क़ुबूल करे और घर में अमन और ख़ुशियां भर दे।',
            'महीने भर के सब्र और इबादत के बाद ये ईद आपके लिए मिठास, अपनों का साथ और ढेर सारी ख़ुशियां लाए। ईद मुबारक!',
            'शीर ख़ुरमा की ख़ुशबू, गले मिलने का सुकून और हंसते चेहरे, आपको ईद की बहुत-बहुत मुबारकबाद।',
            'ये ईद आपके घर बरकतें लाए और हर मुश्किल आसान हो। ईद-उल-फ़ित्र मुबारक।']),
            ('घरवालों के लिए', [
            'अम्मी-अब्बू, आपकी दुआएं ही हमें हर साल संभालती हैं। ईद मुबारक, और हर चीज़ के लिए शुक्रिया।',
            'मेरे घरवालों को: हमारा दस्तरख़्वान यूं ही भरा रहे और दिल यूं ही क़रीब। ईद मुबारक!',
            'मेरे नन्हे-मुन्नों, ये रही तुम्हारी ईदी, और साथ में वादा कि इसका कुछ हिस्सा तुम्हारे बड़े सपनों के लिए बचाएंगे। ईद मुबारक!']),
            ('दोस्तों के लिए', [
            'ईद मुबारक, दोस्त! सेवइयों का एक बड़ा कटोरा मेरे नाम का रख देना, शाम को मिलते हैं।',
            'हर साल सबसे पहले मुबारकबाद देने वाले दोस्त को, इस बार बाज़ी मेरी। ईद मुबारक!',
            'ये ईद तेरे लिए अच्छी ख़बरें, नई शुरुआत और मुस्कुराने की ढेरों वजहें लाए। ईद मुबारक, यार।']),
            ('साथियों के लिए', [
            'आपको और आपके परिवार को ईद मुबारक। आने वाला साल सेहत, कामयाबी और सुकून से भरा हो।',
            'रमज़ान भर रोज़े रखने वाले हमारे साथियों को ईद की दिली मुबारकबाद। अपनों के साथ ख़ूब जश्न मनाइए।']),
            ('ग्राहकों के लिए', [
            'हम सबकी ओर से आपको ईद मुबारक। हम पर भरोसे के लिए शुक्रिया, आपका घर ख़ुशियों से भरा रहे।',
            'ईद-उल-फ़ित्र के मौक़े पर आपको और आपके परिवार को अमन, तरक़्क़ी और साथ की दुआएं। ईद मुबारक।']),
            ('व्हाट्सऐप स्टेटस', [
            'ईद मुबारक! दिल में सुकून, दस्तरख़्वान पर मिठास।',
            'चांद रात गुज़री, सेवइयां तैयार। सबको ईद मुबारक!',
            'हर नेमत का शुक्र। ईद मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'ঈদ মোবারক! আল্লাহ আপনার রোজা আর ইবাদত কবুল করুন, ঘর ভরে উঠুক শান্তি আর আনন্দে।',
            'এক মাসের সংযম আর ইবাদতের পর এই ঈদ নিয়ে আসুক মিষ্টি মুহূর্ত, আপনজনের সঙ্গ আর ভরা মন। ঈদ মোবারক!',
            'সেমাইয়ের সুবাস, কোলাকুলির উষ্ণতা আর চারপাশে হাসিমুখ, আপনাকে ঈদের অনেক শুভেচ্ছা।',
            'এই ঈদ আপনার ঘরে বরকত আনুক, সব কঠিন পথ সহজ হোক। ঈদুল ফিতরের শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'আম্মু, আব্বু: তোমাদের দোয়াই প্রতিটা বছর আমাদের আগলে রাখে। ঈদ মোবারক, সব কিছুর জন্য ধন্যবাদ।',
            'আমার পরিবারকে: আমাদের দস্তরখান যেন সবসময় এমনই ভরা থাকে, মনগুলো এমনই কাছে। ঈদ মোবারক!',
            'ছোট্ট সোনামণিরা, এই নাও তোমাদের ঈদি, আর কথা দিলাম, এর একটা অংশ জমবে তোমাদের বড় স্বপ্নের জন্য। ঈদ মোবারক!']),
            ('বন্ধুদের জন্য', [
            'ঈদ মোবারক, বন্ধু! আমার জন্য এক বাটি সেমাই তুলে রাখিস, বিকেলে আসছি।',
            'প্রতি বছর সবার আগে শুভেচ্ছা জানানো বন্ধুকে, এবার আমিই আগে! ঈদ মোবারক।',
            'এই ঈদ তোর জীবনে আনুক ভালো খবর, নতুন শুরু আর হাসার অনেক কারণ। ঈদ মোবারক।']),
            ('সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে ঈদ মোবারক। আগামী বছর ভরে উঠুক সুস্বাস্থ্য, সাফল্য আর শান্তিতে।',
            'পুরো রমজান রোজা রাখা আমাদের সহকর্মীদের ঈদের আন্তরিক শুভেচ্ছা। প্রিয়জনদের সঙ্গে আনন্দে কাটুক দিনটা।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সবার পক্ষ থেকে আপনাকে ঈদ মোবারক। ভরসা রাখার জন্য ধন্যবাদ, আপনার ঘর আনন্দে ভরে থাকুক।',
            'ঈদুল ফিতরে আপনার ও আপনার পরিবারের জন্য শান্তি, সমৃদ্ধি আর একসঙ্গে থাকার কামনা। ঈদ মোবারক।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ঈদ মোবারক! মনে শান্তি, দস্তরখানে মিষ্টি।',
            'চাঁদরাত পেরোল, সেমাই তৈরি। সবাইকে ঈদ মোবারক!',
            'প্রতিটা নিয়ামতের জন্য শুকরিয়া। ঈদ মোবারক।'])],
    },
    money={
        'en': f'''<h2>Turn Eidi into a head start</h2>
                    <p>Children love counting their Eidi. Help part of it grow: ₹1,000 a month in a SIP for 10 years grows to about <b>{inr(EIDI10)}</b> at an assumed 12% a year (returns are not guaranteed). Some practical ideas:</p>
                    <ul>
                        <li>Put a share of the Eidi into a <a href="rd-calculator">recurring deposit</a> or a SIP for the child, and show them the balance growing. Try amounts in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>If you give Zakat or other charity, set aside a fixed amount every month through the year so giving in Ramadan does not strain the budget.</li>
                        <li>Keep a small festival fund for next year's clothes, gifts and Eidi, so you never need to borrow for celebrations.</li>
                    </ul>''',
        'hi': f'''<h2>ईदी से बच्चों की बढ़िया शुरुआत</h2>
                    <p>बच्चों को अपनी ईदी गिनना बहुत पसंद है। उसका कुछ हिस्सा बढ़ने भी दें: 10 साल तक हर महीने ₹1,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(EIDI10)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। कुछ काम के सुझाव:</p>
                    <ul>
                        <li>ईदी का एक हिस्सा बच्चे के लिए <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> या SIP में डालें और उन्हें बढ़ता बैलेंस दिखाएं। रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                        <li>अगर आप ज़कात या कोई और ख़ैरात देते हैं, तो पूरे साल हर महीने एक तय रकम अलग रखें, ताकि रमज़ान में बजट पर बोझ न पड़े।</li>
                        <li>अगले साल के कपड़ों, तोहफ़ों और ईदी के लिए एक छोटा त्योहार फ़ंड रखें, ताकि जश्न के लिए कभी उधार न लेना पड़े।</li>
                    </ul>''',
        'bn': f'''<h2>ঈদির টাকায় ভবিষ্যতের শুরু</h2>
                    <p>ছোটরা ঈদি গুনতে খুব ভালোবাসে। তার একটা অংশ বাড়তেও দিন: 10 বছর ধরে মাসে ₹1,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(EIDI10)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। কয়েকটা কাজের পরামর্শ:</p>
                    <ul>
                        <li>ঈদির একটা অংশ শিশুর জন্য <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> বা SIP-এ রাখুন, আর ওকে ব্যালান্স বাড়তে দেখান। অঙ্ক দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>যাকাত বা অন্য দান করলে সারা বছর প্রতি মাসে একটা নির্দিষ্ট অঙ্ক আলাদা রাখুন, যাতে রমজানে বাজেটে চাপ না পড়ে।</li>
                        <li>পরের বছরের জামাকাপড়, উপহার আর ঈদির জন্য ছোট একটা উৎসব-তহবিল রাখুন, যাতে উৎসবের জন্য কখনো ধার করতে না হয়।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Eid ul-Fitr in {YEAR}?', f'Eid ul-Fitr in India is expected on Wednesday, 10 March {YEAR}, but the exact day depends on the sighting of the new moon. Some calendars give Tuesday, 9 March. The date is confirmed on Chaand Raat, the evening before.'),
               ('What does Eid ul-Fitr mark?', 'Eid ul-Fitr marks the end of Ramadan, the month of fasting, and falls on the first day of the month of Shawwal in the Islamic calendar.'),
               ('How is Eid ul-Fitr celebrated?', 'The day starts with special Eid prayers. Families give to those in need, wear new clothes, visit relatives and friends, share sevaiyan and sheer khurma, and elders give Eidi to children.'),
               ('Can I make an Eid Mubarak card with my name?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and is made in your browser.')],
        'hi': [(f'{YEAR} में ईद-उल-फ़ित्र कब है?', f'भारत में ईद-उल-फ़ित्र बुधवार, 10 मार्च {YEAR} को होने की उम्मीद है, पर सही दिन चांद दिखने पर तय होगा। कुछ कैलेंडर मंगलवार, 9 मार्च बताते हैं। तारीख़ एक शाम पहले, चांद रात को पक्की होती है।'),
               ('ईद-उल-फ़ित्र किस मौक़े पर मनाई जाती है?', 'ईद-उल-फ़ित्र रोज़ों के महीने रमज़ान के ख़त्म होने पर मनाई जाती है। यह इस्लामी कैलेंडर के शव्वाल महीने की पहली तारीख़ को होती है।'),
               ('ईद-उल-फ़ित्र कैसे मनाते हैं?', 'दिन की शुरुआत ईद की नमाज़ से होती है। लोग ज़रूरतमंदों की मदद करते हैं, नए कपड़े पहनते हैं, रिश्तेदारों और दोस्तों से मिलते हैं, सेवइयां और शीर ख़ुरमा बांटते हैं, और बड़े बच्चों को ईदी देते हैं।'),
               ('क्या अपने नाम वाला ईद कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে ঈদুল ফিতর কবে?', f'ভারতে ঈদুল ফিতর বুধবার, 10 মার্চ {YEAR} হওয়ার কথা, তবে আসল দিন ঠিক হবে চাঁদ দেখার পর। কিছু ক্যালেন্ডারে মঙ্গলবার, 9 মার্চ। তারিখ পাকা হয় আগের সন্ধ্যায়, চাঁদরাতে।'),
               ('ঈদুল ফিতর কীসের উৎসব?', 'রোজার মাস রমজান শেষ হলে ঈদুল ফিতর পালিত হয়। ইসলামি ক্যালেন্ডারের শাওয়াল মাসের প্রথম দিনে এই ঈদ।'),
               ('ঈদুল ফিতর কীভাবে পালন করা হয়?', 'দিন শুরু হয় ঈদের নামাজ দিয়ে। মানুষ অভাবী মানুষদের পাশে দাঁড়ান, নতুন জামা পরেন, আত্মীয়-বন্ধুদের বাড়ি যান, সেমাই ভাগ করে খান, আর বড়রা ছোটদের ঈদি বা সালামি দেন।'),
               ('নিজের নাম দিয়ে ঈদ কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['chaitra-navratri'] = dict(
    slug='chaitra-navratri-wishes', motif='lotus', iso=f'{YEAR}-04-07',
    palettes=[['#9f1239', '#e11d48', '#ffffff', '#fde047'], ['#7c2d12', '#ea580c', '#ffffff', '#fef08a'], ['#701a75', '#a21caf', '#ffffff', '#fbcfe8']],
    name=('Chaitra Navratri', 'चैत्र नवरात्रि', 'চৈত্র নবরাত্রি'),
    card=('Happy Chaitra Navratri', 'चैत्र नवरात्रि की शुभकामनाएं', 'শুভ চৈত্র নবরাত্রি'),
    h1=('Chaitra Navratri, Gudi Padwa and Ugadi Wishes', 'चैत्र नवरात्रि, गुड़ी पड़वा और उगादी की शुभकामनाएं', 'চৈত্র নবরাত্রি, গুড়ি পাড়ওয়া ও উগাদির শুভেচ্ছা'),
    date=(f'Wednesday, 7 April to Thursday, 15 April {YEAR} (Ram Navami); Gudi Padwa and Ugadi on Wednesday, 7 April',
          f'बुधवार, 7 अप्रैल से गुरुवार, 15 अप्रैल {YEAR} (राम नवमी) तक; गुड़ी पड़वा और उगादी बुधवार, 7 अप्रैल को',
          f'বুধবার, 7 এপ্রিল থেকে বৃহস্পতিবার, 15 এপ্রিল {YEAR} (রামনবমী); গুড়ি পাড়ওয়া ও উগাদি বুধবার, 7 এপ্রিল'),
    sections={
        'en': [('Short Navratri, Gudi Padwa and Ugadi wishes', [
            'Happy Chaitra Navratri! May Maa Durga bless your home with strength, health and happiness for all nine days and beyond.',
            'A new season, a new year and nine nights of devotion. Wishing you a blessed Chaitra Navratri.',
            'Happy Gudi Padwa! May the gudi you raise today bring a year of success and sweet beginnings.',
            'Happy Ugadi! Like the pachadi, may the new year bring a little of everything, with sweetness winning in the end.']),
            ('For family', [
            'Maa, may the goddess you pray to for nine days give you back all the care you give us. Happy Navratri.',
            'To my family: new year, new hopes, same love. Happy Gudi Padwa and a blessed Navratri!',
            'Wishing my parents good health and peace as the new year begins. Happy Ugadi and Chaitra Navratri.']),
            ('For friends', [
            "Nine days of fasting? I'll handle the sabudana khichdi. Happy Chaitra Navratri, friend!",
            "New year, fresh start: may every plan you've been putting off finally take off. Happy Gudi Padwa!",
            'May the new year give you back all the warmth you bring to our friendship. Happy Ugadi!']),
            ('For colleagues', [
            'Wishing you and your family a blessed Chaitra Navratri and a successful new year ahead.',
            "Happy Gudi Padwa and Ugadi to the team. Here's to fresh goals and shared wins this year."]),
            ('For customers', [
            'Warm wishes for Chaitra Navratri, Gudi Padwa and Ugadi. Thank you for starting another year with us.',
            'May the new year bring prosperity to your home and business. Happy Navratri from all of us.']),
            ('Navratri, Gudi Padwa and Ugadi WhatsApp status', [
            'Jai Mata Di! Nine nights, endless blessings.',
            'New year, new gudi, new hopes. Happy Gudi Padwa!',
            'A little sweet, a little bitter, all of it life. Happy Ugadi!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'चैत्र नवरात्रि की हार्दिक शुभकामनाएं! मां दुर्गा नौ दिनों तक और उसके बाद भी आपके घर को शक्ति, सेहत और ख़ुशियों से भरें।',
            'नया मौसम, नया साल और भक्ति की नौ रातें। आपको चैत्र नवरात्रि और हिंदू नववर्ष की शुभकामनाएं।',
            'गुड़ी पड़वा की शुभकामनाएं! आज जो गुड़ी आप फहराएं, वह पूरे साल कामयाबी और मीठी शुरुआतें लाए।',
            'उगादी की शुभकामनाएं! उगादी पचड़ी की तरह नया साल ज़िंदगी के हर स्वाद लाए, पर आख़िर में मिठास जीते।']),
            ('परिवार के लिए', [
            'मां, नौ दिन जिस देवी की आप पूजा करती हैं, वह आपको उतना ही प्यार लौटाए जितना आप हमें देती हैं। नवरात्रि की शुभकामनाएं।',
            'मेरे परिवार को: नया साल, नई उम्मीदें, वही प्यार। गुड़ी पड़वा और नवरात्रि की शुभकामनाएं!',
            'नए साल की शुरुआत पर मम्मी-पापा के लिए अच्छी सेहत और सुकून की कामना। उगादी और चैत्र नवरात्रि की शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'नौ दिन के व्रत? साबूदाना खिचड़ी की ज़िम्मेदारी मेरी। चैत्र नवरात्रि की शुभकामनाएं, दोस्त!',
            'नया साल, नई शुरुआत: जो काम कब से टल रहे हैं, इस बार वो ज़रूर शुरू हों। गुड़ी पड़वा की शुभकामनाएं!',
            'नया साल तुम्हें वही गर्मजोशी और अपनापन लौटाए जो तुम्हारी दोस्ती में है। उगादी की शुभकामनाएं!']),
            ('साथियों के लिए', [
            'आपको और आपके परिवार को चैत्र नवरात्रि और नए साल की ढेरों शुभकामनाएं। साल कामयाबी से भरा हो।',
            'पूरी टीम को गुड़ी पड़वा और उगादी की शुभकामनाएं। इस साल नए लक्ष्य और साझा जीत के नाम।']),
            ('ग्राहकों के लिए', [
            'चैत्र नवरात्रि, गुड़ी पड़वा और उगादी की हार्दिक शुभकामनाएं। एक और साल हमारे साथ शुरू करने के लिए धन्यवाद।',
            'नया साल आपके घर और कारोबार में समृद्धि लाए। हम सबकी ओर से नवरात्रि की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'जय माता दी! नौ रातें, अनगिनत आशीर्वाद।',
            'नया साल, नई गुड़ी, नई उम्मीदें। गुड़ी पड़वा की शुभकामनाएं!',
            'थोड़ा मीठा, थोड़ा कड़वा, यही तो ज़िंदगी है। उगादी की शुभकामनाएं!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ চৈত্র নবরাত্রি! মা দুর্গা নয় দিন জুড়ে, আর তার পরেও, আপনার ঘর ভরিয়ে দিন শক্তি, সুস্বাস্থ্য আর আনন্দে।',
            'নতুন ঋতু, নতুন বছর আর ভক্তির নয়টি রাত। চৈত্র নবরাত্রির আন্তরিক শুভেচ্ছা।',
            'গুড়ি পাড়ওয়ার শুভেচ্ছা! আজ যে গুড়ি তোলা হল, তা সারা বছর আনুক সাফল্য আর মিষ্টি শুরু।',
            'উগাদির শুভেচ্ছা! উগাদি পচড়ির মতো নতুন বছরে থাকুক জীবনের সব স্বাদ, শেষে জিতুক মিষ্টিটাই।']),
            ('পরিবারের জন্য', [
            'মা, নয় দিন যে দেবীর আরাধনা করো, তিনি যেন তোমায় ঠিক ততটা যত্ন ফিরিয়ে দেন, যতটা তুমি আমাদের দাও। শুভ নবরাত্রি।',
            'আমার পরিবারকে: নতুন বছর, নতুন আশা, ভালোবাসা সেই একই। শুভ নবরাত্রি!',
            'নতুন বছরের শুরুতে মা-বাবার সুস্বাস্থ্য আর শান্তি কামনা করি। চৈত্র নবরাত্রি ও উগাদির শুভেচ্ছা।']),
            ('বন্ধুদের জন্য', [
            'নয় দিনের উপোস? সাবুদানার খিচুড়ির দায়িত্ব আমার। শুভ চৈত্র নবরাত্রি, বন্ধু!',
            'নতুন বছর, নতুন শুরু: অনেকদিন ধরে ফেলে রাখা কাজগুলো এবার সত্যিই শুরু হোক। গুড়ি পাড়ওয়ার শুভেচ্ছা!',
            'তোর বন্ধুত্বে যে উষ্ণতা আর আন্তরিকতা আছে, নতুন বছর তোকে ঠিক সেটাই ফিরিয়ে দিক। উগাদির শুভেচ্ছা!']),
            ('সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে চৈত্র নবরাত্রি আর নতুন বছরের শুভেচ্ছা। বছরটা সাফল্যে ভরে উঠুক।',
            'পুরো টিমকে গুড়ি পাড়ওয়া ও উগাদির শুভেচ্ছা। এ বছর নতুন লক্ষ্য, একসঙ্গে জয়।']),
            ('গ্রাহকদের জন্য', [
            'চৈত্র নবরাত্রি, গুড়ি পাড়ওয়া আর উগাদির আন্তরিক শুভেচ্ছা। আরও একটা বছর আমাদের সঙ্গে শুরু করার জন্য ধন্যবাদ।',
            'নতুন বছর আপনার ঘর আর ব্যবসায় সমৃদ্ধি আনুক। আমাদের সবার পক্ষ থেকে শুভ নবরাত্রি।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'জয় মাতা দি! নয় রাত, অফুরন্ত আশীর্বাদ।',
            'নতুন বছর, নতুন আশা। শুভ গুড়ি পাড়ওয়া!',
            'একটু মিষ্টি, একটু তেতো, এই নিয়েই জীবন। উগাদির শুভেচ্ছা!'])],
    },
    money={
        'en': f'''<h2>New year, new money plan</h2>
                    <p>The Hindu new year begins just as a new financial year starts in April, so it is a good week to set money goals. ₹5,000 a month in a SIP for 10 years grows to about <b>{inr(NY10)}</b> at an assumed 12% a year (returns are not guaranteed). Three things to do this Navratri:</p>
                    <ul>
                        <li>Write down one or two goals for the year, such as a child's education or a home down payment, and find the monthly amount in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>Plan to raise your SIP when your salary goes up. The <a href="step-up-sip-calculator">step-up SIP calculator</a> shows the effect.</li>
                        <li>Estimate this year's tax early with the <a href="income-tax-calculator">income tax calculator</a>, so there are no surprises later.</li>
                    </ul>''',
        'hi': f'''<h2>नया साल, पैसों की नई योजना</h2>
                    <p>हिंदू नववर्ष ठीक तब आता है जब अप्रैल में नया वित्त वर्ष शुरू होता है, इसलिए पैसों के लक्ष्य तय करने का यह अच्छा समय है। 10 साल तक हर महीने ₹5,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(NY10)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। इस नवरात्रि ये तीन काम करें:</p>
                    <ul>
                        <li>साल के एक-दो लक्ष्य लिखें, जैसे बच्चे की पढ़ाई या घर का डाउन पेमेंट, और <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> से हर महीने की रकम जानें।</li>
                        <li>वेतन बढ़ने पर SIP बढ़ाने की योजना बनाएं। <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> इसका असर दिखाता है।</li>
                        <li>इस साल का टैक्स पहले ही <a href="/hi/income-tax-calculator">इनकम टैक्स कैलकुलेटर</a> से आंक लें, ताकि बाद में कोई झटका न लगे।</li>
                    </ul>''',
        'bn': f'''<h2>নতুন বছর, টাকার নতুন পরিকল্পনা</h2>
                    <p>হিন্দু নববর্ষ আসে ঠিক যখন এপ্রিলে নতুন অর্থবর্ষ শুরু হয়, তাই টাকার লক্ষ্য ঠিক করার এটাই ভালো সময়। 10 বছর ধরে মাসে ₹5,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(NY10)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। এই নবরাত্রিতে তিনটে কাজ:</p>
                    <ul>
                        <li>বছরের এক-দুটো লক্ষ্য লিখে ফেলুন, যেমন সন্তানের পড়াশোনা বা বাড়ির ডাউন পেমেন্ট, আর <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a> মাসিক অঙ্ক দেখুন।</li>
                        <li>মাইনে বাড়লে SIP বাড়ানোর পরিকল্পনা করুন। <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটর</a> তার প্রভাব দেখায়।</li>
                        <li>এ বছরের ট্যাক্স আগেভাগেই <a href="/bn/income-tax-calculator">আয়কর ক্যালকুলেটরে</a> হিসেব করে নিন, যাতে পরে চমক না আসে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Chaitra Navratri in {YEAR}?', f'Chaitra Navratri runs from Wednesday, 7 April to Thursday, 15 April {YEAR}, ending on Ram Navami. Gudi Padwa and Ugadi also fall on Wednesday, 7 April.'),
               ('What is Chaitra Navratri?', 'It is a nine-night festival in spring dedicated to the nine forms of Goddess Durga. It begins with Ghatasthapana on the first day of the bright half of Chaitra, the first month of the Hindu lunar year.'),
               ('What are Gudi Padwa and Ugadi?', 'Both mark the Hindu lunar new year on the same day. In Maharashtra and Goa it is Gudi Padwa, when families raise a gudi: a bright cloth tied to a bamboo pole with neem and mango leaves and an upturned pot. In Karnataka, Andhra Pradesh and Telangana it is Ugadi, when people eat Ugadi pachadi, which mixes sweet, sour, bitter and other tastes, just like life.'),
               ('Can I make a Navratri or Gudi Padwa card with my name?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and is made in your browser.')],
        'hi': [(f'{YEAR} में चैत्र नवरात्रि कब है?', f'चैत्र नवरात्रि बुधवार, 7 अप्रैल से गुरुवार, 15 अप्रैल {YEAR} तक है और राम नवमी पर पूरी होती है। गुड़ी पड़वा और उगादी भी बुधवार, 7 अप्रैल को हैं।'),
               ('चैत्र नवरात्रि क्या है?', 'यह वसंत में आने वाला नौ रातों का पर्व है, जो मां दुर्गा के नौ रूपों को समर्पित है। हिंदू चंद्र वर्ष के पहले महीने चैत्र के शुक्ल पक्ष के पहले दिन घटस्थापना से इसकी शुरुआत होती है।'),
               ('गुड़ी पड़वा और उगादी क्या हैं?', 'दोनों एक ही दिन हिंदू चंद्र नववर्ष की शुरुआत हैं। महाराष्ट्र और गोवा में यह गुड़ी पड़वा है, जब घरों पर गुड़ी फहराई जाती है: बांस पर रंगीन कपड़ा, नीम और आम की पत्तियां और ऊपर उलटा कलश। कर्नाटक, आंध्र प्रदेश और तेलंगाना में यह उगादी है, जब उगादी पचड़ी खाई जाती है, जिसमें मीठा, खट्टा, कड़वा जैसे कई स्वाद होते हैं, बिल्कुल ज़िंदगी की तरह।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে চৈত্র নবরাত্রি কবে?', f'চৈত্র নবরাত্রি বুধবার, 7 এপ্রিল থেকে বৃহস্পতিবার, 15 এপ্রিল {YEAR}, শেষ হয় রামনবমীতে। গুড়ি পাড়ওয়া আর উগাদিও বুধবার, 7 এপ্রিল।'),
               ('চৈত্র নবরাত্রি কী?', 'বসন্তকালের নয় রাতের এই উৎসব দেবী দুর্গার নয়টি রূপের আরাধনা। হিন্দু চান্দ্র বছরের প্রথম মাস চৈত্রের শুক্লপক্ষের প্রথম দিনে ঘটস্থাপন দিয়ে শুরু হয়।'),
               ('গুড়ি পাড়ওয়া আর উগাদি কী?', 'দুটোই একই দিনে হিন্দু চান্দ্র নববর্ষের শুরু। মহারাষ্ট্র ও গোয়ায় এটি গুড়ি পাড়ওয়া, যখন বাড়িতে গুড়ি তোলা হয়: বাঁশের মাথায় রঙিন কাপড়, নিম ও আমপাতা আর উল্টো করে রাখা ঘট। কর্ণাটক, অন্ধ্রপ্রদেশ ও তেলেঙ্গানায় এটি উগাদি, যখন খাওয়া হয় উগাদি পচড়ি, যাতে মিষ্টি, টক, তেতোর মতো নানা স্বাদ মেশানো থাকে, ঠিক জীবনের মতো।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['baisakhi'] = dict(
    slug='baisakhi-wishes', motif='sun', iso=f'{YEAR}-04-14',
    palettes=[['#854d0e', '#b45309', '#ffffff', '#fde68a'], ['#14532d', '#15803d', '#ffffff', '#facc15'], ['#9a3412', '#c2410c', '#ffffff', '#fde047']],
    name=('Baisakhi', 'बैसाखी', 'বৈশাখী'),
    card=('Happy Baisakhi', 'बैसाखी की लख-लख बधाइयां', 'শুভ বৈশাখী'),
    h1=('Baisakhi Wishes', 'बैसाखी की शुभकामनाएं', 'বৈশাখীর শুভেচ্ছা'),
    date=(f'Wednesday, 14 April {YEAR} (Vaisakhi; Mesha Sankranti)', f'बुधवार, 14 अप्रैल {YEAR} (वैसाखी; मेष संक्रांति)', f'বুধবার, 14 এপ্রিল {YEAR} (বৈশাখী; মেষ সংক্রান্তি)'),
    sections={
        'en': [('Short Baisakhi wishes', [
            'Happy Baisakhi! May your fields, your work and your home be full of the harvest you have worked for.',
            'Golden wheat, beating dhol and bhangra till late. Wishing you a joyful Baisakhi!',
            'Lakh lakh vadhaiyan on Vaisakhi! May Waheguru bless you with health, courage and chardi kala.',
            'May this Baisakhi bring a fresh start, full granaries and plenty of reasons to dance.']),
            ('For family', [
            'Bebe, Bapuji: your hard work is the harvest we grew up on. Happy Baisakhi, with all my love.',
            'To my family: may our home always have enough to share and even more to celebrate. Happy Vaisakhi!',
            'Wishing my parents a Baisakhi as warm as the April sun and as rich as the wheat fields.']),
            ('For friends', [
            "Dhol's ready, kurta's ironed, now we just need you on the dance floor. Happy Baisakhi, yaar!",
            'May your year be as full as a langar plate and as loud as our bhangra. Happy Vaisakhi!',
            'To the friend who never misses a mela: may the year ahead bring you plenty of happy ones. Happy Baisakhi!']),
            ('For colleagues', [
            'Happy Baisakhi to you and your family. May the work we planted this year bring a rich harvest.',
            "Warm Vaisakhi wishes to the team. Here's to hard work that pays off."]),
            ('For customers', [
            'Happy Baisakhi from all of us. May your home and business enjoy a bumper harvest this year.',
            'On Vaisakhi, thank you for your trust. Wishing you and your family prosperity and chardi kala.']),
            ('Baisakhi WhatsApp status', [
            'Fasal pak gayi, dhol baj gaya. Happy Baisakhi!',
            'Hard work sown, happiness harvested. Happy Vaisakhi.',
            'Chardi kala, always. Vaisakhi diyan lakh lakh vadhaiyan!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'बैसाखी की लख-लख बधाइयां! आपकी मेहनत की फ़सल से खेत, काम और घर सब भरे रहें।',
            'सुनहरी गेहूं, ढोल की थाप और देर रात तक भांगड़ा। आपको बैसाखी की ढेर सारी शुभकामनाएं!',
            'वैसाखी पर वाहेगुरु आपको सेहत, हिम्मत और चढ़दी कला बख़्शें। बैसाखी की बधाई।',
            'ये बैसाखी नई शुरुआत, भरे भंडार और नाचने की ढेरों वजहें लेकर आए।']),
            ('परिवार के लिए', [
            'बेबे, बापूजी, आपकी मेहनत ही वो फ़सल है जिस पर हम पले-बढ़े। बैसाखी की बहुत-बहुत बधाई।',
            'मेरे परिवार को: हमारे घर में बांटने को हमेशा बहुत कुछ हो और जश्न मनाने को उससे भी ज़्यादा। हैप्पी बैसाखी!',
            'मम्मी-पापा को ऐसी बैसाखी की शुभकामनाएं जो अप्रैल की धूप जितनी गरम और गेहूं के खेतों जितनी भरपूर हो।']),
            ('दोस्तों के लिए', [
            'ढोल तैयार, कुर्ता प्रेस, अब बस डांस फ़्लोर पर तेरी कमी है। बैसाखी मुबारक, यार!',
            'तेरा साल लंगर की थाली जितना भरा और हमारे भांगड़े जितना ज़ोरदार हो। बैसाखी की बधाइयां!',
            'कोई मेला न छोड़ने वाले दोस्त को: आने वाला साल तुझे ख़ुशियों के ढेरों मेले दिखाए। हैप्पी बैसाखी!']),
            ('साथियों के लिए', [
            'आपको और आपके परिवार को बैसाखी की शुभकामनाएं। इस साल जो मेहनत बोई है, उसकी भरपूर फ़सल मिले।',
            'पूरी टीम को वैसाखी की बधाई। ऐसी मेहनत के नाम जिसका फल ज़रूर मिलता है।']),
            ('ग्राहकों के लिए', [
            'हम सबकी ओर से बैसाखी की बधाई। इस साल आपके घर और कारोबार में बंपर फ़सल हो।',
            'वैसाखी पर आपके भरोसे के लिए शुक्रिया। आपको और आपके परिवार को समृद्धि और चढ़दी कला की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'फ़सल पक गई, ढोल बज गया। बैसाखी मुबारक!',
            'मेहनत बोई, ख़ुशियां काटीं। हैप्पी वैसाखी।',
            'चढ़दी कला, हमेशा। वैसाखी दियां लख-लख वधाइयां!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ বৈশাখী! আপনার পরিশ্রমের ফসলে খেত, কাজ আর ঘর সব ভরে উঠুক।',
            'সোনালি গম, ঢোলের তাল আর রাত পর্যন্ত ভাংড়া। বৈশাখীর অনেক শুভেচ্ছা!',
            'বৈশাখীতে ওয়াহেগুরু আপনাকে সুস্বাস্থ্য, সাহস আর চড়দি কলা দিন। লাখ লাখ বধাই।',
            'এই বৈশাখী আনুক নতুন শুরু, ভরা গোলা আর নাচার অনেক কারণ।']),
            ('পরিবারের জন্য', [
            'বেবে, বাপুজি: তোমাদের পরিশ্রমই সেই ফসল, যার ওপর আমরা বড় হয়েছি। শুভ বৈশাখী।',
            'আমার পরিবারকে: আমাদের ঘরে ভাগ করে নেওয়ার মতো সবসময় অনেক থাকুক, আর উদযাপনের মতো আরও বেশি। শুভ বৈশাখী!',
            'মা-বাবার জন্য এমন বৈশাখী কামনা করি, যা এপ্রিলের রোদের মতো উষ্ণ আর গমখেতের মতো ভরপুর।']),
            ('বন্ধুদের জন্য', [
            'ঢোল তৈরি, পাঞ্জাবি ইস্ত্রি করা, এখন শুধু তোকে নাচের ফ্লোরে চাই। শুভ বৈশাখী, বন্ধু!',
            'তোর বছরটা লঙ্গরের থালার মতো ভরা আর আমাদের ভাংড়ার মতো জমজমাট হোক। বৈশাখীর শুভেচ্ছা!',
            'কোনো মেলা না-ছাড়া বন্ধুকে: নতুন বছর তোকে আনন্দের অনেক মেলা দেখাক। শুভ বৈশাখী!']),
            ('সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে বৈশাখীর শুভেচ্ছা। এ বছর যে পরিশ্রম বোনা হয়েছে, তার ফসল ভরপুর হোক।',
            'পুরো টিমকে বৈশাখীর শুভেচ্ছা। এমন পরিশ্রমের জন্য, যার ফল মেলেই।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সবার পক্ষ থেকে শুভ বৈশাখী। এ বছর আপনার ঘর আর ব্যবসায় ফসল হোক ভরপুর।',
            'বৈশাখীতে আপনার ভরসার জন্য ধন্যবাদ। আপনার ও পরিবারের সমৃদ্ধি আর চড়দি কলা কামনা করি।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ফসল পেকেছে, ঢোল বেজেছে। শুভ বৈশাখী!',
            'পরিশ্রম বুনেছি, আনন্দ কেটেছি। শুভ বৈশাখী।',
            'চড়দি কলা, সবসময়। বৈশাখী দিয়াঁ লাখ লাখ বধাইয়াঁ!'])],
    },
    money={
        'en': f'''<h2>Harvest season for your money</h2>
                    <p>Baisakhi celebrates a harvest earned through months of patient work. Savings work the same way: ₹3,000 a month in a SIP for 25 years grows to about <b>{inr(HARVEST25)}</b> at an assumed 12% a year (returns are not guaranteed). Ideas for this season:</p>
                    <ul>
                        <li>When a harvest payment or bonus comes in, split it: some for spending, some invested at once. See what a one-time amount can grow to in the <a href="lumpsum-calculator-online">lumpsum calculator</a>.</li>
                        <li>If your income comes in seasons, keep a few months of expenses in a <a href="fixed-deposit-fd-calculator">fixed deposit</a> to cover the lean months.</li>
                        <li>Start a small monthly SIP that runs all year. Try amounts in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>आपके पैसों के लिए भी फ़सल का मौसम</h2>
                    <p>बैसाखी महीनों की धीरज भरी मेहनत से मिली फ़सल का जश्न है। बचत भी ऐसे ही बढ़ती है: 25 साल तक हर महीने ₹3,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(HARVEST25)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। इस मौसम के लिए कुछ सुझाव:</p>
                    <ul>
                        <li>फ़सल का पैसा या बोनस आए तो उसे बांटें: कुछ ख़र्च के लिए, कुछ उसी समय निवेश के लिए। एकमुश्त रकम कितनी बढ़ सकती है, यह <a href="/hi/lumpsum-calculator-online">लंपसम कैलकुलेटर</a> में देखें।</li>
                        <li>अगर आमदनी मौसम के हिसाब से आती है, तो कुछ महीनों का ख़र्च <a href="/hi/fixed-deposit-fd-calculator">फ़िक्स्ड डिपॉज़िट</a> में रखें, ताकि तंगी के महीने आराम से निकलें।</li>
                        <li>साल भर चलने वाली एक छोटी मासिक SIP शुरू करें। रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                    </ul>''',
        'bn': f'''<h2>আপনার টাকারও ফসলের মরসুম</h2>
                    <p>বৈশাখী মাসের পর মাস ধৈর্যের পরিশ্রমে পাওয়া ফসলের উৎসব। সঞ্চয়ও এভাবেই বাড়ে: 25 বছর ধরে মাসে ₹3,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(HARVEST25)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। এই মরসুমের কয়েকটা পরামর্শ:</p>
                    <ul>
                        <li>ফসলের টাকা বা বোনাস এলে ভাগ করুন: কিছু খরচের জন্য, কিছু তখনই বিনিয়োগে। এককালীন টাকা কত বাড়তে পারে, দেখুন <a href="/bn/lumpsum-calculator-online">লামসাম ক্যালকুলেটরে</a>।</li>
                        <li>আয় যদি মরসুম মেনে আসে, কয়েক মাসের খরচ <a href="/bn/fixed-deposit-fd-calculator">ফিক্সড ডিপোজিটে</a> রাখুন, যাতে টানাটানির মাসগুলো সহজে চলে।</li>
                        <li>সারা বছর চলবে এমন একটা ছোট মাসিক SIP শুরু করুন। অঙ্ক দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Baisakhi in {YEAR}?', f'Baisakhi (Vaisakhi) is on Wednesday, 14 April {YEAR}. It follows the solar calendar and usually falls on 13 or 14 April.'),
               ('Why is Baisakhi celebrated?', 'For farmers in Punjab and Haryana it is the harvest festival of the rabi crop, mainly wheat. For Sikhs it also marks the day in 1699 when Guru Gobind Singh founded the Khalsa at Anandpur Sahib. It is the start of the solar new year in many parts of India.'),
               ('How do people celebrate Baisakhi?', 'People visit gurdwaras, join nagar kirtan processions, share langar, and celebrate with bhangra, gidda and village fairs.'),
               ('Can I make a Baisakhi card with my name?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and is made in your browser.')],
        'hi': [(f'{YEAR} में बैसाखी कब है?', f'बैसाखी (वैसाखी) बुधवार, 14 अप्रैल {YEAR} को है। यह सौर कैलेंडर से तय होती है और आम तौर पर 13 या 14 अप्रैल को आती है।'),
               ('बैसाखी क्यों मनाई जाती है?', 'पंजाब और हरियाणा के किसानों के लिए यह रबी की फ़सल, ख़ासकर गेहूं, का त्योहार है। सिखों के लिए यह 1699 का वह दिन भी है जब गुरु गोबिंद सिंह जी ने आनंदपुर साहिब में ख़ालसा पंथ की स्थापना की। भारत के कई हिस्सों में यह सौर नववर्ष की शुरुआत भी है।'),
               ('बैसाखी कैसे मनाते हैं?', 'लोग गुरुद्वारे जाते हैं, नगर कीर्तन में शामिल होते हैं, लंगर बांटते हैं और भांगड़ा, गिद्धा और मेलों के साथ जश्न मनाते हैं।'),
               ('क्या अपने नाम वाला बैसाखी कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে বৈশাখী কবে?', f'বৈশাখী বুধবার, 14 এপ্রিল {YEAR}। এটি সৌর পঞ্জিকা মেনে চলে, সাধারণত 13 বা 14 এপ্রিল পড়ে।'),
               ('বৈশাখী কেন পালিত হয়?', 'পঞ্জাব ও হরিয়ানার কৃষকদের কাছে এটি রবি ফসল, মূলত গমের, উৎসব। শিখদের কাছে এটি 1699 সালের সেই দিন, যখন গুরু গোবিন্দ সিংহ আনন্দপুর সাহিবে খালসা প্রতিষ্ঠা করেন। ভারতের অনেক জায়গায় এই দিন সৌর নববর্ষের শুরু।'),
               ('বৈশাখী কীভাবে পালন করা হয়?', 'মানুষ গুরুদ্বারে যান, নগর কীর্তনে যোগ দেন, লঙ্গরে একসঙ্গে খান, আর ভাংড়া, গিদ্ধা ও মেলায় আনন্দ করেন।'),
               ('নিজের নাম দিয়ে বৈশাখীর কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['ambedkar-jayanti'] = dict(
    slug='ambedkar-jayanti-wishes', motif='book', iso=f'{YEAR}-04-14',
    palettes=[['#1e3a8a', '#1d4ed8', '#ffffff', '#bfdbfe'], ['#0c4a6e', '#0369a1', '#ffffff', '#fde68a'], ['#312e81', '#4338ca', '#ffffff', '#c7d2fe']],
    name=('Ambedkar Jayanti', 'अंबेडकर जयंती', 'আম্বেদকর জয়ন্তী'),
    card=('Happy Ambedkar Jayanti', 'अंबेडकर जयंती पर शत-शत नमन', 'আম্বেদকর জয়ন্তীতে শ্রদ্ধা'),
    h1=('Ambedkar Jayanti Wishes and Messages', 'अंबेडकर जयंती की शुभकामनाएं और संदेश', 'আম্বেদকর জয়ন্তীর শুভেচ্ছা ও বার্তা'),
    date=(f"Wednesday, 14 April {YEAR}: Dr B.R. Ambedkar's 136th birth anniversary", f'बुधवार, 14 अप्रैल {YEAR}: डॉ. भीमराव अंबेडकर की 136वीं जयंती', f'বুধবার, 14 এপ্রিল {YEAR}: ডঃ ভীমরাও আম্বেদকরের 136তম জন্মজয়ন্তী'),
    sections={
        'en': [('Short Ambedkar Jayanti messages', [
            'On Ambedkar Jayanti, we remember Babasaheb, who gave us a Constitution that promises equal dignity to every Indian.',
            'Remembering Dr B.R. Ambedkar today: a scholar, a reformer and a voice for those who were never heard.',
            'Happy Ambedkar Jayanti. May we keep building the equal India that Babasaheb worked for.',
            'Jai Bhim! Respect and gratitude to the architect of our Constitution on his birth anniversary.']),
            ('For students and children', [
            'To every student: Babasaheb studied against every odd and earned doctorates from Columbia University and the London School of Economics. His life is proof that education opens doors.',
            'Today, read one page of the Constitution with your children. It is a fine way to honour Babasaheb.',
            'May every child in India get the education and dignity Dr Ambedkar fought for. Happy Ambedkar Jayanti.']),
            ('For friends', [
            "Jai Bhim, friend. Let's honour Babasaheb not just with garlands but by standing up for fairness every day.",
            "On Ambedkar Jayanti, here's to questioning what is unfair and working for what is just.",
            'Remembering Babasaheb today with gratitude. May his vision of equality guide all of us.']),
            ('For the workplace', [
            "On Ambedkar Jayanti, let's build workplaces where every person is treated with fairness and respect.",
            'Wishing everyone a meaningful Ambedkar Jayanti. Equal opportunity starts with each one of us.']),
            ('For organisations and customers', [
            'On his birth anniversary, we pay respect to Dr B.R. Ambedkar, whose work for equality and justice shaped modern India.',
            'We join the nation in remembering Babasaheb today. May the ideals of liberty, equality and fraternity guide us all.']),
            ('Ambedkar Jayanti WhatsApp status', [
            'Jai Bhim. Equal dignity for all.',
            'Remembering Babasaheb, the architect of our Constitution.',
            'Read. Question. Stand for justice. Happy Ambedkar Jayanti.'])],
        'hi': [('छोटे संदेश', [
            'अंबेडकर जयंती पर बाबासाहेब को नमन, जिन्होंने हर भारतीय को बराबर सम्मान का वादा करने वाला संविधान दिया।',
            'विद्वान, समाज सुधारक और बेआवाज़ों की आवाज़, डॉ. भीमराव अंबेडकर को उनकी जयंती पर शत-शत नमन।',
            'अंबेडकर जयंती की शुभकामनाएं। आइए, उस बराबरी वाले भारत को मिलकर बनाते रहें जिसके लिए बाबासाहेब ने काम किया।',
            'जय भीम! संविधान निर्माता बाबासाहेब को उनकी जयंती पर सादर नमन।']),
            ('विद्यार्थियों और बच्चों के लिए', [
            'हर विद्यार्थी के लिए: बाबासाहेब ने हर मुश्किल के बावजूद पढ़ाई की और कोलंबिया यूनिवर्सिटी व लंदन स्कूल ऑफ़ इकोनॉमिक्स से डॉक्टरेट हासिल की। उनकी ज़िंदगी बताती है कि शिक्षा हर दरवाज़ा खोलती है।',
            'आज बच्चों के साथ बैठकर संविधान का एक पन्ना पढ़ें। बाबासाहेब को याद करने का यह बहुत अच्छा तरीक़ा है।',
            'देश के हर बच्चे को वो शिक्षा और सम्मान मिले जिसके लिए डॉ. अंबेडकर ने संघर्ष किया। अंबेडकर जयंती की शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'जय भीम, दोस्त। बाबासाहेब को सिर्फ़ माला से नहीं, हर दिन ग़लत के ख़िलाफ़ खड़े होकर याद करें।',
            'अंबेडकर जयंती पर संकल्प: जो अन्याय है उस पर सवाल उठाएंगे, और जो सही है उसके लिए काम करेंगे।',
            'आज बाबासाहेब को आभार के साथ याद कर रहे हैं। बराबरी का उनका सपना हम सबकी राह रोशन करे।']),
            ('दफ़्तर के लिए', [
            'अंबेडकर जयंती पर आइए ऐसे दफ़्तर बनाएं जहां हर व्यक्ति के साथ निष्पक्षता और सम्मान से व्यवहार हो।',
            'सभी को अंबेडकर जयंती की शुभकामनाएं। बराबर मौक़े की शुरुआत हम सबसे होती है।']),
            ('संस्थाओं और ग्राहकों के लिए', [
            'डॉ. भीमराव अंबेडकर की जयंती पर हम उन्हें नमन करते हैं, जिनके समानता और न्याय के काम ने आधुनिक भारत को आकार दिया।',
            'आज पूरे देश के साथ हम भी बाबासाहेब को याद करते हैं। स्वतंत्रता, समानता और बंधुता के आदर्श हम सबको राह दिखाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'जय भीम। सबके लिए बराबर सम्मान।',
            'संविधान निर्माता बाबासाहेब को सादर नमन।',
            'पढ़ो, सवाल करो, न्याय के साथ खड़े रहो। अंबेडकर जयंती की शुभकामनाएं।'])],
        'bn': [('ছোট্ট বার্তা', [
            'আম্বেদকর জয়ন্তীতে বাবাসাহেবকে প্রণাম, যিনি প্রত্যেক ভারতীয়কে সমান মর্যাদার প্রতিশ্রুতি দেওয়া সংবিধান উপহার দিয়েছেন।',
            'পণ্ডিত, সমাজ সংস্কারক আর কণ্ঠহীনের কণ্ঠ, ডঃ ভীমরাও আম্বেদকরকে জন্মজয়ন্তীতে শ্রদ্ধা।',
            'আম্বেদকর জয়ন্তীর শুভেচ্ছা। বাবাসাহেব যে সমতার ভারতের জন্য কাজ করেছিলেন, আসুন তা গড়ে তোলা চালিয়ে যাই।',
            'জয় ভীম! সংবিধানের রূপকার বাবাসাহেবকে জন্মদিনে সশ্রদ্ধ প্রণাম।']),
            ('ছাত্রছাত্রী আর ছোটদের জন্য', [
            'প্রত্যেক ছাত্রছাত্রীর জন্য: সব বাধা পেরিয়ে বাবাসাহেব কলম্বিয়া বিশ্ববিদ্যালয় আর লন্ডন স্কুল অফ ইকনমিক্স থেকে ডক্টরেট করেছিলেন। তাঁর জীবন মনে করায়, শিক্ষাই সব দরজা খোলে।',
            'আজ ছোটদের সঙ্গে বসে সংবিধানের একটা পাতা পড়ুন। বাবাসাহেবকে স্মরণ করার এ এক সুন্দর উপায়।',
            'দেশের প্রতিটা শিশু পাক সেই শিক্ষা আর মর্যাদা, যার জন্য ডঃ আম্বেদকর লড়েছিলেন। আম্বেদকর জয়ন্তীর শুভেচ্ছা।']),
            ('বন্ধুদের জন্য', [
            'জয় ভীম, বন্ধু। বাবাসাহেবকে শুধু মালায় নয়, রোজ অন্যায়ের বিরুদ্ধে দাঁড়িয়ে স্মরণ করি।',
            'আম্বেদকর জয়ন্তীতে অঙ্গীকার: যা অন্যায়, তা নিয়ে প্রশ্ন তুলব; যা ন্যায্য, তার জন্য কাজ করব।',
            'আজ কৃতজ্ঞতায় বাবাসাহেবকে মনে করছি। তাঁর সমতার স্বপ্ন আমাদের সবার পথ দেখাক।']),
            ('কর্মক্ষেত্রের জন্য', [
            'আম্বেদকর জয়ন্তীতে আসুন এমন কর্মক্ষেত্র গড়ি, যেখানে প্রত্যেকে পান ন্যায্য আচরণ আর সম্মান।',
            'সবাইকে আম্বেদকর জয়ন্তীর শুভেচ্ছা। সমান সুযোগের শুরু আমাদের প্রত্যেকের থেকেই।']),
            ('প্রতিষ্ঠান ও গ্রাহকদের জন্য', [
            'ডঃ ভীমরাও আম্বেদকরের জন্মজয়ন্তীতে আমাদের শ্রদ্ধা, যাঁর সমতা ও ন্যায়ের কাজ আধুনিক ভারতকে গড়েছে।',
            'আজ সারা দেশের সঙ্গে আমরাও বাবাসাহেবকে স্মরণ করি। স্বাধীনতা, সাম্য আর সৌভ্রাতৃত্বের আদর্শ আমাদের পথ দেখাক।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'জয় ভীম। সবার জন্য সমান মর্যাদা।',
            'সংবিধানের রূপকার বাবাসাহেবকে প্রণাম।',
            'পড়ো, প্রশ্ন করো, ন্যায়ের পাশে দাঁড়াও। আম্বেদকর জয়ন্তীর শুভেচ্ছা।'])],
    },
    money={
        'en': '''<h2>Equality at work starts with knowing what you are owed</h2>
                    <p>Fair treatment includes fair pay and the benefits that come with a job. On Ambedkar Jayanti, take ten minutes to check yours:</p>
                    <ul>
                        <li>Understand your salary slip, from basic pay to deductions, with the <a href="salary-calculator">salary calculator</a>.</li>
                        <li>Check that your provident fund is being credited, and see what it can grow to in the <a href="epf-calculator">EPF calculator</a>.</li>
                        <li>Gratuity is usually payable after five years of continuous service. Estimate yours with the <a href="gratuity-calculator">gratuity calculator</a>.</li>
                        <li>Education changed Babasaheb's life. Plan your child's education fund with the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                    </ul>''',
        'hi': '''<h2>काम पर बराबरी की शुरुआत: अपना हक़ जानें</h2>
                    <p>निष्पक्ष व्यवहार में उचित वेतन और नौकरी के साथ मिलने वाले फ़ायदे भी शामिल हैं। अंबेडकर जयंती पर दस मिनट निकालकर अपने हक़ देखें:</p>
                    <ul>
                        <li><a href="/hi/salary-calculator">सैलरी कैलकुलेटर</a> से अपनी सैलरी स्लिप समझें, बेसिक पे से लेकर कटौतियों तक।</li>
                        <li>देखें कि आपका प्रॉविडेंट फ़ंड जमा हो रहा है, और <a href="/hi/epf-calculator">EPF कैलकुलेटर</a> में जानें वह कितना बढ़ सकता है।</li>
                        <li>ग्रेच्युटी आम तौर पर पांच साल की लगातार नौकरी के बाद मिलती है। अपनी रकम <a href="/hi/gratuity-calculator">ग्रेच्युटी कैलकुलेटर</a> से आंकें।</li>
                        <li>शिक्षा ने बाबासाहेब की ज़िंदगी बदल दी। बच्चे की पढ़ाई का फ़ंड <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> से प्लान करें।</li>
                    </ul>''',
        'bn': '''<h2>কাজের জায়গায় সমতার শুরু: নিজের প্রাপ্য জানুন</h2>
                    <p>ন্যায্য আচরণের মধ্যে পড়ে ন্যায্য বেতন আর চাকরির সঙ্গে পাওয়া সুবিধাগুলোও। আম্বেদকর জয়ন্তীতে দশ মিনিট সময় নিয়ে নিজের প্রাপ্য দেখে নিন:</p>
                    <ul>
                        <li><a href="/bn/salary-calculator">স্যালারি ক্যালকুলেটরে</a> নিজের বেতনের স্লিপ বুঝে নিন, বেসিক থেকে কাটছাঁট পর্যন্ত।</li>
                        <li>প্রভিডেন্ট ফান্ড ঠিকমতো জমা পড়ছে কি না দেখুন, আর <a href="/bn/epf-calculator">EPF ক্যালকুলেটরে</a> দেখুন তা কত বাড়তে পারে।</li>
                        <li>গ্র্যাচুইটি সাধারণত টানা পাঁচ বছর চাকরির পর মেলে। নিজের অঙ্ক দেখুন <a href="/bn/gratuity-calculator">গ্র্যাচুইটি ক্যালকুলেটরে</a>।</li>
                        <li>শিক্ষাই বাবাসাহেবের জীবন বদলে দিয়েছিল। সন্তানের পড়াশোনার তহবিল পরিকল্পনা করুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Ambedkar Jayanti in {YEAR}?', f"Ambedkar Jayanti is on Wednesday, 14 April {YEAR}, Dr B.R. Ambedkar's 136th birth anniversary. It falls on 14 April every year."),
               ('Who was Dr B.R. Ambedkar?', 'Dr Bhimrao Ramji Ambedkar was born on 14 April 1891 in Mhow, in present-day Madhya Pradesh. A jurist, economist and social reformer, he chaired the Drafting Committee of the Constitution of India and was independent India\'s first Law Minister. He was awarded the Bharat Ratna in 1990.'),
               ('How is Ambedkar Jayanti observed?', 'People pay floral tributes at his statues and memorials, such as Chaitya Bhoomi in Mumbai and Deeksha Bhoomi in Nagpur, hold processions and talks, and read the Constitution. Many offices and states observe a holiday.'),
               ('Can I make an Ambedkar Jayanti card with my name?', 'Yes. Use the card maker at the top of this page: add a name, pick a message and a design, then download or share it. It is free and is made in your browser.')],
        'hi': [(f'{YEAR} में अंबेडकर जयंती कब है?', f'अंबेडकर जयंती बुधवार, 14 अप्रैल {YEAR} को है। यह डॉ. भीमराव अंबेडकर की 136वीं जयंती है। यह हर साल 14 अप्रैल को मनाई जाती है।'),
               ('डॉ. भीमराव अंबेडकर कौन थे?', 'डॉ. भीमराव रामजी अंबेडकर का जन्म 14 अप्रैल 1891 को महू (आज का मध्य प्रदेश) में हुआ था। विधिवेत्ता, अर्थशास्त्री और समाज सुधारक बाबासाहेब भारतीय संविधान की प्रारूप समिति के अध्यक्ष और स्वतंत्र भारत के पहले क़ानून मंत्री थे। 1990 में उन्हें भारत रत्न से सम्मानित किया गया।'),
               ('अंबेडकर जयंती कैसे मनाई जाती है?', 'लोग उनकी प्रतिमाओं और स्मारकों, जैसे मुंबई की चैत्य भूमि और नागपुर की दीक्षा भूमि, पर पुष्पांजलि अर्पित करते हैं, जुलूस और सभाएं होती हैं, और संविधान का पाठ किया जाता है। कई दफ़्तरों और राज्यों में छुट्टी रहती है।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, संदेश और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে আম্বেদকর জয়ন্তী কবে?', f'আম্বেদকর জয়ন্তী বুধবার, 14 এপ্রিল {YEAR}, ডঃ ভীমরাও আম্বেদকরের 136তম জন্মজয়ন্তী। প্রতি বছর 14 এপ্রিল পালিত হয়।'),
               ('ডঃ ভীমরাও আম্বেদকর কে ছিলেন?', 'ডঃ ভীমরাও রামজি আম্বেদকরের জন্ম 14 এপ্রিল 1891, মহু-তে (আজকের মধ্যপ্রদেশ)। আইনজ্ঞ, অর্থনীতিবিদ ও সমাজ সংস্কারক বাবাসাহেব ভারতের সংবিধানের খসড়া কমিটির চেয়ারম্যান এবং স্বাধীন ভারতের প্রথম আইনমন্ত্রী ছিলেন। 1990 সালে তাঁকে ভারতরত্ন দেওয়া হয়।'),
               ('আম্বেদকর জয়ন্তী কীভাবে পালন করা হয়?', 'মানুষ তাঁর মূর্তি ও স্মারকে, যেমন মুম্বইয়ের চৈত্যভূমি আর নাগপুরের দীক্ষাভূমিতে, পুষ্পাঞ্জলি দেন, মিছিল ও আলোচনাসভা হয়, সংবিধান পাঠ হয়। অনেক অফিস ও রাজ্যে ছুটি থাকে।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, বার্তা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['poila-baisakh'] = dict(
    slug='poila-baisakh-wishes', motif='flower', iso=f'{YEAR}-04-15',
    palettes=[['#991b1b', '#dc2626', '#ffffff', '#fef08a'], ['#14532d', '#166534', '#ffffff', '#fca5a5'], ['#9a3412', '#ea580c', '#ffffff', '#fef9c3']],
    name=('Poila Baisakh', 'पोइला बैशाख', 'পয়লা বৈশাখ'),
    card=('Shubho Noboborsho', 'बंगाली नववर्ष की शुभकामनाएं', 'শুভ নববর্ষ'),
    h1=('Poila Baisakh Wishes: Shubho Noboborsho', 'पोइला बैशाख की शुभकामनाएं: शुभो नोबोबोर्षो', 'পয়লা বৈশাখ ও শুভ নববর্ষের শুভেচ্ছা'),
    date=(f'Thursday, 15 April {YEAR} in West Bengal and Tripura: Bengali year 1434 begins (Bangladesh marks it on Wednesday, 14 April)',
          f'गुरुवार, 15 अप्रैल {YEAR}, पश्चिम बंगाल और त्रिपुरा में: बंगाली वर्ष 1434 की शुरुआत (बांग्लादेश में बुधवार, 14 अप्रैल)',
          f'বৃহস্পতিবার, 15 এপ্রিল {YEAR}, পশ্চিমবঙ্গ ও ত্রিপুরায়: বঙ্গাব্দ 1434-এর শুরু (বাংলাদেশে বুধবার, 14 এপ্রিল)'),
    sections={
        'en': [('Short Shubho Noboborsho wishes', [
            'Shubho Noboborsho! May the Bengali New Year 1434 bring you good health, good food and good news.',
            'New clothes, sweets from the para shop and the first song of Boishakh. Happy Poila Baisakh!',
            "May the new year's account book open with blessings and fill up with happiness. Shubho Noboborsho.",
            'Wishing you a Poila Baisakh full of rosogolla, adda and family. Shubho Noboborsho!']),
            ('For family', [
            'Maa, Baba: may this new year bring you health and peace, and many more Sundays of mangsho-bhaat together.',
            'To my family far away: the pranam is sent and the mishti is on order. Shubho Noboborsho!',
            "Thakuma, Dadu: your blessings are the first entry in this new year's book. Shubho Noboborsho."]),
            ('For friends', [
            'Shubho Noboborsho, bondhu! New year, new panjabi, same old adda. See you in the evening.',
            'May 1434 bring you a raise, a long holiday and a plate full of fish fry. Happy Poila Baisakh!',
            "Let's leave last year's worries behind with Chaitra and walk into Boishakh smiling. Shubho Noboborsho."]),
            ('For colleagues', [
            'Shubho Noboborsho to you and your family. May the new year bring fresh ideas and steady success.',
            'Happy Poila Baisakh to the team! New year, clean slate, big goals.']),
            ('For customers and haal khata', [
            'Shubho Noboborsho! Do visit us for haal khata: sweets and a new calendar are waiting, and so is our gratitude.',
            'Thank you for another year of trust. May your new account book be full of good fortune. Happy Poila Baisakh.',
            'This Poila Baisakh, your name is on the first page of our new khata. Shubho Noboborsho from all of us.']),
            ('Poila Baisakh WhatsApp status', [
            'Shubho Noboborsho! Welcome, 1434.',
            'New book, new page, new hopes. Happy Poila Baisakh.',
            'Esho he Boishakh! Shubho Noboborsho to all.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'शुभो नोबोबोर्षो! बंगाली नववर्ष 1434 आपके लिए अच्छी सेहत, अच्छा खाना और अच्छी ख़बरें लाए।',
            'नए कपड़े, मोहल्ले की दुकान की मिठाई और बैशाख का पहला गीत। पोइला बैशाख की शुभकामनाएं!',
            'नए साल का बही-खाता आशीर्वाद से खुले और ख़ुशियों से भर जाए। बंगाली नववर्ष की शुभकामनाएं।',
            'रसगुल्ले, गपशप और अपनों से भरा पोइला बैशाख मुबारक हो। शुभो नोबोबोर्षो!']),
            ('परिवार के लिए', [
            'मां-बाबा, नया साल आपको सेहत और सुकून दे, और साथ बैठकर खाने वाले ढेरों रविवार। शुभो नोबोबोर्षो।',
            'दूर बैठे मेरे परिवार को: प्रणाम भेज दिया है, मिठाई ऑर्डर हो गई है। पोइला बैशाख की शुभकामनाएं!',
            'दादी-दादाजी, आपका आशीर्वाद इस नए साल की किताब की पहली एंट्री है। शुभो नोबोबोर्षो।']),
            ('दोस्तों के लिए', [
            'शुभो नोबोबोर्षो, दोस्त! नया साल, नया कुर्ता, वही पुराना अड्डा। शाम को मिलते हैं।',
            '1434 तेरे लिए इंक्रीमेंट, लंबी छुट्टी और प्लेट भर फ़िश फ़्राई लाए। पोइला बैशाख मुबारक!',
            'पिछले साल की फ़िक्रें चैत्र के साथ छोड़ दें और मुस्कान के साथ बैशाख में क़दम रखें। शुभो नोबोबोर्षो।']),
            ('साथियों के लिए', [
            'आपको और आपके परिवार को बंगाली नववर्ष की शुभकामनाएं। नया साल नए विचार और लगातार कामयाबी लाए।',
            'पूरी टीम को पोइला बैशाख की शुभकामनाएं! नया साल, नई शुरुआत, बड़े लक्ष्य।']),
            ('ग्राहकों और हाल खाता के लिए', [
            'शुभो नोबोबोर्षो! हाल खाता पर ज़रूर पधारें: मिठाई और नया कैलेंडर आपका इंतज़ार कर रहे हैं, और हमारा आभार भी।',
            'एक और साल के भरोसे के लिए धन्यवाद। आपका नया बही-खाता सौभाग्य से भरा रहे। पोइला बैशाख की शुभकामनाएं।',
            'इस पोइला बैशाख हमारे नए खाते के पहले पन्ने पर आपका नाम है। हम सबकी ओर से शुभो नोबोबोर्षो।']),
            ('व्हाट्सऐप स्टेटस', [
            'शुभो नोबोबोर्षो! स्वागत है, 1434।',
            'नई किताब, नया पन्ना, नई उम्मीदें। पोइला बैशाख की शुभकामनाएं।',
            'एशो हे बोइशाख! सभी को बंगाली नववर्ष की शुभकामनाएं।'])],
        'bn': [('ছোট্ট নববর্ষের শুভেচ্ছা', [
            'শুভ নববর্ষ! 1434 সাল নিয়ে আসুক সুস্বাস্থ্য, ভালো খাওয়াদাওয়া আর অনেক সুখবর।',
            'নতুন জামা, পাড়ার দোকানের মিষ্টি আর বৈশাখের প্রথম গান। শুভ পয়লা বৈশাখ!',
            'নতুন বছরের খাতা খুলুক আশীর্বাদে, ভরে উঠুক আনন্দে। শুভ নববর্ষ।',
            'রসগোল্লা, আড্ডা আর আপনজনে ভরা কাটুক পয়লা বৈশাখ। শুভ নববর্ষ!',
            'পুরোনো বছরের যত ক্লান্তি চৈত্রের হাওয়ায় উড়ে যাক, বৈশাখ আসুক নতুন আলো নিয়ে। শুভ নববর্ষ।']),
            ('পরিবারের জন্য', [
            'মা, বাবা: নতুন বছরে তোমরা ভালো থেকো, সুস্থ থেকো। আর রবিবারের মাংস-ভাতটা যেন একসঙ্গেই খাওয়া হয়। শুভ নববর্ষ।',
            'দূরে থাকা আমার পরিবারকে: প্রণাম পাঠালাম, মিষ্টির অর্ডারও দিয়ে দিয়েছি। শুভ নববর্ষ!',
            'ঠাকুমা, দাদু: তোমাদের আশীর্বাদই নতুন বছরের খাতার প্রথম লেখা। শুভ নববর্ষ, প্রণাম নিও।',
            'নতুন শাড়ি, নতুন পাঞ্জাবি আর মায়ের হাতের পায়েস, এই না হলে নববর্ষ! পরিবারের সবাইকে শুভেচ্ছা।']),
            ('বন্ধুদের জন্য', [
            'শুভ নববর্ষ, বন্ধু! নতুন বছর, নতুন পাঞ্জাবি, আড্ডাটা সেই পুরোনোই। সন্ধেবেলা দেখা হচ্ছে।',
            '1434 তোর জন্য আনুক মাইনে বাড়া, লম্বা ছুটি আর প্লেট ভর্তি ফিশ ফ্রাই। শুভ পয়লা বৈশাখ!',
            'চল, গত বছরের সব দুশ্চিন্তা চৈত্র সংক্রান্তিতেই রেখে আসি, বৈশাখে পা রাখি হাসিমুখে। শুভ নববর্ষ।']),
            ('সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে নববর্ষের আন্তরিক শুভেচ্ছা। নতুন বছর আনুক নতুন ভাবনা আর একটানা সাফল্য।',
            'পুরো টিমকে শুভ পয়লা বৈশাখ! নতুন বছর, নতুন খাতা, বড় লক্ষ্য।']),
            ('হালখাতা ও গ্রাহকদের জন্য', [
            'শুভ নববর্ষ! হালখাতায় অবশ্যই আসবেন: মিষ্টির প্যাকেট আর নতুন ক্যালেন্ডার আপনার অপেক্ষায়, সঙ্গে আমাদের কৃতজ্ঞতা।',
            'আরও একটা বছর ভরসা রাখার জন্য ধন্যবাদ। আপনার নতুন খাতা ভরে উঠুক সৌভাগ্যে। শুভ পয়লা বৈশাখ।',
            'এই পয়লা বৈশাখে আমাদের নতুন খাতার প্রথম পাতায় আপনার নাম। আমাদের সবার পক্ষ থেকে শুভ নববর্ষ।',
            'নতুন লাল খাতা খুলছি, আপনার আসার অপেক্ষায় রইলাম। হালখাতার সাদর আমন্ত্রণ আর নববর্ষের শুভেচ্ছা।']),
            ('দুই বাংলা ও প্রবাসী বাঙালির জন্য', [
            'এপার বাংলা, ওপার বাংলা, যেখানেই থাকুন, নতুন বছর সবার ভালো কাটুক। শুভ নববর্ষ।',
            'প্রবাসী সব বাঙালিকে নববর্ষের শুভেচ্ছা। দূরে থাকলেও বৈশাখ আমাদের এক সুতোয় বাঁধে।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'শুভ নববর্ষ! স্বাগত 1434।',
            'নতুন খাতা, নতুন পাতা, নতুন আশা। শুভ পয়লা বৈশাখ।',
            'এসো হে বৈশাখ! সবাইকে শুভ নববর্ষ।',
            'মিষ্টিমুখে শুরু হোক নতুন বছর। শুভ নববর্ষ।'])],
    },
    money={
        'en': '''<h2>A haal khata for your own money</h2>
                    <p>On Poila Baisakh, traders close last year's accounts and open a fresh ledger. Do the same for your household: start the year with a clean, simple money book.</p>
                    <ul>
                        <li>Write down last month's spending, then fix your savings first and spend what is left. The <a href="money-hub">family money app</a> helps you track it together.</li>
                        <li>Keep three to six months of expenses as an emergency fund in a <a href="fixed-deposit-fd-calculator">fixed deposit</a>.</li>
                        <li>Start a monthly <a href="rd-calculator">recurring deposit</a> for a goal you know is coming, such as Pujo shopping or a family trip.</li>
                        <li>List every loan and its EMI. The <a href="emi-calculator-online">EMI calculator</a> shows how much an extra payment saves.</li>
                    </ul>''',
        'hi': '''<h2>अपने पैसों का भी हाल खाता</h2>
                    <p>पोइला बैशाख पर व्यापारी पिछले साल का हिसाब बंद कर नया बही-खाता खोलते हैं। अपने घर के लिए भी ऐसा ही करें: साल की शुरुआत एक साफ़ और आसान हिसाब से करें।</p>
                    <ul>
                        <li>पिछले महीने का ख़र्च लिखें, फिर पहले बचत तय करें और बाक़ी ख़र्च करें। <a href="/hi/money-hub">फ़ैमिली मनी ऐप</a> से मिलकर हिसाब रखें।</li>
                        <li>तीन से छह महीने के ख़र्च जितना इमरजेंसी फ़ंड <a href="/hi/fixed-deposit-fd-calculator">फ़िक्स्ड डिपॉज़िट</a> में रखें।</li>
                        <li>किसी तय लक्ष्य, जैसे पूजा की ख़रीदारी या परिवार के साथ घूमने, के लिए मासिक <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> शुरू करें।</li>
                        <li>हर लोन और उसकी EMI की सूची बनाएं। <a href="/hi/emi-calculator-online">EMI कैलकुलेटर</a> बताएगा कि अतिरिक्त भुगतान से कितनी बचत होती है।</li>
                    </ul>''',
        'bn': '''<h2>নিজের টাকারও হালখাতা</h2>
                    <p>পয়লা বৈশাখে ব্যবসায়ীরা পুরোনো বছরের হিসেব মিটিয়ে নতুন খাতা খোলেন। নিজের সংসারের জন্যও তাই করুন: বছর শুরু হোক একটা পরিষ্কার, সহজ টাকার খাতা দিয়ে।</p>
                    <ul>
                        <li>গত মাসের খরচ লিখে ফেলুন, তারপর আগে সঞ্চয় ঠিক করুন, বাকিটা খরচ। <a href="/bn/money-hub">ফ্যামিলি মানি অ্যাপে</a> সবাই মিলে হিসেব রাখুন।</li>
                        <li>তিন থেকে ছয় মাসের খরচের সমান জরুরি তহবিল রাখুন <a href="/bn/fixed-deposit-fd-calculator">ফিক্সড ডিপোজিটে</a>।</li>
                        <li>জানা কোনো লক্ষ্যের জন্য, যেমন পুজোর কেনাকাটা বা পরিবার নিয়ে বেড়াতে যাওয়া, মাসিক <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> শুরু করুন।</li>
                        <li>প্রতিটা লোন আর তার EMI-র তালিকা করুন। <a href="/bn/emi-calculator-online">EMI ক্যালকুলেটর</a> দেখাবে বাড়তি টাকা শোধ করলে কত বাঁচে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Poila Baisakh in {YEAR}?', f'In West Bengal and Tripura, Poila Baisakh is on Thursday, 15 April {YEAR}, when the Bengali year 1434 begins. Bangladesh follows a fixed calendar and celebrates Pohela Boishakh on Wednesday, 14 April.'),
               ('What is haal khata?', 'Haal khata is the tradition of opening a new account book on Poila Baisakh. Shopkeepers and traders settle old dues, start a fresh ledger, often after a puja, and invite customers with sweets and a new calendar.'),
               ('How is Poila Baisakh celebrated?', 'People wear new clothes, visit elders, join morning processions (prabhat pheri), sing songs such as Rabindranath Tagore\'s "Esho he Boishakh", and enjoy a Bengali feast with family and friends.'),
               ('Can I make a Shubho Noboborsho card with my name?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and is made in your browser.')],
        'hi': [(f'{YEAR} में पोइला बैशाख कब है?', f'पश्चिम बंगाल और त्रिपुरा में पोइला बैशाख गुरुवार, 15 अप्रैल {YEAR} को है, जब बंगाली वर्ष 1434 शुरू होगा। बांग्लादेश तय कैलेंडर मानता है और वहां यह बुधवार, 14 अप्रैल को मनाया जाएगा।'),
               ('हाल खाता क्या है?', 'हाल खाता पोइला बैशाख पर नया बही-खाता खोलने की परंपरा है। दुकानदार और व्यापारी पुराना हिसाब चुकता करते हैं, अक्सर पूजा के बाद नया खाता शुरू करते हैं, और ग्राहकों को मिठाई और नए कैलेंडर के साथ बुलाते हैं।'),
               ('पोइला बैशाख कैसे मनाते हैं?', 'लोग नए कपड़े पहनते हैं, बड़ों से मिलने जाते हैं, सुबह की प्रभात फेरी में शामिल होते हैं, रवींद्रनाथ टैगोर का "एशो हे बोइशाख" जैसे गीत गाते हैं, और परिवार-दोस्तों के साथ बंगाली दावत का मज़ा लेते हैं।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে পয়লা বৈশাখ কবে?', f'পশ্চিমবঙ্গ ও ত্রিপুরায় পয়লা বৈশাখ বৃহস্পতিবার, 15 এপ্রিল {YEAR}, শুরু হবে বঙ্গাব্দ 1434। বাংলাদেশ নির্দিষ্ট ক্যালেন্ডার মানে, সেখানে পহেলা বৈশাখ বুধবার, 14 এপ্রিল।'),
               ('হালখাতা কী?', 'পয়লা বৈশাখে নতুন হিসেবের খাতা খোলার রীতিই হালখাতা। দোকানদার ও ব্যবসায়ীরা পুরোনো পাওনা মিটিয়ে, অনেক সময় পুজো সেরে, নতুন লাল খাতা শুরু করেন, আর মিষ্টি ও নতুন ক্যালেন্ডার দিয়ে খদ্দেরদের আপ্যায়ন করেন।'),
               ('পয়লা বৈশাখ কীভাবে পালন করা হয়?', 'নতুন জামাকাপড় পরা, বড়দের প্রণাম, ভোরের প্রভাতফেরি, রবীন্দ্রনাথের "এসো হে বৈশাখ" গান, আর পরিবার-বন্ধুদের সঙ্গে জমিয়ে বাঙালি খাওয়াদাওয়া, এই নিয়েই নববর্ষ।'),
               ('চৈত্র সংক্রান্তি কবে?', f'চৈত্র সংক্রান্তি, অর্থাৎ বাংলা বছরের শেষ দিন, পয়লা বৈশাখের ঠিক আগের দিন। এ দিন অনেক জায়গায় চড়ক ও গাজন উৎসব হয়, আর দোকানে দোকানে চৈত্র সেল শেষ হয়।'),
               ('নিজের নাম দিয়ে নববর্ষের কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['ram-navami'] = dict(
    slug='ram-navami-wishes', motif='sun', iso=f'{YEAR}-04-15',
    palettes=[['#9a3412', '#ea580c', '#ffffff', '#fde047'], ['#7c2d12', '#c2410c', '#ffffff', '#fef3c7'], ['#1e3a8a', '#2563eb', '#ffffff', '#fdba74']],
    name=('Ram Navami', 'राम नवमी', 'রামনবমী'),
    card=('Happy Ram Navami', 'राम नवमी की हार्दिक शुभकामनाएं', 'শুভ রামনবমী'),
    h1=('Ram Navami Wishes', 'राम नवमी की शुभकामनाएं', 'রামনবমীর শুভেচ্ছা'),
    date=(f'Thursday, 15 April {YEAR} (the last day of Chaitra Navratri)', f'गुरुवार, 15 अप्रैल {YEAR} (चैत्र नवरात्रि का अंतिम दिन)', f'বৃহস্পতিবার, 15 এপ্রিল {YEAR} (চৈত্র নবরাত্রির শেষ দিন)'),
    sections={
        'en': [('Short Ram Navami wishes', [
            'Happy Ram Navami! May Shri Ram bless your home with truth, courage and lasting peace.',
            'Jai Shri Ram! On Ram Navami, may your words stay kind and your path stay right.',
            'May the blessings of Lord Ram and Mata Sita fill your family with love and harmony. Happy Ram Navami.',
            'Wishing you a Ram Navami full of devotion, togetherness and quiet strength.']),
            ('For family', [
            'Maa, Papa: you taught us to keep our word, just as Shri Ram did. Happy Ram Navami.',
            "To my brother: may our bond stay as strong as Ram and Lakshman's. Happy Ram Navami!",
            'Wishing my family a peaceful Ram Navami. May our home always be an Ayodhya of love.']),
            ('For friends', [
            'Happy Ram Navami, friend! May every friendship of ours have the patience of Ram and the loyalty of Hanuman.',
            'May every challenge this year become a bridge you cross with ease. Jai Shri Ram!',
            'Prasad, bhajans and good company. Wishing you a joyful Ram Navami!']),
            ('For colleagues', [
            'Wishing you and your family a blessed Ram Navami. May integrity guide all our work this year.',
            "Happy Ram Navami to the team. Here's to keeping our promises, big and small."]),
            ('For customers', [
            'Warm Ram Navami wishes from all of us. May Shri Ram bless your home with health and prosperity.',
            'On Ram Navami, thank you for trusting us. Keeping our word to you is our promise.']),
            ('Ram Navami WhatsApp status', [
            'Jai Shri Ram. Happy Ram Navami.',
            'Truth, duty, kindness. Happy Ram Navami.',
            'Siyavar Ramchandra ki Jai! A blessed Ram Navami to all.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'राम नवमी की हार्दिक शुभकामनाएं! श्रीराम आपके घर को सच्चाई, साहस और स्थायी शांति का आशीर्वाद दें।',
            'जय श्री राम! राम नवमी पर आपकी वाणी में मिठास और राह में सच्चाई बनी रहे।',
            'प्रभु श्रीराम और माता सीता की कृपा से आपका परिवार प्रेम और सद्भाव से भरा रहे। राम नवमी की शुभकामनाएं।',
            'भक्ति, अपनों का साथ और मन की शक्ति, आपको राम नवमी की ढेरों शुभकामनाएं।']),
            ('परिवार के लिए', [
            'मां-पापा, आपने ही हमें श्रीराम की तरह अपनी बात का पक्का रहना सिखाया। राम नवमी की शुभकामनाएं।',
            'मेरे भाई को: हमारा रिश्ता राम-लक्ष्मण जैसा अटूट रहे। राम नवमी की शुभकामनाएं!',
            'मेरे परिवार को राम नवमी की मंगलकामनाएं। हमारा घर हमेशा प्रेम की अयोध्या बना रहे।']),
            ('दोस्तों के लिए', [
            'राम नवमी मुबारक, दोस्त! हमारी हर दोस्ती में राम जैसा धैर्य और हनुमान जैसी वफ़ादारी बनी रहे।',
            'इस साल हर मुश्किल एक सेतु बन जाए, जिसे तू आसानी से पार कर ले। जय श्री राम!',
            'प्रसाद, भजन और अच्छी संगत। आपको राम नवमी की ख़ूब सारी शुभकामनाएं!']),
            ('साथियों के लिए', [
            'आपको और आपके परिवार को राम नवमी की शुभकामनाएं। इस साल ईमानदारी ही हमारे हर काम की पहचान बने।',
            'पूरी टीम को राम नवमी की शुभकामनाएं। छोटे-बड़े हर वादे को निभाने के नाम।']),
            ('ग्राहकों के लिए', [
            'हम सबकी ओर से राम नवमी की हार्दिक शुभकामनाएं। श्रीराम आपके घर को सेहत और समृद्धि से भर दें।',
            'राम नवमी पर हम पर भरोसे के लिए धन्यवाद। आपसे किया हर वचन निभाना हमारा वादा है।']),
            ('व्हाट्सऐप स्टेटस', [
            'जय श्री राम। राम नवमी की शुभकामनाएं।',
            'सत्य, धर्म, करुणा। राम नवमी की मंगलकामनाएं।',
            'सियावर रामचंद्र की जय! सभी को राम नवमी की शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ রামনবমী! শ্রীরামচন্দ্র আপনার ঘরে সত্য, সাহস আর চিরশান্তির আশীর্বাদ দিন।',
            'জয় শ্রীরাম! রামনবমীতে আপনার কথায় থাকুক মিষ্টতা আর পথে থাকুক সততা।',
            'প্রভু রাম আর মা সীতার আশীর্বাদে আপনার পরিবার ভালোবাসা আর সম্প্রীতিতে ভরে থাকুক। রামনবমীর শুভেচ্ছা।',
            'ভক্তি, আপনজনের সঙ্গ আর মনের জোর, রামনবমীর অনেক শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'মা, বাবা: শ্রীরামের মতো কথা রাখতে তোমরাই শিখিয়েছ। শুভ রামনবমী।',
            'আমার ভাইকে: আমাদের সম্পর্ক যেন রাম-লক্ষ্মণের মতোই অটুট থাকে। শুভ রামনবমী!',
            'পরিবারের সবাইকে রামনবমীর শুভেচ্ছা। আমাদের ঘর চিরকাল ভালোবাসার অযোধ্যা হয়ে থাকুক।']),
            ('বন্ধুদের জন্য', [
            'শুভ রামনবমী, বন্ধু! আমাদের প্রতিটা বন্ধুত্বে থাকুক রামের ধৈর্য আর হনুমানের বিশ্বস্ততা।',
            'এ বছরের প্রতিটা বাধা হয়ে উঠুক একটা সেতু, যা তুই অনায়াসে পার হবি। জয় শ্রীরাম!',
            'প্রসাদ, ভজন আর ভালো সঙ্গ। তোকে রামনবমীর অনেক শুভেচ্ছা!']),
            ('সহকর্মীদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে রামনবমীর শুভেচ্ছা। এ বছর সততাই হোক আমাদের প্রতিটা কাজের পরিচয়।',
            'পুরো টিমকে শুভ রামনবমী। ছোট-বড় প্রতিটা প্রতিশ্রুতি রাখার অঙ্গীকারে।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সবার পক্ষ থেকে রামনবমীর আন্তরিক শুভেচ্ছা। শ্রীরাম আপনার ঘর ভরিয়ে দিন সুস্বাস্থ্য আর সমৃদ্ধিতে।',
            'রামনবমীতে আমাদের ওপর ভরসার জন্য ধন্যবাদ। আপনাকে দেওয়া কথা রাখাই আমাদের প্রতিশ্রুতি।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'জয় শ্রীরাম। শুভ রামনবমী।',
            'সত্য, কর্তব্য, করুণা। রামনবমীর শুভেচ্ছা।',
            'জয় সিয়ারাম! সবাইকে শুভ রামনবমী।'])],
    },
    money={
        'en': '''<h2>Keeping your word to your family</h2>
                    <p>Shri Ram is remembered for duty to family and for keeping his word. In money terms, that means making sure the people who depend on you are looked after, now and later:</p>
                    <ul>
                        <li>If your parents are 60 or older, see what a <a href="senior-citizens-savings-scheme-scss-calculator">Senior Citizens Savings Scheme</a> account can pay them every quarter.</li>
                        <li>Plan your own retirement too, so your children never have to carry it. Start with the <a href="retirement-calculator">retirement calculator</a>.</li>
                        <li>Promised your child a good education? Find the monthly amount in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                    </ul>''',
        'hi': '''<h2>परिवार से किया वचन निभाएं</h2>
                    <p>श्रीराम को परिवार के प्रति कर्तव्य और वचन निभाने के लिए याद किया जाता है। पैसों के मामले में इसका मतलब है कि जो लोग आप पर निर्भर हैं, उनका आज भी और आगे भी ख़याल रहे:</p>
                    <ul>
                        <li>अगर माता-पिता 60 साल या उससे ज़्यादा उम्र के हैं, तो देखें कि <a href="/hi/senior-citizens-savings-scheme-scss-calculator">सीनियर सिटिज़न सेविंग्स स्कीम</a> खाता उन्हें हर तिमाही कितना दे सकता है।</li>
                        <li>अपने रिटायरमेंट की योजना भी बनाएं, ताकि बच्चों पर उसका बोझ न पड़े। शुरुआत <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> से करें।</li>
                        <li>बच्चे को अच्छी पढ़ाई का वादा किया है? हर महीने की रकम <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में जानें।</li>
                    </ul>''',
        'bn': '''<h2>পরিবারকে দেওয়া কথা রাখুন</h2>
                    <p>শ্রীরামকে মনে রাখা হয় পরিবারের প্রতি কর্তব্য আর কথা রাখার জন্য। টাকার হিসেবে এর মানে, যাঁরা আপনার ওপর নির্ভর করেন, তাঁদের দেখাশোনা যেন আজও হয়, পরেও হয়:</p>
                    <ul>
                        <li>মা-বাবার বয়স 60 বা তার বেশি হলে দেখুন <a href="/bn/senior-citizens-savings-scheme-scss-calculator">সিনিয়র সিটিজেন সেভিংস স্কিম</a> অ্যাকাউন্ট তাঁদের প্রতি তিন মাসে কত দিতে পারে।</li>
                        <li>নিজের অবসরের পরিকল্পনাও করুন, যাতে সন্তানদের সেই ভার বইতে না হয়। শুরু করুন <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটর</a> দিয়ে।</li>
                        <li>সন্তানকে ভালো পড়াশোনার কথা দিয়েছেন? মাসিক অঙ্ক দেখুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Ram Navami in {YEAR}?', f'Ram Navami is on Thursday, 15 April {YEAR}. It is the ninth day (Navami) of the bright half of Chaitra and the last day of Chaitra Navratri.'),
               ('Why is Ram Navami celebrated?', 'Ram Navami celebrates the birth of Lord Rama, son of King Dasharatha and Queen Kaushalya, in Ayodhya.'),
               ('How is Ram Navami celebrated?', 'Devotees fast, offer special prayers around midday, read or listen to the Ramayana and the Ramcharitmanas, sing bhajans and join processions. In parts of South India, panakam (a jaggery drink) and kosambari are offered as prasad.'),
               ('Can I make a Ram Navami card with my name?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and is made in your browser.')],
        'hi': [(f'{YEAR} में राम नवमी कब है?', f'राम नवमी गुरुवार, 15 अप्रैल {YEAR} को है। यह चैत्र शुक्ल पक्ष की नवमी तिथि और चैत्र नवरात्रि का अंतिम दिन है।'),
               ('राम नवमी क्यों मनाई जाती है?', 'राम नवमी अयोध्या में राजा दशरथ और रानी कौशल्या के पुत्र भगवान श्रीराम के जन्म का उत्सव है।'),
               ('राम नवमी कैसे मनाते हैं?', 'भक्त व्रत रखते हैं, दोपहर के समय विशेष पूजा करते हैं, रामायण और रामचरितमानस का पाठ करते या सुनते हैं, भजन गाते हैं और शोभा यात्राओं में शामिल होते हैं। दक्षिण भारत के कुछ हिस्सों में पानकम (गुड़ का शरबत) और कोसंबरी का प्रसाद चढ़ाया जाता है।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে রামনবমী কবে?', f'রামনবমী বৃহস্পতিবার, 15 এপ্রিল {YEAR}। এটি চৈত্র মাসের শুক্লপক্ষের নবমী এবং চৈত্র নবরাত্রির শেষ দিন।'),
               ('রামনবমী কেন পালিত হয়?', 'অযোধ্যায় রাজা দশরথ ও রানি কৌশল্যার পুত্র ভগবান শ্রীরামের জন্মদিন হিসেবে রামনবমী পালিত হয়।'),
               ('রামনবমী কীভাবে পালন করা হয়?', 'ভক্তরা উপোস করেন, দুপুরের দিকে বিশেষ পুজো দেন, রামায়ণ ও রামচরিতমানস পাঠ করেন বা শোনেন, ভজন গান আর শোভাযাত্রায় যোগ দেন। দক্ষিণ ভারতের কিছু জায়গায় পানকম (গুড়ের শরবত) আর কোসাম্বরি প্রসাদ হিসেবে দেওয়া হয়।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })
