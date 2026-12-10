# The Ladder

The Ladder is the BETA interactive illustration for the ukraine@war 90-day chronology and register, covering Oct. 1–Dec. 31, 2026.

The published page is the root index.html, served at https://abdymok.github.io/the-ladder/ . It has synchronized Fatalities and Infrastructure views. The root page loads four JSON feeds from same-origin files under data/: October, November and December infrastructure observations, plus the current fatality-register input. A fifth file, source inventory v1.3, supplies the chronology-date join. The combined infrastructure export is not loaded alongside the monthly files.

## Current data snapshot

The bundled feeds retain their own source-snapshot metadata. October and November infrastructure observations cite abdymok/40 main commit 853fe5f; December cites 19d1eb8; the fatality input cites 853fe5f. The monthly observation exports also identify their source observation commits in their metadata.

The bundled source inventory contains 613 chronology entries and is the inventory actually used by the page. Its current blob does not match either inventory blob SHA declared in the monthly feed metadata. The feed metadata therefore should not be read as one shared, byte-identical handoff snapshot. The discrepancy is documented for reconciliation; the current IDs, dates, joins and chronology anchors have been independently checked.

- Source inventory v1.3: 613 chronology entries.
- October infrastructure: 321 observations.
- November infrastructure: 770 observations.
- December infrastructure: 157 observations.
- Total: 1,248 observations, 1,232 approved and 16 held for review.
- Independent QC: 274 of 1,232 approved observations sampled (22.2%).
- Current fatality register: 247 incidents and 575 accepted incident contributions.
- Historical public minimum: 525 through Dec. 10. This is a separate measure from the current working-register total.

The v1.0.3 review snapshot remains immutable at 241 incidents / 567 deaths. It is not the current fatality input used by the BETA page.

## Data handling

- Each infrastructure mark represents one chronology item with at least one approved observation. An item may contain several observation rows. Its mark uses the highest-priority approved role; the distinct evidence rows remain available in the expanded details.
- The five observation roles remain distinct: physically damaged, reported target, operationally affected, service affected and context only.
- Review rows remain accessible in date details and are excluded from approved marks and totals.
- Dates join through the source inventory. Source order is not treated as a date.
- Geographic wording is preserved. The visualization does not infer a more precise site or location.
- The fatality view distinguishes accepted working-register contributions from the historical public minimum.
- All five files in this repository are publication mirrors. The canonical datasets and evidence remain in ukraine-war-register and 40.

The older embedded v1.0.4 HTML, the v1.0.3 preview branch and earlier design variants are retained as historical experiments. They are not the data source for the current root page.

GitHub Pages is deployed from main by .github/workflows/pages.yml.
