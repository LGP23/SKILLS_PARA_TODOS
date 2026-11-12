# Example: login and dashboard smoke test

Objective: verify that a user can log in and see the dashboard.

Steps:

1. Open `E2E_BASE_URL`.
2. Click the login link or button.
3. Fill email and password using accessible labels.
4. Submit the form.
5. Assert that the dashboard heading is visible.
6. Assert that the user menu contains the expected account name.
7. Capture a screenshot only if the test fails or evidence is requested.

Test outline:

```ts
import { test, expect } from "@playwright/test";

test("user can sign in and view dashboard", async ({ page }) => {
  await page.goto("/");

  await page.getByRole("link", { name: "Iniciar sesión" }).click();
  await page.getByLabel("Correo electrónico").fill(process.env.E2E_USER!);
  await page.getByLabel("Contraseña").fill(process.env.E2E_PASSWORD!);
  await page.getByRole("button", { name: "Entrar" }).click();

  await expect(page.getByRole("heading", { name: "Panel" })).toBeVisible();
});
```
