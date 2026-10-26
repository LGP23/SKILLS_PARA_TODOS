---
name: replica-recon
description: Reverse-engineers any app: screens, flows, components, data model. From public pages, screenshots, store listings and your own account.
---

# replica-recon

Reads the target app's public pages (help center, pricing, store listing, public walkthroughs) and your own account if you have one. Writes `replica/recon.md` and `replica/features.csv` (the matrix template).

## Output
`replica/recon.md`: screens, flows, components, inferred data model, `features.csv`. Marks out-of-scope parts (e.g., partner marketplace = their network, not a feature).

## Rules
- Public pages and your own account only. No scraping behind login, no terms violation, no paywall bypass.
- Clean room: do not copy the target's source code, assets, logos, copy or private APIs.

Next: `/replica-architect`.
