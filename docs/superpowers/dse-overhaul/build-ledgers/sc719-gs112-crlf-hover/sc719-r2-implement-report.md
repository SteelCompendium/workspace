# SC-719 round 2 implementation report

## Executive summary

- Status DONE. Head sha `b53ea027` on `sc719-gs112-crlf-hover` (4 commits on `060eff11`; nothing pushed, no tag, no tracker call).
- Gates: tsc RC 0; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; jest 15587 passed / 2 skipped (baseline 15560 / 2, delta +27).
- Lifecycle on 1.16.1, seven parts: 21 + 16 + 9 + 4 + 7 + 4 + 3 = **64/64 ok, 0 failed**, all RC 0 (183 / 324 / 402 / 294 / 392 / 292 / 202 s; loadavg at start 0.12 to 0.57). G-S59 passed first time.
- Lifecycle part 7 with `DSE_LIFECYCLE_ASAR=1.15.1`: **3/3 ok**, log shows `obsidian 1.15.1`.
- Red then green: jest (3 reds, all on the 1.16.1 model, pre-T1) and G-S112 (h) on 1.16.1 (pre-T1 bundle red, post green).
- origin/develop had moved 6f067850 to 060eff11 (docs and .gitignore only); I rebased onto it before editing.
- Note: the brief's part 6 is `G-S92` alone, but the union only reaches 64 with `G-S92,G-S96,G-S97,G-S99` (the skill's part 6). I ran the 4-id part.

## Commits (inside `/home/scott/code/steelCompendium/worktrees/sc719-gs112-crlf-hover/draw-steel-elements`)

| sha | subject |
|---|---|
| `cf83c2c5` | fix(hover): read a CRLF heading hover's part as it is first, drop the leading LF only if it does not line up (#287) |
| `84fd8428` | test(lifecycle): G-S112 asserts the hover slice of the running Obsidian and gains a mixed-ending phase; DSE_LIFECYCLE_ASAR pins the version (#287) |
| `118b835b` | docs: changelog for the mixed-line-ending heading hover fix (#287) |
| `b53ea027` | test(lifecycle): G-S112 (h) compares every byte outside the written block, the block itself stays CRLF (#287) |

`b53ea027` is a correction of `84fd8428`: my first (h) check demanded byte equality for the whole note, but the card re-serialises the written block's fields in its own order (`max_value, current_value, min_value, name`), so the green run failed on that. (h) now compares every byte outside the first counter's fence and requires the block to contain `current_value: 6` with CRLF only. Both superseded logs are kept (names below).

## T1. Product fix (`src/framework/host/ReadingModeBlockHost.ts`, `cardLinkLine`)

The partStart choice and every-line compare moved into a local `readPart(text, rel)`. `read = readPart(sectionText, relLine) ?? (crlfHover ? readPart(sectionText.slice(1), relLine - 1) : null)`. The `crlfHover` condition is unchanged; the twin / `named` guards, heading-name check, block-id path and embed path are untouched (the `named.includes(start)` guard lives inside `readPart`, so it applies to both readings). `rel` comes from whichever reading aligned. No version check in `src/`. The SC-619 comment states both slices and why as-is goes first.

**Why the two readings cannot both align for a part with a fence.** Let the as-is part lines be `p0..pn` (p0 empty, the leading LF) and the dropped lines `p1..pn`. Each reading picks its start from `{start, start+1}`.
- Same start `s` for both: the compares force `L[s+i] = p_i` and `L[s+i] = p_{i+1}`, so every compared line equals its neighbour (all lines identical). A closed fence's opening line carries the language and its closing line is bare, so a part holding a fence cannot be that.
- Starts one apart, as-is at `start`, dropped at `start+1`: as-is needs `lines[start] = p0 = ''`, dropped needs `named.includes(start)` (an ATX heading line, never empty). Contradiction.
- Starts one apart, as-is at `start+1`, dropped at `start`: the constraints give `p_{k+1} = p_{k-1}` (period 2), so the odd lines all equal one line and the even lines are all blank. The fence's closing line would have to sit on an even index (blank) or equal its opening line. A closed fence is impossible. The only shape left is an unterminated trailing fence made of alternating blank and opening-fence lines, and its body then fails the final `normalizeBody(found.body) === normalizeBody(known ?? own)` check anyway.

## T2. Jest (`test/dom/framework/reading-mode-host-crlf-hover.test.ts`)

- `hoverPart` is now driven by `SLICES = { '1.15.1': at + 1, '1.16.1': at + (startsWith('\r\n', at) ? 2 : 1) }`; the whole `describe` is `describe.each` over both, so all 23 cases run on both models. Header comment rewritten.
- New or changed cases (each on both slices): the model test now asserts the two measured texts (84 / 83 characters, lineStart 2 / 1); the no-gap case asserts the per-slice head; mixA (twin), mixA with a single counter, and mixC (LF note whose only CRLF is the heading line), each asserting SAVED, exact bytes, no Notice. The old mixed case at line 364 became mixA (same intent, the shared helper `plusInMixed`).
- File went from 23 to 50 tests (+27: 23 x 2 = 46, +2 mixA-single/mixC per slice, mixA replaced in place; the two residual tests are rewritten, not added). Refusal-parity cases run on both slices and pass on both.
- **The residual ("CRLF converted to LF while the hover is open"), measured after T1:** on BOTH models + is now SAVED into the hovered counter (the converted note stays LF, one counter changed, no Notice). Reason: the part Obsidian redraws is an LF note's part (`"\n```ds-counter\n..."`, lineStart 1 on both slices); read as-is it lines up, so the drop is never reached. Before T1 it was refused on both. I rewrote the two residual tests to assert the saved result and a second + after reopening; I did not change any product behaviour to chase this, it falls out of the as-is-first order. The comment in the source says so.
- Red then green: `jest-crlf-RED-pre-T1.log` (product file at `cf83c2c5~1`, new tests): `Tests: 3 failed, 47 passed, 50 total`, RC 1; the 3 are exactly mixA, mixA-single and mixC on the 1.16.1 model. `jest-crlf-GREEN-post-T1.log`: `50 passed, 50 total`, RC 0.

## T3 / T4. Lifecycle harness (`visual-harness/obsidian-lifecycle.mjs`)

- `t.obsidianVersion` is set from the existing `sendSync("version")` read; `semverCmp` is a real x.y.z compare (throws on text that is not a version).
- G-S112 head check is exact per version, per phase (`HEADS`): below 1.16.0 the head must start with `\n` ((h): `\n\n``); from 1.16.0 it must equal `\r\n`` for (a) to (f), ` ``` ` for (g), `\n`` ` for (h), and for (a) to (g) must not start with `\n`. Anything else fails naming the version and the head.
- (a) to (g) outcome asserts untouched. (h): fixture is the twin note with `## Tracker\r\n\n`; fixture check requires it to be mixed (not all-CRLF); expects values [6,5], names Twin/Twin, no Notice, text outside fences unchanged, every byte outside the written block unchanged (twin, each line's own ending), written block CRLF only. 64 scenarios; G-S112 now has 8 cells.
- Header comment (217 to 223 region), fixture comment and scenario comment updated.
- Asar choice: installed `obsidian-<x.y.z>.asar` files sorted by semver; `DSE_LIFECYCLE_ASAR=<x.y.z>` pins; absent gives `environment: DSE_LIFECYCLE_ASAR=1.2.3: no ~/.config/obsidian/obsidian-1.2.3.asar; installed: 1.15.1, 1.16.1`, RC 2, before Obsidian launches (`lc-pin-absent.log`). A non-x.y.z value is also an env failure. A new line prints `OBSIDIAN-LIFECYCLE asar: obsidian-1.16.1.asar (newest of 1.15.1, 1.16.1)` (or `pinned by DSE_LIFECYCLE_ASAR`); the existing `start: obsidian <version>` line stays. No automatic second run.

## T5. Docs (plugin repo)

- `CHANGELOG.md`: `## Unreleased` above `## 7.0.3`, one `[FIX]` bullet, Before / Now shape, mentions #287.
- `visual-harness/README.md`: new section "`npm run obsidian-lifecycle` — which Obsidian it launches (SC-719)" (it had no lifecycle section; this is where the env var is documented). `.repo-docs/development.md`: two lines under the lifecycle bullet pointing to it.
- grep of `.repo-docs/` for `stray`, `SC-619`, `CRLF`: no text states the old slice as fact (only unrelated CRLF mentions in conventions.md and integration.md), nothing else changed. Workspace docs not touched, per the brief.

## Gates, measured

| Gate | Result | RC | Log |
|---|---|---|---|
| jest baseline (clean `060eff11`, before any edit) | 15560 passed / 2 skipped, 337 suites passed + 1 skipped | 0 | `jest-baseline.log` |
| `npm run tsc` | clean (`tsc --noEmit` + `-p e2e`) | 0 | `gate-tsc.log` |
| `npm run lint` | 0 errors, 1 warning | 0 | `gate-lint.log` |
| `npm run lint:review` | 0 errors, 42 warnings | 0 | `gate-lint-review.log` |
| `npx jest` (final) | 15587 passed / 2 skipped (baseline + 27) | 0 | `jest-full-final.log` |
| tsc and both lints re-run after the last commit | same numbers | 0 | same files (overwritten) |

Lifecycle, default Obsidian 1.16.1 (`main.js` built once, sha256 `a1ded33f…b3af`, from the source of `cf83c2c5`):

| Part | Ids | Result | RC | Wall | loadavg at start | Log |
|---|---|---|---|---|---|---|
| 1 | G-S7a … G-S9a | 21/21 ok | 0 | 183 s | 0.42 | `lc-part1.log` |
| 2 | G-S9b … G-S40 | 16/16 ok | 0 | 324 s | 0.57 | `lc-part2.log` |
| 3 | G-S45 … G-S64 | 9/9 ok | 0 | 402 s | 0.39 | `lc-part3.log` |
| 4 | G-S57,G-S62,G-S61,G-S56 | 4/4 ok | 0 | 294 s | 0.12 | `lc-part4.log` |
| 5 | G-S59 … G-S91 | 7/7 ok | 0 | 392 s | 0.14 | `lc-part5.log` |
| 6 | G-S92,G-S96,G-S97,G-S99 | 4/4 ok | 0 | 292 s | 0.14 | `lc-part6.log` |
| 7 | G-S108,G-S112,G-S115 | 3/3 ok | 0 | 202 s | 0.16 | `lc-part7.log` |
| 7 on 1.15.1 | same, `DSE_LIFECYCLE_ASAR=1.15.1` | 3/3 ok, `start: obsidian 1.15.1` | 0 | 203 s | 0.07 | `lc-part7-115.log` |

Union: the seven `--only` lists contain 64 ids, 64 unique (`sort | uniq -d` empty), equal to the SCENARIOS order (`scenario-order.txt`). Each part is run under `flock /tmp/dse-full-gate.lock`; every log's first line holds its `loadavg start`. Host was quiet at every part start (1-minute loadavg 0.12 to 0.57; the one 9.24 reading was a superseded single G-S112 run right after a jest run); G-S59 did not fail, so no rerun was needed.

Red / green for G-S112 (h) on 1.16.1:
- Red, pre-T1 bundle (`bundle-preT1/`, sha256 `82629f40…9384` = the clean build, via `DSE_LIFECYCLE_BUNDLE`): `done: 0/1 ok, 1 failed`, RC 1, 74 s. The only failing cell is (h): `values [5,5], want [6,5]; unexpected Notice "...was not saved — the block changed on disk first."`; (a) to (g) are listed under `passed:` (so the new 1.16.1-exact head check passes there). Log `lc-GS112-RED-116-preT1.log`, screenshot `lc-GS112-RED-116-preT1-FAIL.png`.
- Green, post-T1: `G-S112 ok`, 8 cells, `done: 1/1 ok, 0 failed`, RC 0, 74 s (`lc-GS112-GREEN-116.log`); and green inside part 7 on 1.16.1 and on 1.15.1.

Integrity (item 7), from the green logs: in (h) the harness asserts the note equals the fixture with the first counter's fence replaced, byte for byte: the twin `## Other` block, `## After`, `END`, the heading line's CRLF, the LF-only blank line `\r\n\n` and every other line ending are identical, and the written block holds `current_value: 6` with only CRLF endings; the Notice count is 0. The log line reads `(h) ... saved into the hovered counter, no Notice, every other byte unchanged`. The same asserts hold on 1.15.1 (part 7 run).

## Drive-by fixes

None. (The G-S112 comment in the lifecycle header gained the 1.16 slice because the task required it.)

## Follow-ups

1. The seven parts' list in the brief gives part 6 as `G-S92` (1); the skill row has `G-S92,G-S96,G-S97,G-S99` (4). The brief's own arithmetic (21+16+9+4+7+1+3) is 61. Worth correcting wherever that brief text came from.
2. The CHANGELOG `Unreleased` bullet and the harness README are new; the workspace dse-verify skill still says "63/64 (G-S112 = SC-719)", the SC-619 slice text at SKILL.md 509 and 512, and "G-S112 part 7 about 65 s" (workspace docs, out of scope this round).
3. A failed lifecycle run keeps `/tmp/dse-obsidian-lifecycle-*` with a FAIL shot by design. I removed my two kept dirs by literal path after copying the shot (`lc-GS112-RED-116-preT1-FAIL.png`). `/tmp` holds other such dirs from other efforts; I did not touch them.
4. The pre-existing harness quirk where the lifecycle run depends on `devbox run -c` for `node` stays as documented; unchanged.
5. Not done by design: full e2e (runs once on the final sha), shots, freeze, parity.

## Artifacts (all under `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r2-implement/`)

- Jest: `jest-baseline.log`, `jest-crlf-RED-pre-T1.log`, `jest-crlf-GREEN-post-T1.log`, `jest-full-final.log`.
- Static: `gate-tsc.log`, `gate-lint.log`, `gate-lint-review.log`.
- Builds: `build-preT1.log` + `bundle-preT1/`, `build-post.log`.
- Lifecycle: `lc-GS112-RED-116-preT1.log`, `lc-GS112-RED-116-preT1-FAIL.png`, `lc-GS112-GREEN-116.log`, `lc-part1.log` to `lc-part7.log`, `lc-part7-115.log`, `lc-pin-absent.log`; superseded (strict whole-note byte check, kept for honesty): `lc-GS112-RED-116-preT1-strict-bytes-check-superseded.log`, `lc-GS112-GREEN-116-strict-bytes-check-superseded.log`.
- Scripts: `*.sh` in the same folder (one per gate), `scenario-order.txt`.
- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc719-gs112-crlf-hover/sc719-r2-implement-report.md`.
