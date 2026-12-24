# SC-751 implementer report, round 1

## Summary
- DONE. steel-etl `e9b8770` (on `fe61e56`), superproject `3dee12ae` (on `7bb67d31`, CHANGELOG only). Nothing pushed or deployed.
- Both abilities publish `roll: 2d10 + highest characteristic`; both cards head "Power Roll" + that text, same as Diabolic Probe.
- BEFORE/AFTER (both on 8402de0): 16 data files + 3 v2 pages, only the two retainers. SCC codes unchanged (3097). API equal apart from `generated`.
- Post-rebase gates: build 0, vet 0, gofmt 0 lines, `go test ./...` 8/8 packages ok (baseline 8/8), `gen --all` 0 WARN.
- No v2, book-source, hero/featureblock parser or link-code change.

S = /tmp/claude-1000/s/281410877227/scratchpad/sc751-impl-r1
W = /home/scott/code/steelCompendium/worktrees/sc751-roll-line-effect-text

## Change (steel-etl)
- `internal/content/statblock_parse.go`: `diceHeaderRe` = `^\*\*(\d+d\d+\s*\+[^*\n]+):\*\*$` and exported `DiceHeaderRoll`
  (link-free); `parseStatblockEffects` takes it as the pending roll.
- `internal/site/statblock_page.go`: the statblock feature parser calls `content.DiceHeaderRoll`. `prHeadRe` untouched.
- Tests: `internal/content/statblock_dice_header_test.go` (header plain and linked, negatives, real-books guard),
  `internal/site/statblock_dice_header_test.go` (header plain and linked, card head). "Power Roll + N" and dice-in-title
  are covered by the existing tests, which pass unchanged.
- `docs/statblocks.md`: one sentence. `linking-guide.md` not edited.
- W/CHANGELOG.md: one bullet at the top of `## Unreleased`.

## Red without the fix
`S/red.log` (helper defined, neither parser wired): both data-parser subtests `roll = <nil>`; real-books test reports
"dice header published as effect text" and `roll = <nil>` for Laser Lancet and Flashing Fangs; both site subtests show the
header as effect text. `S/red-compile.log` is the run before the helper existed.

## BEFORE vs AFTER (base 8402de0; after = cbcc844, the pre-rebase sha of the same patch)
- Data, 16 files (`S/diff-rq-data.txt`): {time-raider-mind-healer, vampire-rebel} x {json, yaml, md-dse, md-dse-linked} x
  {books/monsters, unified}. `md` and `md-linked` unchanged. Unified and book copies are byte-identical.
- v2 pages, 3 files (`S/diff-rq-v2.txt`): Browse/monster/retainer/time-raider-mind-healer.md, .../vampire-rebel.md,
  Read/bestiary/retainers.md. All three are identical outside the two ability cards (checked by `S/feat.py`).
- API, 2 files (`S/diff-rq-api.txt`): index.json, scc.json; equal once timestamps are ignored.
- classification.json identical.
- Schema: both statblocks and each of their features, 0 errors, before and after (`S/schema-validation.log`). `src/schema/` is
  unchanged between the old and new data-sdk-npm pins.

### Hunks
JSON (Laser Lancet, and the same line for Flashing Fangs):
```
-          "effect": "**2d10 + highest characteristic:**",
+          "roll": "2d10 + highest characteristic",
           "tier1": "5 fire damage",          (Flashing Fangs: "5 damage")
```
YAML, md-dse, md-dse-linked (both abilities):
```
-        - effect: '**2d10 + highest characteristic:**'
+        - roll: 2d10 + highest characteristic
           tier1: 5 fire damage               (Flashing Fangs: 5 damage)
```
Site HTML (both abilities, Browse and Read; split at tags, full file `S/site-hunks.diff`):
```
-<p class="sb__feat-trailing">
-<b>2d10 + highest characteristic:</b>
-</p>
 <div class="sc-ability__pr">
+<div class="sc-ability__pr-head">
+<span class="sc-ability__dia">
+</span>
+<span class="pre">Power Roll</span>
+<span class="chars">2d10 + highest characteristic</span>
+</div>
 <div class="sc-ability__pr-rows">
```

## Screenshots (1440 px wide, scale 1.5; I looked at all five)
- S/shot-time-raider-mind-healer-before.png, S/shot-time-raider-mind-healer-after.png
- S/shot-vampire-rebel-before.png, S/shot-vampire-rebel-after.png
- S/shot-devil-detective-after.png (Diabolic Probe)
Before: the header is a loose bold line above an unheaded tier panel. After: head matches Diabolic Probe.
The crop hides the site header, tabs and sticky mini-header. Licensed fonts were not fetched. mkdocs built from copies of v2
(`S/build-before`, `S/build-after`); servers on 8751/8752 were stopped by PID.

## Rebase (owner's mid-task instruction)
- steel-etl rebased onto `fe61e56`, no conflicts. Superproject rebased onto `7bb67d31`; CHANGELOG conflict resolved keeping
  both bullets (mine first).
- `data-sdk-npm` checkout (untouched by this ticket) fast-forwarded `0efdae5` -> `8b14cf1` to match the new pin (SC-752).
- Post-rebase `gen --all`: the 8 retainer statblock files in the unified tree are byte-identical to AFTER; 0 WARN, so the SC-705 link lint
  reports nothing (`S/postrebase-gen.log`). The site step and screenshots were not repeated after the rebase.

## State at end
steel-etl, v2, steelCompendium.github.io, data-sdk-npm clean. Superproject shows only ` M steel-etl` (pointer, left
uncommitted as briefed). `W/data/` emptied again (gen output moved to S). devbox created ignored `W/.venv` and `W/.devbox`.

## Logs and outputs
- Gates: S/base-test.log, S/fix-test.log, S/postrebase-test.log, S/postrebase-gates.log
- Gen/site: S/before-gen.log, S/before-site.log, S/after-gen.log, S/after-site.log, S/postrebase-gen.log
- mkdocs: S/mkdocs-before.log, S/mkdocs-after.log, S/shoot.log
- Outputs: S/before/, S/after/, S/postrebase-data-unified/

## Drive-by fixes
None.

## Follow-ups
- A header line with no tier list after it is dropped silently. `**Power Roll + N:**` already behaved this way and the dice
  header now does too. No such case in the books.
- The committed v2 `docs/` differ from a fresh BEFORE generation (102 files in `git status`), so main has output that is not
  deployed or v2 is otherwise behind. Not investigated.
