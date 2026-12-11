Landed: a compendium note you edited is no longer moved to the trash on a later Sync, in a vault that ran the 7.0.0 migration. It is on the plugin's develop branch for the 7.0.0 release; it is not deployed or released yet.

Nothing is waiting on you. I'm closing this ticket as Done.

One follow-up came out of the review: SC-732 (Low, Backlog). When a Sync fails before it starts, there is no Notice, only a console error. That was already true on every Sync path before this change.

+++ Agent notes

* dse develop 294372be (SC-710, 6 commits on 5561e4c3); workspace merge 4d90c515, pointer bump 1922323c, bookkeeping 4cb7da98.
* Ledger preserved: `docs/superpowers/dse-overhaul/build-ledgers/sc710-edited-note-trash-second-sync/`.
* Gates at landing: jest 15413/2; e2e full 1006/1022 ok, 0 failed, 16 known-bug, 558/558; lifecycle 63/64 (G-S112 = SC-719); shots 656 / freeze 280/280 / parity 0/0/24 carry.

+++
