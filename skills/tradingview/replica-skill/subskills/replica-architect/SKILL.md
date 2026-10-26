---
name: replica-architect
description: Plans the stack, database schema and API for an app clone, from the recon map replica-recon wrote.
---

# replica-architect

Reads `replica/recon.md` and `replica/features.csv`. Writes `replica/architecture.md`.

## Step 1: the stack
Use the user's stack if they have one. Default: Next.js (App Router) + TS, Tailwind, Expo (mobile), Postgres (Supabase/Neon), Drizzle/Prisma, Supabase Auth/Auth.js, Stripe, Resend/Postmark, Vercel Cron/Inngest/Trigger.dev, Supabase Storage/R2, Vercel. One database, no microservices.

## Step 2: the schema
SQL with uuid PKs, created_at/updated_at, owner column on user-owned tables, FKs with on-delete rules, indexes on FKs and filter/sort columns, enums/check constraints, timestamptz UTC, money as integer cents + currency, access rules (RLS or per-query auth).

## Step 3: the API
One route per flow: method path | what it does | who can call | input | output | flow. Webhooks in/out, background jobs. Official public APIs with user's own keys only — never the original's private endpoints.

## Step 4: the parts that bite
Time zones/DST, idempotency, race conditions, rate limits, file size limits, search, realtime, offline, email deliverability, multi-tenancy, GDPR deletion.

## Step 5: build order
1. Vertical slice (core loop end to end, ugly).
2. Must-haves from features.csv by area.
3. Should-haves, then could-haves.
4. Entrepreneur fixes once it has run.

Output: `replica/architecture.md`, SQL, summary. Next: `/replica-design`.
