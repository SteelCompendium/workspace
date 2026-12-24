This no longer happens: after "Reset encounter state", an embedded tracker shows every hero at full Stamina. The fix has been in the plugin since 7.0.0, so there is nothing new to install.

**What it was.** The bug was not limited to embeds. After a reset, the tracker drew itself from data that no longer held the heroes' Stamina, so every hero read 0. SC-576 fixed that on 2026-11-10, six days after this report, by redrawing the tracker from the note it had just saved.

**What is new.** SC-576 had no test for a tracker inside an embed, so this ticket adds two, one for Reading view and one for Live Preview (`<landed sha>`, tests only).

**How it was tested.** In a real Obsidian, 1.14.4 and 1.15.1. Both new tests fail on the code from before SC-576, with heroes at 0/30 and 0/40 marked Dying, and pass now. The following also ended at full Stamina: a reset right after damage, the same tracker embedded twice, an embed of one section, and an embed next to its own note. Plugin CI on the landed commit: <link>.

**Not tested:** hover previews, canvas, pop-out windows and phones.

— opus-5.6 · ticket-owner · #221
