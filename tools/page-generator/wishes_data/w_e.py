"""Mahalaya, Navratri, Gandhi Jayanti, Durga Puja, Dussehra (Bijoya Dashami) and Karva Chauth.

2027 dates checked against Drik Panchang / Prokerala listings (via search) and an astronomical tithi calculation for IST.
Lunar dates can differ by a day between panchangs and regions; the date strings say so where it matters.
"""
from wish_helpers import YEAR, inr, sip_fv
O = {}

NAV_SIP = sip_fv(2000, 12, 15)
PUJA_LUMP = 10000 * 1.12 ** 10
PUJA_SIP = sip_fv(1000, 12, 10)

O['mahalaya'] = dict(
    slug='mahalaya-wishes', motif='sun', iso=f'{YEAR}-09-29',
    palettes=[['#7c2d12', '#c2410c', '#ffffff', '#fde68a'], ['#1e1b4b', '#4338ca', '#ffffff', '#fbbf24'], ['#831843', '#be123c', '#ffffff', '#fed7aa']],
    name=('Mahalaya', 'महालया', 'মহালয়া'),
    card=('Shubho Mahalaya', 'शुभ महालया', 'শুভ মহালয়া'),
    h1=('Mahalaya Wishes', 'महालया की शुभकामनाएं', 'শুভ মহালয়ার শুভেচ্ছা'),
    date=(f'Wednesday, 29 September {YEAR}: Mahalaya Amavasya (some calendars may differ by a day; check your local panjika)',
          f'बुधवार, 29 सितंबर {YEAR}: महालया अमावस्या (कुछ पंचांगों में एक दिन का अंतर हो सकता है)',
          f'বুধবার, 29 সেপ্টেম্বর {YEAR}: মহালয়া অমাবস্যা (পঞ্জিকাভেদে এক দিনের তফাত হতে পারে, স্থানীয় পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Mahalaya wishes', [
            'Shubho Mahalaya! The Goddess is on her way home. May she bring peace, strength and joy to your family.',
            'Dawn, a radio, and the feeling that Pujo has truly begun. Shubho Mahalaya to you and yours.',
            'As Devi Paksha begins, may every fear in your life give way to courage. Shubho Mahalaya.',
            'Remembering those who came before us, welcoming the Mother who is coming home. Shubho Mahalaya.',
            'May the light of this autumn morning stay with you all year. Shubho Mahalaya.']),
            ('For family', [
            "Ma, Baba: waking up before dawn to the radio with you is still my favourite Mahalaya memory. Shubho Mahalaya.",
            'To my family: may the Goddess keep our home full of laughter, good health and good food this Pujo season.',
            'On Mahalaya we remember our elders with gratitude. May their blessings guide our family always.']),
            ('For friends', [
            'The countdown to Pujo starts today! Shubho Mahalaya, my friend. Pandal plans soon?',
            'Wishing you the strength of Durga and the calm of an early autumn sky. Shubho Mahalaya.',
            'Kaash phool in the fields, dhaak in the distance and you on my mind. Shubho Mahalaya!']),
            ('For those far from home', [
            'Far from Bengal this Mahalaya? Play the dawn broadcast, close your eyes, and you are home. Shubho Mahalaya.',
            'Miles away but the same sky, the same morning, the same Mother. Shubho Mahalaya to every probashi Bengali.']),
            ('For colleagues and customers', [
            'Shubho Mahalaya to our customers. May this festive season bring you peace, prosperity and time with family.',
            'Wishing our team a happy start to Devi Paksha. May the coming weeks bring rest, joy and fresh energy.',
            'Thank you for walking with us all year. Shubho Mahalaya and a happy Pujo season ahead.']),
            ('Mahalaya WhatsApp status', [
            'Up before dawn. Radio on. Pujo has begun. Shubho Mahalaya.',
            'Devi Paksha begins. Let the countdown start!',
            'Gratitude for those who came before. Welcome to the Mother who is coming. Shubho Mahalaya.',
            'Shubho Mahalaya. Ma ashchhen!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'शुभ महालया! मां दुर्गा के आगमन की बेला आ गई है। आपके घर में सुख, शांति और शक्ति बनी रहे।',
            'आज से देवी पक्ष शुरू। मां आपके जीवन से हर डर दूर करें और नई हिम्मत दें। शुभ महालया।',
            'पितरों को नमन और मां के स्वागत की तैयारी। आपको महालया की हार्दिक शुभकामनाएं।',
            'शरद की यह सुबह आपके पूरे साल को रोशनी से भर दे। शुभ महालया।',
            'मां आ रही हैं! आपके घर-आंगन में ख़ुशियों की बरसात हो। महालया की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'हमारे बड़ों के आशीर्वाद से ही यह घर बना है। महालया पर उन्हें याद करते हुए आप सबको शुभकामनाएं।',
            'मां-पापा, भोर में रेडियो के सामने आपके साथ बैठना आज भी मेरी सबसे प्यारी याद है। शुभ महालया।',
            'मां दुर्गा हमारे परिवार को अच्छी सेहत, आपसी प्यार और भरपूर ख़ुशियां दें। शुभ महालया।']),
            ('दोस्तों के लिए', [
            'पूजा की उलटी गिनती आज से शुरू! शुभ महालया, दोस्त। पंडाल घूमने का प्लान अभी से बना लेते हैं।',
            'तुम्हें मिले मां दुर्गा जैसी शक्ति और शरद के आसमान जैसा सुकून। महालया की शुभकामनाएं।',
            'काश के फूल, ढाक की आवाज़ और दोस्तों का साथ, यही तो है पूजा का मौसम। शुभ महालया!']),
            ('घर से दूर रहने वालों के लिए', [
            'इस महालया घर से दूर हैं? सुबह का वह प्रसारण चला लीजिए, आंखें बंद कीजिए, घर पास लगेगा। शुभ महालया।',
            'शहर अलग हैं, पर आसमान वही, सुबह वही और मां वही। दूर बसे सभी अपनों को शुभ महालया।']),
            ('ग्राहकों और साथियों के लिए', [
            'हमारे सभी ग्राहकों को शुभ महालया। यह त्योहारों का मौसम आपके लिए सुख, समृद्धि और परिवार का साथ लाए।',
            'हमारी टीम को देवी पक्ष की शुभकामनाएं। आने वाले दिन आराम, ख़ुशी और नई ऊर्जा से भरे हों।',
            'पूरे साल साथ चलने के लिए धन्यवाद। आपको महालया और आने वाली पूजा की ढेर सारी शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'भोर, रेडियो और पूजा की आहट। शुभ महालया।',
            'देवी पक्ष शुरू। मां आ रही हैं!',
            'पितरों को नमन, मां का स्वागत। शुभ महालया।',
            'उलटी गिनती शुरू। महालया की शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ মহালয়া! মা আসছেন। তোমার ঘর ভরে উঠুক শান্তি, শক্তি আর আনন্দে।',
            'ভোরের রেডিও, শিউলির গন্ধ আর বুকের ভেতর পুজোর ঢাকের আওয়াজ। শুভ মহালয়া।',
            'দেবীপক্ষের শুরুতে মা সব ভয় দূর করে মনে সাহস দিন। শুভ মহালয়া।',
            'পূর্বপুরুষদের শ্রদ্ধা, মায়ের আগমনের অপেক্ষা। সবাইকে শুভ মহালয়া।',
            'শরতের এই ভোরের আলো সারা বছর তোমার সঙ্গে থাকুক। শুভ মহালয়া।',
            'কাশফুল দুলছে, আকাশ নীল, মা আসছেন ঘরে। শুভ মহালয়ার প্রীতি ও শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'মা, বাবা: ভোর চারটেয় উঠে তোমাদের পাশে বসে রেডিও শোনা আজও আমার সবচেয়ে প্রিয় স্মৃতি। শুভ মহালয়া।',
            'ঠাকুমা-দাদুর আশীর্বাদেই এই সংসার। মহালয়ায় তাঁদের প্রণাম জানিয়ে সবাইকে শুভেচ্ছা।',
            'মা দুর্গা আমাদের বাড়ি ভরিয়ে রাখুন হাসি, সুস্বাস্থ্য আর ভালো খাওয়াদাওয়ায়। শুভ মহালয়া।',
            'আজ তর্পণের দিন, কৃতজ্ঞতার দিন। যাঁরা আমাদের পথ দেখিয়ে গেছেন, তাঁদের স্মরণে শুভ মহালয়া।']),
            ('বন্ধুদের জন্য', [
            'পুজোর কাউন্টডাউন শুরু! শুভ মহালয়া রে। ঠাকুর দেখার প্ল্যানটা এবার পাকা করে ফেলি?',
            'তোর জীবনে আসুক মা দুর্গার শক্তি আর শরতের আকাশের মতো শান্তি। শুভ মহালয়া।',
            'নতুন জামা কেনা হয়েছে তো? মহালয়া এসে গেল, পুজো আর মাত্র কয়েকটা দিন। শুভেচ্ছা নিস।',
            'অ্যালার্ম দিয়ে ভোরে উঠে রেডিও শুনলি তো? না হলে এবার পুজোয় ফুচকা তুই খাওয়াবি। শুভ মহালয়া!']),
            ('প্রবাসী বাঙালিদের জন্য', [
            'এবারের মহালয়া বাংলার বাইরে? ভোরে সেই অনুষ্ঠানটা চালিয়ে চোখ বন্ধ করো, মনে হবে বাড়িতেই আছ। শুভ মহালয়া।',
            'শহর আলাদা, কিন্তু আকাশটা এক, ভোরটা এক, মা-ও এক। পৃথিবীর সব প্রবাসী বাঙালিকে শুভ মহালয়া।',
            'দূরে থেকেও যারা মহালয়ার ভোরে রেডিও চালায়, তাদের মনের ভেতরে বাংলা চিরকাল বেঁচে থাকে। শুভ মহালয়া।']),
            ('গ্রাহক ও সহকর্মীদের জন্য', [
            'আমাদের সব গ্রাহককে শুভ মহালয়া। এই উৎসবের মরশুম আপনার জন্য আনুক সুখ, সমৃদ্ধি আর পরিবারের সঙ্গে কাটানো সময়।',
            'আমাদের টিমকে দেবীপক্ষের শুভেচ্ছা। সামনের দিনগুলো হোক বিশ্রাম, আনন্দ আর নতুন উদ্যমে ভরা।',
            'সারা বছর পাশে থাকার জন্য ধন্যবাদ। শুভ মহালয়া এবং আগাম শারদীয়ার শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ভোর, রেডিও, শিউলি। পুজো এসে গেল। শুভ মহালয়া।',
            'দেবীপক্ষের সূচনা। মা আসছেন!',
            'পূর্বপুরুষদের প্রণাম, মায়ের আবাহন। শুভ মহালয়া।',
            'কাউন্টডাউন শুরু। শুভ মহালয়া।'])],
    },
    money={
        'en': '''<h2>Remember the elders, plan for the next generation</h2>
                    <p>Mahalaya is a day of gratitude to those who came before us. The best way to honour that is to leave your own family's money in order. Before the Pujo shopping starts, spend an hour on this:</p>
                    <ul>
                        <li>Check the nominee on every bank account, FD, mutual fund and policy, and tell your family where the papers are. The <a href="money-hub">family money app</a> keeps it all in one place.</li>
                        <li>Look at what you will need when you stop working. The <a href="retirement-calculator">retirement calculator</a> shows the monthly amount to start now.</li>
                        <li>Saving for a child's education or a parent's care? Set a target in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                    </ul>''',
        'hi': '''<h2>बड़ों को याद करें, अगली पीढ़ी के लिए योजना बनाएं</h2>
                    <p>महालया पूर्वजों के प्रति आभार का दिन है। उनका सबसे अच्छा सम्मान यही है कि हम अपने परिवार के पैसों को व्यवस्थित रखें। पूजा की ख़रीदारी से पहले एक घंटा इन कामों को दें:</p>
                    <ul>
                        <li>हर बैंक खाते, FD, म्यूचुअल फ़ंड और पॉलिसी में नॉमिनी जांचें, और परिवार को बताएं कि काग़ज़ कहां हैं। <a href="/hi/money-hub">फ़ैमिली मनी ऐप</a> में सब एक जगह रखें।</li>
                        <li>काम छोड़ने के बाद कितना चाहिए, यह <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> में देखें और अभी से हर महीने की रकम तय करें।</li>
                        <li>बच्चे की पढ़ाई या माता-पिता की देखभाल के लिए बचत? <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में लक्ष्य तय करें।</li>
                    </ul>''',
        'bn': '''<h2>পূর্বপুরুষদের স্মরণ, পরের প্রজন্মের পরিকল্পনা</h2>
                    <p>মহালয়া কৃতজ্ঞতার দিন। তাঁদের প্রতি সবচেয়ে বড় শ্রদ্ধা হল নিজের পরিবারের টাকাপয়সা গুছিয়ে রাখা। পুজোর কেনাকাটার আগে এক ঘণ্টা সময় দিন এই কাজগুলোয়:</p>
                    <ul>
                        <li>প্রতিটা ব্যাংক অ্যাকাউন্ট, FD, মিউচুয়াল ফান্ড আর পলিসিতে নমিনি ঠিক আছে কি না দেখুন, আর পরিবারকে জানিয়ে রাখুন কাগজপত্র কোথায়। <a href="/bn/money-hub">ফ্যামিলি মানি অ্যাপে</a> সব এক জায়গায় রাখুন।</li>
                        <li>কাজ ছাড়ার পর কত টাকা লাগবে, দেখে নিন <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটরে</a>, আর এখন থেকেই মাসিক অঙ্কটা ঠিক করুন।</li>
                        <li>সন্তানের পড়াশোনা বা বাবা-মায়ের দেখাশোনার জন্য সঞ্চয়? <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a> লক্ষ্য ঠিক করুন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Mahalaya in {YEAR}?', f'Mahalaya falls on Wednesday, 29 September {YEAR}, the new-moon day (Amavasya) at the end of Pitru Paksha. Lunar dates can differ by a day between calendars, so check your local panjika.'),
               ('What is Mahalaya?', 'Mahalaya marks the end of Pitru Paksha, when many families offer tarpan (water and prayers) to their ancestors, often on the banks of the Ganga. The next day Devi Paksha begins, and in Bengal it is seen as the start of the Durga Puja season.'),
               ('What is the Mahalaya radio programme?', "For generations, Bengali homes have woken before dawn on Mahalaya to listen to Mahishasuramardini on All India Radio, a programme of hymns and narration famous for Birendra Krishna Bhadra's voice. Many people now play it online as well."),
               ('Can I make a Shubho Mahalaya card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में महालया कब है?', f'महालया बुधवार, 29 सितंबर {YEAR} को है। यह पितृ पक्ष के अंत की अमावस्या है। पंचांगों में एक दिन का अंतर हो सकता है, इसलिए स्थानीय पंचांग देख लें।'),
               ('महालया क्या है?', 'महालया पितृ पक्ष का अंतिम दिन है, जब कई परिवार अपने पूर्वजों को तर्पण करते हैं, अक्सर गंगा के घाटों पर। अगले दिन से देवी पक्ष शुरू होता है, और बंगाल में इसे दुर्गा पूजा के मौसम की शुरुआत माना जाता है।'),
               ('महालया का रेडियो कार्यक्रम क्या है?', 'पीढ़ियों से बंगाली घरों में महालया की भोर में आकाशवाणी पर महिषासुरमर्दिनी सुना जाता है। यह स्तोत्रों और कथा का कार्यक्रम है, जो बीरेंद्र कृष्ण भद्र की आवाज़ के लिए प्रसिद्ध है। अब बहुत लोग इसे ऑनलाइन भी सुनते हैं।'),
               ('क्या अपने नाम के साथ महालया कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে মহালয়া কবে?', f'মহালয়া বুধবার, 29 সেপ্টেম্বর {YEAR}, পিতৃপক্ষের শেষে অমাবস্যার দিন। পঞ্জিকাভেদে এক দিনের তফাত হতে পারে, তাই স্থানীয় পঞ্জিকা দেখে নিন।'),
               ('মহালয়া কী?', 'মহালয়া পিতৃপক্ষের শেষ দিন। এদিন অনেকে গঙ্গার ঘাটে বা বাড়িতে পূর্বপুরুষদের উদ্দেশে তর্পণ করেন। পরদিন থেকে দেবীপক্ষ শুরু, আর বাংলায় এই দিন থেকেই দুর্গাপুজোর আবহ শুরু হয়ে যায়।'),
               ('মহালয়ার ভোরের রেডিও অনুষ্ঠান কী?', 'বহু প্রজন্ম ধরে বাঙালি বাড়িতে মহালয়ার ভোরে আকাশবাণীতে মহিষাসুরমর্দিনী শোনা হয়। স্তোত্র, গান আর ভাষ্যের এই অনুষ্ঠান বীরেন্দ্রকৃষ্ণ ভদ্রের কণ্ঠের জন্য বিখ্যাত। এখন অনেকে অনলাইনেও শোনেন।'),
               ('নিজের নাম দিয়ে শুভ মহালয়ার কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['navratri'] = dict(
    slug='navratri-wishes', motif='lotus', iso=f'{YEAR}-09-30',
    palettes=[['#9f1239', '#e11d48', '#ffffff', '#fde047'], ['#701a75', '#c026d3', '#ffffff', '#fdba74'], ['#7c2d12', '#ea580c', '#ffffff', '#fef08a']],
    name=('Navratri', 'नवरात्रि', 'নবরাত্রি'),
    card=('Happy Navratri', 'नवरात्रि की हार्दिक शुभकामनाएं', 'নবরাত্রির শুভেচ্ছা'),
    h1=('Navratri Wishes', 'नवरात्रि की शुभकामनाएं', 'নবরাত্রির শুভেচ্ছা'),
    date=(f'Thursday, 30 September to Friday, 8 October {YEAR} (Ghatasthapana on 30 September; Dussehra on 9 October; some calendars differ by a day)',
          f'गुरुवार, 30 सितंबर से शुक्रवार, 8 अक्टूबर {YEAR} तक (घटस्थापना 30 सितंबर, दशहरा 9 अक्टूबर; कुछ पंचांगों में एक दिन का अंतर)',
          f'বৃহস্পতিবার, 30 সেপ্টেম্বর থেকে শুক্রবার, 8 অক্টোবর {YEAR} (ঘটস্থাপন 30 সেপ্টেম্বর, দশেরা 9 অক্টোবর; পঞ্জিকাভেদে এক দিনের তফাত হতে পারে)'),
    sections={
        'en': [('Short Navratri wishes', [
            'Happy Navratri! May the nine forms of the Goddess bless you with strength, wisdom and joy.',
            'Nine nights of devotion, music and dance. Wishing you and your family a blessed Navratri.',
            'May Maa Durga light up your home and remove every obstacle in your path. Happy Navratri.',
            'Fasting, feasting, Garba and gratitude. Have a wonderful Navratri!',
            'May these nine days bring you nine reasons to smile. Shubh Navratri.']),
            ('For family', [
            'To my family: may the Mother keep us healthy, together and laughing through every season. Happy Navratri.',
            'Maa, the way you keep the fast and still feed all of us is its own kind of shakti. Happy Navratri.',
            'May our home be filled with the sound of aarti, the smell of incense and lots of love these nine days.']),
            ('For friends and the Garba gang', [
            'Chaniya choli ready? Dandiya sticks polished? See you on the Garba floor. Happy Navratri!',
            'Wishing you nine nights of great music, tired feet and the happiest heart. Happy Navratri, friend.',
            'May your steps stay in rhythm and your plans for the year fall into place. Shubh Navratri!']),
            ('For colleagues', [
            'Happy Navratri to the team. May these nine days bring you energy, focus and a well-earned celebration.',
            'Wishing you and your family a peaceful and joyful Navratri. Enjoy the Garba nights!']),
            ('For customers', [
            'Shubh Navratri to all our customers. May the Goddess bless your home with health and prosperity.',
            'Thank you for your trust. May this Navratri mark a strong new start for your family and your plans.']),
            ('Navratri WhatsApp status', [
            'Nine nights. Nine forms. One Mother. Happy Navratri.',
            'Garba tonight, gratitude always. Shubh Navratri!',
            'Strength, wisdom, devotion. Jai Mata Di.',
            'Let the dhol play. Navratri is here!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'नवरात्रि की हार्दिक शुभकामनाएं! मां के नौ रूप आपको शक्ति, बुद्धि और सुख का आशीर्वाद दें।',
            'नौ रातें भक्ति, संगीत और गरबे की। आपको और आपके परिवार को शुभ नवरात्रि।',
            'मां दुर्गा आपके घर को रोशन करें और हर बाधा दूर करें। जय माता दी!',
            'व्रत, आरती, गरबा और ढेर सारी ख़ुशियां। नवरात्रि की शुभकामनाएं।',
            'इन नौ दिनों में आपको मुस्कुराने की नौ वजहें मिलें। शुभ नवरात्रि।']),
            ('परिवार के लिए', [
            'मेरे परिवार को: मां हम सबको सेहतमंद, साथ और हंसता-खेलता रखें। नवरात्रि की शुभकामनाएं।',
            'मां, व्रत रखकर भी सबको प्यार से खिलाना, यही असली शक्ति है। आपको शुभ नवरात्रि।',
            'इन नौ दिनों में हमारा घर आरती की आवाज़, धूप की ख़ुशबू और प्यार से भरा रहे। जय माता दी।']),
            ('दोस्तों और गरबा टोली के लिए', [
            'चनिया चोली तैयार? डांडिया की छड़ियां तैयार? गरबा ग्राउंड पर मिलते हैं। हैप्पी नवरात्रि!',
            'तुम्हें मिलें नौ रातों का बढ़िया संगीत, थके पैर और सबसे ख़ुश दिल। शुभ नवरात्रि, दोस्त।',
            'तुम्हारे क़दम ताल में रहें और साल भर की हर योजना पूरी हो। नवरात्रि की शुभकामनाएं।']),
            ('साथियों के लिए', [
            'पूरी टीम को नवरात्रि की शुभकामनाएं। ये नौ दिन ऊर्जा, एकाग्रता और जश्न लेकर आएं।',
            'आपको और आपके परिवार को शांत और ख़ुशहाल नवरात्रि की शुभकामनाएं। गरबा का मज़ा लीजिए!']),
            ('ग्राहकों के लिए', [
            'हमारे सभी ग्राहकों को शुभ नवरात्रि। मां आपके घर को अच्छी सेहत और समृद्धि का आशीर्वाद दें।',
            'आपके भरोसे के लिए धन्यवाद। यह नवरात्रि आपके परिवार और आपकी योजनाओं के लिए नई शुरुआत बने।']),
            ('व्हाट्सऐप स्टेटस', [
            'नौ रातें, नौ रूप, एक मां। शुभ नवरात्रि।',
            'आज गरबा, हमेशा आभार। जय माता दी!',
            'शक्ति, भक्ति और विश्वास। नवरात्रि की शुभकामनाएं।',
            'ढोल बजने दो, नवरात्रि आ गई!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'নবরাত্রির শুভেচ্ছা! দেবীর নয় রূপ তোমাকে দিন শক্তি, জ্ঞান আর আনন্দ।',
            'ভক্তি, গান আর গরবার নয় রাত। তোমাকে ও তোমার পরিবারকে শুভ নবরাত্রি।',
            'মা দুর্গা তোমার ঘর আলোয় ভরিয়ে দিন, সব বাধা দূর করুন। শুভ নবরাত্রি।',
            'উপোস, আরতি, গরবা আর অনেক হাসি। নবরাত্রি ভালো কাটুক!',
            'এই নয় দিনে তুমি পাও হাসার নয়টা কারণ। নবরাত্রির শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'আমার পরিবারকে: মা আমাদের সবাইকে সুস্থ রাখুন, একসঙ্গে রাখুন, হাসিখুশি রাখুন। শুভ নবরাত্রি।',
            'মা, উপোস রেখেও সবাইকে যত্ন করে খাওয়ানো, এটাই তো আসল শক্তি। নবরাত্রির শুভেচ্ছা।',
            'এই নয় দিন আমাদের বাড়ি ভরে থাকুক আরতির শব্দে, ধূপের গন্ধে আর ভালোবাসায়।']),
            ('বন্ধুদের জন্য', [
            'ডান্ডিয়ার কাঠি রেডি? গরবার মাঠে দেখা হচ্ছে তাহলে। শুভ নবরাত্রি!',
            'তোর জন্য রইল নয় রাতের দারুণ গান, ক্লান্ত পা আর সবচেয়ে খুশি মন। নবরাত্রির শুভেচ্ছা।',
            'তোর পা তালে থাকুক আর বছরের সব প্ল্যান ঠিকঠাক মিলে যাক। শুভ নবরাত্রি।']),
            ('সহকর্মীদের জন্য', [
            'পুরো টিমকে নবরাত্রির শুভেচ্ছা। এই নয় দিন আনুক নতুন উদ্যম আর উৎসবের আনন্দ।',
            'আপনাকে ও আপনার পরিবারকে শান্তিপূর্ণ আর আনন্দময় নবরাত্রির শুভেচ্ছা।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সব গ্রাহককে শুভ নবরাত্রি। মা আপনার পরিবারকে সুস্বাস্থ্য আর সমৃদ্ধি দিন।',
            'আপনার ভরসার জন্য ধন্যবাদ। এই নবরাত্রি হোক আপনার পরিবার আর পরিকল্পনার নতুন শুরু।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'নয় রাত, নয় রূপ, এক মা। শুভ নবরাত্রি।',
            'আজ গরবা, চিরকাল কৃতজ্ঞতা। নবরাত্রির শুভেচ্ছা!',
            'শক্তি, ভক্তি, বিশ্বাস। শুভ নবরাত্রি।',
            'ঢোল বাজুক, নবরাত্রি এসে গেছে!'])],
    },
    money={
        'en': f'''<h2>Nine days, one new habit: start a SIP</h2>
                    <p>Navratri is a time for fresh starts. Pick one money habit and keep it for good. ₹2,000 a month in a SIP for 15 years grows to about <b>{inr(NAV_SIP)}</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>Try your own amount and period in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li>Raise the SIP a little every year as your salary grows. The <a href="step-up-sip-calculator">step-up SIP calculator</a> shows how much difference it makes.</li>
                        <li>Celebrating Kanya Puja? For a daughter under 10, see what a <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi account</a> can build.</li>
                    </ul>''',
        'hi': f'''<h2>नौ दिन, एक नई आदत: SIP शुरू करें</h2>
                    <p>नवरात्रि नई शुरुआत का समय है। पैसों की एक अच्छी आदत चुनें और उसे हमेशा निभाएं। 15 साल तक हर महीने ₹2,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(NAV_SIP)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>अपनी रकम और अवधि <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                        <li>सैलरी बढ़ने के साथ हर साल SIP थोड़ी बढ़ाएं। <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> दिखाएगा इससे कितना फ़र्क पड़ता है।</li>
                        <li>कन्या पूजन कर रहे हैं? 10 साल से छोटी बेटी के लिए देखें <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि खाता</a> कितना बना सकता है।</li>
                    </ul>''',
        'bn': f'''<h2>নয় দিন, একটা নতুন অভ্যেস: SIP শুরু করুন</h2>
                    <p>নবরাত্রি নতুন শুরুর সময়। টাকাপয়সার একটা ভালো অভ্যেস বেছে নিন আর সেটা ধরে রাখুন। 15 বছর ধরে মাসে ₹2,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(NAV_SIP)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>নিজের অঙ্ক আর সময় দিয়ে দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li>মাইনে বাড়লে প্রতি বছর SIP একটু বাড়ান। কতটা তফাত হয়, দেখাবে <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটর</a>।</li>
                        <li>বাড়িতে মেয়ে থাকলে (10 বছরের কম বয়স) দেখুন <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি অ্যাকাউন্ট</a> কত গড়তে পারে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Navratri in {YEAR}?', f'Sharad Navratri runs from Thursday, 30 September (Ghatasthapana) to Friday, 8 October {YEAR}, with Dussehra on Saturday, 9 October. Lunar dates can differ by a day between calendars.'),
               ('Why is Navratri celebrated?', 'Navratri means "nine nights". Each day honours one of the nine forms of Goddess Durga (Navadurga), from Shailaputri on the first day to Siddhidatri on the ninth. It celebrates the victory of good over evil.'),
               ('What are Garba and Dandiya?', 'They are folk dances from Gujarat performed in circles during Navratri nights. Garba is danced with claps and steps around a lamp or image of the Goddess; Dandiya Raas uses pairs of decorated sticks.'),
               ('Can I make a Navratri card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में नवरात्रि कब है?', f'शारदीय नवरात्रि गुरुवार, 30 सितंबर (घटस्थापना) से शुक्रवार, 8 अक्टूबर {YEAR} तक है, और दशहरा शनिवार, 9 अक्टूबर को है। पंचांगों में एक दिन का अंतर हो सकता है।'),
               ('नवरात्रि क्यों मनाते हैं?', 'नवरात्रि का अर्थ है "नौ रातें"। हर दिन मां दुर्गा के नौ रूपों (नवदुर्गा) में से एक की पूजा होती है, पहले दिन शैलपुत्री से नौवें दिन सिद्धिदात्री तक। यह बुराई पर अच्छाई की जीत का पर्व है।'),
               ('गरबा और डांडिया क्या हैं?', 'ये गुजरात के लोकनृत्य हैं जो नवरात्रि की रातों में गोल घेरे में किए जाते हैं। गरबा में मां की प्रतिमा या दीप के चारों ओर ताली और क़दमों से नाचते हैं, डांडिया रास में सजी हुई छड़ियों की जोड़ी से।'),
               ('क्या अपने नाम के साथ नवरात्रि कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে নবরাত্রি কবে?', f'শারদীয় নবরাত্রি বৃহস্পতিবার, 30 সেপ্টেম্বর (ঘটস্থাপন) থেকে শুক্রবার, 8 অক্টোবর {YEAR} পর্যন্ত, আর দশেরা শনিবার, 9 অক্টোবর। পঞ্জিকাভেদে এক দিনের তফাত হতে পারে।'),
               ('নবরাত্রি কেন পালন করা হয়?', 'নবরাত্রি মানে "নয় রাত"। প্রতিদিন দেবী দুর্গার নয় রূপের (নবদুর্গা) একটির পুজো হয়, প্রথম দিনে শৈলপুত্রী থেকে নবম দিনে সিদ্ধিদাত্রী। এটি অশুভের ওপর শুভের জয়ের উৎসব।'),
               ('গরবা আর ডান্ডিয়া কী?', 'এগুলো গুজরাতের লোকনৃত্য, নবরাত্রির রাতে গোল হয়ে নাচা হয়। গরবায় দেবীর মূর্তি বা প্রদীপ ঘিরে তালি আর পায়ের ছন্দে নাচ, ডান্ডিয়া রাসে সাজানো কাঠির জোড়া নিয়ে।'),
               ('নিজের নাম দিয়ে নবরাত্রির কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['gandhi-jayanti'] = dict(
    slug='gandhi-jayanti-wishes', motif='flag', iso=f'{YEAR}-10-02',
    palettes=[['#7c2d12', '#ea580c', '#ffffff', '#bbf7d0'], ['#14532d', '#15803d', '#ffffff', '#fed7aa'], ['#1e3a8a', '#1d4ed8', '#ffffff', '#fdba74']],
    name=('Gandhi Jayanti', 'गांधी जयंती', 'গান্ধী জয়ন্তী'),
    card=('Happy Gandhi Jayanti', 'गांधी जयंती की शुभकामनाएं', 'গান্ধী জয়ন্তীর শুভেচ্ছা'),
    h1=('Gandhi Jayanti Wishes and Messages', 'गांधी जयंती की शुभकामनाएं और संदेश', 'গান্ধী জয়ন্তীর শুভেচ্ছা ও বার্তা'),
    date=(f'Saturday, 2 October {YEAR}', f'शनिवार, 2 अक्टूबर {YEAR}', f'শনিবার, 2 অক্টোবর {YEAR}'),
    sections={
        'en': [('Short Gandhi Jayanti wishes', [
            'Happy Gandhi Jayanti! May truth, simplicity and non-violence guide us every day.',
            'Remembering Bapu today with gratitude for a free India. Happy Gandhi Jayanti.',
            'One man, a spinning wheel and an unshakeable belief in truth. Happy Gandhi Jayanti.',
            'May we choose patience over anger and kindness over hate. Happy Gandhi Jayanti.',
            'Live simply, speak truthfully, act kindly. Wishing you a meaningful Gandhi Jayanti.']),
            ('For family', [
            'This Gandhi Jayanti, let us teach our children that real courage is standing up for the truth calmly.',
            'Grateful to our grandparents who lived through the freedom struggle and told us its stories. Happy Gandhi Jayanti.',
            'May our home always value honesty more than show. Happy Gandhi Jayanti to my family.']),
            ('For students and young people', [
            'Bapu walked hundreds of kilometres for what he believed in. What will you stand for? Happy Gandhi Jayanti.',
            'Clean your street, help a neighbour, tell the truth when it is hard. That is how we honour Gandhi Ji today.',
            'Change can start with one small step. Happy Gandhi Jayanti to every young Indian.']),
            ('For colleagues and customers', [
            'Happy Gandhi Jayanti from our team. May we always do business with honesty and treat everyone with respect.',
            'On Gandhi Jayanti, we renew our promise to keep things simple, fair and transparent for you.',
            'Wishing you a peaceful Gandhi Jayanti and a restful long weekend with your family.']),
            ('Tribute messages', [
            'Tribute to the Father of the Nation, who showed the world that peaceful protest can move empires.',
            'Born in Porbandar on 2 October 1869, Mohandas Karamchand Gandhi gave India a path of truth and non-violence. We remember him with respect.',
            'Remembering Gandhi Ji and Lal Bahadur Shastri Ji, both born on 2 October, two leaders of rare simplicity.']),
            ('Gandhi Jayanti WhatsApp status', [
            'Truth. Simplicity. Non-violence. Happy Gandhi Jayanti.',
            'Remembering Bapu with gratitude. Jai Hind.',
            'Be kind. Be honest. Start the change at home. Happy Gandhi Jayanti.',
            'Simple living, high thinking. Happy 2 October.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'गांधी जयंती की शुभकामनाएं! सत्य, सादगी और अहिंसा हर दिन हमारा रास्ता दिखाएं।',
            'आज़ाद भारत के लिए आभार के साथ आज बापू को नमन। गांधी जयंती की शुभकामनाएं।',
            'एक चरखा, एक लाठी और सच पर अटूट विश्वास। बापू को शत-शत नमन।',
            'ग़ुस्से की जगह धैर्य और नफ़रत की जगह प्यार चुनें। गांधी जयंती की शुभकामनाएं।',
            'सादा जीवन, सच्ची बात, नेक काम। आपको सार्थक गांधी जयंती की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'इस गांधी जयंती बच्चों को सिखाएं कि असली हिम्मत है शांति से सच के साथ खड़े रहना।',
            'उन दादा-दादी को धन्यवाद जिन्होंने आज़ादी की लड़ाई की कहानियां हमें सुनाईं। गांधी जयंती की शुभकामनाएं।',
            'हमारे घर में दिखावे से ज़्यादा ईमानदारी की क़द्र हो। परिवार को गांधी जयंती की शुभकामनाएं।']),
            ('विद्यार्थियों और युवाओं के लिए', [
            'बापू अपनी बात के लिए सैकड़ों किलोमीटर पैदल चले। आप किस बात के लिए खड़े होंगे? गांधी जयंती की शुभकामनाएं।',
            'अपनी गली साफ़ करें, पड़ोसी की मदद करें, मुश्किल में भी सच बोलें। आज बापू को यही सच्ची श्रद्धांजलि है।',
            'बदलाव एक छोटे क़दम से शुरू होता है। हर युवा भारतीय को गांधी जयंती की शुभकामनाएं।']),
            ('साथियों और ग्राहकों के लिए', [
            'हमारी टीम की ओर से गांधी जयंती की शुभकामनाएं। हम हमेशा ईमानदारी से काम करें और हर किसी का सम्मान करें।',
            'गांधी जयंती पर हमारा वादा: आपके लिए सब कुछ सरल, निष्पक्ष और पारदर्शी रखेंगे।',
            'आपको शांत गांधी जयंती और परिवार के साथ आरामदायक छुट्टी की शुभकामनाएं।']),
            ('श्रद्धांजलि संदेश', [
            'राष्ट्रपिता को नमन, जिन्होंने दुनिया को दिखाया कि शांतिपूर्ण विरोध भी साम्राज्य हिला सकता है।',
            '2 अक्टूबर 1869 को पोरबंदर में जन्मे मोहनदास करमचंद गांधी ने भारत को सत्य और अहिंसा का रास्ता दिया। उन्हें आदरपूर्वक याद करते हैं।',
            'आज बापू और लाल बहादुर शास्त्री जी, दोनों की जयंती है। सादगी के दो महान उदाहरणों को नमन।']),
            ('व्हाट्सऐप स्टेटस', [
            'सत्य, सादगी, अहिंसा। गांधी जयंती की शुभकामनाएं।',
            'बापू को आभार सहित नमन। जय हिंद।',
            'दयालु बनें, ईमानदार रहें, बदलाव ख़ुद से शुरू करें।',
            'सादा जीवन, उच्च विचार। 2 अक्टूबर की शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'গান্ধী জয়ন্তীর শুভেচ্ছা! সত্য, সরলতা আর অহিংসা রোজ আমাদের পথ দেখাক।',
            'স্বাধীন ভারতের জন্য কৃতজ্ঞতায় আজ বাপুকে প্রণাম। গান্ধী জয়ন্তীর শুভেচ্ছা।',
            'একটা চরকা, একটা লাঠি আর সত্যের ওপর অটল বিশ্বাস। বাপুকে শ্রদ্ধা।',
            'রাগের বদলে ধৈর্য, ঘৃণার বদলে ভালোবাসা বেছে নিই। গান্ধী জয়ন্তীর শুভেচ্ছা।',
            'সহজ জীবন, সত্যি কথা, ভালো কাজ। সবাইকে গান্ধী জয়ন্তীর শুভেচ্ছা।']),
            ('পরিবারের জন্য', [
            'এই গান্ধী জয়ন্তীতে ছোটদের শেখাই, আসল সাহস হল শান্ত থেকে সত্যের পাশে দাঁড়ানো।',
            'যে দাদু-ঠাকুমারা স্বাধীনতা সংগ্রামের গল্প শুনিয়েছিলেন, তাঁদের প্রণাম। গান্ধী জয়ন্তীর শুভেচ্ছা।',
            'আমাদের বাড়িতে যেন দেখনদারির চেয়ে সততার দাম বেশি থাকে। পরিবারকে গান্ধী জয়ন্তীর শুভেচ্ছা।']),
            ('ছাত্রছাত্রী ও তরুণদের জন্য', [
            'বাপু নিজের বিশ্বাসের জন্য শত শত কিলোমিটার হেঁটেছিলেন। তুমি কীসের জন্য দাঁড়াবে? গান্ধী জয়ন্তীর শুভেচ্ছা।',
            'নিজের পাড়া পরিষ্কার রাখো, প্রতিবেশীর পাশে দাঁড়াও, কঠিন সময়েও সত্যি বলো। এটাই বাপুকে আসল শ্রদ্ধা।',
            'বদল শুরু হয় একটা ছোট পদক্ষেপে। প্রত্যেক তরুণ ভারতীয়কে গান্ধী জয়ন্তীর শুভেচ্ছা।']),
            ('সহকর্মী ও গ্রাহকদের জন্য', [
            'আমাদের টিমের তরফে গান্ধী জয়ন্তীর শুভেচ্ছা। আমরা যেন সবসময় সততার সঙ্গে কাজ করি আর সবাইকে সম্মান করি।',
            'গান্ধী জয়ন্তীতে আমাদের অঙ্গীকার: আপনার জন্য সবকিছু সহজ, ন্যায্য আর স্বচ্ছ রাখব।',
            'আপনাকে শান্ত গান্ধী জয়ন্তী আর পরিবারের সঙ্গে আরামের ছুটির শুভেচ্ছা।']),
            ('শ্রদ্ধার্ঘ্য বার্তা', [
            'জাতির জনককে প্রণাম, যিনি দেখিয়েছিলেন শান্তিপূর্ণ প্রতিবাদও সাম্রাজ্য নাড়িয়ে দিতে পারে।',
            '2 অক্টোবর 1869-এ পোরবন্দরে জন্ম মোহনদাস করমচাঁদ গান্ধীর। ভারতকে তিনি দিয়েছিলেন সত্য আর অহিংসার পথ। শ্রদ্ধায় স্মরণ করি।',
            'আজ বাপু আর লাল বাহাদুর শাস্ত্রী, দুজনেরই জন্মদিন। সরলতার দুই অনন্য উদাহরণকে প্রণাম।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'সত্য, সরলতা, অহিংসা। গান্ধী জয়ন্তীর শুভেচ্ছা।',
            'কৃতজ্ঞতায় বাপুকে প্রণাম। জয় হিন্দ।',
            'দয়ালু হও, সৎ থাকো, বদল শুরু হোক নিজের থেকে।',
            'সাদামাটা জীবন, উঁচু ভাবনা। 2 অক্টোবরের শুভেচ্ছা।'])],
    },
    money={
        'en': '''<h2>Simple living, steady saving, no costly debt</h2>
                    <p>Gandhi Ji was famous for a simple life with few possessions. You do not have to give up everything, but a little simplicity goes a long way with money:</p>
                    <ul>
                        <li>Before you take a loan for something you want rather than need, check the full cost in the <a href="emi-calculator-online">EMI calculator</a>. The interest often surprises people.</li>
                        <li>Save first, spend later. A small monthly <a href="rd-calculator">recurring deposit</a> builds the habit and an emergency cushion.</li>
                        <li>Make a list of what you actually use every month. Cancel the subscriptions and add-ons you do not.</li>
                    </ul>''',
        'hi': '''<h2>सादा जीवन, नियमित बचत, महंगे क़र्ज़ से दूरी</h2>
                    <p>गांधी जी अपनी सादगी के लिए जाने जाते थे। सब कुछ छोड़ना ज़रूरी नहीं, पर पैसों के मामले में थोड़ी सादगी बहुत काम आती है:</p>
                    <ul>
                        <li>ज़रूरत नहीं, सिर्फ़ चाहत की चीज़ के लिए लोन लेने से पहले <a href="/hi/emi-calculator-online">EMI कैलकुलेटर</a> में पूरा ख़र्च देख लें। ब्याज अक्सर चौंका देता है।</li>
                        <li>पहले बचत, फिर ख़र्च। हर महीने छोटी <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> से आदत भी बनती है और मुश्किल वक़्त का सहारा भी।</li>
                        <li>हर महीने जो सच में इस्तेमाल करते हैं उसकी सूची बनाएं। बाक़ी सब्सक्रिप्शन और ऐड-ऑन बंद करें।</li>
                    </ul>''',
        'bn': '''<h2>সহজ জীবন, নিয়মিত সঞ্চয়, দামি ধার থেকে দূরে</h2>
                    <p>গান্ধীজি পরিচিত ছিলেন তাঁর সাদামাটা জীবনের জন্য। সব ছেড়ে দিতে হবে না, কিন্তু টাকাপয়সায় একটু সরলতা অনেক কাজে দেয়:</p>
                    <ul>
                        <li>দরকারের নয়, শুধু শখের জিনিসের জন্য লোন নেওয়ার আগে <a href="/bn/emi-calculator-online">EMI ক্যালকুলেটরে</a> মোট খরচটা দেখে নিন। সুদের অঙ্ক অনেক সময় চমকে দেয়।</li>
                        <li>আগে সঞ্চয়, পরে খরচ। প্রতি মাসে ছোট একটা <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> অভ্যেসও গড়ে, বিপদের দিনের ভরসাও হয়।</li>
                        <li>প্রতি মাসে সত্যিই যা ব্যবহার করেন তার একটা তালিকা করুন। বাকি সাবস্ক্রিপশন আর অ্যাড-অন বন্ধ করুন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Gandhi Jayanti in {YEAR}?', f'Gandhi Jayanti is on Saturday, 2 October {YEAR}. It falls on 2 October every year and is a national holiday in India.'),
               ('Why is Gandhi Jayanti celebrated?', 'It marks the birth anniversary of Mahatma Gandhi, born on 2 October 1869 in Porbandar, Gujarat, who led India\'s freedom movement through non-violent protest. The United Nations observes 2 October as the International Day of Non-Violence.'),
               ('Whose other birthday falls on 2 October?', 'Lal Bahadur Shastri, India\'s second Prime Minister, was also born on 2 October (in 1904), so many people remember both leaders on this day.'),
               ('Can I make a Gandhi Jayanti card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a message and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में गांधी जयंती कब है?', f'गांधी जयंती शनिवार, 2 अक्टूबर {YEAR} को है। यह हर साल 2 अक्टूबर को आती है और भारत में राष्ट्रीय अवकाश है।'),
               ('गांधी जयंती क्यों मनाई जाती है?', 'यह महात्मा गांधी की जयंती है, जिनका जन्म 2 अक्टूबर 1869 को गुजरात के पोरबंदर में हुआ था और जिन्होंने अहिंसक आंदोलन से भारत की आज़ादी की लड़ाई का नेतृत्व किया। संयुक्त राष्ट्र 2 अक्टूबर को अंतरराष्ट्रीय अहिंसा दिवस के रूप में मनाता है।'),
               ('2 अक्टूबर को और किसकी जयंती है?', 'भारत के दूसरे प्रधानमंत्री लाल बहादुर शास्त्री का जन्म भी 2 अक्टूबर (1904) को हुआ था, इसलिए इस दिन दोनों नेताओं को याद किया जाता है।'),
               ('क्या अपने नाम के साथ गांधी जयंती कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, संदेश और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে গান্ধী জয়ন্তী কবে?', f'গান্ধী জয়ন্তী শনিবার, 2 অক্টোবর {YEAR}। প্রতি বছর 2 অক্টোবরেই পালিত হয়, ভারতে এটি জাতীয় ছুটির দিন।'),
               ('গান্ধী জয়ন্তী কেন পালন করা হয়?', 'এদিন মহাত্মা গান্ধীর জন্মদিন। 2 অক্টোবর 1869-এ গুজরাতের পোরবন্দরে তাঁর জন্ম। অহিংস আন্দোলনের পথে তিনি ভারতের স্বাধীনতা সংগ্রামে নেতৃত্ব দেন। রাষ্ট্রসংঘ 2 অক্টোবরকে আন্তর্জাতিক অহিংসা দিবস হিসেবে পালন করে।'),
               ('2 অক্টোবর আর কার জন্মদিন?', 'ভারতের দ্বিতীয় প্রধানমন্ত্রী লাল বাহাদুর শাস্ত্রীর জন্মও 2 অক্টোবর (1904 সালে), তাই এদিন দুজনকেই স্মরণ করা হয়।'),
               ('নিজের নাম দিয়ে গান্ধী জয়ন্তীর কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নিজের নাম লিখুন, বার্তা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['durga-puja'] = dict(
    slug='durga-puja-wishes', motif='lotus', iso=f'{YEAR}-10-05',
    palettes=[['#991b1b', '#dc2626', '#ffffff', '#fde047'], ['#7c2d12', '#c2410c', '#ffffff', '#fef3c7'], ['#4c1d95', '#be185d', '#ffffff', '#fcd34d']],
    name=('Durga Puja', 'दुर्गा पूजा', 'দুর্গাপূজা'),
    card=('Happy Durga Puja', 'दुर्गा पूजा की शुभकामनाएं', 'শারদীয়ার শুভেচ্ছা'),
    h1=('Durga Puja Wishes', 'दुर्गा पूजा की शुभकामनाएं', 'দুর্গাপূজার শুভেচ্ছা ও শারদীয়ার শুভেচ্ছা বার্তা'),
    date=(f'Tuesday, 5 October (Shashthi) to Saturday, 9 October {YEAR} (Dashami): Saptami 6 Oct, Ashtami 7 Oct, Navami 8 Oct. Some panjikas may differ by a day.',
          f'मंगलवार, 5 अक्टूबर (षष्ठी) से शनिवार, 9 अक्टूबर {YEAR} (दशमी) तक: सप्तमी 6, अष्टमी 7, नवमी 8 अक्टूबर। कुछ पंचांगों में एक दिन का अंतर हो सकता है।',
          f'মঙ্গলবার, 5 অক্টোবর (ষষ্ঠী) থেকে শনিবার, 9 অক্টোবর {YEAR} (দশমী): সপ্তমী 6, অষ্টমী 7, নবমী 8 অক্টোবর। পঞ্জিকাভেদে এক দিনের তফাত হতে পারে, স্থানীয় পঞ্জিকা দেখে নিন।'),
    sections={
        'en': [('Short Durga Puja wishes', [
            'Happy Durga Puja! May Maa Durga bless your home with strength, peace and plenty.',
            'Dhaak, dhunuchi, new clothes and old friends. Wishing you the happiest Pujo ever!',
            'May the Mother destroy every worry in your life and fill it with courage. Shubho Sharodiya.',
            'Five days of lights, prayers and bhog. Happy Durga Puja to you and your family.',
            'Ma is home! Wishing you a joyful, safe and delicious Pujo. Shubho Sharodiya.']),
            ('For family', [
            'To my family: Pujo is not Pujo without all of us under one roof. Shubho Sharodiya, with love.',
            'Ma, Baba: may the Goddess give you good health and every reason to smile this Pujo.',
            'Wishing our family Ashtami anjali together, Navami bhog together and a hundred laughs in between.']),
            ('For friends and pandal-hopping', [
            'Comfortable shoes, a full phone battery and you. Ready for pandal-hopping? Happy Durga Puja!',
            'May your queues be short, your phuchka spicy and your Pujo photos perfect. Shubho Sharodiya!',
            'Saptami to Dashami, every pandal is better with you. Happy Pujo, friend.']),
            ('For those away from home', [
            'Celebrating Pujo far from home? May your local pandal feel like your para back home. Shubho Sharodiya.',
            'Different city, same dhaak, same Ma. Happy Durga Puja to every Bengali celebrating away from home.',
            'Miss you this Pujo. Saving you a plate of bhog for when you are back. Happy Durga Puja.']),
            ('For colleagues and customers', [
            'Happy Durga Puja to our customers. May the Goddess bless your family with health, happiness and prosperity.',
            'Wishing the team a wonderful Pujo break. Rest well, eat well and come back recharged!',
            'Thank you for your trust all year. Shubho Sharodiya from all of us.']),
            ('Durga Puja WhatsApp status', [
            'Dhaak is playing. Ma is home. Shubho Sharodiya.',
            'Pandal-hopping mode: ON.',
            'Ashtami anjali done. Bhog next. Happy Durga Puja!',
            'Five days a year, home everywhere. Happy Pujo.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'दुर्गा पूजा की हार्दिक शुभकामनाएं! मां दुर्गा आपके घर को शक्ति, शांति और समृद्धि दें।',
            'ढाक की थाप, नए कपड़े और पुराने दोस्त। आपकी पूजा सबसे ख़ुशहाल हो!',
            'मां आपकी हर चिंता दूर करें और जीवन हिम्मत से भर दें। दुर्गा पूजा की शुभकामनाएं।',
            'रोशनी, प्रार्थना और भोग के पांच दिन। आपको और आपके परिवार को शुभ दुर्गा पूजा।',
            'मां घर आई हैं! आपको आनंद और सुरक्षा भरी पूजा की शुभकामनाएं।']),
            ('परिवार के लिए', [
            'मेरे परिवार को: जब तक हम सब एक छत के नीचे न हों, पूजा अधूरी है। ढेर सारे प्यार के साथ शुभ दुर्गा पूजा।',
            'मां-पापा, देवी आपको अच्छी सेहत और मुस्कुराने की हर वजह दें। दुर्गा पूजा की शुभकामनाएं।',
            'अष्टमी की अंजलि साथ, नवमी का भोग साथ और बीच में ढेर सारी हंसी। परिवार को शुभ दुर्गा पूजा।']),
            ('दोस्तों और पंडाल घूमने वालों के लिए', [
            'आरामदायक जूते, फ़ुल चार्ज फ़ोन और तुम। पंडाल घूमने चलें? दुर्गा पूजा की शुभकामनाएं!',
            'लाइनें छोटी हों, पुचके तीखे हों और पूजा की हर फ़ोटो शानदार हो। शुभ दुर्गा पूजा!',
            'सप्तमी से दशमी तक, हर पंडाल तुम्हारे साथ ही अच्छा लगता है। हैप्पी पूजा, दोस्त।']),
            ('घर से दूर रहने वालों के लिए', [
            'घर से दूर पूजा मना रहे हैं? आपके शहर का पंडाल भी अपने मोहल्ले जैसा लगे। दुर्गा पूजा की शुभकामनाएं।',
            'शहर अलग, पर ढाक वही, मां वही। घर से दूर पूजा मनाने वाले हर किसी को शुभकामनाएं।',
            'इस पूजा तुम्हारी बहुत याद आएगी। लौटोगे तो तुम्हारे हिस्से का भोग रखा मिलेगा।']),
            ('साथियों और ग्राहकों के लिए', [
            'हमारे सभी ग्राहकों को दुर्गा पूजा की शुभकामनाएं। मां आपके परिवार को सेहत, ख़ुशी और समृद्धि दें।',
            'टीम को पूजा की छुट्टियों की शुभकामनाएं। अच्छे से आराम करें, अच्छा खाएं और नई ऊर्जा के साथ लौटें!',
            'पूरे साल के भरोसे के लिए धन्यवाद। हम सबकी ओर से शुभ दुर्गा पूजा।']),
            ('व्हाट्सऐप स्टेटस', [
            'ढाक बज रहा है, मां घर आई हैं। शुभ दुर्गा पूजा।',
            'पंडाल हॉपिंग मोड: ऑन।',
            'अष्टमी की अंजलि हो गई, अब भोग की बारी!',
            'साल के पांच दिन, हर जगह घर जैसा। शुभ दुर्गा पूजा।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শারদীয়ার শুভেচ্ছা! মা দুর্গা তোমার ঘর ভরিয়ে দিন শক্তি, শান্তি আর সমৃদ্ধিতে।',
            'ঢাকের বোল, ধুনুচির ধোঁয়া, নতুন জামা আর পুরনো বন্ধু। পুজো খুব ভালো কাটুক!',
            'মা এসেছেন ঘরে। সবাইকে দুর্গাপূজার আন্তরিক শুভেচ্ছা ও অভিনন্দন।',
            'মা তোমার সব দুশ্চিন্তা দূর করে মনটা সাহসে ভরে দিন। শুভ শারদীয়া।',
            'আলো, অঞ্জলি আর ভোগের পাঁচটা দিন। তোমাকে ও তোমার পরিবারকে শারদীয়ার প্রীতি ও শুভেচ্ছা।',
            'এক বছরের অপেক্ষা শেষ, মা এলেন। শুভ দুর্গাপূজা!']),
            ('পরিবারের জন্য', [
            'আমার পরিবারকে: সবাই এক ছাদের নিচে না থাকলে পুজো পুজো লাগে না। অনেক ভালোবাসা নিয়ে শারদীয়ার শুভেচ্ছা।',
            'মা, বাবা: দেবী তোমাদের ভালো রাখুন, সুস্থ রাখুন, হাসিখুশি রাখুন। শুভ শারদীয়া।',
            'অষ্টমীর অঞ্জলি একসঙ্গে, নবমীর ভোগ একসঙ্গে, আর মাঝে অজস্র হাসি। পরিবারের সবাইকে দুর্গাপূজার শুভেচ্ছা।',
            'ঠাকুমার হাতের নাড়ু আর দাদুর পুজোর গল্প ছাড়া পুজো অসম্পূর্ণ। তোমাদের প্রণাম, শুভ শারদীয়া।']),
            ('বন্ধুদের জন্য', [
            'নতুন জামা, পুরনো আড্ডা আর তুই। এবারের পুজোটা জমিয়ে দিতে হবে! শারদীয়ার শুভেচ্ছা।',
            'স্কুলের বন্ধুরা মিলে আবার সেই পাড়ার প্যান্ডেলে বসব। শুভ দুর্গাপূজা রে!',
            'তোর পুজো কাটুক রোল, ফুচকা আর রাত জাগা আড্ডায়। ডায়েটটা দশমীর পরে ভাবিস। শুভ শারদীয়া!',
            'যত দূরেই থাকিস, অষ্টমীর সকালে একটা ফোন যেন আসে। দুর্গাপূজার শুভেচ্ছা নিস।']),
            ('ঠাকুর দেখা আর প্যান্ডেল হপিংয়ের জন্য', [
            'আরামের জুতো, ফুল চার্জ ফোন আর তুই। ঠাকুর দেখতে বেরোবি তো? শুভ শারদীয়া!',
            'লাইন হোক ছোট, ফুচকা হোক ঝাল, আর পুজোর প্রতিটা ছবি হোক দারুণ। দুর্গাপূজার শুভেচ্ছা!',
            'উত্তর থেকে দক্ষিণ, সারা রাত ঠাকুর দেখা আর ভোরে চা। এবারের পুজোও হোক এমনই। শুভ শারদীয়া।',
            'সপ্তমী থেকে দশমী, প্রতিটা প্যান্ডেল তোর সঙ্গেই সবচেয়ে ভালো লাগে। শুভ পুজো, বন্ধু।']),
            ('প্রবাসী বাঙালিদের জন্য', [
            'এবারের পুজো বাংলার বাইরে? তোমার শহরের প্যান্ডেলটাও যেন পাড়ার পুজোর মতো আপন লাগে। শারদীয়ার শুভেচ্ছা।',
            'শহর আলাদা, কিন্তু ঢাক এক, মা এক। দেশ-বিদেশের সব প্রবাসী বাঙালিকে দুর্গাপূজার শুভেচ্ছা।',
            'এবার পুজোয় তোকে খুব মিস করব। ফিরলে তোর ভাগের ভোগ তোলা রইল। শুভ শারদীয়া।',
            'ভিডিও কলে অঞ্জলি দেখা আর মায়ের হাতের রান্নার গন্ধ মনে করা, প্রবাসের পুজো এমনই। তবু মা সবার কাছে আসেন। শুভ শারদীয়া।']),
            ('সহকর্মীদের জন্য', [
            'পুরো টিমকে পুজোর ছুটির শুভেচ্ছা। ভালো করে বিশ্রাম নিন, প্রাণভরে খান আর নতুন উদ্যমে ফিরুন!',
            'আপনাকে ও আপনার পরিবারকে শারদীয়ার আন্তরিক শুভেচ্ছা। পুজো আনন্দে কাটুক।']),
            ('গ্রাহকদের জন্য', [
            'আমাদের সব গ্রাহককে দুর্গাপূজার শুভেচ্ছা। মা আপনার পরিবারকে দিন সুস্বাস্থ্য, আনন্দ আর সমৃদ্ধি।',
            'সারা বছর ভরসা রাখার জন্য ধন্যবাদ। আমাদের সবার তরফে শুভ শারদীয়া।',
            'এই শারদোৎসবে আপনার ঘরে আসুক নতুন আলো, আর আপনার প্রতিটা পরিকল্পনা পূর্ণ হোক। দুর্গাপূজার শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ঢাক বাজছে, মা এসেছেন। শুভ শারদীয়া।',
            'প্যান্ডেল হপিং মোড: অন।',
            'অষ্টমীর অঞ্জলি শেষ, এবার ভোগ!',
            'বছরে পাঁচটা দিন, যেখানেই থাকি, সেটাই বাড়ি। শুভ দুর্গাপূজা।',
            'নতুন জামা, পুরনো বন্ধু, সেই একই আনন্দ। শারদীয়ার শুভেচ্ছা।'])],
    },
    money={
        'en': f'''<h2>Got a Puja bonus? Enjoy some, grow the rest</h2>
                    <p>Pujo is for new clothes, good food and gifts, so do enjoy it. Just decide in advance how much of the bonus is for spending. ₹10,000 of it kept invested for 10 years grows to about <b>{inr(PUJA_LUMP)}</b>, and a ₹1,000 monthly SIP for 10 years to about <b>{inr(PUJA_SIP)}</b>, at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li>Split it before you shop: one part for Pujo, one part for savings, one part for any costly debt you have.</li>
                        <li>Need the money safe within a year or two? Park it in an FD; see the maturity in the <a href="fixed-deposit-fd-calculator">FD calculator</a>.</li>
                        <li>Investing for five years or more? Try a one-time amount in the <a href="lumpsum-calculator-online">lumpsum calculator</a> or a monthly amount in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>पूजा बोनस मिला? कुछ का आनंद लें, बाक़ी बढ़ने दें</h2>
                    <p>पूजा नए कपड़ों, अच्छे खाने और तोहफ़ों का समय है, तो ज़रूर आनंद लें। बस पहले तय कर लें कि बोनस का कितना हिस्सा ख़र्च के लिए है। उसमें से ₹10,000 को 10 साल निवेश में रखें तो लगभग <b>{inr(PUJA_LUMP)}</b>, और 10 साल तक ₹1,000 महीने की SIP लगभग <b>{inr(PUJA_SIP)}</b> बन सकती है, अनुमानित 12% सालाना पर (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li>ख़रीदारी से पहले बांट लें: एक हिस्सा पूजा के लिए, एक बचत के लिए, एक किसी महंगे क़र्ज़ को चुकाने के लिए।</li>
                        <li>पैसा एक-दो साल में चाहिए? FD में रखें; मैच्योरिटी <a href="/hi/fixed-deposit-fd-calculator">FD कैलकुलेटर</a> में देखें।</li>
                        <li>पांच साल या उससे ज़्यादा के लिए निवेश? एकमुश्त रकम <a href="/hi/lumpsum-calculator-online">लमसम कैलकुलेटर</a> में या हर महीने की रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                    </ul>''',
        'bn': f'''<h2>পুজোর বোনাস পেলেন? কিছুটা আনন্দে, বাকিটা সঞ্চয়ে</h2>
                    <p>পুজো মানে নতুন জামা, ভালো খাওয়া আর উপহার, তাই প্রাণভরে আনন্দ করুন। শুধু আগে থেকে ঠিক করে নিন বোনাসের কতটা খরচের জন্য। তার থেকে ₹10,000 যদি 10 বছর বিনিয়োগে থাকে, তা হতে পারে প্রায় <b>{inr(PUJA_LUMP)}</b>, আর 10 বছর ধরে মাসে ₹1,000-এর SIP প্রায় <b>{inr(PUJA_SIP)}</b>, আনুমানিক বছরে 12% রিটার্নে (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li>কেনাকাটার আগেই ভাগ করে নিন: এক ভাগ পুজোর জন্য, এক ভাগ সঞ্চয়ে, এক ভাগ কোনো দামি ধার শোধে।</li>
                        <li>টাকাটা এক-দু বছরের মধ্যে দরকার? FD-তে রাখুন; মেয়াদশেষে কত পাবেন দেখুন <a href="/bn/fixed-deposit-fd-calculator">FD ক্যালকুলেটরে</a>।</li>
                        <li>পাঁচ বছর বা তার বেশি সময়ের বিনিয়োগ? এককালীন অঙ্ক দেখুন <a href="/bn/lumpsum-calculator-online">লামসাম ক্যালকুলেটরে</a>, মাসিক অঙ্ক <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Durga Puja in {YEAR}?', f'Durga Puja runs from Shashthi on Tuesday, 5 October to Dashami on Saturday, 9 October {YEAR}: Saptami on 6 October, Ashtami on 7 October and Navami on 8 October. Panjikas can differ by a day, so check your local calendar for exact timings.'),
               ('Why is Durga Puja celebrated?', 'Durga Puja celebrates Goddess Durga, who in the scriptures defeats the demon Mahishasura. In Bengal she is also welcomed as a daughter returning to her parents\' home with her children, Lakshmi, Saraswati, Ganesh and Kartik, before leaving on Dashami.'),
               ('Is Durga Puja recognised by UNESCO?', 'Yes. Durga Puja in Kolkata was added to UNESCO\'s Representative List of the Intangible Cultural Heritage of Humanity in 2021.'),
               ('Can I make a Shubho Sharodiya card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में दुर्गा पूजा कब है?', f'दुर्गा पूजा मंगलवार, 5 अक्टूबर (षष्ठी) से शनिवार, 9 अक्टूबर {YEAR} (दशमी) तक है: सप्तमी 6, अष्टमी 7 और नवमी 8 अक्टूबर को। पंचांगों में एक दिन का अंतर हो सकता है, सही समय के लिए स्थानीय पंचांग देखें।'),
               ('दुर्गा पूजा क्यों मनाई जाती है?', 'दुर्गा पूजा मां दुर्गा का पर्व है, जिन्होंने शास्त्रों के अनुसार महिषासुर का वध किया। बंगाल में उन्हें ऐसी बेटी के रूप में भी पूजा जाता है जो अपने बच्चों लक्ष्मी, सरस्वती, गणेश और कार्तिक के साथ मायके आती हैं और दशमी को विदा होती हैं।'),
               ('क्या दुर्गा पूजा को यूनेस्को की मान्यता मिली है?', 'हां। कोलकाता की दुर्गा पूजा को 2021 में यूनेस्को की मानवता की अमूर्त सांस्कृतिक विरासत की सूची में शामिल किया गया।'),
               ('क्या अपने नाम के साथ दुर्गा पूजा कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে দুর্গাপূজা কবে?', f'দুর্গাপূজা মঙ্গলবার, 5 অক্টোবর (ষষ্ঠী) থেকে শনিবার, 9 অক্টোবর {YEAR} (দশমী): সপ্তমী 6, অষ্টমী 7 আর নবমী 8 অক্টোবর। পঞ্জিকাভেদে এক দিনের তফাত হতে পারে, সঠিক সময়ের জন্য স্থানীয় পঞ্জিকা দেখে নিন।'),
               ('দুর্গাপূজা কেন পালন করা হয়?', 'দুর্গাপূজা দেবী দুর্গার আরাধনা, শাস্ত্রমতে যিনি মহিষাসুরকে বধ করেন। বাংলায় তিনি ঘরের মেয়েও, যিনি ছেলেমেয়ে লক্ষ্মী, সরস্বতী, গণেশ আর কার্তিককে নিয়ে বাপের বাড়ি আসেন, আর দশমীতে ফিরে যান।'),
               ('দুর্গাপূজা কি ইউনেস্কোর স্বীকৃতি পেয়েছে?', 'হ্যাঁ। কলকাতার দুর্গাপূজা 2021 সালে ইউনেস্কোর মানবতার অধরা সাংস্কৃতিক ঐতিহ্যের তালিকায় জায়গা পেয়েছে।'),
               ('শারদীয়ার শুভেচ্ছা লেখা কার্ডে নিজের নাম দেওয়া যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে, আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['dussehra'] = dict(
    slug='dussehra-wishes', motif='sun', iso=f'{YEAR}-10-09',
    palettes=[['#9a3412', '#ea580c', '#ffffff', '#fde047'], ['#7f1d1d', '#b91c1c', '#ffffff', '#fdba74'], ['#713f12', '#a16207', '#ffffff', '#fef08a']],
    name=('Dussehra', 'दशहरा', 'বিজয়া দশমী'),
    card=('Happy Dussehra', 'दशहरा की हार्दिक शुभकामनाएं', 'শুভ বিজয়া'),
    h1=('Happy Dussehra Wishes', 'दशहरा की शुभकामनाएं', 'শুভ বিজয়ার শুভেচ্ছা'),
    date=(f'Saturday, 9 October {YEAR}: Vijayadashami (some Bengal panjikas may mark Bijoya Dashami a day later)',
          f'शनिवार, 9 अक्टूबर {YEAR}: विजयादशमी (कुछ पंचांगों में एक दिन का अंतर हो सकता है)',
          f'শনিবার, 9 অক্টোবর {YEAR}: বিজয়া দশমী (কিছু পঞ্জিকায় এক দিন পরে হতে পারে, স্থানীয় পঞ্জিকা দেখে নিন)'),
    sections={
        'en': [('Short Dussehra wishes', [
            'Happy Dussehra! May good always win over evil in your life, just as it did today.',
            'Burn away anger, ego and fear with the effigies tonight. Wishing you a joyful Vijayadashami.',
            'May Lord Rama bless you with courage, patience and success. Happy Dussehra.',
            'A day to celebrate every victory, big or small. Happy Vijayadashami!',
            'Shubho Bijoya! Hugs to friends, pranam to elders and sweets for everyone.']),
            ('For family', [
            'To my family: may every year bring us new victories and the same old togetherness. Happy Dussehra.',
            'Watching the Ravan Dahan with you is a tradition I never want to miss. Happy Dussehra, everyone.',
            'May our home always choose truth, kindness and patience. Happy Vijayadashami to my family.']),
            ('For friends', [
            'May your battles this year be few and your victories many. Happy Dussehra, my friend!',
            'Ramlila, fireworks and jalebi with you. That is my kind of Dussehra. Have a great one!',
            'Here is to defeating Monday mornings and every other demon in your life. Happy Dussehra!']),
            ('Shubho Bijoya (for Bengali friends)', [
            'Shubho Bijoya! Ma leaves today, but she leaves her blessings in every home. See you next year, Ma.',
            'Pranam to all elders and love to everyone younger. Shubho Bijoya, with a box of sweets on the way!',
            'The dhaak is quieter, the hearts are full. Asche bochor abar hobe! Shubho Bijoya.']),
            ('For colleagues and customers', [
            'Happy Dussehra from our team. May this Vijayadashami mark a winning start to every plan you have.',
            'Wishing you and your family a blessed Dussehra and a year of steady progress.',
            'Thank you for your trust. May your home always be full of good news. Happy Vijayadashami.']),
            ('Dussehra WhatsApp status', [
            'Good wins. Always. Happy Dussehra.',
            'Let the ego burn with Ravan. Happy Vijayadashami.',
            'Shubho Bijoya. Asche bochor abar hobe!',
            'New victories start today. Happy Dussehra.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'दशहरा की हार्दिक शुभकामनाएं! आपके जीवन में हमेशा अच्छाई की बुराई पर जीत हो।',
            'आज रावण के साथ अपने ग़ुस्से, अहंकार और डर को भी जला दें। विजयादशमी की शुभकामनाएं।',
            'प्रभु श्रीराम आपको साहस, धैर्य और सफलता दें। शुभ दशहरा।',
            'हर छोटी-बड़ी जीत का जश्न मनाने का दिन। विजयादशमी मुबारक!',
            'असत्य पर सत्य की जीत का पर्व आपके घर में ख़ुशियां लाए। जय श्रीराम।']),
            ('परिवार के लिए', [
            'मेरे परिवार को: हर साल नई जीत लाए और हमारा साथ वैसा ही बना रहे। दशहरा की शुभकामनाएं।',
            'आप सबके साथ रावण दहन देखना वो परंपरा है जिसे मैं कभी छोड़ना नहीं चाहता। शुभ दशहरा।',
            'हमारे घर में हमेशा सच, दया और धैर्य का साथ रहे। परिवार को विजयादशमी की शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'इस साल तुम्हारी लड़ाइयां कम हों और जीतें ज़्यादा। दशहरा मुबारक, दोस्त!',
            'रामलीला, आतिशबाज़ी और तुम्हारे साथ जलेबी। यही है मेरा दशहरा। ख़ूब मज़े करो!',
            'सोमवार की सुबह से लेकर हर मुश्किल रूपी रावण पर तुम्हारी जीत हो। हैप्पी दशहरा!']),
            ('बंगाली दोस्तों के लिए शुभ बिजया', [
            'शुभ बिजया! मां आज विदा हो रही हैं, पर हर घर में अपना आशीर्वाद छोड़ जाती हैं।',
            'सभी बड़ों को प्रणाम और छोटों को ढेर सारा प्यार। शुभ बिजया, मिठाई का डिब्बा रास्ते में है!',
            'ढाक धीमा हुआ, पर दिल भरे हुए हैं। अगले बरस फिर आना, मां। शुभ बिजया।']),
            ('साथियों और ग्राहकों के लिए', [
            'हमारी टीम की ओर से दशहरा की शुभकामनाएं। यह विजयादशमी आपकी हर योजना की जीत भरी शुरुआत बने।',
            'आपको और आपके परिवार को शुभ दशहरा और लगातार तरक़्क़ी भरे साल की शुभकामनाएं।',
            'आपके भरोसे के लिए धन्यवाद। आपके घर में हमेशा अच्छी ख़बरें आती रहें। विजयादशमी की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'अच्छाई की जीत, हमेशा। शुभ दशहरा।',
            'अहंकार जले रावण के साथ। विजयादशमी की शुभकामनाएं।',
            'शुभ बिजया। अगले बरस फिर आना, मां!',
            'नई जीत आज से शुरू। दशहरा मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ বিজয়া! বড়দের প্রণাম, ছোটদের ভালোবাসা, আর সবার জন্য মিষ্টিমুখ।',
            'মা আজ কৈলাসে ফিরছেন, রেখে যাচ্ছেন আশীর্বাদ। আসছে বছর আবার হবে! শুভ বিজয়া।',
            'চোখে জল, মনে আনন্দ, হাতে নারকেল নাড়ু। সবাইকে বিজয়ার প্রীতি ও শুভেচ্ছা।',
            'জীবনে সব সময় শুভর জয় হোক। শুভ বিজয়া দশমী।',
            'সিঁদুরে রাঙা মুখ, ঢাকের শেষ বোল আর কোলাকুলি। শুভ বিজয়া।']),
            ('বড়দের প্রণাম জানাতে', [
            'জেঠু, জেঠিমা: বিজয়ার প্রণাম নেবেন। আপনাদের আশীর্বাদ যেন সারা বছর মাথার ওপর থাকে।',
            'দাদু, ঠাকুমা: এবার বিজয়ায় সামনে গিয়ে প্রণাম করতে পারলাম না, তাই ফোনেই প্রণাম পাঠালাম। ভালো থেকো।',
            'মা, বাবা: তোমাদের বিজয়ার প্রণাম। মিষ্টির প্লেট সাজিয়ে রেখো, সন্ধেবেলা সবাই আসছি।']),
            ('পরিবার ও আত্মীয়দের জন্য', [
            'আমার পরিবারকে: প্রতি বছর আসুক নতুন জয়, আর থাকুক সেই একই একসঙ্গে থাকা। শুভ বিজয়া।',
            'বিজয়ার কোলাকুলি, মিষ্টি আর আড্ডা, সবকিছু তোমাদের সঙ্গে। আত্মীয়স্বজন সবাইকে শুভ বিজয়া।',
            'সিঁদুর খেলার লাল রঙ সারা বছর তোমার জীবনে আনন্দ হয়ে থাকুক। বৌদি, দিদি, সবাইকে শুভ বিজয়া।']),
            ('বন্ধুদের জন্য', [
            'পুজো শেষ, মন খারাপ, তবু তুই আছিস। চল, বিজয়ার মিষ্টি খেতে যাই। শুভ বিজয়া রে!',
            'এ বছর তোর লড়াই কম হোক আর জয় বেশি। বিজয়ার অনেক শুভেচ্ছা, বন্ধু।',
            'বিসর্জনের নাচ, শেষ রাতের ফুচকা, আর আসছে বছরের প্ল্যান। শুভ বিজয়া!']),
            ('সহকর্মী ও গ্রাহকদের জন্য', [
            'আমাদের সব গ্রাহককে শুভ বিজয়া ও দশেরার শুভেচ্ছা। আপনার প্রতিটা পরিকল্পনার জয় হোক।',
            'পুরো টিমকে বিজয়ার শুভেচ্ছা। পুজোর পরে নতুন উদ্যমে আবার একসঙ্গে এগিয়ে চলি।',
            'আপনার ভরসার জন্য ধন্যবাদ। আপনার ঘরে সারা বছর থাকুক সুখবর। শুভ বিজয়া।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'শুভ বিজয়া। আসছে বছর আবার হবে!',
            'মা ফিরছেন, আশীর্বাদ রইল। শুভ বিজয়া।',
            'প্রণাম, কোলাকুলি, মিষ্টিমুখ। বিজয়ার শুভেচ্ছা।',
            'সিঁদুর খেলা শেষ, অপেক্ষা শুরু। শুভ বিজয়া দশমী।'])],
    },
    money={
        'en': '''<h2>This Vijayadashami, win the war on costly debt</h2>
                    <p>Dussehra is about victory over what holds us back. For many families that is a credit card balance or a personal loan. A simple plan:</p>
                    <ul>
                        <li>List every loan with its interest rate. Pay the minimum on all, and put every spare rupee into the costliest one first, usually credit card dues and personal loans.</li>
                        <li>See how much a part-prepayment or a shorter tenure saves in the <a href="personal-loan-emi-calculator">personal loan EMI calculator</a>.</li>
                        <li>Thinking of a festive loan for a phone or appliance? Check the total interest in the <a href="emi-calculator-online">EMI calculator</a> before you sign.</li>
                    </ul>''',
        'hi': '''<h2>इस विजयादशमी, महंगे क़र्ज़ पर जीत</h2>
                    <p>दशहरा उस पर जीत का पर्व है जो हमें पीछे रोकता है। कई परिवारों के लिए यह क्रेडिट कार्ड का बकाया या पर्सनल लोन होता है। एक आसान योजना:</p>
                    <ul>
                        <li>हर लोन और उसकी ब्याज दर की सूची बनाएं। सब पर न्यूनतम भुगतान करें और बची हुई हर रकम सबसे महंगे क़र्ज़ में डालें, आम तौर पर क्रेडिट कार्ड और पर्सनल लोन।</li>
                        <li>पार्ट-प्रीपेमेंट या कम अवधि से कितनी बचत होगी, <a href="/hi/personal-loan-emi-calculator">पर्सनल लोन EMI कैलकुलेटर</a> में देखें।</li>
                        <li>त्योहार पर फ़ोन या सामान के लिए लोन सोच रहे हैं? साइन करने से पहले <a href="/hi/emi-calculator-online">EMI कैलकुलेटर</a> में कुल ब्याज देखें।</li>
                    </ul>''',
        'bn': '''<h2>এই বিজয়ায় দামি ধারের বিরুদ্ধে জয়</h2>
                    <p>বিজয়া দশমী মানে যা আমাদের পিছিয়ে রাখে তার ওপর জয়। অনেক পরিবারের কাছে সেটা ক্রেডিট কার্ডের বকেয়া বা পার্সোনাল লোন। একটা সহজ পরিকল্পনা:</p>
                    <ul>
                        <li>প্রতিটা লোন আর তার সুদের হারের তালিকা করুন। সবগুলোয় ন্যূনতম কিস্তি দিন, আর বাড়তি প্রতিটা টাকা আগে সবচেয়ে দামি ধারে দিন, সাধারণত ক্রেডিট কার্ড আর পার্সোনাল লোন।</li>
                        <li>আংশিক আগাম শোধ বা কম মেয়াদে কত বাঁচবে, দেখুন <a href="/bn/personal-loan-emi-calculator">পার্সোনাল লোন EMI ক্যালকুলেটরে</a>।</li>
                        <li>পুজোর অফারে ফোন বা জিনিসের জন্য লোন ভাবছেন? সই করার আগে <a href="/bn/emi-calculator-online">EMI ক্যালকুলেটরে</a> মোট সুদটা দেখে নিন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Dussehra in {YEAR}?', f'Dussehra (Vijayadashami) is on Saturday, 9 October {YEAR}, the day after Navratri ends. Some Bengal panjikas may mark Bijoya Dashami a day later, so check your local calendar.'),
               ('Why is Dussehra celebrated?', 'Dussehra celebrates the victory of good over evil: Lord Rama\'s victory over Ravana, and Goddess Durga\'s victory over Mahishasura. In many towns Ramlila plays end with the burning of effigies of Ravana, Meghnad and Kumbhakarna.'),
               ('What is Bijoya Dashami?', 'In Bengal, Dashami is the last day of Durga Puja, when the idols are immersed. Married women play sindoor khela, and families visit elders to touch their feet, embrace friends and share sweets, wishing each other "Shubho Bijoya".'),
               ('Can I make a Dussehra card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में दशहरा कब है?', f'दशहरा (विजयादशमी) शनिवार, 9 अक्टूबर {YEAR} को है, नवरात्रि ख़त्म होने के अगले दिन। कुछ पंचांगों में एक दिन का अंतर हो सकता है।'),
               ('दशहरा क्यों मनाया जाता है?', 'दशहरा बुराई पर अच्छाई की जीत का पर्व है: भगवान राम की रावण पर विजय और मां दुर्गा की महिषासुर पर विजय। कई शहरों में रामलीला का समापन रावण, मेघनाद और कुंभकर्ण के पुतलों के दहन से होता है।'),
               ('बिजया दशमी क्या है?', 'बंगाल में दशमी दुर्गा पूजा का आख़िरी दिन है, जब प्रतिमाओं का विसर्जन होता है। विवाहित महिलाएं सिंदूर खेला करती हैं, और लोग बड़ों के पैर छूकर, गले मिलकर और मिठाई बांटकर "शुभ बिजया" कहते हैं।'),
               ('क्या अपने नाम के साथ दशहरा कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে বিজয়া দশমী কবে?', f'বিজয়া দশমী (দশেরা) শনিবার, 9 অক্টোবর {YEAR}। কিছু পঞ্জিকায় এক দিন পরে হতে পারে, তাই স্থানীয় পঞ্জিকা দেখে নিন।'),
               ('বিজয়া দশমীতে কী হয়?', 'দশমী দুর্গাপূজার শেষ দিন। দর্পণ বিসর্জনের পর বিবাহিত মহিলারা মাকে বরণ করে সিঁদুর খেলেন, তারপর প্রতিমা বিসর্জন। এরপর বড়দের প্রণাম, সমবয়সীদের সঙ্গে কোলাকুলি আর মিষ্টিমুখ, সঙ্গে "শুভ বিজয়া"।'),
               ('দশেরা কেন পালন করা হয়?', 'দশেরা অশুভের ওপর শুভের জয়ের উৎসব: রামচন্দ্রের রাবণ বধ আর দেবী দুর্গার মহিষাসুর বধ। উত্তর ভারতের অনেক জায়গায় রামলীলার শেষে রাবণের কুশপুতুল পোড়ানো হয়।'),
               ('নিজের নাম দিয়ে শুভ বিজয়ার কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আপনার ব্রাউজারেই তৈরি হয়।')],
    })

O['karva-chauth'] = dict(
    slug='karva-chauth-wishes', motif='moon', iso=f'{YEAR}-10-18',
    palettes=[['#7f1d1d', '#be123c', '#ffffff', '#fde68a'], ['#831843', '#db2777', '#ffffff', '#fef3c7'], ['#1e1b4b', '#6d28d9', '#ffffff', '#fcd34d']],
    name=('Karva Chauth', 'करवा चौथ', 'করওয়া চৌথ'),
    card=('Happy Karva Chauth', 'करवा चौथ की हार्दिक शुभकामनाएं', 'করওয়া চৌথের শুভেচ্ছা'),
    h1=('Karva Chauth Wishes', 'करवा चौथ की शुभकामनाएं', 'করওয়া চৌথের শুভেচ্ছা'),
    date=(f'Monday, 18 October {YEAR} (some calendars give 19 October; moonrise time varies by city)',
          f'सोमवार, 18 अक्टूबर {YEAR} (कुछ पंचांगों में 19 अक्टूबर; चांद निकलने का समय शहर के हिसाब से अलग)',
          f'সোমবার, 18 অক্টোবর {YEAR} (কিছু পঞ্জিকায় 19 অক্টোবর; চাঁদ ওঠার সময় শহরভেদে আলাদা)'),
    sections={
        'en': [('Short Karva Chauth wishes', [
            'Happy Karva Chauth! May the moon bless your love with a lifetime of togetherness.',
            'A day of faith, a night of moonlight and a bond that grows stronger every year. Happy Karva Chauth.',
            'May your fast be easy and your love story long and happy. Happy Karva Chauth.',
            'Sargi at dawn, the moon at night and love all day. Wishing you a beautiful Karva Chauth.',
            'May the moon rise early for you tonight! Happy Karva Chauth.']),
            ('For your wife', [
            'You keep a fast for me, and I promise to keep my word to you every single day. Happy Karva Chauth.',
            'Of all the moons I see tonight, the brightest one is sitting next to me. Happy Karva Chauth, my love.',
            'This year I am fasting with you. We are a team, today and always. Happy Karva Chauth.']),
            ('For your husband', [
            'Through every season, you have stood by me. Happy Karva Chauth to my partner in everything.',
            'Tonight the moon and you, both in my sieve. Happy Karva Chauth, jaan.',
            'May we keep laughing, planning and growing old together. Happy Karva Chauth.']),
            ('For newly married couples', [
            'Congratulations on your first Karva Chauth! May this be the first of many, many happy years together.',
            'First sargi, first fast, first moonrise together. Wishing the newlyweds a lovely Karva Chauth.']),
            ('For friends, sisters and colleagues', [
            'To every woman keeping the fast today: may your day pass gently and your evening glow. Happy Karva Chauth.',
            'Didi, your mehndi looks lovely and so does your smile. Happy Karva Chauth!',
            'Wishing you and your partner health, happiness and a long life together. Happy Karva Chauth.']),
            ('Karva Chauth WhatsApp status', [
            'Waiting for the moon, grateful for my sun. Happy Karva Chauth.',
            'Mehndi, moonlight and a lifetime of love.',
            'Two hearts, one moon. Happy Karva Chauth.',
            'Chand nikla? Happy Karva Chauth!'])],
        'hi': [('छोटी शुभकामनाएं', [
            'करवा चौथ की हार्दिक शुभकामनाएं! चांद आपके प्यार को उम्र भर के साथ का आशीर्वाद दे।',
            'आस्था का दिन, चांदनी की रात और हर साल गहराता रिश्ता। करवा चौथ की शुभकामनाएं।',
            'आपका व्रत आसानी से पूरा हो और आपकी जोड़ी सदा सलामत रहे। करवा चौथ मुबारक।',
            'भोर में सरगी, रात में चांद और दिन भर प्यार। आपको सुंदर करवा चौथ की शुभकामनाएं।',
            'आज चांद आपके लिए जल्दी निकले! करवा चौथ की शुभकामनाएं।']),
            ('पत्नी के लिए', [
            'तुम मेरे लिए व्रत रखती हो, और मैं वादा करता हूं कि हर दिन तुम्हारा साथ निभाऊंगा। करवा चौथ मुबारक।',
            'आज रात कितने भी चांद दिखें, सबसे ख़ूबसूरत चांद तो मेरे पास बैठा है। करवा चौथ की शुभकामनाएं।',
            'इस बार मैं भी तुम्हारे साथ व्रत रख रहा हूं। हम एक टीम हैं, आज भी और हमेशा। हैप्पी करवा चौथ।']),
            ('पति के लिए', [
            'हर मौसम में तुम मेरे साथ खड़े रहे। मेरे हमसफ़र को करवा चौथ की शुभकामनाएं।',
            'आज छलनी में चांद भी और तुम भी। करवा चौथ मुबारक, जान।',
            'हम यूं ही हंसते रहें, योजनाएं बनाते रहें और साथ-साथ बूढ़े हों। करवा चौथ की शुभकामनाएं।']),
            ('नवविवाहित जोड़ों के लिए', [
            'पहले करवा चौथ की बधाई! यह साथ के बहुत सारे ख़ुशहाल सालों की शुरुआत हो।',
            'पहली सरगी, पहला व्रत, साथ में पहला चांद। नए जोड़े को करवा चौथ की ढेरों शुभकामनाएं।']),
            ('सहेलियों, बहनों और साथियों के लिए', [
            'आज व्रत रखने वाली हर महिला को: आपका दिन आराम से कटे और शाम रोशन हो। करवा चौथ की शुभकामनाएं।',
            'दीदी, मेहंदी भी कमाल की है और मुस्कान भी। हैप्पी करवा चौथ!',
            'आपको और आपके जीवनसाथी को अच्छी सेहत, ख़ुशी और लंबे साथ की शुभकामनाएं। करवा चौथ मुबारक।']),
            ('व्हाट्सऐप स्टेटस', [
            'चांद का इंतज़ार, अपने चांद से प्यार। करवा चौथ मुबारक।',
            'मेहंदी, चांदनी और उम्र भर का साथ।',
            'दो दिल, एक चांद। करवा चौथ की शुभकामनाएं।',
            'चांद निकला क्या? हैप्पी करवा चौथ!'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'করওয়া চৌথের শুভেচ্ছা! চাঁদ তোমাদের ভালোবাসাকে আশীর্বাদ করুক সারা জীবনের সঙ্গে।',
            'বিশ্বাসের দিন, জ্যোৎস্নার রাত আর প্রতি বছর আরও গভীর হওয়া সম্পর্ক। করওয়া চৌথের শুভেচ্ছা।',
            'তোমার উপোস সহজে কাটুক, আর তোমাদের জুটি চিরকাল ভালো থাকুক। শুভ করওয়া চৌথ।',
            'ভোরে সরগি, রাতে চাঁদ আর সারা দিন ভালোবাসা। করওয়া চৌথ সুন্দর কাটুক।',
            'আজ চাঁদ যেন তোমার জন্য তাড়াতাড়ি ওঠে! করওয়া চৌথের শুভেচ্ছা।']),
            ('স্ত্রীর জন্য', [
            'তুমি আমার জন্য উপোস করো, আর আমি কথা দিচ্ছি প্রতিদিন তোমার পাশে থাকব। করওয়া চৌথের শুভেচ্ছা।',
            'আজ রাতে যত চাঁদই দেখি, সবচেয়ে সুন্দরটা আমার পাশেই বসে আছে। শুভ করওয়া চৌথ।',
            'এবার আমিও তোমার সঙ্গে উপোস করছি। আমরা এক টিম, আজও, চিরকাল।']),
            ('স্বামীর জন্য', [
            'সব ঋতুতে তুমি আমার পাশে থেকেছ। আমার জীবনসঙ্গীকে করওয়া চৌথের শুভেচ্ছা।',
            'আজ ছাঁকনিতে চাঁদও আছে, তুমিও আছ। শুভ করওয়া চৌথ।',
            'এভাবেই হাসি, পরিকল্পনা আর একসঙ্গে বুড়ো হওয়া চলুক। করওয়া চৌথের শুভেচ্ছা।']),
            ('নবদম্পতিদের জন্য', [
            'প্রথম করওয়া চৌথের অভিনন্দন! এটা হোক একসঙ্গে অনেক অনেক সুখের বছরের শুরু।',
            'প্রথম সরগি, প্রথম উপোস, একসঙ্গে প্রথম চাঁদ দেখা। নবদম্পতিকে করওয়া চৌথের শুভেচ্ছা।']),
            ('বন্ধু, দিদি ও সহকর্মীদের জন্য', [
            'আজ যাঁরা উপোস রাখছেন, সবার দিন শান্তিতে কাটুক আর সন্ধে হোক আলোয় ভরা। করওয়া চৌথের শুভেচ্ছা।',
            'দিদি, মেহেন্দিটা দারুণ হয়েছে, হাসিটাও। শুভ করওয়া চৌথ!',
            'তোমাকে আর তোমার জীবনসঙ্গীকে সুস্বাস্থ্য, আনন্দ আর দীর্ঘ সঙ্গের শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'চাঁদের অপেক্ষা, নিজের চাঁদের প্রতি ভালোবাসা। শুভ করওয়া চৌথ।',
            'মেহেন্দি, জ্যোৎস্না আর সারা জীবনের সঙ্গ।',
            'দুটো মন, একটা চাঁদ। করওয়া চৌথের শুভেচ্ছা।',
            'চাঁদ উঠল? শুভ করওয়া চৌথ!'])],
    },
    money={
        'en': '''<h2>Protect the one you pray for: plan together</h2>
                    <p>Karva Chauth is a prayer for a partner's long life. The practical side of that prayer is making sure the family is safe whatever happens. Sit down together this week:</p>
                    <ul>
                        <li>Check that the earning members have enough term life insurance to cover loans and a few years of household expenses. Compare plans from several insurers; pure term cover usually costs far less than plans that mix insurance and investment.</li>
                        <li>Both partners should know every account, policy, loan and password location. Keep it in one place in the <a href="money-hub">family money app</a>.</li>
                        <li>Plan retirement as a couple. The <a href="retirement-calculator">retirement calculator</a> shows how much you need to save each month.</li>
                        <li>Make each other the nominee where it makes sense, and update it after marriage.</li>
                    </ul>''',
        'hi': '''<h2>जिसके लिए व्रत, उसकी सुरक्षा भी: मिलकर योजना बनाएं</h2>
                    <p>करवा चौथ जीवनसाथी की लंबी उम्र की प्रार्थना है। इस प्रार्थना का व्यावहारिक पहलू है कि कुछ भी हो, परिवार सुरक्षित रहे। इस हफ़्ते साथ बैठकर ये काम करें:</p>
                    <ul>
                        <li>देखें कि कमाने वाले सदस्यों के पास इतना टर्म लाइफ़ इंश्योरेंस है कि लोन और कुछ साल का घर ख़र्च निकल जाए। कई कंपनियों के प्लान की तुलना करें; सिर्फ़ टर्म कवर आम तौर पर बीमा और निवेश मिले प्लान से काफ़ी सस्ता होता है।</li>
                        <li>दोनों को हर खाते, पॉलिसी, लोन और ज़रूरी काग़ज़ों की जानकारी हो। सब कुछ <a href="/hi/money-hub">फ़ैमिली मनी ऐप</a> में एक जगह रखें।</li>
                        <li>रिटायरमेंट की योजना साथ में बनाएं। <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> बताएगा हर महीने कितना बचाना है।</li>
                        <li>जहां ठीक लगे, एक-दूसरे को नॉमिनी बनाएं, और शादी के बाद नॉमिनी अपडेट करें।</li>
                    </ul>''',
        'bn': '''<h2>যাঁর জন্য প্রার্থনা, তাঁর সুরক্ষাও: একসঙ্গে পরিকল্পনা করুন</h2>
                    <p>করওয়া চৌথ জীবনসঙ্গীর দীর্ঘ জীবনের প্রার্থনা। সেই প্রার্থনার বাস্তব দিক হল, যা-ই ঘটুক, পরিবার যেন সুরক্ষিত থাকে। এই সপ্তাহে একসঙ্গে বসে এগুলো করুন:</p>
                    <ul>
                        <li>উপার্জনকারী সদস্যদের এমন টার্ম লাইফ ইনস্যুরেন্স আছে কি না দেখুন যাতে লোন আর কয়েক বছরের সংসার খরচ মেটে। কয়েকটা কোম্পানির প্ল্যান তুলনা করুন; শুধু টার্ম কভার সাধারণত বিমা আর বিনিয়োগ মেশানো প্ল্যানের চেয়ে অনেক সস্তা।</li>
                        <li>দুজনেরই প্রতিটা অ্যাকাউন্ট, পলিসি, লোন আর দরকারি কাগজের খোঁজ জানা থাকুক। সব এক জায়গায় রাখুন <a href="/bn/money-hub">ফ্যামিলি মানি অ্যাপে</a>।</li>
                        <li>অবসরের পরিকল্পনা একসঙ্গে করুন। <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটর</a> দেখাবে প্রতি মাসে কত জমাতে হবে।</li>
                        <li>যেখানে ঠিক মনে হয়, একে অপরকে নমিনি করুন, আর বিয়ের পরে নমিনি আপডেট করুন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Karva Chauth in {YEAR}?', f'Karva Chauth is on Monday, 18 October {YEAR}, on the fourth day (Chaturthi) after the full moon in the month of Kartik. Some calendars list 19 October; moonrise time differs from city to city.'),
               ('How is Karva Chauth observed?', 'Married women, mainly in North India, fast from sunrise until the moon rises. Many eat sargi before dawn, often prepared by the mother-in-law, gather in the evening for the katha and puja, and break the fast after seeing the moon, often through a sieve, and then their husband\'s face. Today many husbands fast too.'),
               ('Can I make a Karva Chauth card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में करवा चौथ कब है?', f'करवा चौथ सोमवार, 18 अक्टूबर {YEAR} को है, कार्तिक मास की पूर्णिमा के बाद चतुर्थी को। कुछ पंचांगों में 19 अक्टूबर दिया है; चांद निकलने का समय हर शहर में अलग होता है।'),
               ('करवा चौथ कैसे मनाते हैं?', 'विवाहित महिलाएं, ख़ासकर उत्तर भारत में, सूर्योदय से चांद निकलने तक व्रत रखती हैं। भोर से पहले सरगी खाई जाती है, जो अक्सर सास देती हैं। शाम को कथा और पूजा होती है, और चांद को, अक्सर छलनी से, देखकर और फिर पति का चेहरा देखकर व्रत खोला जाता है। आजकल कई पति भी व्रत रखते हैं।'),
               ('क्या अपने नाम के साथ करवा चौथ कार्ड बना सकते हैं?', 'हां। इस पेज के ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে করওয়া চৌথ কবে?', f'করওয়া চৌথ সোমবার, 18 অক্টোবর {YEAR}, কার্তিক মাসের পূর্ণিমার পরের চতুর্থীতে। কিছু পঞ্জিকায় 19 অক্টোবর দেওয়া আছে; চাঁদ ওঠার সময় শহরভেদে আলাদা।'),
               ('করওয়া চৌথ কীভাবে পালন করা হয়?', 'মূলত উত্তর ভারতের বিবাহিত মহিলারা সূর্যোদয় থেকে চাঁদ ওঠা পর্যন্ত উপোস রাখেন। ভোরের আগে সরগি খাওয়া হয়, যা অনেক সময় শাশুড়ি দেন। সন্ধ্যায় কথা আর পুজো হয়, তারপর ছাঁকনি দিয়ে চাঁদ আর স্বামীর মুখ দেখে উপোস ভাঙা হয়। এখন অনেক স্বামীও উপোস রাখেন।'),
               ('নিজের নাম দিয়ে করওয়া চৌথের কার্ড বানানো যায়?', 'হ্যাঁ। এই পাতার ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আপনার ব্রাউজারেই তৈরি হয়।')],
    })
