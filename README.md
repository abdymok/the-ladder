# The Ladder

A visual, source-linked register of civilian fatalities and critical-infrastructure observations in Ukraine, covering the 92-day period from October 1 to December 31, 2026.

- **Live page:** https://abdymok.github.io/the-ladder/
- **Repository:** https://github.com/abdymok/the-ladder
- **Canonical chronology and fatality ledger:** https://github.com/abdymok/40
- **Observation and source-inventory register:** https://github.com/abdymok/ukraine-war-register

## Current publication — December 19, 2026

The current publication uses the Dec. 19 source snapshot and the latest verified canonical inputs:

- Fatalities: **276 incidents / 646 documented deaths** in the working register.
- Provisional public minimum: **596 through Dec. 19**. This is a separate measure from the working ledger toll; the arithmetic difference of 50 is not an identified list of deaths.
- Infrastructure: **1,379 observation rows**, 1,334 approved and 45 held for review.
- December infrastructure: 288 rows, 253 approved and 35 held for review.
- Source inventory: **672 chronology entries**, version v1.5.
- The two Dec. 19 fatality increments (Zaporizhia and Cherkasy) are included in the Method page and fatality input.
- The Dec. 19 Cherkasy critical-infrastructure facility remains in review because further details were withheld. Injury-only material is excluded.

## Data and provenance

The published page loads versioned Dec. 19 data files from `data/exports/ladder/` and source inventory v1.5 from `data/inventory/`. The Dec. 18 publication files remain preserved in the repository and Git history.

The production HTML pins expected versions and row counts. Do not change the data files independently of the index checks, manifest and integration contract. The immutable v1.0.3 fatality review release remains unchanged.

## Maintenance

- Preserve the existing public URL.
- Keep reported targets, physical damage, service effects and operational restrictions distinct.
- Keep the historical public minimum separate from the working ledger toll.
- Do not infer a zero public contribution for records marked not individually reconciled.
- Run the Ladder smoke tests before deployment.
