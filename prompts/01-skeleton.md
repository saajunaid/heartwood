# Claude Code kickoff prompt: weeks 1–2 skeleton

Paste everything below the line into a new Claude Code session on `saajunaid/heartwood`.

---

You are building Heartwood: field-first business software for small US tree care companies. The repo is `saajunaid/heartwood`.

Read `SPEC.md` and `CLAUDE.md` in full before doing anything; they are the source of truth. Skim `demo-src/template.html` to see the flows the investor demo shows. Use it for reference only: it is a single-file prototype, so don't copy its code.

**This session's goal:** SPEC.md §10, weeks 1–2, the skeleton. Nothing from §3.2.

Work on a branch `feat/skeleton`. Make each item below its own commit, and open a PR at the end.

1. **Monorepo scaffold** per SPEC §9:
   - `apps/web`: React 19, Vite, TypeScript, TanStack Router and Query, Tailwind, shadcn/ui.
   - `apps/mobile`: Capacitor config pointing at the `apps/web` build.
   - `services/api`: FastAPI on Python 3.12, SQLAlchemy 2, Alembic, Pydantic v2, uv for dependencies.
   - `packages/schema`: TypeScript types generated from the API's OpenAPI.
   - `infra/`: Terraform, not applied.
   - Root README with a one-command local start.
2. **Local dev stack** with docker compose: Postgres 16 + PostGIS, a self-hosted PowerSync service (check current PowerSync docs for the image and config), and the Firebase Auth emulator standing in for Identity Platform. One command (`make dev` or a script) starts everything. My dev machine is Windows Server, so keep scripts cross-platform or document the WSL route.
3. **Data layer:**
   - Tables `tenant`, `user`, `client`, `property`, `tree` (geography Point) and `job`.
   - Every table has `tenant_id`, `created_at`, `updated_at` and `deleted_at`. Money is integer cents.
   - Job status is an enum, with all status changes going through one transition function in `domain/job_state.py`.
   - Postgres row-level security on `tenant_id`, using a per-request session setting taken from the login token.
   - pytest tests proving tenant A can't read or write tenant B's rows, for every table.
4. **Auth:** a FastAPI dependency that verifies Identity Platform/Firebase ID tokens (the emulator locally), maps them to a user and tenant, and sets the row-level security setting. Enforce owner/office/crew roles on routes.
5. **Offline spike** (the biggest technical risk, SPEC §11 #2). In `apps/web`, build a minimal Properties screen that creates a property and a tree through the PowerSync local database. Prove that:
   - you can create while offline (browser devtools offline mode, and airplane mode in a Capacitor build);
   - the data survives a reload;
   - when you go back online, the rows arrive in Postgres with the correct `tenant_id`;
   - two conflicting edits resolve predictably.

   Add a Playwright test for the browser version. Write up the results in `docs/adr/0001-offline-sync.md`: what we chose, the alternatives (ElectricSQL, a simple outbox queue), what you found, and the remaining risks.
6. **CI** in GitHub Actions: lint (ruff, eslint), type checks (pyright or mypy, tsc), and tests (pytest against a Postgres service, plus Playwright). Add a Cloud Run deploy workflow using Workload Identity Federation, but leave it disabled with clear TODOs until I give you the GCP project ID. No secrets in the repo.
7. **Terraform** in `infra/`, written but not applied:
   - enabled project services and Artifact Registry;
   - a Cloud Run service for the API;
   - Cloud SQL Postgres 16 (smallest Enterprise tier, PostGIS);
   - a Cloud Storage bucket for photos;
   - Secret Manager entries;
   - a Workload Identity pool for GitHub.

**Rules**
- Ask me before adding any dependency outside the stack above, and before building anything in SPEC §3.2.
- Leave `docs/` (the GitHub Pages demo) and `demo-src/` untouched.
- Check library versions and APIs against current documentation instead of relying on memory. PowerSync and Capacitor change often.
- Stop after items 1, 3 and 5. Each time, summarise what you built, what you tested and anything you'd change in SPEC.md, then wait for my OK.
- If something in SPEC.md is wrong or won't work, tell me why and propose the SPEC edit rather than quietly doing something different.

**Done means**
- `make dev` works from a clean clone.
- All tests pass in CI.
- The offline spike results are written up in the ADR.
- The PR is open, with a checklist matching the items above.

Start by reading the files and giving me a short plan, plus any questions. Don't write code until I reply.
