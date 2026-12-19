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

The live page currently identifies its fatality input as current through **December 17, 2026**. Its displayed historical public-minimum note is also a December 17 checkpoint. The December 18 README snapshot figures above describe that publication snapshot; they should not be read as a December 19 live-data claim.

The chronology has since advanced through December 19. Refresh the Ladder's pinned fatality and infrastructure inputs, rebuild and validate the page, and update this README's dated snapshot only as part of a deliberate publication. Until then, describe the live Ladder as a December 17 fatality-input snapshot, not as fully current through the latest chronology.
