# Weekly analytics and growth plan (automatic, no GitHub Actions)

Every Monday:

1. **About 07:00 IST: data.** A Google Apps Script attached to a Google Sheet in your own Google account
   (`tools/analytics-apps-script/`) pulls the last closed week from Google Analytics 4 and Search Console. It runs on
   Google's servers for free. You don't need a server, a service account, GitHub Actions or any payment. It writes to
   the sheet:
   - **Latest:** the weekly report. It has headline numbers against the 8,500 visits/day target, a language split,
     traffic sources, Money Hub events, top pages, striking-distance queries (positions 4–15), pages with low CTR for
     their position, new queries and the biggest movers.
   - **KPI log:** one row a week (clicks, impressions, CTR, position, visits). The AdSense column is for you.
   - **Queries** and **Pages:** this week's full Search Console lists with last week's numbers alongside.
   - **Report \<date\>:** a copy of each week's report.

   It also emails you the report.
2. **About 10:15 IST: plan.** A scheduled Claude task reads the sheet through the **Google Sheets connector**. It
   writes the plan (what changed and why, the 3–5 highest-value actions, a check of last week's plan) to a
   **Plan \<date\>** tab and sends it to you as a notification. If there are safe, mechanical fixes, it prepares them on
   a `growth/<date>` branch of fin-cal for your review. This covers titles and descriptions for low-CTR pages and
   internal links. **It never pushes to `main` or `gh-pages`.**

The analytics data stays in your Google account; nothing is committed to the public fin-cal repo.

## One-time setup (about 10 minutes)

### 1. The sheet and the script
1. Create a new Google Sheet named **Nivesguru analytics**, signed in with the Google account that can see your GA4
   property and Search Console property.
2. In the sheet, open **Extensions → Apps Script**.
3. Replace the contents of `Code.gs` with `tools/analytics-apps-script/Code.gs` from this repo.
4. Click the gear (**Project Settings**) and tick **Show "appsscript.json" manifest file in editor**. Go back to the
   editor, open `appsscript.json` and replace it with `tools/analytics-apps-script/appsscript.json`.
5. At the top of `Code.gs`, check:
   - `GA4_PROPERTY_ID`: already set to `358075930`, the nivesguru.in GA4 property. Change it only if you use a different property (GA4 **Admin → Property details**).
   - `GSC_SITE`: keep `sc-domain:nivesguru.in` if Search Console shows a **Domain** property. Use
     `https://nivesguru.in/` for a **URL prefix** property.
6. Save. Choose the function **setup** in the toolbar and click **Run**.
7. Google asks for permission. Because this is your own unpublished script, it shows "Google hasn't verified this
   app". Click **Advanced → Go to (project) (unsafe) → Allow**. The script asks only for read-only Analytics and Search
   Console access, this one sheet, and sending you email.

`setup` runs the first report right away and schedules it for every Monday. Check the **Latest** tab.

### If the API is not enabled
If the run fails with a message like "Google Search Console API has not been used in project … or it is disabled",
link the script to a Google Cloud project where the APIs are on:
1. Go to console.cloud.google.com, create a project (no billing needed) and note its **project number**.
2. Go to **APIs & Services → Library** and enable **Google Analytics Data API** and **Google Search Console API**.
3. Go to **APIs & Services → OAuth consent screen**: choose External, fill in the app name and your email, add
   yourself as a test user, then click **Publish app**. While the app is in Testing mode, Google makes you sign in
   again every 7 days, which would stop the weekly run.
4. In Apps Script → **Project Settings → Google Cloud Platform (GCP) Project → Change project**, enter the project
   number.
5. Run **setup** again and allow access.

### 2. Let the weekly Claude plan read the sheet
In claude.ai, connect the **Google Sheets** connector (Settings → Connectors) with the same Google account. Then tell
Claude in the fin-cal session that it's connected. The weekly scheduled task can only use a connector after it has
been added to the task.

## Running it by hand
- In Apps Script, run **weeklyReport** at any time. It replaces Latest, Queries and Pages, and doesn't add a second
  KPI row for the same week.
- From a computer instead: `scripts/analytics/weekly-report.mjs` does the same with a service-account key (see the
  comments at the top of that file). It writes to `./analytics-data`; don't commit that folder.
