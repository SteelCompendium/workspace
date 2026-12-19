# SC-719 decisions ledger (GitHub draw-steel-elements#287)

Effort: `sc719-gs112-crlf-hover`. Worktree: `/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover`
(dse submodule branch `sc719-gs112-crlf-hover`, cut at `fc741146`; develop tip at dispatch `6f067850`).

Tracker note: the Linear ticket SC-719 was Canceled 2026-12-13 with label `Moved to GitHub`; the live
issue is https://github.com/SteelCompendium/draw-steel-elements/issues/287.

## Rulings (verbatim, dated)

### 2026-12-19 — task from the dispatcher (relaying Scott's goal; not a Scott comment on the ticket)

> Goal: make the DSE plugin's real-Obsidian lifecycle gate (`npm run obsidian-lifecycle` in
> draw-steel-elements) pass 64/64 on clean `develop`. Today it is 63/64: scenario G-S112 (hover
> preview of a HEADING of a CRLF note, added by SC-619) fails on clean develop. [...] Not known:
> whether the failure is a real product regression under Obsidian 1.16.1 (CRLF heading hover writes
> broken for users) or the scenario's harness assumptions breaking. Establish which, with evidence,
> before fixing. If it is a product bug, fix the product and keep the scenario honest; do not weaken
> the scenario to get green.

> Why this matters now: Scott wants lifecycle (plus shots and freeze) added to CI as required checks
> for contributor PRs. A baseline-red scenario blocks that. Putting those gates into CI is NOT part of
> this ticket; just report anything you learn that bears on it (runtime per part, the Obsidian version
> the lifecycle harness uses vs the one e2e pins, host dependencies).

> Constraints: Work only in an isolated worktree [...]. DSE integration branch is `develop`; `main` is
> released code only. Never create a tag or release on draw-steel-elements. No Claude/AI attribution
> or co-author trailers in commits or PR text. Run G-S112 with `--only=` parts as the skill describes
> (it lives in part 7: `G-S108,G-S112,G-S115`), output to a log, and read real exit codes. Docs are
> part of done (dse-verify skill CURRENT block, handoff), all in the repo, nothing in machine-local
> memory.

## Prior evidence (another agent's claim, to be verified independently)

SC-693 r10 reviewer, 2026-12-10 (INFO-2 in
`docs/superpowers/dse-overhaul/build-ledgers/sc693-ds-list-enter-stale-token/sc693-r10-rereview-report.md`):
G-S112 red 2/2 on clean `545a4804` under Obsidian 1.16.1, green under 1.15.1 (HOME pointed at a folder
holding only `obsidian-1.15.1.asar`). Claims the product is correct in every phase on 1.16.1 and only
the check "the hover's part starts with the heading line's LF" fails. Not independently reproduced.

## Facts at dispatch

- `manifest.json` `minAppVersion` is `1.13.0`, so users on 1.13 to 1.15 still run the Obsidian that
  produces the stray LF. The `cardLinkLine` CRLF branch stays.
- Both `~/.config/obsidian/obsidian-1.15.1.asar` and `obsidian-1.16.1.asar` are installed on this host.

## Round 1 result (2026-12-19, reviewer; report `sc719-r1-investigation-report.md`)

Verdict BOTH. (1) G-S112's failure is a harness assumption: on 1.16.1 every write/refusal in (a)-(g) is
byte-correct; only the anti-vacuity precondition fails. Obsidian 1.16.1 changed where a heading hover's part
starts: `d=e.current.position.end.offset+1` (1.15.1) became
`d=e.current.position.end.offset,d+=o.startsWith("\r\n",d)?2:1` (1.16.1), so a CRLF note's part no longer starts
with a stray LF. (2) A real product defect on 1.16.1 that G-S112 does not exercise: a heading hover of a note
whose heading line ends CRLF and whose next line ends LF only (mixed endings; "mixA", "mixC") refuses + with a
false "changed on disk first" Notice. Cause: the SC-619 `crlfHover` branch (`ReadingModeBlockHost.ts:1129`)
drops a `\n` that on 1.16.1 is a real blank line. Safe failure (nothing written), saves on 1.15.1.

## Owner rulings on findings (2026-12-19)

1. **Product fix is in scope and is P1 (alignment, not prefix, not a version gate).** When the `crlfHover`
   condition holds, compare the part as-is first; only if the as-is reading fails the whole-part line compare,
   drop the leading LF and compare again. No `requireApiVersion` gate: a version number would couple the plugin
   to Obsidian's internal slice and break silently if it changes again. The branch stays (minAppVersion 1.13.0).
2. **Scenario: option A.** G-S112's precondition becomes version-exact: below 1.16.0 the head must start with
   the stray LF; from 1.16.0 it must be exactly the CRLF line break form and must not start with LF; anything
   else fails naming version and head. Every outcome assert stays. Add phase (h): the mixA note, a real +,
   expected SAVED on both versions. Option C (accept either model) is rejected: it is "accept whatever
   Obsidian does".
3. **Harness pin: fold in.** `DSE_LIFECYCLE_ASAR=<x.y.z>` picks which installed asar the lifecycle harness
   launches (hard failure if absent), and the default "newest" uses a real semver compare instead of the
   lexicographic `.sort()` at `obsidian-lifecycle.mjs:9411`. Reason: the fix has to be gated on both slices,
   and the old-slice path needs a supported way to run. No automatic double run; that is CI design, out of scope.
4. **Jest: add a 1.16 slice model** and run the CRLF hover suite over both models; mixA must save on both.
5. **e2e CRLF-hover spec (e2e pins 1.14.4): dropped from this ticket.** Reason: jest two-model plus the
   lifecycle pin cover both slices; an e2e spec moves the coverage-pair baseline and belongs with the CI
   decision. Reported to the dispatcher as a CI-bearing note, no ticket.
6. **Other version-tied scenario comments (13 lines): dropped**, they are comments on green scenarios.
7. Full e2e runs once, on the final sha after review; not in the implementation round.

## Round 2 result (2026-12-19, implementer; report `sc719-r2-implement-report.md`)

Head `b53ea027`, 4 commits on develop `060eff11` (develop moved from `6f067850` during the round: docs and
`.gitignore` only). jest 15587 / 2 skipped (+27 on 15560 / 2); tsc clean; lint 0 errors / 1 warning;
`lint:review` 0 / 42; lifecycle 64/64 on 1.16.1 (seven parts: 183, 324, 402, 294, 392, 292, 202 s);
part 7 pinned to 1.15.1 3/3. Part 6 is `G-S92,G-S96,G-S97,G-S99` (my r2 brief wrongly said `G-S92` alone).
Side effect reported: a CRLF note converted to LF from outside while its hover is open now saves instead of
being refused. Sent to the r3 reviewer as the priority probe (does the save keep the outside conversion?).

Context for the side effect (from dse-verify line 509 and the SC-619 ledger
`docs/superpowers/dse-overhaul/build-ledgers/sc619-crlf-hover-refusal/decisions.md`): the refusal of a
"CRLF converted to LF while the hover is open" + was a residual SC-619 introduced ("base saved") and its owner
accepted under Scott's standing ruling, verbatim, 2026-11-10: "Save nothing with a notice is fine." That ruling
permits a refusal for unsure writes; it does not require one. If r3 measures the save as correct (built from the
fresh file text, hovered counter, outside conversion kept), the fix restores the pre-SC-619 behaviour and the
residual is gone. If r3 measures an outside change being overwritten, the refusal comes back.

## Round 3 result and rulings (2026-12-19, independent reviewer; report `sc719-r3-review-report.md`)

Verdict APPROVE WITH FIXES on `b53ea027`: 0 CRITICAL / 0 HIGH / 0 MEDIUM / 2 LOW / 6 INFO. Real Obsidian, 52 cells
x {1.15.1, 1.16.1} x {fixed, pre-fix}: no write in the wrong counter, bytes outside the written block unchanged.
Jest fuzz 2,500 cases per slice model: 0 wrong writes, 0 false refusals; saved-to-refused 0. Six scenario mutations
each turn G-S112 8/8 red. Section-8 probe: the "CRLF converted to LF while the hover is open" save is built from the
fresh file text `Vault.process` hands over, keeps the conversion and keeps outside edits; the snapshot only confirms
placement. So the SC-619 residual is gone and no outside change is lost. Reviewer gates: tsc clean, lint 0/1,
jest 15587 / 2, part 7 3/3 on 1.16.1 (203 s) and on pinned 1.15.1 (202 s).

Owner rulings:

- LOW-1 (comment wording), LOW-2 (CHANGELOG wording): fold into round 4.
- INFO-1 (make the below-1.16.0 head check exact): fold.
- INFO-3 (say only 1.15.1 and 1.16.1 were measured; the 1.16.0 boundary is assumed): fold.
- INFO-4 (fail at start when `DSE_LIFECYCLE_ASAR` differs from the running version): fold.
- INFO-5 (end-anchor `semverParts`): fold.
- INFO-6 (three exotic shapes not measured): dropped. None can produce a valid card.
- Follow-up "a second + inside the Notice rate-limit window is refused with no Notice": dropped from this ticket.
  It predates the change (seen on the pre-fix bundle) and is the Notice rate limit; reported to the dispatcher only.
- INFO-2 (on 1.16+ G-S112 stays green with the SC-619 branch removed; only jest and a pinned 1.15.1 run hold the
  1.13-1.15 path): no code change; it is a fact for the CI decision and goes in the handoff and the final report.

Tracker: workspace `origin/main` (`ebd7a061`, 2026-12-1x) now says DSE plugin tickets live in GitHub issues, not
Linear. The live issue is draw-steel-elements#287 (OPEN). The plugin's posting script only posts to Linear, so the
owner posts nothing and hands the comment text to the dispatcher.

## Round 4 result (2026-12-19, implementer; report `sc719-r4-implement-report.md`)

Plugin head `230514d0` on develop `060eff11` (one commit on `b53ea027`; `main.js` sha256 unchanged `a1ded33f…b3af`,
only a comment changed in `src/`). Superproject head `6b9f205a` on main `c82c9903` (4 docs commits + pin commit).
Gates at `230514d0`: tsc clean; lint 0 / 1; `lint:review` 0 / 42; jest 15587 / 2; lifecycle 64/64 on 1.16.1
(183 / 324 / 403 / 294 / 391 / 292 / 203 s); part 7 pinned to 1.15.1 3/3 (202 s); full e2e
`OBSIDIAN-E2E done: 1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs` (496 s, one run).
Owner verified the summary lines and RC=0 in the logs, both trees clean, both branches fast-forward of their
tracked branch, no attribution trailers.

## Round 5 result and rulings (2026-12-19, scoped re-review by the r3 reviewer; report `sc719-r5-rereview-report.md`)

APPROVE WITH FIXES: 0 CRITICAL / 0 HIGH / 0 MEDIUM / 1 LOW / 3 INFO, all docs wording in the workspace files.
The six folded findings are resolved; the below-1.16.0 head check is exact (mutations 8/8 red on both versions);
the pin mismatch exits 2 before any scenario. Rulings: LOW-1, INFO-1, INFO-2, INFO-3 all folded into a docs-only
round 6 (superproject only; the plugin head does not move). Owner reviews that docs delta personally (docs-only,
wording prescribed by the reviewer).

## Round 6 result (2026-12-19, implementer, docs wording only) and LAND-READY

Superproject head `60bcc498` on main `c82c9903` (three docs commits on `6b9f205a`: r5 LOW-1, INFO-1, INFO-2, INFO-3
applied; ledger copy refreshed). Plugin head unchanged `230514d0` on develop `060eff11`. Owner read the word-diff
of `SKILL.md` and `HANDOFF.md` and the new CURRENT block: matches the reviewer's prescription and the measured
numbers. Both trees clean, both branches fast-forward of their tracked branch, no attribution trailers.

**LAND-READY, not landed.** Nothing pushed. Landing is the dispatcher's. At landing: the CURRENT block and the
handoff entry say "land-ready, NOT landed" and need the landed line; this section is not in the in-repo ledger
copy (copy this file again). No comment was posted on GitHub #287; the draft is `sc719-comment-287-draft.md`.
