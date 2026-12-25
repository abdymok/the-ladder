> **Operational handoff:** [P0 merge record, exact source pins, CI runs, and P1–P3 restart instructions](https://github.com/abdymok/40/blob/main/DATA-MODEL-HANDOFF-2026-12-21.md). Read this before continuing data-model work.

# The Ladder

A visual, source-linked register of civilian fatalities and critical-infrastructure observations in Ukraine, covering the 92-day period from October 1 to December 31, 2026.

- **Live page:** https://abdymok.github.io/the-ladder/
- **Repository:** https://github.com/abdymok/the-ladder
- **Canonical chronology and fatality ledger:** https://github.com/abdymok/40
- **Public data contract:** [DATA-CONTRACT.md](https://github.com/abdymok/40/blob/main/DATA-CONTRACT.md)

## Current publication — December 26, 2026

The current prepared publication is release **2026-12-26-r1**, generated from the reviewed **December 23 source-inventory snapshot** and the fatality reconciliation through **December 24**. It is a reproducible pinned snapshot, not a live mirror of later changes to `40/main`.

- Fatalities: **311 incidents / 703 documented deaths** in the working ledger.
- Provisional public minimum: **646 through December 24**. This is a separate historical measure; the arithmetic difference of 57 is not an identified list of deaths.
- Accepted incident contribution A: **NOT_COMPUTED**.
- Visual fatality display: **696 individual marks** and one separate aggregate symbol representing the six-death Dec. 22 Zaporizhia incident. One Bohdanivka death remains withheld. The three additional Kyiv deaths are shown as three city-level marks without bridge or site attribution.
- Infrastructure: **1,428 observation rows**, 1,376 approved and 52 held for review.
- December infrastructure: **337 rows**, 295 approved and 42 held for review.
- Source inventory: **710 chronology entries**, version v1.7, captured December 23.
- Fatality source pin: `40/dec-26-fatality-reconciliation-clean` at `c60b2c2`; the public ledger and Method blobs are recorded in the release manifest.

## Data and provenance

The published page loads versioned files from `data/exports/ladder/` and the source inventory from `data/inventory/`.

- [Current release pointer](data/exports/ladder/current.json)
- [Release manifest and SHA-256 file pins](data/exports/ladder/manifest.json)
- The manifest records the source JSONL blob hashes, chronology snapshot, inventory version and publication files.
- The current pointer, manifest hashes, dataset counts and page release pin are checked by the `data-contract` workflow.
- The private observation register and inventory are maintained as working source records; the public release files in this repository are generated outputs, not independently edited canonical records.

Existing public data paths are retained. Historical publication snapshots remain in the repository and Git history. The immutable v1.0.3 fatality review release remains unchanged.

## Maintenance

- Preserve the existing public URL and all published data paths.
- Keep reported targets, physical damage, service effects and operational restrictions distinct.
- Keep the historical public minimum separate from the working ledger toll.
- Do not infer a zero public contribution for records marked not individually reconciled.
- Run the data-contract and Ladder browser smoke tests before deployment.
