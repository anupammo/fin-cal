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
