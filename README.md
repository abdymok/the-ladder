# The Ladder

A visual, source-linked register of civilian fatalities and critical-infrastructure observations in Ukraine, covering the 92-day period from October 1 to December 31, 2026.

- **Live page:** https://abdymok.github.io/the-ladder/
- **Repository:** https://github.com/abdymok/the-ladder
- **Canonical chronology and fatality ledger:** https://github.com/abdymok/40
- **Observation and source-inventory register:** https://github.com/abdymok/ukraine-war-register

## Current publication — December 21, 2026

The current publication uses the Dec. 21 source snapshot and the latest verified canonical inputs:

- Fatalities: **285 incidents / 658 documented deaths** in the working register.
- Provisional public minimum: **608 through Dec. 20**. This is separate from the working ledger toll; the arithmetic difference of 50 is not an identified list of deaths.
- Infrastructure: **1,388 observation rows**, 1,342 approved and 46 held for review.
- December infrastructure: 297 rows, 261 approved and 36 held for review.
- Source inventory: **676 chronology entries**, version v1.6.
- The Dec. 20 reconciliation adds 10 civilian deaths across eight incidents, raising the provisional public minimum to 608 through Dec. 20.
- The Dec. 20 Kharkiv unspecified civilian-infrastructure observation remains in review. Injury-only material is excluded.

## Data and provenance

The published page loads versioned Dec. 21 data files from `data/exports/ladder/` and source inventory v1.6 from `data/inventory/`. The Dec. 20 publication files and the initial Dec. 21 r1 files remain preserved in the repository and Git history. The current Dec. 21 r3 exports refresh provenance to the final Dec. 10 archive and alert-source-note commits without changing the observation or fatality counts.

The production HTML pins expected versions and row counts. Do not change the data files independently of the index checks, manifest and integration contract. The immutable v1.0.3 fatality review release remains unchanged.

## Maintenance

- Preserve the existing public URL.
- Keep reported targets, physical damage, service effects and operational restrictions distinct.
- Keep the historical public minimum separate from the working ledger toll.
- Do not infer a zero public contribution for records marked not individually reconciled.
- Run the Ladder smoke tests before deployment.
