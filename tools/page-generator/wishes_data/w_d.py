"""Friendship Day, Independence Day, Raksha Bandhan, Janmashtami, Ganesh Chaturthi and Teachers' Day."""
from wish_helpers import YEAR, inr, sip_fv
O = {}

FRIEND_SIP = sip_fv(1000, 12, 15)
FREEDOM_SIP = sip_fv(10000, 12, 25)
FIRE_CORPUS = 25 * 600000
RAKHI_SIP = sip_fv(2000, 12, 10)
GOAL_SIP = 500000 / sip_fv(1, 12, 5)
TEACHER_SIP = sip_fv(5000, 12, 20)

O['friendship-day'] = dict(
    slug='friendship-day-wishes', motif='heart', iso=f'{YEAR}-08-01',
    palettes=[['#9d174d', '#e11d48', '#ffffff', '#fde68a'], ['#1e3a8a', '#7c3aed', '#ffffff', '#fbcfe8'], ['#065f46', '#0d9488', '#ffffff', '#fef08a']],
    name=('Friendship Day', 'फ्रेंडशिप डे', 'বন্ধুত্ব দিবস'),
    card=('Happy Friendship Day', 'फ्रेंडशिप डे की शुभकामनाएं', 'বন্ধুত্ব দিবসের শুভেচ্ছা'),
    h1=('Friendship Day Wishes', 'फ्रेंडशिप डे की शुभकामनाएं', 'বন্ধুত্ব দিবসের শুভেচ্ছা'),
    date=(f'Sunday, 1 August {YEAR}: first Sunday of August in India', f'रविवार, 1 अगस्त {YEAR}: भारत में अगस्त का पहला रविवार', f'রবিবার, 1 আগস্ট {YEAR}: ভারতে আগস্টের প্রথম রবিবার'),
    sections={
        'en': [('Short Friendship Day wishes', [
            'Happy Friendship Day! Thank you for being the person I can call at 2 a.m. without saying sorry.',
            'Some people make life easier just by being in it. You are one of them. Happy Friendship Day.',
            'Years change, cities change, phone numbers change. You stay. Happy Friendship Day!',
            'To the friend who knows my whole story and still picks up the phone: thank you.']),
            ('For your best friend', [
            'You have seen me at my worst and stayed for my best. Happy Friendship Day, best friend.',
            "We don't talk every day, but when we do, it's like no time has passed. That's us. Happy Friendship Day.",
            'Thank you for the honest advice, the bad jokes and the chai you never let me pay for.']),
            ('For school and college friends', [
            'From last-bench whispers to group-chat chaos, some things never change. Happy Friendship Day, gang!',
            'Canteen bills, exam panic and one shared umbrella. Miss those days, and miss you more.',
            "Let's plan the reunion we keep talking about. This year, for real. Happy Friendship Day!"]),
            ('For colleagues and customers', [
            "To the colleague who became a friend: work is better because you're in it. Happy Friendship Day.",
            'Happy Friendship Day to everyone who shares our lunch table, our deadlines and our wins.',
            'To our customers: thank you for a relationship that feels more like friendship. Happy Friendship Day.']),
            ('Friendship Day WhatsApp status', [
            'Good friends are the family we choose.',
            'Real friends: few in number, endless in value. Happy Friendship Day.',
            'Same jokes, same people, still laughing. Happy Friendship Day.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'फ्रेंडशिप डे मुबारक! रात के 2 बजे भी बिना माफ़ी मांगे जिसे फ़ोन कर सकूं, वो तुम हो।',
            'कुछ लोग बस साथ होकर ज़िंदगी आसान बना देते हैं। तुम उन्हीं में से हो। फ्रेंडशिप डे की शुभकामनाएं।',
            'साल बदले, शहर बदले, नंबर बदले, पर तुम नहीं बदले। हैप्पी फ्रेंडशिप डे!',
            'जो मेरी पूरी कहानी जानता है और फिर भी फ़ोन उठाता है, उस दोस्त को दिल से शुक्रिया।']),
            ('सबसे पक्के दोस्त के लिए', [
            'तूने मेरा सबसे बुरा वक़्त भी देखा और सबसे अच्छे वक़्त तक साथ रहा। हैप्पी फ्रेंडशिप डे, यार।',
            'रोज़ बात नहीं होती, पर जब होती है तो लगता है जैसे कल ही मिले थे। यही तो हमारी दोस्ती है।',
            'सच्ची सलाह, घटिया जोक्स और वो चाय जिसके पैसे तूने कभी देने नहीं दिए, सबके लिए शुक्रिया।']),
            ('स्कूल और कॉलेज के दोस्तों के लिए', [
            'लास्ट बेंच की खुसर-फुसर से ग्रुप चैट के हंगामे तक, कुछ चीज़ें कभी नहीं बदलतीं। हैप्पी फ्रेंडशिप डे, दोस्तो!',
            'कैंटीन का उधार, एग्ज़ाम की घबराहट और एक छाते में तीन लोग। वो दिन याद आते हैं, तुम लोग उससे भी ज़्यादा।',
            'जिस रीयूनियन की बात हर साल करते हैं, इस बार सच में करते हैं। फ्रेंडशिप डे मुबारक!']),
            ('साथियों और ग्राहकों के लिए', [
            'जो साथी दफ़्तर में दोस्त बन गया, उसे फ्रेंडशिप डे की शुभकामनाएं। तुम्हारी वजह से काम भी अच्छा लगता है।',
            'लंच की टेबल, डेडलाइन और हर जीत में साथ देने वाले सभी साथियों को हैप्पी फ्रेंडशिप डे।',
            'हमारे ग्राहकों को: ऐसे रिश्ते के लिए धन्यवाद जो दोस्ती जैसा लगता है। फ्रेंडशिप डे की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'अच्छे दोस्त वो परिवार हैं जिसे हम ख़ुद चुनते हैं।',
            'सच्चे दोस्त गिनती में कम, क़ीमत में अनमोल। हैप्पी फ्रेंडशिप डे।',
            'वही जोक्स, वही लोग, आज भी वही हंसी। फ्रेंडशिप डे मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'বন্ধুত্ব দিবসের শুভেচ্ছা! রাত দুটোতেও সরি না বলে যাকে ফোন করা যায়, সে তুই।',
            'কিছু মানুষ শুধু পাশে থেকেই জীবনটা সহজ করে দেয়। তুই তাদেরই একজন। হ্যাপি ফ্রেন্ডশিপ ডে।',
            'বছর বদলায়, শহর বদলায়, ফোন নম্বর বদলায়। তুই থেকে যাস। শুভ বন্ধুত্ব দিবস!',
            'যে আমার পুরো গল্পটা জানে আর তবুও ফোনটা ধরে, সেই বন্ধুকে মন থেকে ধন্যবাদ।']),
            ('প্রাণের বন্ধুর জন্য', [
            'আমার সবচেয়ে খারাপ সময়টা দেখেছিস, আর সবচেয়ে ভালো সময় পর্যন্ত পাশে থেকেছিস। হ্যাপি ফ্রেন্ডশিপ ডে।',
            'রোজ কথা হয় না, কিন্তু যেদিন হয় মনে হয় কালই দেখা হয়েছিল। এটাই আমাদের বন্ধুত্ব।',
            'সোজাসাপটা পরামর্শ, বাজে জোক আর যে চায়ের দাম তুই কোনোদিন দিতে দিসনি, সবকিছুর জন্য ধন্যবাদ।']),
            ('স্কুল-কলেজের বন্ধুদের জন্য', [
            'লাস্ট বেঞ্চের ফিসফাস থেকে গ্রুপ চ্যাটের হইচই, কিছু জিনিস কখনো বদলায় না। শুভ বন্ধুত্ব দিবস!',
            'ক্যান্টিনের ধার, পরীক্ষার টেনশন আর এক ছাতার নিচে তিনজন। সেই দিনগুলো মনে পড়ে, তোদের আরও বেশি।',
            'যে রিইউনিয়নের কথা প্রতি বছর বলি, এবার সত্যিই করব। হ্যাপি ফ্রেন্ডশিপ ডে!']),
            ('সহকর্মী আর গ্রাহকদের জন্য', [
            'যে সহকর্মী অফিসে বন্ধু হয়ে গেছেন, তাঁকে বন্ধুত্ব দিবসের শুভেচ্ছা। আপনার জন্যই কাজটাও ভালো লাগে।',
            'লাঞ্চের টেবিল, ডেডলাইন আর প্রতিটা জয়ে পাশে থাকা সব সহকর্মীকে শুভ বন্ধুত্ব দিবস।',
            'আমাদের গ্রাহকদের: বন্ধুত্বের মতো এই সম্পর্কের জন্য ধন্যবাদ। বন্ধুত্ব দিবসের শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ভালো বন্ধুরা সেই পরিবার, যাকে আমরা নিজেরা বেছে নিই।',
            'সত্যিকারের বন্ধু সংখ্যায় কম, দামে অমূল্য। শুভ বন্ধুত্ব দিবস।',
            'সেই একই জোক, সেই একই মানুষ, আজও একই হাসি। হ্যাপি ফ্রেন্ডশিপ ডে।'])],
    },
    money={
        'en': f'''<h2>Friends and money: keep both</h2>
                    <p>Money is one of the most common reasons friendships go sour. A few habits keep things easy, and you can even build wealth together: ₹1,000 a month in a SIP for 15 years grows to about <b>{inr(FRIEND_SIP)}</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>Lend only what you can afford never to see again, and agree on a repayment date in writing, however casual.</li>
                        <li>If a friend is thinking of a loan, help them check the real cost first with the <a href="personal-loan-emi-calculator">personal loan EMI calculator</a>.</li>
                        <li>Make a savings pact: each of you starts a small SIP and checks in on Friendship Day every year. Try amounts in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Track shared trips and bills in the <a href="money-hub">family money app</a> so nobody has to keep score in their head.</li>
                    </ul>''',
        'hi': f'''<h2>दोस्ती और पैसा: दोनों संभालकर रखें</h2>
                    <p>दोस्ती में खटास की सबसे आम वजहों में पैसा भी है। कुछ आदतें चीज़ें आसान रखती हैं, और साथ मिलकर बचत भी हो सकती है: 15 साल तक हर महीने ₹1,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(FRIEND_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>उतना ही उधार दें जितना वापस न मिले तो भी चल जाए, और लौटाने की तारीख़ लिखकर तय कर लें, चाहे मैसेज में ही सही।</li>
                        <li>दोस्त लोन लेने की सोच रहा हो तो पहले <a href="/hi/personal-loan-emi-calculator">पर्सनल लोन EMI कैलकुलेटर</a> में असली ख़र्च देखने में मदद करें।</li>
                        <li>बचत का वादा करें: दोनों एक छोटी SIP शुरू करें और हर फ्रेंडशिप डे पर हिसाब देखें। रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                        <li>साझा ट्रिप और बिल <a href="/hi/money-hub">फ़ैमिली मनी ऐप</a> में लिखें, ताकि किसी को दिमाग़ में हिसाब न रखना पड़े।</li>
                    </ul>''',
        'bn': f'''<h2>বন্ধুত্ব আর টাকা: দুটোই সামলে রাখুন</h2>
                    <p>বন্ধুত্বে চিড় ধরার একটা বড় কারণ টাকা। কয়েকটা অভ্যাস সব সহজ রাখে, আর একসঙ্গে সঞ্চয়ও হতে পারে: 15 বছর ধরে মাসে ₹1,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(FRIEND_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>ততটাই ধার দিন যতটা ফেরত না এলেও চলবে, আর ফেরতের তারিখ লিখে ঠিক করে নিন, মেসেজে হলেও।</li>
                        <li>বন্ধু লোন নেওয়ার কথা ভাবলে আগে <a href="/bn/personal-loan-emi-calculator">পার্সোনাল লোন EMI ক্যালকুলেটরে</a> আসল খরচটা দেখে নিতে সাহায্য করুন।</li>
                        <li>সঞ্চয়ের পণ করুন: দুজনেই ছোট একটা SIP শুরু করুন আর প্রতি বন্ধুত্ব দিবসে হিসেব মেলান। অঙ্ক দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>একসঙ্গে বেড়ানো আর বিলের হিসেব রাখুন <a href="/bn/money-hub">ফ্যামিলি মানি অ্যাপে</a>, যাতে কাউকে মনে মনে হিসেব রাখতে না হয়।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Friendship Day in {YEAR}?', f'In India, Friendship Day is usually celebrated on the first Sunday of August, which is Sunday, 1 August {YEAR}. The United Nations International Day of Friendship is on 30 July.'),
               ('How is Friendship Day celebrated in India?', 'Friends exchange messages, cards and friendship bands, meet up, or call old school and college friends. Many people also share wishes on WhatsApp and social media.'),
               ('What is a thoughtful Friendship Day gift?', 'Time together is the best gift. If you want something that lasts, a book, a shared experience, or a nudge to start a small SIP together works well, along with a card from this page.'),
               ('Can I make a Friendship Day card with names?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में फ्रेंडशिप डे कब है?', f'भारत में फ्रेंडशिप डे आमतौर पर अगस्त के पहले रविवार को मनाया जाता है, यानी रविवार, 1 अगस्त {YEAR}। संयुक्त राष्ट्र का अंतरराष्ट्रीय मित्रता दिवस 30 जुलाई को होता है।'),
               ('भारत में फ्रेंडशिप डे कैसे मनाते हैं?', 'दोस्त एक-दूसरे को मैसेज, कार्ड और फ्रेंडशिप बैंड देते हैं, मिलते हैं, या स्कूल-कॉलेज के पुराने दोस्तों को फ़ोन करते हैं। बहुत से लोग व्हाट्सऐप और सोशल मीडिया पर शुभकामनाएं भेजते हैं।'),
               ('फ्रेंडशिप डे पर अच्छा तोहफ़ा क्या है?', 'साथ बिताया समय सबसे अच्छा तोहफ़ा है। कुछ टिकाऊ देना हो तो किताब, साथ में कोई अनुभव, या मिलकर छोटी SIP शुरू करने का वादा, और साथ में इस पेज से बना कार्ड।'),
               ('क्या नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে বন্ধুত্ব দিবস কবে?', f'ভারতে বন্ধুত্ব দিবস সাধারণত আগস্টের প্রথম রবিবার পালিত হয়, অর্থাৎ রবিবার, 1 আগস্ট {YEAR}। রাষ্ট্রসংঘের আন্তর্জাতিক বন্ধুত্ব দিবস 30 জুলাই।'),
               ('ভারতে বন্ধুত্ব দিবস কীভাবে পালন হয়?', 'বন্ধুরা একে অপরকে মেসেজ, কার্ড আর ফ্রেন্ডশিপ ব্যান্ড দেয়, দেখা করে, বা স্কুল-কলেজের পুরনো বন্ধুদের ফোন করে। অনেকে হোয়াটসঅ্যাপ আর সোশ্যাল মিডিয়ায় শুভেচ্ছা পাঠান।'),
               ('বন্ধুত্ব দিবসে ভালো উপহার কী?', 'একসঙ্গে কাটানো সময়ই সেরা উপহার। টেকসই কিছু দিতে চাইলে একটা বই, একসঙ্গে কোনো অভিজ্ঞতা, বা দুজনে মিলে ছোট SIP শুরুর প্রতিজ্ঞা, সঙ্গে এই পাতা থেকে বানানো কার্ড।'),
               ('নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['independence-day'] = dict(
    slug='independence-day-wishes', motif='flag', iso=f'{YEAR}-08-15',
    palettes=[['#c2410c', '#ea580c', '#ffffff', '#bbf7d0'], ['#14532d', '#15803d', '#ffffff', '#fdba74'], ['#1e3a8a', '#1d4ed8', '#ffffff', '#fb923c']],
    name=('Independence Day', 'स्वतंत्रता दिवस', 'স্বাধীনতা দিবস'),
    card=('Happy Independence Day', 'स्वतंत्रता दिवस की हार्दिक शुभकामनाएं', 'স্বাধীনতা দিবসের শুভেচ্ছা'),
    h1=('Independence Day Wishes', 'स्वतंत्रता दिवस की शुभकामनाएं', 'স্বাধীনতা দিবসের শুভেচ্ছা'),
    date=(f"Sunday, 15 August {YEAR}: India's 81st Independence Day", f'रविवार, 15 अगस्त {YEAR}: भारत का 81वां स्वतंत्रता दिवस', f'রবিবার, 15 আগস্ট {YEAR}: ভারতের 81তম স্বাধীনতা দিবস'),
    sections={
        'en': [('Short Independence Day wishes', [
            'Happy Independence Day! May the tricolour fly high and may every Indian have the freedom to dream.',
            'Freedom was earned by many and is kept alive by all of us. Happy Independence Day.',
            'Proud of our past, hopeful for our future. Wishing you a very happy Independence Day.',
            'Saffron for courage, white for peace, green for growth. Happy Independence Day!']),
            ('For family', [
            'To my family: may we always value the freedom our grandparents never took for granted. Happy Independence Day.',
            "Dada-Dadi's stories of 1947 still give me goosebumps. Grateful today and always. Jai Hind.",
            'Flag on the balcony, jalebis on the table, everyone home. Happy Independence Day to my family.']),
            ('For friends', [
            'Here is to the India we will build together: fair, kind and full of chances. Happy Independence Day, friend.',
            'Remember the school flag hoisting and the laddoos after? Happy Independence Day, old friend!',
            'May you have the freedom to choose your path and the courage to walk it. Happy Independence Day.']),
            ('For colleagues and customers', [
            'Happy Independence Day to our team. Every honest day of work adds to the country we are building.',
            'Warm Independence Day wishes to all our customers. Thank you for being part of our journey.',
            'May this Independence Day bring new energy to your work, your business and your plans. Jai Hind.']),
            ('Independence Day WhatsApp status', [
            'Free to dream. Free to build. Proud to be Indian.',
            'One flag, many languages, one heart. Happy Independence Day.',
            'Jai Hind. Today and every day.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'स्वतंत्रता दिवस की हार्दिक शुभकामनाएं! तिरंगा यूं ही ऊंचा लहराए और हर भारतीय को सपने देखने की आज़ादी मिले।',
            'आज़ादी बहुतों के बलिदान से मिली, और इसे हम सब मिलकर संभालते हैं। स्वतंत्रता दिवस मुबारक।',
            'अपने अतीत पर गर्व, अपने भविष्य से उम्मीद। आपको स्वतंत्रता दिवस की ढेर सारी शुभकामनाएं।',
            'केसरिया हिम्मत का, सफ़ेद शांति का, हरा तरक़्क़ी का। जय हिंद!']),
            ('परिवार के लिए', [
            'मेरे परिवार को: जिस आज़ादी की क़द्र हमारे दादा-दादी ने की, हम भी हमेशा करें। स्वतंत्रता दिवस की शुभकामनाएं।',
            'दादाजी से सुनी 1947 की कहानियां आज भी रोंगटे खड़े कर देती हैं। आज और हमेशा आभारी। जय हिंद।',
            'बालकनी में तिरंगा, थाली में जलेबी और घर पर सब साथ। मेरे परिवार को स्वतंत्रता दिवस मुबारक।']),
            ('दोस्तों के लिए', [
            'उस भारत के नाम जिसे हम मिलकर बनाएंगे: न्यायपूर्ण, दयालु और मौक़ों से भरा। स्वतंत्रता दिवस मुबारक, दोस्त।',
            'स्कूल का झंडारोहण और उसके बाद मिलने वाले लड्डू याद हैं? हैप्पी इंडिपेंडेंस डे, पुराने दोस्त!',
            'तुम्हें अपनी राह चुनने की आज़ादी और उस पर चलने की हिम्मत मिले। स्वतंत्रता दिवस की शुभकामनाएं।']),
            ('साथियों और ग्राहकों के लिए', [
            'हमारी टीम को स्वतंत्रता दिवस की शुभकामनाएं। ईमानदारी से किया हर दिन का काम देश को आगे बढ़ाता है।',
            'हमारे सभी ग्राहकों को स्वतंत्रता दिवस की हार्दिक शुभकामनाएं। हमारे सफ़र का हिस्सा बनने के लिए धन्यवाद।',
            'यह स्वतंत्रता दिवस आपके काम, कारोबार और योजनाओं में नई ऊर्जा भर दे। जय हिंद।']),
            ('व्हाट्सऐप स्टेटस', [
            'सपने देखने की आज़ादी, कुछ बनाने की आज़ादी। गर्व है कि भारतीय हूं।',
            'एक झंडा, कई भाषाएं, एक दिल। स्वतंत्रता दिवस मुबारक।',
            'जय हिंद। आज भी, हर दिन।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'স্বাধীনতা দিবসের শুভেচ্ছা! তেরঙা উড়ুক উঁচুতে, আর প্রতিটা ভারতীয় পাক স্বপ্ন দেখার স্বাধীনতা।',
            'বহু মানুষের আত্মত্যাগে এসেছে স্বাধীনতা, আর তাকে বাঁচিয়ে রাখি আমরা সবাই। শুভ স্বাধীনতা দিবস।',
            'অতীত নিয়ে গর্ব, ভবিষ্যৎ নিয়ে আশা। আপনাকে স্বাধীনতা দিবসের অনেক শুভেচ্ছা।',
            'গেরুয়া সাহসের, সাদা শান্তির, সবুজ সমৃদ্ধির। জয় হিন্দ!']),
            ('পরিবারের জন্য', [
            'বাড়ির সবাইকে: দাদু-ঠাকুমা যে স্বাধীনতার মূল্য বুঝতেন, আমরাও যেন বুঝি। স্বাধীনতা দিবসের শুভেচ্ছা।',
            'দাদুর মুখে শোনা 1947-এর গল্প আজও গায়ে কাঁটা দেয়। আজ এবং চিরকাল কৃতজ্ঞ। জয় হিন্দ।',
            'বারান্দায় পতাকা, প্লেটে জিলিপি, আর বাড়িতে সবাই একসঙ্গে। আমার পরিবারকে শুভ স্বাধীনতা দিবস।']),
            ('বন্ধুদের জন্য', [
            'যে ভারত আমরা একসঙ্গে গড়ব, ন্যায্য, সহৃদয় আর সুযোগে ভরা, তার জন্য। শুভ স্বাধীনতা দিবস, বন্ধু।',
            'স্কুলের পতাকা উত্তোলন আর তারপর লাড্ডু মনে আছে? স্বাধীনতা দিবসের শুভেচ্ছা, পুরনো বন্ধু!',
            'নিজের পথ বেছে নেওয়ার স্বাধীনতা আর সেই পথে হাঁটার সাহস পাস। শুভ স্বাধীনতা দিবস।']),
            ('সহকর্মী আর গ্রাহকদের জন্য', [
            'আমাদের টিমকে স্বাধীনতা দিবসের শুভেচ্ছা। সৎভাবে করা প্রতিদিনের কাজই দেশকে এগিয়ে নিয়ে যায়।',
            'আমাদের সব গ্রাহককে স্বাধীনতা দিবসের আন্তরিক শুভেচ্ছা। আমাদের পথচলার সঙ্গী হওয়ার জন্য ধন্যবাদ।',
            'এই স্বাধীনতা দিবস আপনার কাজ, ব্যবসা আর পরিকল্পনায় আনুক নতুন উদ্যম। জয় হিন্দ।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'স্বপ্ন দেখার স্বাধীনতা, গড়ে তোলার স্বাধীনতা। গর্বিত ভারতীয়।',
            'এক পতাকা, অনেক ভাষা, এক হৃদয়। শুভ স্বাধীনতা দিবস।',
            'জয় হিন্দ। আজও, প্রতিদিন।'])],
    },
    money={
        'en': f'''<h2>This Independence Day, plan your financial freedom</h2>
                    <p>Financial freedom means your savings can pay for your life, so work becomes a choice. The FIRE idea (financial independence, retire early) uses a rough rule of thumb: a corpus of about 25 times your yearly expenses. If you spend ₹6 lakh a year, that is about <b>{inr(FIRE_CORPUS)}</b>, before adjusting for inflation. ₹10,000 a month in a SIP for 25 years grows to about <b>{inr(FREEDOM_SIP)}</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>Work out your own target, with inflation, in the <a href="retirement-calculator">retirement calculator</a>.</li>
                        <li>See how far a monthly SIP can take you in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>, and raise it every year with a <a href="step-up-sip-calculator">step-up SIP</a>.</li>
                        <li>Freedom also means no expensive debt: clear credit cards and personal loans first.</li>
                        <li>Keep an emergency fund of a few months of expenses so one bad month does not undo years of saving.</li>
                    </ul>''',
        'hi': f'''<h2>इस स्वतंत्रता दिवस, अपनी आर्थिक आज़ादी की योजना बनाएं</h2>
                    <p>आर्थिक आज़ादी का मतलब है कि आपकी बचत आपका ख़र्च उठा सके, और काम मजबूरी नहीं, पसंद बन जाए। FIRE (फ़ाइनेंशियल इंडिपेंडेंस, रिटायर अर्ली) का एक मोटा नियम है: सालाना ख़र्च का लगभग 25 गुना फ़ंड। अगर आपका सालाना ख़र्च ₹6 लाख है, तो यह लगभग <b>{inr(FIRE_CORPUS)}</b> होता है, महंगाई जोड़े बिना। 25 साल तक हर महीने ₹10,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(FREEDOM_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>महंगाई के साथ अपना लक्ष्य <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> में निकालें।</li>
                        <li>हर महीने की SIP कहां तक ले जाएगी, <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें, और <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP</a> से इसे हर साल बढ़ाएं।</li>
                        <li>आज़ादी का मतलब महंगे क़र्ज़ से छुटकारा भी है: पहले क्रेडिट कार्ड और पर्सनल लोन चुकाएं।</li>
                        <li>कुछ महीनों के ख़र्च जितना इमरजेंसी फ़ंड रखें, ताकि एक बुरा महीना सालों की बचत न बिगाड़ दे।</li>
                    </ul>''',
        'bn': f'''<h2>এই স্বাধীনতা দিবসে আর্থিক স্বাধীনতার পরিকল্পনা করুন</h2>
                    <p>আর্থিক স্বাধীনতা মানে আপনার সঞ্চয় আপনার খরচ চালাতে পারবে, আর কাজ হবে পছন্দের, বাধ্যতার নয়। FIRE (ফিনান্সিয়াল ইন্ডিপেন্ডেন্স, রিটায়ার আর্লি) ভাবনার একটা মোটামুটি নিয়ম: বছরের খরচের প্রায় 25 গুণ তহবিল। বছরে ₹6 লাখ খরচ হলে তা প্রায় <b>{inr(FIRE_CORPUS)}</b>, মূল্যবৃদ্ধি ধরার আগে। 25 বছর ধরে মাসে ₹10,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(FREEDOM_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>মূল্যবৃদ্ধি ধরে নিজের লক্ষ্য বের করুন <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটরে</a>।</li>
                        <li>মাসিক SIP কতদূর নিয়ে যাবে দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>, আর <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP</a> দিয়ে প্রতি বছর বাড়ান।</li>
                        <li>স্বাধীনতা মানে দামি ঋণ থেকে মুক্তিও: আগে ক্রেডিট কার্ড আর পার্সোনাল লোন শোধ করুন।</li>
                        <li>কয়েক মাসের খরচের সমান জরুরি তহবিল রাখুন, যাতে একটা খারাপ মাস বছরের পর বছরের সঞ্চয় নষ্ট না করে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Independence Day in {YEAR}?', f"India's Independence Day is on Sunday, 15 August {YEAR}. It is India's 81st Independence Day, counting from the first one in 1947 (it also marks 80 years of independence)."),
               ('Why is Independence Day celebrated on 15 August?', 'India became independent from British rule on 15 August 1947. Every year the Prime Minister hoists the national flag at the Red Fort in Delhi and addresses the nation, and flag hoistings are held in schools, offices and neighbourhoods across the country.'),
               ('Can I make an Independence Day card with my name?', 'Yes. Use the card maker at the top of this page: add your name or your business name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में स्वतंत्रता दिवस कब है?', f'भारत का स्वतंत्रता दिवस रविवार, 15 अगस्त {YEAR} को है। 1947 के पहले स्वतंत्रता दिवस से गिनें तो यह 81वां स्वतंत्रता दिवस है (आज़ादी के 80 साल भी पूरे होते हैं)।'),
               ('15 अगस्त को स्वतंत्रता दिवस क्यों मनाते हैं?', '15 अगस्त 1947 को भारत ब्रिटिश शासन से आज़ाद हुआ। हर साल प्रधानमंत्री दिल्ली के लाल क़िले पर राष्ट्रीय ध्वज फहराते हैं और देश को संबोधित करते हैं, और देश भर के स्कूलों, दफ़्तरों और मोहल्लों में झंडारोहण होता है।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना या अपने कारोबार का नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে স্বাধীনতা দিবস কবে?', f'ভারতের স্বাধীনতা দিবস রবিবার, 15 আগস্ট {YEAR}। 1947-এর প্রথম স্বাধীনতা দিবস থেকে গুনলে এটি 81তম স্বাধীনতা দিবস (স্বাধীনতার 80 বছরও পূর্ণ হচ্ছে)।'),
               ('15 আগস্ট স্বাধীনতা দিবস কেন?', '15 আগস্ট 1947 ভারত ব্রিটিশ শাসন থেকে স্বাধীন হয়। প্রতি বছর প্রধানমন্ত্রী দিল্লির লালকেল্লায় জাতীয় পতাকা তোলেন ও দেশের উদ্দেশে ভাষণ দেন, আর সারা দেশের স্কুল, অফিস আর পাড়ায় পতাকা উত্তোলন হয়।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের বা ব্যবসার নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['raksha-bandhan'] = dict(
    slug='raksha-bandhan-wishes', motif='rakhi', iso=f'{YEAR}-08-17',
    palettes=[['#9f1239', '#e11d48', '#ffffff', '#fcd34d'], ['#7c2d12', '#ea580c', '#ffffff', '#fef3c7'], ['#4c1d95', '#a21caf', '#ffffff', '#fde68a']],
    name=('Raksha Bandhan', 'रक्षाबंधन', 'রাখি বন্ধন'),
    card=('Happy Raksha Bandhan', 'रक्षाबंधन की हार्दिक शुभकामनाएं', 'শুভ রাখি বন্ধন'),
    h1=('Raksha Bandhan Wishes', 'रक्षाबंधन की शुभकामनाएं', 'রাখি বন্ধনের শুভেচ্ছা'),
    date=(f'Tuesday, 17 August {YEAR} (Shravan Purnima; check your local panchang for the rakhi muhurat)', f'मंगलवार, 17 अगस्त {YEAR} (श्रावण पूर्णिमा; राखी बांधने का मुहूर्त स्थानीय पंचांग में देखें)', f'মঙ্গলবার, 17 আগস্ট {YEAR} (শ্রাবণী পূর্ণিমা, রাখি পূর্ণিমা; সময় পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Raksha Bandhan wishes', [
            'Happy Raksha Bandhan! A thread so thin, a bond so strong.',
            'We fought over the remote and still would for each other. Happy Rakhi!',
            'May this Rakhi bring you good health, big smiles and a sibling who always has your back.',
            'One thread, a lifetime of love, teasing and protection. Happy Raksha Bandhan.']),
            ('For your sister', [
            'Didi, you were my first best friend and my fiercest defender. Happy Raksha Bandhan.',
            'To my little sister: I will always be on your team, even when you steal my snacks. Happy Rakhi!',
            'However far you live, my promise travels with this thread. Happy Raksha Bandhan, sis.',
            'You make every family gathering louder and happier. Thank you for being my sister.']),
            ('For your brother', [
            'Bhaiya, thank you for every lift to school and every secret you kept. Happy Raksha Bandhan.',
            'To my brother: my rakhi comes with love, and a reminder that I still expect my gift.',
            "Miles apart this Rakhi, but my thread and my wishes have already reached you. Happy Raksha Bandhan.",
            "Little brother, you've grown up but you're still my favourite person to annoy. Happy Rakhi!"]),
            ('For cousins and customers', [
            'To all my cousins: summer holidays together made us siblings for life. Happy Raksha Bandhan.',
            'Warm Raksha Bandhan wishes to you and your family. May the bonds that protect you grow stronger.']),
            ('Raksha Bandhan WhatsApp status', [
            'Siblings: partners in crime, protectors for life.',
            'Tied with a thread, held together by love. Happy Raksha Bandhan.',
            'Rakhi on the wrist, sweets in hand, family all around.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'रक्षाबंधन की हार्दिक शुभकामनाएं! धागा कितना नाज़ुक, रिश्ता कितना मज़बूत।',
            'रिमोट के लिए लड़े, पर एक-दूसरे के लिए आज भी लड़ जाएंगे। हैप्पी राखी!',
            'यह राखी आपके लिए अच्छी सेहत, ढेर सारी मुस्कान और हमेशा साथ खड़े भाई-बहन का प्यार लाए।',
            'एक धागा, उम्र भर का प्यार, नोक-झोंक और हिफ़ाज़त। रक्षाबंधन मुबारक।']),
            ('बहन के लिए', [
            'दीदी, तुम मेरी पहली सबसे अच्छी दोस्त थीं और सबसे बड़ी हिमायती। रक्षाबंधन की शुभकामनाएं।',
            'मेरी छोटी बहन को: मैं हमेशा तुम्हारी टीम में हूं, भले तुम मेरा नाश्ता चुरा लो। हैप्पी राखी!',
            'तुम कितनी भी दूर रहो, मेरा वादा इस धागे के साथ तुम तक पहुंचता है। रक्षाबंधन मुबारक, बहना।',
            'तुम्हारी वजह से घर की हर महफ़िल में रौनक़ रहती है। मेरी बहन बनने के लिए शुक्रिया।']),
            ('भाई के लिए', [
            'भैया, स्कूल तक हर बार छोड़ने और मेरा हर राज़ छुपाने के लिए धन्यवाद। रक्षाबंधन की शुभकामनाएं।',
            'मेरे भाई को: राखी के साथ ढेर सारा प्यार, और याद दिला दूं कि तोहफ़े का इंतज़ार है।',
            'इस राखी हम दूर हैं, पर मेरा धागा और मेरी दुआएं तुम तक पहुंच चुकी हैं। रक्षाबंधन मुबारक।',
            'छोटे भाई, तुम बड़े हो गए, पर तंग करने के लिए आज भी तुम ही सबसे पसंदीदा हो। हैप्पी राखी!']),
            ('कज़िन और ग्राहकों के लिए', [
            'मेरे सभी कज़िन को: साथ बिताई गर्मी की छुट्टियों ने हमें उम्र भर के भाई-बहन बना दिया। रक्षाबंधन मुबारक।',
            'आपको और आपके परिवार को रक्षाबंधन की हार्दिक शुभकामनाएं। आपकी हिफ़ाज़त करने वाले रिश्ते और मज़बूत हों।']),
            ('व्हाट्सऐप स्टेटस', [
            'भाई-बहन: शरारत में साथी, ज़िंदगी भर के रक्षक।',
            'धागे से बंधा, प्यार से जुड़ा। रक्षाबंधन मुबारक।',
            'कलाई पर राखी, हाथ में मिठाई, चारों ओर परिवार।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'রাখি বন্ধনের অনেক শুভেচ্ছা! সুতোটা এত সরু, অথচ বাঁধনটা এত শক্ত।',
            'রিমোট নিয়ে কত ঝগড়া করেছি, তবু একে অপরের জন্য আজও লড়ে যাব। শুভ রাখি!',
            'এই রাখি আনুক সুস্বাস্থ্য, অনেক হাসি আর সবসময় পাশে থাকা ভাই-বোনের ভালোবাসা।',
            'একটা সুতো, সারা জীবনের ভালোবাসা, খুনসুটি আর আগলে রাখা। শুভ রাখি বন্ধন।']),
            ('দিদি বা বোনের জন্য', [
            'দিদি, তুই ছিলি আমার প্রথম প্রাণের বন্ধু আর সবচেয়ে বড় রক্ষাকবচ। শুভ রাখি বন্ধন।',
            'আমার ছোট বোনকে: আমি সবসময় তোর দলে, তুই আমার খাবার চুরি করলেও। শুভ রাখি!',
            'তুই যত দূরেই থাকিস, আমার কথা এই সুতোর সঙ্গে তোর কাছে পৌঁছে যায়। রাখির শুভেচ্ছা, বোন।',
            'তোর জন্যই বাড়ির প্রতিটা আড্ডা জমে ওঠে। আমার বোন হওয়ার জন্য ধন্যবাদ।']),
            ('দাদা বা ভাইয়ের জন্য', [
            'দাদা, প্রতিদিন স্কুলে পৌঁছে দেওয়া আর আমার সব গোপন কথা লুকিয়ে রাখার জন্য ধন্যবাদ। শুভ রাখি বন্ধন।',
            'আমার ভাইকে: রাখির সঙ্গে অনেক ভালোবাসা, আর মনে করিয়ে দিই, উপহারের অপেক্ষায় আছি।',
            'এবারের রাখিতে আমরা দূরে, কিন্তু আমার সুতো আর আশীর্বাদ তোর কাছে পৌঁছে গেছে। শুভ রাখি।',
            'ছোট ভাই, তুই বড় হয়ে গেছিস, তবু জ্বালাতন করার জন্য আজও তুই-ই সেরা। শুভ রাখি!']),
            ('তুতো ভাইবোন আর গ্রাহকদের জন্য', [
            'আমার সব তুতো ভাইবোনকে: একসঙ্গে কাটানো গরমের ছুটিগুলো আমাদের সারা জীবনের ভাইবোন বানিয়ে দিয়েছে। শুভ রাখি।',
            'আপনাকে ও আপনার পরিবারকে রাখি বন্ধনের আন্তরিক শুভেচ্ছা। যে বাঁধন আপনাদের আগলে রাখে, তা আরও শক্ত হোক।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ভাইবোন: দুষ্টুমির সঙ্গী, সারা জীবনের রক্ষাকবচ।',
            'সুতোয় বাঁধা, ভালোবাসায় জোড়া। শুভ রাখি বন্ধন।',
            'হাতে রাখি, মুখে মিষ্টি, চারপাশে পরিবার।'])],
    },
    money={
        'en': f'''<h2>This Rakhi, give a gift that grows</h2>
                    <p>Chocolates last a day. A SIP or RD started in your sibling's name keeps growing. ₹2,000 a month in a SIP for 10 years grows to about <b>{inr(RAKHI_SIP)}</b> at an assumed 12% a year (returns are not guaranteed). Some ideas:</p>
                    <ul>
                        <li>Start a monthly SIP for your sister or brother and hand over the statement on Rakhi. Try amounts in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Prefer a fixed, low-risk option? A <a href="rd-calculator">recurring deposit</a> shows exactly what it will be worth at maturity.</li>
                        <li>Saving for a sibling's goal, like higher studies or a wedding? Find the monthly amount in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>For a young niece under 10, see what a <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi account</a> can build.</li>
                    </ul>''',
        'hi': f'''<h2>इस राखी, ऐसा तोहफ़ा दें जो बढ़ता रहे</h2>
                    <p>चॉकलेट एक दिन चलती है, भाई या बहन के नाम पर शुरू की गई SIP या RD बढ़ती रहती है। 10 साल तक हर महीने ₹2,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(RAKHI_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)। कुछ सुझाव:</p>
                    <ul>
                        <li>बहन या भाई के लिए हर महीने की SIP शुरू करें और राखी पर उसका स्टेटमेंट दें। रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                        <li>तय और कम जोखिम वाला विकल्प चाहिए? <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> साफ़ बताता है कि मैच्योरिटी पर कितना मिलेगा।</li>
                        <li>भाई-बहन की पढ़ाई या शादी जैसे लक्ष्य के लिए बचत? महीने की रकम <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में निकालें।</li>
                        <li>10 साल से छोटी भतीजी या भांजी के लिए देखें <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि खाता</a> कितना बना सकता है।</li>
                    </ul>''',
        'bn': f'''<h2>এই রাখিতে এমন উপহার দিন যা বাড়তেই থাকে</h2>
                    <p>চকোলেট এক দিনেই শেষ, ভাই বা বোনের নামে শুরু করা SIP বা RD বাড়তে থাকে। 10 বছর ধরে মাসে ₹2,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(RAKHI_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)। কয়েকটা ভাবনা:</p>
                    <ul>
                        <li>বোন বা ভাইয়ের জন্য মাসিক SIP শুরু করুন, রাখির দিন তার স্টেটমেন্ট হাতে দিন। অঙ্ক দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>নির্দিষ্ট আর কম ঝুঁকির কিছু চান? <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> পরিষ্কার দেখায় মেয়াদ শেষে কত পাবেন।</li>
                        <li>ভাইবোনের পড়াশোনা বা বিয়ের মতো লক্ষ্যের জন্য সঞ্চয়? মাসে কত লাগবে দেখুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                        <li>10 বছরের কম বয়সী ভাইঝি বা বোনঝির জন্য দেখুন <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি অ্যাকাউন্ট</a> কত গড়তে পারে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Raksha Bandhan in {YEAR}?', f'Raksha Bandhan is on Tuesday, 17 August {YEAR}, on Shravan Purnima (the full moon of Shravan). The best time to tie the rakhi depends on your city; check a local panchang for the muhurat.'),
               ('Why is Raksha Bandhan celebrated?', 'A sister ties a rakhi on her brother\'s wrist and prays for his well-being, and he promises to stand by her. Today many people also tie rakhis between sisters, cousins and close friends. In 1905 Rabindranath Tagore used rakhi to bring Hindus and Muslims together against the partition of Bengal.'),
               ('What is a good Raksha Bandhan gift?', 'Something that lasts beyond the day: a SIP or recurring deposit in your sibling\'s name, a book, or a course they want to take, with a card made on this page.'),
               ('Can I make a Rakhi card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में रक्षाबंधन कब है?', f'रक्षाबंधन मंगलवार, 17 अगस्त {YEAR} को श्रावण पूर्णिमा पर है। राखी बांधने का सबसे अच्छा समय शहर के हिसाब से बदलता है, इसलिए मुहूर्त स्थानीय पंचांग में देख लें।'),
               ('रक्षाबंधन क्यों मनाया जाता है?', 'बहन भाई की कलाई पर राखी बांधकर उसकी सलामती की दुआ करती है, और भाई हमेशा साथ देने का वादा करता है। आजकल बहनें आपस में, कज़िन और क़रीबी दोस्त भी राखी बांधते हैं।'),
               ('रक्षाबंधन पर अच्छा तोहफ़ा क्या है?', 'जो एक दिन से ज़्यादा चले: भाई या बहन के नाम पर SIP या रेकरिंग डिपॉज़िट, कोई किताब, या कोई कोर्स जो वे करना चाहें, साथ में इस पेज से बना कार्ड।'),
               ('क्या अपने नाम वाला राखी कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে রাখি বন্ধন কবে?', f'রাখি বন্ধন মঙ্গলবার, 17 আগস্ট {YEAR}, শ্রাবণী পূর্ণিমায় (রাখি পূর্ণিমা)। রাখি পরানোর সেরা সময় শহরভেদে আলাদা, তাই পঞ্জিকা দেখে নিন।'),
               ('রাখি বন্ধন কেন পালন করা হয়?', 'বোন ভাইয়ের হাতে রাখি পরিয়ে তার মঙ্গল কামনা করে, আর ভাই সবসময় পাশে থাকার কথা দেয়। এখন বোনেরা নিজেদের মধ্যে, তুতো ভাইবোন আর কাছের বন্ধুরাও রাখি পরায়। 1905 সালে বঙ্গভঙ্গের বিরুদ্ধে হিন্দু-মুসলমানকে এক করতে রবীন্দ্রনাথ ঠাকুর রাখি বন্ধন উৎসব করেছিলেন।'),
               ('রাখিতে ভালো উপহার কী?', 'যা এক দিনের বেশি টেকে: ভাই বা বোনের নামে SIP বা রেকারিং ডিপোজিট, একটা বই, বা তার পছন্দের কোনো কোর্স, সঙ্গে এই পাতা থেকে বানানো কার্ড।'),
               ('নিজের নাম দিয়ে রাখির কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['janmashtami'] = dict(
    slug='janmashtami-wishes', motif='moon', iso=f'{YEAR}-08-25',
    palettes=[['#1e3a8a', '#4338ca', '#ffffff', '#fcd34d'], ['#0c4a6e', '#0e7490', '#ffffff', '#fde68a'], ['#312e81', '#6b21a8', '#ffffff', '#facc15']],
    name=('Janmashtami', 'जन्माष्टमी', 'জন্মাষ্টমী'),
    card=('Happy Janmashtami', 'जन्माष्टमी की हार्दिक शुभकामनाएं', 'শুভ জন্মাষ্টমী'),
    h1=('Janmashtami Wishes', 'जन्माष्टमी की शुभकामनाएं', 'জন্মাষ্টমীর শুভেচ্ছা'),
    date=(f'Wednesday, 25 August {YEAR} (some calendars and traditions mark it on Tuesday, 24 August; check your local panchang)', f'बुधवार, 25 अगस्त {YEAR} (कुछ पंचांगों और परंपराओं में मंगलवार, 24 अगस्त; स्थानीय पंचांग देखें)', f'বুধবার, 25 আগস্ট {YEAR} (কিছু পঞ্জিকা ও সম্প্রদায়ে মঙ্গলবার, 24 আগস্ট; স্থানীয় পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Janmashtami wishes', [
            'Happy Janmashtami! May Kanha fill your home with joy, music and plenty of makhan.',
            "May the flute of Krishna bring peace to your heart. Happy Janmashtami.",
            'Midnight bells, a little cradle and a house full of devotion. Wishing you a blessed Janmashtami.',
            'Hare Krishna! May the Lord guide your every step. Happy Krishna Janmashtami.']),
            ('For family', [
            'May Bal Gopal bless our family with good health, love and laughter. Happy Janmashtami.',
            'Maa, your midnight aarti and homemade prasad are the heart of Janmashtami for me. Love you.',
            "To my little Kanha at home: dress up, steal the butter, and keep making us smile. Happy Janmashtami!"]),
            ('For friends', [
            'Wishing you a Janmashtami as sweet as makhan-mishri and as joyful as the Dahi Handi crowd.',
            'May Krishna give you the wisdom to choose well and the calm to face anything. Happy Janmashtami, friend.',
            'Fasting today, feasting at midnight. Happy Janmashtami to my partner in prasad!']),
            ('For colleagues and customers', [
            'Warm Janmashtami wishes to you and your family. May this festival bring peace and prosperity.',
            'Happy Janmashtami from all of us. May Shri Krishna bless your home and your work.',
            'Wishing our customers and partners a joyful Janmashtami and a year of good decisions.']),
            ('Janmashtami WhatsApp status', [
            'Radhe Radhe. Happy Janmashtami.',
            'Do your duty, leave the rest to Him.',
            'Makhan, mishri and midnight bhajans. Jai Shri Krishna!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'जन्माष्टमी की हार्दिक शुभकामनाएं! कान्हा आपके घर को ख़ुशियों, संगीत और ढेर सारे माखन से भर दें।',
            'कृष्ण की बांसुरी आपके मन में शांति भर दे। जन्माष्टमी की शुभकामनाएं।',
            'आधी रात की घंटियां, छोटा-सा पालना और भक्ति से भरा घर। आपको पावन जन्माष्टमी मुबारक।',
            'हरे कृष्ण! प्रभु आपके हर क़दम पर राह दिखाएं। श्री कृष्ण जन्माष्टमी की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'बाल गोपाल हमारे परिवार को अच्छी सेहत, प्यार और हंसी का आशीर्वाद दें। जन्माष्टमी की शुभकामनाएं।',
            'मां, आपकी आधी रात की आरती और घर का बना प्रसाद ही मेरे लिए जन्माष्टमी है।',
            'घर के छोटे कान्हा को: सजो-संवरो, माखन चुराओ और यूं ही हमें हंसाते रहो। हैप्पी जन्माष्टमी!']),
            ('दोस्तों के लिए', [
            'तुम्हारी जन्माष्टमी माखन-मिश्री जितनी मीठी और दही हांडी की भीड़ जितनी जोशीली हो।',
            'कृष्ण तुम्हें सही चुनने की समझ और हर हाल में शांत रहने की ताक़त दें। जन्माष्टमी मुबारक, दोस्त।',
            'दिन भर व्रत, आधी रात को दावत। प्रसाद के मेरे साथी को जन्माष्टमी की शुभकामनाएं!']),
            ('साथियों और ग्राहकों के लिए', [
            'आपको और आपके परिवार को जन्माष्टमी की हार्दिक शुभकामनाएं। यह पर्व सुख-शांति और समृद्धि लाए।',
            'हम सबकी ओर से जन्माष्टमी की शुभकामनाएं। श्री कृष्ण आपके घर और काम पर कृपा बनाए रखें।',
            'हमारे ग्राहकों और साझेदारों को आनंदमय जन्माष्टमी और सही फ़ैसलों से भरे साल की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'राधे राधे। जन्माष्टमी की शुभकामनाएं।',
            'कर्म करो, बाक़ी उन पर छोड़ दो।',
            'माखन, मिश्री और आधी रात के भजन। जय श्री कृष्ण!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ জন্মাষ্টমী! কানাই আপনার ঘর ভরিয়ে দিন আনন্দ, সুর আর অনেকখানি মাখনে।',
            'কৃষ্ণের বাঁশির সুর আপনার মনে শান্তি আনুক। জন্মাষ্টমীর শুভেচ্ছা।',
            'মাঝরাতের ঘণ্টা, ছোট্ট দোলনা আর ভক্তিতে ভরা ঘর। আপনাকে জন্মাষ্টমীর আন্তরিক শুভেচ্ছা।',
            'হরে কৃষ্ণ! প্রভু আপনার প্রতিটা পদক্ষেপে পথ দেখান। শুভ শ্রীকৃষ্ণ জন্মাষ্টমী।']),
            ('পরিবারের জন্য', [
            'গোপাল আমাদের পরিবারকে সুস্বাস্থ্য, ভালোবাসা আর হাসিতে ভরিয়ে রাখুন। শুভ জন্মাষ্টমী।',
            'মা, তোমার মাঝরাতের পুজো আর হাতে বানানো তালের বড়াই আমার কাছে জন্মাষ্টমী।',
            'বাড়ির ছোট্ট গোপালকে: সাজো, মাখন চুরি করো, আর এভাবেই আমাদের হাসিয়ে রাখো। শুভ জন্মাষ্টমী!']),
            ('বন্ধুদের জন্য', [
            'তোর জন্মাষ্টমী হোক মাখন-মিছরির মতো মিষ্টি আর তালের বড়ার মতো মনভরানো।',
            'কৃষ্ণ তোকে দিন ঠিক বেছে নেওয়ার বুদ্ধি আর সব অবস্থায় শান্ত থাকার জোর। শুভ জন্মাষ্টমী, বন্ধু।',
            'সারা দিন উপোস, মাঝরাতে ভোজ। প্রসাদের সঙ্গীকে জন্মাষ্টমীর শুভেচ্ছা!']),
            ('সহকর্মী আর গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে জন্মাষ্টমীর আন্তরিক শুভেচ্ছা। এই উৎসব আনুক শান্তি আর সমৃদ্ধি।',
            'আমাদের সবার পক্ষ থেকে শুভ জন্মাষ্টমী। শ্রীকৃষ্ণ আপনার ঘর আর কাজে কৃপা রাখুন।',
            'আমাদের গ্রাহক ও সহযোগীদের আনন্দময় জন্মাষ্টমী আর সঠিক সিদ্ধান্তে ভরা বছরের শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'রাধে রাধে। শুভ জন্মাষ্টমী।',
            'কর্ম করে যাও, বাকিটা তাঁর হাতে ছেড়ে দাও।',
            'মাখন, মিছরি আর মাঝরাতের কীর্তন। জয় শ্রীকৃষ্ণ!'])],
    },
    money={
        'en': '''<h2>Krishna's lesson for your money: act, and don't chase the result every day</h2>
                    <p>The Gita's idea of doing your work without being anxious about the outcome fits long-term investing well. Set up a sensible plan, keep going, and don't check your portfolio every morning.</p>
                    <ul>
                        <li>Automate a monthly SIP so investing happens without daily decisions. See what it can grow to in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Markets go up and down. Stopping a SIP in a fall often hurts more than the fall itself.</li>
                        <li>Keep safe money for near-term needs in a <a href="fixed-deposit-fd-calculator">fixed deposit</a> or <a href="rd-calculator">RD</a>, and long-term money in equity.</li>
                        <li>Review once a year, not once a day. Raise your SIP when your income rises with a <a href="step-up-sip-calculator">step-up SIP</a>.</li>
                    </ul>''',
        'hi': '''<h2>पैसे के लिए कृष्ण की सीख: कर्म करें, नतीजे के पीछे रोज़ न भागें</h2>
                    <p>गीता का विचार, कि काम करते रहें और नतीजे की चिंता में न डूबें, लंबे समय के निवेश पर बिल्कुल सही बैठता है। एक समझदार योजना बनाएं, उस पर टिके रहें, और हर सुबह पोर्टफ़ोलियो न देखें।</p>
                    <ul>
                        <li>हर महीने की SIP ऑटोमैटिक करें, ताकि निवेश के लिए रोज़ फ़ैसला न करना पड़े। यह कितनी बढ़ सकती है, <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में देखें।</li>
                        <li>बाज़ार ऊपर-नीचे होता है। गिरावट में SIP रोकना अक्सर गिरावट से ज़्यादा नुक़सान करता है।</li>
                        <li>जल्दी काम आने वाला पैसा <a href="/hi/fixed-deposit-fd-calculator">फ़िक्स्ड डिपॉज़िट</a> या <a href="/hi/rd-calculator">RD</a> में रखें, और लंबे समय का पैसा इक्विटी में।</li>
                        <li>रोज़ नहीं, साल में एक बार समीक्षा करें। आमदनी बढ़े तो <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP</a> से निवेश भी बढ़ाएं।</li>
                    </ul>''',
        'bn': '''<h2>টাকার ব্যাপারে কৃষ্ণের শিক্ষা: কাজ করে যান, রোজ ফলের পেছনে ছুটবেন না</h2>
                    <p>গীতার ভাবনা, কাজ করে যাও আর ফলের চিন্তায় অস্থির হয়ো না, দীর্ঘমেয়াদি বিনিয়োগে একদম খাটে। একটা বুদ্ধিমান পরিকল্পনা করুন, তাতে লেগে থাকুন, আর রোজ সকালে পোর্টফোলিও দেখবেন না।</p>
                    <ul>
                        <li>মাসিক SIP অটোমেটিক করে দিন, যাতে বিনিয়োগের জন্য রোজ সিদ্ধান্ত নিতে না হয়। কত বাড়তে পারে দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>বাজার ওঠানামা করে। পতনের সময় SIP বন্ধ করলে প্রায়ই পতনের চেয়ে বেশি ক্ষতি হয়।</li>
                        <li>কাছাকাছি সময়ের দরকারের টাকা রাখুন <a href="/bn/fixed-deposit-fd-calculator">ফিক্সড ডিপোজিট</a> বা <a href="/bn/rd-calculator">RD</a>-তে, আর দীর্ঘমেয়াদি টাকা ইক্যুইটিতে।</li>
                        <li>রোজ নয়, বছরে একবার হিসেব দেখুন। আয় বাড়লে <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP</a> দিয়ে বিনিয়োগও বাড়ান।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Janmashtami in {YEAR}?', f'Krishna Janmashtami is on Wednesday, 25 August {YEAR}, according to most panchangs for New Delhi. Some calendars and traditions mark it on Tuesday, 24 August, and the date can differ between Smarta and Vaishnava communities, so check your local panchang or temple.'),
               ('Why is Janmashtami celebrated?', 'Janmashtami celebrates the birth of Lord Krishna on the Ashtami (eighth day) of the dark fortnight. Devotees fast, sing bhajans, decorate a cradle for Bal Gopal and hold puja at midnight, the time Krishna is believed to have been born. In Maharashtra, Dahi Handi is celebrated the next day.'),
               ('Can I make a Janmashtami card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में जन्माष्टमी कब है?', f'नई दिल्ली के ज़्यादातर पंचांगों के अनुसार श्री कृष्ण जन्माष्टमी बुधवार, 25 अगस्त {YEAR} को है। कुछ पंचांगों और परंपराओं में यह मंगलवार, 24 अगस्त को है, और स्मार्त व वैष्णव संप्रदायों की तारीख़ अलग हो सकती है, इसलिए स्थानीय पंचांग या मंदिर से पता कर लें।'),
               ('जन्माष्टमी क्यों मनाई जाती है?', 'जन्माष्टमी भगवान कृष्ण के जन्म का उत्सव है, जो कृष्ण पक्ष की अष्टमी को मनाया जाता है। भक्त व्रत रखते हैं, भजन गाते हैं, बाल गोपाल का पालना सजाते हैं और आधी रात को पूजा करते हैं, क्योंकि माना जाता है कि कृष्ण का जन्म आधी रात को हुआ था। महाराष्ट्र में अगले दिन दही हांडी मनाई जाती है।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে জন্মাষ্টমী কবে?', f'নয়াদিল্লির বেশিরভাগ পঞ্জিকা অনুযায়ী শ্রীকৃষ্ণ জন্মাষ্টমী বুধবার, 25 আগস্ট {YEAR}। কিছু পঞ্জিকা ও সম্প্রদায়ে এটি মঙ্গলবার, 24 আগস্ট, আর স্মার্ত ও বৈষ্ণবদের দিন আলাদা হতে পারে; তাই স্থানীয় পঞ্জিকা বা মন্দির থেকে জেনে নিন।'),
               ('জন্মাষ্টমী কেন পালন করা হয়?', 'জন্মাষ্টমী শ্রীকৃষ্ণের জন্মোৎসব, কৃষ্ণপক্ষের অষ্টমী তিথিতে। ভক্তরা উপোস করেন, কীর্তন করেন, গোপালের দোলনা সাজান আর মাঝরাতে পুজো করেন, কারণ বিশ্বাস করা হয় কৃষ্ণ মাঝরাতে জন্মেছিলেন। বাংলায় এই সময় তালের বড়া বানানোর চল আছে।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['ganesh-chaturthi'] = dict(
    slug='ganesh-chaturthi-wishes', motif='lotus', iso=f'{YEAR}-09-04',
    palettes=[['#9a3412', '#ea580c', '#ffffff', '#fde047'], ['#991b1b', '#dc2626', '#ffffff', '#fcd34d'], ['#713f12', '#b45309', '#ffffff', '#fef3c7']],
    name=('Ganesh Chaturthi', 'गणेश चतुर्थी', 'গণেশ চতুর্থী'),
    card=('Happy Ganesh Chaturthi', 'गणेश चतुर्थी की हार्दिक शुभकामनाएं', 'শুভ গণেশ চতুর্থী'),
    h1=('Ganesh Chaturthi Wishes', 'गणेश चतुर्थी की शुभकामनाएं', 'গণেশ চতুর্থীর শুভেচ্ছা'),
    date=(f'Saturday, 4 September {YEAR} (Chaturthi tithi starts on the afternoon of 3 September; some calendars list 3 September)', f'शनिवार, 4 सितंबर {YEAR} (चतुर्थी तिथि 3 सितंबर की दोपहर से; कुछ पंचांगों में 3 सितंबर)', f'শনিবার, 4 সেপ্টেম্বর {YEAR} (চতুর্থী তিথি শুরু 3 সেপ্টেম্বর দুপুরে; কিছু পঞ্জিকায় 3 সেপ্টেম্বর)'),
    sections={
        'en': [('Short Ganesh Chaturthi wishes', [
            'Ganpati Bappa Morya! May Bappa remove every obstacle from your path. Happy Ganesh Chaturthi.',
            'May Lord Ganesha bring wisdom, good health and shubh labh to your home.',
            'Modaks on the plate, dhol in the street and Bappa at home. Happy Ganesh Chaturthi!',
            'A new beginning with Bappa\'s blessings. Wishing you a joyful Ganeshotsav.']),
            ('For family', [
            'May Bappa keep our family together, healthy and laughing, this year and always. Ganpati Bappa Morya!',
            'Aai, your ukadiche modak make our Ganpati the best in the building. Happy Ganesh Chaturthi.',
            'Welcoming Bappa home again. May he stay in our hearts long after visarjan.']),
            ('For friends', [
            'May your exams, interviews and new ventures all start with Bappa\'s blessing. Happy Ganesh Chaturthi!',
            "See you at the pandal! Save me a modak. Ganpati Bappa Morya!",
            'Wishing you a Ganeshotsav full of music, friends and sweet modaks.']),
            ('For colleagues, customers and business', [
            'May Lord Ganesha, the remover of obstacles, bless your business with growth and shubh labh.',
            'Warm Ganesh Chaturthi wishes to all our customers. Thank you for your trust; may this be a year of new beginnings.',
            'Happy Ganesh Chaturthi to our team. May Bappa bless every new project we start.']),
            ('Ganesh Chaturthi WhatsApp status', [
            'Ganpati Bappa Morya, Mangal Murti Morya!',
            'New beginnings start with Bappa.',
            'Modak in hand, Bappa in the heart.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'गणपति बप्पा मोरया! बप्पा आपकी राह की हर बाधा दूर करें। गणेश चतुर्थी की शुभकामनाएं।',
            'भगवान गणेश आपके घर बुद्धि, अच्छी सेहत और शुभ-लाभ लाएं।',
            'थाली में मोदक, गली में ढोल और घर में बप्पा। गणेश चतुर्थी मुबारक!',
            'बप्पा के आशीर्वाद के साथ नई शुरुआत। आपको आनंदमय गणेशोत्सव की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'बप्पा हमारे परिवार को इस साल और हमेशा साथ, स्वस्थ और हंसता-खेलता रखें। गणपति बप्पा मोरया!',
            'मां, आपके हाथ के मोदक की वजह से हमारे गणपति पूरे मोहल्ले में सबसे ख़ास होते हैं।',
            'बप्पा का फिर से घर में स्वागत। विसर्जन के बाद भी वे हमारे दिल में बसे रहें।']),
            ('दोस्तों के लिए', [
            'तुम्हारी परीक्षा, इंटरव्यू और हर नई शुरुआत बप्पा के आशीर्वाद से हो। गणेश चतुर्थी की शुभकामनाएं!',
            'पंडाल में मिलते हैं! मेरे लिए एक मोदक बचाकर रखना। गणपति बप्पा मोरया!',
            'संगीत, दोस्तों और मीठे मोदकों से भरे गणेशोत्सव की शुभकामनाएं।']),
            ('साथियों, ग्राहकों और कारोबार के लिए', [
            'विघ्नहर्ता गणेश आपके कारोबार को तरक़्क़ी और शुभ-लाभ का आशीर्वाद दें।',
            'हमारे सभी ग्राहकों को गणेश चतुर्थी की हार्दिक शुभकामनाएं। आपके भरोसे के लिए धन्यवाद; यह साल नई शुरुआतों का हो।',
            'हमारी टीम को गणेश चतुर्थी मुबारक। बप्पा हमारे हर नए प्रोजेक्ट पर कृपा करें।']),
            ('व्हाट्सऐप स्टेटस', [
            'गणपति बप्पा मोरया, मंगल मूर्ति मोरया!',
            'हर नई शुरुआत बप्पा के नाम से।',
            'हाथ में मोदक, दिल में बप्पा।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'গণপতি বাপ্পা মোরিয়া! বাপ্পা আপনার পথের সব বাধা দূর করুন। গণেশ চতুর্থীর শুভেচ্ছা।',
            'সিদ্ধিদাতা গণেশ আপনার ঘরে আনুন বুদ্ধি, সুস্বাস্থ্য আর শুভ লাভ।',
            'প্লেটে মোদক, রাস্তায় ঢাক আর ঘরে বাপ্পা। শুভ গণেশ চতুর্থী!',
            'বাপ্পার আশীর্বাদে নতুন শুরু। আপনাকে আনন্দময় গণেশোৎসবের শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'বাপ্পা আমাদের পরিবারকে এ বছর আর চিরকাল একসঙ্গে, সুস্থ আর হাসিখুশি রাখুন। গণপতি বাপ্পা মোরিয়া!',
            'মা, তোমার হাতের মিষ্টিতেই আমাদের গণেশ পুজো পাড়ার সেরা হয়। শুভ গণেশ চতুর্থী।',
            'বাপ্পাকে আবার ঘরে স্বাগত। বিসর্জনের পরেও তিনি থাকুন আমাদের মনে।']),
            ('বন্ধুদের জন্য', [
            'তোর পরীক্ষা, ইন্টারভিউ আর প্রতিটা নতুন শুরু হোক বাপ্পার আশীর্বাদে। শুভ গণেশ চতুর্থী!',
            'প্যান্ডেলে দেখা হচ্ছে! আমার জন্য একটা মোদক রেখে দিস। গণপতি বাপ্পা মোরিয়া!',
            'গান, বন্ধু আর মিষ্টি মোদকে ভরা গণেশোৎসবের শুভেচ্ছা।']),
            ('সহকর্মী, গ্রাহক আর ব্যবসার জন্য', [
            'বিঘ্নহর্তা গণেশ আপনার ব্যবসায় আনুন উন্নতি আর শুভ লাভ।',
            'আমাদের সব গ্রাহককে গণেশ চতুর্থীর আন্তরিক শুভেচ্ছা। ভরসার জন্য ধন্যবাদ; এই বছর হোক নতুন শুরুর।',
            'আমাদের টিমকে শুভ গণেশ চতুর্থী। বাপ্পা আমাদের প্রতিটা নতুন কাজে কৃপা করুন।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'গণপতি বাপ্পা মোরিয়া, মঙ্গলমূর্তি মোরিয়া!',
            'প্রতিটা নতুন শুরু বাপ্পার নামে।',
            'হাতে মোদক, মনে বাপ্পা।'])],
    },
    money={
        'en': f'''<h2>Shubh labh, the planned way: start one money goal this Ganeshotsav</h2>
                    <p>Ganesha is worshipped before every new beginning. Make this festival the start of one clear goal with a deadline. For example, to build ₹5 lakh in 5 years you would need a SIP of about <b>{inr(GOAL_SIP)}</b> a month at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>Pick one goal (a bike, a course, a down payment), put a number and a date on it, and find the monthly amount in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li>For goals less than three years away, a <a href="rd-calculator">recurring deposit</a> or <a href="fixed-deposit-fd-calculator">FD</a> is usually safer than equity.</li>
                        <li>Remember that prices rise: check what your goal will cost later with the <a href="inflation-calculator-india">inflation calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>योजना वाला शुभ-लाभ: इस गणेशोत्सव एक लक्ष्य शुरू करें</h2>
                    <p>हर नई शुरुआत से पहले गणेश जी की पूजा होती है। इस त्योहार को एक साफ़ लक्ष्य और तय तारीख़ की शुरुआत बनाएं। जैसे, 5 साल में ₹5 लाख जोड़ने के लिए अनुमानित 12% सालाना पर हर महीने लगभग <b>{inr(GOAL_SIP)}</b> की SIP चाहिए (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>एक लक्ष्य चुनें (बाइक, कोई कोर्स, घर का डाउन पेमेंट), उसकी रकम और तारीख़ तय करें, और महीने की रकम <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में निकालें।</li>
                        <li>तीन साल से कम दूर के लक्ष्य के लिए <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> या <a href="/hi/fixed-deposit-fd-calculator">FD</a> आमतौर पर इक्विटी से ज़्यादा सुरक्षित है।</li>
                        <li>क़ीमतें बढ़ती हैं: आपका लक्ष्य आगे कितने का होगा, <a href="/hi/inflation-calculator-india">महंगाई कैलकुलेटर</a> में देखें।</li>
                    </ul>''',
        'bn': f'''<h2>পরিকল্পনা করে শুভ লাভ: এই গণেশোৎসবে একটা লক্ষ্য শুরু করুন</h2>
                    <p>প্রতিটা নতুন শুরুর আগে গণেশের পুজো হয়। এই উৎসবকে একটা স্পষ্ট লক্ষ্য আর নির্দিষ্ট তারিখের শুরু করে তুলুন। যেমন, 5 বছরে ₹5 লাখ জমাতে আনুমানিক বছরে 12% রিটার্নে মাসে প্রায় <b>{inr(GOAL_SIP)}</b>-এর SIP লাগবে (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>একটা লক্ষ্য বাছুন (বাইক, কোনো কোর্স, বাড়ির ডাউন পেমেন্ট), তার অঙ্ক আর তারিখ ঠিক করুন, আর মাসে কত লাগবে দেখুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                        <li>তিন বছরের কম দূরের লক্ষ্যের জন্য <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> বা <a href="/bn/fixed-deposit-fd-calculator">FD</a> সাধারণত ইক্যুইটির চেয়ে নিরাপদ।</li>
                        <li>দাম বাড়ে: ভবিষ্যতে আপনার লক্ষ্যের খরচ কত হবে দেখুন <a href="/bn/inflation-calculator-india">মূল্যবৃদ্ধি ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Ganesh Chaturthi in {YEAR}?', f'Ganesh Chaturthi is on Saturday, 4 September {YEAR}, according to most panchangs for New Delhi. The Chaturthi tithi begins on the afternoon of 3 September, so a few calendars list 3 September; check your local panchang for the puja muhurat.'),
               ('Why is Ganesh Chaturthi celebrated?', 'It celebrates the birth of Lord Ganesha on the Chaturthi of the bright fortnight of Bhadrapada. Families and communities install Ganesha idols, offer modaks and prayers, and immerse the idols after one and a half, three, five, seven or ten days, ending on Anant Chaturdashi. Lokmanya Tilak popularised the public festival in the 1890s.'),
               ('How can I celebrate an eco-friendly Ganeshotsav?', 'Choose a clay (shadu) idol, use flowers and cloth instead of plastic and thermocol, and immerse the idol at home in a bucket or in an artificial tank set up by your city.'),
               ('Can I make a Ganesh Chaturthi card with my name?', 'Yes. Use the card maker at the top of this page: add your name or business name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में गणेश चतुर्थी कब है?', f'नई दिल्ली के ज़्यादातर पंचांगों के अनुसार गणेश चतुर्थी शनिवार, 4 सितंबर {YEAR} को है। चतुर्थी तिथि 3 सितंबर की दोपहर से शुरू होती है, इसलिए कुछ कैलेंडर 3 सितंबर बताते हैं; पूजा मुहूर्त स्थानीय पंचांग में देखें।'),
               ('गणेश चतुर्थी क्यों मनाई जाती है?', 'भाद्रपद शुक्ल चतुर्थी को भगवान गणेश के जन्म का उत्सव मनाया जाता है। परिवार और मंडल गणेश प्रतिमा स्थापित करते हैं, मोदक और प्रार्थना चढ़ाते हैं, और डेढ़, तीन, पांच, सात या दस दिन बाद विसर्जन करते हैं, जो अनंत चतुर्दशी पर पूरा होता है। लोकमान्य तिलक ने 1890 के दशक में सार्वजनिक गणेशोत्सव को लोकप्रिय बनाया।'),
               ('इको-फ़्रेंडली गणेशोत्सव कैसे मनाएं?', 'मिट्टी (शाडू) की मूर्ति लें, प्लास्टिक और थर्मोकोल की जगह फूल और कपड़े से सजाएं, और विसर्जन घर पर बाल्टी में या शहर के कृत्रिम तालाब में करें।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना या कारोबार का नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে গণেশ চতুর্থী কবে?', f'নয়াদিল্লির বেশিরভাগ পঞ্জিকা অনুযায়ী গণেশ চতুর্থী শনিবার, 4 সেপ্টেম্বর {YEAR}। চতুর্থী তিথি শুরু হয় 3 সেপ্টেম্বর দুপুরে, তাই কিছু ক্যালেন্ডারে 3 সেপ্টেম্বর লেখা থাকে; পুজোর সময় স্থানীয় পঞ্জিকা দেখে নিন।'),
               ('গণেশ চতুর্থী কেন পালন করা হয়?', 'ভাদ্র মাসের শুক্লা চতুর্থীতে গণেশের জন্মোৎসব পালিত হয়। পরিবার ও পাড়ার মণ্ডপে গণেশ প্রতিমা বসানো হয়, মোদক আর প্রার্থনা নিবেদন করা হয়, আর দেড়, তিন, পাঁচ, সাত বা দশ দিন পরে বিসর্জন হয়, যা শেষ হয় অনন্ত চতুর্দশীতে। লোকমান্য তিলক 1890-এর দশকে সর্বজনীন গণেশোৎসবকে জনপ্রিয় করেন।'),
               ('পরিবেশবান্ধব গণেশোৎসব কীভাবে করব?', 'মাটির প্রতিমা নিন, প্লাস্টিক আর থার্মোকলের বদলে ফুল আর কাপড় দিয়ে সাজান, আর বিসর্জন করুন বাড়িতে বালতিতে বা পুরসভার কৃত্রিম জলাশয়ে।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের বা ব্যবসার নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['teachers-day'] = dict(
    slug='teachers-day-wishes', motif='book', iso=f'{YEAR}-09-05',
    palettes=[['#1e3a8a', '#2563eb', '#ffffff', '#fde68a'], ['#7c2d12', '#b45309', '#ffffff', '#fef3c7'], ['#064e3b', '#047857', '#ffffff', '#fcd34d']],
    name=("Teachers' Day", 'शिक्षक दिवस', 'শিক্ষক দিবস'),
    card=("Happy Teachers' Day", 'शिक्षक दिवस की हार्दिक शुभकामनाएं', 'শিক্ষক দিবসের শুভেচ্ছা'),
    h1=("Teachers' Day Wishes", 'शिक्षक दिवस की शुभकामनाएं', 'শিক্ষক দিবসের শুভেচ্ছা'),
    date=(f"Sunday, 5 September {YEAR}: Dr Sarvepalli Radhakrishnan's birth anniversary", f'रविवार, 5 सितंबर {YEAR}: डॉ. सर्वपल्ली राधाकृष्णन की जयंती', f'রবিবার, 5 সেপ্টেম্বর {YEAR}: ড. সর্বপল্লি রাধাকৃষ্ণনের জন্মদিন'),
    sections={
        'en': [("Short Teachers' Day wishes", [
            "Happy Teachers' Day! Thank you for teaching me not just the answers, but how to ask the questions.",
            "Some lessons fade after the exam. Yours stayed for life. Happy Teachers' Day.",
            "To the teacher who believed in me before I believed in myself: thank you.",
            "Chalk, patience and a lot of heart. Happy Teachers' Day to every teacher."]),
            ('From students', [
            "Ma'am, you made maths feel possible. I still hear your voice when I solve a problem. Happy Teachers' Day.",
            "Sir, thank you for the extra classes, the honest feedback and the second chances.",
            "You never gave up on the back benchers. We noticed. Happy Teachers' Day!",
            "I may not have been your best student, but you were definitely my best teacher."]),
            ('For parents, mentors and coaches', [
            "Maa, Papa, my first and forever teachers: thank you for every lesson outside the classroom.",
            "To my mentor at work: thank you for teaching me what no degree could. Happy Teachers' Day.",
            "Coach, you taught us that discipline beats talent when talent doesn't work hard. Thank you."]),
            ('From parents and schools', [
            "Thank you for the patience and care you give our children every day. Happy Teachers' Day.",
            "To all our teachers: you shape the future one class at a time. Happy Teachers' Day from the school family.",
            "Our child comes home curious every day, and that is your gift. Thank you, and happy Teachers' Day."]),
            ("Teachers' Day WhatsApp status", [
            'Behind every success is a teacher who cared.',
            "Thank you, teachers, for lighting the way. Happy Teachers' Day.",
            'Once a student, always grateful.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'शिक्षक दिवस की हार्दिक शुभकामनाएं! सिर्फ़ जवाब नहीं, सवाल पूछना सिखाने के लिए धन्यवाद।',
            'कुछ सबक़ परीक्षा के बाद भूल जाते हैं, आपके सबक़ ज़िंदगी भर साथ रहे। शिक्षक दिवस मुबारक।',
            'जिन्होंने मुझ पर तब भरोसा किया जब मैं ख़ुद पर नहीं करता था, उन गुरु को प्रणाम।',
            'चॉक, धैर्य और ढेर सारा दिल। हर शिक्षक को शिक्षक दिवस की शुभकामनाएं।']),
            ('विद्यार्थियों की ओर से', [
            'मैम, आपने गणित को आसान बना दिया। आज भी कोई सवाल हल करता हूं तो आपकी आवाज़ सुनाई देती है।',
            'सर, एक्स्ट्रा क्लास, सच्ची सलाह और दोबारा मौक़ा देने के लिए धन्यवाद। शिक्षक दिवस की शुभकामनाएं।',
            'आपने पीछे बैठने वालों का भी साथ कभी नहीं छोड़ा। हमें सब याद है। हैप्पी टीचर्स डे!',
            'मैं शायद आपका सबसे अच्छा विद्यार्थी नहीं था, पर आप ज़रूर मेरे सबसे अच्छे शिक्षक थे।']),
            ('माता-पिता, मेंटर और कोच के लिए', [
            'मां-पापा, मेरे पहले और हमेशा के गुरु: क्लासरूम के बाहर के हर सबक़ के लिए शुक्रिया।',
            'दफ़्तर में मेरे मेंटर को: जो कोई डिग्री नहीं सिखा सकी, वो सिखाने के लिए धन्यवाद। शिक्षक दिवस मुबारक।',
            'कोच, आपने सिखाया कि मेहनत न करने वाले हुनर को अनुशासन हरा देता है। धन्यवाद।']),
            ('अभिभावकों और स्कूल की ओर से', [
            'हमारे बच्चों को हर दिन धैर्य और प्यार देने के लिए धन्यवाद। शिक्षक दिवस की शुभकामनाएं।',
            'हमारे सभी शिक्षकों को: आप एक-एक क्लास से भविष्य गढ़ते हैं। स्कूल परिवार की ओर से शिक्षक दिवस मुबारक।',
            'हमारा बच्चा रोज़ नई जिज्ञासा लेकर घर आता है, यह आपकी देन है। धन्यवाद।']),
            ('व्हाट्सऐप स्टेटस', [
            'हर कामयाबी के पीछे एक शिक्षक होता है जिसने परवाह की।',
            'राह रोशन करने के लिए धन्यवाद, गुरुजन। शिक्षक दिवस की शुभकामनाएं।',
            'एक बार विद्यार्थी, हमेशा आभारी।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শিক্ষক দিবসের শুভেচ্ছা! শুধু উত্তর নয়, প্রশ্ন করতে শেখানোর জন্য ধন্যবাদ।',
            'কিছু পড়া পরীক্ষার পরেই ভুলে যাই, আপনার শেখানোগুলো থেকে গেছে সারা জীবন। শুভ শিক্ষক দিবস।',
            'নিজের ওপর ভরসা আসার আগেই যিনি আমার ওপর ভরসা রেখেছিলেন, সেই শিক্ষককে প্রণাম।',
            'চক, ধৈর্য আর অনেকখানি ভালোবাসা। প্রত্যেক শিক্ষককে শিক্ষক দিবসের শুভেচ্ছা।']),
            ('ছাত্রছাত্রীদের পক্ষ থেকে', [
            'ম্যাম, আপনার জন্যই অঙ্ক আর ভয়ের লাগেনি। আজও কোনো অঙ্ক কষতে গেলে আপনার গলা শুনতে পাই।',
            'স্যার, এক্সট্রা ক্লাস, সোজাসাপটা পরামর্শ আর আবার সুযোগ দেওয়ার জন্য ধন্যবাদ। শুভ শিক্ষক দিবস।',
            'পেছনের বেঞ্চের ছেলেমেয়েদেরও আপনি কখনো ছেড়ে দেননি। আমরা সব মনে রেখেছি। হ্যাপি টিচার্স ডে!',
            'আমি হয়তো আপনার সেরা ছাত্র ছিলাম না, কিন্তু আপনি অবশ্যই আমার সেরা শিক্ষক।']),
            ('মা-বাবা, মেন্টর আর কোচের জন্য', [
            'মা, বাবা, আমার প্রথম আর চিরকালের শিক্ষক: ক্লাসঘরের বাইরের প্রতিটা শিক্ষার জন্য ধন্যবাদ।',
            'অফিসের মেন্টরকে: যা কোনো ডিগ্রি শেখাতে পারেনি, তা শেখানোর জন্য ধন্যবাদ। শুভ শিক্ষক দিবস।',
            'কোচ, আপনি শিখিয়েছেন, প্রতিভা খাটতে না চাইলে অধ্যবসায়ই জেতে। ধন্যবাদ।']),
            ('অভিভাবক আর স্কুলের পক্ষ থেকে', [
            'আমাদের ছেলেমেয়েদের রোজ ধৈর্য আর যত্ন দেওয়ার জন্য ধন্যবাদ। শিক্ষক দিবসের শুভেচ্ছা।',
            'আমাদের সব শিক্ষককে: আপনারা একটা একটা ক্লাসে ভবিষ্যৎ গড়েন। স্কুল পরিবারের পক্ষ থেকে শুভ শিক্ষক দিবস।',
            'আমাদের সন্তান রোজ নতুন কৌতূহল নিয়ে বাড়ি ফেরে, এটা আপনারই দান। ধন্যবাদ।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'প্রতিটা সাফল্যের পেছনে থাকেন এক যত্নশীল শিক্ষক।',
            'পথ দেখানোর জন্য ধন্যবাদ, শিক্ষকেরা। শুভ শিক্ষক দিবস।',
            'একবার ছাত্র, চিরকাল কৃতজ্ঞ।'])],
    },
    money={
        'en': f'''<h2>For teachers: plan your salary, gratuity and retirement</h2>
                    <p>Teachers spend their lives planning for others' futures. Spend an hour on your own. Even ₹5,000 a month in a SIP for 20 years grows to about <b>{inr(TEACHER_SIP)}</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>See your monthly in-hand pay after deductions in the <a href="salary-calculator">salary calculator</a>, and set aside a fixed share the day it arrives.</li>
                        <li>Estimate the gratuity you may receive at retirement or on leaving a job with the <a href="gratuity-calculator">gratuity calculator</a>; rules differ for government and private schools, so check yours.</li>
                        <li>Whether or not you get a pension, find out how big a corpus you need in the <a href="retirement-calculator">retirement calculator</a>, and fill the gap with a <a href="systematic-investment-plan-sip-return-calculator">SIP</a> or <a href="national-pension-system-nps-calculator">NPS</a>.</li>
                    </ul>''',
        'hi': f'''<h2>शिक्षकों के लिए: वेतन, ग्रेच्युटी और रिटायरमेंट की योजना</h2>
                    <p>शिक्षक पूरी ज़िंदगी दूसरों के भविष्य की तैयारी कराते हैं। एक घंटा अपने भविष्य को भी दें। 20 साल तक हर महीने ₹5,000 की SIP भी, अनुमानित 12% सालाना पर लगभग <b>{inr(TEACHER_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>कटौतियों के बाद हाथ में आने वाला वेतन <a href="/hi/salary-calculator">सैलरी कैलकुलेटर</a> में देखें, और वेतन आते ही एक तय हिस्सा अलग कर दें।</li>
                        <li>रिटायरमेंट या नौकरी छोड़ने पर मिलने वाली ग्रेच्युटी का अनुमान <a href="/hi/gratuity-calculator">ग्रेच्युटी कैलकुलेटर</a> से लगाएं; सरकारी और निजी स्कूलों के नियम अलग होते हैं, अपने नियम ज़रूर देखें।</li>
                        <li>पेंशन मिले या न मिले, कितना फ़ंड चाहिए यह <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> में देखें, और कमी <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP</a> या <a href="/hi/national-pension-system-nps-calculator">NPS</a> से पूरी करें।</li>
                    </ul>''',
        'bn': f'''<h2>শিক্ষকদের জন্য: বেতন, গ্র্যাচুইটি আর অবসরের পরিকল্পনা</h2>
                    <p>শিক্ষকেরা সারা জীবন অন্যের ভবিষ্যৎ গড়েন। এক ঘণ্টা নিজের ভবিষ্যতের জন্যও দিন। 20 বছর ধরে মাসে ₹5,000-এর SIP-ও, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(TEACHER_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>কাটছাঁটের পরে হাতে কত বেতন আসে দেখুন <a href="/bn/salary-calculator">স্যালারি ক্যালকুলেটরে</a>, আর বেতন ঢুকলেই একটা নির্দিষ্ট অংশ সরিয়ে রাখুন।</li>
                        <li>অবসরে বা চাকরি ছাড়লে কত গ্র্যাচুইটি পেতে পারেন তার আন্দাজ নিন <a href="/bn/gratuity-calculator">গ্র্যাচুইটি ক্যালকুলেটরে</a>; সরকারি আর বেসরকারি স্কুলের নিয়ম আলাদা, নিজেরটা দেখে নিন।</li>
                        <li>পেনশন পান বা না পান, কত তহবিল লাগবে দেখুন <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটরে</a>, আর ঘাটতি পূরণ করুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP</a> বা <a href="/bn/national-pension-system-nps-calculator">NPS</a> দিয়ে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f"When is Teachers' Day in {YEAR}?", f"Teachers' Day in India is on Sunday, 5 September {YEAR}. It falls on 5 September every year. World Teachers' Day, marked by UNESCO, is on 5 October."),
               ("Why is Teachers' Day celebrated on 5 September?", "5 September is the birth anniversary of Dr Sarvepalli Radhakrishnan (born 1888), a philosopher, teacher and India's second President. When his students wanted to celebrate his birthday, he asked that the day be observed as Teachers' Day instead, and it has been marked since 1962."),
               ("How do students celebrate Teachers' Day?", 'Students thank their teachers with cards, flowers and messages, and in many schools senior students take classes for a day while teachers are honoured at a special assembly.'),
               ("Can I make a Teachers' Day card with my teacher's name?", "Yes. Use the card maker at the top of this page: add your teacher's name or your own, pick a wish and a design, then download or share it. It is free and made in your browser.")],
        'hi': [(f'{YEAR} में शिक्षक दिवस कब है?', f'भारत में शिक्षक दिवस रविवार, 5 सितंबर {YEAR} को है। यह हर साल 5 सितंबर को ही मनाया जाता है। यूनेस्को का विश्व शिक्षक दिवस 5 अक्टूबर को होता है।'),
               ('शिक्षक दिवस 5 सितंबर को क्यों मनाते हैं?', '5 सितंबर डॉ. सर्वपल्ली राधाकृष्णन (जन्म 1888) की जयंती है, जो दार्शनिक, शिक्षक और भारत के दूसरे राष्ट्रपति थे। जब उनके विद्यार्थियों ने उनका जन्मदिन मनाना चाहा, तो उन्होंने कहा कि इस दिन को शिक्षक दिवस के रूप में मनाया जाए। 1962 से यह दिन मनाया जा रहा है।'),
               ('विद्यार्थी शिक्षक दिवस कैसे मनाते हैं?', 'विद्यार्थी कार्ड, फूल और संदेशों से शिक्षकों का धन्यवाद करते हैं, और कई स्कूलों में सीनियर विद्यार्थी एक दिन के लिए क्लास लेते हैं, जबकि शिक्षकों का ख़ास सभा में सम्मान होता है।'),
               ('क्या शिक्षक के नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपने शिक्षक का या अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে শিক্ষক দিবস কবে?', f'ভারতে শিক্ষক দিবস রবিবার, 5 সেপ্টেম্বর {YEAR}। প্রতি বছর 5 সেপ্টেম্বরেই পালিত হয়। ইউনেস্কোর বিশ্ব শিক্ষক দিবস 5 অক্টোবর।'),
               ('5 সেপ্টেম্বর শিক্ষক দিবস কেন?', '5 সেপ্টেম্বর ড. সর্বপল্লি রাধাকৃষ্ণনের (জন্ম 1888) জন্মদিন; তিনি ছিলেন দার্শনিক, শিক্ষক আর ভারতের দ্বিতীয় রাষ্ট্রপতি। ছাত্রছাত্রীরা তাঁর জন্মদিন পালন করতে চাইলে তিনি দিনটিকে শিক্ষক দিবস হিসেবে পালনের কথা বলেন। 1962 থেকে দিনটি পালিত হচ্ছে।'),
               ('ছাত্রছাত্রীরা শিক্ষক দিবস কীভাবে পালন করে?', 'ছাত্রছাত্রীরা কার্ড, ফুল আর বার্তা দিয়ে শিক্ষকদের ধন্যবাদ জানায়, আর অনেক স্কুলে উঁচু ক্লাসের ছাত্রছাত্রীরা এক দিনের জন্য ক্লাস নেয়, শিক্ষকদের বিশেষ সভায় সম্মান জানানো হয়।'),
               ('শিক্ষকের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে শিক্ষকের বা নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })
