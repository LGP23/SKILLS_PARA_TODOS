---
name: replica-deploy
description: Ships an app clone live on the user's own domain: preflight gate, production services, host/DNS, monitoring, mobile builds.
---

# replica-deploy

Reads everything in `replica/`. Writes `replica/deploy.md` (preflight checklist filled in).

## Rules
- Nothing goes live without the user's go. Show preflight results and ask.
- The user buys and signs in. Claude never buys a domain, enters a card, types a password or pastes a live key. Claude writes exact DNS records, env var names and commands; user does account steps.
- Not until rebranded: sweep must be clean, no exceptions.

## Step 1: preflight
```bash
npx playwright test
python3 ../replica-diff/parity.py replica/features.csv
python3 ../replica-brand/sweep.py . --config replica/brand.json   # exit 0: clean
python3 ../replica-launch/listing.py replica/launch/listing.json   # if shipping to stores
npm run build
```
Plus by hand: no open S1/S2 bugs, privacy policy + terms pages live (list every processor), cookie banner if non-essential cookies in EU/UK, account deletion works, favicon/titles/OG image are yours. Any failure stops deploy — say which and why.

## Step 2: production services
Separate production project for DB (never dev), backups on, migrations run by deploy. Env vars set in host for production matching `.env.example`. Live keys only here. Stripe: live mode, recreate products/prices, production webhook endpoint + signing secret, test one real purchase and refund it. OAuth: add production domain to every provider's redirect URIs/authorised origins; Google scopes needing verification must be approved or only test users sign in. Email: sending domain verified with provider.

## Step 3: host and domain
Default: Vercel for Next.js (Netlify, Cloudflare Pages, Fly, Render otherwise). Connect repo so main deploys and PRs get preview URLs. Domain after user buys it: A @ = host apex IP; CNAME www = host target; TXT verification if asked. Email DNS: SPF (TXT), DKIM (CNAME/TXT), DMARC `v=DMARC1; p=none; rua=mailto:you@yourdomain` then tighten to quarantine. Pick one canonical host (apex or www), redirect the other. HTTPS automatic; check it.

## Step 4: watch it
Error tracking (Sentry or host's), uptime checks on home page + core flow API, logs kept, privacy-friendly analytics (avoids cookie banner), alert to user's email/phone. Do core flow on live site yourself, ask user to do it on their phone.

## Step 5: mobile, if there is an app
Expo: `eas build` then `eas submit` to TestFlight and Play internal testing. Native: Xcode archive to App Store Connect; Gradle bundle to Play Console. User owns developer accounts ($99/yr Apple, $25 once Google). Beta first, then review with listing from replica-launch.

Output: `replica/deploy.md` with every check and result, live URL, DNS records set, what to watch in first week. Next: none — the clone is now an app with your name on it.
