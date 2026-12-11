**Cause found: G-S112 fails because Obsidian updated itself to 1.16.1 on 2026-12-09, not because of plugin code. The plugin behaves correctly; only the test's own setup check fails.**

Measured by the SC-693 reviewer on 2026-12-10:

- On a clean `develop` `545a4804` build, G-S112 failed 2 of 2 runs under Obsidian 1.16.1.
- Under Obsidian 1.15.1 it passed, both on that clean build and on the SC-693 branch. The reviewer pinned 1.15.1 by pointing `HOME` at a folder holding only the 1.15.1 asar.
- Under 1.16.1 the plugin writes the notes correctly in every phase. Phases (a), (b), (c) and (g) save into the hovered counter, (d) saves `Edited`, and (e) and (f) refuse.
- The failing check is the scenario's precondition. It expects the hover text to start with a stray line break, and 1.16.1 no longer produces that break. So the CRLF branch SC-619 added to `cardLinkLine` is never reached in this scenario now.
- The lifecycle harness always launches the newest Obsidian installed. So the earlier 64/64 base numbers were measured on 1.15.1.

This answers the ticket's "first check". What remains is to rework the scenario so it still reaches the CRLF branch under 1.16.1, or to retire that precondition. In either case, record the reason in `dse-verify`.

+++ Agent notes

* Reviewer logs (machine-local): `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc693-r10-rereview/logs/lc-gs112-base-1161-run1.log`, `lc-gs112-base-1161-run2.log`, `lc-gs112-base-1151.log`, `lc-gs112-head-1151.log`, and `lc.sh` for the 1.15.1 pin.
* Full write-up: INFO-2 in `docs/superpowers/dse-overhaul/build-ledgers/sc693-ds-list-enter-stale-token/sc693-r10-rereview-report.md`.

+++
