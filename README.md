# The Ladder

The Ladder is the BETA interactive illustration for the ukraine@war 90-day chronology and register, covering Oct. 1–Dec. 31, 2026.

The published page is the root index.html, served at https://abdymok.github.io/the-ladder/ . It has synchronized Fatalities and Infrastructure views. The root page loads four JSON feeds from same-origin files under data/: October, November and December infrastructure observations, plus the current fatality-register input. A fifth file, source inventory v1.3, supplies the chronology-date join. The combined infrastructure export is not loaded alongside the monthly files.

## Current data snapshot

The data handoff reference is abdymok/ukraine-war-register commit ed8a595586cc46d343fd9218d5d492873ef8dd0b. October and November infrastructure exports reference abdymok/40 chronology commit 853fe5f471ab36603bc0fd50f1ba59f5db91e178. December infrastructure references chronology commit 19d1eb8b8f4269f61d011c961826c71b90001a06. The fatality input references the 853fe5f ledger snapshot. These are distinct source snapshots, not one shared chronology commit. The bundled 613-entry inventory now matches the December export's declared source blob bc35784b0a9edd6741f206de6a50667ae2362160. The December 10 Kyiv inventory title and location follow the current canonical inventory record. The linked published chronology page still carries the earlier headline and location wording, so this display-metadata difference remains explicit rather than being silently described as a page match.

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

- Each Infrastructure mark represents one chronology item with at least one approved observation. An item may contain several observation rows. Marks do not count sites, assets, strikes or fatalities.
- The five observation roles remain distinct: physically damaged, reported target, operationally affected, service affected and context only.
- Review rows remain accessible in date details and are excluded from approved marks and totals.
- Dates join through the source inventory. Source order is not treated as a date.
- Geographic wording is preserved. The visualization does not infer a more precise site or location.
- The fatality view distinguishes accepted working-register contributions from the historical public minimum.
- All five files in this repository are publication mirrors. The canonical datasets and evidence remain in ukraine-war-register and 40.

The older embedded v1.0.4 HTML, the v1.0.3 preview branch and earlier design variants are retained as historical experiments. They are not the data source for the current root page.

GitHub Pages is deployed from main by .github/workflows/pages.yml.
