# CLAUDE.md — Heartwood

Read `SPEC.md` before any work. It is the source of truth for scope, flows, data model and stack.

## Rules
- Build only what SPEC.md §3.1 lists. Anything in §3.2 needs an explicit go-ahead.
- Every table carries `tenant_id`, with Postgres row-level security. Add a cross-tenant test for each new table.
- Money is integer cents. Units: DBH in inches, height in feet.
- Field screens (estimate, crew app) must work offline: write to the local PowerSync DB, never straight to the API.
- A feature is done when its acceptance criteria (SPEC.md §4) pass as Playwright/pytest tests.
- Stack: React 19 + Vite + TanStack Router/Query + shadcn/ui + Tailwind; Capacitor; FastAPI + SQLAlchemy 2 + Alembic; Cloud SQL Postgres 16 + PostGIS; GCP Cloud Run.
- No secrets in the repo. Use Secret Manager, and Workload Identity Federation for CI.

## Layout
See SPEC.md §9. Until the app scaffold exists, the repo holds:
- `docs/index.html`: the investor demo (GitHub Pages). Generated; never edit by hand.
- `demo-src/template.html`: the demo source. Edit this, then run `python demo-src/build.py`.

## Demo rules
- Aerial imagery: USGS NAIP only (public domain). Never Google or Esri tiles: their terms forbid offline use and image analysis.
- Address search: OpenStreetMap Nominatim, max 1 request per second, credit shown on screen.
- The demo must keep working with no network (the "demo property" fallback) and at 390px width.
