# Rigid

Field-first business software for small US tree care companies: estimate on a real aerial map, work offline in the canopy, get paid on site.

**Status:** pre-MVP. A clickable demo exists; the production app is specified but not yet built.

## What's here

| Path | What it is |
|---|---|
| [SPEC.md](SPEC.md) | MVP specification: scope, flows with acceptance criteria, data model, GCP architecture, 12-week plan |
| [CLAUDE.md](CLAUDE.md) | Rules for Claude Code when building the app |
| [docs/index.html](docs/index.html) | The demo, a single-file web page served by GitHub Pages |
| [demo-src/](demo-src/) | Demo source: `template.html` (the whole app), `build.py`, the fallback aerial generator |

## The demo

Live at **https://saajunaid.github.io/rigid/** once GitHub Pages is on (Settings → Pages → Deploy from a branch → `main` / `/docs`).

- Start a new estimate from **Leads**, search any US address and capture real **USGS NAIP** aerial imagery (public domain).
- **Find trees with AI** runs a simple crown detector in the browser on that image, using NAIP's near-infrared band to tell leaves from roofs, roads and water. It is a prototype: it splits some big crowns in two, can pick up hedges, misses trees in deep shade and can't tell species. The product version will use a trained model.
- Everything else (proposals, schedule, crew app, invoices, reports) runs on sample data in the browser. Nothing is sent to a server except the address search (OpenStreetMap Nominatim) and imagery requests (USGS).
- **Use the demo property** works with no network.

## Test-user pre-survey

Send test users **https://saajunaid.github.io/rigid/?beta**. They answer a 6-minute survey about their current tools, then see what to try and go into the demo. The plain link (no `?beta`) skips the survey, for investor meetings. Add `?survey` to show it again in a browser that already answered.

Answers go to a Google Sheet through a small Apps Script web app:
1. Follow the setup steps at the top of `demo-src/survey-to-sheet.gs`.
2. Paste the web app URL into `SURVEY_ENDPOINT` in `demo-src/survey.html`, then run `python demo-src/build.py`.

Until the URL is set, answers wait in each tester's browser and are sent on their next visit after it's set. Answers given with no signal are sent when the phone reconnects.

Edit the demo: change `demo-src/template.html`, then run `python demo-src/build.py`.

## Related (outside the repo)

- Investor deck: Claude artifact "Rigid — Investor Deck". Download it as PowerPoint or PDF from the artifact page.

Rigid (formerly Heartwood) is a working name; trademark search pending. The repo was renamed from `heartwood` to `rigid`; `redirects/heartwood/` forwards the old demo address.
