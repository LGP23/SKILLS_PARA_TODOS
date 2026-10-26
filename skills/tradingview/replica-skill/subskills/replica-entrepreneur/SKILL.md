---
name: replica-entrepreneur
description: Researches the app being cloned and reads what real users say in public reviews; ranks what they hate, missing, unsolved; turns into fix plan + positioning angle.
---

# replica-entrepreneur

A straight copy has no reason to exist. This finds the reason: what the original's users hate, in their own words, fixes it in yours.

## Rules (non-negotiable)
- Never fabricate: no invented reviews, quotes, ratings, counts, users, sources. If a source can't be reached, say so. If 14 reviews, say 14.
- Every quote verbatim + linked (URL of review/thread). `reviews.py` drops rows without a link.
- Reading, not scraping: read review pages as a person, copy rows into the sheet. No scraping libraries against stores/sites whose terms forbid it. Official public feeds/APIs fine within terms (Apple customer reviews RSS, HN Algolia API, Reddit official API under its terms).
- No fake reviews ever (illegal in US FTC 2024 rule and many other places).
- Reviewers are not testimonials: their words are research, do not put on landing page.

## Step 1: collect
Aim 100+ reviews across 3+ sources, recent first: App Store, Google Play, G2/Capterra/Trustpilot, Reddit ("X alternative", "switched from X", "X sucks"), Hacker News, original's public roadmap/feature board, its changelog. Each row in `replica/reviews.csv`: source,url,date,rating,text (copied exactly). Read 3- and 4-star reviews too.

## Step 2: rank
`python3 reviews.py replica/reviews.csv --out replica/feedback.md`. Sorts into themes (`themes.json`, edit for category), weights low ratings + recent higher, marks themes <3 reviews or 1 source as thin, lists requests in users' words, surfaces low ratings matching no theme (read by hand — often the best part).

## Step 3: three lists
From feedback.md, write three ranked lists (problem in one line, how many reviews, how many sources, 1-2 linked quotes):
1. What they hate (complaints about things app does).
2. What is missing (features people ask for by name).
3. What is unsolved (whole jobs/groups ignored — these become positioning).
Thin themes listed as thin.

## Step 4: fix plan
Pick top 5-8 by evidence × fix cost. Each: what to build/change, size (S/M/L), which skill does it, evidence. Add each to `replica/features.csv` as row with original=no. Pricing/billing complaints to `/replica-launch`.

## Step 5: angle
Three positioning options grounded in top theme:
`For {{who}} who {{hate this about the original}}, {{your app}} {{does this instead}}. Evidence: {{theme}}, {{n}} reviews across {{n}} sources.` Recommend one. Do not put original's name in app name/ads/store listing.

Output: `replica/reviews.csv`, `replica/feedback.md`, `replica/fixes.md` (three lists, fix plan, angle), new rows in features.csv, summary stating sample size. Next: `/replica-brand`.
