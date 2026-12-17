# Nivesguru Family Money Hub — Product Roadmap

_Last updated: 11 December 2026_

## 1. Vision

Become the app Indian families open **every day** to run their money together. It should feel as simple
as a habit tracker and as trustworthy as a planner, and work in English, हिंदी and বাংলা.

The calculators bring people in from search. The Money Hub gives them a reason to come back daily, and
returning, engaged users are what rebuild traffic (the target is back to 8.5K+ visits a day) and AdSense revenue.

## 2. What shipped in v1 (December 2026, PWA)

| Area | What it does |
|---|---|
| Family profile | Members with relation, age and monthly income; household spending in 9 categories; EMIs and costly debt; savings, investments and insurance |
| Money health score | Score out of 100 from six weighted pillars: savings rate 20, emergency fund 20, debt 15, life cover 15, health cover 15, investing 15 |
| Step-by-step plan | Ordered milestones: protect → clear debt → grow → goals for each member (SSY, education, parents' income, retirement), each with why/how, progress and a calculator link |
| Daily habits | 6 daily check-ins with XP, perfect-day bonus, streaks and best streak |
| Spend logger | Quick add by category and member; daily budget derived from the monthly plan; over-budget nudges |
| Rewards | 8 levels (Saver Seed → Legend), 16 badges, confetti and toasts, tip of the day (30 tips) |
| Reminders | Daily notification at the chosen hour (in-page timer, plus Periodic Background Sync on installed Chrome/Android); a tap opens Today |
| Privacy | 100% on-device (localStorage + IndexedDB), backup/restore JSON, delete all |
| Design | 3D-style vector icon set, glassy tab bar, dark mode, phone bottom navigation, reduced-motion support |
| Distribution | Navbar link on all 157 pages, homepage banner, PWA shortcut "Daily money check-in", sitemap |

**Known v1 limits:** no account, so no sync across devices or between family members. Reminders only fire
while the browser can run (no server push). English-only UI.

## 3. Competitive landscape

| App | Strength | Gap we exploit |
|---|---|---|
| ET Money / Groww / Paytm Money / Zerodha Coin | Investing and mutual-fund transactions | Individual, not family; transaction-first, not habit-first |
| INDmoney | Net-worth tracking across accounts | Complex for first-time savers; no daily engagement loop |
| Walnut / Axio / Money Manager-style trackers | SMS-based expense tracking | No plan or score; tracking without "what next" |
| CRED | Gamified rewards, strong brand | Rewards tied to credit cards and spending, not saving |
| Bank apps (YONO, iMobile) | Trust and money already there | Generic UX; no planning across the family |

**Positioning:** _"Your family's money coach: a daily 2-minute habit that grows your money health score."_
- **Family-first:** one plan for the household, goals for each member.
- **Habit-first:** streaks, XP and badges reward saving, not spending.
- **Private by default:** works without sign-up; data stays on the device until the user opts into sync.
- **Vernacular:** Hindi and Bengali, with plain-language explanations.
- **Unbiased:** no product pushing in v1–v2, so the advice can be trusted.

## 4. Roadmap

### Phase 1 — PWA MVP polish (Dec 2026 – Jan 2027)
- [x] v1 hub, score, plan, habits, badges, reminders, backup
- [ ] Hindi and Bengali UI for the hub (move UI strings into a per-language table)
- [ ] Monthly report card: score trend, spend vs budget, a shareable WhatsApp image (viral loop)
- [ ] Goal tracker: target amount, date and monthly SIP needed, linked to the SIP calculator
- [ ] "Ask the family" weekly money-talk prompts (deepens the family habit)
- [ ] Analytics events (GA4): onboarding complete, daily check-in, streak length, plan step done, reminder opt-in
- [ ] A/B test the homepage banner copy and placement

### Phase 2 — Accounts, sync and push (Feb – Apr 2027)
- [ ] Optional sign-in (Google / phone OTP); end-to-end-encrypted sync of the hub JSON
- [ ] **Family sharing:** invite a spouse or parent; a shared household plan and each person's own habits; a family streak
- [ ] Server push notifications (Web Push / FCM) at the user's hour, for streak protection and bill-due nudges
- [ ] Bill and EMI reminders, insurance renewal dates, 80C/80D deadlines (31 March), ITR due date
- [ ] Tech: serverless backend (e.g. Cloudflare Workers or Firebase), with data in India-region storage

### Phase 3 — Play Store launch (May – Jun 2027)
- [ ] Package the PWA as a Trusted Web Activity (Bubblewrap); Digital Asset Links on nivesguru.in
- [ ] Store listing in EN/HI/BN, screenshots, a 30-second video, ASO for "family budget", "money tracker", "savings app"
- [ ] Home-screen widget (streak + today's habits) via a native shell
- [ ] Launch campaign: finance creators on YouTube and Instagram in Hindi and Bengali; referral badge "Bring your family"

### Phase 4 — Smart insights (H2 2027)
- [ ] Optional SMS / Account Aggregator import (with RBI-licensed AA partners) for automatic expense logging
- [ ] Personalised tips that learn which nudges work for each family
- [ ] Seasonal challenges: "No-spend week", "Diwali savings sprint", "Tax-saving March"
- [ ] Leaderboards between friends' families (opt-in, share streaks and badges only, never amounts)

### Phase 5 — Native apps and monetisation at scale (2028)
- [ ] iOS app; native Android if TWA limits engagement
- [ ] Premium tier (see §6)

## 5. Engagement design: the daily loop

1. **Trigger:** a reminder at the user's chosen hour, or the streak flame on the home-screen shortcut.
2. **Action:** a 2-minute check-in: tick habits, log a spend, read the tip.
3. **Reward:** XP, a streak, a level-up or a badge, with confetti. Variable rewards (perfect-day bonus, surprise badges) keep it fresh.
4. **Investment:** each plan step done raises the health score, so progress is visible and worth protecting.

## 6. Monetisation

| Stage | Model |
|---|---|
| Now | AdSense on content pages (the hub keeps ads out of the core flow to protect trust) |
| Phase 2+ | Premium ₹49/month or ₹399/year: family sync for 6 members, monthly PDF reports, advanced goals, no ads |
| Phase 4+ | Clearly labelled, opt-in referrals (term and health insurance, savings accounts), only after the plan shows a gap, never pushed |

## 7. Success metrics

| Metric | 90-day target after launch |
|---|---|
| Onboarding completion (started → score shown) | ≥ 60% |
| D1 / D7 / D30 retention | 40% / 20% / 10% |
| DAU / MAU (stickiness) | ≥ 25% |
| Median streak among weekly users | ≥ 5 days |
| Reminder opt-in | ≥ 30% of onboarded users |
| Families with 2+ members | ≥ 50% |
| Site traffic | Back to 8.5K+ visits a day, with ≥ 15% returning users |

## 8. Compliance and trust

- **DPDP Act 2023:** v1 collects no personal data on servers. When accounts launch: clear consent, purpose
  limitation, data-deletion on request, India-region storage, and an updated privacy policy.
- **SEBI:** guidance stays generic and educational ("not investment advice"). No scheme-specific buy/sell
  recommendations unless a SEBI-registered investment adviser partner is onboarded.
- **IRDAI:** insurance referrals only through licensed web aggregators or brokers, with disclosure.
- **Accessibility:** WCAG 2.2 AA (keyboard, screen-reader labels, reduced motion, contrast in both themes).

## 9. Growth and feature backlog (added December 2026)

Effort: S = a day or less, M = a few days, L = a week or more. Ranked by impact on the 8.5K-visits-a-day goal and on earnings.

**Where we stand:** the big calculator sites (Groww, ET Money, ClearTax, BankBazaar, Moneycontrol) are English-first and
often funnel to a product. Apps (INDmoney, CRED, trackers) are individual, not family. Our edges: Hindi and Bengali,
no sign-up, nothing sold, and a family money habit. Our weak spot: about 45 calculators in English but about 30 in Hindi/Bengali.

### A. Traffic
| # | Item | Effort |
|---|---|---|
| 1 | Hindi/Bengali versions of English-only calculators: salary, HRA, EPF, gratuity, home loan EMI, retirement, step-up SIP, GST, TDS, capital gains, CAGR | S each |
| 2 | Programmatic "₹X for Y years" answer pages with a prefilled calculator (₹5,000 SIP for 20 years, ₹10 lakh loan EMI, ₹1 lakh SBI FD for 5 years) | M |
| 3 | Reverse goal calculators: SIP needed for ₹1 crore, child education fund, retirement corpus | S/M |
| 4 | New calculators: loan prepayment, rent vs buy, personal/home loan eligibility, car loan, NPS vs PPF vs ELSS | S each |
| 5 | Automated quarterly small-savings rate update + "new rates this quarter" page in 3 languages (roadmap agent) | S |
| 6 | "Share on WhatsApp": result as an image plus link | S |

### B. Better calculators
| # | Item | Effort |
|---|---|---|
| 7 | Compare mode: two scenarios side by side (FD vs PPF, 15 vs 20-year loan) | M |
| 8 | Monthly bank FD rate table (general and senior), with source and date | M |
| 9 | After-tax / after-inflation "real return" toggle | S |
| 10 | Save / print / PDF result summary | S |
| 11 | Voice input in Hindi/Bengali ("पाँच हज़ार महीना, दस साल") | M |
| 12 | Plain-language "what this means" card under each result | S |

### C. Money Hub
| # | Item | Effort |
|---|---|---|
| 13 | Hub UI in Hindi and Bengali | M |
| 14 | Money calendar: EMIs, insurance renewals, PPF/SSY deposits, 31 March 80C, advance tax, ITR due date | M |
| 15 | Family goal jars with SIP needed and progress | S/M |
| 16 | Festival and season challenges (Diwali/Durga Puja sprint, March tax week, no-spend week) | S |
| 17 | Monthly report card image (viral loop) | S |
| 18 | Track family schemes on-device (PPF, SSY, FD, RD): maturities and net worth | M |
| 19 | Elder mode: large text, vernacular default, one-tap pension/FD view | S |

### D. Earnings
| # | Item | Effort |
|---|---|---|
| 20 | Restore one in-content ad below each result and one in the FAQ area (many units are commented out) | S |
| 21 | Disclosed affiliate links (term/health insurance via licensed aggregators, demat, cards) only where the plan shows a need | M |
| 22 | Clearly labelled sponsored "best FD rates" slots | L |
| 23 | Premium hub (sync, family sharing, PDF reports) | L |

### E. Trust
| # | Item | Effort |
|---|---|---|
| 24 | "Last checked" date and source link next to every rate | S |
| 25 | Author and reviewer bylines with credentials on every calculator | S |
| 26 | Fix the English NSC example (uses 7% instead of 7.7%) | S |

**Next 4 weeks:** 1 → 3 and 6 → 20 → 13 → 5 and 26.

## 10. Immediate next steps

1. Watch Search Console and GA4 for `/money-hub` (indexing, onboarding funnel, returning users).
2. Translate the hub UI into Hindi and Bengali, then add `hi/money-hub` and `bn/money-hub`.
3. Build the shareable monthly report card (growth loop).
4. Decide the Phase 2 backend and start family sharing.
