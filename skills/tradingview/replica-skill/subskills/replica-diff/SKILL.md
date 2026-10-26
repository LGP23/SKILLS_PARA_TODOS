---
name: replica-diff
description: Compares an app clone against the original: feature parity score + screenshot layout diff that ignores colour.
---

# replica-diff

Two standard-library Python tools, no installs:
- `python3 parity.py replica/features.csv` — feature parity + missing list.
- `python3 imgdiff.py original.png clone.png --out diff.png` — screenshot layout diff (ignores colour).

## What parity means
Parity = does the same job, not looks the same. Feature score = can a user do everything they could in the original. Layout score checks structure (info in same places/hierarchy) because that's what makes a switcher feel at home. Ignores colour on purpose (replica-brand changes every colour). Do not chase pixel parity with the original — its exact look is trade dress, changes before launch.

## Step 1: feature parity
Ensure `replica/features.csv` current (clone column: yes/partial/no/skip). `python3 parity.py replica/features.csv` weights must 3, should 2, could 1, partial = half, skips `skip` and rows where original=no, prints score, must-haves done/total, weakest areas first, missing list in build order. Must-haves not done = not shippable, and it says so.

## Step 2: layout diff
Same viewport (1440x900 desktop, 390x844 mobile), same state. Original screenshots in `replica/screens/`, clone's in `replica/clone-screens/`. Layout mode = edge maps + grid cell comparison, score 90+ matches, 75+ close, 50+ partly, different. `--mode pixel` = exact comparison for clone regressions only.

## Step 3: behaviour diff
Walk each flow in both apps: clicks to finish core flow, error handling, what's remembered between visits, emails. Write each difference: flow, original does, clone does, fix or keep.

## Step 4: report
`replica/parity.md`: overall score, feature score, layout score per screen, missing features in build order, behaviour differences, verdict:
- not shippable: any must-have missing, or open S1 bug
- shippable: all must-haves done, feature score 80+, no open S1/S2
- better than original: shippable + entrepreneur fixes

Output: `replica/parity.md`, diff images, top 5 things to build next. Next: `/replica-build` for gaps, or `/replica-entrepreneur` if parity is there.
