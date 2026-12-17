app_html = '''                        <link rel="stylesheet" href="/assets/css/money-hub.css?v=6">
                        <div id="hub" class="hub" aria-live="off">
                            <noscript><div class="card hub-card hub-noscript">The Money Hub needs JavaScript. Please enable it to build your family plan.</div></noscript>
                            <div class="hub-loading">Loading your Money Hub…</div>
                        </div>'''

content = '''                    <h2>What is the Family Money Hub?</h2>
                    <p>The Money Hub is a free, private money coach for your whole family. You add the people you plan for, your
                        monthly income and spending, your savings and your insurance. In about two minutes you get a
                        <b>money health score out of 100</b>, a <b>step-by-step plan</b> in the right order, and a short list of
                        <b>daily money habits</b> that earn XP, keep a streak going and unlock badges.</p>

                    <h2>How the money health score works</h2>
                    <p>The score is made of six pillars that financial planners check first. Each pillar is scored from 0 to 100
                        and weighted:</p>
                    <ul>
                        <li><b>Savings rate (20%)</b> – share of family income left after spending and EMIs. 20–30% is healthy.</li>
                        <li><b>Emergency fund (20%)</b> – months of expenses you can cover from easy-access savings. Aim for 6.</li>
                        <li><b>Debt load (15%)</b> – EMIs as a share of income, under 30%, and no credit-card debt.</li>
                        <li><b>Life cover (15%)</b> – pure term insurance of about 10 times yearly income when someone depends on you.</li>
                        <li><b>Health cover (15%)</b> – a family floater of ₹10 lakh or more, including a super top-up.</li>
                        <li><b>Investing habit (15%)</b> – 15–20% of income invested every month through SIPs, PPF, NPS or EPF.</li>
                    </ul>
                    <p>80 and above is <i>Excellent</i>, 60–79 <i>Good</i>, 40–59 <i>Fair</i> and below 40 <i>Needs care</i>.
                        The fastest way to raise your score is to fix the weakest pillar first — the plan tab puts those steps at the top.</p>

                    <h2>Your step-by-step plan</h2>
                    <p>The plan follows the order most planners recommend in India: protect first (health insurance, emergency
                        fund, term cover), then clear costly debt, then grow (raise your savings rate, start SIPs, use tax
                        benefits) and finally plan goals for each family member — Sukanya Samriddhi for a young daughter, an
                        education fund for children, regular income for parents above 60 and a retirement target. Each step
                        explains why it matters, how to do it and links to the right calculator.</p>

                    <h2>A complete family money profile</h2>
                    <p>For sharper advice, add the details in the <b>Profile</b> tab, one item at a time:</p>
                    <ul>
                        <li><b>Bank &amp; savings</b> – savings and salary accounts, FDs, RDs and cash, and which of them count as your emergency fund.</li>
                        <li><b>Insurance</b> – health, term life, LIC/endowment and ULIP policies: who is covered, the cover, the premium and the next renewal date.</li>
                        <li><b>Loans &amp; EMIs</b> – home, car, personal and education loans and credit card dues, with interest rate and EMI date.</li>
                        <li><b>Investments</b> – mutual funds, stocks, EPF, PPF, NPS, gold, post office schemes and property.</li>
                    </ul>
                    <p>The hub then shows your savings breakdown, net worth and investment mix, and recommends next steps:
                        who in the family has no health cover, which costly loan to prepay first, which low-cover policies to review,
                        whether your equity share suits your age, and where nominees are missing. Premiums, EMIs and FD maturities due in the next
                        30 days appear on the Today screen. Each completed profile section earns XP and badges.
                        Never enter account numbers, policy numbers, passwords or OTPs — names and amounts are enough.</p>

                    <h2>Six planning tools built on your profile</h2>
                    <p>The <b>Tools</b> tab turns your profile into answers. Every tool starts with your own numbers, and you can
                        move the sliders to try "what if":</p>
                    <ul>
                        <li><b>Emergency fund</b> – the right size for your job type (4 months for a government job, 6 for private
                            salary, 9 if self-employed), how long it will take to build, and how to split it between a savings account,
                            a sweep-in FD and a liquid fund.</li>
                        <li><b>Recurring income</b> – all income streams in one view, how much is passive (rent, pension, interest),
                            and a freedom meter showing how much of your monthly needs it already covers.</li>
                        <li><b>Retirement planner</b> – the corpus you need with inflation, where your current savings and SIPs are
                            heading, until what age the money lasts, and the extra SIP (flat or stepped up 10% a year) that closes any gap.</li>
                        <li><b>Portfolio check</b> – your equity, debt and gold mix against the right mix for your age and comfort with
                            risk, with simple rebalancing steps and warnings about over-concentration.</li>
                        <li><b>Investment pyramid</b> – eight layers from emergency fund and insurance at the base to equity growth and
                            gold, showing which ones you have, which are missing and your investor stage.</li>
                        <li><b>Lifestyle &amp; goals</b> – whether you can afford a better lifestyle in a few years and still save 20%,
                            your net worth path with the "invest half of every raise" rule, and the monthly SIP each family goal needs.</li>
                    </ul>
                    <p>A two-minute <b>money personality quiz</b> (work type, comfort with risk and retirement age) tunes every tool to you.</p>

                    <h2>Smart notifications through the day</h2>
                    <p>Switch on notifications in the Rewards tab and the hub sends a few useful nudges — at most the number you choose,
                        never in your quiet hours: premiums and EMIs due in the next three days in the morning, how much you can still
                        spend in the afternoon, and your check-in and streak in the evening. It also tells you when a badge or the next
                        level is within reach, and gives one recommendation a day from your profile, such as your next pyramid layer,
                        your emergency-fund progress or a goal that needs a bigger SIP. Everything also appears under the bell in the app.</p>

                    <h2>Daily habits, streaks and rewards</h2>
                    <p>Money is built by small things done every day. Tick off a few habits — log your spending, stay within
                        today's budget, skip an impulse buy, read the money tip — to earn XP. Do at least one every day to keep
                        your streak alive, level up from <i>Saver Seed</i> to <i>Legend</i>, and collect badges for milestones
                        like a 7-day streak, a 3-month emergency fund or a score above 80. You can switch on a daily reminder at
                        the time that suits you.</p>

                    <h2>Your data stays on your device</h2>
                    <p>Nothing you type is sent to Nivesguru or anyone else. Your profile is saved only in this browser on this
                        device. Use <b>Download backup</b> in the Rewards tab to keep a copy or move to a new phone, and
                        <b>Delete all data</b> to clear it at any time. For the best experience, install Nivesguru as an app
                        from your browser menu.</p>

                    <h2>Related calculators</h2>
                    <p><a href="income-tax-calculator">Income tax calculator</a> · <a href="80c-tax-saving-calculator">80C tax-saving planner</a> ·
                        <a href="systematic-investment-plan-sip-return-calculator">SIP calculator</a> · <a href="retirement-calculator">Retirement calculator</a> ·
                        <a href="sukanya-samriddhi-yojana-ssy-calculator">Sukanya Samriddhi calculator</a> · <a href="home-loan-emi-calculator">Home loan EMI calculator</a></p>
'''

faqs = [
    ('Is the Money Hub free?',
     'Yes. The Money Hub is completely free, needs no sign-up and has no hidden charges.'),
    ("Is my family's financial data safe?",
     "Your data never leaves your device. It is stored only in your browser's local storage, is not uploaded to any server and can be deleted at any time from the Rewards tab."),
    ('Do I need to enter my bank account or policy numbers?',
     'No, and you should not. The Money Hub only needs the bank or insurer name, the type of account or policy and the amounts. Never type account numbers, card numbers, passwords, PINs or OTPs into any app or website you do not fully trust.'),
    ('What is a good family money health score?',
     'A score of 60 or more is good and 80 or more is excellent. Most families start between 40 and 60 because health insurance, the emergency fund or term cover is short. Fixing those first raises the score quickly.'),
    ('How much emergency fund does a family need?',
     'Keep at least 6 months of household expenses and EMIs in easy-access savings such as a savings account, sweep-in FD or liquid fund. Families with one earner or irregular income should aim for 9 to 12 months.'),
    ('How much term insurance should I buy?',
     'A common rule is about 10 times your yearly income, plus any outstanding loans, if someone depends on your income. Buy a pure term plan; endowment and money-back policies give far less cover for the same premium.'),
    ('Will I lose my streak and data if I change phones?',
     'Your data lives on the device you use. Download a backup from the Rewards tab and restore it on the new phone or browser to keep your streak, badges and plan.'),
    ('How does the retirement planner work out how much I need?',
     'It grows your monthly expenses at the inflation rate you choose (6% by default) until your retirement age, then works out the lump sum that can pay those expenses every year until age 85, assuming 7% returns after retirement. Pension or rent you will still receive is subtracted. It then projects your current investments and SIPs and shows the extra SIP needed to close any gap.'),
    ('What is the investment pyramid?',
     'A simple way to invest in the right order. The base is an emergency fund, health insurance, term cover and freedom from costly debt. Then come safe long-term savings like EPF, PPF and NPS, then equity funds for growth and a little gold. Risky bets like direct stocks or crypto sit at the top and are optional. Building from the bottom protects you from having to sell investments in a crisis.'),
    ('Will the Money Hub send me notifications?',
     'Only if you switch them on. You choose the evening check-in time, the maximum number per day, quiet hours and the topics. Notifications work best when Nivesguru is installed as an app; your phone decides how often the app can wake in the background, so every nudge also appears under the bell inside the app.'),
    ('Is this investment advice?',
     'No. The Money Hub gives general educational guidance based on common financial-planning rules. It is not personalised investment advice. Check product details or speak to a SEBI-registered adviser before investing.'),
]

PAGE = dict(
    alternates=['en', 'hi', 'bn'],
    slug='money-hub',
    title='Family Money Hub: Free Money Health Score & Daily Plan | Nivesguru',
    description='Get your family money health score, a step-by-step savings and insurance plan, and daily money habits with streaks and rewards. Free, private, no sign-up.',
    app_name='Family Money Hub',
    h1='Family Money Hub',
    crumb='Money Hub',
    tagline='Money health score · planning tools · smart notifications · daily habits, streaks & badges · private to your device',
    basis='Guidance based on common financial-planning rules; limits as applicable for FY 2026-27',
    image='https://nivesguru.in/res/meta/money-hub.png',
    app_html=app_html,
    scripts=['/assets/js/hub-icons.js?v=3', '/assets/js/hub-core.js?v=4', '/assets/js/hub-tools.js?v=4', '/assets/js/hub-i18n.js?v=2', '/assets/js/money-hub.js?v=6'],
    defer=True,
    script='',
    form='', result='', content=content, faqs=faqs,
)
