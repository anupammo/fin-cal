"""Editorial policy page (en/hi/bn): how calculators and wish pages are written, checked and corrected.
States only what the site actually does; no invented credentials."""
import os, re
from base import page, REPO, SITE
from p_wishes import drop_webapp

ALL = ['en', 'hi', 'bn']
MAIL = 'nivesguru@gmail.com'

T = {
 'en': dict(
  title='Editorial Policy: How Nivesguru Writes and Checks Its Pages',
  desc='How Nivesguru builds its calculators and festival wish pages: formulas and sources, rate checks, original writing, date checks, corrections, ads and privacy.',
  h1='Editorial Policy', crumb='Editorial Policy', tag='How we write, check and correct our calculators and wish pages',
  body=f'''<h2>What we publish</h2>
<p>Nivesguru publishes free money calculators, short guides and festival wish pages in English, Hindi and Bengali. Our aim is simple: clear answers you can check yourself, without asking for any personal data.</p>
<h2>Calculators and money guides</h2>
<ul><li>Every calculator shows the formula or the rules it uses, and states its assumptions (for example, an assumed return is labelled as assumed, not guaranteed).</li>
<li>Interest rates, tax slabs and scheme rules come from official sources such as the Income Tax Department, RBI, India Post, EPFO and bank websites. Pages that depend on rates show a "last checked" line, and we re-check them when rules change (for example after the Union Budget or quarterly small-savings rate announcements).</li>
<li>Results are estimates for planning. They are not investment, tax or legal advice; please confirm with the official source or a qualified adviser before acting.</li></ul>
<h2>Festival wish pages</h2>
<ul><li>Wishes are written for Nivesguru and are not copied from other websites. Hindi and Bengali pages are written in those languages, not translated word for word from English.</li>
<li>Festival dates are checked against at least two calendars for the year. Where dates depend on the moon or on regional calendars, the page says so.</li>
<li>We do not attribute quotes to real people unless the wording is verified, and we avoid religious claims.</li>
<li>Some text on this site is drafted with the help of AI writing tools. Every page then passes our automated checks (format, language, numbers and links) before it is published.</li>
<li>The card maker runs in your browser. Names and wishes you type are not uploaded or stored.</li></ul>
<h2>Corrections</h2>
<p>If you spot a wrong number, rate, date or translation, email <a href="mailto:{MAIL}">{MAIL}</a> with the page link. We correct confirmed errors and update the page's date.</p>
<h2>Independence and advertising</h2>
<p>The site is supported by display ads (Google AdSense). Advertisers do not choose or review our content, and we do not accept paid placements in calculator results or recommendations.</p>
<h2>Privacy</h2>
<p>Calculators work in your browser. We never ask for account numbers, card numbers, passwords, PINs or OTPs. See our <a href="/privacy-policy">privacy policy</a> and <a href="/about-us">about us</a> page for more.</p>''',
  faqs=[('Are the calculator results financial advice?', 'No. They are estimates based on the stated formulas and assumptions. Please confirm with the official source or a qualified adviser before you act.'),
        ('How do I report a mistake?', f'Email {MAIL} with the page link and what looks wrong. We fix confirmed errors and update the page date.'),
        ('Do you store the names I type on wish cards?', 'No. The card is drawn in your browser and nothing you type is uploaded.')]),
 'hi': dict(
  title='संपादकीय नीति: Nivesguru अपने पेज कैसे लिखता और जांचता है',
  desc='Nivesguru के कैलकुलेटर और त्योहार शुभकामना पेज कैसे बनते हैं: फ़ॉर्मूले और स्रोत, दरों की जांच, मौलिक लेखन, तारीख़ों की जांच, सुधार, विज्ञापन और प्राइवेसी।',
  h1='संपादकीय नीति', crumb='संपादकीय नीति', tag='हम अपने कैलकुलेटर और शुभकामना पेज कैसे लिखते, जांचते और सुधारते हैं',
  body=f'''<h2>हम क्या प्रकाशित करते हैं</h2>
<p>Nivesguru अंग्रेज़ी, हिंदी और बंगाली में मुफ़्त मनी कैलकुलेटर, छोटी गाइड और त्योहारों के शुभकामना पेज प्रकाशित करता है। मक़सद सीधा है: साफ़ जवाब, जिन्हें आप ख़ुद जांच सकें, और आपसे कोई निजी जानकारी नहीं मांगी जाती।</p>
<h2>कैलकुलेटर और मनी गाइड</h2>
<ul><li>हर कैलकुलेटर अपना फ़ॉर्मूला या नियम दिखाता है और मान्यताएं साफ़ लिखता है (जैसे अनुमानित रिटर्न को अनुमान ही बताया जाता है, गारंटी नहीं)।</li>
<li>ब्याज दरें, टैक्स स्लैब और योजनाओं के नियम आधिकारिक स्रोतों से लिए जाते हैं, जैसे आयकर विभाग, RBI, India Post, EPFO और बैंकों की वेबसाइट। दरों पर निर्भर पेजों पर "आख़िरी बार जांचा गया" लाइन होती है, और नियम बदलने पर (जैसे बजट या छोटी बचत की तिमाही दरों के बाद) हम दोबारा जांचते हैं।</li>
<li>नतीजे योजना बनाने के लिए अनुमान हैं। ये निवेश, टैक्स या क़ानूनी सलाह नहीं हैं; कोई फ़ैसला लेने से पहले आधिकारिक स्रोत या योग्य सलाहकार से पुष्टि कर लें।</li></ul>
<h2>त्योहार शुभकामना पेज</h2>
<ul><li>शुभकामनाएं Nivesguru के लिए लिखी जाती हैं, दूसरी वेबसाइटों से कॉपी नहीं की जातीं। हिंदी और बंगाली पेज उन्हीं भाषाओं में लिखे जाते हैं, अंग्रेज़ी से शब्द-दर-शब्द अनुवाद नहीं होते।</li>
<li>त्योहारों की तारीख़ें उस साल के कम से कम दो पंचांग/कैलेंडर से मिलाई जाती हैं। जहां तारीख़ चांद या क्षेत्रीय पंचांग पर निर्भर है, वहां पेज पर यह लिखा होता है।</li>
<li>हम असली लोगों के नाम से कोई उद्धरण तभी देते हैं जब उसके शब्द पक्के हों, और धार्मिक दावों से बचते हैं।</li>
<li>इस साइट के कुछ टेक्स्ट AI लेखन टूल की मदद से तैयार होते हैं। प्रकाशित होने से पहले हर पेज हमारी ऑटोमैटिक जांच (फ़ॉर्मेट, भाषा, अंक और लिंक) से गुज़रता है।</li>
<li>कार्ड मेकर आपके ब्राउज़र में चलता है। आप जो नाम और शुभकामना लिखते हैं, वह अपलोड या सेव नहीं होती।</li></ul>
<h2>सुधार</h2>
<p>अगर कोई ग़लत अंक, दर, तारीख़ या अनुवाद दिखे, तो पेज के लिंक के साथ <a href="mailto:{MAIL}">{MAIL}</a> पर ईमेल करें। पुष्टि होने पर हम ग़लती सुधारते हैं और पेज की तारीख़ अपडेट करते हैं।</p>
<h2>स्वतंत्रता और विज्ञापन</h2>
<p>साइट का ख़र्च डिस्प्ले विज्ञापनों (Google AdSense) से चलता है। विज्ञापनदाता हमारा कंटेंट न चुनते हैं न जांचते हैं, और हम कैलकुलेटर के नतीजों या सुझावों में पैसे लेकर कुछ नहीं रखते।</p>
<h2>प्राइवेसी</h2>
<p>कैलकुलेटर आपके ब्राउज़र में चलते हैं। हम कभी अकाउंट नंबर, कार्ड नंबर, पासवर्ड, PIN या OTP नहीं मांगते। ज़्यादा जानकारी के लिए <a href="/hi/privacy-policy">प्राइवेसी पॉलिसी</a> और <a href="/hi/about-us">हमारे बारे में</a> पेज देखें।</p>''',
  faqs=[('क्या कैलकुलेटर के नतीजे निवेश सलाह हैं?', 'नहीं। ये बताए गए फ़ॉर्मूले और मान्यताओं पर आधारित अनुमान हैं। फ़ैसला लेने से पहले आधिकारिक स्रोत या योग्य सलाहकार से पुष्टि करें।'),
        ('ग़लती की जानकारी कैसे दें?', f'पेज के लिंक और ग़लती के साथ {MAIL} पर ईमेल करें। पुष्टि होने पर हम सुधार करके पेज की तारीख़ अपडेट करते हैं।'),
        ('क्या आप कार्ड पर लिखे नाम सेव करते हैं?', 'नहीं। कार्ड आपके ब्राउज़र में बनता है और आप जो लिखते हैं वह अपलोड नहीं होता।')]),
 'bn': dict(
  title='সম্পাদকীয় নীতি: Nivesguru কীভাবে পাতা লেখে ও যাচাই করে',
  desc='Nivesguru-র ক্যালকুলেটর আর উৎসবের শুভেচ্ছার পাতা কীভাবে তৈরি হয়: সূত্র ও উৎস, হার যাচাই, মৌলিক লেখা, তারিখ যাচাই, সংশোধন, বিজ্ঞাপন আর প্রাইভেসি।',
  h1='সম্পাদকীয় নীতি', crumb='সম্পাদকীয় নীতি', tag='আমাদের ক্যালকুলেটর আর শুভেচ্ছার পাতা কীভাবে লিখি, যাচাই করি আর সংশোধন করি',
  body=f'''<h2>আমরা কী প্রকাশ করি</h2>
<p>Nivesguru ইংরেজি, হিন্দি আর বাংলায় বিনামূল্যে টাকার হিসেবের ক্যালকুলেটর, ছোট গাইড আর উৎসবের শুভেচ্ছার পাতা প্রকাশ করে। উদ্দেশ্য সহজ: স্পষ্ট উত্তর, যা আপনি নিজেই মিলিয়ে নিতে পারবেন, আর আপনার কোনো ব্যক্তিগত তথ্য চাওয়া হয় না।</p>
<h2>ক্যালকুলেটর আর টাকার গাইড</h2>
<ul><li>প্রতিটি ক্যালকুলেটর তার সূত্র বা নিয়ম দেখায় আর অনুমানগুলো স্পষ্ট লেখে (যেমন আনুমানিক রিটার্নকে অনুমানই বলা হয়, গ্যারান্টি নয়)।</li>
<li>সুদের হার, ট্যাক্স স্ল্যাব আর প্রকল্পের নিয়ম সরকারি উৎস থেকে নেওয়া হয়, যেমন আয়কর বিভাগ, RBI, India Post, EPFO আর ব্যাংকের ওয়েবসাইট। হারের ওপর নির্ভর করা পাতায় "শেষ যাচাই" লাইন থাকে, আর নিয়ম বদলালে (যেমন বাজেট বা স্বল্প সঞ্চয়ের ত্রৈমাসিক হার ঘোষণার পর) আমরা আবার যাচাই করি।</li>
<li>ফলাফল পরিকল্পনার জন্য আনুমানিক হিসেব। এগুলো বিনিয়োগ, ট্যাক্স বা আইনি পরামর্শ নয়; কোনো সিদ্ধান্তের আগে সরকারি উৎস বা যোগ্য পরামর্শদাতার সঙ্গে মিলিয়ে নিন।</li></ul>
<h2>উৎসবের শুভেচ্ছার পাতা</h2>
<ul><li>শুভেচ্ছাগুলো Nivesguru-র জন্য লেখা, অন্য ওয়েবসাইট থেকে কপি করা নয়। হিন্দি আর বাংলা পাতা সেই ভাষাতেই লেখা, ইংরেজি থেকে শব্দে শব্দে অনুবাদ নয়।</li>
<li>উৎসবের তারিখ সেই বছরের অন্তত দুটি পঞ্জিকা বা ক্যালেন্ডারের সঙ্গে মেলানো হয়। যেখানে তারিখ চাঁদ বা আঞ্চলিক পঞ্জিকার ওপর নির্ভর করে, সেখানে পাতায় তা লেখা থাকে।</li>
<li>আসল মানুষের নামে কোনো উদ্ধৃতি তখনই দিই যখন কথাগুলো নিশ্চিত, আর ধর্মীয় দাবি এড়িয়ে চলি।</li>
<li>এই সাইটের কিছু লেখা AI লেখার টুলের সাহায্যে তৈরি হয়। প্রকাশের আগে প্রতিটি পাতা আমাদের স্বয়ংক্রিয় যাচাই (ফরম্যাট, ভাষা, সংখ্যা আর লিংক) পেরোয়।</li>
<li>কার্ড মেকার আপনার ব্রাউজারেই চলে। আপনি যে নাম আর শুভেচ্ছা লেখেন, তা আপলোড বা সেভ হয় না।</li></ul>
<h2>সংশোধন</h2>
<p>কোনো ভুল সংখ্যা, হার, তারিখ বা অনুবাদ চোখে পড়লে পাতার লিংক দিয়ে <a href="mailto:{MAIL}">{MAIL}</a>-এ ইমেল করুন। নিশ্চিত হলে আমরা ভুল ঠিক করি আর পাতার তারিখ আপডেট করি।</p>
<h2>স্বাধীনতা আর বিজ্ঞাপন</h2>
<p>সাইটের খরচ চলে ডিসপ্লে বিজ্ঞাপন (Google AdSense) থেকে। বিজ্ঞাপনদাতারা আমাদের লেখা বাছেন না বা যাচাই করেন না, আর ক্যালকুলেটরের ফলাফল বা পরামর্শে আমরা টাকা নিয়ে কিছু রাখি না।</p>
<h2>প্রাইভেসি</h2>
<p>ক্যালকুলেটর আপনার ব্রাউজারে চলে। আমরা কখনো অ্যাকাউন্ট নম্বর, কার্ড নম্বর, পাসওয়ার্ড, PIN বা OTP চাই না। আরও জানতে <a href="/bn/privacy-policy">প্রাইভেসি পলিসি</a> আর <a href="/bn/about-us">আমাদের কথা</a> পাতা দেখুন।</p>''',
  faqs=[('ক্যালকুলেটরের ফলাফল কি বিনিয়োগ পরামর্শ?', 'না। এগুলো দেওয়া সূত্র আর অনুমানের ভিত্তিতে আনুমানিক হিসেব। সিদ্ধান্তের আগে সরকারি উৎস বা যোগ্য পরামর্শদাতার সঙ্গে মিলিয়ে নিন।'),
        ('ভুল কীভাবে জানাব?', f'পাতার লিংক আর ভুলটা লিখে {MAIL}-এ ইমেল করুন। নিশ্চিত হলে আমরা ঠিক করে পাতার তারিখ আপডেট করি।'),
        ('কার্ডে লেখা নাম কি আপনারা সেভ করেন?', 'না। কার্ড আপনার ব্রাউজারেই তৈরি হয় আর আপনি যা লেখেন তা আপলোড হয় না।')]),
}

if __name__ == '__main__':
    for lang in ALL:
        t = T[lang]
        page(dict(lang=lang, alternates=ALL, slug='editorial-policy', title=t['title'], description=t['desc'],
                  app_name=t['h1'], h1=t['h1'], crumb=t['crumb'], tagline=t['tag'], basis='Nivesguru',
                  form='', result='', script='', app_html='<div></div>', content=t['body'], faqs=t['faqs'],
                  image=SITE + 'res/meta/editorial-policy.png'))
        drop_webapp(lang, 'editorial-policy')
        print('built', lang, 'editorial-policy')
