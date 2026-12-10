# The Ladder data-source reconciliation — 10 December 2026

## Publication status

The root index.html on main is the published BETA page. It contains the synchronized Fatalities / Infrastructure toggle and loads the current four primary JSON feeds from same-origin files in this repository. The public address remains https://abdymok.github.io/the-ladder/ .

The root page is a visualization, not a source of record. The chronology and fatality ledger remain canonical in abdymok/40. The normalized observations and source inventory remain canonical in abdymok/ukraine-war-register. The publication bundle is a working mirror, and its feed-level provenance must be read from each feed rather than inferred from a single shared commit.

## Current data handoff

The four feeds retain separate source-snapshot metadata rather than one shared handoff commit:

- October and November infrastructure observations: abdymok/40 main chronology commit 853fe5f; observation export commit f28afb00 on branch dec10-sloviansk-ladder-refresh-2026-12-10.
- December infrastructure observations: abdymok/40 main chronology commit 19d1eb8; observation export commit 648b38f2 on main.
- Fatality input: abdymok/40 main commit 853fe5f, ledger blob 2befa1fc.
- The monthly feeds declare inventory blobs 62a6ee34 (October/November) and bc35784b (December). The bundled source-inventory-v1.3.jsonl is a later patched file with blob ca9875ab. It contains 613 entries and is the file used by the published page. These blob references are not interchangeable and the bundle should not be described as byte-identical to one canonical handoff.

The four primary feeds are:

1. data/exports/ladder/sector-asset-observations-2026-10.json
2. data/exports/ladder/sector-asset-observations-2026-11.json
3. data/exports/ladder/sector-asset-observations-2026-12.json
4. data/exports/ladder/fatality-register-current-2026-12-10.json

Supporting date-join inventory: data/inventory/source-inventory-v1.3.jsonl. The previous v1.2 inventory remains preserved.

## Reconciled counts

- Source inventory: 613 entries.
- October: 321 observations.
- November: 770 observations.
- December: 157 observations, including nine observations from the Dec. 10 Donetsk Regional Military Administration update and four observations from the Dec. 10 Kyiv Darnytskyi report.
- Total infrastructure observations: 1,248; 1,232 approved and 16 review.
- QC sample: 274 of 1,232 approved rows (22.2%).
- Unique observation IDs: 1,248.
- Inventory joins and evidence phrase checks: passed.
- Fatality input: 247 incidents / 575 documented deaths / 761 sources / 324 revisions.
- Historical public minimum: 525 through Dec. 10. This is separate from the 575 current accepted incident contributions.

## Dec. 10 infrastructure addition

The new regional update supports nine observation rows: Sloviansk (49 private houses, an educational institution, an administrative building and three vehicles), Oleksandrivka (a medical facility building and a vehicle), Iverske (seven private houses and a power line), and Zoloti Prudy (a vehicle). The OVA's 49-house count is retained as the observation evidence. Sloviansk City Military Administration separately reported at least 50 homes damaged or destroyed. Those figures are not added together.

## Dec. 9 Sloviansk fatality reconciliation

The current fatality input includes one identified woman killed in the Dec. 9 FAB-250 airstrikes on residential areas and one additional death retained as a citywide residual. The Dec. 10 OVA report supports two deaths in Sloviansk over the preceding day but does not identify the residual's site or attack. The residual is not assigned to the known FAB-250 strike or to a damaged asset. The immutable v1.0.3 review release remains unchanged.

## Rendering and tracking

The page retains its BETA label. The current update changes data files, the source-inventory path and provenance text; it does not alter the GA4 measurement ID or cross-domain configuration. The published URL is unchanged.

## Preserved experiments

The embedded v1.0.4 HTML, the v1.0.3 preview branch, and earlier design variants remain in the repository as historical experiments. They are not the source for the current root page.


## Dec. 10 Kyiv Darnytskyi test item

The Kyiv City Emergency Service reported that a fire covering 10 square metres was extinguished on a roadway in a private residential area of Darnytskyi district. Four private houses, two passenger cars and a garage were damaged. No casualties were reported preliminarily. The December dataset adds four source-linked observations: the aggregate house count, the two passenger cars, the garage, and the roadway fire. The 10-square-metre figure describes the fire area, not confirmed road-surface damage. The item is non-fatal and does not change the fatality input. The Ladder's December export is version 2026-12-10-r3, with 157 observations across 59 chronology entries.
