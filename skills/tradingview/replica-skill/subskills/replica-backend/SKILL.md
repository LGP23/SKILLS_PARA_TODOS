---
name: replica-backend
description: Builds the backend of an app clone: auth, database migrations/access rules, Stripe payments, email, jobs, third-party integrations via official APIs only, plus security checklist.
---

# replica-backend

Reads `replica/architecture.md`. Writes migrations and server code, keeps `replica/backend.md` checklist current.

## Rules
- Official public APIs only, with user's own keys. Never the original's private endpoints, never its OAuth client, never proxy through it.
- User creates accounts and keys. Claude never signs up, never types password/card/live key. User creates Stripe/Supabase/Resend/Google Cloud project, puts keys in `.env.local`. Claude writes `.env.example` with variable names and no values.
- Test mode first: Stripe test keys and test cards until replica-deploy.

## Auth
Email sign up with verification, password reset, magic link if original has it. OAuth (Google/Apple) with user's own developer apps. Sessions: http-only secure cookies. Sign out everywhere. Roles/teams (owner/admin/member) with one "can this user do this to this record" function. Account deletion that actually deletes.

## Database
Migrations from architecture.md, checked in, run by script. Access rules on every table (RLS on Supabase, or auth function in every query; test with second user gets nothing). Seed script with realistic fake data (no real people). Backups on.

## Payments
Stripe Checkout for sign up to plan, Customer Portal for changes/cancelling. No card forms. Webhooks: verify signature, store event id, idempotent handlers (Stripe retries). Handle checkout.session.completed, customer.subscription.updated, customer.subscription.deleted, invoice.payment_failed. Subscription status in your DB, updated by webhooks, read by app — never trust client. Cancelling is one click.

## Email and jobs
Transactional email via Resend/Postmark from your own domain, fresh templates. Jobs for time-based items (reminders, digests, sync, cleanup) with retries and dead-letter log. Times in UTC, shown in user's zone.

## Integrations
Official API per integration, fewest OAuth scopes, provider review process, rate limits. Google Calendar scopes need Google OAuth verification before public launch (weeks) — start early, write in backend.md.

## Security checklist
- secrets only in env vars, `.env*` in `.gitignore`, nothing in client bundles
- input validated on server (zod or similar) on every route
- authorization checked on every read/write, tested with second user
- rate limits on auth, sign up, anything sending email/SMS
- webhooks verify signatures
- uploads: size/type limits, served from separate domain or bucket
- no user data in URLs or logs
- dependencies audited (`npm audit`)
- privacy policy lists every processor (Stripe, Resend, host, analytics)

Output: working auth/database/payments in test mode, email, integrations, `.env.example`, `replica/backend.md` checklist ticked, feature matrix rows updated. Next: `/replica-test`.
