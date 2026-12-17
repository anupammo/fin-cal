# Weekly analytics and growth plan (automatic)

Every Monday:

1. **06:47 IST: data.** The GitHub Actions workflow `weekly-analytics` (`.github/workflows/analytics.yml`) runs
   `scripts/analytics/weekly-report.mjs`. It pulls the last closed week from Google Analytics 4 and Search Console and
   saves the results to the **private** repo `anupammo/nivesguru-data`:
   - `latest.md` and `reports/<week-end>.md`: the weekly report. It has headline numbers against the 8,500 visits/day target, a language split, traffic sources, Money Hub events, top pages, striking-distance queries (positions 4–15), pages with low CTR for their position, new queries and the biggest movers.
   - `raw/<week-end>.json`: the full API responses, for deeper questions.
   - `kpi-log.csv`: one row a week (clicks, impressions, CTR, position, visits). The AdSense column is left for you.
2. **About 10:30 IST: plan.** A scheduled Claude task reads that report and writes `plans/<week-end>.md` in the same
   private repo. The plan covers what changed and why, the 3–5 highest-value actions for the week, and progress to target.
   If there are safe, mechanical fixes, it also prepares them on a `growth/<date>` branch of fin-cal for your review.
   This covers titles and descriptions for low-CTR pages and internal links to striking-distance pages. **It never
   pushes to `main` or `gh-pages`**: nothing goes live without your approval.

Why a separate private repo: fin-cal is public, so anything committed there or printed in its Actions logs is public.
The script prints only counts.

The Google APIs used are free (GA4 Data API and Search Console API; read-only access).

## One-time setup (about 15 minutes, only you can do it)

### 1. Private data repo
Create a **private** GitHub repo `anupammo/nivesguru-data` (empty, or with a README).

### 2. Google Cloud service account
1. Go to console.cloud.google.com and create a project (any name, for example `nivesguru-analytics`). No billing is needed.
2. Go to **APIs & Services → Library** and enable **Google Analytics Data API** and **Google Search Console API**.
3. Go to **IAM & Admin → Service accounts → Create service account** (name: `nivesguru-reports`). Skip the optional role steps.
4. Open the account and go to **Keys → Add key → Create new key → JSON**. A `.json` file downloads. Treat it like a
   password: don't email it or commit it anywhere.
5. Copy the service account's email address (it ends in `iam.gserviceaccount.com`).

### 3. Give that email read access
- **GA4:** go to Admin → **Property access management** → **+** → add the email with the **Viewer** role.
  While you're in Admin, note the **Property ID** under Property details. It's a number like `123456789`, not the `G-YHX88MXWW4` measurement ID.
- **Search Console:** go to Settings → **Users and permissions** → **Add user** → add the email with **Restricted** permission.
  Note whether your property is a **Domain** property (`nivesguru.in`) or a **URL prefix** property (`https://nivesguru.in/`).

### 4. Token for the data repo
On GitHub, go to Settings → Developer settings → **Fine-grained personal access tokens** → Generate new token:
- Repository access: **Only select repositories → nivesguru-data**
- Permissions: **Contents: Read and write** (nothing else)
- Expiry: up to 1 year. Set a calendar reminder to renew it.

### 5. Secrets in fin-cal
Go to fin-cal → Settings → **Secrets and variables → Actions** and add these:
- **Secrets:**
  - `GOOGLE_SA_KEY`: paste the whole content of the JSON key file.
  - `GA4_PROPERTY_ID`: the number from step 3.
  - `DATA_REPO_TOKEN`: the token from step 4.
- **Variables tab** (only if needed): `GSC_SITE` = `https://nivesguru.in/` if you have a URL-prefix property. The default is `sc-domain:nivesguru.in`.

### 6. First run
Once the workflow is on `main`, go to fin-cal → **Actions → weekly-analytics → Run workflow**. A green run means
`nivesguru-data` now has `latest.md`. If it fails, the log says which step: sign-in (the key), 403 (an access grant
in step 3) or the push (the token in step 4).

## Re-running or back-filling
Run the workflow by hand at any time. To run it locally for a past week:
`GOOGLE_SA_KEY="$(cat key.json)" GA4_PROPERTY_ID=123456789 REPORT_DATE=2027-01-12 node scripts/analytics/weekly-report.mjs`
This writes the output to `./analytics-data`. Don't commit that folder to fin-cal.
