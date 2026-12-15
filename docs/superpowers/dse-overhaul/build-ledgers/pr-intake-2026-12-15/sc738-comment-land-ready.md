Nine of the ten PRs are going into 7.0.2. They passed review and the full test battery together. Nothing needs you; the dispatcher merges them and releases 7.0.2 on your earlier go.

**Taken (all by LegendaryGatz):**
- #300 — the initiative tracker gets a book button that opens a hero's or creature's statblock. It is a small feature, not a fix, and it writes nothing to notes.
- #301 — a quoted characteristic score `"+2"` is drawn as +2, not ++2.
- #302 — the "Unknown SCC code" card names the real insert command.
- #303 — a quoted counter value steps as a number (before, `"5"` plus one made `51`).
- #304 — the "Enable rolling" help text no longer names `ds-roll`.
- #305 — "Power Roll + Reason + 2" adds the 2. The release notes tell anyone who added the bonus by hand to remove it.
- #306 — in a montage, typing as soon as Set limits opens replaces the Success limit.
- #307 — inserting a Montage Test, Party or Project block no longer writes an `_dse_anchor:` line.
- #308 — a hand-written condition `High Ground` matches `high-ground`.

**Left out:** #309 (hunkyukang, non-Latin condition names). It needs the contributor to rebase it onto develop after #308. As written it turns the jest suite red and conflicts with #308. Follow-up: SC-739.

**Other follow-ups filed (Backlog):**
- SC-740: roll lines with two trailing numbers.
- SC-741: polish for #300's book button (it shows in print, focus after a window closes, and its tap size).
- SC-742: the rolling-settings screenshot that #304 left undone.

---

Gates on the local merge of the nine PR heads (dse `9d7073e2`, tree `94abee38046b679478ecc569a3144decedc93f8d`):
- tsc and lint are clean, and `lint:review` reads 0 errors / 41 warnings, the same as before.
- jest: 15531 passed / 1 skipped (+49 new tests).
- e2e: `1014/1029 ok, 0 failed, 15 known-bug, coverage: 564/564 pairs`.
- lifecycle: 63/64. The one failure is G-S112, the known SC-719.
- shots 656, freeze 280/280, parity 0/0/24.
- `main.js` `06527260…0f82`, `styles.css` `0e8d6e3c…d536`. `styles.css` changes only because of #300's new rules; no frozen screenshot moved.

Each PR was reviewed by an independent Opus reviewer, who ran its new tests against develop to confirm they fail there.

A docs-only commit on top (dse `65adb168`) adds the 7.0.2 changelog entries and corrects two doc sentences from #301 and #308. The build output is byte-identical.

The release kit is in `.superpowers/sdd/pr-intake-2026-12-15/`: `sc738-release-commands-7.0.2.sh` and `sc738-release-notes-7.0.2.md`.
