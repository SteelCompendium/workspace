# SC-791 decisions ledger

Ticket: site search shows codes such as `&lt;` in its results. A search for `lt` gives 325 results, 300 of them with a broken `&lt;`; `am` does the same to `&` in 7 of 502. The ticket's fix: "index and match the plain text, then escape the pieces around each highlighted term." Found by the review of SC-785.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc791-search-html-codes`, branch `sc791-search-html-codes` in every submodule. Bases: steel-etl 58a0654, workspace 8dea3488 (moved three times, when SC-787, SC-793 and SC-792 landed), v2 pin 86f1b88990. v2 origin/main is b890d08a2a; no file under `docs/javascripts/` or `tests/` differs between the two.

## Scott

- 2026-12-24 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-24.

## Facts (owner read the code and a built index)

- The whole fault is in `v2/docs/javascripts/sc-search-core.js`, which runs in the search worker. No steel-etl change is needed.
- Material's search plugin writes the index with Python's `escape(data, quote=False)`, so the only codes it adds are `&lt;`, `&gt;` and `&amp;`. In the built index: 2,445 `&lt;`, 3 `&gt;` and 3 `&amp;` in texts, 5 `&amp;` in titles (for example "Gods &amp; Religion"). Most are potencies such as `M &lt; WEAK`.
- The worker's `title` and `text` are inserted into the page as HTML, so what it returns must be escaped, apart from its own `<mark>` tags.
- The core treats `&` and `;` as word separators, so each `&lt;` indexes the word "lt". It does not treat `<` and `>` as separators (they are symbols in Unicode, not punctuation).
- `suggestFor` and `titleTier` also read the escaped title, so "amp" counts as a word of "Gods &amp; Religion".
- The query is typed text, not HTML, but `search` and `titleTier` pass it through `stripTags`.

## Owner rulings

- R1: fix as the ticket says, in `sc-search-core.js` only. Decode after stripping tags, in one pass, so that a page that really shows the text `&lt;` stays right.
- R2: `<` and `>` become word separators. Otherwise a decoded `<` would be indexed as a word of its own, and `M<WEAK` as one word. A search for `M < WEAK` then finds the potencies.
- R3: the query is handled as plain text, never stripped of tags or decoded.
- R4: ranking and results for ordinary words must not change. Any difference outside searches that hit "lt", "gt", "amp" or contain `<`, `>` or `&` has to be explained.
- R5: nothing is committed in v2 or the superproject. The deliverables are `sc791-v2.patch` (must apply to 86f1b88990 and b890d08a2a) and the CHANGELOG bullet as text, because a bullet on main would claim a fix the site does not have until the patch is applied.

## Progress

- 2026-12-24: ticket to Awaiting, worktree created, round 1 dispatched (implementer), brief sc791-r1-implementer-brief.md.
- 2026-12-24 (dispatcher): SC-787 landed, new bases steel-etl 6cc440b and workspace 55808dbf. "Rebase both onto current origin/main and re-run gates before reporting land-ready." Owner fast-forwarded the worktree; this effort has no commit in either repo, so nothing was rebased. v2's pin did not move and no v2 file is involved. The built index in the scratchpad predates SC-787, which is fine here: the change does not depend on the index content. The reviewer runs the v2 gates on the new base.
- 2026-12-24 (dispatcher): SC-793 landed, new bases steel-etl 4a529a4 and workspace 83f1bfd8. "Rebase both onto current origin/main and re-run gates before reporting land-ready." Fast-forwarded again; still no commit of this effort in either repo, v2 pin unchanged.
- 2026-12-24 (dispatcher): SC-792 landed, new bases steel-etl 58a0654 and workspace 8dea3488. Same instruction; SC-791 is next to land. Fast-forwarded; no commit of this effort in either repo, v2 pin unchanged.
- 2026-12-24 23:10: the implementer hung on one Bash call from 22:20 (adapter footgun 13); stopped and resumed. The code was already done. Owner read the diff: it follows R1 to R5.
- Compare on 32,846 queries (every title and every word of 3+ letters): no broken code left, no snippet difference except on the 701 docs that hold a code, bench identical and passing. `lt` 300 groups to 30, `M<2` 0 to 300.
- R6 (against R4): 2,136 ordinary queries change the order of near-tied results, because the false words "lt", "gt" and "amp" no longer count towards the length of a text. 10 of them get a new first result, all with nearly equal scores and nearly all run-together words that nobody types. ACCEPTED: this is what indexing the plain text means.
- 2026-12-24: round 1 done. No commits; sc791-v2.patch applies to 86f1b88990 and b890d08a2a. 128 of 128 tests, bench unchanged and passing, e2e 3 of 3. Owner looked at the `lt` screenshots before and after: no code left. Independent review dispatched, brief sc791-r1-reviewer-brief.md.

## Rulings on the round 1 follow-ups

- R7 (1 and 3, stat block text joined in the index, icon letters read as text): FILED as SC-797 (Backlog, Low, related). This is what the remaining 30 `lt` pages are.
- R8 (2, bench.cjs searches titles with their code): fold in only if the review leads to a fix round; otherwise DROP. It touches one title, and the held SC-345 and SC-346 patches edit the same file.
- R9 (4, an earlier query word also highlights the start of a longer word): DROP. Highlight only, older, and hardly noticeable.

## Rulings on the round 1 review (2026-12-24)

Verdict: the code is ready; the CHANGELOG bullet is not. The reviewer returned its report inline, so there is no report file. It ran 91,622 fuzzed results with no foreign markup and no wrong text, 882 queries of its own with no change of first result, and all gates (128 of 128 tests, bench 98.4% and unchanged, e2e 3 of 3).

- R10 (F1): the bullet claimed too much. Potencies with a number are not usefully searchable: `M<2` lists 300 pages and none of the first 10 holds `M < 2`. And the `lt` pages that remain match an icon letter no reader sees. Bullet REWRITTEN by the owner.
- CORRECTION to the round 1 progress note above: "`M<2` 0 to 300" does not mean the search works.
- R11 (F2): no test covers R3. ADD in round 2, with the bench change of R8.
- R12 (F3, searches with a number potency do not put matching pages first): older fault. FILED, see below.
- R13 (F4, symbols such as `+` are not word separators): DROP. Older, and it affects only a symbol typed against a word, such as `+weak`.
- Round 2 dispatched to the implementer, brief sc791-r2-fix-brief.md.
- R12 filed as SC-798 (Backlog, Low, related). Owner looked at the `M < WEAK` screenshot after the fix: plain `<`, WEAK highlighted.

## Round 2

- 2026-12-24: done. Two tests for R3, and the bench now decodes titles (its numbers do not change). Owner applied the patch to b890d08a2a: the search script is byte-identical to the reviewed one, 130 of 130 tests pass, and the rest of the delta is those tests and two bench lines, so no re-review. The implementer checked that it applies with the held SC-345, SC-346 and SC-782 patches in any order.
- LAND-READY as a HELD v2 PATCH: sc791-v2.patch, for 86f1b88990 or b890d08a2a. No commit in steel-etl (58a0654) or the workspace (8dea3488), so there is nothing to push. When Scott applies it, sc791-changelog-bullet.md goes into CHANGELOG.md in the same step (R5).
- Ticket comment posted (sc791-comment-1.md). In Progress + Needs Review, because only Scott can push v2.
