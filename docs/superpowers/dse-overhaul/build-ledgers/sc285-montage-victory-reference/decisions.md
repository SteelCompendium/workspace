# SC-285 decisions ledger: montage-test Victory awards in the reference docs

Worktree: /home/scott/code/steelCompendium/worktrees/sc285-montage-victory-reference
Branch: sc285-montage-victory-reference (superproject only; no submodule changes), cut from origin/main 8e287bad.
Ticket has no comments and no Scott rulings (checked 2026-12-24).

## Scott, 2026-12-24 (relayed by the dispatcher at spawn, not verbatim)
He is at work and can answer few design questions; the owner decides wherever the ticket and conventions allow.

## Book facts (steel-etl/input/heroes/Draw Steel Heroes.md)
- L21355: "The heroes earn 1 Victory when they achieve total success on an easy or moderate montage test, and 2 Victories on a hard montage test."
- L21361: "The heroes earn 1 Victory when they achieve partial success on a hard or moderate montage test."
- L29398: "Each hero earns 1 Victory when they achieve total success on an easy or moderate montage test, and 2 Victories for total success on a hard montage test. They earn 1 Victory if they achieve a partial success on a moderate or hard montage test."
- L29394: "A successful combat encounter in which the party's objectives are achieved earns each hero 1 Victory. Particularly difficult encounters are worth 2 Victories when completed successfully."
- L29402: "Each hero earns 1 Victory if the party ends a Negotiation with an NPC's interest at 3 or higher, with that interest 2 or more higher than it started, and with agreement on a deal."
- Total failure: "Characters earn no Victories from the montage test" (L29131 and the four sibling samples).

## Owner rulings, 2026-12-24
1. Fix the ticket's line (agent-reference:97; the ticket says :98).
2. Fold in: draw-steel-reference.md "Montage Tests" says nothing on Victories. Add the award there.
3. Fold in: the "Reward Cadence" Victories line in both docs (agent-reference:999, reference:370) limits 2 Victories to "hard encounters", which hides the hard-montage case. Same fact, same files.
4. No CHANGELOG bullet: agent-facing reference docs, not a site or API change.
5. Pipeline: one implementer round, one scoped independent review. No build or battery applies (Markdown in the superproject only).

## Round 1 result, 2026-12-24
Implementer commit e7042e15 (4 insertions, 4 deletions, 2 files). Owner read the diff: matches the brief.

6. Follow-up ruling: FOLD IN the Hero Token summaries (agent-reference:87 and "## Hero Tokens", reference:250). They list only the reroll; the book (L801-806) has four uses. Same two files, three lines, so a second commit rather than a ticket.

## Round 2 result, 2026-12-24
Implementer commit 48f4fba4 (5 insertions, 3 deletions, same 2 files). The optional "tokens don't reset" rule is left out on purpose: the summary states the default.
Round 3: independent review dispatched against 48f4fba4.

## Round 3 result, 2026-12-24
Independent review of 8e287bad..48f4fba4: verdict FIX, one Minor, nothing above it. Report was returned inline (no r3 file).
Minor 1: the two-token Stamina use (agent-reference:1022, reference:250) drops the book's "before taking the damage" order (L804).
7. Ruling: fix it now with the reviewer's wording (round 4). Accepted simplifications, no action: negotiation success conditions, Monsters objectives at extreme difficulty, Director may keep tokens.

## Round 4 and re-review, 2026-12-24
Fix commit a3d201f1. Scoped re-review verdict: LAND, no findings. origin/main still 8e287bad.
STATE: LAND-READY at a3d201f1, branch sc285-montage-victory-reference, superproject only.
