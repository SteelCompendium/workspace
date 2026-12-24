# SC-752 implementer brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc752-scmd-feature-effect-text/decisions.md (ticket text verbatim,
  measured facts, rulings). The rulings there are binding.
- Work ONLY in /home/scott/code/steelCompendium/worktrees/sc752-scmd-feature-effect-text/data-sdk-npm, branch sc752-scmd-feature-effect-text.
  Never write in /home/scott/code/steelCompendium/workspace except your report. Use `git -C <absolute path>` for every git command.
- `git fetch origin`; tracked branch is `v3`, expected 0efdae5. If origin/v3 has moved, rebase onto it and report the new sha.
- Baseline at 0efdae5: 16/16 jest suites, 507 tests.
- You never touch the tracker (Linear/GitHub), never push, never npm publish, never deploy.

## 2. Task (tests first; watch each fail)
File: src/io/markdown/MarkdownFeatureReader.ts. Check that MarkdownStatblockReader.ts and MarkdownFeatureblockReader.ts hand the
feature reader its lines unchanged (blank lines, bullets); change them only if they do not. Rulings, verbatim:

a. "a `- **…` line is a tier only when its bold label names a tier (≤11, 12-16, 17+, 19-20, as recognized today). Any other is effect
   text, wherever text can appear; after a roll, tiers or nested features it starts a new effect, like other text (SC-749)."
b. "blank lines inside effect text are kept as they are. Blank lines around a component are not part of its text. A single newline
   stays a single newline (today an unnamed effect gets an extra one after its first line)."
   A whitespace-only line counts as blank. This holds in nested features too, where a blank line is a bare `>`. Dropping the
   blank-line filter means title, flavor, table and effects must each cope with blank lines between them, zero or several.
   Text of a removed `<!-- … -->` line must not leave a double blank line behind.
c. "`1–5 X` and `Spend 1–5 X`, en dash or hyphen, are costs."
d. "[Trigger's] text ends at a blank line, so unnamed text after it is an effect. A second `**Trigger:**` in one feature is an effect
   named Trigger, so it no longer overwrites the first."
e. Class comment on MarkdownFeatureReader: update the list of what the format cannot represent with the limits in the ledger. Short.
f. CHANGELOG.md under `## Unreleased`: a bullet each for a to d, in the style of the ones there.

Keep the behavior SC-749 pinned: the existing tests must pass unedited. If an existing test or fixture has to change, do not
change it: report which and why (STATUS: NEEDS_CONTEXT if it blocks you). Single-newline input without blank lines between
components must still split into the same components as today.
No regex lookbehind: the SDK is bundled into the Obsidian plugin and older iOS WebKit cannot parse it.
Out of scope, do not touch: the writers, models, DTOs, schemas, package version, statblock `cost`/`flavor` (SC-750), and the
format limits the ledger lists as not changed.

Corpus check (script in your own scratch subfolder, not committed), base build against yours, source read-only at
/home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json, for every `type: feature` (1593), `type: statblock` (527) and
`type: featureblock` (121) record, with its own writer and reader:
1. Bytes: md1 = write(model), md2 = write(read(md1)). Count md1 !== md2, base and yours. List EVERY record that still differs with
   its cause. Allowed causes are the exceptions under "Main check" in the ledger; anything else is a bug or needs a line in the report.
2. Fields: per field, records that differ from the source, base and yours. Any record whose field was right before and wrong
   after: expected 0.
3. Writer output identical between the two builds: expected 0 differences.
/tmp/claude-1000/s/281410877227/scratchpad/sc749-impl/sc749-corpus.js did 2 and 3 for SC-749; copy and adapt it, do not edit it.

One commit, e.g. `fix(sc-md): effect text keeps its bullets and paragraph breaks (SC-752)`.
NO Co-Authored-By trailer and no "Generated with" line, even if your harness suggests one: Scott's CLAUDE.md forbids it.

## 3. Gates
Node is not on the system PATH. Run: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc752-scmd-feature-effect-text -- bash <script file>`,
where the script does the cd and records exit codes itself (devbox's wrapper eats `$?`). node_modules is missing and
package-lock.json is gitignored: copy the lockfile from /home/scott/code/steelCompendium/workspace/data-sdk-npm/, then `npm ci`.
Then `npm run build` and `npx jest`. Expected: build clean, 16/16 suites, 507 + your new tests, 0 failed.
`git -C <repo> status --short` must be clean after the commit.

## 4. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc752-scmd-feature-effect-text/sc752-impl-report.md, opening with a <=10-line
executive summary. If that write is blocked, return the report inline.

## 5. Return contract
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus absolute
paths of every artifact. List `Drive-by fixes:` and `Follow-ups:` separately.

## Footguns
- Scratch: create a private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc752-impl/ with uniquely named files. The parent dir is
  shared; never key a wait-loop on a scratch filename or its contents.
- Run gates as blocking foreground calls with output redirected to a file; no background jobs or monitors.
- No `cd X && ...` compounds outside script files, no `rm` with variables or globs, no pkill by pattern. Use the Write tool for files.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  Any message you do send must start with `SC-752:`.
