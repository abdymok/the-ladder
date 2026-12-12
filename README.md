# The Ladder

The Ladder is the BETA interactive illustration for the ukraine@war 90-day chronology and register, covering Oct. 1–Dec. 31, 2026.

The published page is the root `index.html`, served at https://abdymok.github.io/the-ladder/. It has synchronized Fatalities and Infrastructure views. The root page loads four JSON feeds from same-origin files under `data/`: October, November and December infrastructure observations, plus the current fatality-register input. A fifth file, source inventory v1.3, supplies the chronology-date join. The combined infrastructure export is not loaded alongside the monthly files.

## Current data snapshot

The data handoff reference is [abdymok/ukraine-war-register commit 32617574](https://github.com/abdymok/ukraine-war-register/commit/32617574bd549f7c43e0ca5ad221fd458cb11906). October and November infrastructure exports reference [abdymok/40 chronology commit 853fe5f](https://github.com/abdymok/40/commit/853fe5f471ab36603bc0fd50f1ba59f5db91e178). December infrastructure and the fatality input reference [abdymok/40 commit f58bab7](https://github.com/abdymok/40/commit/f58bab7130ab1244882b61a1d8f16a15e73ef677). The bundled 629-entry inventory matches source blob [b4ef5fe](https://github.com/abdymok/ukraine-war-register/blob/main/data/inventory/source-inventory-v1.3.jsonl).

- Source inventory v1.3: 629 chronology entries.
- October infrastructure: 321 observations (315 approved, 6 held for review).
- November infrastructure: 770 observations (766 approved, 4 held for review).
- December infrastructure: 190 observations (179 approved, 11 held for review).
- Total: 1,281 observations, 1,260 approved and 21 held for review.
- Independent QC: 275 of 1,260 approved observations sampled (21.8%).
- Current fatality register: 252 incidents and 606 accepted incident contributions, with 774 source records and 329 revisions.
- Historical public minimum: 556 through Dec. 12. This is a separate measure from the current working-register total. The arithmetic difference of 50 is not an identified list of deaths.

The v1.0.3 review snapshot remains immutable at 241 incidents / 567 deaths. It is not the current fatality input used by the BETA page. Eleven post-snapshot records have separate current statuses: nine included records, one indeterminate record and one zero-death incident record.

## Data handling

- Each Infrastructure mark represents one chronology item with at least one approved observation. An item may contain several observation rows. Marks do not count sites, assets, strikes or fatalities.
- The five observation roles remain distinct: physically damaged, reported target, operationally affected, service affected and context only.
- Review rows remain accessible in date details and are excluded from approved marks and totals.
- Dates join through the source inventory. Source order is not treated as a date. All 1,281 observation rows use the v1.3 inventory source-order crosswalk.
- Geographic wording is preserved. The visualization does not infer a more precise site or location.
- The fatality view distinguishes accepted working-register contributions from the historical public minimum.
- All five files in this repository are publication mirrors. The canonical datasets and evidence remain in ukraine-war-register and 40.

The older embedded v1.0.4 HTML, the v1.0.3 preview branch and earlier design variants are retained as historical experiments. They are not the data source for the current root page.

GitHub Pages is deployed from `main` by `.github/workflows/pages.yml`.
