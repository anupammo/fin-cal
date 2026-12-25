"""Evergreen wish pages: birthday and anniversary (no date; kept out of the festival calendar)."""
from wish_helpers import inr, sip_fv
E = {}

# Birthday money numbers (assumed returns, not guaranteed)
KID_SIP, KID_YRS, KID_R = 1000, 18, 12
KID18 = sip_fv(KID_SIP, KID_R, KID_YRS)
RET_SIP, RET_R = 5000, 12
RET30 = sip_fv(RET_SIP, RET_R, 30)   # from age 30 to 60
RET40 = sip_fv(RET_SIP, RET_R, 20)   # from age 40 to 60

# Anniversary money numbers (assumed returns, not guaranteed)
GOAL_SIP, GOAL_R, GOAL_YRS = 10000, 10, 10
GOAL10 = sip_fv(GOAL_SIP, GOAL_R, GOAL_YRS)
EXP_MONTH, EMERG_MONTHS = 40000, 6
EMERG = EXP_MONTH * EMERG_MONTHS
INCOME, COVER_X = 800000, 10
COVER = INCOME * COVER_X

CARD_EN = ('Yes. Use the card maker at the top of this page: type a name, add a photo if you like, pick a wish and a design, then download or share it. '
           'Add a "send to" name to get a personal link, or make a short video card. It is free and is made in your browser.')
CARD_HI = ('हां। ऊपर कार्ड मेकर में नाम लिखें, चाहें तो फ़ोटो जोड़ें, शुभकामना और डिज़ाइन चुनें, फिर डाउनलोड या शेयर करें। '
           '"किसे भेजना है" में नाम लिखकर पर्सनल लिंक बनाएं या छोटा वीडियो कार्ड बनाएं। यह मुफ़्त है और आपके ब्राउज़र में ही बनता है।')
CARD_BN = ('হ্যাঁ। ওপরের কার্ড মেকারে নাম লিখুন, চাইলে ছবি যোগ করুন, শুভেচ্ছা আর ডিজাইন বাছুন, তারপর ডাউনলোড বা শেয়ার করুন। '
           '"কাকে পাঠাবেন" ঘরে নাম লিখে পার্সোনাল লিংক বানান, বা ছোট একটা ভিডিও কার্ড বানান। বিনামূল্যে, আর আপনার ব্রাউজারেই তৈরি হয়।')

E['birthday'] = dict(
    slug='birthday-wishes', motif='confetti', evergreen=True,
    palettes=[['#7c2d12', '#c2410c', '#ffffff', '#fde68a'], ['#831843', '#be185d', '#ffffff', '#fbcfe8'], ['#1e3a8a', '#4338ca', '#ffffff', '#fcd34d']],
    name=('birthday', 'जन्मदिन', 'জন্মদিন'),
    card=('Happy Birthday', 'जन्मदिन मुबारक', 'শুভ জন্মদিন'),
    h1=('Birthday Wishes', 'जन्मदिन की शुभकामनाएं', 'জন্মদিনের শুভেচ্ছা'),
    date=('For any day of the year: family, friends and colleagues',
          'साल के किसी भी दिन के लिए: परिवार, दोस्त और साथी',
          'বছরের যে কোনো দিনের জন্য: পরিবার, বন্ধু আর সহকর্মী'),
    sections={
        'en': [('Short birthday wishes', [
            "Happy birthday! May this year bring you good health, easy laughter and plans that actually work out.",
            "Wishing you a birthday as warm as your first cup of chai and a year twice as sweet.",
            "Happy birthday! Here's to more good days, fewer worries and cake that tastes as good as it looks.",
            "Many happy returns of the day. May every candle you blow out today light up something new this year.",
            "Happy birthday to someone who makes ordinary days better just by being in them.",
            "On your birthday I wish you calm mornings, full evenings and people who show up for you."]),
            ('Birthday wishes for mom', [
            "Happy birthday, Maa. You remember every allergy, every exam date and every friend's name. Today, let us remember you.",
            "Maa, the house smells of your cooking even on the days you are away. Happy birthday to the heart of our home.",
            "Happy birthday, Mom. Thank you for the tiffins, the late-night talks and the faith in me when I had none.",
            "To the woman who taught me that kindness is a strength: happy birthday, Maa. Today you rest and we cook.",
            "Happy birthday, Mom. May this year give back even half the care you have given all of us."]),
            ('Birthday wishes for dad', [
            "Happy birthday, Papa. You taught me to ride a cycle by letting go at the right moment, and that trust is still with me.",
            "To the man who checks the gas knob twice every night so we can sleep easy: happy birthday, Papa.",
            "Happy birthday, Dad. Your quiet sacrifices built the life I have today. May this year be all about you.",
            "Papa, thank you for every scooter ride to school and every 'I'll handle it'. Wishing you a very happy birthday.",
            "Happy birthday to my first hero and my forever advisor. May your health stay strong and your jokes stay just as bad."]),
            ('Birthday wishes for wife', [
            "Happy birthday to my wife, my best friend and the only person who can find my keys in ten seconds. Love you.",
            "Every year with you feels like home getting warmer. Happy birthday, my love.",
            "Happy birthday, jaan. May this year give you time for yourself, courage for your dreams and long, slow Sunday mornings.",
            "You turned four walls into a home and every plan into an adventure. Happy birthday to the love of my life."]),
            ('Birthday wishes for husband', [
            "Happy birthday to my husband, my partner in every adventure and every grocery run. Love you more each year.",
            "Happy birthday, my love. Thank you for the morning tea, the patience and the way you make me laugh.",
            "To the one who holds my hand in every crowd: happy birthday. May this year be as kind to you as you are to me.",
            "Happy birthday, jaan. Here's to more road trips, more lazy dinners and many more years side by side."]),
            ('Birthday wishes for son', [
            "Happy birthday, beta. Watching you grow is the best thing that has ever happened to us. Keep being you.",
            "To our son, who is braver than he knows and kinder than he shows: happy birthday. We are so proud of you.",
            "Happy birthday to our boy. May you always have good friends, a curious mind and the courage to try again.",
            "Beta, the world needs your laughter and your big heart. Happy birthday, and may this year be your best yet."]),
            ('Birthday wishes for daughter', [
            "Happy birthday to our daughter, our sunshine and our loudest cheerleader. May all your dreams find their wings.",
            "Beti, you light up every room you walk into. Happy birthday, and never let anyone dim that light.",
            "Happy birthday, my girl. Be bold, be kind and always know there is a home that believes in you.",
            "Fly as far as you want, beti. The door at home will always be open. Happy birthday."]),
            ('For brother and sister', [
            "Happy birthday, bhai. You were my first friend, my first rival and my forever partner in crime.",
            "Happy birthday to my brother, who still steals the last piece of mithai and still gets away with it.",
            "Didi, you covered for me, guided me and fed me when Maa wasn't looking. Happy birthday to my second mother.",
            "Happy birthday, sis. Thanks for every borrowed outfit, every secret kept and every fight we laugh about now.",
            "However far life takes us, we'll always share the same childhood. Happy birthday to my lifelong teammate."]),
            ('For your best friend', [
            "Happy birthday to my best friend, the person who knows all my stories and stays anyway.",
            "Years of chai, gossip and terrible selfies later, you are still my favourite person. Happy birthday, yaar.",
            "Happy birthday! Thank you for answering my 2 a.m. calls and almost never saying 'I told you so'.",
            "To the friend who feels like family: may your year be full of wins, road trips and good food. Happy birthday!",
            "Happy birthday to my person. Whatever this year brings, you've got me in your corner."]),
            ('For your boss and colleagues', [
            "Happy birthday! Thank you for your guidance and for leading with patience. Wishing you a great year ahead.",
            "Wishing you a very happy birthday. May the year ahead bring you good health, success and some well-earned holidays.",
            "Happy birthday to a leader who listens. Thank you for making our team a place where every idea is welcome.",
            "Happy birthday to my favourite desk neighbour! May your coffee be strong and your inbox be light.",
            "Happy birthday from all of us! Thanks for being the colleague with a spare charger and a kind word, always."]),
            ('For grandparents', [
            "Happy birthday, Dadi. Your stories and your parathas are the best parts of my childhood. Love you always.",
            "Happy birthday, Nana. Thank you for the evening walks, the old songs and the endless patience.",
            "Happy birthday to the roots of our family. May your days be full of grandchildren, laughter and your favourite sweets.",
            "Dadaji, may every blessing you give us come back to you today. Wishing you good health and a very happy birthday."]),
            ("Kids' birthday and 1st birthday wishes", [
            "Happy 1st birthday, little one! One year of giggles, sleepless nights and so much love. The world is better with you in it.",
            "Happy first birthday to our tiny star. May your life be full of soft blankets, big laughs and people who adore you.",
            "Happy birthday, champ! May your cake be huge, your balloons never pop and your day be full of fun.",
            "To the birthday kid: keep asking questions, keep dancing like nobody's watching and keep being wonderfully you.",
            "Happy birthday, little one. May you grow up curious, kind and always surrounded by love."]),
            ('Milestone birthdays: 18th, 30th, 50th, 60th', [
            "Happy 18th birthday! Welcome to voting, big decisions and your own savings account. We're so proud of you.",
            "Happy 30th! May this decade bring clearer goals, deeper friendships and the freedom to do things your way.",
            "Happy 50th birthday! Half a century of wisdom, warmth and stories. Here's to the next chapter, written your way.",
            "Happy 60th birthday! You've given so much to so many. May this new chapter bring health, rest and time for what you love.",
            "Some birthdays are bigger than others. May this milestone be celebrated as generously as you love everyone around you."]),
            ('Funny but kind birthday wishes', [
            "Happy birthday! I wanted to bake you a cake, but I love you too much to make you eat it. Ordered one instead.",
            "Happy birthday to someone whose dance moves are famous at every family wedding. Please don't hold back tonight.",
            "Today the diet is cancelled and the second slice is compulsory. Happy birthday!",
            "I tried to write you a poem, but nothing rhymed. So, plainly: you're wonderful. Happy birthday!"]),
            ('Belated and long-distance birthday wishes', [
            "Happy belated birthday! I missed the date, but not the chance to say how glad I am you were born.",
            "Sorry this is late. The wish is still fresh, warm and full of love. Happy belated birthday!",
            "Belated birthday wishes, with a promise: the treat is on me next time we meet.",
            "Miles between us, but I'm right there with you when you blow out the candles. Happy birthday from far away.",
            "Different cities, same cake. Video call tonight and we cut it together. Happy birthday!",
            "Far away, but I still keep up with every bit of good news in your life. Happy birthday, see you soon."]),
            ('Birthday WhatsApp status and captions', [
            "Happy birthday to the one who makes life brighter.",
            "Another trip around the sun, another reason to celebrate you.",
            "Birthday mood: grateful, loved and full of cake.",
            "Happy birthday to my favourite human. Today is all yours.",
            "Cheers to new beginnings and old friends. Happy birthday!",
            "One wish for you today: health, happiness and peace, always."])],
        'hi': [('छोटी शुभकामनाएं', [
            'जन्मदिन मुबारक! यह साल आपके लिए अच्छी सेहत, खुलकर हंसी और पूरे होते सपने लेकर आए।',
            'जन्मदिन की ढेरों शुभकामनाएं। आपका हर दिन सुबह की चाय जितना सुकून भरा और मिठाई जितना मीठा हो।',
            'हैप्पी बर्थडे! दुआ है कि इस साल हर फ़िक्र छोटी और हर ख़ुशी बड़ी हो।',
            'आपको जन्मदिन की हार्दिक शुभकामनाएं। आप जहां भी रहें, अपनों का प्यार साथ रहे।',
            'जन्मदिन मुबारक हो! आज केक भी आपका, दिन भी आपका और सारी दुआएं भी आपकी।',
            'आपके जन्मदिन पर बस यही दुआ है कि ज़िंदगी में सुकून हो, सेहत हो और सच्चे लोग साथ हों।']),
            ('मां के लिए', [
            'मां, आपको सबका टिफ़िन, सबकी दवाई और सबके एग्ज़ाम याद रहते हैं। आज हम सब सिर्फ़ आपको याद कर रहे हैं। जन्मदिन मुबारक।',
            'जन्मदिन मुबारक हो मां। आपके हाथ के खाने की ख़ुशबू के बिना घर, घर नहीं लगता।',
            'मां, जब मुझे ख़ुद पर भरोसा नहीं था, तब भी आपने किया। जन्मदिन की ढेरों शुभकामनाएं।',
            'आज रसोई की छुट्टी, मां! आज आप आराम करेंगी और खाना हम बनाएंगे। जन्मदिन मुबारक।',
            'आप बरसों तक ऐसे ही स्वस्थ और ख़ुश रहें, मां। आपकी मुस्कान ही हमारे घर की रौनक है।']),
            ('पापा के लिए', [
            'पापा, साइकिल सिखाते वक़्त आपने सही पल पर हाथ छोड़ा था। वही भरोसा आज भी मेरे साथ है। जन्मदिन मुबारक।',
            'हर रात दो बार गैस और दरवाज़ा चेक करने वाले मेरे पापा को जन्मदिन की शुभकामनाएं। आपकी वजह से हम चैन से सोते हैं।',
            'पापा, आपने कभी अपनी ज़रूरतें नहीं गिनाईं, बस हमारी पूरी कीं। इस साल सब कुछ आपके नाम। हैप्पी बर्थडे।',
            "स्कूल तक स्कूटर की सवारी और हर मुश्किल पर 'मैं देख लूंगा' कहने के लिए शुक्रिया, पापा। जन्मदिन मुबारक हो।",
            'मेरे पहले हीरो और सबसे अच्छे सलाहकार को जन्मदिन की शुभकामनाएं। आपकी सेहत हमेशा अच्छी रहे, पापा।']),
            ('पत्नी के लिए', [
            'मेरी पत्नी, मेरी सबसे अच्छी दोस्त और दस सेकंड में मेरी चाबियां ढूंढ देने वाली इकलौती इंसान को जन्मदिन मुबारक।',
            'तुम्हारे साथ हर साल घर और भी अपना लगता है। जन्मदिन मुबारक, मेरी जान।',
            'इस साल तुम्हें अपने लिए वक़्त मिले, सपनों के लिए हिम्मत मिले और सुकून भरी इतवार की सुबहें मिलें। हैप्पी बर्थडे।',
            'तुमने चार दीवारों को घर बनाया और हर प्लान को एक सफ़र। जन्मदिन की ढेरों शुभकामनाएं, जान।']),
            ('पति के लिए', [
            'मेरे पति, मेरे हमसफ़र और पहाड़ों की सैर से लेकर सब्ज़ी मंडी तक हर जगह के साथी को जन्मदिन मुबारक।',
            'सुबह की चाय, तुम्हारे सब्र और मुझे हंसाने की तुम्हारी आदत के लिए शुक्रिया। जन्मदिन मुबारक, मेरी जान।',
            'भीड़ में हमेशा मेरा हाथ थामने वाले को जन्मदिन की शुभकामनाएं। यह साल तुम पर उतना ही मेहरबान हो जितने तुम मुझ पर हो।',
            'और ज़्यादा रोड ट्रिप, और ज़्यादा फ़ुर्सत वाले डिनर और साथ के ढेर सारे साल। हैप्पी बर्थडे, जान।']),
            ('बेटे के लिए', [
            'जन्मदिन मुबारक, बेटा। तुम्हें बड़ा होते देखना हमारी ज़िंदगी की सबसे बड़ी ख़ुशी है। हमेशा ऐसे ही रहना।',
            'मेरे बेटे को जन्मदिन की ढेरों शुभकामनाएं। तुम जितना सोचते हो, उससे कहीं ज़्यादा बहादुर हो। हमें तुम पर गर्व है।',
            'बेटा, तुम्हें हमेशा अच्छे दोस्त, जिज्ञासु मन और गिरकर फिर उठने की हिम्मत मिले। हैप्पी बर्थडे।',
            'दुनिया को तुम्हारी हंसी और तुम्हारे बड़े दिल की ज़रूरत है। जन्मदिन मुबारक, लाडले।']),
            ('बेटी के लिए', [
            'हमारी बेटी, हमारी धूप और हमारी सबसे बड़ी चीयरलीडर को जन्मदिन मुबारक। तुम्हारे हर सपने को पंख मिलें।',
            'बिटिया, तुम जहां जाती हो, रौनक ले आती हो। जन्मदिन मुबारक, और यह रौनक कभी कम मत होने देना।',
            'जन्मदिन मुबारक, मेरी गुड़िया। निडर रहना, दयालु रहना और याद रखना कि यह घर हमेशा तुम पर भरोसा करता है।',
            'बेटी, जितनी दूर उड़ना चाहो उड़ो, घर का दरवाज़ा तुम्हारे लिए हमेशा खुला मिलेगा। हैप्पी बर्थडे।']),
            ('भाई-बहन के लिए', [
            'जन्मदिन मुबारक, भाई। तू मेरा पहला दोस्त भी है, पहला दुश्मन भी और हमेशा का पार्टनर-इन-क्राइम भी।',
            'आज भी आख़िरी लड्डू चुराकर बच निकलने वाले मेरे भाई को जन्मदिन की ढेरों शुभकामनाएं।',
            'दीदी, आपने मेरी ग़लतियां छुपाईं, रास्ता दिखाया और मां से छुपकर खाना भी खिलाया। जन्मदिन मुबारक हो।',
            'हैप्पी बर्थडे, बहना! उधार के कपड़ों, छुपाए राज़ों और उन लड़ाइयों के लिए शुक्रिया जिन पर अब हम हंसते हैं।',
            'हम कितने भी दूर चले जाएं, बचपन हमारा एक ही रहेगा। मेरे जीवन भर के साथी को जन्मदिन मुबारक।']),
            ('सबसे अच्छे दोस्त के लिए', [
            'मेरे सबसे प्यारे दोस्त को जन्मदिन मुबारक, जो मेरी हर कहानी जानकर भी मेरे साथ है।',
            'कितनी चाय, कितनी गपशप और कितनी बेकार सेल्फ़ियों के बाद भी तू मेरा पसंदीदा इंसान है। जन्मदिन मुबारक, यार।',
            "रात 2 बजे के मेरे हर फ़ोन का जवाब देने और लगभग कभी 'मैंने कहा था ना' न कहने के लिए शुक्रिया। हैप्पी बर्थडे, दोस्त!",
            'जो दोस्त परिवार जैसा लगे, उसे जन्मदिन की ढेरों शुभकामनाएं। तेरा साल जीत, सफ़र और अच्छे खाने से भरा रहे।',
            'यह साल जो भी लाए, याद रखना, मैं हर हाल में तेरे साथ हूं। जन्मदिन मुबारक!']),
            ('बॉस और साथियों के लिए', [
            'आपके मार्गदर्शन और धैर्य के लिए धन्यवाद। जन्मदिन की हार्दिक शुभकामनाएं, आने वाला साल शानदार हो।',
            'आपको जन्मदिन की ढेरों शुभकामनाएं। यह साल आपके लिए अच्छी सेहत, सफलता और कुछ अच्छी छुट्टियां लेकर आए।',
            'सबकी बात सुनने वाले लीडर को जन्मदिन मुबारक। हमारी टीम को ऐसी जगह बनाने के लिए शुक्रिया जहां हर आइडिया की क़द्र होती है।',
            'मेरे पसंदीदा डेस्क पड़ोसी को हैप्पी बर्थडे! आपकी कॉफ़ी कड़क रहे और इनबॉक्स हल्का।',
            'पूरी टीम की ओर से जन्मदिन मुबारक! हमेशा एक एक्स्ट्रा चार्जर और एक मीठा बोल साथ रखने के लिए शुक्रिया।']),
            ('दादा-दादी, नाना-नानी के लिए', [
            'दादी, आपकी कहानियां और आपके पराठे मेरे बचपन की सबसे प्यारी यादें हैं। जन्मदिन मुबारक हो।',
            'नानाजी, शाम की सैर, पुराने गानों और आपके असीम धैर्य के लिए शुक्रिया। जन्मदिन की ढेरों शुभकामनाएं।',
            'हमारे परिवार की जड़ों को जन्मदिन मुबारक। आपका हर दिन पोते-पोतियों की चहल-पहल, हंसी और पसंदीदा मिठाई से भरा रहे।',
            'दादाजी, आप जो आशीर्वाद हमें देते हैं, वे सब आज आपको लौटें। अच्छी सेहत और लंबी उम्र की दुआ के साथ जन्मदिन मुबारक।']),
            ('बच्चों और पहले जन्मदिन के लिए', [
            'पहला जन्मदिन मुबारक, नन्हे मेहमान! एक साल की किलकारियां, जागती रातें और ढेर सारा प्यार।',
            'हमारे नन्हे सितारे को पहले जन्मदिन की शुभकामनाएं। ज़िंदगी में नर्म कंबल, खुलकर हंसी और प्यार करने वाले लोग हमेशा रहें।',
            'हैप्पी बर्थडे, चैंप! केक बड़ा हो, गुब्बारे कभी न फूटें और पूरा दिन मस्ती से भरा रहे।',
            'बर्थडे वाले बच्चे को ढेर सारा प्यार! सवाल पूछते रहो, मन से नाचते रहो और हमेशा ऐसे ही प्यारे रहो।',
            'नन्हे-मुन्ने, तुम जिज्ञासु बनो, दयालु बनो और हमेशा प्यार से घिरे रहो। जन्मदिन मुबारक।']),
            ('ख़ास जन्मदिन: 18, 30, 50 और 60', [
            '18वां जन्मदिन मुबारक! वोट डालने, बड़े फ़ैसले लेने और अपनी बचत ख़ुद संभालने की उम्र आ गई। हमें तुम पर गर्व है।',
            '30वें जन्मदिन की शुभकामनाएं! नया दशक साफ़ लक्ष्य, गहरी दोस्तियां और अपने तरीक़े से जीने की आज़ादी लेकर आए।',
            '50वां जन्मदिन मुबारक! आधी सदी का अनुभव, अपनापन और ढेरों क़िस्से। अगला अध्याय आपके अपने अंदाज़ में लिखा जाए।',
            '60वें जन्मदिन की हार्दिक शुभकामनाएं। आपने सबको बहुत कुछ दिया है, अब यह नया दौर सेहत, आराम और आपके शौक़ों के नाम हो।',
            'कुछ जन्मदिन बाक़ियों से बड़े होते हैं। आपके इस ख़ास जन्मदिन का जश्न भी आपके दिल जितना बड़ा हो।']),
            ('मज़ेदार, पर प्यारी शुभकामनाएं', [
            'सोचा था तुम्हारे लिए केक ख़ुद बनाऊं, पर तुमसे इतना प्यार है कि ऑर्डर कर दिया। हैप्पी बर्थडे!',
            'आज डाइट की छुट्टी और केक का दूसरा पीस ज़रूरी है। जन्मदिन मुबारक!',
            'जिसके डांस मूव्स हर शादी में मशहूर हैं, उसे जन्मदिन मुबारक। आज पार्टी में पीछे मत हटना!',
            'कविता लिखने की कोशिश की, पर तुकबंदी ने साथ नहीं दिया। तो सीधी बात: तुम लाजवाब हो। हैप्पी बर्थडे!']),
            ('देर से और दूर से शुभकामनाएं', [
            'देर से ही सही, दिल से जन्मदिन की शुभकामनाएं! तारीख़ छूट गई, पर दुआ नहीं छूटी।',
            'माफ़ करना, विश थोड़ी देर से पहुंची, पर प्यार उतना ही ताज़ा है। बिलेटेड हैप्पी बर्थडे!',
            'देर से शुभकामनाएं, एक वादे के साथ: अगली मुलाक़ात की ट्रीट मेरी तरफ़ से।',
            'हमारे बीच कितने ही किलोमीटर हों, आज मोमबत्तियां बुझाते वक़्त मैं तुम्हारे पास ही हूं। जन्मदिन मुबारक।',
            'शहर अलग हैं, पर केक एक जैसा। आज रात वीडियो कॉल पर साथ काटेंगे। हैप्पी बर्थडे!',
            'दूर रहकर भी तुम्हारी हर ख़ुशी की ख़बर रखते हैं। जन्मदिन मुबारक, जल्दी मिलेंगे।']),
            ('व्हाट्सऐप स्टेटस और कैप्शन', [
            'जन्मदिन मुबारक उसे, जिससे ज़िंदगी रोशन है।',
            'सूरज का एक और चक्कर, आपको सेलिब्रेट करने की एक और वजह।',
            'बर्थडे मूड: शुक्रगुज़ार, ख़ुश और केक से भरपूर।',
            'आज का दिन सिर्फ़ तुम्हारा है। जन्मदिन मुबारक!',
            'नई शुरुआतों और पुराने दोस्तों के नाम। हैप्पी बर्थडे!',
            'आज आपके लिए एक ही दुआ: सेहत, ख़ुशी और सुकून, हमेशा।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ জন্মদিন! নতুন বছরটা ভরে উঠুক সুস্বাস্থ্য, প্রাণখোলা হাসি আর সত্যি হওয়া স্বপ্নে।',
            'জন্মদিনের অনেক শুভেচ্ছা। প্রতিটা দিন হোক সকালের প্রথম চায়ের মতো আরামের আর নলেন গুড়ের মতো মিষ্টি।',
            'শুভ জন্মদিন! এই বছর চিন্তা থাকুক কম, আনন্দ থাকুক অনেক বেশি।',
            'জন্মদিনে আন্তরিক শুভেচ্ছা। যেখানেই থাকো, প্রিয়জনদের ভালোবাসা যেন সবসময় সঙ্গে থাকে।',
            'হ্যাপি বার্থডে! আজ কেকও তোমার, দিনটাও তোমার, আর সব আশীর্বাদও তোমার।',
            'জন্মদিনে একটাই কামনা: জীবনে শান্তি থাকুক, শরীর ভালো থাকুক, আর পাশে থাকুক সত্যিকারের মানুষেরা।']),
            ('মায়ের জন্য', [
            'মা, সবার টিফিন, সবার ওষুধ, সবার পরীক্ষার তারিখ তোমার মনে থাকে। আজ আমরা শুধু তোমাকে মনে রাখব। শুভ জন্মদিন।',
            'শুভ জন্মদিন মা। তোমার রান্নার গন্ধ ছাড়া বাড়িটা ঠিক বাড়ি মনে হয় না।',
            'যখন নিজের ওপর ভরসা ছিল না, তখনও তুমি ভরসা রেখেছিলে। জন্মদিনে অনেক ভালোবাসা, মা।',
            'আজ রান্নাঘরে তোমার ছুটি, মা! আজ তুমি বিশ্রাম নেবে আর আমরা রাঁধব। শুভ জন্মদিন।',
            'তুমি অনেক বছর এভাবেই সুস্থ আর হাসিখুশি থাকো, মা। তোমার হাসিতেই আমাদের সংসার আলো হয়ে থাকে।']),
            ('বাবার জন্য', [
            'বাবা, সাইকেল শেখানোর সময় ঠিক মুহূর্তে হাতটা ছেড়ে দিয়েছিলে। সেই ভরসা আজও সঙ্গে আছে। শুভ জন্মদিন।',
            'রোজ রাতে দুবার গ্যাস আর দরজা দেখে নেওয়া আমার বাবাকে জন্মদিনের অনেক শুভেচ্ছা। তোমার জন্যই আমরা নিশ্চিন্তে ঘুমোই।',
            'বাবা, নিজের দরকারের কথা কোনোদিন বলোনি, শুধু আমাদেরটা মিটিয়েছ। এ বছরটা পুরোটাই তোমার। শুভ জন্মদিন।',
            "স্কুটারে করে স্কুলে পৌঁছে দেওয়া আর সব বিপদে 'আমি দেখছি' বলার জন্য ধন্যবাদ, বাবা। শুভ জন্মদিন।",
            'আমার প্রথম হিরো আর সবচেয়ে ভরসার পরামর্শদাতাকে শুভ জন্মদিন। শরীরের যত্ন নিও, বাবা।']),
            ('স্ত্রীর জন্য', [
            'আমার স্ত্রী, আমার সবচেয়ে কাছের বন্ধু, আর দশ সেকেন্ডে আমার চাবি খুঁজে দেওয়া একমাত্র মানুষটাকে শুভ জন্মদিন।',
            'তোমার সঙ্গে প্রতিটা বছর বাড়িটা আরও আপন লাগে। শুভ জন্মদিন, ভালোবাসা।',
            'এ বছর নিজের জন্য সময় পাও, স্বপ্নের জন্য সাহস পাও, আর পাও অলস রবিবারের সকাল। শুভ জন্মদিন।',
            'চার দেওয়ালকে ঘর বানিয়েছ তুমি, প্রতিটা প্ল্যানকে বানিয়েছ অ্যাডভেঞ্চার। জন্মদিনে অনেক ভালোবাসা।']),
            ('স্বামীর জন্য', [
            'আমার স্বামী, আমার জীবনসঙ্গী, পাহাড়ে বেড়ানো থেকে বাজারের থলি পর্যন্ত সব কিছুর সঙ্গীকে শুভ জন্মদিন।',
            'সকালের চা, তোমার ধৈর্য আর আমাকে হাসানোর অভ্যেসের জন্য ধন্যবাদ। শুভ জন্মদিন, প্রিয়।',
            'ভিড়ের মধ্যে সবসময় আমার হাত ধরে রাখা মানুষটাকে শুভ জন্মদিন। তুমি আমার প্রতি যতটা যত্নশীল, এ বছরটা তোমার প্রতি ততটাই হোক।',
            'আরও লং ড্রাইভ, আরও আড্ডার রাত, আর পাশাপাশি আরও অনেক বছর। শুভ জন্মদিন।']),
            ('ছেলের জন্য', [
            'শুভ জন্মদিন, বাবু। তোকে বড় হতে দেখাই আমাদের জীবনের সবচেয়ে বড় আনন্দ। এমনই থাকিস।',
            'আমার ছেলেকে জন্মদিনের অনেক আদর। তুই যতটা ভাবিস, তার চেয়ে অনেক বেশি সাহসী। আমরা তোকে নিয়ে গর্বিত।',
            'ভালো বন্ধু, কৌতূহলী মন আর পড়ে গিয়ে আবার ওঠার সাহস, এই তিনটে যেন সারাজীবন থাকে। শুভ জন্মদিন, সোনা।',
            'পৃথিবীর তোর হাসি আর বড় মনটার খুব দরকার। শুভ জন্মদিন, আমার ছেলে।']),
            ('মেয়ের জন্য', [
            'আমাদের মেয়ে, আমাদের রোদ্দুর আর সবচেয়ে জোরে হাততালি দেওয়া মানুষটাকে শুভ জন্মদিন। তোর সব স্বপ্ন ডানা মেলুক।',
            'মা আমার, তুই যেখানে যাস আলো নিয়ে যাস। শুভ জন্মদিন, আর সেই আলো কাউকে নেভাতে দিস না।',
            'শুভ জন্মদিন, সোনা মেয়ে। নির্ভয়ে থাকিস, দয়ালু থাকিস, আর জানিস বাড়ির সবাই তোর ওপর ভরসা করে।',
            'যত দূর উড়তে চাস উড়িস, বাড়ির দরজা তোর জন্য সবসময় খোলা থাকবে। শুভ জন্মদিন, মেয়ে।']),
            ('দাদা-দিদি, ভাই-বোনের জন্য', [
            'শুভ জন্মদিন, দাদা। তুমি আমার প্রথম বন্ধু, প্রথম ঝগড়ার সঙ্গী, আর চিরকালের পার্টনার-ইন-ক্রাইম।',
            'আজও শেষ রসগোল্লাটা চুরি করে পার পেয়ে যাওয়া আমার ভাইকে শুভ জন্মদিন।',
            'দিদি, তুমি আমার ভুল ঢেকেছ, পথ দেখিয়েছ, মায়ের চোখ এড়িয়ে খাইয়েও দিয়েছ। শুভ জন্মদিন।',
            'হ্যাপি বার্থডে, বোনু! ধার করা জামা, লুকোনো গোপন কথা আর যে ঝগড়াগুলো নিয়ে এখন হাসি, সবকিছুর জন্য ধন্যবাদ।',
            'যত দূরেই যাই, ছোটবেলাটা তো আমাদের একটাই। আমার আজীবনের সঙ্গীকে শুভ জন্মদিন।']),
            ('প্রিয় বন্ধুর জন্য', [
            'আমার সবচেয়ে প্রিয় বন্ধুকে শুভ জন্মদিন, যে আমার সব গল্প জেনেও পাশে থাকে।',
            'কত কাপ চা, কত আড্ডা আর কত বাজে সেলফির পরেও তুই আমার প্রিয় মানুষ। শুভ জন্মদিন রে।',
            "রাত 2টোর ফোন ধরার আর প্রায় কোনোদিন 'বলেছিলাম তো' না বলার জন্য ধন্যবাদ। হ্যাপি বার্থডে, বন্ধু!",
            'যে বন্ধু পরিবারের মতো, তাকে জন্মদিনের অনেক শুভেচ্ছা। তোর বছরটা ভরে উঠুক জয়, বেড়ানো আর ভালো খাবারে।',
            'এ বছর যা-ই আসুক, মনে রাখিস, আমি সবসময় তোর পাশে আছি। শুভ জন্মদিন!']),
            ('বস ও সহকর্মীদের জন্য', [
            'আপনার পরামর্শ আর ধৈর্যের জন্য ধন্যবাদ। জন্মদিনের আন্তরিক শুভেচ্ছা, আগামী বছরটা দারুণ কাটুক।',
            'জন্মদিনে অনেক শুভেচ্ছা। নতুন বছর আপনার জন্য সুস্বাস্থ্য, সাফল্য আর কয়েকটা ভালো ছুটি নিয়ে আসুক।',
            'সবার কথা মন দিয়ে শোনেন যে লিডার, তাঁকে শুভ জন্মদিন। আমাদের টিমটাকে এমন জায়গা বানানোর জন্য ধন্যবাদ যেখানে সব আইডিয়ার দাম আছে।',
            'পাশের ডেস্কের সবচেয়ে প্রিয় মানুষটাকে হ্যাপি বার্থডে! কফি থাকুক কড়া, ইনবক্স থাকুক হালকা।',
            'পুরো টিমের তরফ থেকে শুভ জন্মদিন! সবসময় একটা বাড়তি চার্জার আর একটা মিষ্টি কথা সঙ্গে রাখার জন্য ধন্যবাদ।']),
            ('দাদু-ঠাকুমা, দাদু-দিদার জন্য', [
            'ঠাকুমা, তোমার গল্প আর তোমার হাতের লুচি আমার ছোটবেলার সবচেয়ে মিষ্টি স্মৃতি। শুভ জন্মদিন।',
            'দাদু, বিকেলের হাঁটা, পুরোনো গান আর তোমার অফুরন্ত ধৈর্যের জন্য ধন্যবাদ। জন্মদিনে অনেক প্রণাম।',
            'আমাদের পরিবারের শিকড়কে শুভ জন্মদিন। তোমার প্রতিটা দিন ভরে থাকুক নাতি-নাতনিদের হইচই আর প্রিয় মিষ্টিতে।',
            'দিদা, তুমি যত আশীর্বাদ আমাদের দাও, সব আজ তোমার কাছে ফিরে আসুক। সুস্থ থেকো, অনেকদিন আমাদের সঙ্গে থেকো।']),
            ('ছোটদের ও প্রথম জন্মদিনের জন্য', [
            'শুভ প্রথম জন্মদিন, ছোট্ট সোনা! এক বছরের খিলখিল হাসি, জেগে কাটানো রাত আর অনেক অনেক ভালোবাসা।',
            'আমাদের ছোট্ট তারাকে প্রথম জন্মদিনের শুভেচ্ছা। জীবনে থাকুক নরম কাঁথা, প্রাণখোলা হাসি আর ভালোবাসার মানুষ।',
            'হ্যাপি বার্থডে, চ্যাম্প! কেক হোক বিশাল, বেলুন কোনোদিন না ফাটুক, আর সারাদিন হোক মজায় ভরা।',
            'জন্মদিনের ছোট্ট মানুষটাকে অনেক আদর! প্রশ্ন করতে থাকো, মন খুলে নাচতে থাকো, আর এমনই মিষ্টি থাকো।',
            'ছোট্ট সোনা, কৌতূহলী হও, দয়ালু হও, আর সবসময় ভালোবাসায় ঘেরা থাকো। শুভ জন্মদিন।']),
            ('বিশেষ জন্মদিন: 18, 30, 50 আর 60', [
            'শুভ 18তম জন্মদিন! ভোট দেওয়া, বড় সিদ্ধান্ত আর নিজের সঞ্চয় নিজে সামলানোর বয়স এসে গেল। তোকে নিয়ে আমরা গর্বিত।',
            '30-এর জন্মদিনে অনেক শুভেচ্ছা! নতুন দশক আনুক পরিষ্কার লক্ষ্য, গভীর বন্ধুত্ব আর নিজের মতো বাঁচার স্বাধীনতা।',
            'শুভ 50তম জন্মদিন! অর্ধেক শতাব্দীর অভিজ্ঞতা, মমতা আর গল্প। পরের অধ্যায়টা লেখা হোক একদম আপনার মতো করে।',
            '60তম জন্মদিনে আন্তরিক শুভেচ্ছা। সবাইকে অনেক দিয়েছেন, এবার নতুন এই পর্বটা হোক সুস্বাস্থ্য, বিশ্রাম আর শখের।',
            'কিছু জন্মদিন অন্যগুলোর চেয়ে বড়। আপনার এই বিশেষ জন্মদিনের উৎসবও হোক আপনার মনের মতো বড়।']),
            ('মজার, কিন্তু মিষ্টি শুভেচ্ছা', [
            'ভেবেছিলাম নিজের হাতে কেক বানাব, কিন্তু তোকে এত ভালোবাসি যে অর্ডার করে দিলাম। শুভ জন্মদিন!',
            'আজ ডায়েটের ছুটি, আর দ্বিতীয় পিস কেক বাধ্যতামূলক। হ্যাপি বার্থডে!',
            'যার নাচের স্টেপ পাড়ার সব বিয়েবাড়িতে বিখ্যাত, তাকে শুভ জন্মদিন। আজ পার্টিতে একদম পিছিয়ে থাকবি না!',
            'কবিতা লিখতে বসেছিলাম, ছন্দ মিলল না। তাই সোজা কথা: তুই দারুণ। শুভ জন্মদিন!']),
            ('দেরিতে ও দূর থেকে শুভেচ্ছা', [
            'দেরিতে হলেও মন থেকে, শুভ জন্মদিন! তারিখটা ফসকে গেছে, শুভেচ্ছাটা নয়।',
            'দুঃখিত, শুভেচ্ছাটা একটু দেরিতে পৌঁছল, কিন্তু ভালোবাসা একদম টাটকা। বিলেটেড হ্যাপি বার্থডে!',
            'দেরির শুভেচ্ছা, সঙ্গে একটা প্রতিশ্রুতি: পরের দেখায় ট্রিট আমার।',
            'আমাদের মাঝে যত কিলোমিটারই থাকুক, আজ মোমবাতি নেভানোর সময় আমি তোর পাশেই আছি। শুভ জন্মদিন।',
            'শহর আলাদা, কেক একই। আজ রাতে ভিডিও কলে একসঙ্গে কাটব। হ্যাপি বার্থডে!',
            'দূরে থেকেও তোর সব ভালো খবর রাখি। শুভ জন্মদিন, খুব তাড়াতাড়ি দেখা হবে।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস ও ক্যাপশন', [
            'শুভ জন্মদিন তাকে, যার জন্য জীবনটা আরও উজ্জ্বল।',
            'সূর্যের চারপাশে আরও একটা পাক, তোমাকে উদযাপন করার আরও একটা কারণ।',
            'বার্থডে মুড: কৃতজ্ঞ, ভালোবাসায় ভরা, আর কেকে পেট ভর্তি।',
            'আজকের দিনটা শুধু তোমার। শুভ জন্মদিন!',
            'নতুন শুরু আর পুরোনো বন্ধুদের জন্য। হ্যাপি বার্থডে!',
            'আজ তোমার জন্য একটাই প্রার্থনা: সুস্থতা, আনন্দ আর শান্তি, চিরকাল।'])],
    },
    money={
        'en': f'''<h2>A birthday gift that keeps growing</h2>
                    <p>Toys get outgrown, but a small monthly investment started on a birthday grows up with the child. {inr(KID_SIP)} a month in a SIP, kept going for {KID_YRS} years, grows to about <b>{inr(KID18)}</b> at an assumed {KID_R}% a year (an assumption for illustration; returns are not guaranteed). A few birthday gifts that last:</p>
                    <ul>
                        <li>Start a small SIP or a recurring deposit for a child on their birthday and add to it every year. Compare the two in the <a href="/systematic-investment-plan-sip-return-calculator">SIP calculator</a> and the <a href="/rd-calculator">RD calculator</a>.</li>
                        <li>For a daughter under 10, a Sukanya Samriddhi account is a safe long-term gift. See what it can build in the <a href="/sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi calculator</a>.</li>
                        <li>Your own birthday is a good day to check your retirement savings. {inr(RET_SIP)} a month from age 30 to 60 grows to about <b>{inr(RET30)}</b>; starting at 40 gives about <b>{inr(RET40)}</b> (both at an assumed {RET_R}% a year). Try your numbers in the <a href="/retirement-calculator">retirement calculator</a>.</li>
                    </ul>''',
        'hi': f'''<h2>ऐसा तोहफ़ा जो हर साल बढ़े</h2>
                    <p>खिलौने छोटे पड़ जाते हैं, पर जन्मदिन पर शुरू की गई छोटी मासिक बचत बच्चे के साथ बड़ी होती है। हर महीने {inr(KID_SIP)} की SIP {KID_YRS} साल तक चलती रहे, तो अनुमानित {KID_R}% सालाना पर लगभग <b>{inr(KID18)}</b> बन जाती है (यह सिर्फ़ समझाने के लिए अनुमान है, रिटर्न की गारंटी नहीं है)। कुछ तोहफ़े जो लंबे चलते हैं:</p>
                    <ul>
                        <li>बच्चे के जन्मदिन पर छोटी SIP या रेकरिंग डिपॉज़िट शुरू करें और हर साल उसमें थोड़ा जोड़ें। दोनों की तुलना <a href="/hi/systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> और <a href="/hi/rd-calculator">RD कैलकुलेटर</a> में करें।</li>
                        <li>10 साल से छोटी बेटी के लिए सुकन्या समृद्धि खाता एक सुरक्षित, लंबा तोहफ़ा है। <a href="/hi/sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि कैलकुलेटर</a> में देखें यह कितना बना सकता है।</li>
                        <li>अपना जन्मदिन रिटायरमेंट की बचत जांचने का अच्छा दिन है। 30 से 60 की उम्र तक हर महीने {inr(RET_SIP)} लगभग <b>{inr(RET30)}</b> बनाते हैं, जबकि 40 से शुरू करने पर लगभग <b>{inr(RET40)}</b> (दोनों अनुमानित {RET_R}% सालाना पर)। अपने आंकड़े <a href="/hi/retirement-calculator">रिटायरमेंट कैलकुलेटर</a> में डालें।</li>
                    </ul>''',
        'bn': f'''<h2>এমন উপহার, যা প্রতি বছর বাড়ে</h2>
                    <p>খেলনা একদিন ছোট হয়ে যায়, কিন্তু জন্মদিনে শুরু করা ছোট্ট মাসিক সঞ্চয় শিশুর সঙ্গেই বড় হয়। মাসে {inr(KID_SIP)}-এর SIP {KID_YRS} বছর চালিয়ে গেলে, আনুমানিক বছরে {KID_R}% হারে প্রায় <b>{inr(KID18)}</b> হয় (এটা শুধু বোঝানোর জন্য অনুমান, রিটার্নের নিশ্চয়তা নেই)। কয়েকটা উপহার যা অনেকদিন থাকে:</p>
                    <ul>
                        <li>শিশুর জন্মদিনে ছোট একটা SIP বা রেকারিং ডিপোজিট শুরু করুন, প্রতি বছর একটু করে বাড়ান। দুটোর তুলনা করুন <a href="/bn/systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটর</a> আর <a href="/bn/rd-calculator">RD ক্যালকুলেটরে</a>।</li>
                        <li>10 বছরের কম বয়সী মেয়ের জন্য সুকন্যা সমৃদ্ধি অ্যাকাউন্ট একটা নিরাপদ, দীর্ঘমেয়াদি উপহার। <a href="/bn/sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি ক্যালকুলেটরে</a> দেখুন এটা কত গড়তে পারে।</li>
                        <li>নিজের জন্মদিনটা অবসরের সঞ্চয় একবার দেখে নেওয়ার ভালো দিন। 30 থেকে 60 বছর বয়স পর্যন্ত মাসে {inr(RET_SIP)} রাখলে প্রায় <b>{inr(RET30)}</b> হয়; 40-এ শুরু করলে প্রায় <b>{inr(RET40)}</b> (দুটোই আনুমানিক বছরে {RET_R}% হারে)। নিজের হিসেব বসান <a href="/bn/retirement-calculator">রিটায়ারমেন্ট ক্যালকুলেটরে</a>।</li>
                    </ul>''',
    },
    faqs={
        'en': [('How do I write a heartfelt birthday message?', 'Start with their name, then mention one real detail: a habit you love, a memory you share or something they did for you this year. Add one wish for the year ahead and keep it short. A specific line such as "thank you for the 2 a.m. calls" feels more personal than a long list of praise.'),
               ('What should I write in a birthday card for my parents?', 'Thank them for something specific, such as the school tiffins, the scooter rides or the advice that helped you, and wish them good health. Parents usually value a simple "I see what you do for us" more than a fancy line. The mom, dad and grandparents sections above are a good place to start.'),
               ('What is a polite birthday wish for a boss or colleague?', 'Keep it warm but professional: wish them a good year, good health and success, and thank them for one thing, such as their guidance or help. Avoid jokes about age or private matters. Team wishes signed by everyone work well in office groups.'),
               ('Is it okay to send a belated birthday wish?', 'Yes. A late wish is always better than none. Say sorry briefly, skip long excuses and make the wish itself warm. Offering a treat or a call the next time you meet is a kind way to make up for it.'),
               ('Can I make a birthday card with a name and photo?', CARD_EN),
               ('What is a good birthday gift for a child that lasts?', 'Many families start a small SIP or recurring deposit on a child\'s birthday, or open a Sukanya Samriddhi account for a daughter under 10, and add to it every year. The money tip above shows an example worked out at an assumed rate; actual returns will differ.')],
        'hi': [('दिल को छू जाने वाला जन्मदिन संदेश कैसे लिखें?', 'नाम से शुरू करें और एक सच्ची बात लिखें: उनकी कोई आदत जो आपको पसंद है, कोई साझा याद या इस साल उन्होंने आपके लिए जो किया। फिर आने वाले साल की एक दुआ जोड़ें और संदेश छोटा रखें। "रात 2 बजे के फ़ोन के लिए शुक्रिया" जैसी ख़ास बात लंबी तारीफ़ से ज़्यादा अपनी लगती है।'),
               ('मम्मी-पापा के जन्मदिन कार्ड में क्या लिखें?', 'किसी ख़ास बात के लिए शुक्रिया कहें, जैसे स्कूल का टिफ़िन, स्कूटर की सवारी या कोई सलाह जो काम आई, और अच्छी सेहत की दुआ दें। माता-पिता को भारी-भरकम शब्दों से ज़्यादा "मुझे पता है आप हमारे लिए क्या करते हैं" जैसी सीधी बात अच्छी लगती है। ऊपर मां, पापा और दादा-दादी वाले हिस्से से शुरुआत करें।'),
               ('बॉस या साथी को जन्मदिन की शुभकामना कैसे दें?', 'गर्मजोशी रखें, पर अंदाज़ प्रोफ़ेशनल हो: अच्छे साल, अच्छी सेहत और सफलता की कामना करें और किसी एक बात के लिए धन्यवाद दें, जैसे मार्गदर्शन या मदद। उम्र या निजी बातों पर मज़ाक़ न करें। ऑफ़िस ग्रुप में पूरी टीम की ओर से शुभकामना अच्छी रहती है।'),
               ('क्या देर से जन्मदिन की शुभकामना भेजना ठीक है?', 'हां, देर से दी गई शुभकामना भी न देने से बेहतर है। छोटा-सा सॉरी कहें, लंबे बहाने न बनाएं और शुभकामना को दिल से लिखें। अगली मुलाक़ात पर ट्रीट या एक फ़ोन कॉल का वादा अच्छा तरीक़ा है।'),
               ('क्या नाम और फ़ोटो वाला जन्मदिन कार्ड बना सकते हैं?', CARD_HI),
               ('बच्चे के लिए जन्मदिन का कौन-सा तोहफ़ा लंबे समय तक काम आता है?', 'कई परिवार बच्चे के जन्मदिन पर छोटी SIP या रेकरिंग डिपॉज़िट शुरू करते हैं, या 10 साल से छोटी बेटी के लिए सुकन्या समृद्धि खाता खोलते हैं, और हर साल उसमें जोड़ते हैं। ऊपर दिया उदाहरण एक अनुमानित दर पर है, असली रिटर्न अलग होगा।')],
        'bn': [('মন ছুঁয়ে যাওয়া জন্মদিনের বার্তা কীভাবে লিখব?', 'নাম দিয়ে শুরু করুন, তারপর একটা সত্যিকারের কথা লিখুন: তাঁর কোনো প্রিয় অভ্যেস, একসঙ্গে কাটানো কোনো স্মৃতি, বা এ বছর তিনি আপনার জন্য যা করেছেন। তারপর আগামী বছরের জন্য একটা শুভকামনা জুড়ুন, বার্তাটা ছোট রাখুন। "রাত 2টোর ফোনের জন্য ধন্যবাদ" ধরনের নির্দিষ্ট কথা লম্বা প্রশংসার চেয়ে অনেক বেশি আপন লাগে।'),
               ('মা-বাবার জন্মদিনের কার্ডে কী লিখব?', 'কোনো নির্দিষ্ট কিছুর জন্য ধন্যবাদ দিন, যেমন স্কুলের টিফিন, স্কুটারে চড়া বা কোনো পরামর্শ যা কাজে লেগেছে, আর সুস্বাস্থ্য কামনা করুন। মা-বাবার কাছে ভারী শব্দের চেয়ে "তোমরা আমাদের জন্য যা করো, আমি জানি" এমন সহজ কথাই বেশি দামি। ওপরের মা, বাবা আর দাদু-ঠাকুমার অংশ থেকে শুরু করতে পারেন।'),
               ('বস বা সহকর্মীকে জন্মদিনের শুভেচ্ছা কীভাবে জানাব?', 'আন্তরিক কিন্তু পেশাদার রাখুন: ভালো বছর, সুস্বাস্থ্য আর সাফল্য কামনা করুন, আর একটা কিছুর জন্য ধন্যবাদ দিন, যেমন পরামর্শ বা সাহায্য। বয়স বা ব্যক্তিগত বিষয় নিয়ে রসিকতা এড়িয়ে চলুন। অফিস গ্রুপে পুরো টিমের তরফে শুভেচ্ছা ভালো মানায়।'),
               ('দেরিতে জন্মদিনের শুভেচ্ছা পাঠানো কি ঠিক?', 'হ্যাঁ, দেরির শুভেচ্ছাও না পাঠানোর চেয়ে ভালো। ছোট্ট করে দুঃখপ্রকাশ করুন, লম্বা অজুহাত দেবেন না, আর শুভেচ্ছাটা মন থেকে লিখুন। পরের দেখায় ট্রিট বা একটা ফোনের প্রতিশ্রুতি দেওয়া ভালো উপায়।'),
               ('নাম আর ছবি দিয়ে জন্মদিনের কার্ড বানানো যায়?', CARD_BN),
               ('শিশুর জন্য কোন জন্মদিনের উপহার অনেকদিন কাজে লাগে?', 'অনেক পরিবার শিশুর জন্মদিনে ছোট SIP বা রেকারিং ডিপোজিট শুরু করে, অথবা 10 বছরের কম বয়সী মেয়ের জন্য সুকন্যা সমৃদ্ধি অ্যাকাউন্ট খোলে, আর প্রতি বছর তাতে যোগ করে। ওপরের উদাহরণটা একটা আনুমানিক হারে হিসেব করা; আসল রিটার্ন আলাদা হবে।')],
    })

E['anniversary'] = dict(
    slug='anniversary-wishes', motif='heart', evergreen=True,
    palettes=[['#7f1d1d', '#be123c', '#ffffff', '#fecdd3'], ['#4c1d95', '#7e22ce', '#ffffff', '#fde68a'], ['#134e4a', '#0f766e', '#ffffff', '#fef3c7']],
    name=('anniversary', 'सालगिरह', 'বিবাহবার্ষিকী'),
    card=('Happy Anniversary', 'सालगिरह मुबारक', 'শুভ বিবাহবার্ষিকী'),
    h1=('Anniversary Wishes', 'शादी की सालगिरह की शुभकामनाएं', 'বিবাহবার্ষিকীর শুভেচ্ছা'),
    date=('For any day of the year: partners, parents, friends and colleagues',
          'साल के किसी भी दिन के लिए: जीवनसाथी, माता-पिता, दोस्त और साथी',
          'বছরের যে কোনো দিনের জন্য: জীবনসঙ্গী, মা-বাবা, বন্ধু আর সহকর্মী'),
    sections={
        'en': [('Short anniversary wishes', [
            "Happy anniversary! May your love keep growing in the small, everyday ways that matter most.",
            "Wishing you both another year of shared jokes, warm meals and holding hands without thinking about it.",
            "Happy anniversary to a couple who make love look like teamwork. Here's to many more years.",
            "May your home always be full of laughter, patience and the smell of something good on the stove. Happy anniversary!",
            "Cheers to another year of choosing each other. Happy anniversary!",
            "Happy anniversary! May the years ahead be even kinder than the ones behind you."]),
            ('Anniversary wishes for wife', [
            "Happy anniversary, my love. Every year with you, home feels a little warmer and life a little lighter.",
            "To my wife: thank you for every shared cup of tea, every argument we laughed off and every dream we built together.",
            "Happy anniversary to the person who makes ordinary Tuesdays feel like holidays. I'd choose you again, every time.",
            "Another year of you stealing the blanket and me not minding at all. Happy anniversary, jaan.",
            "You are my calm in a crowded world. Happy anniversary to my wife and my best friend."]),
            ('Anniversary wishes for husband', [
            "Happy anniversary to my husband, my safe place and my favourite travel partner.",
            "Thank you for the patience, the morning chai and for always making me laugh at the right moment. Happy anniversary, love.",
            "Every year with you teaches me that love lives in the small things. Happy anniversary, jaan.",
            "To the one who still saves me the last bite and still listens to my long stories: happy anniversary.",
            "Here's to us: two different people, one shared home and a lot of love. Happy anniversary, my husband."]),
            ('First anniversary wishes', [
            "Happy first anniversary! One year of learning each other's habits, and loving each other anyway.",
            "Your first year of marriage is done. May the next fifty be just as full of laughter. Happy 1st anniversary!",
            "Happy 1st anniversary to the newlyweds who still blush at their wedding photos. Stay this sweet.",
            "One year down, a lifetime of adventures to go. Happy first anniversary to you both!"]),
            ('Anniversary wishes for parents', [
            "Happy anniversary, Maa and Papa. You showed us what love looks like on ordinary days, and that is the best gift.",
            "To my parents: thank you for building a home where we always felt safe. Happy anniversary to my favourite couple.",
            "Happy anniversary, Mummy-Papa. Your teamwork has carried our family through every storm. Love you both.",
            "Your love story is the one we grew up inside. Happy anniversary to the best parents in the world.",
            "Wishing my parents good health, many more years together and one quiet dinner without us kids. Happy anniversary!"]),
            ('Anniversary wishes for in-laws', [
            "Happy anniversary to my in-laws. Thank you for welcoming me into your family with so much warmth.",
            "Wishing you both a very happy anniversary. Your bond shows us what patience and respect can build.",
            "Happy anniversary, Mummyji and Papaji. May your home always be as warm as the welcome you gave me.",
            "To my second set of parents: happy anniversary. May your years together keep growing sweeter."]),
            ('For friends and couples', [
            "Happy anniversary to my favourite couple! You two make every get-together more fun.",
            "To the friends who still finish each other's sentences: happy anniversary. Never stop.",
            "Happy anniversary! Thanks for proving that love and friendship can live under one roof.",
            "Wishing my dearest friends a year of good trips, good food and even better company. Happy anniversary!",
            "From the college canteen to a lifetime together: happy anniversary. We love watching your story grow."]),
            ('For brother, sister and their partners', [
            "Happy anniversary, Bhaiya and Bhabhi! May your home always be full of laughter and good food.",
            "Happy anniversary, Didi and Jiju. Thank you for always keeping your door and your hearts open for us.",
            "To my little sister and her husband: you make a wonderful team. Happy anniversary!",
            "Happy anniversary to the couple who host the best family dinners. May you never run out of reasons to celebrate."]),
            ('25th (silver) anniversary wishes', [
            "Happy 25th anniversary! Twenty-five years of love, laughter and getting through it together is worth more than silver.",
            "A silver jubilee of togetherness! Wishing you both health, joy and many more years side by side.",
            "Twenty-five years, countless memories and one beautiful family. Happy silver anniversary!",
            "Happy 25th wedding anniversary. Your love has quietly held up so many of us. Thank you, and congratulations."]),
            ('50th (golden) anniversary wishes', [
            "Happy 50th anniversary! Half a century of love is a treasure for the whole family.",
            "Fifty years of shared mornings, shared worries and shared joys. Happy golden anniversary to you both.",
            "Happy golden anniversary. Your love story has become the foundation of our family, and we are grateful every day.",
            "Fifty years together, and you still laugh at each other's jokes. Happy 50th anniversary, with all our love."]),
            ('Funny but kind anniversary wishes', [
            "Happy anniversary to a couple who still argue about the AC temperature and still make up before dinner.",
            "Another year of agreeing on everything except what to watch. Happy anniversary!",
            "Happy anniversary! May your Wi-Fi be strong, your snacks be shared and your remote never go missing.",
            "Marriage means sharing everything, even the last gulab jamun. Respect. Happy anniversary!"]),
            ('Belated anniversary wishes', [
            "Happy belated anniversary! The date slipped past me, but my good wishes for you both never do.",
            "Sorry this is late. Please be as patient with me as you are with each other. Happy belated anniversary!",
            "A late wish, but a full-hearted one: happy anniversary to two wonderful people.",
            "Belated anniversary wishes, and a promise to bring sweets when we meet next."]),
            ('Work anniversary wishes for colleagues and employees', [
            "Happy work anniversary! Thank you for the ideas, the energy and the help you give without being asked.",
            "Congratulations on another year with the team. Your steady work makes everyone's job easier.",
            "Happy work anniversary! Here's to more wins, more learning and fewer meetings that could have been emails.",
            "Thank you for another year of hard work and good humour. We are lucky to have you. Happy work anniversary.",
            "Happy 5-year work anniversary! You've grown so much, and so has the team because of you.",
            "Wishing you a happy work anniversary and a year ahead full of growth and well-deserved recognition."]),
            ('Anniversary WhatsApp status and captions', [
            "Still choosing you, every single day. Happy anniversary.",
            "Another year, same love, more memories.",
            "Two hearts, one home, endless cups of chai. Happy anniversary.",
            "Here's to us, and to all the years ahead.",
            "Grateful for every year with you. Happy anniversary, my love.",
            "Love that grows quietly is the kind that lasts."])],
        'hi': [('छोटी शुभकामनाएं', [
            'सालगिरह मुबारक! आपका प्यार रोज़ की छोटी-छोटी बातों में यूं ही बढ़ता रहे।',
            'आप दोनों को शादी की सालगिरह की शुभकामनाएं। साथ की हंसी, साथ का खाना और बिना सोचे हाथ थामना, सब यूं ही बना रहे।',
            'प्यार को टीमवर्क जैसा दिखाने वाली जोड़ी को सालगिरह मुबारक। ऐसे ही ढेरों साल साथ रहें।',
            'आपका घर हमेशा हंसी, सब्र और रसोई की अच्छी ख़ुशबू से भरा रहे। सालगिरह की शुभकामनाएं!',
            'एक-दूसरे को हर रोज़ चुनने का एक और साल। हैप्पी एनिवर्सरी!',
            'आने वाले साल बीते सालों से भी ज़्यादा प्यारे हों। शादी की सालगिरह मुबारक!']),
            ('पत्नी के लिए', [
            'सालगिरह मुबारक, मेरी जान। तुम्हारे साथ हर साल घर थोड़ा और अपना और ज़िंदगी थोड़ी और हल्की लगती है।',
            'साथ पी हर चाय, हंसी में ख़त्म हुई हर बहस और साथ देखे हर सपने के लिए शुक्रिया। हैप्पी एनिवर्सरी, मेरी हमसफ़र।',
            'तुम्हारे साथ मामूली मंगलवार भी छुट्टी जैसा लगता है। हर बार चुनना पड़े, तो भी जवाब तुम ही हो।',
            'एक और साल तुम्हारे कंबल खींच लेने का, और मुझे ज़रा भी बुरा न लगने का। सालगिरह मुबारक।',
            'भीड़ भरी दुनिया में तुम मेरा सुकून हो। मेरी पत्नी और सबसे अच्छी दोस्त को सालगिरह मुबारक।']),
            ('पति के लिए', [
            'मेरे पति, मेरी सबसे सुरक्षित जगह और मेरे पसंदीदा सफ़र के साथी को सालगिरह मुबारक।',
            'तुम्हारे सब्र, सुबह की चाय और सही वक़्त पर मुझे हंसा देने के लिए शुक्रिया। हैप्पी एनिवर्सरी।',
            'तुम्हारे साथ हर साल ने सिखाया है कि प्यार छोटी-छोटी बातों में बसता है। सालगिरह मुबारक, जान।',
            'आख़िरी निवाला मेरे लिए बचाने वाले और मेरी लंबी कहानियां आज भी ध्यान से सुनने वाले को सालगिरह मुबारक।',
            'दो अलग लोग, एक घर और ढेर सारा प्यार, यही है हमारी कहानी। सालगिरह मुबारक, मेरे हमसफ़र।']),
            ('पहली सालगिरह', [
            'पहली सालगिरह मुबारक! एक साल एक-दूसरे की आदतें समझने में बीता, और फिर भी प्यार बढ़ता ही गया।',
            'शादी का पहला साल पूरा हुआ। अगले पचास साल भी ऐसी ही हंसी से भरे रहें। पहली सालगिरह की शुभकामनाएं!',
            'जो आज भी शादी की तस्वीरें देखकर शरमा जाते हैं, उस नई जोड़ी को पहली सालगिरह मुबारक।',
            'एक साल पूरा, अब उम्र भर का सफ़र बाक़ी। आप दोनों को पहली सालगिरह की ढेरों शुभकामनाएं।']),
            ('मम्मी-पापा के लिए', [
            'मम्मी-पापा, सालगिरह मुबारक। आपने हमें दिखाया कि प्यार रोज़ के आम दिनों में कैसा दिखता है।',
            'ऐसा घर बनाने के लिए शुक्रिया जहां हम हमेशा महफ़ूज़ रहे। मेरी पसंदीदा जोड़ी को शादी की सालगिरह मुबारक।',
            'आपकी जोड़ी ने हर तूफ़ान में हमारे परिवार को थामे रखा। मम्मी-पापा, आप दोनों को ढेर सारा प्यार।',
            'आपकी प्रेम कहानी के अंदर ही हम बड़े हुए हैं। दुनिया के सबसे अच्छे माता-पिता को सालगिरह मुबारक।',
            'आपकी सेहत अच्छी रहे, साथ के और ढेरों साल मिलें और आज का डिनर हम बच्चों की दख़ल के बिना हो। हैप्पी एनिवर्सरी!']),
            ('सास-ससुर के लिए', [
            'मम्मीजी, पापाजी, शादी की सालगिरह मुबारक हो। मुझे इतने प्यार से अपने परिवार में अपनाने के लिए धन्यवाद।',
            'आप दोनों को सालगिरह की हार्दिक शुभकामनाएं। आपका रिश्ता सिखाता है कि सब्र और सम्मान से क्या कुछ बनता है।',
            'आपका घर हमेशा उतनी ही गर्मजोशी से भरा रहे, जितनी गर्मजोशी से आपने मेरा स्वागत किया था। सालगिरह मुबारक।',
            'मेरे दूसरे माता-पिता को शादी की सालगिरह की ढेरों शुभकामनाएं। आपका साथ हर साल और मीठा होता जाए।']),
            ('दोस्तों और जोड़ियों के लिए', [
            'मेरी पसंदीदा जोड़ी को सालगिरह मुबारक! तुम दोनों के आने से हर महफ़िल जम जाती है।',
            'जो आज भी एक-दूसरे की बात पूरी कर देते हैं, उन दोस्तों को हैप्पी एनिवर्सरी। ऐसे ही रहना।',
            'प्यार और दोस्ती एक ही छत के नीचे रह सकते हैं, यह साबित करने के लिए शुक्रिया। सालगिरह मुबारक!',
            'मेरे प्यारे दोस्तों को अच्छे सफ़र, अच्छे खाने और इससे भी अच्छे साथ से भरे साल की शुभकामनाएं।',
            'कॉलेज की कैंटीन से उम्र भर के साथ तक, तुम दोनों की कहानी देखना हमारी ख़ुशक़िस्मती है। हैप्पी एनिवर्सरी!']),
            ('भैया-भाभी, दीदी-जीजू के लिए', [
            'भैया-भाभी, सालगिरह मुबारक! आपका घर हमेशा हंसी और अच्छे खाने से भरा रहे।',
            'दीदी-जीजू, शादी की सालगिरह की शुभकामनाएं। हमारे लिए अपना दरवाज़ा और दिल हमेशा खुला रखने के लिए शुक्रिया।',
            'मेरी छोटी बहन और बहनोई को सालगिरह मुबारक। तुम दोनों कमाल की टीम हो।',
            'परिवार के सबसे अच्छे डिनर होस्ट करने वाली जोड़ी को सालगिरह मुबारक। जश्न की वजहें कभी कम न हों।']),
            ('25वीं सालगिरह (सिल्वर जुबली)', [
            'शादी की 25वीं सालगिरह मुबारक! 25 साल का प्यार, हंसी और हर मुश्किल में साथ, यह चांदी से कहीं ज़्यादा क़ीमती है।',
            'साथ की सिल्वर जुबली मुबारक! आप दोनों को अच्छी सेहत, ख़ुशियां और साथ के और ढेरों साल मिलें।',
            '25 साल, अनगिनत यादें और एक प्यारा परिवार। शादी की रजत जयंती की हार्दिक शुभकामनाएं।',
            'आपके प्यार ने चुपचाप हम सबको संभाला है। 25वीं सालगिरह पर ढेर सारी बधाई और शुक्रिया।']),
            ('50वीं सालगिरह (गोल्डन जुबली)', [
            'शादी की 50वीं सालगिरह मुबारक! आधी सदी का प्यार पूरे परिवार की दौलत है।',
            '50 साल की साझा सुबहें, साझा फ़िक्रें और साझा ख़ुशियां। आप दोनों को स्वर्ण जयंती की शुभकामनाएं।',
            'आपकी प्रेम कहानी हमारे परिवार की नींव बन गई है। गोल्डन एनिवर्सरी पर हम हर दिन के लिए आपके शुक्रगुज़ार हैं।',
            '50 साल साथ, और आज भी एक-दूसरे के चुटकुलों पर हंसते हैं। 50वीं सालगिरह पर ढेर सारा प्यार।']),
            ('मज़ेदार, पर प्यारी शुभकामनाएं', [
            'जो आज भी AC के तापमान पर बहस करते हैं और डिनर से पहले सुलह कर लेते हैं, उस जोड़ी को सालगिरह मुबारक।',
            'एक और साल हर बात पर सहमति का, सिवाय इसके कि टीवी पर क्या देखना है। हैप्पी एनिवर्सरी!',
            'आपका वाई-फ़ाई तेज़ रहे, स्नैक्स बंटते रहें और रिमोट कभी न खोए। सालगिरह मुबारक!',
            'शादी मतलब सब कुछ बांटना, आख़िरी गुलाब जामुन भी। सलाम है आप दोनों को। हैप्पी एनिवर्सरी!']),
            ('देर से शुभकामनाएं', [
            'देर से ही सही, सालगिरह की दिल से शुभकामनाएं! तारीख़ छूट गई, दुआएं नहीं।',
            'माफ़ कीजिए, शुभकामना देर से पहुंची। जितना सब्र आप एक-दूसरे के साथ रखते हैं, थोड़ा मेरे लिए भी रखिए। बिलेटेड हैप्पी एनिवर्सरी!',
            'देर से, पर पूरे दिल से: दो प्यारे लोगों को सालगिरह मुबारक।',
            'सालगिरह की देर से शुभकामनाएं, और वादा कि अगली मुलाक़ात में मिठाई मेरी तरफ़ से।']),
            ('वर्क एनिवर्सरी: साथियों और टीम के लिए', [
            'वर्क एनिवर्सरी मुबारक! आपके आइडियाज़, आपकी ऊर्जा और बिना कहे मदद करने के लिए शुक्रिया।',
            'टीम के साथ एक और साल पूरा करने पर बधाई। आपके लगातार अच्छे काम से सबका काम आसान हो जाता है।',
            'हैप्पी वर्क एनिवर्सरी! और ज़्यादा जीत, और ज़्यादा सीख, और कम ऐसी मीटिंग्स जो ईमेल से हो सकती थीं।',
            'मेहनत और अच्छे मिज़ाज के एक और साल के लिए धन्यवाद। आप हमारी टीम की ताक़त हैं। वर्क एनिवर्सरी मुबारक।',
            '5 साल की वर्क एनिवर्सरी मुबारक! आप बहुत आगे बढ़े हैं, और आपकी वजह से पूरी टीम भी।',
            'वर्क एनिवर्सरी की शुभकामनाएं। आने वाला साल नई सीख, तरक़्क़ी और आपकी मेहनत की सही पहचान लेकर आए।']),
            ('व्हाट्सऐप स्टेटस और कैप्शन', [
            'आज भी, हर रोज़, तुम्हें ही चुनते हैं। सालगिरह मुबारक।',
            'एक और साल, वही प्यार, और ढेर सारी यादें।',
            'दो दिल, एक घर, अनगिनत कप चाय। हैप्पी एनिवर्सरी।',
            'हमारे नाम, और आने वाले सारे सालों के नाम।',
            'तुम्हारे साथ हर साल के लिए शुक्रगुज़ार। सालगिरह मुबारक, जान।',
            'जो प्यार चुपचाप बढ़ता है, वही उम्र भर चलता है।'])],
        'bn': [('ছোট্ট শুভেচ্ছা বার্তা', [
            'শুভ বিবাহবার্ষিকী! রোজকার ছোট ছোট মুহূর্তে তোমাদের ভালোবাসা এভাবেই বাড়তে থাকুক।',
            'দুজনকে বিবাহবার্ষিকীর অনেক শুভেচ্ছা। একসঙ্গে হাসি, একসঙ্গে খাওয়া আর না ভেবেই হাত ধরা, সব যেন এমনই থাকে।',
            'ভালোবাসাকে টিমওয়ার্কের মতো দেখানো জুটিকে শুভ বিবাহবার্ষিকী। এমন আরও অনেক বছর কাটুক।',
            'তোমাদের বাড়ি সবসময় ভরে থাকুক হাসি, ধৈর্য আর রান্নাঘরের ভালো গন্ধে। শুভ বিবাহবার্ষিকী!',
            'প্রতিদিন একে অপরকে বেছে নেওয়ার আরও একটা বছর। হ্যাপি অ্যানিভার্সারি!',
            'আগামী বছরগুলো পেরিয়ে আসা বছরের চেয়েও সুন্দর হোক। শুভ বিবাহবার্ষিকী!']),
            ('স্ত্রীর জন্য', [
            'শুভ বিবাহবার্ষিকী, ভালোবাসা। তোমার সঙ্গে প্রতিটা বছর বাড়িটা আরেকটু উষ্ণ, জীবনটা আরেকটু হালকা লাগে।',
            'একসঙ্গে খাওয়া প্রতিটা কাপ চা, হাসিতে মিটে যাওয়া প্রতিটা ঝগড়া আর একসঙ্গে দেখা প্রতিটা স্বপ্নের জন্য ধন্যবাদ। হ্যাপি অ্যানিভার্সারি।',
            'তোমার সঙ্গে সাধারণ মঙ্গলবারও ছুটির দিনের মতো লাগে। যতবার বাছতে হোক, উত্তর তুমিই।',
            'আরও একটা বছর তোমার কম্বল টেনে নেওয়ার, আর আমার একটুও আপত্তি না থাকার। শুভ বিবাহবার্ষিকী।',
            'এই ভিড়ের পৃথিবীতে তুমিই আমার শান্তি। আমার স্ত্রী আর সবচেয়ে কাছের বন্ধুকে শুভ বিবাহবার্ষিকী।']),
            ('স্বামীর জন্য', [
            'আমার স্বামী, আমার নিরাপদ আশ্রয় আর প্রিয় ভ্রমণসঙ্গীকে শুভ বিবাহবার্ষিকী।',
            'তোমার ধৈর্য, সকালের চা আর ঠিক সময়ে আমাকে হাসিয়ে দেওয়ার জন্য ধন্যবাদ। হ্যাপি অ্যানিভার্সারি।',
            'তোমার সঙ্গে প্রতিটা বছর শিখিয়েছে, ভালোবাসা থাকে ছোট ছোট জিনিসে। শুভ বিবাহবার্ষিকী, প্রিয়।',
            'শেষ গ্রাসটা আমার জন্য রেখে দেওয়া আর আজও আমার লম্বা গল্প মন দিয়ে শোনা মানুষটাকে শুভ বিবাহবার্ষিকী।',
            'দুজন আলাদা মানুষ, একটা ঘর আর অনেকটা ভালোবাসা, এটাই আমাদের গল্প। শুভ বিবাহবার্ষিকী।']),
            ('প্রথম বিবাহবার্ষিকী', [
            'প্রথম বিবাহবার্ষিকীর শুভেচ্ছা! একে অপরের অভ্যেস চিনতে একটা বছর গেল, তবু ভালোবাসা বেড়েই চলল।',
            'বিয়ের প্রথম বছর পূর্ণ হল। পরের পঞ্চাশ বছরও এমনই হাসিতে ভরা থাকুক। শুভ প্রথম বিবাহবার্ষিকী!',
            'আজও বিয়ের ছবি দেখে লজ্জা পায় যে নতুন জুটি, তাদের প্রথম বিবাহবার্ষিকীর শুভেচ্ছা।',
            'এক বছর পূর্ণ, সামনে সারাজীবনের পথ। দুজনকে প্রথম বিবাহবার্ষিকীর অনেক শুভেচ্ছা।']),
            ('মা-বাবার জন্য', [
            'মা, বাবা, শুভ বিবাহবার্ষিকী। রোজকার সাধারণ দিনে ভালোবাসা কেমন দেখায়, তোমরাই শিখিয়েছ।',
            'এমন একটা বাড়ি গড়ার জন্য ধন্যবাদ যেখানে আমরা সবসময় নিরাপদ ছিলাম। আমার প্রিয় জুটিকে শুভ বিবাহবার্ষিকী।',
            'তোমাদের জুটি প্রতিটা ঝড়ে আমাদের সংসারকে আগলে রেখেছে। মা-বাবা, তোমাদের দুজনকে অনেক ভালোবাসা।',
            'তোমাদের ভালোবাসার গল্পের ভেতরেই আমরা বড় হয়েছি। পৃথিবীর সেরা মা-বাবাকে শুভ বিবাহবার্ষিকী।',
            'তোমরা সুস্থ থাকো, আরও অনেক বছর একসঙ্গে কাটাও, আর আজ রাতের খাওয়াটা হোক শুধু তোমাদের দুজনের, আমাদের হইচই ছাড়া।']),
            ('শ্বশুর-শাশুড়ির জন্য', [
            'মা, বাবা, শুভ বিবাহবার্ষিকী। এত ভালোবাসা দিয়ে আমাকে আপনাদের পরিবারে আপন করে নেওয়ার জন্য ধন্যবাদ।',
            'আপনাদের দুজনকে বিবাহবার্ষিকীর আন্তরিক শুভেচ্ছা। আপনাদের সম্পর্ক শেখায়, ধৈর্য আর সম্মান দিয়ে কত কিছু গড়া যায়।',
            'যে উষ্ণতায় আপনারা আমাকে বরণ করেছিলেন, আপনাদের সংসার যেন সবসময় তেমনই উষ্ণ থাকে। শুভ বিবাহবার্ষিকী।',
            'আমার দ্বিতীয় মা-বাবাকে বিবাহবার্ষিকীর প্রণাম ও শুভেচ্ছা। আপনাদের একসঙ্গে পথচলা প্রতি বছর আরও মধুর হোক।']),
            ('বন্ধু ও প্রিয় জুটিদের জন্য', [
            'আমার প্রিয় জুটিকে শুভ বিবাহবার্ষিকী! তোরা এলেই যে কোনো আড্ডা জমে যায়।',
            'আজও যারা একে অপরের কথা শেষ করে দেয়, সেই বন্ধুদের হ্যাপি অ্যানিভার্সারি। এমনই থাকিস।',
            'ভালোবাসা আর বন্ধুত্ব এক ছাদের নিচে থাকতে পারে, প্রমাণ করার জন্য ধন্যবাদ। শুভ বিবাহবার্ষিকী!',
            'আমার প্রিয় বন্ধুদের জন্য ভালো বেড়ানো, ভালো খাওয়া আর আরও ভালো সঙ্গে ভরা একটা বছর কামনা করি।',
            'কলেজ ক্যান্টিন থেকে সারাজীবনের সঙ্গী, তোদের গল্পটা দেখতে পাওয়া আমাদের সৌভাগ্য। হ্যাপি অ্যানিভার্সারি!']),
            ('দাদা-বউদি, দিদি-জামাইবাবুর জন্য', [
            'দাদা-বউদি, শুভ বিবাহবার্ষিকী! তোমাদের ঘর সবসময় হাসি আর ভালো রান্নায় ভরে থাকুক।',
            'দিদি-জামাইবাবু, বিবাহবার্ষিকীর অনেক শুভেচ্ছা। আমাদের জন্য দরজা আর মন সবসময় খোলা রাখার জন্য ধন্যবাদ।',
            'আমার ছোট বোন আর ভগ্নিপতিকে শুভ বিবাহবার্ষিকী। তোরা দুজন দারুণ একটা টিম।',
            'পরিবারের সবচেয়ে জমাটি খাওয়াদাওয়ার আয়োজক জুটিকে শুভ বিবাহবার্ষিকী। উদযাপনের কারণ যেন কখনো না ফুরোয়।']),
            ('25তম বিবাহবার্ষিকী (রজতজয়ন্তী)', [
            'শুভ 25তম বিবাহবার্ষিকী! 25 বছরের ভালোবাসা, হাসি আর সব বিপদে পাশে থাকা, এ রুপোর চেয়েও দামি।',
            'একসঙ্গে পথচলার রজতজয়ন্তী! দুজনের জন্য সুস্বাস্থ্য, আনন্দ আর পাশাপাশি আরও অনেক বছর কামনা করি।',
            '25 বছর, অগুনতি স্মৃতি আর একটা সুন্দর পরিবার। বিবাহের রজতজয়ন্তীর আন্তরিক শুভেচ্ছা।',
            'তোমাদের ভালোবাসা নিঃশব্দে আমাদের সবাইকে আগলে রেখেছে। 25তম বিবাহবার্ষিকীতে অনেক অভিনন্দন আর কৃতজ্ঞতা।']),
            ('50তম বিবাহবার্ষিকী (সুবর্ণজয়ন্তী)', [
            'শুভ 50তম বিবাহবার্ষিকী! অর্ধশতাব্দীর ভালোবাসা গোটা পরিবারের সম্পদ।',
            '50 বছরের ভাগ করে নেওয়া সকাল, দুশ্চিন্তা আর আনন্দ। দুজনকে সুবর্ণজয়ন্তীর শুভেচ্ছা ও প্রণাম।',
            'তোমাদের ভালোবাসার গল্পই আমাদের পরিবারের ভিত। সোনালি বিবাহবার্ষিকীতে প্রতিদিনের জন্য তোমাদের কাছে কৃতজ্ঞ।',
            '50 বছর একসঙ্গে, আর আজও একে অপরের রসিকতায় হাসো। 50তম বিবাহবার্ষিকীতে অনেক ভালোবাসা।']),
            ('মজার, কিন্তু মিষ্টি শুভেচ্ছা', [
            'আজও যারা AC-র তাপমাত্রা নিয়ে তর্ক করে আর রাতের খাবারের আগেই মিটমাট করে নেয়, সেই জুটিকে শুভ বিবাহবার্ষিকী।',
            'সব বিষয়ে একমত হওয়ার আরও একটা বছর, শুধু টিভিতে কী দেখা হবে সেটা ছাড়া। হ্যাপি অ্যানিভার্সারি!',
            'তোমাদের ওয়াই-ফাই থাকুক জোরালো, স্ন্যাকস ভাগাভাগি হোক, আর রিমোট কোনোদিন না হারাক। শুভ বিবাহবার্ষিকী!',
            'বিয়ে মানে সব ভাগ করে নেওয়া, শেষ মিষ্টিটাও। তোমাদের সেলাম! হ্যাপি অ্যানিভার্সারি।']),
            ('দেরিতে শুভেচ্ছা', [
            'দেরিতে হলেও মন থেকে, শুভ বিবাহবার্ষিকী! তারিখটা ফসকে গেছে, শুভকামনা নয়।',
            'দুঃখিত, শুভেচ্ছাটা দেরিতে পৌঁছল। একে অপরের প্রতি যতটা ধৈর্য রাখো, একটু আমার জন্যও রেখো। বিলেটেড হ্যাপি অ্যানিভার্সারি!',
            'দেরিতে, কিন্তু পুরো মন দিয়ে: দুজন দারুণ মানুষকে শুভ বিবাহবার্ষিকী।',
            'বিবাহবার্ষিকীর দেরির শুভেচ্ছা, সঙ্গে প্রতিশ্রুতি: পরের দেখায় মিষ্টি আমার তরফ থেকে।']),
            ('ওয়ার্ক অ্যানিভার্সারি: সহকর্মী ও টিমের জন্য', [
            'কাজের বার্ষিকীর শুভেচ্ছা! আপনার আইডিয়া, উদ্যম আর না বলতেই সাহায্য করার জন্য ধন্যবাদ।',
            'টিমের সঙ্গে আরও একটা বছর পূর্ণ করার জন্য অভিনন্দন। আপনার নিয়মিত ভালো কাজে সবার কাজ সহজ হয়।',
            'হ্যাপি ওয়ার্ক অ্যানিভার্সারি! আরও জয়, আরও শেখা, আর এমন মিটিং কম যা একটা ইমেলেই মিটে যেত।',
            'পরিশ্রম আর হাসিখুশি মেজাজের আরও একটা বছরের জন্য ধন্যবাদ। আপনি আমাদের টিমের ভরসা।',
            '5 বছরের ওয়ার্ক অ্যানিভার্সারিতে অভিনন্দন! আপনি অনেক এগিয়েছেন, আর আপনার জন্য পুরো টিমও।',
            'ওয়ার্ক অ্যানিভার্সারির শুভেচ্ছা। আগামী বছর আনুক নতুন শেখা, উন্নতি আর আপনার পরিশ্রমের যোগ্য স্বীকৃতি।']),
            ('হোয়াটসঅ্যাপ স্ট্যাটাস ও ক্যাপশন', [
            'আজও, প্রতিদিন, তোমাকেই বেছে নিই। শুভ বিবাহবার্ষিকী।',
            'আরও একটা বছর, সেই একই ভালোবাসা, আরও অনেক স্মৃতি।',
            'দুটো মন, একটা ঘর, অগুনতি কাপ চা। হ্যাপি অ্যানিভার্সারি।',
            'আমাদের জন্য, আর সামনের সব বছরের জন্য।',
            'তোমার সঙ্গে প্রতিটা বছরের জন্য কৃতজ্ঞ। শুভ বিবাহবার্ষিকী, প্রিয়।',
            'যে ভালোবাসা নিঃশব্দে বাড়ে, সেটাই সারাজীবন টেকে।'])],
    },
    money={
        'en': f'''<h2>Make it a money date, too</h2>
                    <p>An anniversary is a good, calm moment to sit together and look at money as a team, without blame. Small steps add up: {inr(GOAL_SIP)} a month put aside together for a shared goal for {GOAL_YRS} years grows to about <b>{inr(GOAL10)}</b> at an assumed {GOAL_R}% a year (an assumption for illustration; returns are not guaranteed). Four things to check together:</p>
                    <ul>
                        <li>Pick two or three shared goals, such as a home, a child's education or a big trip, and give each a date and a monthly amount. The <a href="/goal-sip-calculator">goal SIP calculator</a> tells you how much to set aside.</li>
                        <li>Keep an emergency fund of about {EMERG_MONTHS} months of household expenses. If you spend {inr(EXP_MONTH)} a month, that is <b>{inr(EMERG)}</b>. A monthly <a href="/rd-calculator">recurring deposit</a> is a simple way to build it.</li>
                        <li>Planning a home? Check the EMI on your combined budget before you fall in love with a flat. Try the <a href="/home-loan-emi-calculator">home loan EMI calculator</a>.</li>
                        <li>Check your life cover. A common rule of thumb is term insurance of about {COVER_X} times annual income: for {inr(INCOME)} a year, that is about <b>{inr(COVER)}</b>. Your needs may differ, so treat it as a starting point.</li>
                    </ul>''',
        'hi': f'''<h2>सालगिरह पर एक मनी डेट भी</h2>
                    <p>सालगिरह साथ बैठकर, बिना किसी शिकायत के, एक टीम की तरह पैसों पर बात करने का अच्छा मौक़ा है। छोटे क़दम मिलकर बड़े बनते हैं: किसी साझा लक्ष्य के लिए {GOAL_YRS} साल तक हर महीने {inr(GOAL_SIP)} अलग रखें, तो अनुमानित {GOAL_R}% सालाना पर लगभग <b>{inr(GOAL10)}</b> बन जाते हैं (यह सिर्फ़ समझाने के लिए अनुमान है, रिटर्न की गारंटी नहीं है)। साथ मिलकर ये चार बातें देखें:</p>
                    <ul>
                        <li>दो-तीन साझा लक्ष्य चुनें, जैसे घर, बच्चे की पढ़ाई या कोई बड़ी यात्रा, और हर एक के लिए तारीख़ और मासिक रक़म तय करें। <a href="/hi/goal-sip-calculator">गोल SIP कैलकुलेटर</a> बताएगा कि हर महीने कितना अलग रखना है।</li>
                        <li>घर के लगभग {EMERG_MONTHS} महीने के ख़र्च जितना इमरजेंसी फ़ंड रखें। अगर महीने का ख़र्च {inr(EXP_MONTH)} है, तो यह <b>{inr(EMERG)}</b> हुआ। हर महीने की <a href="/hi/rd-calculator">रेकरिंग डिपॉज़िट</a> से इसे आसानी से बनाया जा सकता है।</li>
                        <li>घर लेने की सोच रहे हैं? फ़्लैट पसंद करने से पहले साझा बजट पर EMI जांच लें। <a href="/hi/home-loan-emi-calculator">होम लोन EMI कैलकुलेटर</a> आज़माएं।</li>
                        <li>अपना जीवन बीमा कवर जांचें। एक आम नियम है कि टर्म इंश्योरेंस सालाना आय का लगभग {COVER_X} गुना हो: {inr(INCOME)} सालाना आय पर यह लगभग <b>{inr(COVER)}</b> है। आपकी ज़रूरत अलग हो सकती है, इसे बस शुरुआती अंदाज़ा मानें।</li>
                    </ul>''',
        'bn': f'''<h2>বিবাহবার্ষিকীতে একটা মানি ডেট-ও হোক</h2>
                    <p>বিবাহবার্ষিকী হল পাশাপাশি বসে, কোনো দোষারোপ ছাড়া, একটা টিমের মতো টাকাপয়সা নিয়ে কথা বলার ভালো সময়। ছোট পদক্ষেপও একসঙ্গে বড় হয়: কোনো যৌথ লক্ষ্যের জন্য {GOAL_YRS} বছর ধরে মাসে {inr(GOAL_SIP)} সরিয়ে রাখলে, আনুমানিক বছরে {GOAL_R}% হারে প্রায় <b>{inr(GOAL10)}</b> হয় (এটা শুধু বোঝানোর জন্য অনুমান, রিটার্নের নিশ্চয়তা নেই)। একসঙ্গে এই চারটে জিনিস দেখে নিন:</p>
                    <ul>
                        <li>দু-তিনটে যৌথ লক্ষ্য বাছুন, যেমন বাড়ি, সন্তানের পড়াশোনা বা একটা বড় বেড়ানো, আর প্রতিটার জন্য তারিখ ও মাসিক টাকা ঠিক করুন। <a href="/bn/goal-sip-calculator">গোল SIP ক্যালকুলেটর</a> বলে দেবে মাসে কত রাখতে হবে।</li>
                        <li>সংসারের প্রায় {EMERG_MONTHS} মাসের খরচের সমান একটা জরুরি তহবিল রাখুন। মাসে খরচ {inr(EXP_MONTH)} হলে সেটা <b>{inr(EMERG)}</b>। মাসিক <a href="/bn/rd-calculator">রেকারিং ডিপোজিট</a> দিয়ে সহজেই এটা গড়া যায়।</li>
                        <li>বাড়ি কেনার কথা ভাবছেন? ফ্ল্যাট পছন্দ করার আগে দুজনের মিলিত বাজেটে EMI দেখে নিন। <a href="/bn/home-loan-emi-calculator">হোম লোন EMI ক্যালকুলেটর</a> ব্যবহার করুন।</li>
                        <li>জীবনবিমার কভার একবার দেখে নিন। একটা প্রচলিত নিয়ম হল টার্ম ইনস্যুরেন্স বার্ষিক আয়ের প্রায় {COVER_X} গুণ: বছরে {inr(INCOME)} আয়ে সেটা প্রায় <b>{inr(COVER)}</b>। আপনার প্রয়োজন আলাদা হতে পারে, তাই এটাকে শুরুর আন্দাজ ধরুন।</li>
                    </ul>''',
    },
    faqs={
        'en': [('How do I write a heartfelt anniversary message?', 'Mention one real moment from your years together, such as the first trip, a hard time you got through or a small daily habit, then say what it means to you and add a wish for the years ahead. Short and specific beats long and general.'),
               ('What should I write in an anniversary card for my parents or in-laws?', 'Thank them for the home and example they have given you, wish them good health and many more years together, and keep the tone respectful and warm. A small memory, like Sunday lunches or how they still share tea every evening, makes it personal.'),
               ('What is a good work anniversary message?', 'Congratulate them on the milestone, thank them for one specific contribution and wish them growth in the year ahead. Keep it positive and professional; the work anniversary section above has lines for colleagues and team members.'),
               ('Is it okay to send a belated anniversary wish?', 'Yes. A sincere late wish is welcome. Apologise in a line, skip the excuses and make the message warm. Offering to bring sweets or take them out for a meal is a kind touch.'),
               ('Can I make an anniversary card with names and a photo?', CARD_EN)],
        'hi': [('दिल से सालगिरह का संदेश कैसे लिखें?', 'साथ बिताए सालों का एक सच्चा पल याद करें, जैसे पहली यात्रा, कोई मुश्किल वक़्त जो साथ पार किया या रोज़ की कोई छोटी आदत। फिर बताएं कि वह आपके लिए क्या मायने रखता है और आने वाले सालों की दुआ जोड़ें। छोटा और ख़ास संदेश, लंबे और आम संदेश से बेहतर है।'),
               ('माता-पिता या सास-ससुर के सालगिरह कार्ड में क्या लिखें?', 'उन्होंने जो घर और मिसाल दी है उसके लिए शुक्रिया कहें, अच्छी सेहत और साथ के ढेरों सालों की दुआ दें और लहजा सम्मान भरा और प्यारा रखें। इतवार का खाना या रोज़ शाम साथ चाय पीने जैसी छोटी याद संदेश को अपना बना देती है।'),
               ('वर्क एनिवर्सरी पर क्या लिखें?', 'इस पड़ाव की बधाई दें, किसी एक ख़ास योगदान के लिए धन्यवाद कहें और आने वाले साल में तरक़्क़ी की कामना करें। लहजा सकारात्मक और प्रोफ़ेशनल रखें; ऊपर वर्क एनिवर्सरी वाले हिस्से में साथियों और टीम के लिए संदेश हैं।'),
               ('क्या देर से सालगिरह की शुभकामना भेजना ठीक है?', 'हां, दिल से दी गई देर की शुभकामना भी अच्छी लगती है। एक लाइन में माफ़ी मांगें, बहाने न बनाएं और संदेश प्यार से लिखें। मिठाई लाने या साथ खाने पर ले जाने का वादा अच्छा तरीक़ा है।'),
               ('क्या नाम और फ़ोटो वाला सालगिरह कार्ड बना सकते हैं?', CARD_HI)],
        'bn': [('মন থেকে বিবাহবার্ষিকীর বার্তা কীভাবে লিখব?', 'একসঙ্গে কাটানো বছরগুলোর একটা সত্যিকারের মুহূর্ত মনে করুন, যেমন প্রথম বেড়ানো, একসঙ্গে পেরোনো কোনো কঠিন সময় বা রোজকার কোনো ছোট অভ্যেস। তারপর লিখুন সেটা আপনার কাছে কী, আর আগামী বছরের শুভকামনা জুড়ুন। ছোট আর নির্দিষ্ট বার্তা লম্বা সাধারণ বার্তার চেয়ে ভালো।'),
               ('মা-বাবা বা শ্বশুর-শাশুড়ির বিবাহবার্ষিকীর কার্ডে কী লিখব?', 'তাঁরা যে সংসার আর দৃষ্টান্ত দিয়েছেন তার জন্য ধন্যবাদ দিন, সুস্বাস্থ্য আর একসঙ্গে আরও অনেক বছর কামনা করুন, আর সুরটা শ্রদ্ধার ও আন্তরিক রাখুন। রবিবারের দুপুরের খাওয়া বা রোজ সন্ধেয় একসঙ্গে চা খাওয়ার মতো ছোট স্মৃতি বার্তাটাকে আপন করে তোলে।'),
               ('ওয়ার্ক অ্যানিভার্সারিতে কী লিখব?', 'এই মাইলফলকের জন্য অভিনন্দন জানান, একটা নির্দিষ্ট অবদানের জন্য ধন্যবাদ দিন, আর আগামী বছরে উন্নতি কামনা করুন। সুরটা ইতিবাচক ও পেশাদার রাখুন; ওপরের ওয়ার্ক অ্যানিভার্সারি অংশে সহকর্মী আর টিমের জন্য বার্তা আছে।'),
               ('দেরিতে বিবাহবার্ষিকীর শুভেচ্ছা পাঠানো কি ঠিক?', 'হ্যাঁ, মন থেকে দেওয়া দেরির শুভেচ্ছাও ভালো লাগে। এক লাইনে দুঃখপ্রকাশ করুন, অজুহাত দেবেন না, আর বার্তাটা আন্তরিক রাখুন। মিষ্টি নিয়ে যাওয়া বা একসঙ্গে খেতে নিয়ে যাওয়ার প্রতিশ্রুতি একটা সুন্দর ছোঁয়া।'),
               ('নাম আর ছবি দিয়ে বিবাহবার্ষিকীর কার্ড বানানো যায়?', CARD_BN)],
    })
