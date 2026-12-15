# SC-738 r1 — independent PR review (reviewers A, B, C)

Read `sc738-brief-common.md` in this dir first; everything there applies.

Scott's ruling (verbatim, from the ledger): "Thre are new PRs in the repo - please look over these, review the code,
and pull in what makes sense, then release 7.0.2"

Your job: an adversarial, independent review of your assigned PRs so the owner can rule merge / don't merge. These are
community contributions into a release (7.0.2) that real users auto-update to. **Execute and probe, don't just read.**

## Your tree

Do NOT check anything out in `/home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements`
(another worker is merging there). Make your own detached scratch tree:

    git -C /home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements worktree add --detach <scratch>/sc738-r1-<A|B|C>/tree refs/pr/<first PR>

(`<scratch>` = the scratchpad path in the common brief.) Switch PRs inside it with `git -C <tree> checkout --detach refs/pr/<n>`;
`npm ci` once (again only if `package.json`/`package-lock.json` differ). When done:
`git -C /home/scott/code/steelCompendium/worktrees/pr-intake-2026-12-15/draw-steel-elements worktree remove --force <literal tree path>`.

## For each PR

1. `gh pr view <n> -R SteelCompendium/draw-steel-elements` (body) and the linked GitHub issue (`gh issue view`), and
   `git -C <tree> show refs/pr/<n>`. Does the change fix what the issue describes, completely, without breaking
   neighbouring behaviour? Check every claim the PR body makes.
2. Run `tsc`, `lint`, `lint:review` (report errors/warnings vs baseline 0/41) and the jest suites the PR touches plus
   the suites of the modules it changes (not the full 15k suite — the merge worker runs that).
3. **Non-vacuity probe:** apply only the PR's new/changed test files onto `origin/develop` source and confirm they FAIL
   there (and pass on the PR). A test that passes on both is a finding.
4. Probe the edge cases yourself with small throwaway jest tests or node scripts in your scratch dir (do not commit).
   Anything that writes into a user's note gets integrity probes: content above/below the block survives, two
   same-kind blocks don't cross-talk, hand-edited content survives a re-trigger.
5. Obsidian guidelines (`obsidian-plugin-development` rules): `activeDocument`/`activeWindow`, `registerEvent`/
   `registerDomEvent` cleanup, no `innerHTML`, `createEl`, sentence-case UI text, a11y (keyboard, aria-label on icon
   buttons), CSS scoped and using Obsidian variables.
6. Note any docs the PR edits (`docs/*.md`) that now say something false, and any `styles-source.css` change (it moves
   `styles.css` and possibly frozen screenshots).

## Findings and verdict

Per PR: findings by severity (BLOCKER / HIGH / MEDIUM / LOW / INFO) with `file:line`, a failure scenario, and a
prescribed fix; then a verdict line: `#<n> VERDICT: MERGE` | `MERGE (notes)` | `DON'T MERGE — needs contributor change: <what>`
| `DON'T MERGE — <reason>`. A PR may not be fixed by us (no pushes); anything that needs a code change to be safe is
"needs contributor change". Distinguish clearly between "blocks merge" and "worth a follow-up ticket".

Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/pr-intake-2026-12-15/sc738-r1-review-<A|B|C>.md`
(≤10-line executive summary first: one verdict line per PR).

## Assignments

- **Reviewer A — #300** (feature, +954 −93: open a hero's or creature's statblock from the initiative tracker, issue
  #78). Largest risk in the set. Extra scrutiny: `src/elements/initiative/view.ts` rewrite (+168 −71) — any regression
  in existing tracker behaviour (turn order, stamina edits, minion pools, conditions, round advance); whether it writes
  to user files and how; `StaminaEditModal`/`MinionStaminaPoolModal` changes; the new `styles-source.css` rules
  (scoping, tokens, does it move any existing selector); the e2e census/manifest changes (`test/dom/e2eCensus.test.ts`,
  `e2e/manifest/*`) — the e2e battery requires `coverage: Y/Y pairs`, so check the new spec is registered properly;
  mobile/popout safety of whatever opens the statblock (leaf/workspace API use). You MAY run the PR's own e2e spec
  (`e2e/specs/initiative/statblock-link.e2e.ts`) via the dse-verify e2e command shape if it supports a filter; the full
  e2e run belongs to the merge worker. Also say plainly whether this is safe to ship in a patch release.
- **Reviewer B — #308, #309, #301, #305.** #308 (hunk: `High Ground` matches `high-ground`, #231) and #309 (keep
  non-Latin letters in custom condition keys, #114; author hunkyukang, a different contributor; **#309's base is
  `main`, not `develop`** — review it as squashed onto develop) both edit `src/elements/conditionDisplay.ts`, and #308
  moves code from it into `src/utils/Conditions.ts`. Answer: after #308, is #309's fix still applied on the code path
  that matters, or does #308's new slug/matching path drop non-Latin letters again? Probe a combined tree (#308 then
  #309 squashed onto develop, in your scratch tree; report any textual conflict) with keys like `Ärger`, `불꽃`,
  `Огонь`, `High Ground`, `high-ground`, mixed-case, punctuation. Say which order (308→309 or 309→308) is right and
  whether #309 needs a contributor rebase. #301: quoted characteristic `"+2"`. #305: roll parse `+ 2` constants —
  check for parse regressions on other roll shapes.
- **Reviewer C — #302, #303, #304, #306, #307.** #303 changes counter value serialization (writes into notes:
  integrity probes required, and check what it writes back for a quoted value — does it rewrite the user's YAML type?).
  #307 removes `_dse_anchor` from three example.yaml scaffolds (montage, party, project) — confirm nothing reads that
  anchor and the inserted block still round-trips. #306 is a modal keyboard fix (check the e2e manifest change). #302
  adds command names to `src/authoring/commandNames.ts` — confirm the names match registered commands. #304 touches
  `visual-harness/docs-manifest.mjs` (docs screenshots) — say whether it moves any shot.
