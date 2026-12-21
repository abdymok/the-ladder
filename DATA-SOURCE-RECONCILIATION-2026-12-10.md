> **Historical reconciliation note (10 December 2026).** This document records an earlier dataset and repository state. Its counts, page-location descriptions and publication status are not current. For the current Dec. 21 publication, use the [README](README.md), [current release pointer](data/exports/ladder/current.json) and [manifest](data/exports/ladder/manifest.json). The historical analysis below is retained unchanged for audit.

# The Ladder data-source reconciliation — 10 December 2026

## Publication status

The root index.html on main is the published BETA page. It contains the synchronized Fatalities / Infrastructure toggle and loads the current four primary JSON feeds from same-origin files in this repository. The public address remains https://abdymok.github.io/the-ladder/ .

The root page is a visualization, not a source of record. The chronology, fatality ledger, normalized observations and source inventory remain canonical in abdymok/40 and abdymok/ukraine-war-register.

## Current data handoff

Canonical handoff: abdymok/ukraine-war-register main commit ef391ae95cb669a4a9709e8e2fd9a6a256a613f5.

Source chronology: abdymok/40 main commit 6196526838d4980f9b1a39f4ccaab9b0b45169b2. The fatality input remains on its separate 853fe5f ledger snapshot.

The four primary feeds are:

1. data/exports/ladder/sector-asset-observations-2026-10.json
2. data/exports/ladder/sector-asset-observations-2026-11.json
3. data/exports/ladder/sector-asset-observations-2026-12.json
4. data/exports/ladder/fatality-register-current-2026-12-10.json

Supporting date-join inventory: data/inventory/source-inventory-v1.3.jsonl. The previous v1.2 inventory remains preserved.

## Reconciled counts

- Source inventory: 614 entries.
- October: 321 observations.
- November: 770 observations.
- December: 159 observations, including nine observations from the Dec. 10 Donetsk Regional Military Administration update, four observations from the Dec. 10 Kyiv Darnytskyi report and two observations from the Dec. 10 Zaporizhia drone strike.
- Total infrastructure observations: 1,250; 1,234 approved and 16 review.
- QC sample: 274 of 1,234 approved rows (22.2%).
- Unique observation IDs: 1,244.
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


## Dec. 10 Zaporizhia drone-strike test item

The Interior Ministry reported a drone strike on a nine-storey residential building, five injuries and fire damage to apartments on the eighth and ninth floors. The blast wave and debris damaged neighbouring buildings, which are not enumerated as separate rows. At a separate, unspecified location, another drone struck a truck and caused a fire. The December export adds two approved, source-linked observations: one `apartment_building` and one `vehicle_unspecified`, both marked `physically_damaged`. They share one chronology entry and source URL but remain separate observations. Neither is a fatality-register addition.
