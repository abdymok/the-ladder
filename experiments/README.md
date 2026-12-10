# Experiments

Status: experimental. Nothing here replaces `the-ladder-v1.0.4.html`, which stays the canonical design candidate.

## the-ladder-v1.0.4-toggle.html

A copy of `the-ladder-v1.0.4.html` with a Fatalities / Infrastructure toggle.

- Fatalities mode is the v1.0.4 page, with crimson marks in place of black.
- Infrastructure mode shows one square per chronology entry, grouped by kind (blue for strike or damage, yellow for outage, restoration or restriction). There is no total in this mode and it is not a count of damaged sites.
- The mode is kept in the URL as `?view=infrastructure`. Switching modes keeps the reader on the same date.

Data sources for the infrastructure mode: the October and November archive-pointer indexes from `abdymok/40` main at commit 43c11a7, and the December index from commit a8e4cb4 (1 to 9 December). The current December index on `40` main covers only 1 and 2 December, so this is not the current file.

The squares come from a keyword sort of headlines using four named rules. It has not been reviewed.

## infrastructure-entries-audit.csv

One row for each of the 610 entries: filed day, entry ID, proposed square (d, s or x), the rule that placed it, the headline, a note where the ID date differs from the filed day, and an empty `reviewed_square` column for corrections.
