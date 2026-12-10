# The Ladder

The Ladder is the BETA interactive illustration for the ukraine@war 90-day chronology and register, covering Oct. 1–Dec. 31, 2026.

The published page is the root index.html, served at https://abdymok.github.io/the-ladder/ . It has synchronized Fatalities and Infrastructure views. The root page loads four JSON feeds from same-origin files under data/: October, November and December infrastructure observations, plus the current fatality-register input. A fifth file, source inventory v1.3, supplies the chronology-date join. The combined infrastructure export is not loaded alongside the monthly files.

## Current data snapshot

The publication bundle mirrors the canonical exports in abdymok/ukraine-war-register, main commit ed8a595586cc46d343fd9218d5d492873ef8dd0b. The source chronology and fatality ledger are from abdymok/40, main commit 853fe5f471ab36603bc0fd50f1ba59f5db91e178.

- Source inventory v1.3: 612 chronology entries.
- October infrastructure: 321 observations.
- November infrastructure: 770 observations.
- December infrastructure: 153 observations.
- Total: 1,244 observations, 1,228 approved and 16 held for review.
- Independent QC: 274 of 1,228 approved observations sampled (22.3%).
- Current fatality register: 247 incidents and 575 accepted incident contributions.
- Historical public minimum: 525 through Dec. 10. This is a separate measure from the current working-register total.

The v1.0.3 review snapshot remains immutable at 241 incidents / 567 deaths. It is not the current fatality input used by the BETA page.

## Data handling

- Each infrastructure mark represents an observation row, not necessarily a unique site, asset, strike or fatality.
- The five observation roles remain distinct: physically damaged, reported target, operationally affected, service affected and context only.
- Review rows remain accessible in date details and are excluded from approved marks and totals.
- Dates join through the source inventory. Source order is not treated as a date.
- Geographic wording is preserved. The visualization does not infer a more precise site or location.
- The fatality view distinguishes accepted working-register contributions from the historical public minimum.
- All five files in this repository are publication mirrors. The canonical datasets and evidence remain in ukraine-war-register and 40.

The older embedded v1.0.4 HTML, the v1.0.3 preview branch and earlier design variants are retained as historical experiments. They are not the data source for the current root page.

GitHub Pages is deployed from main by .github/workflows/pages.yml.
