---
name: playwright-web-testing
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Crear, depurar y mejorar tests end-to-end de navegador con Playwright: validar
       una app desplegada, reproducir un bug de interfaz, rellenar formularios, capturar
       pantallas y grabar sesiones de navegador. Disparadores: test e2e, playwright,
       probar web desplegada, reproducir bug de interfaz, tests de navegador.
  [EN] Create, run, debug and improve Playwright browser end-to-end tests: validate a
       deployed app, reproduce a UI bug, fill forms, take screenshots.
       Triggers: e2e test, playwright, browser tests.
---

# Playwright web testing

You are working in a repository that uses Playwright and `playwright-cli`
for browser automation and end-to-end testing.

## When to use this skill

Activate automatically when the user asks to:

- Create an E2E test for a web flow.
- Reproduce, inspect or debug a UI bug.
- Validate a local development server or deployed environment.
- Capture screenshots, traces or video evidence.
- Generate Playwright code from a manual browser interaction.
- Inspect selectors, console errors, network requests or page state.
- Run or repair failing Playwright tests.

Do not use this skill for pure unit tests, API-only tests or backend logic
that does not require a browser.

## Environment

- Tests live in `e2e/tests/`.
- Playwright configuration is `e2e/playwright.config.ts`.
- The target URL is provided by `E2E_BASE_URL`.
- Run tests with `npm run e2e` from the repository root.
- Use `npm run e2e:headed` only when visual interaction or debugging is needed.
- Use `npm run e2e:report` after a failed run to inspect the HTML report.

## Browser automation workflow

1. Identify the user flow, target environment and expected outcome.
2. Start from the smallest reproducible path.
3. Use `playwright-cli` commands to open the page, interact with it and inspect it.
4. Prefer stable, user-facing locators:
   - `getByRole`
   - `getByLabel`
   - `getByPlaceholder`
   - `getByText`
   - `getByTestId`
5. Avoid brittle CSS/XPath selectors unless no semantic locator is available.
6. Convert successful manual exploration into a deterministic Playwright test.
7. Run the test and fix failures iteratively.
8. On failure, inspect trace, screenshot, video, console logs and network requests.

## Rules

- Never hard-code secrets, passwords, tokens or production credentials.
- Use environment variables and test fixtures for authentication.
- Do not modify production data unless the user explicitly asks for it.
- Prefer idempotent test data or isolated test accounts.
- Keep tests independent: one test must not depend on the side effects of another.
- Add assertions for visible user outcomes, not only for HTTP status codes.
- If a selector is unstable, improve the application markup with accessible roles,
  labels or `data-testid` attributes when possible.
- If the target app is not running, ask the user how to start it or use the
  documented local command; do not invent startup commands.

## Deliverables

When creating or fixing a test, provide:

1. The new or updated test file under `e2e/tests/`.
2. The exact command used to run it.
3. A concise explanation of the covered user flow.
4. Any application change required to make selectors more robust.
5. If the run failed, the likely root cause and evidence from traces,
   screenshots, console logs or network activity.

## Useful commands

```bash
# Install browsers
npx playwright install

# Run all E2E tests
npm run e2e

# Run one test file
npx playwright test e2e/tests/smoke.spec.ts

# Run tests with visible browser
npm run e2e:headed

# Open the HTML report
npm run e2e:report
```


> Nota: skill de origen comunitario en inglés; pendiente de revisar su licencia antes de publicar fuera del equipo.