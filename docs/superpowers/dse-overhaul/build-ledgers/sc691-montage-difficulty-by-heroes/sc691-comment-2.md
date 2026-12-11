**Ask: can this close? The Set limits… window now has Easy, Moderate and Hard buttons that fill the two limits for the number of heroes on the board. It is built as you approved, reviewed, and ready to land on `develop`.**

The window in real Obsidian, opened on a board with 3 heroes whose limits are already Moderate's. Moderate carries a check mark and bold text as well as its teal border, so the choice does not rest on colour:

{{IMG:sc691-r4-obsidian-limits-open-3heroes-dark.png}}

After a click on **Hard**. The fields read 5 and 2. Nothing is saved until **Save**:

{{IMG:sc691-r4-obsidian-limits-hard-pressed-dark.png}}

**What you approved, as built**

- Each button shows the book's success limit / failure limit for the heroes on the board. Pressing it fills the two fields. You can still type any numbers.
- The limits are filled once. They do not change by themselves when a hero is added or removed later; press the button again.
- With no heroes on the board the buttons show the book's five-hero numbers, and the line under them says so.
- Nothing new is written to the note. The tracker still does not store a difficulty, and the docs say so.

**Three things I decided that you did not rule on.** Say so if you want any of them changed.

1. **The menu item is still called "Set limits…".** The docs and the changelog say the difficulty buttons are in that window.
2. **The window opens with the cursor in the Success limit field, as it always has.** The first build put it on the Easy button. The reviewer found that Easy then showed a focus outline that looked more "chosen" than the button that was really pressed, and that a stray Enter filled in Easy's numbers. I moved the cursor back to the field.
3. **The title spacing was left alone.** In my first comment I said the title sat too close to the first row. That was the test harness's drawing, not Obsidian: in real Obsidian the spacing is normal (see the pictures above). The other fault was real and is fixed: the labels and the three rows now line up on the left.

**One small case to know about.** With a single hero, Easy and Moderate are both 2 / 2, so both show the check. The docs mention it.

**Tickets I filed from this work (all Backlog, none of them caused by this change)**

- SC-726: a montage window stays open with old numbers when the same note is edited in a second pane. Its Save is refused, so nothing wrong is written.
- SC-728: typing right after Set limits… opens adds to the old number (4 becomes 47) instead of replacing it.
- SC-723 and SC-724: two problems in the test tooling.

---

For the record:

- Branch `sc691-montage-difficulty-by-heroes`: plugin `c4e67a05` on `develop` `48b4c2c5`; workspace changelog `ab81ddeb` on `main` `102fc581`. Not pushed; the dispatcher lands it.
- Independent review: round 1 found 1 medium and 4 low issues, all fixed; the re-review verdict is LAND with no open findings.
- Gates on `c4e67a05`: type-check and lint clean; jest 15171 passed / 1 skipped; real-Obsidian e2e `965/984 ok, 0 failed, 19 known-bug, coverage: 549/549 pairs` (one uninterrupted run); lifecycle 63/64, the one failure being G-S112 (SC-719, fails on clean `develop` too); 636 screenshots with none changed; freeze 280/280; parity 0 / 0 / 24; docs build with 0 warnings.
- Docs: `docs/gm-trackers.md` ("Set limits… and the difficulty buttons") and `docs/known-limitations.md`; changelog entries in the plugin and the workspace.
- Your approval ("yeah this is right. go with your recommended", 2026-12-10) reached me through the dispatcher session, not as a comment here.
