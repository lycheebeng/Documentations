---
title: "App verification setup checklist"
date: 2026-12-16
tags: [claude-code, verification, testing, project-setup]
---

# App verification setup checklist

> "Your app might need a seeded database, a test user, and a way to link to every obscure state. Have Claude build these for you before the next feature, so all future sessions can benefit. On desktop, Claude can verify its changes in the Browser pane. In the terminal, try /verify."

The point: make the app easy for Claude to start, log into and drive to any screen, so it can check its own changes. Build this once in the first session; every later session reuses it.

## Terms

- **Seeded database**: a database filled with sample data by a script you can rerun, so the app always starts in the same realistic state instead of an empty one.
- **Test user**: a fake account the seed creates (e.g. `admin@test.local`), so Claude can log in locally without your real account.
- **Link to every obscure state**: a URL or dev page that jumps straight to hard-to-reach screens (empty cart, payment failed, session expired, first-time user).

## Seed tools by stack

| Stack | Where the seed lives |
|---|---|
| Prisma | `prisma/seed.ts`, run with `npx prisma db seed` |
| Django | fixture files, loaded with `manage.py loaddata` |
| Rails | `db/seeds.rb`, run with `rails db:seed` |
| Supabase | `supabase/seed.sql`, runs on `supabase db reset` |
| Plain SQLite | a `seed.sql` file loaded with one command |

## Checklist (ask Claude for this before the first feature)

- [ ] **Seed script** with realistic data that covers edge cases: empty, full, error and permission states.
- [ ] **Reset command** that wipes and re-seeds in one step, e.g. `npm run db:reset`.
- [ ] **Test users** for each role (admin, normal, suspended). Logins live in the seed or `.env.example`, never in real config.
- [ ] **State shortcuts**: a dev-only page (e.g. `/dev/states`) or URL settings that open each important state, switched off in production.
- [ ] **Note in `CLAUDE.md`**: how to run it, e.g. "`npm run db:reset && npm run dev`, log in as `admin@test.local`". This matters most: it is how a new session finds out the rest exists.

## How it gets used

1. Reset and seed the database.
2. Start the app.
3. Log in as a test user.
4. Open the screen the change affects.
5. Check the change:
   - **Desktop app:** Claude clicks through the app in the Browser pane.
   - **Terminal:** run `/verify`. It runs the app, tries to break the change, and reports PASS / FAIL / BLOCKED / SKIP with the output it captured. It also saves how it started the app as a project `verify` skill.
