"""Goal SIP calculator (reverse SIP): the monthly SIP needed to reach a target by a date.
One builder for English, Hindi and Bengali; p_goal_hi.py and p_goal_bn.py call make('hi') / make('bn').
Uses the same end-of-month SIP maths as the Money Hub (hub-tools.js fvMonthly), so both show the same SIP.
Reads ?target=&years=&infl=&ret=&have=&step= so the Money Hub can open a goal here already filled in."""
from base import field

T = {
    'en': dict(
        target='Goal amount (today\'s cost)', years='Years to goal', infl='Price rise for this goal (yearly)',
        ret='Expected return (yearly)', have='Already saved for this goal', step='Raise the SIP every year by',
        yrs='years', presets='Quick start', p1='₹1 crore', p2='Child\'s education', p3='Retirement corpus', p4='Home down payment',
        res='Monthly SIP you need', sipflat='Same SIP every month', sipstep='Starting SIP with yearly raise',
        future='Goal amount on the day', lump='Or invest once today', covered='Your savings will cover',
        tbl='Year-by-year path (same SIP every month)', th=('Year', 'Invested', 'Value', 'Goal reached'),
        note_ok='Your savings already cover this goal. Keep them invested and review once a year.',
        note='At {ret}% a year, {sip} a month for {yrs} years grows to about {fv}.',
        note_step=' If you raise the SIP by {step}% each year, you can start at {sipstep} instead.',
        hub='Track this goal in the free <a href="/money-hub#tools/lifestyle">Family Money Hub</a> — it shows the SIP for every family goal together.',
    ),
    'hi': dict(
        target='लक्ष्य की रक़म (आज की क़ीमत)', years='लक्ष्य में कितने साल', infl='इस लक्ष्य की क़ीमत हर साल कितनी बढ़ेगी',
        ret='अनुमानित रिटर्न (सालाना)', have='इस लक्ष्य के लिए अब तक की बचत', step='SIP हर साल कितनी बढ़ाएँगे',
        yrs='साल', presets='झटपट शुरू करें', p1='₹1 करोड़', p2='बच्चे की पढ़ाई', p3='रिटायरमेंट फ़ंड', p4='घर का डाउन पेमेंट',
        res='हर महीने कितनी SIP चाहिए', sipflat='हर महीने एक जैसी SIP', sipstep='हर साल बढ़ाने पर शुरुआती SIP',
        future='उस दिन लक्ष्य की रक़म', lump='या आज एक बार में निवेश करें', covered='आपकी बचत से पूरा होगा',
        tbl='साल-दर-साल (हर महीने एक जैसी SIP)', th=('साल', 'कुल निवेश', 'वैल्यू', 'लक्ष्य पूरा'),
        note_ok='आपकी बचत से यह लक्ष्य पहले ही पूरा हो जाएगा। पैसा निवेश में रहने दें और साल में एक बार देख लें।',
        note='{ret}% सालाना रिटर्न पर {yrs} साल तक हर महीने {sip} बढ़कर करीब {fv} हो जाते हैं।',
        note_step=' अगर हर साल SIP {step}% बढ़ाएँ, तो शुरुआत {sipstep} से कर सकते हैं।',
        hub='इस लक्ष्य को मुफ़्त <a href="/hi/money-hub#tools/lifestyle">फ़ैमिली मनी हब</a> में ट्रैक करें — वहाँ परिवार के हर लक्ष्य की SIP एक साथ दिखती है।',
    ),
    'bn': dict(
        target='লক্ষ্যের অঙ্ক (আজকের দামে)', years='লক্ষ্যে পৌঁছতে কত বছর', infl='এই লক্ষ্যের খরচ বছরে কত বাড়বে',
        ret='আনুমানিক রিটার্ন (বার্ষিক)', have='এই লক্ষ্যের জন্য এখন পর্যন্ত সঞ্চয়', step='প্রতি বছর SIP কত বাড়াবেন',
        yrs='বছর', presets='চটজলদি শুরু', p1='₹1 কোটি', p2='সন্তানের পড়াশোনা', p3='অবসরের তহবিল', p4='বাড়ির ডাউন পেমেন্ট',
        res='প্রতি মাসে কত SIP লাগবে', sipflat='প্রতি মাসে একই SIP', sipstep='প্রতি বছর বাড়ালে শুরুর SIP',
        future='সেই দিন লক্ষ্যের অঙ্ক', lump='অথবা আজ একবারে বিনিয়োগ', covered='আপনার সঞ্চয় থেকে মিটবে',
        tbl='বছর অনুযায়ী (প্রতি মাসে একই SIP)', th=('বছর', 'মোট বিনিয়োগ', 'মূল্য', 'লক্ষ্য পূরণ'),
        note_ok='আপনার সঞ্চয়েই এই লক্ষ্য পূরণ হয়ে যাবে। টাকা বিনিয়োগে রাখুন আর বছরে একবার দেখে নিন।',
        note='বছরে {ret}% রিটার্নে {yrs} বছর ধরে প্রতি মাসে {sip} বেড়ে প্রায় {fv} হয়।',
        note_step=' প্রতি বছর SIP {step}% বাড়ালে শুরু করতে পারেন {sipstep} দিয়ে।',
        hub='এই লক্ষ্য বিনামূল্যের <a href="/bn/money-hub#tools/lifestyle">ফ্যামিলি মানি হাব</a>-এ ট্র্যাক করুন — সেখানে পরিবারের সব লক্ষ্যের SIP একসঙ্গে দেখা যায়।',
    ),
}

CONTENT = {
    'en': '''                    <h2>How much SIP do I need for my goal?</h2>
                    <p>Most SIP calculators tell you what a SIP will grow to. This one works backwards: you enter the
                        goal — a sum like ₹1 crore, your child's college fees or a retirement corpus — and the year you
                        need it, and it tells you the <b>monthly SIP that gets you there</b>. It also adds the price rise
                        for the goal, counts what you have already saved, and shows a smaller starting SIP if you raise it every year.</p>

                    <h2>How the calculation works</h2>
                    <ol>
                        <li><b>Goal on the day</b> = today's cost × (1 + price rise)<sup>years</sup>.</li>
                        <li><b>Savings on the day</b> = what you have saved × (1 + return/12)<sup>months</sup>.</li>
                        <li><b>Gap</b> = goal on the day − savings on the day.</li>
                        <li><b>Monthly SIP</b> = gap × (r/12) ÷ [(1 + r/12)<sup>months</sup> − 1], with each SIP paid at the end of the month.</li>
                    </ol>
                    <p class="ng-formula">SIP = Gap × i ÷ ((1 + i)<sup>n</sup> − 1), where i = yearly return ÷ 12 and n = months</p>

                    <h2>Examples</h2>
                    <ul>
                        <li><b>₹1 crore in 15 years</b> at 12% a year needs about <b>₹20,000 a month</b>. In 20 years it is about ₹10,000.</li>
                        <li><b>Child's education:</b> a course costing ₹25 lakh today, needed in 15 years with fees rising 8% a year,
                            will cost about ₹79 lakh then — about <b>₹16,000 a month</b> at 12%.</li>
                        <li><b>Retirement corpus:</b> ₹2 crore in today's money, 25 years away at 6% inflation, is about ₹8.6 crore then —
                            about <b>₹46,000 a month</b> at 12%, or about ₹20,000 to start if you raise it 10% every year.</li>
                    </ul>

                    <h2>Choosing the return</h2>
                    <ul>
                        <li>Up to 3 years away: around 7% (RD, FD or a short-term debt fund). Do not use equity for money you need soon.</li>
                        <li>3 to 7 years: around 9% (hybrid fund plus PPF or RD).</li>
                        <li>More than 7 years: 10–12% for a diversified equity or index fund. Returns are not guaranteed.</li>
                    </ul>
                    <p>As the goal comes within 2–3 years, move the money gradually to safer options so a market fall
                        just before the date does not hurt.</p>

                    <h2>Related calculators</h2>
                    <p><a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a> ·
                        <a href="step-up-sip-calculator">Step-up SIP calculator</a> · <a href="retirement-calculator">Retirement calculator</a> ·
                        <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi calculator</a> · <a href="inflation-calculator-india">Inflation calculator</a></p>
''',
    'hi': '''                    <h2>अपने लक्ष्य के लिए कितनी SIP चाहिए?</h2>
                    <p>ज़्यादातर SIP कैलकुलेटर बताते हैं कि SIP बढ़कर कितनी होगी। यह कैलकुलेटर उल्टा चलता है: आप लक्ष्य डालें —
                        ₹1 करोड़, बच्चे की कॉलेज फ़ीस या रिटायरमेंट फ़ंड — और कब चाहिए, और यह बताता है कि <b>हर महीने कितनी SIP</b> से
                        वहाँ पहुँचेंगे। यह लक्ष्य की बढ़ती क़ीमत जोड़ता है, अब तक की बचत गिनता है, और हर साल SIP बढ़ाने पर कम शुरुआती SIP भी दिखाता है।</p>

                    <h2>हिसाब कैसे होता है</h2>
                    <ol>
                        <li><b>उस दिन लक्ष्य</b> = आज की क़ीमत × (1 + क़ीमत बढ़ने की दर)<sup>साल</sup>।</li>
                        <li><b>उस दिन बचत</b> = अब तक की बचत × (1 + रिटर्न/12)<sup>महीने</sup>।</li>
                        <li><b>कमी</b> = उस दिन लक्ष्य − उस दिन बचत।</li>
                        <li><b>मासिक SIP</b> = कमी × (r/12) ÷ [(1 + r/12)<sup>महीने</sup> − 1], हर SIP महीने के आख़िर में।</li>
                    </ol>
                    <p class="ng-formula">SIP = कमी × i ÷ ((1 + i)<sup>n</sup> − 1), जहाँ i = सालाना रिटर्न ÷ 12 और n = महीने</p>

                    <h2>उदाहरण</h2>
                    <ul>
                        <li><b>15 साल में ₹1 करोड़</b> के लिए 12% सालाना पर करीब <b>₹20,000 महीना</b> चाहिए। 20 साल में करीब ₹10,000।</li>
                        <li><b>बच्चे की पढ़ाई:</b> आज ₹25 लाख का कोर्स, 15 साल बाद, फ़ीस 8% सालाना बढ़े तो तब करीब ₹79 लाख का होगा —
                            12% पर करीब <b>₹16,000 महीना</b>।</li>
                        <li><b>रिटायरमेंट फ़ंड:</b> आज के ₹2 करोड़, 25 साल बाद 6% महँगाई पर करीब ₹8.6 करोड़ — 12% पर करीब
                            <b>₹46,000 महीना</b>, या हर साल 10% बढ़ाएँ तो शुरुआत करीब ₹20,000 से।</li>
                    </ul>

                    <h2>रिटर्न कैसे चुनें</h2>
                    <ul>
                        <li>3 साल तक: करीब 7% (RD, FD या शॉर्ट-टर्म डेट फ़ंड)। जल्दी चाहिए पैसे के लिए इक्विटी न लें।</li>
                        <li>3 से 7 साल: करीब 9% (हाइब्रिड फ़ंड और PPF या RD)।</li>
                        <li>7 साल से ज़्यादा: डाइवर्सिफ़ाइड इक्विटी या इंडेक्स फ़ंड के लिए 10–12%। रिटर्न की गारंटी नहीं होती।</li>
                    </ul>
                    <p>जब लक्ष्य 2–3 साल दूर रह जाए, पैसा धीरे-धीरे सुरक्षित विकल्पों में ले जाएँ, ताकि ऐन वक़्त पर बाज़ार गिरने से नुकसान न हो।</p>

                    <h2>जुड़े हुए कैलकुलेटर</h2>
                    <p><a href="systematic-investment-plan-sip-return-calculator">SIP कैलकुलेटर</a> ·
                        <a href="step-up-sip-calculator">स्टेप-अप SIP कैलकुलेटर</a> · <a href="retirement-calculator">रिटायरमेंट कैलकुलेटर</a> ·
                        <a href="sukanya-samriddhi-yojana-ssy-calculator">सुकन्या समृद्धि कैलकुलेटर</a> · <a href="inflation-calculator-india">महँगाई कैलकुलेटर</a></p>
''',
    'bn': '''                    <h2>লক্ষ্যে পৌঁছতে কত টাকার SIP লাগবে?</h2>
                    <p>বেশিরভাগ SIP ক্যালকুলেটর বলে SIP বেড়ে কত হবে। এই ক্যালকুলেটর উল্টো দিক থেকে হিসাব করে: লক্ষ্য দিন —
                        ₹1 কোটি, সন্তানের কলেজের খরচ বা অবসরের তহবিল — আর কবে দরকার, তাহলে জানাবে <b>প্রতি মাসে কত SIP</b> করলে
                        সেখানে পৌঁছবেন। লক্ষ্যের বাড়তি দাম যোগ করে, এখন পর্যন্ত সঞ্চয় ধরে, আর প্রতি বছর SIP বাড়ালে কম শুরুর SIP-ও দেখায়।</p>

                    <h2>হিসাব কীভাবে হয়</h2>
                    <ol>
                        <li><b>সেই দিন লক্ষ্য</b> = আজকের দাম × (1 + দাম বাড়ার হার)<sup>বছর</sup>।</li>
                        <li><b>সেই দিন সঞ্চয়</b> = এখনকার সঞ্চয় × (1 + রিটার্ন/12)<sup>মাস</sup>।</li>
                        <li><b>ঘাটতি</b> = সেই দিন লক্ষ্য − সেই দিন সঞ্চয়।</li>
                        <li><b>মাসিক SIP</b> = ঘাটতি × (r/12) ÷ [(1 + r/12)<sup>মাস</sup> − 1], প্রতিটি SIP মাসের শেষে।</li>
                    </ol>
                    <p class="ng-formula">SIP = ঘাটতি × i ÷ ((1 + i)<sup>n</sup> − 1), যেখানে i = বার্ষিক রিটার্ন ÷ 12 আর n = মাস</p>

                    <h2>উদাহরণ</h2>
                    <ul>
                        <li><b>15 বছরে ₹1 কোটি</b>-র জন্য বছরে 12% হারে প্রায় <b>মাসে ₹20,000</b> লাগে। 20 বছরে প্রায় ₹10,000।</li>
                        <li><b>সন্তানের পড়াশোনা:</b> আজ ₹25 লাখের কোর্স, 15 বছর পরে, খরচ বছরে 8% বাড়লে তখন প্রায় ₹79 লাখ —
                            12% হারে প্রায় <b>মাসে ₹16,000</b>।</li>
                        <li><b>অবসরের তহবিল:</b> আজকের ₹2 কোটি, 25 বছর পরে 6% মূল্যবৃদ্ধিতে প্রায় ₹8.6 কোটি — 12% হারে প্রায়
                            <b>মাসে ₹46,000</b>, বা প্রতি বছর 10% বাড়ালে শুরু প্রায় ₹20,000 দিয়ে।</li>
                    </ul>

                    <h2>রিটার্ন কীভাবে বাছবেন</h2>
                    <ul>
                        <li>3 বছর পর্যন্ত: প্রায় 7% (RD, FD বা শর্ট-টার্ম ডেট ফান্ড)। শিগগির দরকার এমন টাকা ইক্যুইটিতে রাখবেন না।</li>
                        <li>3 থেকে 7 বছর: প্রায় 9% (হাইব্রিড ফান্ড আর PPF বা RD)।</li>
                        <li>7 বছরের বেশি: ডাইভারসিফায়েড ইক্যুইটি বা ইনডেক্স ফান্ডে 10–12%। রিটার্নের নিশ্চয়তা নেই।</li>
                    </ul>
                    <p>লক্ষ্য 2–3 বছর দূরে এলে টাকা ধীরে ধীরে নিরাপদ জায়গায় সরান, যাতে শেষ মুহূর্তে বাজার পড়লে ক্ষতি না হয়।</p>

                    <h2>সম্পর্কিত ক্যালকুলেটর</h2>
                    <p><a href="systematic-investment-plan-sip-return-calculator">SIP ক্যালকুলেটর</a> ·
                        <a href="step-up-sip-calculator">স্টেপ-আপ SIP ক্যালকুলেটর</a> · <a href="retirement-calculator">অবসর ক্যালকুলেটর</a> ·
                        <a href="sukanya-samriddhi-yojana-ssy-calculator">সুকন্যা সমৃদ্ধি ক্যালকুলেটর</a> · <a href="inflation-calculator-india">মূল্যবৃদ্ধি ক্যালকুলেটর</a></p>
''',
}

FAQS = {
    'en': [
        ('How much SIP do I need for ₹1 crore?',
         'At a 12% yearly return, about ₹20,000 a month for 15 years, ₹10,000 a month for 20 years or ₹2,900 a month for 30 years. Starting early matters more than the amount.'),
        ('Should I include inflation in my goal?',
         'Yes, for goals priced in today\'s money such as education, a home or retirement. Education costs in India have risen 8–10% a year; general prices about 5–6%. For a fixed sum like "₹1 crore", set the price rise to 0.'),
        ('What return should I assume?',
         'About 7% for goals up to 3 years away, 9% for 3–7 years and 10–12% for longer goals invested in equity funds. Market returns are not guaranteed, so review the plan once a year.'),
        ('What is the benefit of raising the SIP every year?',
         'You can start with a much smaller SIP and raise it as your income grows. A 10% yearly raise cuts the starting SIP by about half for a 20-year goal at 12%.'),
        ('Is this investment advice?',
         'No. It is a general calculator based on a constant return. Check the scheme details or speak to a SEBI-registered adviser before investing.'),
    ],
    'hi': [
        ('₹1 करोड़ के लिए कितनी SIP चाहिए?',
         '12% सालाना रिटर्न पर 15 साल के लिए करीब ₹20,000 महीना, 20 साल के लिए ₹10,000 और 30 साल के लिए करीब ₹2,900। रक़म से ज़्यादा ज़रूरी है जल्दी शुरू करना।'),
        ('क्या लक्ष्य में महँगाई जोड़नी चाहिए?',
         'हाँ, जब लक्ष्य आज की क़ीमत में हो, जैसे पढ़ाई, घर या रिटायरमेंट। भारत में पढ़ाई का ख़र्च हर साल 8–10% बढ़ा है, आम चीज़ें करीब 5–6%। "₹1 करोड़" जैसी तय रक़म के लिए क़ीमत बढ़ने की दर 0 रखें।'),
        ('कितना रिटर्न मानें?',
         '3 साल तक के लक्ष्य के लिए करीब 7%, 3–7 साल के लिए 9%, और लंबे लक्ष्यों के लिए इक्विटी फ़ंड में 10–12%। बाज़ार के रिटर्न की गारंटी नहीं होती, इसलिए साल में एक बार प्लान देख लें।'),
        ('हर साल SIP बढ़ाने का क्या फ़ायदा है?',
         'आप काफ़ी छोटी SIP से शुरू करके आय बढ़ने के साथ इसे बढ़ा सकते हैं। 20 साल के लक्ष्य में हर साल 10% बढ़ाने से 12% रिटर्न पर शुरुआती SIP करीब आधी रह जाती है।'),
        ('क्या यह निवेश सलाह है?',
         'नहीं। यह एक तय रिटर्न पर आधारित सामान्य कैलकुलेटर है। निवेश से पहले स्कीम की जानकारी देखें या SEBI-रजिस्टर्ड सलाहकार से बात करें।'),
    ],
    'bn': [
        ('₹1 কোটির জন্য কত SIP লাগবে?',
         'বছরে 12% রিটার্নে 15 বছরের জন্য প্রায় মাসে ₹20,000, 20 বছরের জন্য ₹10,000 আর 30 বছরের জন্য প্রায় ₹2,900। অঙ্কের চেয়ে বেশি জরুরি তাড়াতাড়ি শুরু করা।'),
        ('লক্ষ্যে কি মূল্যবৃদ্ধি ধরা উচিত?',
         'হ্যাঁ, যখন লক্ষ্য আজকের দামে ধরা — যেমন পড়াশোনা, বাড়ি বা অবসর। ভারতে পড়াশোনার খরচ বছরে 8–10% বেড়েছে, সাধারণ জিনিসের দাম প্রায় 5–6%। "₹1 কোটি"-র মতো নির্দিষ্ট অঙ্কের জন্য দাম বাড়ার হার 0 রাখুন।'),
        ('কত রিটার্ন ধরব?',
         '3 বছর পর্যন্ত লক্ষ্যের জন্য প্রায় 7%, 3–7 বছরের জন্য 9%, আর দীর্ঘ লক্ষ্যে ইক্যুইটি ফান্ডে 10–12%। বাজারের রিটার্নের নিশ্চয়তা নেই, তাই বছরে একবার প্ল্যান দেখে নিন।'),
        ('প্রতি বছর SIP বাড়ানোর সুবিধা কী?',
         'অনেক ছোট SIP দিয়ে শুরু করে আয় বাড়ার সঙ্গে সঙ্গে বাড়াতে পারেন। 20 বছরের লক্ষ্যে প্রতি বছর 10% বাড়ালে 12% রিটার্নে শুরুর SIP প্রায় অর্ধেক হয়ে যায়।'),
        ('এটা কি বিনিয়োগের পরামর্শ?',
         'না। এটি নির্দিষ্ট রিটার্ন ধরে একটি সাধারণ ক্যালকুলেটর। বিনিয়োগের আগে প্রকল্পের তথ্য দেখুন বা SEBI-নথিভুক্ত উপদেষ্টার সঙ্গে কথা বলুন।'),
    ],
}

META = {
    'en': dict(title='Goal SIP Calculator: SIP Needed for ₹1 Crore, Education, Retirement | Nivesguru',
               description='Find the monthly SIP you need for any goal — ₹1 crore, your child\'s education or a retirement corpus. Adds inflation, counts your savings and shows a step-up option.',
               app_name='Goal SIP Calculator', h1='Goal SIP Calculator (Reverse SIP)', crumb='Goal SIP Calculator',
               tagline='SIP needed for any goal · inflation and savings included · step-up option',
               basis='Illustrative; mutual fund returns are market-linked'),
    'hi': dict(title='गोल SIP कैलकुलेटर: ₹1 करोड़, पढ़ाई, रिटायरमेंट के लिए कितनी SIP | Nivesguru',
               description='किसी भी लक्ष्य के लिए हर महीने कितनी SIP चाहिए — ₹1 करोड़, बच्चे की पढ़ाई या रिटायरमेंट फ़ंड। महँगाई जोड़ता है, आपकी बचत गिनता है और स्टेप-अप विकल्प दिखाता है।',
               app_name='गोल SIP कैलकुलेटर', h1='गोल SIP कैलकुलेटर (रिवर्स SIP)', crumb='गोल SIP कैलकुलेटर',
               tagline='किसी भी लक्ष्य के लिए SIP · महँगाई और बचत शामिल · स्टेप-अप विकल्प',
               basis='उदाहरण के लिए; म्यूचुअल फ़ंड का रिटर्न बाज़ार पर निर्भर है'),
    'bn': dict(title='গোল SIP ক্যালকুলেটর: ₹1 কোটি, পড়াশোনা, অবসরের জন্য কত SIP | Nivesguru',
               description='যেকোনো লক্ষ্যের জন্য প্রতি মাসে কত SIP লাগবে — ₹1 কোটি, সন্তানের পড়াশোনা বা অবসরের তহবিল। মূল্যবৃদ্ধি যোগ করে, আপনার সঞ্চয় ধরে আর স্টেপ-আপ বিকল্প দেখায়।',
               app_name='গোল SIP ক্যালকুলেটর', h1='গোল SIP ক্যালকুলেটর (রিভার্স SIP)', crumb='গোল SIP ক্যালকুলেটর',
               tagline='যেকোনো লক্ষ্যের SIP · মূল্যবৃদ্ধি ও সঞ্চয় সহ · স্টেপ-আপ বিকল্প',
               basis='উদাহরণমাত্র; মিউচুয়াল ফান্ডের রিটার্ন বাজারের ওপর নির্ভর করে'),
}

SCRIPT = r'''        var TX = %(tx)s;
        var PRE = { p1: [10000000, 15, 0, 12, 0, 10], p2: [2500000, 15, 8, 12, 0, 10], p3: [20000000, 25, 6, 12, 0, 10], p4: [2000000, 5, 6, 9, 0, 0] };
        function setv(id, v) { var a = document.getElementById(id), b = document.getElementById(id + 'R'); if (a) a.value = v; if (b) b.value = v; }
        (function () {   // ?target=&years=&infl=&ret=&have=&step= (from the Money Hub)
            var q = new URLSearchParams(location.search);
            ['target', 'years', 'infl', 'ret', 'have', 'step'].forEach(function (k) { var v = parseFloat(q.get(k)); if (isFinite(v) && v >= 0) setv(k, v); });
        })();
        function fv(sip, i, years, step) {          // end-of-month SIP raised every year, as in the Money Hub
            var v = 0, m = sip;
            for (var y = 0; y < years; y++) { for (var k = 0; k < 12; k++) v = v * (1 + i) + m; m *= 1 + step; }
            return v;
        }
        function big(v) {   // the two small boxes are narrow on phones: ₹1.25 crore, not ₹1,25,00,000
            return v >= 1e7 ? '₹' + (v / 1e7).toFixed(2) + ' ' + TX.cr : v >= 1e5 ? '₹' + (v / 1e5).toFixed(2) + ' ' + TX.lakh : NG.inr(v);
        }
        function fill(s, o) { return s.replace(/\{(\w+)\}/g, function (x, k) { return o[k]; }); }
        function calc() {
            var target = NG.val('target'), yrs = Math.max(1, Math.round(NG.val('years'))), infl = NG.val('infl') / 100,
                r = NG.val('ret'), i = r / 1200, have = NG.val('have'), step = NG.val('step') / 100;
            var goal = target * Math.pow(1 + infl, yrs), haveF = have * Math.pow(1 + i, yrs * 12), gap = Math.max(0, goal - haveF);
            var flat = gap / fv(1, i, yrs, 0), up = gap / fv(1, i, yrs, step);
            var r100 = function (v) { return Math.ceil(v / 100) * 100; };   // rounded up to ₹100, as the Money Hub does
            NG.setText('sip', NG.inr(r100(flat))); NG.setText('sipstep', NG.inr(r100(up)));
            NG.setText('fut', big(goal)); NG.setText('lump', big(gap / Math.pow(1 + i, yrs * 12)));
            NG.setText('cov', Math.round(goal ? Math.min(1, haveF / goal) * 100 : 0) + '%%');
            document.getElementById('bar1').style.width = (goal ? Math.min(1, haveF / goal) * 100 : 0) + '%%';
            var o = { ret: r, sip: '<b>' + NG.inr(r100(flat)) + '</b>', yrs: yrs, fv: NG.inr(gap), step: Math.round(step * 100), sipstep: '<b>' + NG.inr(r100(up)) + '</b>' };
            NG.setHTML('note', gap ? fill(TX.note, o) + (step > 0 ? fill(TX.step, o) : '') : TX.ok);
            var html = '', v = haveF ? have : 0, inv = have, p = r100(flat);
            for (var y = 1; y <= yrs; y++) {
                for (var k = 0; k < 12; k++) { v = v * (1 + i) + p; inv += p; }
                var g = target * Math.pow(1 + infl, y);
                html += '<tr><td>' + y + '</td><td class="text-end">' + NG.inr(inv) + '</td><td class="text-end">' + NG.inr(v) + '</td><td class="text-end">' + Math.min(100, Math.round(v / goal * 100)) + '%%</td></tr>';
            }
            NG.setHTML('rows', html);
        }
        document.querySelectorAll('[data-preset]').forEach(function (b) {
            b.addEventListener('click', function () {
                var p = PRE[b.dataset.preset];['target', 'years', 'infl', 'ret', 'have', 'step'].forEach(function (k, n) { setv(k, p[n]); });
                document.querySelectorAll('[data-preset]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
                calc();
            });
        });
        NG.bind(calc);'''


def make(lang):
    import json
    t = T[lang]
    form = (f'''        <div class="mb-3"><div class="form-label">{t['presets']}</div><div class="d-flex flex-wrap gap-2">'''
            + ''.join(f'<button type="button" class="btn btn-outline-primary btn-sm rounded-pill" data-preset="{k}" aria-pressed="false">{t[k]}</button>' for k in ('p1', 'p2', 'p3', 'p4'))
            + '</div></div>\n'
            + field('target', t['target'], 10000000, 100000, 100000000, 100000)
            + field('years', t['years'], 15, 1, 40, 1, prefix='', suffix=t['yrs'])
            + field('infl', t['infl'], 0, 0, 15, 0.5, prefix='', suffix='%')
            + field('ret', t['ret'], 12, 1, 20, 0.5, prefix='', suffix='%')
            + field('have', t['have'], 0, 0, 50000000, 50000)
            + field('step', t['step'], 10, 0, 25, 1, prefix='', suffix='%'))
    th = ''.join(f'<th{" class=\"text-end\"" if n else ""}>{x}</th>' for n, x in enumerate(t['th']))
    result = f'''                                <h2 class="h5 mb-3">{t['res']}</h2>
                                <div class="ng-kpi mb-3"><small>{t['sipflat']}</small><span class="ng-big" id="sip">–</span></div>
                                <div class="row g-2 mb-3">
                                    <div class="col-6"><div class="ng-kpi"><small>{t['sipstep']}</small><b id="sipstep">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{t['future']}</small><b id="fut">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{t['lump']}</small><b id="lump">–</b></div></div>
                                    <div class="col-6"><div class="ng-kpi"><small>{t['covered']}</small><b id="cov">–</b></div></div>
                                </div>
                                <div class="ng-bar mb-3"><span id="bar1" style="background:#138808"></span></div>
                                <p id="note" class="mb-3"></p>
                                <p class="small mb-3">{t['hub']}</p>
                                <details><summary class="fw-semibold">{t['tbl']}</summary>
                                    <div class="table-responsive mt-2" style="max-height:320px"><table class="table table-sm ng-table">
                                        <thead><tr>{th}</tr></thead>
                                        <tbody id="rows"></tbody></table></div>
                                </details>'''
    units = {'en': ('lakh', 'crore'), 'hi': ('लाख', 'करोड़'), 'bn': ('লাখ', 'কোটি')}[lang]
    tx = json.dumps({'note': t['note'], 'step': t['note_step'], 'ok': t['note_ok'], 'lakh': units[0], 'cr': units[1]}, ensure_ascii=False)
    page = dict(slug='goal-sip-calculator', form=form, result=result, script=SCRIPT % {'tx': tx},
                content=CONTENT[lang], faqs=FAQS[lang], alternates=['en', 'hi', 'bn'], **META[lang])
    if lang != 'en':
        page['lang'] = lang
    return page


PAGE = make('en')
