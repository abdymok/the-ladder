# The Ladder

The Ladder is a standalone HTML visualization of the ukraine@war fatality register. It displays incident clusters and accepted incident contributions across the October–December 2026 reporting window.

It is a view, not a source of record. The chronology, incident ledger and evidence remain in [`abdymok/40`](https://github.com/abdymok/40).

Current main-branch candidate: [`the-ladder-v1.0.4.html`](the-ladder-v1.0.4.html), an embedded snapshot of 245 incidents and 573 accepted contributions through 9 December 2026. Its 245 incident IDs and contribution values now match the 245-record / 573-death canonical ledger in [`40`](https://github.com/abdymok/40/blob/main/fatality-ledger/incidents.json) exactly. The data is still inline in the HTML; a canonical pinned JSON source and reproducible builder have not yet been recorded. See [DATA-SOURCE-RECONCILIATION-2026-12-10.md](DATA-SOURCE-RECONCILIATION-2026-12-10.md).

The Roll has its canonical home in [`ukraine-war-roll`](https://github.com/abdymok/ukraine-war-roll). The `the-roll.html` copy on this repository's v1.0.3 preview branch is a retained duplicate prototype, not the publication target. The Wall lives separately in [`mural`](https://github.com/abdymok/mural). Neither view consumes the three chronology archive-pointer indexes.

The earlier v1.0.3 crimson preview remains at [`index.html` on `preview-v1.0.3-2026-12-09`](https://github.com/abdymok/the-ladder/blob/preview-v1.0.3-2026-12-09/index.html). It contains 241 incidents and 567 accepted contributions through 7 December. The root `index.html` on `main` is the BETA publication copy of the v1.0.4 toggle experiment. The root page is intended to be served at the Pages homepage. The infrastructure classification remains experimental and uses keyword-based sorting.

## JSON-connected candidate

The root `index.html` on branch `wire-json-datasets-2026-12-10` is a data-connected candidate. It loads the three monthly infrastructure observation exports and the current fatality-register input from the pinned handoff commit in `abdymok/ukraine-war-register`, plus source inventory v1.2 for the observation-date join.

- Infrastructure marks are one per approved observation row. Review rows remain accessible in the date details and are excluded from approved marks and totals.
- The five observation roles remain distinct. A row is not treated as a site, asset, strike or fatality.
- Observation dates come from the source-inventory join, including the explicitly verified date override for the one non-date-prefixed entry.
- Fatality marks are built from `accepted_incident_contribution`. The current working-register total and historical public minimum remain separate measures.
- The combined infrastructure export is not loaded alongside the three monthly exports, avoiding double counting.

The data snapshot is pinned to `ukraine-war-register` commit `cf21bb43e2c47bc891dfaf12e508c74ed3e4116a`, the head of draft PR [#96](https://github.com/abdymok/ukraine-war-register/pull/96). The candidate should not be published to the main Pages site until the source handoff is accepted into the register repository's main history.

Live URL: https://abdymok.github.io/the-ladder/ . GitHub Pages is deployed from `main` by the workflow in `.github/workflows/pages.yml`.


### Published data delivery

The three monthly infrastructure exports and source inventory are fetched from the immutable register handoff commit recorded in `index.html`. The current fatality-register JSON is mirrored under `data/exports/ladder/` in this repository for same-origin GitHub Pages delivery. That bundled file is an exact copy of the canonical register export at handoff commit `cf21bb43e2c47bc891dfaf12e508c74ed3e4116a`; the register repository remains the source of record.
