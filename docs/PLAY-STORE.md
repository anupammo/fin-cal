# Google Play: data safety answers and store listing (drafts)

Drafts for launch checklist items g3 and g4. The Android app is the website in a Trusted Web Activity,
so everything below has to match `privacy-policy.html` and what the site actually does. Re-check both
before submitting, and again whenever analytics or ads change.

## g3 · Data safety form

What the app does with data today:

| Data | Where it goes | Play answer |
|---|---|---|
| Everything typed into the Money Hub and the calculators (income, spends, policies, loans, goals, family names) | Stays on the phone (browser storage). Never sent to Nivesguru or anyone else. | **Not collected.** Play counts data as collected only when it leaves the device. |
| Pages viewed, buttons used (Google Analytics 4, including Money Hub events such as `hub_daily_checkin`) | Google | **Collected · App activity → App interactions.** Purpose: Analytics. Not shared. |
| Approximate location from the IP address (Google Analytics) | Google | **Collected · Location → Approximate location.** Purpose: Analytics. |
| Cookie / device identifiers used by Google Analytics and AdSense | Google | **Collected · Device or other IDs.** Purposes: Analytics, Advertising or marketing. **Shared** with Google for advertising. |
| Crash logs, diagnostics | Not collected by us | No |
| Name, email, phone, account login | Nothing asked for, no sign-in | No |
| Financial info (Play category) | Typed in, but stays on the device | No (see the first row) |

Other answers:

- **Is all collected data encrypted in transit?** Yes (the whole site is HTTPS only).
- **Can users ask for their data to be deleted?** Yes. Money Hub data: Rewards tab → *Delete all data*, or clear the
  app's storage. Analytics/advertising data: Google's own controls (Ads Settings, Analytics opt-out), as the
  privacy policy says.
- **Is data collection required or optional?** Analytics and ads load for every visitor, so mark them required,
  unless a consent banner is added later. If one is added, update these answers.
- **Independent security review:** No.

Financial features declaration (Play Console → App content → Financial features):

- Nivesguru offers calculators and a personal budgeting/planning tool. It does **not** lend money, arrange
  loans, take payments, hold money, trade securities or crypto, or give personalised investment advice.
- In the form, pick only the option for personal finance or budgeting tools if the current form lists one; otherwise
  declare that the app provides no regulated financial services. The form's options change, so read them on
  the day you submit.

Before submitting, verify (needs a person with Play Console and AdSense access):

1. **Ads inside the app.** Read Google's current AdSense and Play policies on showing web ads inside a Trusted Web
   Activity. If AdSense ads are not allowed in the app, hide ad slots when the page runs as the app (for example when
   `document.referrer` starts with `android-app://`) and declare "No ads" instead.
2. The privacy policy URL in the listing is `https://nivesguru.in/privacy-policy`.
3. The answers above still match what the privacy policy's "In plain words" section says.

## g4 · Store listing

Limits: title 30 characters, short description 80, full description 4,000.

### English

- **Title:** Nivesguru: Family Money Hub
- **Short description:** Family money score, savings plan & 55+ calculators. Free, private, no sign-up.
- **Full description:**

> Nivesguru helps Indian families get their money in order — in English, Hindi or Bengali.
>
> FAMILY MONEY HUB
> • A money health score out of 100, from six things planners check first: savings rate, emergency fund, debt, life cover, health cover and investing.
> • A step-by-step plan in the right order: protection first, then costly debt, then growth and every family member's goals.
> • Six planning tools built on your numbers: emergency fund, regular income, retirement, portfolio check, investment pyramid, lifestyle and goals.
> • Daily habits with XP, streaks and badges, plus reminders for premiums, EMIs and FD maturities.
> • A monthly report card image you can share with family on WhatsApp. It shows scores and percentages, never your amounts.
>
> 55+ CALCULATORS
> Income tax (new and old regime), 80C planner, SIP, step-up SIP, goal SIP (how much for ₹1 crore?), PPF, Sukanya Samriddhi, NSC, KVP, SCSS, Post Office MIS, RD and TD, FD and RD for major banks, home loan EMI, EPF, HRA, gratuity, salary, GST, CAGR, XIRR and more. Small-savings rates show the date they were last checked.
>
> PRIVATE BY DESIGN
> No sign-up. Everything you type stays on your phone. Download a backup any time, or delete it all in one tap. Never enter account numbers, passwords, PINs or OTPs — Nivesguru never asks for them.
>
> Educational guidance only, not personalised investment advice.

### हिंदी

- **Title:** Nivesguru: फ़ैमिली मनी हब
- **Short description:** परिवार का मनी स्कोर, बचत प्लान और 55+ कैलकुलेटर। मुफ़्त, प्राइवेट, बिना साइन-अप।
- **Full description:**

> Nivesguru भारतीय परिवारों को पैसों का हिसाब ठीक करने में मदद करता है — हिंदी, अंग्रेज़ी या बांग्ला में।
>
> फ़ैमिली मनी हब
> • 100 में से मनी हेल्थ स्कोर: बचत दर, इमरजेंसी फ़ंड, कर्ज़, लाइफ़ कवर, हेल्थ कवर और निवेश की आदत।
> • सही क्रम में कदम-दर-कदम प्लान: पहले सुरक्षा, फिर महँगा कर्ज़, फिर बढ़त और परिवार के हर सदस्य के लक्ष्य।
> • आपके आँकड़ों पर बने छह टूल: इमरजेंसी फ़ंड, नियमित आय, रिटायरमेंट, पोर्टफ़ोलियो जाँच, निवेश पिरामिड, लाइफ़स्टाइल और लक्ष्य।
> • XP, स्ट्रीक और बैज वाली रोज़ की आदतें, और प्रीमियम, EMI व FD मैच्योरिटी की याद-दिहानी।
> • WhatsApp पर परिवार से शेयर करने लायक मासिक रिपोर्ट कार्ड — इसमें स्कोर और प्रतिशत होते हैं, आपकी रक़में कभी नहीं।
>
> 55+ कैलकुलेटर
> इनकम टैक्स (नई और पुरानी व्यवस्था), 80C प्लानर, SIP, स्टेप-अप SIP, गोल SIP (₹1 करोड़ के लिए कितनी?), PPF, सुकन्या समृद्धि, NSC, KVP, SCSS, पोस्ट ऑफिस MIS, RD और TD, बड़े बैंकों के FD-RD, होम लोन EMI, EPF, HRA, ग्रेच्युटी, सैलरी, GST, CAGR, XIRR और भी बहुत कुछ। छोटी बचत योजनाओं की दरों के साथ आख़िरी बार जाँचने की तारीख़ भी दिखती है।
>
> पूरी तरह प्राइवेट
> साइन-अप नहीं। आप जो भी लिखते हैं, वह आपके फ़ोन में ही रहता है। कभी भी बैकअप डाउनलोड करें या एक टैप में सब मिटा दें। खाता नंबर, पासवर्ड, PIN या OTP कभी न डालें — Nivesguru ये कभी नहीं माँगता।
>
> सिर्फ़ जानकारी के लिए, निजी निवेश सलाह नहीं।

### বাংলা

- **Title:** Nivesguru: ফ্যামিলি মানি হাব
- **Short description:** পরিবারের মানি স্কোর, সঞ্চয়ের প্ল্যান ও 55+ ক্যালকুলেটর। বিনামূল্যে, প্রাইভেট।
- **Full description:**

> Nivesguru ভারতীয় পরিবারকে টাকা-পয়সার হিসাব গুছিয়ে নিতে সাহায্য করে — বাংলা, হিন্দি বা ইংরেজিতে।
>
> ফ্যামিলি মানি হাব
> • 100-এর মধ্যে মানি হেলথ স্কোর: সঞ্চয়ের হার, ইমার্জেন্সি ফান্ড, ঋণ, লাইফ কভার, হেলথ কভার আর বিনিয়োগের অভ্যাস।
> • ঠিক ক্রমে ধাপে ধাপে প্ল্যান: আগে সুরক্ষা, তারপর দামি ঋণ, তারপর বৃদ্ধি আর পরিবারের প্রত্যেকের লক্ষ্য।
> • আপনার সংখ্যা দিয়ে তৈরি ছ'টি টুল: ইমার্জেন্সি ফান্ড, নিয়মিত আয়, অবসর, পোর্টফোলিও যাচাই, বিনিয়োগ পিরামিড, লাইফস্টাইল ও লক্ষ্য।
> • XP, স্ট্রিক আর ব্যাজ সহ রোজের অভ্যাস, আর প্রিমিয়াম, EMI ও FD ম্যাচিওরিটির রিমাইন্ডার।
> • WhatsApp-এ পরিবারের সঙ্গে শেয়ার করার মতো মাসিক রিপোর্ট কার্ড — তাতে স্কোর আর শতাংশ থাকে, আপনার টাকার অঙ্ক কখনো নয়।
>
> 55+ ক্যালকুলেটর
> ইনকাম ট্যাক্স (নতুন ও পুরোনো ব্যবস্থা), 80C প্ল্যানার, SIP, স্টেপ-আপ SIP, গোল SIP (₹1 কোটির জন্য কত?), PPF, সুকন্যা সমৃদ্ধি, NSC, KVP, SCSS, পোস্ট অফিস MIS, RD ও TD, বড় ব্যাংকের FD-RD, হোম লোন EMI, EPF, HRA, গ্র্যাচুইটি, স্যালারি, GST, CAGR, XIRR আর আরও অনেক। ছোট সঞ্চয় প্রকল্পের সুদের হারের পাশে শেষবার যাচাইয়ের তারিখও থাকে।
>
> পুরোপুরি প্রাইভেট
> সাইন-আপ নেই। আপনি যা লেখেন তা আপনার ফোনেই থাকে। যখন খুশি ব্যাকআপ ডাউনলোড করুন বা এক ট্যাপে সব মুছে দিন। অ্যাকাউন্ট নম্বর, পাসওয়ার্ড, PIN বা OTP কখনো দেবেন না — Nivesguru এগুলো কখনো চায় না।
>
> শুধু তথ্যের জন্য, ব্যক্তিগত বিনিয়োগ পরামর্শ নয়।

### Screenshots (phone, 1080 × 1920 or 1080 × 2400; take each in all three languages)

1. Health tab: the score ring and six pillars. Caption: "Know your family's money health in 2 minutes"
2. Plan tab with the first three steps. Caption: "A step-by-step plan in the right order"
3. Tools → Retirement planner. Caption: "Will your money last? See the gap and the fix"
4. Tools → Lifestyle & goals with two goals. Caption: "The SIP every family goal needs"
5. Today tab: habits, streak and daily budget. Caption: "Small daily habits, real rewards"
6. The monthly report card image. Caption: "Share your progress, not your numbers"
7. Income tax calculator result. Caption: "New vs old tax regime in seconds" (Bengali has no income tax page, so bn slide 7 shows the PPF calculator: "PPF, FD, SSY: সব হিসাব বাংলায়")
8. Goal SIP calculator with the ₹1 crore preset. Caption: "How much SIP for ₹1 crore?"

Use a made-up family (for example the Sharma family in the test data) for every screenshot. No real names or amounts.

**Done:** all 24 screenshots (8 slides × en/hi/bn, 1080 × 1920 JPEG) are in `docs/screenshots/play/`. To regenerate after a UI change, serve the site locally (`npx serve -l 8098 -n .`) and run `node scripts/play-screenshots.cjs`.

### 30-second video (storyboard)

| Time | Shot | Voice-over / caption |
|---|---|---|
| 0–4 s | Open the app, family wizard | "How healthy is your family's money?" |
| 4–10 s | Add 3 members, income, spends; score animates to 62 | "Answer a few questions. Get your score out of 100." |
| 10–16 s | Plan tab, tick "emergency fund" step, confetti | "Follow the plan, one step at a time." |
| 16–22 s | Tools → Goals, then the goal SIP calculator | "See the SIP every goal needs." |
| 22–27 s | Share report card to WhatsApp | "Share progress with family — never your amounts." |
| 27–30 s | Logo, "Free · Private · हिंदी · বাংলা" | "Nivesguru. Free and private." |

**Done:** silent 26-second demo videos with burned-in captions, 1080 × 1920, in `docs/video/demo-{en,hi,bn}.mp4`, recorded from the real hub with a made-up family. Play Store takes the promo video as a YouTube link, so upload them to YouTube (unlisted is fine). Add the voice-over from `docs/LAUNCH-COMMS.md` if wanted. To remake them after a UI change, serve the site locally (`npx serve -l 8098 -n .`) and run `node scripts/play-video.cjs`.

### Keywords to use naturally in the description

family budget, money manager, expense tracker, savings plan, SIP calculator, income tax calculator, PPF calculator,
Sukanya Samriddhi, emergency fund, retirement planner, goal planner, पैसे का हिसाब, बजट, বাজেট.
