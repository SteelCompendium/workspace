# SC-419 F brief — fix round for the two R4 reviews

You are the fix implementer for SC-419 (DSE 7.0.0 docs). Your final text goes to the SC-419
ticket-owner, not a human.

## 0. Context
- Ledger: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/decisions.md`
  — read it whole; the sections `## R4-X rulings (owner)` and `## R4-Y rulings (owner)` are
  your task list (FOLD = do it; DROP/TICKET = do NOT do it).
- Findings with exact evidence and prescribed replacement text:
  `.../sc419-r4-x-review.md` and `.../sc419-r4-y-review.md` (same dir).
- Style guide (binding): `.../sc419-r1-design.md` §4.
- **Workers never call the tracker.** No ticket ids or internal names in user docs.
- Worktree (dse): `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/draw-steel-elements`,
  branch `sc419-dse-7-docs`, head `d5901ce8` on develop `1c7e9c73`. Do not rebase.
  Main-checkout dse dirt (Scott's demo vault) is expected; leave it.
- **A gate worker is running lifecycle and e2e in this same worktree right now.** So:
  do NOT run `docs-shots`, `obsidian-lifecycle`, `e2e`, `shots`, or anything that writes
  `demo-vault/` or starts Obsidian/Xvfb. Do NOT touch `demo-vault/`. Commits to docs/test
  files are fine (e2e uses the built plugin from `src/`, which you won't touch).

## 1. Task
1. Apply every FOLD item from both rulings sections, except the two media items (R4-X L7
   hover-menu clip; the `common-fields-collapsed.png` focus ring) — those are step 3.
   Use the reviewers' prescribed text unless src says otherwise; verify each claim against
   `src/` as you write it. R4-X M3: every element page's YAML tip box must use that element's
   own field example, and must not state a list rule for a block that has no lists.
2. R4-Y L11: add `README.md` to `test/unit/docs/docsExamples.test.ts`'s page list.
3. Media (only when the owner resumes you with "G done"): R4-X L7 and the focus ring. Find
   the cause in `visual-harness/docs-manifest.mjs` / camera (pointer left over the element so
   the hover menu shows; focus left on the chevron), fix it there, re-run
   `npm run docs-shots -- --only=<file>` for the affected images only, and Read each PNG to
   check it. If the fix isn't small, report and stop.
   Until resumed, end your turn after steps 1, 2 and 4 with `STATUS: DONE (media pending)`.
4. Checks after steps 1–2:
   - `devbox run -c <worktree> -- npx jest test/unit/docs test/unit/build > <scratch>/f-jest.log 2>&1`
     → all pass (report counts).
   - mkdocs: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r1-k7q2/venv/bin/mkdocs build --strict -f <worktree>/mkdocs.yml -d <scratch>/site > <scratch>/f-mkdocs.log 2>&1`
     → passes, 0 warnings.
   - deferred-term and colour-word greps (commands in `.../sc419-r3-integration-brief.md` §2
     step 10) → no new hits.
   - `npx tsc --noEmit` and lint, if you touched the test file (dse-verify command shapes).
5. Commit after each coherent group (`docs(SC-419): …`; no co-author/AI trailers). Don't push.

## 2. Footguns
- Private scratch: `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-f-<random>/`,
  unique names. `git -C <abs path>` always. `devbox run -c <abs dir> -- …`, never `cd` in a
  compound command; devbox eats `$?`, so read each tool's summary line.
- Blocking foreground calls; no background waits, no Monitor. Never `pkill` by pattern. No `rm`
  with a variable path, no glob `rm`, never under `.superpowers/`.
- Write/Edit tools for files, not heredocs. If the report write is blocked, return inline.
- You cannot `SendMessage` me; if you need input, end with `STATUS: NEEDS_CONTEXT`. If you ever
  message anyway, the first word must be `SC-419:`.

## 3. Report and return
Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-f-report.md`,
≤10-line executive summary first, then one line per finding id: fixed (file:line) / not fixed
(why). Final text (raw facts): STATUS; head sha + commits; jest counts; mkdocs strict result;
report path; any finding you could not apply as prescribed and why.
