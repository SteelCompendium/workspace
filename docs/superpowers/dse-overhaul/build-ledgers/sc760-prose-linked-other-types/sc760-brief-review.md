# SC-760 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc760-prose-linked-other-types (branch `sc760-prose-linked-other-types`).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc760-prose-linked-other-types.
BOOK = W/steel-etl/input/heroes/Draw Steel Heroes.md

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing.
Never call the tracker (Linear).

## Order matters: do step 1 before you read the ledger, the TSV or the diff
1. Independent sweep of the CURRENT book. Policy: W/steel-etl/docs/linking-guide.md, "Linking Rules". Out of scope: links to
   `feature.*` codes (done in SC-756) and missing links (words that should have a link).
   a. With your own script, list every link to a complication, title, career, kit, perk, culture, negotiation trait or god, and
      every lower-case class link, with the words around it (about 900). Read them; write down each link whose words are
      ordinary English, or whose target is the wrong page for the place it stands in.
   b. Skills, conditions, movement and rules are about 14,000 links. Do not read them all. Group them by the words around the
      link (one word before, one after), and read the rare groups (say, 3 or fewer uses). Read without a filter: links in
      ability flavor lines (`> *…*`), in the fiction of the ancestries chapter and in the gods chapter; table cells; and links
      that cover part of a capitalised name ("Beast Bane"). Bound this step: stop when a further 300 rows give nothing new.
2. Then read LEDGER/decisions.md (R1 to R7 are the spec), LEDGER/sc760-changes.tsv, and `git -C W/steel-etl diff
   01c7be5..HEAD` (use `git -C W/steel-etl merge-base HEAD origin/main` if a rebase moved the base). Compare with your list:
   which removed links would you have kept, which remaining ones would you remove or re-point? Name each with its line. A
   doubtful one is Nit at most: R5 says a link stays in doubt.

## Probe
3. R6 with your own script: old and new book with links stripped are byte-identical; the changed links are exactly the TSV rows.
4. Every link in the book resolves to a registered code. Registry identical before and after (your own gen run).
5. Output: gen --all plus site for old and new; every difference is explained by a changed link. Parsed fields (kit, career,
   culture, title, complication, treasure and ability data) keep their values once links are stripped. Look at: the Elementalist
   Disciple of the Green and its 5th and 7th-level follow-ups, the stormwight Aspect of the Wild ability, a pitfall entry
   (Discovery), the Pirate complication, the Censor 2nd-level order table, the XP table. The 13 re-pointed links open the right page.
6. Docs: the linking-guide part, the CHANGELOG bullet and the scc-log entry are true and plainly worded.
7. Gates: go build, go vet, go test ./... (all ok), gen --all 0 WARN. No Co-Authored-By or AI attribution in commit messages.
   No v2 commit, no submodule pointer bump, trees clean.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>`; record exit codes inside the script file. Piping a gate through
  tail hides failures.
- Never run `steel-etl site` with pipeline.yaml. Only `--config ../v2/site.yaml`. Run gen/site in mirrored copies in your
  scratch folder (LEDGER/sc760-impl-r1-report.md says how) so W stays clean.
- `git -C <abs path>` for every git command.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc760-review-r1/, unique file names. No `rm` with a
  variable or glob, no pkill by pattern, never delete `.superpowers/`. Gates as blocking foreground calls, no background jobs.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc760-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
