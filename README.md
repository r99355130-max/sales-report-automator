# Coding Portfolio — Sample Projects

Two working pieces to show range: front-end (a live, styled website) and back-end/automation (a practical Python script). Together they cover the two most common freelance coding requests: "build me a site" and "automate this manual task."

---

## Project 1: Landing Page — Ironframe Cycle Works
**File:** `landing-page-sample.html`
**Use for pitching:** small businesses needing a website, landing page, or booking page

A single-file, fully responsive landing page for a fictional bike repair shop. Open the file directly in any browser — no setup needed.

**What it demonstrates:**
- Clean, custom design (not a generic template look)
- Responsive layout that works on mobile
- Interactive elements (hover states, working CTA buttons)
- Real structure a small business would actually need: services + pricing, process explanation, contact/booking section

**How to use this for pitching:**
Send the file (or host it free on Netlify/GitHub Pages and send the live link) alongside a message like:
> "Here's an example of a small business site I built — I can build something similar for you in about a week."

**To host it live for free (recommended — links convert better than attachments):**
1. Go to [netlify.com/drop](https://app.netlify.com/drop)
2. Drag the HTML file in
3. You get a live URL instantly — use that in your pitches

---

## Project 2: Sales Report Automator
**Files:** `sales_report_automator.py`, `sample_sales.csv`, `summary_output.csv`

A Python script that takes a raw sales CSV and automatically generates a clean revenue summary — total sales, category breakdown, top products, and best-selling day — both as a console report and an exportable CSV.

**Why this is a strong portfolio piece:** most small business owners have sales data sitting in a POS export or spreadsheet that nobody looks at properly. "I'll automate your weekly sales summary" is a real, easy-to-sell service, and this script is proof you can build it.

**How to run it:**
```bash
pip install pandas
python sales_report_automator.py sample_sales.csv --output summary.csv
```

**Sample output (from the included sample_sales.csv):**
```
==================================================
SALES SUMMARY REPORT
==================================================

Total Revenue:  ₹66,120.00
Total Units Sold: 221
Best Day: 2026-06-05 (₹16,650.00)

--- Revenue by Category ---
  Coffee               ₹39,150.00
  Beverages            ₹16,740.00
  Merch                ₹7,350.00
  Accessories          ₹2,880.00

--- Top 5 Products ---
  Espresso Blend 250g       ₹29,250.00
  Cold Brew Bottle          ₹16,740.00
  Single Origin 250g        ₹9,900.00
  Ceramic Mug               ₹7,350.00
  Filter Papers             ₹2,880.00
```

**How to use this for pitching:**
Show the script and this output as proof of concept, and offer to adapt it to a client's actual sales export format. This is a great one for direct outreach to small shop owners, cafes, or online sellers.

---

## Putting these on GitHub (recommended)

A free GitHub account makes both projects easy to share as live links:
1. Create a GitHub account if you don't have one
2. Create a new repository (e.g., `freelance-portfolio`)
3. Upload both project folders
4. For the landing page, enable **GitHub Pages** (Settings → Pages) to get a free live link
5. Add a short description to each repo — this becomes your credibility when clients check your profile

Having live, working links (not just screenshots) is one of the biggest trust signals for a freelancer with no reviews yet.
