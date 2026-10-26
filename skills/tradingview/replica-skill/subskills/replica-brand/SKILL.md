---
name: replica-brand
description: Names and rebrands an app clone so it is the user's own: name candidates, trademark/domain/store/handle checks, new palette, logo brief, voice, sweep tool.
---

# replica-brand

Nothing launches under the original's identity. This skill is the line between "a clone" and "your app". Always runs before `/replica-launch`.

## Tool
`python3 sweep.py . --avoid "Original Name,Its Company" --domains original.com --colors "#006bff"` or `--config replica/brand.json`. Writes `replica/brand.md` and `replica/brand.json`.

## Step 1: the name
Read angle from `replica/fixes.md`. Generate 20 candidates (descriptive, compound, invented, metaphor, verb), cut to 5 filters: not confusingly similar to original or other apps in category (trademark test), short/spellable, no awkward meaning in big languages, says something about angle or doesn't fight it.

## Step 2: the checks (run, not assumed)
Per candidate, a row per check, mark "to run" or result + date run. Never write "available" for a check nobody ran: US trademark (tmsearch.uspto.gov, classes 9/42), EU (euipo.europa.eu eSearch / TMview), Canada (ised-isde.canada.ca), global (WIPO Global Brand Database), domain (whois/registrar), App Store and Play search, handles (X/Instagram/TikTok/GitHub), web search "name + category". Screening only — lawyer for proper clearance before spending money.

## Step 3: palette
New palette into same token roles replica-design set up. Primary brand hue from different family than original's. `python3 ../replica-design/contrast.py replica/design/tokens.json` — zero AA failures. Add original's brand colours to brand.json so sweep catches survivors.

## Step 4: logo brief
Brief for whoever makes it: idea in one line tied to name/angle; mark type (wordmark/symbol+wordmark/monogram); works at 16px favicon and 1024px app icon; deliverables SVG, app icon 1024x1024 no transparency for iOS, favicon set, social image 1200x630; must not resemble original's mark (no shared shape/colour pair/letterform trick). Put original's logo next to drafts and check.

## Step 5: voice
Three words for how it sounds (with what each does not mean), five do/don't pairs. Rewrite 10 most-seen strings (sign up, empty states, main button, confirmation, error) in that voice. All fresh, none echoing original's phrasing.

## Step 6: the sweep
Replace placeholder names/colours/strings. Then `python3 sweep.py . --config replica/brand.json` — searches file contents and file names for original's name (inside identifiers too), domains, colours; skips .git, node_modules, build output, lock files, binaries, replica/ planning folder. Exit 1 = something left. Fix until clean. Check by eye: favicon, page titles, email templates, OG image, app icon.

Output: `replica/brand.md`, `replica/brand.json`, updated tokens, rewritten strings, clean sweep. Next: `/replica-launch`.
