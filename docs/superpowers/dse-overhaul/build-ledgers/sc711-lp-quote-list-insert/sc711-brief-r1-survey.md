# SC-711 r1 — real-Obsidian survey: which fenced-block shapes does Live Preview draw under `> - item`?

You are the r1 survey worker for SC-711. Your final text goes to the ticket-owner, not a human.

## 1. Context loading

- Read first: the ledger `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc711-lp-quote-list-insert/sc711-decisions.md`
  (the spec, owner calls O1 / O2).
- Prior art: SC-692 r2 review report
  `/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/build-ledgers/sc692-insert-several-cursors/sc692-r2-review-report.md`
  — line 18 says how that reviewer ran a temporary real-Obsidian probe spec (`zz-rv2-probe.e2e.ts` copied into
  `e2e/specs/authoring/`, run with `--only=ZZR-…`, then deleted); line 80 is the finding this ticket came from (ZZR-08).
  Its screenshots: `…/sc692-insert-several-cursors/evidence/rv2-single-quote-list-{lp,rv}.png`.
- Gate/harness reference: `/home/scott/code/steelCompendium/workspace/.claude/skills/dse-verify/SKILL.md` (large — read the
  battery table and the e2e section, not the dated history).
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc711-lp-quote-list-insert`, plugin at
  `/home/scott/code/steelCompendium/worktrees/sc711-lp-quote-list-insert/draw-steel-elements`, branch
  `sc711-lp-quote-list-insert`, at dse `develop` `e38f7838`. Verify with `git -C <plugin dir> log --oneline -1` before
  anything. Fresh worktree: no `node_modules` — run `npm ci` once (via a script file through
  `devbox run -c <abs plugin dir> -- bash <script>`, output to a log).
- **Never call the tracker (Linear)** — not to read history, not to post. The ledger is your context.
- The main checkout's dse dirt (`demo-vault/Welcome.md` modified, untracked `compendium-manifest.json` / `demo-vault/*.md`) is
  Scott's live vault — expected, not yours, do not touch or flag it.

## 2. The task (survey only — change nothing in `src/`, commit nothing)

Ticket text (quoted from the ledger): "Put the cursor at the end of a list item inside a plain quote (`> - item`) and run
an insert command … The block is written under the list item, but Live Preview shows the fence as plain text instead of
drawing the counter. Reading view draws it. … First check whether Obsidian's Live Preview draws any hand-written fenced
block in that position."

Owner call O2 (quoted): "a written shape that (a) Live Preview draws, (b) Reading view still draws, and (c) keeps the
block inside the list item (Reading view shows it nested under the item)."

Do this in real Obsidian (the e2e harness, temporary probe spec, deleted afterwards):

1. **Record the exact bytes the insert writes today** for "Insert Draw Steel: Counter" at `> - item|` (cursor at end of
   the item). Also for a nested item `> - a\n>   - b|`, and a numbered item `> 1. item|`. Read `src/authoring/blockInsert.ts`
   (`blockContextOf` / `planBlockInsert`) so you can say which branch produces it.
2. **Hand-write shapes and measure, per shape: Live Preview draws the counter? (yes/no — check for the plugin's rendered
   element in the LP DOM, not just a screenshot); Reading view draws it? Reading view nests it inside the `<li>`?**
   Minimum set (use `ds-ct` / counter content, same body as the insert writes):
   - S1 today's inserted shape (from step 1).
   - S2 fence indented to the list content column inside the quote: `> - item\n>   ```ds-ct …`.
   - S3 same with a blank quote line between item and fence: `> - item\n>\n>   ```ds-ct …`.
   - S4 deeper indent (4 spaces) and tab-indent variants of S2.
   - S5 quote level, out of the list: `> - item\n>\n> ```ds-ct …`.
   - S6 control, list without a quote: `- item\n  ```ds-ct …` (does LP draw a fence in a plain list item?).
   - S7 control, callout instead of plain quote: `> [!note]\n> - item\n>   ```ds-ct …` (SC-675 handled callouts).
   - S8 control, plain quote without a list: `> ```ds-ct …`.
   - Repeat S1, S2, S6 with a NON-plugin fence (` ```js `) and note whether Obsidian's own LP draws it as a code-block
     widget or as text. This separates "Obsidian does not render fences there in LP" from "DSE's processor is not invoked".
3. **Find out where LP drawing comes from.** Is DSE's LP rendering just `registerMarkdownCodeBlockProcessor` (Obsidian
   decides where LP draws it), or does DSE have its own CM6 extension that could be taught this position? Cite file:line.
4. **Conclude:** is there a shape meeting O2 (a)(b)(c)? If yes, which, and what `planBlockInsert` change would produce it
   (describe, do not implement). If no, which shapes meet (a)+(b) only, and is the limit Obsidian's (evidence: the ` ```js `
   control, and whether a plugin-side CM6 path exists).

Delete the probe spec when done; `git -C <plugin dir> status --short` must be clean (except `node_modules`/build output
the harness normally leaves ignored). Report if it is not.

## 3. Gates

No code change, so no battery. The probe run must use the e2e harness's own `--only=` filter. Do not run the full e2e.
For reference, current develop `e38f7838` numbers (SC-692 r3 measured): jest 15044 / 2 skipped; e2e
`944/964 ok, 0 failed, 20 known-bug, coverage: 540/540 pairs`; lifecycle 64/64.

## 4. Report

- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc711-lp-quote-list-insert/sc711-r1-survey-report.md`.
  **Open with a ≤10-line executive summary** (the answer to step 4, the S-table verdict in one line).
  Then a table: shape | exact bytes | LP drawn | RV drawn | RV nested in li | ` ```js ` LP widget.
- Evidence (screenshots of the deciding shapes — at most 6, LP and RV pairs; the probe logs; the probe spec copy) into
  `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc711-lp-quote-list-insert/evidence/`, every filename prefixed
  `sc711-r1-`.
- If the report-file write is blocked by your harness, return the report inline.

## 5. Return contract

Final text: raw facts — verdict (shape found / Obsidian limit / unclear), the per-shape table in one compact block, plugin
sha (must still be `e38f7838`), `git status` clean yes/no, **and the absolute path of every evidence file**. No prose.

## 6. Footguns (all apply)

- `devbox run -c <abs dir> -- bash <script file>` — never `cd` inside a compound command; devbox eats `$?` and pipes eat
  failures. Write scripts with the Write tool into a private scratch subfolder
  `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc711-r1-<yourAgentId>/`
  with unique names. Never a generic `gate.sh`.
- Every git command as `git -C <absolute path>`. Never `cd X; git …`.
- Run each probe as ONE blocking foreground call, output redirected to a uniquely named log file in your scratch folder
  (the 600 s stream watchdog kills silent agents; split runs to stay under the 10-minute tool timeout). No background
  jobs, no `Monitor`. Never key a wait on a scratch filename or its contents — the scratch dir holds stale logs from other
  branches; read your own process's output.
- Kill only by PID, only a PID whose command line contains `worktrees/sc711-lp-quote-list-insert/` or whose
  `readlink /proc/<pid>/cwd` is inside it. Never `pkill`/`killall` by pattern — other efforts run the same harness now.
- Never `rm` with a glob or a shell variable in the path; never `rm -rf` anything under `.superpowers/` or `/tmp` that you
  did not create and record by literal path. Never touch the shared `.superpowers/sdd/freeze-baseline.sha256`.
- Workspace-level files live in YOUR worktree's superproject (`/home/scott/code/steelCompendium/worktrees/sc711-lp-quote-list-insert/…`),
  never under `/home/scott/code/steelCompendium/workspace/` — except this effort's ledger dir named above.
- You cannot `SendMessage` me. If you need input, end your turn with `STATUS: NEEDS_CONTEXT` and the question; I will resume
  you. If you ever do send a message anyway, its first word must be `SC-711:`.
