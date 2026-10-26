---
name: replica-build
description: Rebuilds an app screen by screen from the recon map: app shell first, then core flow vertical slice, then every screen with all states.
---

# replica-build

Reads `replica/recon.md`, `replica/architecture.md`, `replica/design/`. Updates `replica/features.csv` (clone column) and `replica/build-log.md`.

## Rules
- Clean room: every line written here, never the original's HTML/CSS/JS/SVGs/images, never load from its domain/CDN, never "view source and adapt".
- Your words: every label/button/empty state/email written fresh.
- Tokens only: no raw hex/pixel values in components.

## Steps
1. Shell: routing for every screen, layout, tokens wired in, primitives, seed data. Commit.
2. Vertical slice: core loop end to end first (e.g., create event type, open public page, book a slot, see on dashboard). Ugly fine, working is the point. Fake data layer with real signatures if backend not done yet.
3. Screen by screen in architecture.md order: read recon row, look at reference screenshot for layout/hierarchy (not pixels), build with primitives + real data, every state (empty/loading/filled/error/no-permission/long content/mobile width), basics (semantic HTML, labels, keyboard, focus, alt text), update features.csv, screenshot at same viewport into `replica/clone-screens/S07.png`, one commit per screen.
4. Build log: one line per screen (ID, date, done/partial, missing, harder-than-expected).

Definition of done per screen: every state + empty/error/loading; works at 390px and 1440px; keyboard-only flow completable; no console errors; no hard-coded copy from original; features.csv updated; screenshot saved.

Output: screens built, feature matrix updated, screenshots saved, summary. Next: `/replica-backend` if data layer still fake, else `/replica-test`.
