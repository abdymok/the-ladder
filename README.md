> **Historical handoff:** The [21 December P0/P1 data-model handoff](https://github.com/abdymok/40/blob/main/DATA-MODEL-HANDOFF-2026-12-21.md) is retained as a decision record, not as current restart instructions. The final release pins and post-close correction rules are in the [current data contract](https://github.com/abdymok/40/blob/main/DATA-CONTRACT.md) and [SOP](https://github.com/abdymok/40/blob/main/SOP.md).

# The Ladder

A visual, source-linked register of civilian fatalities and critical-infrastructure observations in Ukraine, covering the 92-day period from October 1 to December 31, 2026.

- **Live page:** https://abdymok.github.io/the-ladder/
- **Repository:** https://github.com/abdymok/the-ladder
- **Canonical chronology and fatality ledger:** https://github.com/abdymok/40
- **Public data contract:** [DATA-CONTRACT.md](https://github.com/abdymok/40/blob/main/DATA-CONTRACT.md)

## Current publication — December 31, 2026

The current publication is release **2026-12-31-r1**, generated from the final chronology snapshot through **December 30**. The project window remains October 1–December 31 (92 days); this release does not invent a December 31 chronology entry.

- Fatalities: **353 incidents / 760 documented deaths** in the working ledger.
- Provisional public minimum: **at least 703 through December 30**. The arithmetic difference of 57 is not an identified list of deaths.
- Infrastructure: **1,537 observation rows**, 1,448 approved and 89 held for review.
- December infrastructure: 446 rows, 367 approved and 79 held for review.
- Source inventory: **801 chronology entries**, version v1.11, captured December 31.
- The fatality display contains **753 individual marks plus one aggregate symbol** for the six-death Zaporizhia incident. One Bohdanivka death remains withheld. **A remains NOT_COMPUTED**; visual marks are not accepted v2 allocations.
- The 43 chronology-derived checklist rows were crosswalked to 87 asset-level observations. Five checklist items remain held, corresponding to 11 review rows in the private register. A separate set of 18 facility-audit candidates from 26 December also remains held.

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
