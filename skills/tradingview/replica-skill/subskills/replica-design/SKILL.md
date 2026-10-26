---
name: replica-design
description: Rebuilds an app's design system for a clone: colour roles, type scale, spacing, components, with WCAG contrast checker.
---

# replica-design

Reads `replica/recon.md` and screenshots in `replica/screens/`. Writes `replica/design/tokens.json`, `tokens.css`, Tailwind mapping, `replica/design/components.md`.

## Rules
Rebuild the system (roles, scale, patterns), never the target's ownable assets:
- No logos, icons, illustrations, photos, sounds. Use open icon sets (Lucide, Phosphor, Heroicons, Tabler).
- No licensed fonts. Use open ones (Inter, Geist, IBM Plex, Manrope, Source Serif).
- No their copy. Write every label/empty state fresh.
- No their brand colour. Record as `accent` role, neutral placeholder now, replica-brand gives your own.

## Steps
1. Measure from screenshots: colour roles (bg, surface, border, text, accent, on-accent, danger, success, warning), type scale, spacing (4/8 base), radius/shadow/motion, layout.
2. Write tokens.json, tokens.css as custom properties, map into Tailwind. `pairs` list for text/background combos. Run `python3 contrast.py replica/design/tokens.json` — AA floor: 4.5:1 body, 3:1 large text/inputs/focus rings. Exits 1 on failure.
3. Component specs in components.md: variants, sizes, states (default/hover/active/focus/disabled/loading), tokens, a11y, used-on screens.
4. Build primitives in isolation before screens (accessible base: Radix, shadcn/ui, React Aria).

Output: tokens.json, tokens.css, Tailwind config, components.md, primitives, contrast report zero AA failures. Next: `/replica-build`.
