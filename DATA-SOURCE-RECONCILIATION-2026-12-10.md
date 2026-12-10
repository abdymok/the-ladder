# The Ladder data-source reconciliation — 10 December 2026

## Current files and versions

| Location | Contents | State |
|---|---|---|
| `main:the-ladder-v1.0.4.html` | 245 incidents / 573 accepted contributions; 5 Oct.–9 Dec. 2026 | Current main-branch candidate; data embedded in HTML. |
| `ladder-v1.0.4-data-refresh-2026-12-10:the-ladder-v1.0.4.html` | Same 245 / 573 snapshot | Working branch copy. The Chernihiv description and the public-minimum note have been aligned with main; branch history remains divergent. |
| `preview-v1.0.3-2026-12-09:index.html` | 241 incidents / 567 accepted contributions through Dec. 7 | Older crimson preview. |
| `main:64-Day Ladder revised (1).html`, `main:64-Day Ladder revised 2.html` | Earlier design variants | Preserve; do not delete until canonical view is selected. |

The v1.0.4 HTML embeds its incident array as `const D=[...]`. It does not fetch the three monthly infrastructure JSON files. Those files in `40/articles` are archive-pointer indexes, not normalized infrastructure-site datasets and not the data source for these fatality marks.

## Crosswalk to the current `40` ledger

Current `40/main:fatality-ledger/incidents.json` contains 244 incident IDs and 572 documented deaths, with 757 sources and 321 revisions through Dec. 9.

The v1.0.4 Ladder contains all 244 current-main incident IDs with matching accepted-contribution values, plus one additional record:

- `UA-CHN-CHERNIHIV-2026-12-09-SHOPPING-CENTRE-STRIKE`
- Event date: Dec. 9, 2026.
- Ladder contribution: one.
- This ID is absent from the current main incident ledger and the current chronology/Method page.
- The Ladder marks it as included in the accepted working register but says historical public-dashboard membership is indeterminate.

Therefore the Ladder's 573 accepted contributions are not the same measure as the current main ledger's 572 final documented deaths or the public minimum of 523 through Dec. 9. The additional Chernihiv record must be reconciled into the source ledger and historical dashboard accounting before this view is described as a fully synchronized current snapshot.

## Chernihiv source correction

The v1.0.4 description previously called the person killed in the Dec. 9 shopping-centre strike a girl. The Reuters report says a woman's body was recovered from the rubble. Earlier reporting citing Chernihiv City Military Administration head Dmytro Bryzhynskyi also described a woman in serious condition at the site. The main v1.0.4 HTML and its working-branch copy have been corrected to say woman.

Sources:
- [Reuters, Dec. 9, 2026](https://www.reuters.com/world/russian-strike-shopping-centre-northern-ukraine-injures-16-local-official-says-2026-12-09/) — reports one person killed and identifies the victim as a woman.
- [Ukrainska Pravda, Dec. 9, 2026](https://www.pravda.com.ua/eng/news/2026/12/09/8066967/) — initial report of the strike, injured child and woman taken to hospital in serious condition.
- [RBC-Ukraine, Dec. 9, 2026](https://newsukraine.rbc.ua/news/russian-strike-hits-central-chernihiv-child-1796837826.html) — updates injury figures and cites Bryzhynskyi.

The HTML's publisher-name list does not expose direct source URLs in the incident object. The National Police's [Dec. 9 official update](https://npu.gov.ua/news/politsiia-dokumentuie-naslidky-rosiiskoho-udaru-po-tsentru-chernihova-ie-poraneni) confirms the strike on the shopping centre and reports 16 injured, but predates confirmation of the death. Reuters directly reports the death and attributes the recovery of the woman's body to Bryzhynskyi. The exact Telegram post containing the final death update has not yet been recovered. Preserve these distinctions and the direct source URLs in the eventual canonical JSON and detail view.

## Branch and deployment status

- Default branch is `main`.
- `main` contains the v1.0.4 HTML file but no root `index.html`.
- `preview-v1.0.3-2026-12-09` contains the crimson v1.0.3 `index.html`.
- `ladder-v1.0.4-data-refresh-2026-12-10` is a duplicate working branch. It and main have diverged by two commits each. The v1.0.4 HTML data are aligned, but the branch should not be merged or deleted as part of this pass.
- Repository metadata lists https://abdymok.github.io/the-ladder/ as the Pages homepage. The Pages publishing source could not be verified from the available repository metadata, so the live version is not asserted here.

## Next steps

1. Decide whether to add the Chernihiv Dec. 9 fatality to the canonical `40` ledger using Reuters' direct report of the death and the police's official confirmation of the attack. Recover the exact Bryzhynskyi Telegram post if possible. Keep historical dashboard membership indeterminate unless a dated checkpoint supports inclusion.
2. Build a canonical, dated derived JSON snapshot from the reconciled ledger. Do not treat the embedded HTML array as the source of record.
3. Record the JSON tag/commit and date in the HTML and README.
4. Decide which Ladder file becomes the root `index.html` only after data parity, source attribution and iPhone/desktop rendering checks.
5. Preserve old variants and branches until the canonical version is confirmed.
