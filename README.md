# The Ladder

The Ladder is the interactive illustration for the ukraine@war **92-day** chronology and register, covering Oct. 1–Dec. 31, 2026.

The published page is the root `index.html`, served at https://abdymok.github.io/the-ladder/. It has synchronized Fatalities and Infrastructure views. The root page loads three monthly infrastructure feeds, the current fatality-register input, and the source inventory v1.4 for the chronology-date join. The combined infrastructure export is retained as a convenience file and is not loaded alongside the monthly files.

## Current data snapshot — December 18, 2026

- Register source snapshot: [abdymok/ukraine-war-register commit 1378d51](https://github.com/abdymok/ukraine-war-register/commit/1378d51bd9dd120ba8d3d531866dd62dff33a433).
- Chronology source snapshot: [abdymok/40 commit 99cc68f](https://github.com/abdymok/40/commit/99cc68f1975f5adc32bbc0f25796cca4562b529a).
- Source inventory v1.4: **669 chronology entries**, blob `ebb5a9be993f5a869978d71f6ddfcf0e72c9a6c8`.

| Period | Infrastructure observations | Approved | Review |
|---|---:|---:|---:|
| October 2026 | 321 | 315 | 6 |
| November 2026 | 770 | 766 | 4 |
| December 2026 | 280 | 246 | 34 |
| **Total** | **1,371** | **1,327** | **44** |

- Independent QC: 283 of 1,327 approved observations sampled (21.3%): 282 passed and one was flagged.
- Current fatality register: **274 incidents and 644 documented deaths**, with 837 source records and 358 revisions.
- Historical public minimum: **594 through Dec. 17**. The corrected Dec. 12 checkpoint is 558, not the stale 556: two Krasnopillia deaths were confirmed and first included on Dec. 11.
- The arithmetic difference between 644 and 594 is 50; it is not an identified list of deaths or a case-by-case reconciliation.
- Twenty-two newest post-Dec. 12 fatality records are not individually crosswalked to historical dashboard inclusion in this feed; no zero contribution is inferred.

The immutable v1.0.3 review snapshot remains unchanged and is not the current fatality input used by the page.

## Data handling

- Each Infrastructure mark represents one chronology item with at least one approved observation. An item may contain several observation rows. Marks do not count sites, assets, strikes or fatalities.
- The five observation roles remain distinct: physically damaged, reported target, operationally affected, service affected and context only.
- Review rows remain accessible in date details and are excluded from approved marks and totals.
- Dates join through the source inventory. Source order is not treated as a date. All 1,371 observation rows use the v1.4 inventory source-order crosswalk.
- Geographic wording is preserved. The visualization does not infer a more precise site or location.
- The fatality view distinguishes accepted working-register contributions from the historical public minimum.
- All data files in this repository are publication mirrors. The canonical datasets and evidence remain in ukraine-war-register and 40.

The older embedded v1.0.4 HTML, the v1.0.3 preview branch and earlier design variants are retained as historical experiments. They are not the data source for the current root page.

GitHub Pages is deployed from `main` by `.github/workflows/pages.yml`.


## Year-end review note — December 19, 2026

The public page was checked on Dec. 19 and still loads the Dec. 18 publication snapshot. Its fatality input covers incidents through Dec. 17: 274 incidents / 644 accepted contributions, with a historical public minimum of 594 through Dec. 17. Its infrastructure feeds contain 1,371 observation rows (1,327 approved, 44 review), and its 669-entry source inventory is pinned to the Dec. 18 chronology snapshot.

The canonical chronology and fatality ledger have since advanced. The Dec. 19 ledger now contains 276 incidents and 646 documented deaths. The Method page reports a provisional public minimum of 596 through Dec. 19. The two Dec. 19 fatality incidents (Zaporizhia and Cherkasy) are present in the canonical ledger.

Do not change the Ladder's headline or simply replace its fatality JSON in isolation. Its HTML currently pins exact dataset IDs, versions, counts, source commits and inventory joins. A correct refresh requires a coordinated new publication snapshot: regenerate or formally update the source inventory and monthly infrastructure exports from canonical records, produce the current fatality input with post-Dec. 17 historical inclusion left explicitly unreconciled where appropriate, update the manifest and integration contract, update the HTML's expected pins and notes, then run the smoke tests and deploy. Until that complete pass is finished, describe the live Ladder as the Dec. 18 snapshot with fatality coverage through Dec. 17.
