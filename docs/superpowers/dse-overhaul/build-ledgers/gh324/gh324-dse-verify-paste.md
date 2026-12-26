# dse-verify paste for #324

Four exact replacements, all in `.claude/skills/dse-verify/SKILL.md`. Each old text occurs exactly once. Replace only the quoted text; the rest of the line stays.

The Plugin CI result for the landed commit is not in the entry. Add it once it is known. If the landing changes the sha `9e399530`, change it in the replacements.

## 1. CURRENT entry (adds the new one above, and turns the old one into PREVIOUS)

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**CURRENT — dse develop @ `2ed07425` (2026-12-25;
````

New:

````text
**CURRENT — dse develop @ `9e399530` (2026-12-25; GitHub #324 on `2ed07425`; a failed lifecycle scenario is pictured when its check fails, before the cleanup; test harness, jest and docs only, no plugin code; NOT released):** tsc clean (incl. `tsc -p e2e`) · lint 0 errors (1 warning) · `lint:review` **0 errors / 42 warnings** · jest **16441 passed / 2 skipped** in a fresh worktree (+21 and one suite, `test/unit/build/lifecycleFailShots.test.ts`); expect 16442 / 1 with the shots cache (not run) · lifecycle **66/66** (no new scenario) · e2e **`OBSIDIAN-E2E done: 1049/1056 ok, 0 failed, 7 known-bug, coverage: 564/564 pairs`**, run on `3aa7d9e2`, two commits earlier (same bundle, same `e2e/`) · shots 656, freeze 320/320 and parity 0 / 0 / 24 carry from `2ed07425` (no `src/`, stylesheet, fixture or `e2e/` change) · `main.js` sha256 `39c8ccaa2392821f5c137e55f5cd10fd5764c61bcc702a0a4bb5cefe51a96978` and `styles.css` `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37` (both unchanged). A green lifecycle run takes no picture. 11 scenarios now judge a trial before its cleanup (`judgeNow`); conditions and messages are unchanged. Ledger: `docs/superpowers/dse-overhaul/build-ledgers/gh324/`.

**PREVIOUS — dse develop @ `2ed07425` (2026-12-25;
````

## 2. Lifecycle gate paragraph: the FAIL line

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
a failure prints `… FAIL: <assertion> [shot <path>]` and exits 1.
````

New:

````text
a failure prints `… FAIL: <assertion> [shot <path>] [shot at the end <path>]` and exits 1. Since GitHub #324 `<id>-FAIL.png` is the page when the first check failed, `<id>-FAIL-2.png` and up (five at most) are further failing cells, and `<id>-FAIL-end.png` is the page after the cleanup (what `<id>-FAIL.png` was before). `[no shot of the failing state]` means the error was not a check, or the picture failed.
````

## 3. Lifecycle authoring footguns: how a scenario must fail

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
**Lifecycle authoring footguns (SC-540, 2026-11-02, measured):**
````

New:

````text
**Lifecycle failures must go through the harness (GitHub #324), or the FAIL screenshot is late or missing:** `t.expect` / `t.waitFor`, `throw t.fail(msg)` instead of `throw new Error(msg)`, and `t.problems()` or `t.cellProblems()` instead of `[]` for a list of failures. Judge a trial's record before its cleanup (`judgeNow`). Clean up through `t.reset` / `t.ev`, never with `fs`. Details: `visual-harness/README.md`, "Writing a scenario".

**Lifecycle authoring footguns (SC-540, 2026-11-02, measured):**
````

## 4. CI section: the artifact

File: `.claude/skills/dse-verify/SKILL.md`

Old:

````text
(14 days): its log + the FAIL screenshots.
````

New:

````text
(14 days): its log + the FAIL screenshots (`<id>-FAIL.png` = when the check failed, `<id>-FAIL-end.png` = after the cleanup; #324).
````
