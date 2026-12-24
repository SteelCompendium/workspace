# SC-755 scoped re-review, round 2

Same rules, scratch habits and return contract as sc755-brief-review.md; use the scratch folder
/tmp/claude-1000/s/281410877227/scratchpad/sc755-review-r2/. Return the report inline.

Scope: only what round 2 changed. Compare your reviewed round 1 (def08a2) with 921cb97 for scripts/, docs/linking-guide.md and
README.md: `git -C W/steel-etl diff def08a2 921cb97 -- scripts docs/linking-guide.md README.md` (the guide also shows SC-756's
two additions from main). New commits: 1c667d3 and 921cb97. Rulings: "Review r1" in decisions.md. L5, L6 and L7 are closed.

1. Close or keep open each of M1, M2, M3, L1, L2, L3, L4 by re-running your own reproduction.
2. False alarms: does the new data check or link check stop a legitimate run? Try fresh full data for all four books, every
   --terms-from combination, --type, --term, and a source with a new valid link. Are the messages enough to act on?
3. New name forms: false or absurd variants from "X, Y" to "Y X", f to ves, and "es" (names that hold a comma for another
   reason, e.g. a title or a list; names ending in ff or fe). Is anything reported in round 1 now lost?
4. link_apply.py: its H7 heading fix, and that it still links prose, blockquote prose and lines starting with `#` without a space.
5. Guide text after the rebase: SC-756's additions are intact and nothing in the tooling section is now untrue.
6. Gates on 921cb97: unittest, go build, vet, test.

Verdict: LAND or FIX FIRST, with findings by severity and file:line.
