"""Christmas, New Year, Lohri, Netaji Jayanti (Parakram Diwas) and National Girl Child Day."""
from wish_helpers import YEAR, inr, sip_fv
O = {}

SIP25 = sip_fv(5000, 12, 25)
GOAL10 = 1000000 / sip_fv(1, 12, 10)
RET30 = sip_fv(5000, 12, 30)
EDU18 = 2500000 / sip_fv(1, 12, 18)

# ---------------------------------------------------------------- Christmas
O['christmas'] = dict(
    slug='christmas-wishes', motif='star', iso='2026-12-25', year=2026,
    palettes=[['#7f1d1d', '#b91c1c', '#ffffff', '#fde68a'], ['#14532d', '#166534', '#ffffff', '#fca5a5'], ['#1e1b4b', '#3730a3', '#ffffff', '#fcd34d']],
    name=('Christmas', 'क्रिसमस', 'বড়দিন'),
    card=('Merry Christmas', 'मेरी क्रिसमस', 'শুভ বড়দিন'),
    h1=('Christmas Wishes', 'क्रिसमस की शुभकामनाएं', 'বড়দিনের শুভেচ্ছা'),
    date=('Friday, 25 December 2026', 'शुक्रवार, 25 दिसंबर 2026', 'শুক্রবার, 25 ডিসেম্বর 2026'),
    sections={
        'en': [('Short Christmas wishes', [
            'Merry Christmas! May your home be warm, your table full and your heart at peace.',
            'Wishing you a Christmas of fairy lights, plum cake and the people you love most.',
            'May the star that shone over Bethlehem bring light and hope to your home. Merry Christmas.',
            'Peace on earth, joy in every home and a little extra cake for you. Merry Christmas!',
            'Here is to slow mornings, long dinners and loud carols. Have a wonderful Christmas.']),
            ('For family and parents', [
            'Maa, Papa, the best gift under our tree is still the two of you. Merry Christmas.',
            'To my family: thank you for every hug, every meal and every quiet word this year. Merry Christmas to all of us.',
            'May our home always smell of cake and coffee, and always be full of laughter. Merry Christmas, family.',
            'Far from home this Christmas, but you are in every carol I hear. Save me a slice of cake!']),
            ('For friends', [
            'Secret Santa or not, you are the best gift this year gave me. Merry Christmas, friend!',
            'To the friend who turns every gathering into a party: have the merriest Christmas yet.',
            'May your stocking be full and your group chat even fuller. Merry Christmas!',
            'Cake, carols and catching up: that is all I want this Christmas. Let us make it happen.']),
            ('For colleagues and customers', [
            'Thank you for a year of good work and good company. Merry Christmas to you and your family.',
            'Warm Christmas wishes from all of us. May the season bring you rest, joy and a bright new year.',
            'To our customers: thank you for trusting us this year. Wishing you a peaceful and happy Christmas.',
            'Wishing the whole team a well-earned break, a merry Christmas and a fresh start in January.']),
            ('Christmas WhatsApp status', [
            'Lights on, cake out, heart full. Merry Christmas.',
            'All I want for Christmas is peace, cake and my people.',
            'Less hurry, more carols. Merry Christmas, everyone.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'मेरी क्रिसमस! आपका घर गर्माहट से, थाली पकवानों से और मन सुकून से भरा रहे।',
            'जगमगाती रोशनी, प्लम केक और अपनों का साथ — आपको क्रिसमस की ढेरों शुभकामनाएं।',
            'बेथलहम के ऊपर चमका तारा आपके घर में भी रोशनी और उम्मीद लाए। मेरी क्रिसमस।',
            'धरती पर शांति, हर घर में ख़ुशी और आपके लिए केक का एक टुकड़ा ज़्यादा। मेरी क्रिसमस!',
            'आराम भरी सुबह, लंबी दावतें और ख़ूब सारे कैरल। क्रिसमस मुबारक हो।']),
            ('परिवार और माता-पिता के लिए', [
            'मां-पापा, हमारे क्रिसमस ट्री के नीचे सबसे अच्छा तोहफ़ा आज भी आप दोनों हैं। मेरी क्रिसमस।',
            'मेरे परिवार को: इस साल के हर गले लगाने, हर खाने और हर प्यार भरी बात के लिए शुक्रिया। हम सबको क्रिसमस मुबारक।',
            'हमारे घर में हमेशा केक की ख़ुशबू और हंसी की आवाज़ बनी रहे। क्रिसमस की शुभकामनाएं।',
            'इस क्रिसमस घर से दूर हूं, पर हर कैरल में आप सबकी याद आती है। मेरे लिए केक बचाकर रखना!']),
            ('दोस्तों के लिए', [
            'सीक्रेट सांता हो या न हो, इस साल का सबसे अच्छा तोहफ़ा तुम ही हो। मेरी क्रिसमस, दोस्त!',
            'हर महफ़िल को पार्टी बना देने वाले दोस्त को अब तक का सबसे शानदार क्रिसमस मुबारक।',
            'तुम्हारा मोज़ा तोहफ़ों से भरा रहे और ग्रुप चैट हंसी से। मेरी क्रिसमस!',
            'केक, कैरल और ढेर सारी गपशप — इस क्रिसमस बस इतना ही चाहिए। मिलते हैं!']),
            ('साथियों और ग्राहकों के लिए', [
            'साल भर के अच्छे काम और अच्छे साथ के लिए धन्यवाद। आपको और आपके परिवार को मेरी क्रिसमस।',
            'हम सबकी ओर से क्रिसमस की हार्दिक शुभकामनाएं। यह मौसम आपके लिए आराम, ख़ुशी और नया साल लेकर आए।',
            'हमारे ग्राहकों को: इस साल भरोसा करने के लिए शुक्रिया। आपको शांत और ख़ुशहाल क्रिसमस की शुभकामनाएं।',
            'पूरी टीम को अच्छी छुट्टियां, मेरी क्रिसमस और जनवरी में नई शुरुआत की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'रोशनी जली, केक कटा, दिल भरा। मेरी क्रिसमस।',
            'इस क्रिसमस बस सुकून, केक और अपने लोग चाहिए।',
            'भागदौड़ कम, कैरल ज़्यादा। सबको क्रिसमस मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ বড়দিন! ঘর ভরে থাকুক উষ্ণতায়, টেবিল ভরে থাকুক খাবারে, আর মন থাকুক শান্তিতে।',
            'টুনি বাল্বের আলো, প্লাম কেক আর প্রিয় মানুষের সঙ্গ — বড়দিনের অনেক শুভেচ্ছা।',
            'বেথলেহেমের আকাশের সেই তারা আপনার ঘরেও আনুক আলো আর আশা। মেরি ক্রিসমাস।',
            'পৃথিবীতে শান্তি, প্রতিটা ঘরে আনন্দ, আর আপনার জন্য এক টুকরো বাড়তি কেক। শুভ বড়দিন!',
            'অলস সকাল, লম্বা আড্ডা আর জোরে ক্যারল। বড়দিন কাটুক দারুণ।']),
            ('পরিবার আর বাবা-মায়ের জন্য', [
            'মা, বাবা, আমাদের ক্রিসমাস ট্রির নিচে সেরা উপহার আজও তোমরা দুজন। শুভ বড়দিন।',
            'বাড়ির সবাইকে: এই বছরের প্রতিটা আদর, প্রতিটা খাওয়াদাওয়া আর প্রতিটা ভালো কথার জন্য ধন্যবাদ। আমাদের সবার বড়দিন শুভ হোক।',
            'আমাদের বাড়ি যেন সবসময় কেকের গন্ধে আর হাসির শব্দে ভরে থাকে। শুভ বড়দিন।',
            'এবার বড়দিনে বাড়ি থেকে দূরে, কিন্তু প্রতিটা ক্যারলে তোমাদের কথা মনে পড়ছে। আমার জন্য কেক রেখে দিও!']),
            ('বন্ধুদের জন্য', [
            'সিক্রেট সান্টা থাকুক বা না থাকুক, এ বছরের সেরা উপহার তুই। মেরি ক্রিসমাস, বন্ধু!',
            'যে বন্ধু যেকোনো আড্ডাকে পার্টি বানিয়ে দেয়, তাকে এখন পর্যন্ত সেরা বড়দিনের শুভেচ্ছা।',
            'পার্ক স্ট্রিটের ভিড় হোক বা বাড়ির ছাদ, তোর বড়দিন কাটুক আলো আর হাসিতে।',
            'কেক, ক্যারল আর জমিয়ে আড্ডা — এই বড়দিনে এটুকুই চাই। দেখা হচ্ছে!']),
            ('সহকর্মী আর গ্রাহকদের জন্য', [
            'সারা বছরের ভালো কাজ আর ভালো সঙ্গের জন্য ধন্যবাদ। আপনাকে ও আপনার পরিবারকে শুভ বড়দিন।',
            'আমাদের সবার পক্ষ থেকে বড়দিনের আন্তরিক শুভেচ্ছা। এই ছুটি আনুক বিশ্রাম, আনন্দ আর ঝলমলে নতুন বছর।',
            'আমাদের গ্রাহকদের: এ বছর ভরসা রাখার জন্য ধন্যবাদ। শান্ত, আনন্দময় বড়দিন কাটুক।',
            'পুরো টিমকে ভালো ছুটি, শুভ বড়দিন আর জানুয়ারিতে নতুন শুরুর শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'আলো জ্বলেছে, কেক কাটা হয়েছে, মন ভরে গেছে। শুভ বড়দিন।',
            'এই বড়দিনে চাই শুধু শান্তি, কেক আর নিজের মানুষগুলো।',
            'তাড়া কম, ক্যারল বেশি। সবাইকে মেরি ক্রিসমাস।'])],
    },
    money={
        'en': f'''<h2>Christmas week: a 20-minute year-end money review</h2>
                    <p>The quiet days between Christmas and New Year are a good time to look back at your money. Staying with a plan matters: ₹5,000 a month in a SIP for 25 years grows to about <b>{inr(SIP25)}</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li><b>Check your SIPs.</b> Are they all still running, and did your income rise this year? Try new amounts in the <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a>.</li>
                        <li><b>Top up your emergency fund</b> to cover a few months of expenses, kept somewhere safe and easy to reach.</li>
                        <li><b>Look at the long game.</b> The <a href="retirement-calculator">retirement calculator</a> shows whether your savings are on track.</li>
                        <li>Check nominees on bank accounts, investments and insurance before the year ends.</li>
                    </ul>''',
        'hi': f'''<h2>क्रिसमस का हफ़्ता: साल के आख़िर में 20 मिनट का मनी रिव्यू</h2>
                    <p>क्रिसमस और नए साल के बीच के शांत दिन अपने पैसों पर एक नज़र डालने के लिए अच्छे हैं। योजना पर टिके रहना ही असली ताक़त है: 25 साल तक हर महीने ₹5,000 की SIP, अनुमानित 12% सालाना पर लगभग <b>{inr(SIP25)}</b> बन जाती है (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li><b>अपनी SIP देखें।</b> क्या सब चालू हैं, और क्या इस साल आमदनी बढ़ी है? नई रकम <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> में आज़माएं।</li>
                        <li><b>इमरजेंसी फ़ंड भरें</b> ताकि कुछ महीनों का ख़र्च सुरक्षित और आसानी से मिलने वाली जगह पर रहे।</li>
                        <li><b>लंबी तस्वीर देखें।</b> <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> बताएगा कि आपकी बचत सही रास्ते पर है या नहीं।</li>
                        <li>साल ख़त्म होने से पहले बैंक खातों, निवेश और बीमा में नॉमिनी जांच लें।</li>
                    </ul>''',
        'bn': f'''<h2>বড়দিনের সপ্তাহ: বছর শেষে 20 মিনিটের টাকার হিসেব</h2>
                    <p>বড়দিন আর নতুন বছরের মাঝের শান্ত দিনগুলো নিজের টাকার দিকে একবার ফিরে তাকানোর ভালো সময়। পরিকল্পনায় টিকে থাকাটাই আসল: 25 বছর ধরে মাসে ₹5,000-এর SIP, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(SIP25)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li><b>SIP-গুলো দেখে নিন।</b> সব চালু আছে তো? এ বছর আয় বেড়েছে কি? নতুন অঙ্ক দেখুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটরে</a>।</li>
                        <li><b>জরুরি তহবিল ভরিয়ে নিন</b>, যাতে কয়েক মাসের খরচ নিরাপদ আর সহজে পাওয়া যায় এমন জায়গায় থাকে।</li>
                        <li><b>লম্বা হিসেবটা দেখুন।</b> <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটর</a> বলে দেবে আপনার সঞ্চয় ঠিক পথে আছে কি না।</li>
                        <li>বছর শেষের আগে ব্যাংক অ্যাকাউন্ট, বিনিয়োগ আর বিমায় নমিনি ঠিক আছে কি না দেখে নিন।</li>
                    </ul>''',
    },
    faqs={
        'en': [('When is Christmas in 2026?', 'Christmas is on Friday, 25 December 2026. It falls on 25 December every year, and Christmas Eve is the evening of 24 December.'),
               ('Why is Christmas celebrated?', 'Christians celebrate Christmas as the birth of Jesus Christ. In India it is also a public holiday enjoyed by people of every faith, with midnight Mass, carols, star lanterns, plum cake and decorated trees.'),
               ('Can I make a Christmas card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it on WhatsApp. It is free and made in your browser.')],
        'hi': [('2026 में क्रिसमस कब है?', 'क्रिसमस शुक्रवार, 25 दिसंबर 2026 को है। यह हर साल 25 दिसंबर को मनाया जाता है, और क्रिसमस ईव 24 दिसंबर की शाम होती है।'),
               ('क्रिसमस क्यों मनाया जाता है?', 'ईसाई समुदाय क्रिसमस को ईसा मसीह के जन्म के रूप में मनाता है। भारत में यह सार्वजनिक छुट्टी है और हर धर्म के लोग इसमें शामिल होते हैं: आधी रात की प्रार्थना, कैरल, सितारे वाली लालटेन, प्लम केक और सजे हुए पेड़।'),
               ('क्या अपने नाम वाला क्रिसमस कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड करें या व्हाट्सऐप पर शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [('2026 সালে বড়দিন কবে?', 'বড়দিন শুক্রবার, 25 ডিসেম্বর 2026। প্রতি বছর 25 ডিসেম্বরেই পালিত হয়; ক্রিসমাস ইভ 24 ডিসেম্বরের সন্ধ্যা।'),
               ('বড়দিন কেন পালন করা হয়?', 'খ্রিস্টানরা বড়দিনকে যিশু খ্রিস্টের জন্মদিন হিসেবে পালন করেন। ভারতে এটি সরকারি ছুটি, আর সব ধর্মের মানুষ এতে মেতে ওঠেন: মাঝরাতের প্রার্থনা, ক্যারল, তারার আলো, প্লাম কেক আর সাজানো গাছ। কলকাতার পার্ক স্ট্রিটের আলোকসজ্জাও খুব জনপ্রিয়।'),
               ('নিজের নাম দিয়ে বড়দিনের কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- New Year
O['new-year'] = dict(
    slug='new-year-wishes', motif='confetti', iso=f'{YEAR}-01-01',
    palettes=[['#0f172a', '#312e81', '#ffffff', '#facc15'], ['#4c1d95', '#be185d', '#ffffff', '#fde68a'], ['#064e3b', '#0e7490', '#ffffff', '#f9a8d4']],
    name=('New Year', 'नया साल', 'নববর্ষ'),
    card=(f'Happy New Year {YEAR}', f'नव वर्ष {YEAR} की शुभकामनाएं', f'শুভ নতুন বছর {YEAR}'),
    h1=('New Year Wishes', 'नए साल की शुभकामनाएं', 'নতুন বছরের শুভেচ্ছা'),
    date=(f'Friday, 1 January {YEAR}', f'शुक्रवार, 1 जनवरी {YEAR}', f'শুক্রবার, 1 জানুয়ারি {YEAR}'),
    sections={
        'en': [('Short New Year wishes', [
            f'Happy New Year {YEAR}! May the next 365 days be kinder, calmer and full of good news.',
            'New calendar, same you, only braver. Wishing you a brilliant year ahead.',
            'May this year bring good health, honest work and plenty of reasons to smile.',
            'Here is to fresh starts, small wins and big dreams. Happy New Year!',
            'May your plans work out and your surprises be the happy kind. Happy New Year.']),
            ('For family and parents', [
            'Maa, Papa, my only wish this year is your good health and your smile. Happy New Year.',
            'To my family: whatever this year brings, we face it together. Happy New Year to all of us.',
            'May our home be full of laughter, our table full of food and our hearts full of peace this year.',
            'Wishing my grandparents a year of good health, good company and long phone calls with me.']),
            ('For friends', [
            'Another year of bad jokes, long calls and showing up for each other. Happy New Year, friend!',
            'May your resolutions last longer than February. Happy New Year!',
            'Thanks for making last year better. Let us make this one even better. Happy New Year!',
            'New year, new trips to plan. You bring the snacks, I will bring the playlist.']),
            ('For colleagues and customers', [
            'Thank you for working with us last year. Wishing you a healthy, successful and happy New Year.',
            'Happy New Year to the whole team. May this year bring good projects and fair deadlines.',
            'To our customers: thank you for your trust. May this year bring you growth and peace of mind.',
            'Wishing you and your family a prosperous New Year from all of us.']),
            ('New Year WhatsApp status', [
            'New year. Fresh page. Same heart, stronger will.',
            'Less scrolling, more living. Happy New Year.',
            'This year: save more, worry less, laugh often.'])],
        'hi': [('छोटी शुभकामनाएं', [
            f'नव वर्ष {YEAR} की शुभकामनाएं! आने वाले 365 दिन और भी मेहरबान, सुकून भरे और अच्छी ख़बरों वाले हों।',
            'नया कैलेंडर, वही आप, बस थोड़े और हिम्मती। आने वाला साल शानदार हो।',
            'यह साल अच्छी सेहत, ईमानदार मेहनत और मुस्कुराने की ढेर सारी वजहें लाए।',
            'नई शुरुआत, छोटी जीतों और बड़े सपनों के नाम। नया साल मुबारक!',
            'आपकी योजनाएं पूरी हों और हर सरप्राइज़ ख़ुशी वाला हो। हैप्पी न्यू ईयर।']),
            ('परिवार और माता-पिता के लिए', [
            'मां-पापा, इस साल मेरी बस एक ही दुआ है: आपकी अच्छी सेहत और आपकी मुस्कान। नया साल मुबारक।',
            'मेरे परिवार को: यह साल जो भी लाए, हम मिलकर सामना करेंगे। हम सबको नए साल की शुभकामनाएं।',
            'इस साल हमारा घर हंसी से, थाली पकवानों से और मन शांति से भरा रहे।',
            'दादा-दादी, नाना-नानी को अच्छी सेहत, अच्छे साथ और मुझसे लंबी बातों वाले साल की शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'एक और साल फ़ालतू जोक्स, लंबी कॉल्स और हर मुश्किल में साथ खड़े होने का। नया साल मुबारक, दोस्त!',
            'तुम्हारे रेज़ोल्यूशन फ़रवरी से आगे तक चलें। हैप्पी न्यू ईयर!',
            'पिछला साल बेहतर बनाने के लिए शुक्रिया। चलो इस साल को और भी बेहतर बनाएं।',
            'नया साल, नई ट्रिप्स। स्नैक्स तुम लाना, गाने मैं लाऊंगा।']),
            ('साथियों और ग्राहकों के लिए', [
            'पिछले साल साथ काम करने के लिए धन्यवाद। आपको स्वस्थ, सफल और ख़ुशहाल नए साल की शुभकामनाएं।',
            'पूरी टीम को नया साल मुबारक। यह साल अच्छे प्रोजेक्ट और सही डेडलाइन लेकर आए।',
            'हमारे ग्राहकों को: भरोसे के लिए शुक्रिया। यह साल आपके लिए तरक़्क़ी और बेफ़िक्री लाए।',
            'हम सबकी ओर से आपको और आपके परिवार को समृद्ध नए साल की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'नया साल, नया पन्ना। वही दिल, और मज़बूत इरादा।',
            'स्क्रॉल कम, ज़िंदगी ज़्यादा। नया साल मुबारक।',
            'इस साल: बचत ज़्यादा, चिंता कम, हंसी भरपूर।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            f'শুভ নতুন বছর {YEAR}! সামনের 365 দিন হোক আরও সদয়, আরও শান্ত আর ভালো খবরে ভরা।',
            'নতুন ক্যালেন্ডার, একই তুমি, শুধু আরেকটু সাহসী। দারুণ কাটুক নতুন বছর।',
            'এই বছর আনুক সুস্থ শরীর, সৎ পরিশ্রম আর হাসার অনেক কারণ।',
            'নতুন শুরু, ছোট ছোট জয় আর বড় স্বপ্নের জন্য। হ্যাপি নিউ ইয়ার!',
            'পরিকল্পনাগুলো সফল হোক, আর চমকগুলো হোক খুশির। শুভ নববর্ষ।']),
            ('পরিবার আর বাবা-মায়ের জন্য', [
            'মা, বাবা, এ বছর আমার একটাই চাওয়া: তোমাদের সুস্থতা আর তোমাদের হাসি। শুভ নতুন বছর।',
            'বাড়ির সবাইকে: এ বছর যা-ই আসুক, আমরা একসঙ্গে সামলাব। আমাদের সবার নতুন বছর শুভ হোক।',
            'এ বছর আমাদের বাড়ি ভরে থাকুক হাসিতে, পাত ভরে থাকুক খাবারে আর মন ভরে থাকুক শান্তিতে।',
            'দাদু-ঠাকুমা, দাদু-দিদাকে সুস্থতা, ভালো সঙ্গ আর আমার সঙ্গে লম্বা ফোনালাপের বছরের শুভেচ্ছা।']),
            ('বন্ধুদের জন্য', [
            'আরও এক বছর বাজে জোক, লম্বা ফোন আর দরকারে পাশে থাকার। শুভ নতুন বছর, বন্ধু!',
            'তোর রেজোলিউশন যেন ফেব্রুয়ারি পেরোয়। হ্যাপি নিউ ইয়ার!',
            'গত বছরটা ভালো করে তোলার জন্য ধন্যবাদ। চল, এ বছরটা আরও ভালো করি।',
            'নতুন বছর, নতুন বেড়ানোর প্ল্যান। তুই খাবার আনিস, গান আমার দায়িত্ব।']),
            ('সহকর্মী আর গ্রাহকদের জন্য', [
            'গত বছর একসঙ্গে কাজ করার জন্য ধন্যবাদ। সুস্থ, সফল আর আনন্দময় নতুন বছরের শুভেচ্ছা।',
            'পুরো টিমকে নতুন বছরের শুভেচ্ছা। এ বছর আসুক ভালো প্রজেক্ট আর সঠিক ডেডলাইন।',
            'আমাদের গ্রাহকদের: ভরসার জন্য ধন্যবাদ। এ বছর আপনার জন্য আনুক উন্নতি আর নিশ্চিন্তি।',
            'আমাদের সবার পক্ষ থেকে আপনাকে ও আপনার পরিবারকে সমৃদ্ধ নতুন বছরের শুভেচ্ছা।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'নতুন বছর, নতুন পাতা। একই মন, আরও দৃঢ় সংকল্প।',
            'স্ক্রোল কম, বাঁচা বেশি। শুভ নতুন বছর।',
            'এ বছর: সঞ্চয় বেশি, দুশ্চিন্তা কম, হাসি অফুরান।'])],
    },
    money={
        'en': f'''<h2>Money resolutions that actually last</h2>
                    <p>Most resolutions fail because they are vague. Give yours a number. To build ₹10 lakh in 10 years you need a SIP of about <b>{inr(GOAL10)}</b> a month at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li><b>Pick one goal and start a SIP for it.</b> The <a href="goal-sip-calculator">goal SIP calculator</a> works out the monthly amount.</li>
                        <li><b>Step it up every year</b> when your salary rises. See the difference in the <a href="step-up-sip-calculator">step-up SIP calculator</a>.</li>
                        <li><b>Build an emergency fund</b> of a few months of expenses before taking bigger risks.</li>
                        <li>Set the SIP date just after payday so saving happens before spending.</li>
                    </ul>''',
        'hi': f'''<h2>पैसों से जुड़े ऐसे संकल्प जो सच में टिकें</h2>
                    <p>ज़्यादातर संकल्प इसलिए टूटते हैं क्योंकि वे धुंधले होते हैं। अपने संकल्प को एक रकम दें। 10 साल में ₹10 लाख जुटाने के लिए, अनुमानित 12% सालाना पर हर महीने लगभग <b>{inr(GOAL10)}</b> की SIP चाहिए (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li><b>एक लक्ष्य चुनें और उसके लिए SIP शुरू करें।</b> <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> मासिक रकम बता देगा।</li>
                        <li><b>हर साल SIP बढ़ाएं</b> जब सैलरी बढ़े। फ़र्क़ <a href="/hi/step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> में देखें।</li>
                        <li><b>इमरजेंसी फ़ंड बनाएं</b>, कुछ महीनों के ख़र्च जितना, बड़ा जोखिम लेने से पहले।</li>
                        <li>SIP की तारीख़ सैलरी आने के ठीक बाद रखें, ताकि बचत ख़र्च से पहले हो जाए।</li>
                    </ul>''',
        'bn': f'''<h2>টাকা নিয়ে এমন সংকল্প যা সত্যিই টেকে</h2>
                    <p>বেশিরভাগ সংকল্প ভাঙে কারণ সেগুলো অস্পষ্ট। নিজের সংকল্পকে একটা অঙ্ক দিন। 10 বছরে ₹10 লাখ জমাতে, আনুমানিক বছরে 12% রিটার্নে মাসে প্রায় <b>{inr(GOAL10)}</b>-এর SIP লাগবে (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li><b>একটা লক্ষ্য বাছুন আর তার জন্য SIP শুরু করুন।</b> <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটর</a> মাসিক অঙ্ক বলে দেবে।</li>
                        <li><b>প্রতি বছর SIP বাড়ান</b> যখন মাইনে বাড়ে। তফাতটা দেখুন <a href="/bn/step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটরে</a>।</li>
                        <li><b>জরুরি তহবিল গড়ুন</b>, কয়েক মাসের খরচের সমান, বড় ঝুঁকি নেওয়ার আগে।</li>
                        <li>SIP-এর তারিখ রাখুন মাইনে ঢোকার ঠিক পরে, যাতে খরচের আগেই সঞ্চয় হয়ে যায়।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is New Year {YEAR}?', f'New Year\'s Day is on Friday, 1 January {YEAR}. New Year\'s Eve is the night of Thursday, 31 December {YEAR - 1}.'),
               ('How is New Year celebrated in India?', 'With countdowns and fireworks at midnight, family dinners, visits to places of worship, and messages to friends and family. India also has many regional new years through the year, such as Gudi Padwa, Ugadi, Baisakhi, Puthandu and Poila Baisakh.'),
               ('What is a good New Year resolution for money?', 'Make it specific: one goal, one monthly SIP amount and a date. Use the goal SIP calculator linked on this page to find the number.'),
               ('Can I make a New Year card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'नव वर्ष {YEAR} कब है?', f'नए साल का पहला दिन शुक्रवार, 1 जनवरी {YEAR} को है। न्यू ईयर ईव गुरुवार, 31 दिसंबर {YEAR - 1} की रात है।'),
               ('भारत में नया साल कैसे मनाते हैं?', 'आधी रात को काउंटडाउन और आतिशबाज़ी, परिवार के साथ खाना, पूजा स्थलों पर जाना और अपनों को शुभकामनाएं भेजना। भारत में साल भर कई क्षेत्रीय नव वर्ष भी मनाए जाते हैं, जैसे गुड़ी पड़वा, उगादि, बैसाखी, पुथांडु और पोइला बैशाख।'),
               ('पैसों के लिए अच्छा न्यू ईयर रेज़ोल्यूशन क्या है?', 'उसे साफ़ रखें: एक लक्ष्य, हर महीने की SIP की एक रकम और एक तारीख़। रकम जानने के लिए इस पेज पर दिया गोल SIP कैलकुलेटर इस्तेमाल करें।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালের নতুন বছর কবে?', f'নতুন বছরের প্রথম দিন শুক্রবার, 1 জানুয়ারি {YEAR}। বর্ষবরণের রাত বৃহস্পতিবার, 31 ডিসেম্বর {YEAR - 1}।'),
               ('ভারতে নতুন বছর কীভাবে পালন হয়?', 'মাঝরাতে কাউন্টডাউন আর আতশবাজি, পরিবারের সঙ্গে খাওয়াদাওয়া, উপাসনালয়ে যাওয়া আর প্রিয়জনদের শুভেচ্ছা পাঠানো। বাংলার নিজস্ব নববর্ষ অবশ্য পয়লা বৈশাখ, আর দেশে আরও অনেক আঞ্চলিক নববর্ষ আছে।'),
               ('টাকা নিয়ে ভালো নিউ ইয়ার রেজোলিউশন কী?', 'নির্দিষ্ট রাখুন: একটা লক্ষ্য, মাসে SIP-এর একটা অঙ্ক আর একটা তারিখ। অঙ্কটা জানতে এই পাতার গোল SIP ক্যালকুলেটর ব্যবহার করুন।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- Lohri
O['lohri'] = dict(
    slug='lohri-wishes', motif='sun', iso=f'{YEAR}-01-13',
    palettes=[['#7c2d12', '#c2410c', '#ffffff', '#fde047'], ['#831843', '#b45309', '#ffffff', '#fef08a'], ['#365314', '#a16207', '#ffffff', '#fdba74']],
    name=('Lohri', 'लोहड़ी', 'লোহরি'),
    card=('Happy Lohri', 'लोहड़ी की लख-लख बधाइयां', 'লোহরির শুভেচ্ছা'),
    h1=('Lohri Wishes', 'लोहड़ी की शुभकामनाएं', 'লোহরির শুভেচ্ছা'),
    date=(f'Wednesday, 13 January {YEAR} (some calendars say 14 January)', f'बुधवार, 13 जनवरी {YEAR} (कुछ पंचांगों में 14 जनवरी)', f'বুধবার, 13 জানুয়ারি {YEAR} (কিছু পঞ্জিকায় 14 জানুয়ারি)'),
    sections={
        'en': [('Short Lohri wishes', [
            'Happy Lohri! May the bonfire burn away the cold and fill your home with warmth and light.',
            'Rewri, gajak, peanuts and a crackling fire. Wishing you a joyful Lohri!',
            'May this harvest season bring a full granary, a full heart and good health. Happy Lohri.',
            'Dance around the fire, sing loud and let go of last year. Lohri di lakh lakh vadhaiyan!',
            'May the flames of Lohri light up every corner of your life. Happy Lohri.']),
            ('For family', [
            'To my family: the fire is warm, but our togetherness is warmer. Happy Lohri to all of us.',
            'Maa, Papa, may this Lohri bring you good health and many sweet evenings by the fire.',
            'Wishing the newlyweds and the little ones in our family a very special first Lohri.',
            'Missing the family bonfire this year. Throw in some popcorn for me. Happy Lohri!']),
            ('For friends', [
            'Bring the dhol, I will bring the gajak. Happy Lohri, friends!',
            'May your Lohri be loud, warm and full of bhangra. Have a great one!',
            'To the friend who never misses a bonfire: may your year be as bright as tonight. Happy Lohri.',
            'Pop the corn, share the rewri and forget your worries tonight. Happy Lohri!']),
            ('For colleagues and customers', [
            'Warm Lohri wishes to you and your family. May the new harvest season bring growth and prosperity.',
            'Happy Lohri from all of us. Thank you for your trust; may your fields and your business flourish.',
            'Wishing our team a warm Lohri and a year of rich harvests in everything we do.']),
            ('Lohri WhatsApp status', [
            'Fire, folk songs and family. Happy Lohri.',
            'Warm hands, sweet rewri, full heart.',
            'Burn the worries, keep the warmth. Happy Lohri.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'लोहड़ी की लख-लख बधाइयां! अलाव की आग सर्दी भगाए और आपके घर को गर्माहट और रोशनी से भर दे।',
            'रेवड़ी, गजक, मूंगफली और चटकती आग। आपको लोहड़ी की ढेरों शुभकामनाएं!',
            'नई फ़सल का यह मौसम भरे भंडार, भरा मन और अच्छी सेहत लाए। लोहड़ी मुबारक।',
            'आग के चारों ओर नाचो, खुलकर गाओ और पिछले साल की बातें पीछे छोड़ दो। हैप्पी लोहड़ी!',
            'लोहड़ी की लपटें आपकी ज़िंदगी के हर कोने को रोशन करें।']),
            ('परिवार के लिए', [
            'मेरे परिवार को: आग गर्म है, पर हमारा साथ उससे भी ज़्यादा। हम सबको लोहड़ी मुबारक।',
            'मां-पापा, यह लोहड़ी आपके लिए अच्छी सेहत और अलाव के पास बिताई कई मीठी शामें लाए।',
            'परिवार के नवविवाहित जोड़े और नन्हे-मुन्नों को उनकी पहली लोहड़ी की ख़ास बधाइयां।',
            'इस साल घर के अलाव की बहुत याद आ रही है। मेरे नाम की थोड़ी मक्की आग में डाल देना!']),
            ('दोस्तों के लिए', [
            'ढोल तुम लाओ, गजक मैं लाऊंगा। हैप्पी लोहड़ी दोस्तो!',
            'तुम्हारी लोहड़ी शोर, गर्माहट और भांगड़े से भरी हो।',
            'कभी अलाव न छोड़ने वाले दोस्त को: तुम्हारा साल आज की रात जितना रोशन हो।',
            'पॉपकॉर्न भूनो, रेवड़ी बांटो और आज रात सारी फ़िक्र भूल जाओ। लोहड़ी मुबारक!']),
            ('साथियों और ग्राहकों के लिए', [
            'आपको और आपके परिवार को लोहड़ी की हार्दिक शुभकामनाएं। नई फ़सल का मौसम तरक़्क़ी और ख़ुशहाली लाए।',
            'हम सबकी ओर से लोहड़ी मुबारक। भरोसे के लिए धन्यवाद; आपके खेत और कारोबार ख़ूब फलें-फूलें।',
            'पूरी टीम को लोहड़ी की शुभकामनाएं। इस साल हमारी हर मेहनत की अच्छी फ़सल हो।']),
            ('व्हाट्सऐप स्टेटस', [
            'आग, लोकगीत और परिवार। हैप्पी लोहड़ी।',
            'गर्म हाथ, मीठी रेवड़ी, भरा दिल।',
            'फ़िक्र जलाओ, गर्माहट बचाओ। लोहड़ी मुबारक।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'লোহরির শুভেচ্ছা! আগুনের উষ্ণতা শীত তাড়াক, আর আপনার ঘর ভরে উঠুক আলো আর আরামে।',
            'রেওড়ি, গজক, চিনেবাদাম আর চড়চড়ে আগুন। আনন্দে কাটুক লোহরি!',
            'নতুন ফসলের এই মরসুম আনুক ভরা গোলা, ভরা মন আর সুস্থ শরীর। হ্যাপি লোহরি।',
            'আগুন ঘিরে নাচুন, গলা ছেড়ে গান করুন, পুরনো বছরের ভার ফেলে দিন। শুভ লোহরি!',
            'লোহরির আগুনের শিখা আলো ছড়াক আপনার জীবনের প্রতিটা কোণে।']),
            ('পরিবারের জন্য', [
            'বাড়ির সবাইকে: আগুনটা গরম, কিন্তু আমাদের একসঙ্গে থাকাটা তার চেয়েও উষ্ণ। সবার লোহরি শুভ হোক।',
            'মা, বাবা, এই লোহরি তোমাদের দিক সুস্থতা আর আগুনের পাশে অনেক মিষ্টি সন্ধে।',
            'পরিবারের নবদম্পতি আর ছোট্টদের প্রথম লোহরির বিশেষ শুভেচ্ছা।',
            'এবার বাড়ির আগুনের পাশে থাকতে পারছি না। আমার নামে একমুঠো পপকর্ন আগুনে দিও!']),
            ('বন্ধুদের জন্য', [
            'ঢোল তুই আন, গজক আমার দায়িত্ব। হ্যাপি লোহরি বন্ধুরা!',
            'তোর লোহরি হোক হইচই, উষ্ণতা আর ভাংড়ায় ভরা।',
            'যে বন্ধু কোনো আগুনের আসর মিস করে না, তার বছর হোক আজকের রাতের মতো উজ্জ্বল।',
            'পপকর্ন ভাজ, রেওড়ি ভাগ কর, আর আজ রাতে সব চিন্তা ভুলে যা। শুভ লোহরি!']),
            ('সহকর্মী আর গ্রাহকদের জন্য', [
            'আপনাকে ও আপনার পরিবারকে লোহরির আন্তরিক শুভেচ্ছা। নতুন ফসলের মরসুম আনুক উন্নতি আর সমৃদ্ধি।',
            'আমাদের সবার পক্ষ থেকে শুভ লোহরি। ভরসার জন্য ধন্যবাদ; আপনার খেত আর ব্যবসা ভরে উঠুক।',
            'পুরো টিমকে লোহরির শুভেচ্ছা। এ বছর আমাদের প্রতিটা পরিশ্রমে ভালো ফসল উঠুক।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'আগুন, লোকগান আর পরিবার। হ্যাপি লোহরি।',
            'গরম হাত, মিষ্টি রেওড়ি, ভরা মন।',
            'চিন্তা পোড়াও, উষ্ণতা রাখো। শুভ লোহরি।'])],
    },
    money={
        'en': '''<h2>A harvest habit: put part of every good season away</h2>
                    <p>Lohri celebrates the harvest. Farmers and families alike know that a good season should also pay for the lean ones. Turn a share of this season's income into savings:</p>
                    <ul>
                        <li><b>Lock in safe savings</b> with a <a href="fixed-deposit-fd-calculator">fixed deposit</a> for money you will need in a few years.</li>
                        <li><b>Build long-term savings</b> with a <a href="ppf-calculator">PPF account</a>, which suits steady yearly deposits after each harvest or bonus.</li>
                        <li>If income comes in every month, a <a href="rd-calculator">recurring deposit</a> builds the same habit in smaller steps.</li>
                        <li>Keep some cash aside for seeds, school fees and emergencies before planning bigger spends.</li>
                    </ul>''',
        'hi': '''<h2>फ़सल वाली आदत: हर अच्छे मौसम का एक हिस्सा बचाकर रखें</h2>
                    <p>लोहड़ी फ़सल का त्योहार है। किसान हों या कोई भी परिवार, सब जानते हैं कि अच्छा मौसम मुश्किल दिनों का भी सहारा होना चाहिए। इस मौसम की कमाई का एक हिस्सा बचत में बदलें:</p>
                    <ul>
                        <li><b>सुरक्षित बचत</b> के लिए उस पैसे की <a href="/hi/fixed-deposit-fd-calculator">फ़िक्स्ड डिपॉज़िट</a> करें जो कुछ सालों बाद चाहिए।</li>
                        <li><b>लंबी बचत</b> के लिए <a href="/hi/ppf-calculator">PPF खाता</a> अच्छा है, जिसमें हर फ़सल या बोनस के बाद नियमित जमा किया जा सके।</li>
                        <li>अगर कमाई हर महीने आती है, तो <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> छोटे क़दमों में यही आदत बनाता है।</li>
                        <li>बड़े ख़र्च से पहले बीज, स्कूल फ़ीस और आपात स्थिति के लिए कुछ पैसा अलग रखें।</li>
                    </ul>''',
        'bn': '''<h2>ফসলের অভ্যাস: প্রতিটা ভালো মরসুমের একটা ভাগ সরিয়ে রাখুন</h2>
                    <p>লোহরি ফসলের উৎসব। চাষি হোন বা যেকোনো পরিবার, সবাই জানেন ভালো মরসুমের রোজগার খারাপ দিনেরও ভরসা হওয়া উচিত। এই মরসুমের আয়ের একটা অংশ সঞ্চয়ে বদলে নিন:</p>
                    <ul>
                        <li><b>নিরাপদ সঞ্চয়ের</b> জন্য কয়েক বছর পরে দরকার এমন টাকা রাখুন <a href="/bn/fixed-deposit-fd-calculator">ফিক্সড ডিপোজিটে</a>।</li>
                        <li><b>দীর্ঘমেয়াদি সঞ্চয়ের</b> জন্য <a href="/bn/ppf-calculator">PPF অ্যাকাউন্ট</a> ভালো, যাতে প্রতিটা ফসল বা বোনাসের পরে নিয়মিত জমা করা যায়।</li>
                        <li>আয় যদি প্রতি মাসে আসে, তবে <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> ছোট ছোট ধাপে একই অভ্যাস গড়ে।</li>
                        <li>বড় খরচের আগে বীজ, স্কুলের ফি আর বিপদের জন্য কিছু টাকা আলাদা রাখুন।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Lohri in {YEAR}?', f'Most calendars mark Lohri on Wednesday, 13 January {YEAR}, the evening before Makar Sankranti; some calendars show 14 January. The bonfire is lit after sunset.'),
               ('Why is Lohri celebrated?', 'Lohri marks the end of the coldest part of winter and the rabi harvest season, especially in Punjab, Haryana, Himachal Pradesh and Delhi. Families light a bonfire, offer til, rewri, peanuts and popcorn to the fire, sing folk songs such as the ones about Dulla Bhatti, and dance bhangra and giddha.'),
               ('Why is the first Lohri special?', 'A family\'s first Lohri after a wedding or the birth of a child is celebrated with extra joy, with relatives gathering around the fire to bless the couple or the baby.'),
               ('Can I make a Lohri card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a wish and a design, then download or share it on WhatsApp. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में लोहड़ी कब है?', f'ज़्यादातर पंचांगों में लोहड़ी बुधवार, 13 जनवरी {YEAR} को है, मकर संक्रांति से पहले की शाम; कुछ पंचांग 14 जनवरी बताते हैं। अलाव सूरज ढलने के बाद जलाया जाता है।'),
               ('लोहड़ी क्यों मनाई जाती है?', 'लोहड़ी कड़ाके की सर्दी के ढलने और रबी फ़सल के मौसम का त्योहार है, ख़ासकर पंजाब, हरियाणा, हिमाचल प्रदेश और दिल्ली में। परिवार अलाव जलाते हैं, आग में तिल, रेवड़ी, मूंगफली और मक्की डालते हैं, दुल्ला भट्टी के लोकगीत गाते हैं और भांगड़ा-गिद्दा करते हैं।'),
               ('पहली लोहड़ी ख़ास क्यों होती है?', 'शादी या बच्चे के जन्म के बाद परिवार की पहली लोहड़ी बहुत धूमधाम से मनाई जाती है; रिश्तेदार अलाव के पास इकट्ठा होकर जोड़े या बच्चे को आशीर्वाद देते हैं।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड करें या व्हाट्सऐप पर शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে লোহরি কবে?', f'বেশিরভাগ পঞ্জিকায় লোহরি বুধবার, 13 জানুয়ারি {YEAR}, মকর সংক্রান্তির আগের সন্ধ্যায়; কিছু পঞ্জিকায় 14 জানুয়ারি। সূর্যাস্তের পরে আগুন জ্বালানো হয়।'),
               ('লোহরি কেন পালন করা হয়?', 'লোহরি কনকনে শীতের শেষ আর রবি ফসলের মরসুমের উৎসব, বিশেষ করে পঞ্জাব, হরিয়ানা, হিমাচল প্রদেশ আর দিল্লিতে। পরিবারগুলো আগুন জ্বালিয়ে তাতে তিল, রেওড়ি, চিনেবাদাম আর পপকর্ন দেন, দুল্লা ভাট্টির লোকগান গান আর ভাংড়া-গিদ্ধা নাচেন। আমাদের পৌষ সংক্রান্তির মতোই এটি ফসল ঘরে তোলার আনন্দ।'),
               ('প্রথম লোহরি বিশেষ কেন?', 'বিয়ের পরে বা সন্তানের জন্মের পরে পরিবারের প্রথম লোহরি খুব ধুমধাম করে পালন হয়; আত্মীয়রা আগুন ঘিরে নবদম্পতি বা শিশুকে আশীর্বাদ করেন।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা হোয়াটসঅ্যাপে শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- Netaji Jayanti / Parakram Diwas
O['netaji-jayanti'] = dict(
    slug='netaji-jayanti-wishes', motif='flag', iso=f'{YEAR}-01-23',
    palettes=[['#7c2d12', '#ea580c', '#ffffff', '#fef3c7'], ['#14532d', '#15803d', '#ffffff', '#fdba74'], ['#1e3a8a', '#1d4ed8', '#ffffff', '#fb923c']],
    name=('Netaji Jayanti', 'नेताजी जयंती', 'নেতাজি জয়ন্তী'),
    card=('Parakram Diwas', 'पराक्रम दिवस की शुभकामनाएं', 'নেতাজি জয়ন্তীর শ্রদ্ধা'),
    h1=('Netaji Jayanti and Parakram Diwas Wishes', 'नेताजी जयंती और पराक्रम दिवस की शुभकामनाएं', 'নেতাজি জয়ন্তী ও পরাক্রম দিবসের শুভেচ্ছা'),
    date=(f'Saturday, 23 January {YEAR}: Netaji Subhas Chandra Bose\'s birth anniversary (Parakram Diwas)', f'शनिवार, 23 जनवरी {YEAR}: नेताजी सुभाष चंद्र बोस की जयंती (पराक्रम दिवस)', f'শনিবার, 23 জানুয়ারি {YEAR}: নেতাজি সুভাষচন্দ্র বসুর জন্মজয়ন্তী (পরাক্রম দিবস)'),
    sections={
        'en': [('Short Netaji Jayanti messages', [
            'On Parakram Diwas, we salute Netaji Subhas Chandra Bose and the courage he gave a nation. Jai Hind!',
            'Remembering Netaji today: a leader who believed India\'s freedom was worth every sacrifice.',
            'Courage, discipline and love for the country. Happy Parakram Diwas. Jai Hind.',
            'Netaji showed that a single determined heart can stir millions. Tribute on his Jayanti.',
            'May his courage live on in every Indian. Netaji Jayanti greetings to all.']),
            ('For family and children', [
            'Tell your children the story of Netaji today: of a young man who chose his country over comfort.',
            'Wishing my family a meaningful Parakram Diwas. May we always stand up for what is right, as Netaji did.',
            'To the little ones at home: be brave, be disciplined and love your country. Happy Netaji Jayanti.']),
            ('For friends', [
            'Friend, on Netaji Jayanti let us promise to be a little braver in the year ahead. Jai Hind!',
            'Today we remember the man behind "Delhi Chalo". May his fire inspire our own small battles.',
            'Netaji dreamed of an India where every person stood tall. Let us do our part. Happy Parakram Diwas.',
            'Some names never fade. Netaji is one of them. Remembering him today with pride.']),
            ('For colleagues, students and teachers', [
            'Wishing our team courage, discipline and unity this Parakram Diwas, values Netaji lived by.',
            'To every teacher who tells Netaji\'s story with pride: thank you. Happy Netaji Jayanti.',
            'Students, Netaji was a brilliant scholar who chose service to the nation. Let his life remind you to aim high.',
            'Warm Parakram Diwas greetings to our customers and partners. Jai Hind.']),
            ('Netaji Jayanti WhatsApp status', [
            'Courage has a name: Netaji. Jai Hind.',
            'Parakram Diwas: remembering the man behind Delhi Chalo.',
            'Stand tall, stay brave, serve the nation. Jai Hind.'])],
        'hi': [('छोटे संदेश', [
            'पराक्रम दिवस पर नेताजी सुभाष चंद्र बोस और उनके दिए साहस को सलाम। जय हिंद!',
            'आज नेताजी को याद करते हैं, जिनके लिए देश की आज़ादी हर क़ुर्बानी से बड़ी थी।',
            'हिम्मत, अनुशासन और देश से प्यार। पराक्रम दिवस की शुभकामनाएं। जय हिंद।',
            'नेताजी ने दिखाया कि एक दृढ़ इरादा लाखों दिलों को जगा सकता है। जयंती पर शत-शत नमन।',
            'उनका साहस हर भारतीय में ज़िंदा रहे। सभी को नेताजी जयंती की शुभकामनाएं।']),
            ('परिवार और बच्चों के लिए', [
            'आज बच्चों को नेताजी की कहानी ज़रूर सुनाएं: उस नौजवान की, जिसने आराम छोड़कर देश को चुना।',
            'मेरे परिवार को सार्थक पराक्रम दिवस की शुभकामनाएं। हम हमेशा सही के लिए खड़े हों, जैसे नेताजी खड़े हुए।',
            'घर के नन्हे-मुन्नों को: बहादुर बनो, अनुशासन रखो और देश से प्यार करो। नेताजी जयंती की शुभकामनाएं।']),
            ('दोस्तों के लिए', [
            'दोस्त, नेताजी जयंती पर वादा करें कि आने वाले साल में हम थोड़े और हिम्मती बनेंगे। जय हिंद!',
            'आज हम "दिल्ली चलो" का नारा देने वाले को याद करते हैं। उनका जज़्बा हमारी छोटी लड़ाइयों में भी हिम्मत भरे।',
            'नेताजी ऐसे भारत का सपना देखते थे जहां हर इंसान सिर उठाकर जिए। चलो अपना हिस्सा निभाएं।',
            'कुछ नाम कभी धुंधले नहीं होते। नेताजी उनमें से एक हैं। आज गर्व से उन्हें याद करते हैं।']),
            ('साथियों, छात्रों और शिक्षकों के लिए', [
            'इस पराक्रम दिवस पर हमारी टीम को हिम्मत, अनुशासन और एकता की शुभकामनाएं, जिन मूल्यों पर नेताजी जिए।',
            'हर उस शिक्षक को धन्यवाद जो गर्व से नेताजी की कहानी सुनाते हैं। नेताजी जयंती की शुभकामनाएं।',
            'छात्रो, नेताजी एक मेधावी छात्र थे जिन्होंने देश की सेवा को चुना। उनका जीवन आपको ऊंचा लक्ष्य रखना सिखाए।',
            'हमारे ग्राहकों और साझेदारों को पराक्रम दिवस की शुभकामनाएं। जय हिंद।']),
            ('व्हाट्सऐप स्टेटस', [
            'साहस का एक नाम: नेताजी। जय हिंद।',
            'पराक्रम दिवस: "दिल्ली चलो" वाले नेताजी को नमन।',
            'सिर ऊंचा, हौसला बुलंद, देश सबसे पहले। जय हिंद।'])],
        'bn': [('ছোট্ট শ্রদ্ধাবার্তা', [
            'নেতাজি সুভাষচন্দ্র বসুর জন্মজয়ন্তীতে সশ্রদ্ধ প্রণাম। জয় হিন্দ!',
            'আজ মনে পড়ে সেই মানুষটিকে, যাঁর কাছে দেশের স্বাধীনতা ছিল সব ত্যাগের চেয়ে বড়।',
            'সাহস, শৃঙ্খলা আর দেশের প্রতি ভালোবাসা। পরাক্রম দিবসের শুভেচ্ছা। জয় হিন্দ।',
            'একটা অদম্য মন যে লক্ষ মানুষকে জাগাতে পারে, নেতাজি তা দেখিয়েছিলেন। জন্মদিনে শ্রদ্ধা।',
            'বাংলার গর্ব, দেশের গর্ব। নেতাজির সাহস বেঁচে থাকুক প্রতিটা ভারতীয়র মনে।']),
            ('পরিবার আর ছোটদের জন্য', [
            'আজ ছোটদের নেতাজির গল্প শোনান: সেই তরুণের কথা, যিনি আরাম ছেড়ে দেশকে বেছে নিয়েছিলেন।',
            'বাড়ির সবাইকে অর্থবহ নেতাজি জয়ন্তীর শুভেচ্ছা। নেতাজির মতো আমরাও যেন সবসময় ন্যায়ের পাশে দাঁড়াই।',
            'বাড়ির খুদেদের: সাহসী হও, শৃঙ্খলা রাখো আর দেশকে ভালোবাসো। নেতাজি জয়ন্তীর শুভেচ্ছা।',
            '23 জানুয়ারির সকালে পাড়ার প্রভাতফেরি আর শাঁখের আওয়াজ — ছোটবেলার সেই দিনগুলোকে প্রণাম।']),
            ('বন্ধুদের জন্য', [
            'বন্ধু, নেতাজি জয়ন্তীতে কথা দিই, সামনের বছর আমরা আরেকটু সাহসী হব। জয় হিন্দ!',
            'আজ স্মরণ করি "দিল্লি চলো"-র ডাক দেওয়া মানুষটিকে। তাঁর তেজ আমাদের ছোট লড়াইগুলোতেও সাহস দিক।',
            'নেতাজি স্বপ্ন দেখতেন এমন ভারতের, যেখানে প্রত্যেকে মাথা উঁচু করে বাঁচবে। চল, নিজের ভাগটুকু করি।',
            'কিছু নাম কখনো ফিকে হয় না। নেতাজি তাঁদের একজন। আজ গর্বের সঙ্গে তাঁকে মনে করি।']),
            ('সহকর্মী, ছাত্রছাত্রী আর শিক্ষকদের জন্য', [
            'এই পরাক্রম দিবসে আমাদের টিমকে সাহস, শৃঙ্খলা আর একতার শুভেচ্ছা, যে মূল্যবোধে নেতাজি বেঁচেছিলেন।',
            'যে শিক্ষকরা গর্বের সঙ্গে নেতাজির গল্প বলেন, তাঁদের ধন্যবাদ। নেতাজি জয়ন্তীর শুভেচ্ছা।',
            'ছাত্রছাত্রীরা, নেতাজি ছিলেন মেধাবী ছাত্র, তবু বেছে নিয়েছিলেন দেশের সেবা। তাঁর জীবন তোমাদের বড় লক্ষ্য রাখতে শেখাক।',
            'আমাদের গ্রাহক ও সহযোগীদের নেতাজি জয়ন্তী ও পরাক্রম দিবসের শুভেচ্ছা। জয় হিন্দ।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'সাহসের আরেক নাম নেতাজি। জয় হিন্দ।',
            'পরাক্রম দিবস: "দিল্লি চলো"-র মানুষটিকে প্রণাম।',
            'মাথা উঁচু, মন অদম্য, দেশ সবার আগে। জয় হিন্দ।'])],
    },
    money={
        'en': f'''<h2>Parakram for your money: take charge of your retirement</h2>
                    <p>Courage is not only for battlefields. Facing your own retirement numbers takes some too. ₹5,000 a month invested for 30 years grows to about <b>{inr(RET30)}</b> at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li><b>Find your number.</b> The <a href="retirement-calculator">retirement calculator</a> shows how much you need and how much to save each month.</li>
                        <li><b>Consider the NPS</b> for disciplined, long-term retirement saving. See what it can build in the <a href="national-pension-system-nps-calculator">NPS calculator</a>.</li>
                        <li><b>Do not forget inflation.</b> The <a href="inflation-calculator-india">inflation calculator</a> shows what today\'s expenses may cost when you retire.</li>
                    </ul>''',
        'hi': f'''<h2>पैसों में भी पराक्रम: अपने रिटायरमेंट की कमान ख़ुद संभालें</h2>
                    <p>हिम्मत सिर्फ़ मैदान-ए-जंग के लिए नहीं होती। अपने रिटायरमेंट के आंकड़ों का सामना करने में भी हिम्मत लगती है। 30 साल तक हर महीने ₹5,000 का निवेश, अनुमानित 12% सालाना पर लगभग <b>{inr(RET30)}</b> बन जाता है (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li><b>अपनी रकम जानें।</b> <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> बताता है कितना चाहिए और हर महीने कितना बचाना है।</li>
                        <li><b>NPS पर विचार करें</b>, अनुशासित और लंबी रिटायरमेंट बचत के लिए। <a href="/hi/national-pension-system-nps-calculator">NPS कैलकुलेटर</a> में देखें यह कितना बना सकता है।</li>
                        <li><b>महंगाई को न भूलें।</b> <a href="/hi/inflation-calculator-india">महंगाई कैलकुलेटर</a> दिखाता है कि आज का ख़र्च रिटायरमेंट तक कितना हो सकता है।</li>
                    </ul>''',
        'bn': f'''<h2>টাকার ব্যাপারেও পরাক্রম: নিজের অবসরের দায়িত্ব নিজে নিন</h2>
                    <p>সাহস শুধু যুদ্ধক্ষেত্রের জন্য নয়। নিজের অবসরের হিসেবের মুখোমুখি হতেও সাহস লাগে। 30 বছর ধরে মাসে ₹5,000 বিনিয়োগ, আনুমানিক বছরে 12% রিটার্নে প্রায় <b>{inr(RET30)}</b> হয় (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li><b>নিজের অঙ্কটা জানুন।</b> <a href="/bn/retirement-calculator">অবসর ক্যালকুলেটর</a> দেখায় কত লাগবে আর মাসে কত জমাতে হবে।</li>
                        <li><b>NPS ভেবে দেখুন</b>, শৃঙ্খলাবদ্ধ আর দীর্ঘমেয়াদি অবসর-সঞ্চয়ের জন্য। <a href="/bn/national-pension-system-nps-calculator">NPS ক্যালকুলেটরে</a> দেখুন কত গড়তে পারে।</li>
                        <li><b>মূল্যবৃদ্ধি ভুলবেন না।</b> <a href="/bn/inflation-calculator-india">মূল্যস্ফীতি ক্যালকুলেটর</a> দেখায় আজকের খরচ অবসরের সময় কত হতে পারে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is Netaji Jayanti in {YEAR}?', f'Netaji Jayanti is on Saturday, 23 January {YEAR}. Netaji Subhas Chandra Bose was born on 23 January 1897 in Cuttack, so the day falls on 23 January every year.'),
               ('What is Parakram Diwas?', 'In 2021 the Government of India declared Netaji\'s birth anniversary, 23 January, as Parakram Diwas (Day of Courage), to honour his spirit and his service to the nation.'),
               ('How is Netaji Jayanti observed?', 'People garland his statues and portraits, schools and clubs hold prabhat pheris, flag hoisting, songs and quiz contests, and in West Bengal and Odisha the day is marked with special warmth. Many people share messages ending with "Jai Hind", the greeting he popularised.'),
               ('Can I make a Netaji Jayanti card with my name?', 'Yes. Use the card maker at the top of this page: add your name, pick a message and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में नेताजी जयंती कब है?', f'नेताजी जयंती शनिवार, 23 जनवरी {YEAR} को है। नेताजी सुभाष चंद्र बोस का जन्म 23 जनवरी 1897 को कटक में हुआ था, इसलिए यह हर साल 23 जनवरी को मनाई जाती है।'),
               ('पराक्रम दिवस क्या है?', 'भारत सरकार ने 2021 में नेताजी की जयंती, 23 जनवरी, को पराक्रम दिवस घोषित किया, ताकि उनके साहस और देश सेवा को सम्मान दिया जा सके।'),
               ('नेताजी जयंती कैसे मनाई जाती है?', 'लोग उनकी प्रतिमाओं और तस्वीरों पर माला चढ़ाते हैं; स्कूल और क्लब प्रभात फेरी, झंडा फहराने, गीत और क्विज़ का आयोजन करते हैं। पश्चिम बंगाल और ओडिशा में यह दिन ख़ास उत्साह से मनाया जाता है। बहुत से लोग अपने संदेश "जय हिंद" से ख़त्म करते हैं, जिसे नेताजी ने लोकप्रिय बनाया।'),
               ('क्या अपने नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में अपना नाम जोड़ें, संदेश और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে নেতাজি জয়ন্তী কবে?', f'নেতাজি জয়ন্তী শনিবার, 23 জানুয়ারি {YEAR}। নেতাজি সুভাষচন্দ্র বসু 1897 সালের 23 জানুয়ারি কটকে জন্মেছিলেন, তাই প্রতি বছর 23 জানুয়ারি দিনটি পালিত হয়।'),
               ('পরাক্রম দিবস কী?', 'ভারত সরকার 2021 সালে নেতাজির জন্মদিন, 23 জানুয়ারিকে পরাক্রম দিবস ঘোষণা করে, তাঁর সাহস আর দেশসেবাকে সম্মান জানাতে।'),
               ('নেতাজি জয়ন্তী কীভাবে পালন হয়?', 'মানুষ তাঁর মূর্তি ও ছবিতে মালা দেন; স্কুল আর ক্লাবে প্রভাতফেরি, পতাকা উত্তোলন, গান আর কুইজ হয়। পশ্চিমবঙ্গ আর ওড়িশায় দিনটি বিশেষ আবেগে পালিত হয়, অনেক পাড়ায় দুপুরে শাঁখ বাজানো হয়। অনেকে বার্তা শেষ করেন "জয় হিন্দ" দিয়ে, যা নেতাজি জনপ্রিয় করেছিলেন।'),
               ('নিজের নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নিজের নাম লিখুন, বার্তা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })

# ---------------------------------------------------------------- National Girl Child Day
O['girl-child-day'] = dict(
    slug='national-girl-child-day-wishes', motif='heart', iso=f'{YEAR}-01-24',
    palettes=[['#9d174d', '#db2777', '#ffffff', '#fde68a'], ['#5b21b6', '#7c3aed', '#ffffff', '#f9a8d4'], ['#0f766e', '#0891b2', '#ffffff', '#fecdd3']],
    name=('National Girl Child Day', 'राष्ट्रीय बालिका दिवस', 'জাতীয় কন্যাশিশু দিবস'),
    card=('Happy Girl Child Day', 'राष्ट्रीय बालिका दिवस की शुभकामनाएं', 'জাতীয় কন্যাশিশু দিবসের শুভেচ্ছা'),
    h1=('National Girl Child Day Wishes', 'राष्ट्रीय बालिका दिवस की शुभकामनाएं', 'জাতীয় কন্যাশিশু দিবসের শুভেচ্ছা'),
    date=(f'Sunday, 24 January {YEAR}', f'रविवार, 24 जनवरी {YEAR}', f'রবিবার, 24 জানুয়ারি {YEAR}'),
    sections={
        'en': [('Short Girl Child Day wishes', [
            'Happy National Girl Child Day! May every girl grow up safe, healthy, educated and free to dream.',
            'A daughter is not a responsibility, she is a blessing and a future leader. Happy Girl Child Day.',
            'Give her books, give her wings, give her a voice. Happy National Girl Child Day.',
            'Every girl deserves a classroom, a playground and a chance. Let us make sure she gets them.',
            'Here is to the girls who ask why, climb higher and never stop learning.']),
            ('For your daughter', [
            'To my daughter: you can be anything you want. I will be cheering from the front row. Happy Girl Child Day.',
            'My little girl, your laughter is the best sound in our home. Dream big; we are right behind you.',
            'Beta, never let anyone tell you that something is "not for girls". The whole world is yours.',
            'To my daughter: be kind, be brave and be yourself. That is more than enough.']),
            ('For nieces, sisters and young girls in the family', [
            'To my little sister: study hard, play harder and always speak your mind. Happy Girl Child Day!',
            'To my niece: the sky is not the limit, it is just the view. Keep going.',
            'Wishing all the girls in our family good health, great teachers and the courage to follow their dreams.']),
            ('For teachers, schools and communities', [
            'Thank you to every teacher who tells a girl she can. Happy National Girl Child Day.',
            'To every parent saving for a daughter\'s education: you are building the future. Happy Girl Child Day.',
            'Wishing our customers and their daughters a bright future. Happy National Girl Child Day.',
            'A village that educates its girls changes for generations. Happy Girl Child Day.']),
            ('Girl Child Day WhatsApp status', [
            'Educate her. Believe in her. Watch her fly.',
            'Daughters are not a burden. They are the future.',
            'Her dreams matter. Happy National Girl Child Day.'])],
        'hi': [('छोटी शुभकामनाएं', [
            'राष्ट्रीय बालिका दिवस की शुभकामनाएं! हर बेटी सुरक्षित, स्वस्थ और पढ़ी-लिखी बड़ी हो, और खुलकर सपने देखे।',
            'बेटी बोझ नहीं, आशीर्वाद है और कल की लीडर भी। बालिका दिवस की शुभकामनाएं।',
            'उसे किताबें दो, पंख दो, आवाज़ दो। राष्ट्रीय बालिका दिवस मुबारक।',
            'हर बेटी को क्लासरूम, खेल का मैदान और एक मौक़ा मिलना चाहिए। आइए यह पक्का करें।',
            'उन सभी बेटियों के नाम जो "क्यों" पूछती हैं, ऊंचा चढ़ती हैं और सीखना कभी नहीं छोड़तीं।']),
            ('अपनी बेटी के लिए', [
            'मेरी बेटी को: तुम जो चाहो बन सकती हो, और मैं सबसे आगे बैठकर ताली बजाऊंगा। बालिका दिवस की शुभकामनाएं।',
            'मेरी गुड़िया, तुम्हारी हंसी हमारे घर की सबसे प्यारी आवाज़ है। बड़े सपने देखो, हम तुम्हारे साथ हैं।',
            'बेटा, किसी को यह मत कहने देना कि कोई काम "लड़कियों के लिए नहीं" है। पूरी दुनिया तुम्हारी है।',
            'मेरी बेटी को: दयालु रहो, बहादुर रहो और जैसी हो वैसी ही रहो। इतना काफ़ी है।']),
            ('भतीजी, बहन और परिवार की बेटियों के लिए', [
            'मेरी छोटी बहन को: ख़ूब पढ़ो, ख़ूब खेलो और हमेशा अपनी बात खुलकर कहो। बालिका दिवस की शुभकामनाएं!',
            'मेरी भतीजी को: आसमान कोई सीमा नहीं, बस एक नज़ारा है। आगे बढ़ती रहो।',
            'परिवार की सभी बेटियों को अच्छी सेहत, अच्छे शिक्षक और अपने सपनों के पीछे जाने की हिम्मत मिले।']),
            ('शिक्षकों, स्कूलों और समाज के लिए', [
            'हर उस शिक्षक को धन्यवाद जो किसी बेटी से कहते हैं, "तुम कर सकती हो।" राष्ट्रीय बालिका दिवस की शुभकामनाएं।',
            'बेटी की पढ़ाई के लिए बचत करने वाले हर माता-पिता को: आप भविष्य बना रहे हैं। बालिका दिवस मुबारक।',
            'हमारे ग्राहकों और उनकी बेटियों को उज्ज्वल भविष्य की शुभकामनाएं।',
            'जो गांव अपनी बेटियों को पढ़ाता है, वह पीढ़ियों के लिए बदल जाता है। बालिका दिवस की शुभकामनाएं।']),
            ('व्हाट्सऐप स्टेटस', [
            'उसे पढ़ाओ, उस पर भरोसा करो, उसे उड़ते देखो।',
            'बेटियां बोझ नहीं, भविष्य हैं।',
            'उसके सपने मायने रखते हैं। राष्ट्रीय बालिका दिवस की शुभकामनाएं।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'জাতীয় কন্যাশিশু দিবসের শুভেচ্ছা! প্রতিটা মেয়ে বড় হোক নিরাপদে, সুস্থভাবে, পড়াশোনা নিয়ে, আর মন খুলে স্বপ্ন দেখুক।',
            'মেয়ে বোঝা নয়, আশীর্বাদ, আর আগামী দিনের নেত্রী। কন্যাশিশু দিবসের শুভেচ্ছা।',
            'ওকে বই দিন, ডানা দিন, কণ্ঠ দিন। শুভ জাতীয় কন্যাশিশু দিবস।',
            'প্রতিটা মেয়ের প্রাপ্য একটা ক্লাসঘর, একটা খেলার মাঠ আর একটা সুযোগ। আসুন, সেটা নিশ্চিত করি।',
            'সেই সব মেয়েদের জন্য, যারা "কেন" জিজ্ঞেস করে, আরও উঁচুতে ওঠে আর শেখা থামায় না।']),
            ('নিজের মেয়ের জন্য', [
            'আমার মেয়েকে: তুই যা চাস তা-ই হতে পারিস, আর আমি সামনের সারিতে বসে হাততালি দেব। কন্যাশিশু দিবসের শুভেচ্ছা।',
            'আমার ছোট্ট মা, তোর হাসিই আমাদের বাড়ির সবচেয়ে মিষ্টি শব্দ। বড় স্বপ্ন দেখ, আমরা পাশে আছি।',
            'মা রে, কেউ যেন কখনো বলতে না পারে কোনো কাজ "মেয়েদের জন্য নয়"। গোটা পৃথিবীটা তোর।',
            'আমার মেয়েকে: দয়ালু হ, সাহসী হ, আর যেমন আছিস তেমনই থাক। এটুকুই যথেষ্ট।']),
            ('বোন, ভাইঝি-ভাগ্নি আর বাড়ির মেয়েদের জন্য', [
            'আমার ছোট বোনকে: মন দিয়ে পড়, জমিয়ে খেল, আর সবসময় নিজের কথা স্পষ্ট বল। শুভ কন্যাশিশু দিবস!',
            'আমার ভাগ্নিকে: আকাশ সীমানা নয়, শুধু একটা দৃশ্য। এগিয়ে চল।',
            'বাড়ির সব মেয়ে পাক সুস্থ শরীর, ভালো শিক্ষক আর নিজের স্বপ্নের পিছনে ছোটার সাহস।']),
            ('শিক্ষক, স্কুল আর সমাজের জন্য', [
            'প্রত্যেক শিক্ষককে ধন্যবাদ, যিনি কোনো মেয়েকে বলেন, "তুমি পারবে।" জাতীয় কন্যাশিশু দিবসের শুভেচ্ছা।',
            'মেয়ের পড়াশোনার জন্য সঞ্চয় করছেন যে বাবা-মায়েরা: আপনারা ভবিষ্যৎ গড়ছেন। কন্যাশিশু দিবসের শুভেচ্ছা।',
            'আমাদের গ্রাহক আর তাঁদের মেয়েদের উজ্জ্বল ভবিষ্যতের শুভেচ্ছা।',
            'যে গ্রাম মেয়েদের পড়ায়, সে গ্রাম বদলে যায় প্রজন্মের পর প্রজন্ম। শুভ কন্যাশিশু দিবস।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস', [
            'ওকে পড়াও, ওকে বিশ্বাস করো, ওকে উড়তে দেখো।',
            'মেয়েরা বোঝা নয়, ভবিষ্যৎ।',
            'ওর স্বপ্নের দাম আছে। শুভ জাতীয় কন্যাশিশু দিবস।'])],
    },
    money={
        'en': f'''<h2>Plan her education fund today</h2>
                    <p>The best gift for a daughter is a plan for her education. To build ₹25 lakh for college in 18 years, you would need a SIP of about <b>{inr(EDU18)}</b> a month at an assumed 12% a year (returns are not guaranteed).</p>
                    <ul>
                        <li><b>For a daughter under 10</b>, see what a <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi account</a> can build with regular yearly deposits.</li>
                        <li><b>Set an education goal</b> and work out the monthly amount in the <a href="goal-sip-calculator">goal SIP calculator</a>.</li>
                        <li><b>Allow for rising fees.</b> Education costs rise faster than most prices; the <a href="inflation-calculator-india">inflation calculator</a> shows what today\'s fees could become.</li>
                    </ul>''',
        'hi': f'''<h2>उसकी पढ़ाई का फ़ंड आज ही प्लान करें</h2>
                    <p>बेटी के लिए सबसे अच्छा तोहफ़ा उसकी पढ़ाई की पक्की योजना है। 18 साल में कॉलेज के लिए ₹25 लाख जुटाने हों, तो अनुमानित 12% सालाना पर हर महीने लगभग <b>{inr(EDU18)}</b> की SIP चाहिए (रिटर्न की गारंटी नहीं है)।</p>
                    <ul>
                        <li><b>10 साल से छोटी बेटी के लिए</b> देखें कि हर साल नियमित जमा से <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि खाता</a> कितना बना सकता है।</li>
                        <li><b>पढ़ाई का लक्ष्य तय करें</b> और हर महीने की रकम <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> में निकालें।</li>
                        <li><b>बढ़ती फ़ीस का ध्यान रखें।</b> पढ़ाई का ख़र्च बाक़ी चीज़ों से तेज़ बढ़ता है; <a href="/hi/inflation-calculator-india">महंगाई कैलकुलेटर</a> दिखाता है आज की फ़ीस कितनी हो सकती है।</li>
                    </ul>''',
        'bn': f'''<h2>ওর পড়াশোনার তহবিল আজই পরিকল্পনা করুন</h2>
                    <p>মেয়ের জন্য সেরা উপহার তার পড়াশোনার একটা পাকা পরিকল্পনা। 18 বছরে কলেজের জন্য ₹25 লাখ জমাতে চাইলে, আনুমানিক বছরে 12% রিটার্নে মাসে প্রায় <b>{inr(EDU18)}</b>-এর SIP লাগবে (রিটার্নের নিশ্চয়তা নেই)।</p>
                    <ul>
                        <li><b>10 বছরের কম বয়সী মেয়ের জন্য</b> দেখুন নিয়মিত বার্ষিক জমায় <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি অ্যাকাউন্ট</a> কত গড়তে পারে।</li>
                        <li><b>পড়াশোনার লক্ষ্য ঠিক করুন</b> আর মাসিক অঙ্ক বের করুন <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটরে</a>।</li>
                        <li><b>বাড়তে থাকা ফি-র কথা মাথায় রাখুন।</b> পড়াশোনার খরচ অন্য জিনিসের চেয়ে দ্রুত বাড়ে; <a href="/bn/inflation-calculator-india">মূল্যস্ফীতি ক্যালকুলেটর</a> দেখায় আজকের ফি কত হতে পারে।</li>
                    </ul>''',
    },
    faqs={
        'en': [(f'When is National Girl Child Day in {YEAR}?', f'National Girl Child Day is on Sunday, 24 January {YEAR}. It is observed on 24 January every year.'),
               ('Why is National Girl Child Day celebrated?', 'The Ministry of Women and Child Development started the day in 2008 to raise awareness about the rights of girls and the importance of their education, health and nutrition, and to work against discrimination they face.'),
               ('How is it different from International Day of the Girl Child?', 'National Girl Child Day is India\'s own observance on 24 January. The United Nations marks the International Day of the Girl Child on 11 October.'),
               ('Can I make a Girl Child Day card with a name?', 'Yes. Use the card maker at the top of this page: add a name, pick a wish and a design, then download or share it. It is free and made in your browser.')],
        'hi': [(f'{YEAR} में राष्ट्रीय बालिका दिवस कब है?', f'राष्ट्रीय बालिका दिवस रविवार, 24 जनवरी {YEAR} को है। यह हर साल 24 जनवरी को मनाया जाता है।'),
               ('राष्ट्रीय बालिका दिवस क्यों मनाया जाता है?', 'महिला एवं बाल विकास मंत्रालय ने 2008 में यह दिन शुरू किया, ताकि बेटियों के अधिकारों, उनकी पढ़ाई, सेहत और पोषण के महत्व के बारे में जागरूकता बढ़े और उनके साथ होने वाले भेदभाव के ख़िलाफ़ काम हो।'),
               ('यह अंतरराष्ट्रीय बालिका दिवस से कैसे अलग है?', 'राष्ट्रीय बालिका दिवस भारत का अपना दिवस है, जो 24 जनवरी को मनाया जाता है। संयुक्त राष्ट्र अंतरराष्ट्रीय बालिका दिवस 11 अक्टूबर को मनाता है।'),
               ('क्या नाम वाला कार्ड बना सकते हैं?', 'हां। ऊपर कार्ड मेकर में नाम जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')],
        'bn': [(f'{YEAR} সালে জাতীয় কন্যাশিশু দিবস কবে?', f'জাতীয় কন্যাশিশু দিবস রবিবার, 24 জানুয়ারি {YEAR}। প্রতি বছর 24 জানুয়ারি পালিত হয়।'),
               ('জাতীয় কন্যাশিশু দিবস কেন পালন করা হয়?', 'নারী ও শিশু উন্নয়ন মন্ত্রক 2008 সালে এই দিনটি শুরু করে, যাতে মেয়েদের অধিকার, তাদের পড়াশোনা, স্বাস্থ্য আর পুষ্টির গুরুত্ব নিয়ে সচেতনতা বাড়ে, আর তাদের প্রতি বৈষম্যের বিরুদ্ধে কাজ হয়।'),
               ('আন্তর্জাতিক কন্যাশিশু দিবসের সঙ্গে তফাত কী?', 'জাতীয় কন্যাশিশু দিবস ভারতের নিজস্ব দিবস, 24 জানুয়ারি। রাষ্ট্রসংঘ আন্তর্জাতিক কন্যাশিশু দিবস পালন করে 11 অক্টোবর।'),
               ('নাম দিয়ে কার্ড বানানো যায়?', 'হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')],
    })
