# Festival Wish Pages System: Handoff Blueprint

**What this is:** a complete, reusable specification for building a year-round festival wish calendar on any website. It covers the product, architecture, data, design, SEO, analytics, QA, yearly operations and a growth roadmap.

**How to use it:** attach this one file to a new project, or give it to a developer or AI coding agent, and say:
> "Implement the wish pages system from this handoff on this site, using this site's own design system, brand and products."

Everything needed is in this document. Section 14 is a step-by-step build checklist.

**Reference implementation:** nivesguru.in (Indian personal-finance calculators, English, Hindi and Bengali). The system was built there in December 2026, with 52 occasions × 3 languages = 156 pages plus 3 hubs. Examples in this file come from that build and are marked **[Ref]**. Replace them with the host site's details.

---

## Contents

1. Why wish pages work (the growth model)
2. What gets built (scope)
3. System architecture
4. Data model (occasion schema)
5. Content rules (writing standard)
6. Page anatomy and UX specification
7. Adapting to the host site's design system
8. The card maker (canvas) specification
9. SEO specification
10. Internal linking and site wiring
11. Analytics and measurement
12. Performance, accessibility, privacy
13. QA: automated validator + manual review
14. Build checklist for a new site (step by step)
15. Yearly operations runbook
16. Occasion calendar (India; adapt per market)
17. Growth roadmap: what to add next (industry standard)
18. KPIs and targets
19. Risks and guardrails
20. Appendix A: content brief template (for writers or AI)
21. Appendix B: code skeletons
22. Appendix C: [Ref] file map from the Nivesguru build

---

## 1. Why wish pages work (the growth model)

Festival wishes are among the highest-volume seasonal searches in India and many other markets ("diwali wishes", "happy new year wishes", "durga puja wishes in bengali"). They also spread naturally through WhatsApp.

The system turns that demand into brand traffic through **three loops**:

| Loop | Mechanism | Outcome |
|---|---|---|
| **Search loop** | One evergreen URL per occasion and language, refreshed yearly. Pages keep their ranking history and climb each season. | Organic sessions that recur every year |
| **Share loop** | Visitors copy a wish, share it on WhatsApp, or make a branded card with their name. Every card shows the brand and the page URL. | Free referral traffic and brand impressions in private chats |
| **Product loop** | Each page carries one useful, relevant tip linked to the site's product (a calculator, a shop category, an app feature). | Converts seasonal visitors into product users |

**Design principle:** a wish page should be the **best page on the internet for that occasion**. That means more original wishes, better organised, with a free personalised card, fast on a cheap phone, in the reader's language. Thin "100 wishes" lists don't hold rankings. Useful tools and freshness do.

---

## 2. What gets built (scope)

1. **One page per occasion per language**, e.g. `/diwali-wishes`, `/hi/diwali-wishes`, `/bn/diwali-wishes`.
2. **A hub** at `/wishes` (per language). It is a whole-year calendar grouped by month, with an "up next" strip that updates itself.
3. **A card maker** on every occasion page. It is a client-side canvas that renders a square (1080×1080) or story-size (1080×1920) branded card with the user's name, then lets them download it or share it with the native share sheet.
4. **Per-wish actions:** Copy, Use on card, Share to WhatsApp.
5. **A money/product tip block** per occasion, linked to the host site's product.
6. **FAQs** per occasion, with valid FAQPage schema.
7. **Share images** (1200×630) per page, for link previews.
8. **Tooling:** data files, a validator, a page generator, a wiring script (sitemap, search index, llms.txt, HTML sitemap), a share-image generator, and a yearly refresh guide.

**Out of scope for v1** (see Section 17): user accounts, uploads to a server, animated video cards, a CMS.

---

## 3. System architecture

The system is static-first. There is no backend, every page is pre-rendered HTML, and the card maker runs in the browser.

```
wishes_data/*.py | *.json      (occasion data: one file per part of the year)
        │
        ├── validate_wishes  ──► fails the build on content/format problems
        │
        ▼
generator (p_wishes)           (renders occasion pages + hubs from data, using the site's page template)
        │
        ▼
site post-processing pipeline  (applies the site's theme, header, nav, language menu, PWA tags, disclaimers)
        │
        ├── wire_wishes        ──► sitemap.xml, hreflang, site search index, llms.txt, HTML sitemap, share-image list
        ├── og_wishes          ──► /res/meta/<slug>.png share images (headless browser screenshot of an HTML template)
        ▼
static build / deploy           (any static host: GitHub Pages, Netlify, Vercel, S3+CDN)

Browser:  wish-card.js reads <script type="application/json" id="ng-wish-cfg"> → draws the canvas card
```

**Key decisions (keep them):**
- **Data separate from templates.** Content writers and translators edit data files only. Developers own the templates.
- **URLs never contain a year.** `/holi-wishes`, not `/holi-wishes-2027`. The year goes in the title and H1 and is refreshed each season, so the URL keeps its ranking.
- **One validator gate.** Nothing reaches the build without passing it.
- **Always run the full pipeline.** [Ref] In one release the generator was run alone and its output was published without the theme step. 129 pages lost the site header, search and dark mode until it was caught. The wiring now lives inside the main build script, and the docs say "never run the generator on its own".
- **Single cache-bust version for theme assets** across all pages, matching the service-worker precache. [Ref] Pages carried `?v=3` and `?v=4` while the service worker precached `v=4`. No page used the precached stylesheet, and many pages got stale scripts.

**Stack-agnostic mapping:**

| Concern | Static generator (Ref) | Next.js / Astro / Nuxt | WordPress |
|---|---|---|---|
| Data | Python modules | `content/wishes/*.json` or MDX collections | Custom post type "occasion" + ACF fields |
| Pages | Python → HTML | `getStaticPaths` per occasion × locale | Template `single-occasion.php` + Polylang/WPML |
| Validator | Python script in the build | Node script in CI / prebuild | WP-CLI command or pre-publish hook |
| Card maker | Vanilla JS file | Same file as a client component | Same file enqueued on the template |
| Share images | Playwright screenshots | `@vercel/og` / Satori, or Playwright | Build script, or a plugin + template |

---

## 4. Data model (occasion schema)

One record per occasion. Every language-dependent field is either a **3-tuple** `(en, hi, bn)` or a **dict keyed by language**. Use whatever locale list the host site needs.

```python
O['diwali'] = dict(
    slug='diwali-wishes',            # lowercase, ends in -wishes, never contains a year
    motif='diya',                    # card decoration, one of the motif list in Section 8
    iso='2027-10-29',                # ISO date of the main day this cycle (drives ordering, hub, "up next")
    year=None,                       # optional: override the default year (e.g. an occasion still in the previous year)
    palettes=[                       # exactly 3 designs × [gradient start, gradient end, text colour, accent]
        ['#7c2d12', '#c2410c', '#ffffff', '#fde68a'],
        ['#4c1d95', '#7e22ce', '#ffffff', '#fbbf24'],
        ['#831843', '#be185d', '#ffffff', '#fcd34d'],
    ],
    name=('Diwali', 'दिवाली', 'দীপাবলি'),                              # short name, used in meta descriptions
    card=('Happy Diwali', 'शुभ दीपावली', 'শুভ দীপাবলি'),               # big headline on the card
    h1=('Diwali Wishes', 'दिवाली की शुभकामनाएं', 'দীপাবলির শুভেচ্ছা'), # page heading (the year is appended)
    date=('Friday, 29 October 2027: Lakshmi Puja', '…', '…'),          # human date line, with any "check your panchang" caveat
    sections={                       # per language: [(heading, [wishes…]), …]; FIRST = short wishes, LAST = status lines
        'en': [('Short Diwali wishes', ['…', '…']), ('For family', [...]), ..., ('Diwali WhatsApp status', [...])],
        'hi': [...], 'bn': [...],
    },
    money={'en': '<h2>…</h2><p>…</p><ul><li>…</li></ul>', 'hi': '…', 'bn': '…'},   # product tip block (HTML)
    faqs={'en': [('When is Diwali in 2027?', '…'), ...], 'hi': [...], 'bn': [...]},
)
```

**Derived at build time** (never stored): wish counts, title, meta description, related occasions (the next 8 by date, wrapping around the year), card-wish list (first section + last section), short dates for chips.

**Validation rules** (enforced by the validator; Section 13):
- Required fields present. Slug pattern `^[a-z0-9-]+-wishes$`. `iso` parses as a date. Motif in the allowed list.
- Palettes: exactly 3 × 4 hex colours. All tuples have one entry per language.
- Per language: **≥ 5 sections, ≥ 15 wishes**, no duplicates, and wishes in the first and last sections **≤ 170 characters** (they must fit on a card).
- 3–6 FAQs per language. The money block has an `<h2>`.
- Script purity: English has no Indic script, Hindi no Bengali script, Bengali no Devanagari (the danda `।` is allowed).
- **Western digits only** (2027, ₹5,000). Local digit forms fail.
- House spellings, e.g. [Ref] Hindi `शुभकामनाएं` (anusvara) and not `शुभकामनाएँ`.
- Every internal link in the money block resolves to an existing page **in the same language**. If no page exists in that language, link the English page and mark it "(in English)".
- No external links in the money block.

---

## 5. Content rules (writing standard)

These rules decide whether pages rank and whether people share them. Give them to every writer or AI.

**Originality**
- Write every wish fresh. **Never copy wish lists from other websites.** Search engines collapse duplicate wish lists, and copying is a copyright risk.
- Quotes: use only public-domain lines you can verify word-for-word, credited correctly. [Ref] Tagore: "Where the mind is without fear…" and "একলা চলো রে". Never attribute invented quotes to real people (Gandhi, Ambedkar, Netaji and so on). Avoid popular misattributions; e.g. "Be the change you wish to see" is not a verified Gandhi quote.

**Native language, not translation**
- Hindi, Bengali and other languages are written **natively**, in natural everyday register, not translated word for word from English. Cultural references differ by language. [Ref] The Bengali Dussehra page is built around শুভ বিজয়া, sindoor khela and pranam to elders. The Bengali Durga Puja page has sections for pandal-hopping and for Bengalis living away from home (probashi).

**Structure per occasion and language**
- Section 1 is **short wishes**; they feed the card.
- Middle sections are **by audience**: family/parents, partner, siblings, friends, colleagues, boss, employees, customers/business, long-distance family, children, teachers, as relevant.
- The last section is **WhatsApp status lines**: short and punchy. They also feed the card.
- 15–25 wishes per language. The biggest festivals get the most (Diwali and Durga Puja in Bengali: 25–32).

**Tone**
- Warm, specific, sensory (food, lights, sounds, rituals). Not generic ("May god bless you with happiness" × 50). Not preachy. Not cheesy.
- Respect every religion and community. Avoid theological claims. For religious festivals, use the community's own greeting (Eid Mubarak, শুভ বিজয়া, Jai Shri Ram only where natural).
- Business-friendly lines must be usable by shops and companies; that is a big share-loop segment.

**Dates and facts**
- Verify every date for the cycle year against **two or more sources** (for India: Drik Panchang, Prokerala, and a regional panjika for Bengal). Check weekdays programmatically.
- If sources disagree, or the date depends on the moon or the region, **say so in the date line** ("expected; depends on the moon sighting", "some calendars say 14 January", "check your local panjika").
- FAQ facts must be uncontroversial and well documented. If unsure, leave the fact out.

**Product tip block (money block)**
- One practical, honest tip tied to the occasion's natural money moment (bonus season, gold buying, year-end tax deadline, gifting, a child's future).
- Every number is **computed in code** from stated assumptions and labelled "assumed, not guaranteed". Never quote live interest rates, prices or scheme rules you can't verify.
- Link 1–3 of the host site's product pages. Never push purchases. [Ref] The Dhanteras gold section compares a coin, gold ETFs/funds and existing SGBs without recommending a buy.
- Adapt it per brand. A fashion store would use "what to wear" with category links; a travel site "where to celebrate" with destination guides; a SaaS company "send this to your team" with a product feature.

**Never ask users for** account numbers, card numbers, passwords, PINs or OTPs, anywhere in the flow.

---

## 6. Page anatomy and UX specification

Order matters: the tool comes first, then content, then the product tip.

```
┌ Site header (the host's own: logo, nav, language switch, search, theme toggle)
├ Breadcrumb: Home / <Occasion> Wishes
├ H1: "<Occasion> Wishes <Year>"   (large, bold, tight letter-spacing)
├ Tagline: "<n> wishes · copy or make a card with your name · free"
├ Date pill (eyebrow): ● Friday, 29 October 2027 …          (dot in the occasion's accent colour)
├ Jump chips (horizontal scroll, STICKY under the header, current section highlighted): Make a card · <each section> · Money tip · FAQs
├ CARD MAKER (id=wcMaker)
│   ├ Stage: <canvas> preview (sticky on desktop)
│   └ Panel (4 fieldsets with numbered legends): 1 Personalise (name, send-to, photo, logo) · 2 Choose a wish (every wish, grouped by section) · 3 Design (colours, Bold/Light, tall card) · 4 Save or send (Download, Share, Video)
│   └ Phones only: bottom dock with live thumbnail + Download + Share while the form is on screen and the preview is not
│            [Download card] [Share] · 🔒 "Made in your browser. Nothing is uploaded."
├ OCCASION MONEY TIP card (.wp-occtip, right AFTER the maker, before the first wish section): eyebrow "Money tip" · one line · 1–2 calculator pills
├ WISH SECTIONS (each: H2 + count pill + grid of wish cards)
│   └ Wish card: text · [Copy] [Use on card] [WhatsApp]   (left accent stripe in the occasion colour)
├ ─── content column ───
├ MONEY/PRODUCT TIP callout (eyebrow "Money tip", H2, text, list, [Open the calculator →])
├ "More wishes and cards": grid of the next 8 occasions (name + short date) · [All festival wishes →]
├ FAQs (visible, matching the FAQPage schema)
├ Disclaimer / updated date / author (the host's standard)
└ Site footer
```

**Hub page (`/wishes`):**
```
H1 "Festival Wishes and Cards" · lead paragraph
Month chips (Dec · Jan · Feb · …) → anchors
"Coming up next" card: the next 3 occasions from today (computed client-side, so the static page stays fresh)
Per month: H2 "<Month> <Year>" + grid of occasion cards
   Occasion card: [coloured date badge using the occasion palette] Name · date line ; past occasions dimmed
Note: "Dates for lunar festivals move every year; we update this calendar before each new year."
Money-tips paragraph + links to product hubs · FAQ
```

**Interaction details**
- **Use on card** selects that wish in the picker, redraws, scrolls to the **preview** (phones) or the maker (desktop), moves focus to the canvas, announces "Wish added to your card" in an `aria-live` region, and shows a **"Back to the wish"** button that returns to the same wish and restores focus to its button. Never leave the visitor stranded at the top of a long page.

**Navigation system (the rules behind it)**
1. **One source of truth for wishes:** the picker lists every wish on the page, grouped with `<optgroup>` by section heading, in page order. The index is stable and is what personal links use (`?w=`).
2. **Wayfinding on long pages:** the "On this page" chips are `position: sticky` under the site header with a translucent, blurred background. An IntersectionObserver (root margin about −35% / −55%) marks the section in view with `aria-current="true"` and scrolls that chip into view horizontally.
3. **Offsets come from the real header:** JS writes the header height to `--ng-hdr`. Sticky tops and every anchor's `scroll-margin-top` use `calc(var(--ng-hdr) + <chip bar height>)`, so no heading ever hides under the bars.
4. **Keep the result visible:** on desktop the preview is sticky beside the form. On phones, a bottom dock (live 52px thumbnail, "See card ↑", Download, Share) appears only while the form is on screen and the preview is not. It respects `safe-area-inset-bottom`, its buttons are taken out of the tab order while it is hidden, and it is hidden at ≥992px.
5. **Clear steps:** the panel uses `<fieldset>`/`<legend>` with numbered steps 1–4, so screen readers announce each group and every control sits under a step.
6. **Motion:** all programmatic scrolling switches to instant under `prefers-reduced-motion`.
- **Copy** writes "wish + newline + tracked page link" to the clipboard. The label changes to "Copied" with a success tint for 1.5 s.
- **WhatsApp** is a plain `https://wa.me/?text=` link with the wish + tracked URL. It works without JavaScript.
- **Share** uses the Web Share API with the PNG file where `navigator.canShare({files})` is true (most Android and iOS browsers). Otherwise it opens WhatsApp with the text and link.
- **Download** saves the PNG as `<slug>-<name>.png`.
- **Name** is capped at 40 characters. An empty name shows no signature line.
- **Tall card** switches to a 1080×1920 story/status format.
- Touch targets are at least 44 px. Download and Share are at least 48 px high, and stack on narrow screens (`grid-template-columns: repeat(auto-fit, minmax(170px, 1fr))`) so long Hindi/Bengali labels don't wrap.
- Layout: desktop = preview and panel side by side (`1.05fr 1fr`), preview `position: sticky; top: <header height>`. Wish grid `repeat(auto-fill, minmax(min(100%, 420px), 1fr))`, i.e. 2 columns on desktop and 1 on phones.
- Anchors get `scroll-margin-top: calc(var(--ng-hdr) + 64px)` (header + sticky chip bar).

---

## 7. Adapting to the host site's design system

**Rule: the wish pages must look like the host site.** Never ship a separate visual style. Build every wish component only from the host's design tokens, so light/dark mode and future redesigns carry over automatically.

**Token mapping table.** Fill the right column for the new site:

| Wish component needs | [Ref] Nivesguru token | Host site token |
|---|---|---|
| Page background | `--ng-bg` | |
| Card/panel surface | `--ng-surface` | |
| Secondary surface / chip fill | `--ng-surface-2`, `--ng-fill-1` | |
| Hairline border | `--ng-border` | |
| Text / muted text / headings | `--ng-text`, `--ng-muted`, `--ng-heading` | |
| Primary action colour + soft tint | `--ng-primary`, `--ng-primary-soft` | |
| Success colour + soft tint | `--ng-green`, `--ng-green-soft` | |
| Highlight accent (tip eyebrow) | `--ng-saffron` | |
| Radii small / default / large | `--ng-radius-sm/–/–lg` (12/18/24px) | |
| Shadows sm / default / lg | `--ng-shadow-sm/–/–lg` | |
| Motion easing | `--ng-ease` | |
| Existing chip / pill / eyebrow components | `.ng-chip`, `.ng-eyebrow` | |
| Dark mode switch | `[data-bs-theme="dark"]` | |

**Per-occasion colour** comes from data, not the theme: set `--wp-accent: <palette[0][0]>` on the wish container. It is used only for the wish-card stripe, the date-pill dot and the hub date badge. Everything else stays in brand colours.

**Brand identity on the card itself** (the most-seen brand surface):
- A footer band carries the brand name, a short tagline (localised), and the page URL (auto-shrunk to fit).
- Use the host's brand font if it has a web font, and preload it so the canvas never draws with a fallback.
- Optionally add a small logo mark (draw a preloaded PNG/SVG into the footer).

**Dark mode:** check every hard-coded colour. [Ref] The WhatsApp green text (`#1f8f4e`) needed a dark-mode override (`#4ade80`) for contrast.

**Reduced motion:** turn off hover lifts and transitions under `prefers-reduced-motion: reduce`.

---

## 8. The card maker (canvas) specification

The file is a vanilla JS module (~200 lines) with no dependencies. It reads its config from the page:

```html
<script type="application/json" id="ng-wish-cfg">
{"slug":"diwali-wishes","path":"hi/diwali-wishes","motif":"diya","title":"शुभ दीपावली",
 "wishes":["…","…"],"palettes":[["#7c2d12","#c2410c","#fff","#fde68a"],…],
 "tagline":"मुफ़्त मनी कैलकुलेटर","shareLine":"अपना कार्ड बनाएं:","labels":{"design":"डिज़ाइन","copied":"कॉपी हो गया"}}
</script>
```

Required element ids: `wcCanvas`, `wcName`, `wcWish` (select), `wcDesigns` (swatch buttons `.wc-sw` with `aria-pressed`), `wcTall` (checkbox), `wcDown`, `wcShare`, `wcMaker`. Per-wish items use `.ng-wish` > `.ng-wt` (text), with `.ng-copy`, `.ng-use` and `.ng-wa` buttons. A copy button's label sits in `.ng-bl`.

**Rendering**
1. Canvas size is 1080×1080 (or 1080×1920 when the tall switch is on). The CSS display size is responsive (`max-height: 70vh`).
2. Background: a linear gradient from `palette[0]` to `palette[1]`.
3. Motif, drawn in the top area in `palette[3]` and white at partial alpha. Motifs in [Ref]: `kite, flag, lotus, flower, heart, star, confetti, holi (colour splashes), diya, moon (crescent + stars), sun, book, rakhi`. Add brand-relevant ones (gift box, shopping bag, airplane, cup).
4. Title (`card` text) is bold, large, and wraps.
5. The wish text wraps with a line-height of about 1.45 at a font size that fits. The text block is vertically centred in the free area.
6. A signature "— <name>" is drawn when the name isn't empty.
7. Footer band (darker tint): brand name + tagline on the left, URL on the right. Shrink the URL font until it fits, and never overlap the tagline.
8. Wait for `document.fonts.ready` before the first final draw, so Devanagari and Bengali glyphs render.

**Text wrapping for Indic scripts:** wrap on spaces, measuring with `ctx.measureText`. Never break inside a word: conjuncts and matras must stay together.

**Export:** `canvas.toBlob('image/png')` → Download link, or `new File([blob], name, {type:'image/png'})` → `navigator.share({files, text})`.

**Tracked share links** (needed to measure the share loop):
```js
function link(src, med) { return 'https://<domain>/' + C.path + '?utm_source=' + src + '&utm_medium=' + med + '&utm_campaign=' + C.slug; }
// Share button → link('share','wish_card');  Copy → link('copy','wish_text');  per-wish WhatsApp href → utm_source=whatsapp&utm_medium=wish_text
```
The canonical tag stays clean (no query string), so UTM URLs never become duplicate pages.

**Privacy:** nothing is uploaded. Say so in the UI ("Made in your browser. Nothing you type is uploaded.").

---

## 9. SEO specification

**URLs**
- `/<occasion>-wishes`, with `/<lang>/<occasion>-wishes` for other languages, and the hub at `/wishes`. Use lowercase hyphens and **no year**.
- For two-name festivals, pick the higher-volume name for the slug (`dussehra-wishes`) and put the other in the H1 and synonyms (Vijayadashami, Bijoya).

**Titles and meta** (templates; `{n}` = wish count, computed)
- Title: `{H1} {Year}: {n} Messages, Status & Free Card Maker | {Brand}`. Hindi: `{H1} {Year}: {n} संदेश, स्टेटस और अपना कार्ड बनाएं | {Brand}`. Bengali: `{H1} {Year}: {n}টি বার্তা, স্ট্যাটাস আর নিজের কার্ড | {Brand}`.
- Meta description: `{n} original {name} wishes for family, friends, teachers and customers, WhatsApp status lines, and a free card maker: add your name and share. {name} {Year} is on {date}.` It gives the count, the audiences, the tool and the date, which together answer the search intent.
- H1 = `{h1} {Year}`. Only one H1. Section headings are H2s. Hub month cards use H3s.
- `<meta name="robots" content="index, follow, max-image-preview:large">`. Large previews are needed for Google Discover.

**Structured data (JSON-LD)**
- `Article`: headline, description, image (ImageObject, the 1200×630 share image), author (Person, a real named author with a profile page), publisher (Organization + logo), `datePublished`, and `dateModified` (bumped at every yearly refresh).
- `BreadcrumbList`: Home → Occasion.
- `FAQPage`: **exactly** the visible FAQs. Never mark up hidden FAQs.
- **Do not** emit `WebApplication` on wish pages (the [Ref] generator removes it), and **do not** misuse `Event` for festivals: they are not events the site organises.
- Later: an `ItemList` of the occasions on the hub (Section 17).

**International**
- `hreflang` for every language version plus `x-default` (English), self-referencing canonicals, and `og:locale` per language.
- Each language page is native content, not a machine translation. That is what makes hreflang clusters rank.

**Social / link previews**
- `og:title`, `og:description`, `og:image` (+ width/height 1200×630), `og:url`, `og:type=article`, and Twitter `summary_large_image`.
- Share image: the brand template with the occasion title + year and "Wishes · WhatsApp status · free card maker". Render it with a headless browser from HTML using the brand font, auto-shrinking long titles.

**Sitemaps and discovery**
- Every occasion × language goes in `sitemap.xml` with `lastmod` = the refresh date, priority 0.8 for the primary language and 0.7 for others. The hub is included.
- Add the pages to the HTML sitemap, the site's search index (with synonyms: "deepavali", "kali puja", "bhai phonta", "xmas"), the RSS feed (a hub item plus a seasonal item), and `llms.txt` (one line per occasion), so AI assistants can cite the pages.

**Seasonality timeline** (per occasion):
- **T−6 weeks:** refresh the date, year and new wishes; republish; bump `dateModified`.
- **T−4 weeks:** request indexing in Search Console. Add a home-page banner or chip and links from high-traffic product pages.
- **T−2 weeks:** social posts start (card templates, Shorts/Reels).
- **T:** the peak. Keep the page fast and add nothing heavy.
- **T+2 days:** review queries in Search Console and add wishes for missing intents ("for boss", "in Hindi", "for husband").

**Keyword patterns to cover in headings, the H1 and the FAQs** (for each occasion):
`<occasion> wishes`, `<occasion> wishes in <language>`, `happy <occasion> wishes for family / friends / boss / employees / customers`, `<occasion> quotes`, `<occasion> status for whatsapp`, `<occasion> messages`, `<occasion> greetings card with name`, `when is <occasion> <year>`, `why is <occasion> celebrated`, and native-language equivalents (e.g. `दिवाली की शुभकामनाएं`, `শুভ বিজয়ার শুভেচ্ছা`).

---

## 10. Internal linking and site wiring

| Link | From → To | Purpose |
|---|---|---|
| Related occasions | Each wish page → the next 8 occasions by date (wrapping) + the hub | Crawl depth, session length |
| Hub | `/wishes` → every occasion, grouped by month | One strong page that collects link equity |
| Home | Home "categories" chip → hub; seasonal banner → the next occasion (Section 17) | Fresh seasonal links from the strongest page |
| Product | Money/tip block → 1–3 product pages in the same language | Converts visitors, adds topical relevance |
| **Tools block** | After the tip: a grid of 5 product pages chosen for the occasion's money moment + the flagship product (Money Hub), and an "All free calculators" link | The main path from wish traffic to the core product |
| **Occasion money tip** | Right after the card maker (never above it, never between the card and its buttons), before the first wish section: one occasion-specific line + 1–2 same-language calculators. Replaced the old "inline" line after the 2nd wish section (Jan 2027), which repeated the same two tools | Catches every reader, including those who never reach the bottom |
| **Next step** | Appears in the card maker right after Download / Share / Video: top tool + flagship product | Highest-intent moment: the visitor has just got value |
| Language | Language menu → the same occasion in the other languages | hreflang cluster |
| Footer | The site's standard footer link blocks | Consistent sitewide navigation |

**Choosing the tools (intent map).** Keep a table of tools (slug + name + one-line benefit per language) and map each occasion to the 4 that fit its money moment; fill to 5 with defaults; skip any tool missing in that language; always end with the flagship product. [Ref] `tools/page-generator/wish_links.py`: by month (Jan–Mar tax saving → income tax, old vs new regime, PPF, SIP; Apr → regime, salary, step-up SIP; Oct–Nov festive buying → gold bonds, car and personal loan EMI) with occasion overrides (Raksha Bandhan / Children's Day / Girl Child Day → Sukanya Samriddhi; Mother's / Father's / Teachers' Day → retirement, NPS, EPF; Valentine's / Karva Chauth / Anniversary → goal SIP, home loan; Birthday → Sukanya, SIP, retirement; Dhanteras / Diwali → gold bonds, lump sum, loans). Result: 7–8 distinct calculator links per page instead of 1–3, none of them generic.

**Occasion money tip (the card after the maker).** [Ref] `tools/page-generator/wish_tips.py` (`BY_SLUG` occasion → tip key, `TIP` key → one line in en/hi/bn + calculator keys, `CALC` key → slug + link label); rendered by `occ_tip()` from `occ_page()` in `p_wishes.py`; styles `.wp-occtip*` in `assets/css/wish.css`; `scripts/qa-wishes.cjs` fails a page if the card is missing, not right after the maker, or links a page that doesn't exist in that language. Copy rules: no rates or numbers, no guarantees, no religious claims. Links are filtered to pages that exist in the page's language (all current targets exist in en/hi/bn); if none remain the card links the Money Hub.

| Tip key | Occasions | One line (en; hi/bn written natively) | Calculators |
|---|---|---|---|
| `newyear` | New Year, Poila Baisakh | Set one money goal, work out the monthly amount, or see the family's whole money picture | Goal SIP, Family Money Hub |
| `gold` | Dhanteras, Diwali, Akshaya Tritiya | Before buying gold, see how gold bonds and a monthly SIP each work over the years | SGB (`sgb-calculator`), SIP |
| `gift` | Raksha Bandhan, Bhai Dooj | Plan next year's gift for your sibling with a small monthly RD, or a bigger goal | RD, Goal SIP |
| `child` | Children's Day, Saraswati Puja | Saving for a child's education: the monthly amount, and Sukanya Samriddhi for a daughter | Goal SIP, SSY |
| `girl` | National Girl Child Day | How Sukanya Samriddhi (a government savings scheme) adds up, or any goal for her | SSY, Goal SIP |
| `parents` | Mother's Day, Father's Day | Peace of mind: check with your parents whether their retirement savings are on track | Retirement, NPS |
| `couple` | Anniversary, Valentine's Day, Karva Chauth, Jamai Shashthi | One shared goal, and basic life cover for the family | Goal SIP, PMJJBY |
| `nation` | Republic Day, Independence Day, Netaji Jayanti | Long-term savings through government schemes | PPF, NPS |
| `teacher` | Teachers' Day, Guru Purnima | Steady long-term saving adds up | PPF, Retirement |
| `harvest` | Pongal, Makar Sankranti, Lohri, Bohag Bihu, Onam, Baisakhi | Set some money aside; compare an FD with Kisan Vikas Patra | FD, KVP |
| `fy` | New Financial Year | Compare the tax regimes early, then check the year's tax | Old vs New Regime, Income Tax |
| `women` | Women's Day | Her money, her plan: a goal and the monthly SIP it needs | Goal SIP, SIP |
| `savings` | World Savings Day, Kojagari Lakshmi Puja | Start a saving habit: what a fixed monthly amount adds up to | RD, SIP |
| `health` | Yoga Day | Your money's health too: money health score + basic accident cover | Family Money Hub, PMSBY |
| `friends` | Friendship Day | Save monthly for a trip with friends | Goal SIP, RD |
| `birthday` | Birthday (evergreen) | A good day to start a goal, or Sukanya Samriddhi for a daughter | Goal SIP, SSY |
| `habit` | Rabindra Jayanti, Gandhi Jayanti, Ambedkar Jayanti, Buddha Purnima, Mahalaya, Maha Shivratri, Ram Navami | One small step: what a regular monthly SIP can grow to | SIP, Family Money Hub |
| `festive` (default) | Everything else: Holi, Eid ul-Fitr, Bakrid, Christmas, Easter, Durga Puja, Navratri, Chaitra Navratri, Dussehra, Ganesh Chaturthi, Janmashtami, Chhath, Guru Nanak Jayanti | Put a little aside every month so next year's festival is already planned | RD, Goal SIP |

To add an occasion, add its slug to `BY_SLUG` (or let it fall to `festive`); to add a tip, add a `TIP` entry in all three languages using only `CALC` keys.

**Wiring script contract** (`wire_wishes`): re-runnable. On each run it **removes** every existing wish entry and **re-inserts** all of them in date order into:
- `sitemap.xml`
- the URL map
- `llms.txt`
- the site search index (title, slug, category "Wishes", keywords + synonyms)
- the HTML sitemap (per language)
- the share-image list

It is idempotent, so a yearly refresh is a single run.

---

## 11. Analytics and measurement

**Events** (GA4 names; mirror them in any analytics tool):

| Event | Params | Meaning |
|---|---|---|
| `wish_copy` | occasion | Wish copied |
| `wish_share_whatsapp` | occasion | Per-wish WhatsApp link tapped |
| `wish_card_download` | occasion, design, tall | Card PNG downloaded |
| `wish_card_share` | occasion, method (`native` / `whatsapp_text`) | Card shared |
| `wish_card_video` | occasion, format (`mp4` / `webm`) | Animated card made |
| `wish_use_on_card` | occasion | Wish picked from the list for the card |
| `wish_to_calculator` | occasion, link_url, placement (`occtip` / `money` / `tools` / `next`; `inline` on pages built before Jan 2027), tip (only for `occtip`: the tip key, e.g. `gold`) | **The key conversion event**: wish visitor → product page |
| `wish_next_step_shown` | occasion | Next-step nudge shown after a save/share |
| `wish_card_photo` / `wish_card_logo` / `wish_card_style` | occasion (style) | Card personalised |
| `wish_link_create` / `wish_link_open` | occasion | Personalised greeting link sent / opened (the share loop's k) |
| (pageview, UTM) | `utm_source` = share / copy / whatsapp, `utm_medium` = wish_card / wish_text, `utm_campaign` = slug | Visits **from** the share loop |

**Analytics coverage rule:** every wish page and hub carries the site's GA4 tag (one measurement ID). The QA gate fails any page without it.

Mark `wish_to_calculator` as a key event too.

**Core metrics**
- **Share rate** = (copies + WhatsApp taps + card shares + downloads) ÷ pageviews. A good page is at least 15%.
- **Viral coefficient (k)** = sessions with `utm_medium` in {wish_card, wish_text} ÷ shares. Above 0.3 is strong for wish content.
- **Product click-through** = clicks to product pages from the tip block ÷ pageviews.
- **Search:** impressions, clicks and average position per occasion page (Search Console), compared year over year.

Mark `wish_card_share` and `wish_share_whatsapp` as key events in GA4.

**Privacy:** never send the user's typed name or wish text to analytics.

---

## 12. Performance, accessibility, privacy

**Performance budgets** (mid-range Android over 4G):
- LCP under 2.0 s, CLS under 0.05, INP under 200 ms.
- Total page JS from wish features under 15 KB gzipped (the [Ref] `wish-card.js` is about 6 KB).
- Never load a framework for the card maker. No external image CDNs.
- The canvas draws after `DOMContentLoaded`, and the script loads with `defer`.
- Self-host fonts and preload the primary font.
- Wish lists are plain HTML (indexable, instant). No client-side rendering of content.
- Ads, if any: reserve slot heights to avoid layout shift, and never put an ad between the H1 and the card maker.

**Accessibility (WCAG 2.2 AA)**
- The canvas has `role="img"` and `aria-label="Wish card preview: <title>"`.
- Every input has a `<label>`. Design swatches are `<button aria-pressed>` with accessible names.
- Text and controls meet contrast in light and dark modes. Visible focus rings. Tap targets at least 44 px.
- Jump-chip nav has `aria-label="On this page"`. Each section has `aria-labelledby` pointing to its H2.
- Respect `prefers-reduced-motion`. A scroll-reveal animation must not hide content from people without JavaScript or with reduced motion.

**Privacy**
- No uploads, no accounts, and no third-party scripts in the card flow.
- The "Nothing you type is uploaded" note appears under the buttons.

---

## 13. QA: automated validator + manual review

**Automated validator** (it fails the build; rules in Section 4). Run it on every data module before generating. [Ref]: `python3 validate_wishes.py w_march w_a w_b …` must print `OK`.

**Build checks** (from the host pipeline):
- JSON-LD validity across all pages.
- Broken internal links. [Ref] A check on the publish build blocks the deploy unless it says "all good".
- FAQ schema matches the visible FAQs.
- Theme asset versions are consistent across pages.

**Browser test** (headless, every occasion × language, at 390 px and 1280 px):
- No JS errors. `scrollWidth` ≤ viewport (no horizontal scroll). Site header present.
- Wish count ≥ 15, and the number of WhatsApp links equals the wish count. The card dropdown has at least 5 options.
- Functional test on one page per language: Use on card selects that wish, focuses the canvas, announces it, and Back returns to the wish; the picker holds every wish on the page; the chip bar is sticky and highlights the section in view; on a 390px screen the dock appears while editing the design step and hides when the preview is visible; Copy writes a link with UTM tags; the WhatsApp href contains the wish and the tracked URL.
- Render the card with a sample name for each motif and **look at the images**: no text overlap, footer URL fits, Indic glyphs correct.
- Dark-mode screenshots of one page per language.

**Manual editorial review** (per new occasion):
- A native speaker reads the Hindi/Bengali (or other language) pages.
- Dates checked against two sources, with caveats written where they disagree.
- No invented quotes, no religious claims, nothing that could offend another community.

**[Ref] gate:** `scripts/qa-wishes.cjs` serves the built site locally and runs all of the above for every wish page, plus the personalised-link, countdown, copy, home-banner and hub-schema checks. It exits 1 on any failure; publishing is blocked until it prints "all passed".

**Post-deploy:** every URL returns 200, the smoke test passes, and the share preview is checked once on a real phone in WhatsApp.

---

## 14. Build checklist for a new site (step by step)

1. **Decide scope.** Pick the markets and languages and choose 15–45 occasions from Section 16, highest search volume first. Add brand-specific days (company anniversary, product launch day, industry days).
2. **Map the design tokens** (the Section 7 table). Identify the host's page template, header, chip/pill/card components and dark-mode mechanism.
3. **Map the product tips.** For each occasion, write one tip and pick 1–3 product pages per language. List which pages exist in which language.
4. **Create the data folder** and one module per part of the year (e.g. Dec–Jan, Mar–Apr, …). Write one occasion first as the gold-standard example.
5. **Write the validator** (Section 4 rules + the host's link checker), and make the build fail on errors.
6. **Write the content.** Use the Appendix A brief. Parallelise by part of the year (one writer or AI agent per module). Each must pass the validator.
7. **Build the generator.** Render occasion pages and hubs through the **host's page template**, so header, footer and theme come for free.
8. **Port `wish-card.js`.** Change the domain, brand name, tagline, font and motif set. Keep the element ids.
9. **Write the wiring script** for this site's sitemap, search index, llms.txt, HTML sitemap and feed, and add it **inside the main build**.
10. **Generate share images** with the brand template, one per occasion and language.
11. **Add links:** a home-page chip to the hub, a hub entry in navigation or the footer, and links back from product pages where relevant.
12. **Analytics:** add the events (Section 11), mark the key events, and check UTM attribution.
13. **QA** (Section 13): validator, build checks, browser test at two widths and in dark mode, card images reviewed, native-speaker review.
14. **Deploy**, then check every URL returns 200 and test a share on a real phone.
15. **Search Console:** submit the sitemap and request indexing for the next 3–4 occasions.
16. **Schedule the yearly refresh** (Section 15) as a calendar task.

---

## 15. Yearly operations runbook

**Every October–November** (or 8 weeks before the first occasion of the new cycle):
1. Set the default `YEAR` and remove past `year=` overrides.
2. For each occasion: update `iso`, the three `date` strings, and any FAQ that names a date or a count (e.g. "78th Republic Day" becomes 79th).
   - **Fixed dates** change only the weekday (1 Jan, 26 Jan, 8 Mar, 14 Apr, 15 Aug, 5 Sep, 2 Oct, 14 Nov, 25 Dec).
   - **Weekday rules** are recomputed (Mother's Day = second Sunday of May, Father's Day = third Sunday of June, Friendship Day = first Sunday of August in India).
   - **Lunar/solar dates** need a fresh check against two sources and a regional calendar.
   - **Moon-sighting dates** (Eid) keep the "expected" caveat.
3. Add 2–4 fresh wishes per page, especially for the intents that Search Console showed during the last season.
4. Validate → build (full pipeline) → wire → share images → QA → deploy.
5. Bump `dateModified` (automatic with the refresh date) and resubmit the sitemap.
6. Plan seasonal promotion with the Section 9 timeline.

**Every season (per occasion):** request indexing at T−4 weeks, add the home banner at T−3 weeks, run the social calendar, and do the query review at T+2 days.

---

## 16. Occasion calendar (India; adapt per market)

Rule types: **F** = fixed date, **W** = weekday rule, **L** = lunar/solar (check yearly), **M** = moon sighting.

| Month | Occasion (slug) | Rule | Notes |
|---|---|---|---|
| Jan | New Year (`new-year-wishes`) | F | Money resolutions |
| Jan | Lohri (`lohri-wishes`) | L≈F | 13 or 14 Jan |
| Jan | Makar Sankranti / Pongal / Poush Sankranti (`makar-sankranti-wishes`) | L≈F | 14 or 15 Jan |
| Jan | Netaji Jayanti / Parakram Diwas (`netaji-jayanti-wishes`) | F | 23 Jan |
| Jan | National Girl Child Day (`national-girl-child-day-wishes`) | F | 24 Jan |
| Jan | Republic Day (`republic-day-wishes`) | F | Ordinal changes yearly |
| Jan–Feb | Saraswati Puja / Vasant Panchami (`saraswati-puja-wishes`) | L | |
| Feb–Mar | Maha Shivratri (`maha-shivratri-wishes`) | L | |
| Mar | Women's Day (`womens-day-wishes`) | F | 8 Mar |
| Mar–Apr | Holi / Dol Jatra (`holi-wishes`) | L | Bengal Dol often a day earlier |
| varies | Eid ul-Fitr (`eid-ul-fitr-wishes`) | M | Moves ~11 days earlier each year |
| Mar–Apr | Chaitra Navratri / Gudi Padwa / Ugadi (`chaitra-navratri-wishes`) | L | |
| Apr | Baisakhi (`baisakhi-wishes`) | L≈F | 13 or 14 Apr |
| Apr | Ambedkar Jayanti (`ambedkar-jayanti-wishes`) | F | 14 Apr |
| Apr | Poila Baisakh (`poila-baisakh-wishes`) | L≈F | WB 14 or 15 Apr; the Bengali year number changes |
| Mar–Apr | Ram Navami (`ram-navami-wishes`) | L | |
| Apr–May | Akshaya Tritiya (`akshaya-tritiya-wishes`) | L | Gold-buying tip |
| May | Mother's Day (`mothers-day-wishes`) | W | Second Sunday of May |
| May | Rabindra Jayanti (`rabindra-jayanti-wishes`) | L≈F | 25 Boishakh (≈ 8 or 9 May) |
| varies | Bakrid / Eid al-Adha (`bakrid-wishes`) | M | |
| Jun | Father's Day (`fathers-day-wishes`) | W | Third Sunday of June |
| Jun | International Yoga Day (`yoga-day-wishes`) | F | 21 Jun |
| Jul | Guru Purnima (`guru-purnima-wishes`) | L | |
| Aug | Friendship Day (`friendship-day-wishes`) | W | First Sunday of August (India) |
| Aug | Independence Day (`independence-day-wishes`) | F | Ordinal changes yearly |
| Aug | Raksha Bandhan (`raksha-bandhan-wishes`) | L | |
| Aug–Sep | Janmashtami (`janmashtami-wishes`) | L | Traditions differ by a day |
| Aug–Sep | Ganesh Chaturthi (`ganesh-chaturthi-wishes`) | L | |
| Sep | Teachers' Day (`teachers-day-wishes`) | F | 5 Sep |
| Sep–Oct | Mahalaya (`mahalaya-wishes`) | L | Bengali focus |
| Sep–Oct | Navratri (`navratri-wishes`) | L | |
| Oct | Gandhi Jayanti (`gandhi-jayanti-wishes`) | F | 2 Oct |
| Sep–Oct | Durga Puja (`durga-puja-wishes`) | L | Bengali flagship page |
| Sep–Oct | Dussehra / Bijoya (`dussehra-wishes`) | L | |
| Oct | Karva Chauth (`karva-chauth-wishes`) | L | |
| Oct–Nov | Dhanteras (`dhanteras-wishes`) | L | "What to buy" + gold tip |
| Oct–Nov | Diwali / Kali Puja (`diwali-wishes`) | L | Highest volume of the year |
| Oct | World Savings Day (`world-savings-day-wishes`) | F | 30 Oct in India |
| Oct–Nov | Bhai Dooj / Bhai Phonta (`bhai-dooj-wishes`) | L | |
| Oct–Nov | Chhath Puja (`chhath-puja-wishes`) | L | |
| Nov | Children's Day (`childrens-day-wishes`) | F | 14 Nov |
| Dec | Christmas (`christmas-wishes`) | F | |
| Jan | Pongal (`pongal-wishes`) | L≈F | 14 or 15 Jan |
| Feb | Valentine's Day (`valentines-day-wishes`) | F | Couple money-planning tip |
| Mar–Apr | Easter (`easter-wishes`) | computed | Western date by the Gregorian rule |
| Apr | New Financial Year (`new-financial-year-wishes`) | F | 1 Apr; FY-start checklist |
| Apr | Bohag Bihu (`bohag-bihu-wishes`) | L≈F | 14 or 15 Apr |
| May | Buddha Purnima (`buddha-purnima-wishes`) | L | No (often misattributed) Buddha quotes |
| Jun | Jamai Shashthi (`jamai-shashthi-wishes`) | L | Bengali flagship |
| Aug–Sep | Onam (`onam-wishes`) | L | Thiruvonam |
| Oct | Kojagari Lakshmi Puja (`lakshmi-puja-wishes`) | L | Bengal/Odisha/Assam; not the Diwali Lakshmi Puja |
| Nov | Guru Nanak Jayanti (`guru-nanak-jayanti-wishes`) | L | Gurpurab |

**Add next for India** (high volume): Mahavir Jayanti, Magh Bihu, Navy/Army Day, Engineers' Day, Hindi Diwas, Bengali-specific (Jagaddhatri Puja), Gujarati New Year, Ganesh Visarjan, Muharram (as observance, not greetings).

**Evergreen pages with very high volume** that run all year: Birthday wishes (with sub-pages for mom/dad/wife/husband/friend/boss), Anniversary wishes, Retirement wishes, Good morning/night messages, Congratulations (new job, new home, new baby), Get well soon, Thank you messages, and Condolence messages (handle with care).

**Other markets:** swap in that market's calendar (e.g. US: Thanksgiving, Fourth of July, Mother's Day on a different date; Middle East: Ramadan Kareem, Eid; Southeast Asia: Lunar New Year, Songkran, Hari Raya).

---

## 17. Growth roadmap: what to add next (industry standard)

Prioritised by **impact ÷ effort**. P0 = do next, P1 = this quarter, P2 = later. Items marked ✅ are already done in the reference build (P0 set completed 26 Dec 2026: personalised links, seasonal banner, .ics files, countdown, sample-card images + image sitemap, hub ItemList, editorial policy, pre-publish QA gate).

### A. Share loop and product (biggest lever)

| P | Feature | Why | Notes |
|---|---|---|---|
| ✅ | Per-wish WhatsApp button + UTM-tagged links | Measures and grows the share loop | `utm_campaign=<slug>` |
| ✅ | **Personalised greeting links** (`/diwali-wishes?to=Riya&from=Amit`) | The recipient opens a page that greets them by name and offers "Make your own". This is the strongest viral pattern for wish content. | Render client-side from the query; `noindex` the parameter variants (canonical stays clean); escape the input; 40-char cap |
| ✅ | **Seasonal home-page banner** chosen automatically from the date | Sends link equity and visitors to the next occasion | JS picks the next occasion within 21 days; static fallback links the hub |
| ✅ | **"Add festival dates to calendar" (.ics)** per occasion and for the whole year | Return visits, brand in the user's calendar | Static `.ics` files built from the data; one event per occasion, with a link back |
| ✅ | **More card templates** per occasion (photo-style, minimal, regional art) + brand-logo upload for businesses (local only) | Businesses send bulk greetings; branded B2B cards are lead generation | Logo drawn from a local file; never uploaded |
| ✅ | **Photo on card** (local file, circle crop) | Much higher share rate for family cards | Canvas `drawImage` from a FileReader; privacy note |
| ✅ | **Animated card export** (short MP4/WebM via `MediaRecorder` on the canvas, or GIF) | Reels/Status-ready; stands out in chats | Feature-detect; fall back to PNG |
| ✅ | **Countdown chip** on occasion pages ("Diwali in 12 days") | Urgency and freshness signals | Client-side from `iso` |
| P2 | **Stickers pack** (WhatsApp sticker format, 512×512 WebP) | Durable brand presence in chats | Needs a sticker app or PWA flow |
| P2 | **Reminder opt-in** (web push via the existing PWA, or email/WhatsApp channel) | Owned audience; re-engagement before each festival | Explicit consent; no account needed |

### B. SEO and content

| P | Feature | Why | Notes |
|---|---|---|---|
| ✅ | Evergreen URLs, native languages, FAQ schema, hreflang, share images, sitemap/llms wiring | Foundation | |
| ✅ | **Image SEO:** an `ImageObject` per sample card, an image sitemap, descriptive `alt` text, and a static sample-card PNG per page (crawlable, unlike a canvas) | "Diwali wishes images" is a huge query; canvas pixels aren't indexable | Generate 3 sample cards per page at build time |
| ✅ | **Author and editorial E-E-A-T:** a real author bio page, an editorial policy, "how we choose dates" and sources | Trust signals for YMYL-adjacent sites (finance, health) | Never invent credentials |
| P1 | **Long-tail sub-pages** for the largest occasions: `/diwali-wishes/for-boss`, `/for-employees`, `/for-customers`, `/for-husband`, `/in-hindi` | Captures intents that one page can't rank for | Only where search data shows demand; 20+ unique wishes each |
| P1 | **Web Stories** (AMP) per major occasion | Google Discover and Image surfaces | 5–8 slides of cards with a link back |
| ✅ | **`ItemList` schema on the hub** + `dateModified` on the hub | Rich results, freshness | |
| P1 | **More languages** (Marathi, Tamil, Telugu, Gujarati, Kannada, Malayalam, Punjabi, Odia, Assamese) | Low competition, high volume in regional languages | Native writers only; the validator gets new script rules |
| ✅ | **Evergreen wish pages** (birthday, anniversary; next: good morning, congratulations…) | Year-round traffic, not only seasonal | [Ref] `wishes_data/w_ever.py` defines `E` with `evergreen=True` and no `iso`; the generator drops the year, date pill, countdown and .ics, lists them under "Any day" on the hub, and links them from every festival page. Keep them out of the calendar, .ics and home banner. |
| P2 | **Regional festivals hub** per state | Local SEO, community engagement | |

### C. Distribution

| P | Channel | Playbook |
|---|---|---|
| P0 | **WhatsApp Channel / Broadcast** | Post 2–3 cards per occasion from T−3 days; every card carries the URL |
| P0 | **Instagram / Facebook** | Carousel of 5 cards plus a story with a "link" sticker; post at T−7 and T−1 days |
| P1 | **YouTube Shorts / Reels** | 15-second "make your card in 10 seconds" screen recordings, one per major festival |
| P1 | **Pinterest** | Pins of the sample cards linking to each page (long-lived traffic for image queries) |
| P1 | **Email/newsletter** | "Festival kit" email at T−7 days with the card link plus the product tip |
| P2 | **Partnerships** | Offer white-label card templates to local businesses and RWAs (a backlink + co-branding swap) |

### D. Monetisation (optional, brand-appropriate)

- Ad slots **between wish sections**, never inside the card maker, with heights reserved (no layout shift). Check against the ad network's policies.
- A **product tie-in** per occasion ("gift a SIP", "festival FD", a shop category, a travel package) in the tip block, with tracked CTAs.
- **Sponsored card designs** (clearly labelled) for brands, at peak festivals only.
- **Premium business cards:** bulk personalised cards with a logo for SMEs (a paid tier, or lead capture for B2B products).

### E. System and engineering

| P | Item | Why |
|---|---|---|
| ✅ | Validator gate, idempotent wiring, single build script, yearly runbook | Reliability |
| ✅ | **CI job** that runs the validator + link check + browser smoke test on every push | Stops regressions like the missing-theme incident |
| P0 | **Visual regression snapshots** (one wish page per language, light and dark) | Catches design drift from theme changes |
| P1 | **Move the data to JSON/YAML** (if non-developers will edit it), or use a headless CMS | Editors don't touch code |
| P1 | **Date source assist:** a script that pre-fills next year's lunar dates from an astronomy library or a panchang API, **flagged for human verification** | Faster yearly refresh, fewer mistakes |
| P1 | **Scheduled yearly reminder** (calendar or CI cron in October) that opens the refresh checklist | Ops never forgets |
| P2 | **A/B testing** of CTA labels, card designs and button order (by event rate) | Data-driven UX |
| P2 | **Per-occasion dashboard** (Looker Studio / GA4 exploration): views, share rate, k, product CTR, Search Console clicks | Decide which pages to deepen |

---

## 18. KPIs and targets

Set targets per site. These benchmarks suit a mid-sized content site in year 1.

| KPI | Year-1 target | Measured in |
|---|---|---|
| Wish pages indexed | 100% of published URLs within 4 weeks | Search Console → Pages |
| Organic clicks per major festival page (peak week) | 1,000–10,000+ (grows year over year) | Search Console |
| Share rate (events ÷ pageviews) | ≥ 15% | GA4 |
| Viral coefficient k (UTM sessions ÷ shares) | ≥ 0.3 | GA4 |
| Product CTR from the tip block | ≥ 3% | GA4 |
| Core Web Vitals (mobile, field) | All "Good" | Search Console → CWV |
| Year-over-year growth per occasion | +30–100% in years 2–3 | Search Console |

---

## 19. Risks and guardrails

| Risk | Guardrail |
|---|---|
| Wrong festival date | Two sources + a regional calendar; caveats in the date line; the yearly runbook |
| Offending a community or religion | Native reviewers; no theological claims; the community's own greetings; no invented quotes |
| Copied or duplicate content | Original writing only; spot-check samples against search results |
| Pages losing the site theme / header | Never run the generator alone; full pipeline; CI visual snapshot |
| Inconsistent asset versions / stale cache | One version constant for theme assets, matched in the service-worker precache |
| Thin pages in some languages | The validator's minimums; native writing; more wishes for big festivals |
| Personalised-link abuse (`?to=` with offensive text) | Escape the HTML, cap the length, `noindex` and canonical to the clean URL, never store the input |
| Privacy | No uploads, no names in analytics, a clear note in the UI |
| Ad policy (religious content, layout shift) | Ads between sections only; reserved heights; follow the network's policies |
| Brand drift | Only host design tokens; the brand footer on every card |

---

## 20. Appendix A: content brief template (for writers or AI)

Copy this brief, fill the brackets, and give one brief per part of the year:

> You are writing festival wish pages for **[Brand]**, a **[what the site does]** site, in **[languages]**. Each page has original wishes people copy or put on a shareable card, plus one practical **[product]** tip linked to the site's pages.
>
> **Output:** one data file `[path]/w_[x].[py|json]`, following exactly the structure of the example file `[path to gold-standard example]`. Edit no other file.
>
> **Occasions** (key → slug, approximate date: **verify** each date with two sources; if they differ or depend on the moon or region, say so in the date strings): [list]
>
> **Rules:**
> - For EACH occasion and EACH language: ≥ 5 sections and ≥ 15 wishes (aim for 16–20; flagship festivals 20+). The first section is short wishes and the last is WhatsApp status lines; the middle sections are by audience. First- and last-section wishes stay under 170 characters.
> - ORIGINAL wishes only; do not copy from websites. Warm, specific, not cheesy or preachy. Respectful of every religion and community. No invented quotes attributed to real people.
> - Write each non-English language natively, not as a word-for-word translation. Western digits only. House spellings: [list].
> - Tip block: an HTML `<h2>`, a short `<p>`, and a `<ul>` of 2–4 tips. Compute any number in code from stated assumptions and say it is assumed and not guaranteed. No live rates or prices. Link only these pages: [allowed slugs per language].
> - FAQs: 3–5 per language: when it is this year, why/how it is celebrated (uncontroversial facts only), and making a card with your name on this page.
> - Motif: one of [list]. Palettes: 3 × [gradient start, gradient end, text colour, accent]; dark, saturated starts so white text reads well.
>
> **When done:** run `[validator command]` and fix until it prints OK. Reply with the occasions, wish counts per language, the dates used with their source URLs, anything unconfirmed, and the validator output.

[Ref] Six such briefs ran in parallel and produced 35 occasions × 3 languages in one working session, all passing the validator on the first hand-back.

---

## 21. Appendix B: code skeletons

**B1. Occasion page template** (pseudo-HTML; render it inside the host's page layout):
```html
<nav aria-label="breadcrumb">…Home / {h1}</nav>
<h1>{h1} {year}</h1>
<p class="tagline">{n} wishes · copy or make a card with your name · free</p>
<div class="wp-hero" style="--wp-accent:{palette0_start}"><span class="eyebrow"><i></i>{date}</span></div>
<nav class="wp-jump" aria-label="On this page">
  <a class="chip" href="#wcMaker">Make a card</a>{for each section: <a class="chip" href="#w{k}">{heading}</a>}
  <a class="chip" href="#money">Money tip</a><a class="chip" href="#faq">FAQs</a>
</nav>
<div class="wp-maker" id="wcMaker">
  <div class="wp-stage"><canvas id="wcCanvas" class="wc-cv" width="1080" height="1080" role="img" aria-label="Wish card preview: {card}"></canvas></div>
  <div class="wp-panel">
    <h2>Make your own card</h2>
    <label for="wcName">1 Your name</label><input id="wcName" maxlength="40">
    <label for="wcWish">2 Pick a wish</label><select id="wcWish"></select>
    <div>3 Design</div><div id="wcDesigns"></div>
    <input type="checkbox" role="switch" id="wcTall"><label for="wcTall">Tall card for WhatsApp status and stories</label>
    <div class="wp-actions"><button id="wcDown">Download card</button><button id="wcShare">Share</button></div>
    <p class="wp-private">🔒 The card is made in your browser. Nothing you type is uploaded.</p>
  </div>
</div>
<script type="application/json" id="ng-wish-cfg">{config}</script>
<div style="--wp-accent:{palette0_start}">
  {for each section k:}
  <section class="wp-sec" id="w{k}" aria-labelledby="w{k}h">
    <h2 class="wp-sec-h" id="w{k}h">{heading} <span class="wp-count">{count}</span></h2>
    <ul class="ng-wishes">
      <li class="ng-wish"><p class="ng-wt">{wish}</p><div class="wp-btns">
        <button class="btn ng-copy"><svg…/><span class="ng-bl">Copy</span></button>
        <button class="btn ng-use"><svg…/><span>Use on card</span></button>
        <a class="btn ng-wa" href="https://wa.me/?text={urlencode(wish + '\n\n' + url + '?utm_source=whatsapp&utm_medium=wish_text&utm_campaign=' + slug)}" target="_blank" rel="noopener">WhatsApp</a>
      </div></li>
    </ul>
  </section>
</div>
<!-- content column -->
<div class="wp-money" id="money"><span class="wp-tag">Money tip</span>{money_html}<a class="btn" href="{first link in money_html}">Open the calculator →</a></div>
<h2>More wishes and cards</h2>
<ul class="wp-rel">{next 8 occasions: <li><a href="/{slug}"><b>{h1}</b><small>{short date}</small></a></li>}</ul>
<a href="/wishes">All festival wishes →</a>
<h2 id="faq">Frequently asked questions</h2>{faqs}
<script src="/assets/js/wish-card.js" defer></script>
```

**B2. Wish-page CSS** (tokens only; replace the `--ng-*` names with the host's tokens):
```css
h1 { font-size: clamp(1.9rem, 1.2rem + 2.6vw, 3rem); font-weight: 800; letter-spacing: -.025em; line-height: 1.08; }
.wp-jump { display: flex; gap: .5rem; overflow-x: auto; scrollbar-width: none; }
.wp-maker { display: grid; gap: 1.5rem; grid-template-columns: minmax(0, 1fr); scroll-margin-top: 84px; }
@media (min-width: 992px) { .wp-maker { grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); } .wp-stage { position: sticky; top: 84px; } }
.wp-stage, .wp-panel { background: var(--ng-surface); border: 1px solid var(--ng-border); border-radius: var(--ng-radius-lg); box-shadow: var(--ng-shadow); }
.wc-cv { max-width: 100%; max-height: 70vh; border-radius: var(--ng-radius); box-shadow: var(--ng-shadow-lg); }
.wp-actions { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: .6rem; }
.wp-actions .btn { min-height: 48px; white-space: nowrap; }
.ng-wishes { list-style: none; padding: 0; display: grid; gap: .85rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 420px), 1fr)); }
.ng-wish { position: relative; background: var(--ng-surface); border: 1px solid var(--ng-border); border-radius: var(--ng-radius); padding: 1.15rem 1.15rem .95rem 1.35rem; }
.ng-wish::before { content: ""; position: absolute; left: 0; top: 1rem; bottom: 1rem; width: 4px; background: var(--wp-accent); border-radius: 0 4px 4px 0; }
.wp-btns .btn { min-height: 38px; border-radius: 999px; background: var(--ng-surface-2); }
.wp-btns .ng-wa { color: #1f8f4e; }  [data-theme=dark] .wp-btns .ng-wa { color: #4ade80; }
@media (prefers-reduced-motion: reduce) { .ng-wish { transition: none; } }
```

**B3. Validator core** (Python):
```python
for k, o in O.items():
    assert re.fullmatch(r'[a-z0-9-]+-wishes', o['slug'])
    datetime.date.fromisoformat(o['iso'])
    assert o['motif'] in MOTIFS and len(o['palettes']) == 3
    for lang in LANGS:
        secs = o['sections'][lang]; allw = [w for h, ws in secs for w in ws]
        assert len(secs) >= 5 and len(allw) >= 15 and len(set(allw)) == len(allw)
        assert all(len(w) <= 170 for w in secs[0][1] + secs[-1][1])
        assert 3 <= len(o['faqs'][lang]) <= 6 and '<h2>' in o['money'][lang]
        blob = ' '.join(texts(o, lang))
        assert not LOCAL_DIGITS.search(blob)            # Western digits only
        check_script_purity(lang, blob)                 # e.g. no Devanagari on Bengali pages
        for href in re.findall(r'href="([^"]+)"', o['money'][lang]):
            assert page_exists(href) and same_language_or_marked(href, lang)
```

**B4. Wiring (idempotent) pattern:**
```python
s = read('sitemap.xml')
s = re.sub(r'<url>\s*<loc>https://DOMAIN/(?:(?:hi|bn)/)?(?:wishes|[a-z0-9-]+-wishes)</loc>.*?</url>\s*', '', s, flags=re.S)  # remove all wish entries
s = s.replace('</urlset>', ''.join(url_block(lang, slug) for slug in ['wishes'] + slugs for lang in LANGS) + '</urlset>')
write('sitemap.xml', s)      # repeat the remove-then-insert pattern for the search index, llms.txt, HTML sitemap
```

**B5. Hub "up next" (client-side, keeps a static page fresh):**
```js
var t = new Date(); t.setHours(0,0,0,0); var up = [];
document.querySelectorAll('.wh-card[data-iso]').forEach(function (a) {
  var d = new Date(a.dataset.iso + 'T00:00:00');
  if (d < t) a.classList.add('is-past'); else if (up.length < 3) up.push(a);
});
// clone `up` into #whNext and unhide it
```

---

## 22. Appendix C: [Ref] file map from the Nivesguru build

| File | Role |
|---|---|
| `tools/page-generator/p_wishes.py` | Generator: first 3 occasions, UI labels, CSS, page and hub templates, related links |
| `tools/page-generator/wishes_data/w_*.py` | Occasion data by part of the year; enabled via the `LIVE` list in `p_wishes.py` |
| `tools/page-generator/wish_helpers.py` | `YEAR`, `sip_fv` (SIP maths), `inr` (Indian number format) |
| `tools/page-generator/validate_wishes.py` | Validator gate |
| `tools/page-generator/wire_wishes.py` | Sitemap, URL map, llms.txt, site search (with synonyms `KW`), HTML sitemap, share-image list |
| `tools/page-generator/og_wishes.cjs` | Share images (Playwright) → `res/meta/<slug>.png` |
| `tools/page-generator/build_taxseason.sh` | The one build script: generators → wiring → theme/header/menus pipeline |
| `assets/css/wish.css` | Shared wish-page + hub styles (linked before theme.css; was a 14 KB inline `<style>` per page). Bump `WISH_CSS` `?v=` in `p_wishes.py` when it changes |
| `tools/page-generator/wish_tips.py` | Occasion money-tip card after the card maker: occasion → tip line (en/hi/bn) → 1–2 calculators |
| `tools/page-generator/wish_links.py` | Tools grid + "next step" calculators per occasion (intent map) |
| `assets/js/wish-card.js` | Card maker, copy/use/WhatsApp handlers, personalised links (`?to=&from=&w=`), countdown, GA4 events, UTM links |
| `tools/page-generator/cards_wishes.cjs` | Static sample-card WebP per page → `res/wishes/` (poster image + image sitemap) |
| `tools/page-generator/p_editorial.py` | Editorial policy page (en/hi/bn) |
| `res/wishes/ics/*.ics` | Calendar files per occasion + `festivals*.ics` for the whole year (written by `p_wishes.py`) |
| `scripts/qa-wishes.cjs` | Pre-publish QA gate (Section 13) |
| `docs/WISHES-YEARLY.md` | Yearly refresh steps |
| `docs/WISH-PAGES-HANDOFF.md` | This blueprint |

*Version 1.0 · 26 December 2026. Update it when the system changes; keep Sections 4, 9 and 13 in sync with the validator and generator.*
