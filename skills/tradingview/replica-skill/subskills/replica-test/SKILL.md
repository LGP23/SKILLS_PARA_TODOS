---
name: replica-test
description: Clicks through every flow and tests it for bugs. Writes test plan, Playwright specs, logs bugs by severity.
---

# replica-test

Reads `replica/features.csv` and the 7+ flows from the recon map. Writes `replica/test-plan.md`, Playwright specs for happy paths and edge cases (time zones, slot taken mid-booking, double submit), `replica/bug-report.md`.

## Output
Test plan from flows, Playwright specs, bugs logged by severity until no S1 or S2 is open. `replica/e2e.example.spec.ts` template.

Next: `/replica-diff`.
