# Rigid — MVP Specification

**Status:** Draft v0.1 · 3 Dec 2026 · Owner: [Founder name]
**Product:** Rigid (working name, formerly Heartwood; trademark not yet checked, see §11 #6). Field-first business software for small US tree care companies.
**Hosting:** Google Cloud. **Repo:** `saajunaid/rigid` (formerly `saajunaid/heartwood`).

---

## 1. Goal and how we'll know it worked

**MVP goal:** 3–5 real tree companies (design partners) run their whole job loop in Rigid every week, from first call to paid invoice. They stop using paper, texts and spreadsheets for it.

**Exit criteria for the MVP (all must be true):**
| Metric | Target |
|---|---|
| Design partners active weekly | ≥ 3 for 4 consecutive weeks |
| Jobs that go lead → paid inside Rigid | ≥ 80% of each partner's jobs |
| Time to build an estimate on site (3–5 trees) | ≤ 5 minutes |
| Field actions lost while offline | 0 |
| Partners who say they'd pay the proposed price | ≥ 3 |

**Not the goal:** feature parity with ArborNote, Granum/SingleOps or Arborgold.

## 2. Users

| Persona | Who | Where they use it | What they need |
|---|---|---|---|
| **Owner-estimator** | Runs a 1–10 person company; does sales and quotes | Phone in the yard, laptop at night | Fast quotes that win; see money owed |
| **Crew lead** | Runs the truck, 2–4 climbers/groundies | Phone, gloves on, poor signal | Today's job, which trees, what work; mark done with photos |
| **Office / spouse** | Books jobs, chases payments | Laptop | Schedule, invoices, QuickBooks |
| **Client** (homeowner, HOA, church) | Pays for the work | Phone, no login | See the proposal, sign, pay |

Assume none of them will read a manual.

## 3. Scope

### 3.1 In the MVP (the core loop)
1. **Leads**: capture by hand or from a public web form; one inbox.
2. **Clients and properties**: a client can have many properties.
3. **Map estimate**: satellite map of the property; pin trees; record species, DBH, height, health, work type, price, photos, voice note.
4. **Price book**: work types with a price formula per company (e.g. `rate × DBH + base`). Manual override per line.
5. **Proposal**: branded PDF and web link with the tree map and line items. The client approves and e-signs on their phone, no login.
6. **Schedule**: drag approved jobs onto crew × day. Crews are simple named groups.
7. **Crew app (offline)**: today's work orders; tick each tree done; after-photos; complete the job, all with no signal.
8. **Invoice and payment**: invoice auto-created on completion; card and ACH via Stripe Connect; text or email a pay link.
9. **QuickBooks Online sync**: push customers, invoices and payments (one-way, Rigid → QBO).
10. **Dashboard**: pipeline by stage, open proposal $, unpaid $, today's crews.
10b. **Reports**: fixed overview plus a custom report builder (measure × split-by × date range × filters for crew, service, lead source, client type; chart or table; save; CSV export; optional scheduled email).
11. **Company setup**: logo, colors, terms text, users, roles (Owner, Office, Crew).

### 3.2 Deliberately out of the MVP (with when to revisit)
| Feature (seen in ArborNote's demo or elsewhere) | Why not now | Revisit |
|---|---|---|
| LiDAR height/DBH measurement | Needs native iOS ARKit work | After first paying customers |
| Plant health care (PHC) programs and chemical logs | Different buyer and workflow | Expansion module 1 |
| Multi-year maintenance plans | Mostly commercial/municipal buyers | Expansion |
| Tree risk assessment (ISA TRAQ) forms and inspection history | Valuable, but not part of the loop | Fast follower (v1.1) |
| Reports beyond the dashboard (species mix, age distribution, production) | Low value for small crews | v1.2 |
| Shapefile / GIS export, municipal inventories | Municipal segment | Expansion |
| Equipment tracking, time tracking with meal and rest breaks | Payroll complexity varies by state | v1.2 |
| Multi-company account switching | Agencies and franchise groups | Expansion |
| HubSpot integration, public API | Larger customers | Expansion (keep the seams, §7) |
| Storm mode (hazard triage, surge pricing) | Strong wedge but needs the loop first | v1.1, ship by Q3 (hurricane season) |
| AI: photo-to-species, voice-to-line-item | Nice demo, unproven value | Experiment after MVP |

### 3.3 What ArborNote's demo showed, as reference (Sep 2025 recording)
Mobile: add project (market, client, address, current location) → satellite map with numbered pins → species picker (botanical names) → tree form: species, height range, DBH range, health %, tag #, location, hardscape damage, quantity, notes. General tree care: objective, price, man-hours, timing, frequency. Plant health care block, inspection (preliminary/final), photos, dictation.
Web: dashboard (recent projects, proposal pipeline by status with $, recent activity, today's estimator appointments and work orders), project map with species and marker filters, tabs (Map / General Tree Care / Line Item / Photos), actions (edit, move, proposal, multi-year plan, work order, clone, groups, export Excel / shapefile / map / photos / inspection), shareable tree page with work history and inspections (tree risk, residual risk), work-order scheduler, reports (species by quantity, work history by species/objective/month, age distribution, health, sales history, lead source, invoicing, production).
Pricing shown: Basic $50/mo (+$25 per user, about 25 trees per site), Essential $200 (+$110), Landscape $200 (+$110), Enterprise $300 (+$125).

**Our take:** copy the tree data model (it's the industry vocabulary). Do not copy the dense desktop UI or the per-user pricing.

## 4. Core flows and acceptance criteria

### F1 Lead → estimate
- Owner taps **New lead**, enters name, phone, address (with autocomplete) and a note → **Create estimate**.
- *AC:* a lead from the public web form appears in the inbox within 10 seconds. Duplicate phone numbers are flagged, not blocked.

### F2 Map estimate (offline-capable)
- The satellite map opens centered on the property. Tap to drop a pin, and a bottom sheet opens with the tree form. Save → the line item appears and the total updates.
- Fields: species (search, common and botanical, US list), DBH (in), height (ft), health (Good/Fair/Poor/Dead), work type (from the price book), quantity, price (computed, editable), notes, voice note (transcribed), photos (≥ 1 encouraged).
- *AC:* a 5-tree estimate takes ≤ 5 minutes for a trained user. It can be built with no signal if the map tiles for the property were opened once online. Pins stay where dropped (±1 m).

### F3 Proposal and e-sign
- **Send** → the client gets SMS + email with a link → mobile page with the logo, map, line items, terms → client may untick optional items → signs → **Approve**.
- *AC:* the audit trail stores IP, user agent, timestamp, the document hash and the signature image (enough for the ESIGN Act / UETA). The PDF is regenerated with the signature. The owner gets a push notification.

### F4 Schedule
- Week grid of crews × days; drag (desktop) or tap-then-tap (mobile) an approved job onto a slot. Multi-day jobs span slots.
- *AC:* the crew sees the job in their app at the next sync. A conflict warning appears if a crew is double-booked over its capacity in hours (estimated man-hours, sum of line items).

### F5 Crew work order (offline-first)
- The crew app lists today's jobs → open one → map + checklist of trees → tick done, add after-photo, note → **Complete job**.
- *AC:* every action works in airplane mode. Changes queue locally, survive the app being killed and sync automatically when signal returns. A clear banner shows the offline state and the number of queued changes. Photos upload in the background and resume after interruption.

### F6 Invoice and pay
- Completing a job creates an invoice from the approved lines (editable by Owner/Office). **Take payment** (card on the phone via Stripe) or **Send pay link**.
- *AC:* the payment webhook marks the invoice paid within 30 seconds. A receipt is emailed. The invoice and payment are pushed to QuickBooks Online. Partial payments and deposits are supported.

## 5. Data model (Postgres + PostGIS)

Every table has `id uuid pk`, `tenant_id uuid not null`, `created_at`, `updated_at`, `deleted_at` (soft delete). Row-level security is enforced on `tenant_id`.

```
tenant(id, name, logo_url, brand_color, timezone, terms_md, stripe_account_id, qbo_realm_id, plan)
user(id, tenant_id, email, phone, name, role[owner|office|crew], auth_uid)
crew(id, tenant_id, name, color)  ·  crew_member(crew_id, user_id)
client(id, tenant_id, name, phone, email, type[residential|commercial|hoa|municipal], source)
property(id, tenant_id, client_id, address, geom geography(Point), parcel geom (nullable))
lead(id, tenant_id, client_id?, property_id?, raw jsonb, source, status, priority)
job(id, tenant_id, property_id, number, status[draft|sent|approved|scheduled|in_progress|done|invoiced|paid|lost], total_cents)
tree(id, tenant_id, property_id, geom geography(Point), species_id, dbh_in, height_ft, health, tag, notes)   -- trees persist across jobs (future inventory)
line_item(id, tenant_id, job_id, tree_id?, work_type_id, qty, price_cents, manhours, optional bool, accepted bool)
work_type(id, tenant_id, name, formula jsonb {rate_per_dbh, base, min}, default_manhours)
species(id, common_name, botanical_name, region_tags[])   -- global, not tenant-scoped
photo(id, tenant_id, owner_type, owner_id, gcs_path, taken_at, geom, kind[before|after|general])
proposal(id, tenant_id, job_id, version, pdf_path, public_token, sent_at, viewed_at, signed_at, signature_path, audit jsonb)
schedule_slot(id, tenant_id, job_id, crew_id, date, start_time?, est_hours)
invoice(id, tenant_id, job_id, number, status, total_cents, due_date, qbo_id)
payment(id, tenant_id, invoice_id, stripe_pi_id, amount_cents, method, status)
event(id, tenant_id, actor_id, entity, entity_id, type, payload jsonb)   -- audit log, feeds activity view and webhooks
```

**Design rules:** money in integer cents. Trees belong to properties, not jobs (this is the seam for inventory and multi-year plans). Statuses are enums with transitions validated in one place (`domain/job_state.py`).

## 6. Architecture

```
[React app: web + Capacitor iOS/Android]
   │  local SQLite (PowerSync client)  ◄── offline reads and writes
   ▼
[PowerSync service] ◄──logical replication── [Cloud SQL Postgres 16 + PostGIS]
   │ uploads queued writes                         ▲
   ▼                                               │
[FastAPI on Cloud Run] ── validates writes ────────┘
   ├─ Cloud Storage (photos, PDFs; signed URLs)
   ├─ Cloud Tasks (PDF render, SMS/email, QBO sync, retries)
   ├─ Stripe Connect (webhooks → /webhooks/stripe)
   ├─ QuickBooks Online API (OAuth per tenant)
   ├─ Twilio (SMS), Postmark (email)
   └─ Speech-to-text for voice notes (Google Speech-to-Text)
Auth: Identity Platform (Firebase Auth) → JWT → FastAPI + PowerSync
```

| Layer | Choice | Why / note |
|---|---|---|
| Frontend | React 19, Vite, TanStack Router + Query, shadcn/ui, Tailwind | Your standard template |
| Native shell | Capacitor 7 | One codebase → App Store/Play; native camera, background geolocation, push |
| Offline sync | **PowerSync** (managed or self-hosted on Cloud Run) | Postgres-backed local-first sync; don't build your own. Check its Capacitor/SQLite support in week 1. Fallback: ElectricSQL |
| Maps | MapLibre GL JS. Base imagery: **USGS NAIP** (public domain, 0.6–1 m, leaf-on), cached per property for offline use and AI tree detection. Optional sharper layer later from a paid aerial provider whose licence allows offline use and analysis | **Do not use Google Map Tiles for this product:** its policy bans offline use and object detection, which are two of our differentiators. Esri World Imagery only allows offline use via Esri software |
| API | FastAPI (Python 3.12), SQLAlchemy 2, Alembic, Pydantic v2 | Your stack |
| DB | Cloud SQL for PostgreSQL 16 + PostGIS | Replaces SQL Server: geospatial support and no licence cost |
| Files | Cloud Storage, signed upload URLs from the client | Photos never pass through the API |
| Jobs | Cloud Tasks → FastAPI worker endpoints | Retries and idempotency keys |
| PDF | WeasyPrint in a worker | HTML templates shared with the web proposal |
| Payments | Stripe Connect (Express accounts) | Each tree company is a connected account; platform fee = revenue line |
| SMS | Twilio | **US A2P 10DLC registration is required** for business texting: start it in week 1 (it takes weeks) |
| CI/CD | GitHub Actions → Artifact Registry → Cloud Run, using Workload Identity Federation (no keys) | |
| Secrets | Secret Manager | |
| Observability | Cloud Logging + Error Reporting; Sentry on the client | |

**Environments:** `dev` (shared, auto-deploy from `main`), `prod` (manual promote). Separate GCP projects.

## 7. Seams kept open for expansion
1. **Multi-tenant from row one:** `tenant_id` + RLS. Never a database per customer.
2. **Modules behind flags:** `tenant.features jsonb` controls PHC, inventory, storm mode, municipal. The UI and API check flags, not plan names.
3. **Trees are first-class and persist on properties**, so inventory, risk assessments and multi-year plans are additions, not rewrites.
4. **Event log + outbound webhooks:** every state change writes `event`. Webhooks and integrations (HubSpot, Zapier) read from it.
5. **Public API = the same FastAPI**, versioned `/v1`, with per-tenant API keys added later.
6. **Pricing is data** (`work_type.formula`), so landscape and PHC price books don't need code changes.
7. **i18n-ready strings** (Spanish matters for US crews) and unit handling (inches/feet stored as numbers).

## 8. Security and compliance (MVP level)
- RLS on every tenant table; API tests try cross-tenant access and must fail.
- Public proposal and pay links use unguessable tokens (≥ 128-bit), expire, and can be revoked.
- No card data touches our servers (Stripe Elements / Terminal / Tap to Pay).
- Daily Cloud SQL backups + point-in-time recovery; GCS versioning on the photo bucket.
- PII: client names, addresses and phones only. Privacy policy and terms before the first paying customer.
- Not needed yet: SOC 2. Revisit when a customer with 100+ users asks.

## 9. Repo layout (monorepo)
```
chipper/
  apps/web/            React app (also the Capacitor web root)
  apps/mobile/         Capacitor config, native projects (ios/, android/)
  services/api/        FastAPI (app/, domain/, adapters/, workers/, tests/)
  packages/schema/     Shared TS types generated from the OpenAPI spec
  infra/               Terraform for GCP (projects, Cloud Run, SQL, buckets, IAM)
  db/migrations/       Alembic
  demo/                Clickable prototype used in investor meetings
  SPEC.md  CLAUDE.md  README.md
```

## 10. Build plan (small team, new to the domain, Claude Code as pair)

| Weeks | Milestone | Done when |
|---|---|---|
| 0 | **Before any code:** sign 3 design partners (from current leads), ride along on 2 estimates, collect their real price lists and a sample proposal. Start Twilio 10DLC and Stripe Connect platform setup | Partners named; price books in hand |
| 1–2 | Skeleton: auth, tenants, RLS, CI/CD to Cloud Run, PowerSync spike on a real phone in airplane mode | A record created offline on iPhone syncs to Cloud SQL |
| 3–4 | Clients, properties, map estimate (F1–F2), price book | A partner builds a real estimate on site |
| 5–6 | Proposal PDF + client e-sign page (F3) | A real client signs a real proposal |
| 7–8 | Schedule + offline crew app (F4–F5) | A crew completes a job with no signal |
| 9–10 | Invoice, Stripe, QuickBooks (F6) | First real payment collected |
| 11–12 | Hardening, onboarding, data import (CSV), App Store / Play release | All §1 exit criteria tracked weekly |

**Ways to work:** one feature branch per flow; acceptance criteria above become Playwright (web) and pytest (API) tests before the feature is called done. Weekly 30-minute call with each design partner. Ship to them every week.

## 11. Risks and open questions
| # | Risk / question | Plan |
|---|---|---|
| 1 | Team has no tree-care experience | Paid arborist advisor (equity); ride-alongs in week 0; partners approve the species list and the work types |
| 2 | Offline sync on Capacitor/iOS is the hardest technical part | Spike in weeks 1–2 before building features on it; fallback is ElectricSQL or a simple outbox queue |
| 3 | Treezi and Tree Life 360 already target small crews | Interview partners on why they didn't pick those; win on offline, payments and crew UX |
| 4 | NAIP is only 0.6–1 m and refreshed every few years: fine for mature canopies, weak for small trees | Test AI tree detection on design partners' properties in week 1; price a sharper paid aerial layer if needed |
| 5 | Payments economics | Model Stripe Connect fees vs platform fee before setting the price |
| 6 | Name "Rigid" (renamed from Heartwood, Dec 2026) not yet trademark-checked. It sounds the same as **RIDGID**, a well-known tool brand that arborists also buy from, so the risk of a confusion claim is real | USPTO search and a trademark attorney's view before buying a domain or filing |
| 7 | Which state first? | Default Florida (storm demand, leads). Confirm with partners |

## 12. Glossary (for a team new to the trade)
- **DBH:** diameter at breast height (4.5 ft above ground), in inches. The main size measure for pricing.
- **Crown clean / raise / reduction:** pruning types. Remove dead wood / lift low branches / reduce height or spread.
- **Stump grind:** grinding the stump below grade after removal.
- **Cabling/bracing:** hardware that supports weak branch unions.
- **PHC:** plant health care (fertilising, pest and disease treatments).
- **ISA / TRAQ:** International Society of Arboriculture / its Tree Risk Assessment Qualification.
- **ANSI A300 / Z133:** US standards for tree care practices / arborist safety.
- **TCIA:** Tree Care Industry Association (trade body; runs the TCI EXPO).
