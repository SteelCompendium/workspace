# SC-749 implementer brief

## 1. Context
- Read first: /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc749-scmd-ability-fields/decisions.md (ticket text
  verbatim, measured facts, rulings). The rulings there are binding.
- Work ONLY in /home/scott/code/steelCompendium/worktrees/sc749-scmd-ability-fields/data-sdk-npm, branch sc749-scmd-ability-fields.
  Never write in /home/scott/code/steelCompendium/workspace except your report. Use `git -C <absolute path>` for every git command.
- `git fetch origin`; tracked branch is `v3`, expected 4eb6517. If origin/v3 has moved, rebase onto it and report the new sha.
- Baseline at 4eb6517: 16/16 jest suites, 466 tests.
- You never touch the tracker (Linear/GitHub), never push, never npm publish, never deploy.

## 2. Task (tests first; watch each fail)
Files: src/io/markdown/MarkdownFeatureReader.ts, MarkdownStatblockReader.ts, MarkdownFeatureblockReader.ts.

a. Title (`parseTitleLine`). Ruling, verbatim: "a trailing `(…)` is an ability type when it is one of Signature, Signature Ability,
   Heroic, Heroic Ability, Triggered, Free-strike (case-insensitive); anything else is a cost." and "When the last group is an
   ability type and another group precedes it, that one is the cost (writer order is cost, type)."
   So `Name (9 Wrath) (Triggered)` gives name "Name", cost "9 Wrath", ability_type "Triggered".
b. Ability table. Keep empty cells: strip only the outer pipes, then split. An empty cell leaves its field unset (no `[]`, no "").
   Must work for each of keywords, usage, distance, target empty, alone and in combination; a data row with both cells empty throws today.
c. Effects. Text following a roll, tiers or nested features starts a new effect, instead of being stored on the roll's effect.
d. CRLF. All three readers normalize `\r\n` to `\n` on input, before frontmatter handling. CRLF input must read deep-equal to
   the LF input, with and without frontmatter.
e. Class comment on MarkdownFeatureReader: short. The title rule, and what the format cannot represent: text followed by a
   roll reads as two effects, consecutive unnamed effects read as one, and an icon the writer supplied by default is read back as set.
f. Fixtures under src/__tests__/data: move "Villain Action N" from `ability_type` to `cost` (dto-json, dto-yaml, and any .ts
   expectation). Change nothing else in them. If any OTHER fixture has to change for tests to pass, do not change it: report it.
g. CHANGELOG.md under `## Unreleased`: bullets for a, b, c, d in the style of the ones there. Say plainly that villain actions
   now read as `cost`, as in the published data, since a consumer could rely on the old field.

No regex lookbehind: the SDK is bundled into the Obsidian plugin and older iOS WebKit cannot parse it.
Out of scope, do not touch: the writers (their output must stay byte-identical), models, DTOs, schemas, package version, `cost`
and `flavor` of a statblock itself (SC-750), escaping of `|` in feature tables.

Corpus check (script in your own scratch subfolder, not committed), base build against your build, source read-only at
/home/scott/code/steelCompendium/workspace/data/data-unified/en/unified/json:
- 527 `type: statblock` records: model -> MarkdownStatblockWriter -> MarkdownStatblockReader -> toDTO.
- every `type: feature` record: the same through MarkdownFeatureWriter/Reader.
Report, per field (cost, ability_type, keywords, usage, distance, target, name, effects), how many records differ from the
source before and after. Expected for statblocks: cost/ability_type 61 -> 0 and keywords/usage 97 -> 0. The effects that still
differ must all fall under the "Changed structure" items or the Laser Lancet / Flashing Fangs data bug; list any that do not.
Also report any record where a field that was right before is wrong after. Expected: 0.

One commit, e.g. `fix(sc-md): abilities keep cost, usage and effect text in the right field; readers accept CRLF (SC-749)`.
NO Co-Authored-By trailer and no "Generated with" line, even if your harness suggests one: Scott's CLAUDE.md forbids it.

## 3. Gates
Node is not on the system PATH. Run: `devbox run -c /home/scott/code/steelCompendium/worktrees/sc749-scmd-ability-fields -- bash <script file>`,
where the script does the cd and records exit codes itself (devbox's wrapper eats `$?`). `npm ci` first (node_modules is missing).
Then `npm run build` and `npx jest`. Expected: build clean, 16/16 suites, 466 + your new tests, 0 failed.
`git -C <repo> status --short` must be clean after the commit.

## 4. Report
/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc749-scmd-ability-fields/sc749-impl-report.md, opening with a
<=10-line executive summary. If that write is blocked, return the report inline.

## 5. Return contract
Your final text goes to the ticket-owner, not a human: raw facts (verdict, shas, measured numbers), no prose, plus absolute
paths of every artifact. List `Drive-by fixes:` and `Follow-ups:` separately.

## Footguns
- Scratch: create a private subfolder /tmp/claude-1000/s/281410877227/scratchpad/sc749-impl/ with uniquely named files. The parent dir is
  shared; never key a wait-loop on a scratch filename or its contents.
- Run gates as blocking foreground calls with output redirected to a file; no background jobs or monitors.
- No `cd X && ...` compounds outside script files, no `rm` with variables or globs, no pkill by pattern. Use the Write tool for files.
- You cannot SendMessage the ticket-owner. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  Any message you do send must start with `SC-749:`.
