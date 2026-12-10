**Ask: it is not rare. Should DSE work around it now, or wait for Obsidian's fix?** Reply "build it" or "wait". The Obsidian report text you asked for is below, ready to paste.

**Why I call it not rare.** All of these use default settings and ordinary play. Each leaves the embedded tracker showing an old state, and the next click on it is refused:
- **Tracker note open beside the session note.** You damage a hero in the tracker note's own pane, then heal them back to the same stamina. The session note's embedded copy is stale. 18 of 18 runs.
- **Edit and Undo.** You edit the tracker note's text, then press Ctrl+Z. 6 of 6 runs.
- **Play in Reading view, then switch the session note to Live Preview** (Ctrl+E) after a change and its reversal, for example damage then heal. 8 of 9 runs.

It only needs the note to land back on the exact same text, and DSE writes its blocks in a fixed form, so a damage that is healed back lands there. Clicks made inside the embed itself are fine: 0 of 27 runs went stale.

**"Build it"** means my earlier plan:
1. Redraw any embedded tracker card that no longer matches its file, whenever that file is written. Plain text around the card inside the embed stays stale; that part is Obsidian's.
2. If a click is still refused, redraw the card and say "this embed was out of date and has been refreshed; click again".

**"Wait"** means we close this ticket once you've filed the report, and nothing changes in DSE.

---

**Text for the Obsidian team** (tested in a vault with no plugins, Obsidian 1.15.1 on Linux, 6 of 6 runs; screenshot below):

```
Title: Embedded note doesn't update when its note goes back to the text the embed first showed (e.g. after Undo)

An embed (![[B]]) stops following its note when the note returns to the exact text the
embed showed when it was first rendered. The embed keeps showing the in-between text
until the host note is reopened. Any other change updates it normally.

Steps (sandbox vault, no plugins):
1. Create note B containing: Hello
   Create note A containing: ![[B]]
2. Open A. Open B in a split pane (editing view).
3. In B, type " world" at the end. A's embed shows "Hello world".
4. In B, press Ctrl+Z. B reads "Hello" again.

Expected: A's embed shows "Hello".
Actual: A's embed still shows "Hello world".

Same result with A in Reading view or Live Preview, and when the file is changed and
then restored on disk (sync, git checkout).

Likely cause: the markdown embed's onFileChanged reloads only when the new text
!== this.data, but this.data is set only on the first load and on save(), not when
the embed reloads. After one reload, going back to the original text looks like
"no change". Setting this.data when the embed reloads fixed every case in our tests.

Obsidian 1.15.1, Linux.
```

{{IMG:sc538-r2-plain-undo-stale.png}}
*Step 4 done. Left pane (note A): the embed still reads "Hello world". Right pane (note B): "Hello".*

---

**Two new tickets from this probe** (Backlog, not part of this decision):
- SC-559: with the experimental edit form, a Save and then a revert in an embedded tracker lets the next click write the old value over the file. It is a wrong write, not a refusal. It is experimental-only, so it is not in the 7.0.0 build.
- SC-560: an embedded tracker reads 0/30 stamina after "Reset encounter state", while the file is fine.

Mechanics: probe on dse develop `d689b719`, Obsidian 1.15.1. The Undo-before-autosave variant is also stale (6/6), because the embed follows the editor's unsaved text, so the steps need no wait. Report: `.superpowers/sdd/sc538-embed-stale-tracker/sc538-r2-rarity-report.md`.
