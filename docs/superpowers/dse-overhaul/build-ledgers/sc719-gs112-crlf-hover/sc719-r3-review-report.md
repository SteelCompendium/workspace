# SC-719 round 3: independent adversarial review of the hover-slice fix and G-S112 (head `b53ea027`)

## Executive summary

- **Verdict: APPROVE WITH FIXES.** The two fixes are wording only (2 LOW). There are no CRITICAL, HIGH or MEDIUM findings, plus 6 INFO.
- **The product is correct on both slices.** In real Obsidian, 52 cells x {1.15.1, 1.16.1} x {fixed, pre-fix} bundles: no write landed in the wrong counter, and every save left all bytes outside the written block untouched. A seeded jest fuzz (2,500 cases per slice model, outside edits, stale cache) found 0 wrong writes and 0 false refusals on the fixed product. Against pre-fix, the change is only refused→saved, each save verified, never saved→refused.
- **Section 8 (priority) is an improvement, not a regression.** A CRLF note converted to LF while its hover is open now saves. The write is built from the fresh file text (`Vault.process` content), not from the snapshot. The note stays all-LF, and a line inserted above in the same outside write and a changed twin value are kept. The same holds on both versions. Swapped names and a deleted adjacent twin are still refused. LF→CRLF is unchanged: it saves on 1.16.1 and stays refused on 1.15.1. Only the code comment and CHANGELOG wording need fixing (LOW-1, LOW-2).
- **G-S112 is honest.** Six mutations (fake version either way, heads swapped on each version, `garbage`, `null`) are red on 8/8 cells. Pre-fix bundle on 1.16.1: only (h) red. Branch removed on 1.15.1: (a)-(d),(g),(h) red, (e),(f) green. The asar pin fails loudly when absent or malformed (RC 2), the semver order checks pass 15/15, and the scenario reads the running version, not the asar filename.
- **Jest really runs both slice models.** Mutating the 1.16 model makes 4 tests red. The models match runtime `getSectionInfo().text` / `lineStart` byte for byte: 188 records, 0 mismatches.
- **Gates (mine):**

  | Gate | Result | RC |
  |---|---|---|
  | `npm run tsc` | clean | 0 |
  | `npm run lint` | 0 errors / 1 warning | 0 |
  | `npx jest` | 15587 passed / 2 skipped (same as the implementer) | 0 |
  | lifecycle part 7, 1.16.1 | 3/3 | 0 |
  | lifecycle part 7, `DSE_LIFECYCLE_ASAR=1.15.1` | 3/3 | 0 |

- **Working tree.** The submodule is git-clean at `b53ea027`. `main.js` was rebuilt from the clean tree: sha256 `a1ded33f…` before and after. Every probe file was untracked or in scratch, and deleted afterwards.

Evidence folder: `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r3-review/` (index at the end).

## Method (how I avoided touching the worktree)

- **Plugin bundles** were built from `git archive HEAD` exports in scratch, with `node_modules` symlinked. Build sha256 values (`r3-bundles.log`):

  | Bundle | What it is | main.js sha256 |
  |---|---|---|
  | `fixed` | HEAD | `a1ded33f`, the same as the worktree build |
  | `prefix` | `ReadingModeBlockHost.ts` from `060eff11` | `82629f40`, the clean develop build |
  | `nobranch` | HEAD with `crlfHover = false && …` | |
  | `probe` | HEAD plus passive `window.__r3` records in `cardLinkLine`, `rebaseCardPin` and the `Vault.process` callback | |

  The `probe` records answer "which reading lined up" and "which text was the write spliced into". The instrumentation wraps the code; it does not change any decision.
- **Probe scenarios** (`R3-P`, `R3-V`) run from a scratch shadow copy of the harness. The copy has the reviewed harness verbatim, plus the probe and two mutation env hooks (`R3_FAKE_VERSION`, `R3_SWAP_HEADS`). `demo-vault`, `scripts`, `test` and `.devbox` are symlinks to the worktree, and the bundles come in via `DSE_LIFECYCLE_BUNDLE`. Official gates ran the real harness on the worktree build.
- **Jest probes** ran as temporary untracked files (`zz-sc719-r3-*.test.ts`, plus `ReadingModeBlockHostR3prefix.ts` for the pre-fix product). Each was deleted by literal path in the same script. `git status --porcelain` was empty before and after every run.
- **Byte judgment is independent** (`r3-analyze.py`). It compares the note at the click with the note after +: which fences changed (it must be exactly the hovered one), with every byte outside the fences identical and the Notice count checked.

## Findings

### LOW-1: the source comment says the converted note "is read from the card's CRLF snapshot"

The comment is at `src/framework/host/ReadingModeBlockHost.ts:1135-1136`. It reads as if the write is built from the snapshot, and the brief asked exactly that question.

**What I measured (`probe` bundle, both versions).** The case is `s-c2l-vp`: a CRLF twin note, the hover of `#Tracker` open, the note rewritten to LF from outside, then +. The CRLF snapshot is used only as the drawn-from reference for placement:

- `cardLinkLine` runs on the snapshot with `crlfHover=true` and `reading: "asis"`, then `mapLineStrict(snapshot, whole)`.
- The write callback then reports `contentCR:false`, `pinTextEqContent:true`, `pinned:6`.

So the splice goes into the file text that `Vault.process` hands over, and the pin was rebased onto the fresh `whole`. Bytes, 1.16.1 (1.15.1 is identical):

```
edited (outside, LF): "# p s-c2l-vp\n\nTOP\n\n## Tracker\n\n```ds-counter\nname: Twin\ncurrent_value: 5\nmax_value: 20\nmin_value: 0\n```\n\n## Other\n\n```ds-counter\nname: Twin\ncurrent_value: 5\n…```\n\n## After\n\nEND\n"
after +           : "# p s-c2l-vp\n\nTOP\n\n## Tracker\n\n```ds-counter\nmax_value: 20\ncurrent_value: 6\nmin_value: 0\nname: Twin\n```\n\n## Other\n\n```ds-counter\nname: Twin\ncurrent_value: 5\n…```\n\n## After\n\nEND\n"
second +          : the same with current_value: 7, still all-LF
```

**Fix.** Reword the last sentence of the comment to something like:

> A CRLF note converted to LF from outside while its hover is open: the card's CRLF snapshot only confirms which block it was drawn from (read as it is, it lines up with the LF part Obsidian redraws, and is mapped line for line onto the note as it is now). The write itself is spliced into the note as `Vault.process` reads it, so the conversion is kept. It is saved, not refused; before SC-719 it was refused until the preview was reopened. An LF note converted to CRLF while open is unchanged: saved on 1.16, refused on 1.15 (its snapshot does not line up with the stray-LF part).

### LOW-2: the CHANGELOG bullet describes the trigger too broadly and over-claims "every line keeps its own line ending"

The bullet is at `CHANGELOG.md:6-7`.

**The trigger.** The bullet says "CRLF on a heading line but LF on the line under it". The defect needs that line to be an **empty** line ending in LF only (mixA / mixC). When the line under the heading is the fence itself and ends in LF (mixD, `## Tracker\r\n```ds-counter\n…`), the note was not affected. Measured on 1.16.1 with the pre-fix bundle: `m-mixD` SAVED, the same as with the fix (`r3-fixed-vs-prefix.txt` does not list it).

**The line endings.** In that same mixD note, the counter's own LF line comes back CRLF after + (`eol mixed → CRLF`, on both bundles and both versions). That is the existing SC-453 rule: the block is written in the note's main ending, and nothing outside it changes. So "every line keeps its own line ending" is true outside the counter, not inside it.

**Fix.** Say "…CRLF on a heading line and an empty line under it that ends in LF only…". End the bullet with "every line outside the counter keeps its own line ending". Optional: add one sentence that a CRLF note converted to LF while its heading hover is open now saves instead of showing the Notice. It is a user-visible change on both 1.15 and 1.16, and the bullet does not mention it.

### INFO

1. **The old-slice check is a prefix check** (`visual-harness/obsidian-lifecycle.mjs:9051,9085-9086`). Below 1.16.0, (a)-(g) only require `startsWith('\n')`. That is what ruling 2 asked for, and my mutations prove it goes red: fake 1.16.1 on 1.15.1, and swapped heads on 1.15.1, are each 8/8 red. It could be made exact: `'\n\r\n'` for (a)-(f) and `'\n``'` for (g). (h) is already exact on both versions.
2. **On the default Obsidian (1.16.1), G-S112 cannot see the SC-619 drop path removed.** The `nobranch` bundle on 1.16.1 is 8/8 green. Only `DSE_LIFECYCLE_ASAR=1.15.1` (`nobranch` red 6/8) and the jest 1.15.1 model guard the 1.13-1.15 path. This bears on the CI decision: a CI that runs only the newest Obsidian relies on jest for that path.
3. **README and harness comments say "1.16.0 and later" have the new slice** (`visual-harness/README.md:135`, harness header line 228). Only 1.16.1 was measured. If 1.16.0 had the old slice, G-S112 would fail loudly on 1.16.0, not pass silently, so this is acceptable as written.
4. **The asar choice trusts the filename.** My fake HOME held `obsidian-1.9.9.asar`, `obsidian-1.16.1.asar` and `obsidian-1.16.10.asar`, where 1.9.9 and 1.16.10 are both the 1.15.1 bytes. The default run picked `obsidian-1.16.10.asar` (semver-newest, correct), and the `asar:` line printed 1.16.10. The `start:` line printed `obsidian 1.15.1`, and `t.obsidianVersion` was 1.15.1 (`R3V {"real":"1.15.1","seen":"1.15.1"}`). So the scenario uses the version actually launched and is not fooled. Optional hardening: if `pinned` is set and differs from `version`, call `envFail`.
5. **`semverParts` is not end-anchored** (`obsidian-lifecycle.mjs:9400`): `'1.16.1-beta'` compares equal to `'1.16.1'`. The asar filter regex is anchored, so this is harmless.
6. **Exotic shapes not measured:**
   - a heading directly followed by an identical heading (the hover part holds no card, and the twin guard refuses anyway);
   - a part with only one non-blank line;
   - a fence whose body repeats its opening line (not a valid counter).

   The implementer's argument holds for the reachable shapes, and I re-derived it. On 1.15.1, the as-is reading can line up at `start+1` only if every compared line equals its neighbour. That makes every line blank, so `wholePart` is empty and the result is null. Stale-cache and outside-edit coverage comes from the fuzz below.

## A. The product fix (`cardLinkLine`)

### Real Obsidian, 52 cells per run

The cells are grouped M (the r1 matrix), A (adversarial) and S (section 8). Each ran on 1.16.1 and on 1.15.1, with the fixed bundle and with the pre-fix bundle. Full per-cell output, with sec0/sec1 heads, Notices, block endings and the `__r3` records, is in `r3-analysis-{fixed,prefix}-{116,115}.txt`. The diff is in `r3-fixed-vs-prefix.txt`.

- **The matrix**, on the fixed bundle, both versions, Reading view and Live Preview: CRLF twin RV/LP/`#Other`, first-line heading, no-gap, LF twin, CR-only, block hover `#^p`, heading embed RV/LP, block embed, embed mixA, mixA, mixA LP, mixA single, mixB, mixC, mixD.
  - Every cell is SAVED into the hovered counter with 0 Notices, and the twin and every byte outside the written block are identical.
  - mixA, mixA-lp, mixA-single and mixC save on 1.16.1. With the pre-fix bundle they were REFUSED with 1 Notice. They still save on 1.15.1.
- **Adversarial shapes**, both versions, fixed:
  - Blank runs under a CRLF heading (`\r\n\n\r\n`, `\r\n\n\n`), mixA with trailing mixed blank lines, and both headings mixed with `#Other` hovered: all SAVED in the right counter. In the probe records the as-is reading always lined up on 1.16.1, and the drop on 1.15.1 lined up at the correct `partStart`.
  - Two non-adjacent `## Tracker` sections (CRLF and mixA), and adjacent mixA twins: REFUSED with 1 Notice.
  - mixA with names swapped from outside: REFUSED with 1 Notice.
  - mixA with a line inserted above from outside, by `vault.modify` or by an external `fs` write: SAVED, with the inserted line kept.
  - Section moved below its twin (CRLF and mixA): REFUSED, the same with the pre-fix bundle.
  - Heading renamed or deleted from outside: Obsidian redraws the preview with no card (cards 1→0), so there is nothing to press.
- **"Counter value changed from outside" is not a lost edit.** The card is re-rendered with the new value (`sameHost:false`), and + writes 7→8. The same happens with no conversion (`c-crlf-val`) and with the pre-fix bundle on all-CRLF.
- **Refusal parity.** Every case refused with the pre-fix bundle that is still refused with the fix shows exactly 1 Notice and the note unchanged, on both versions: same-named twins, swapped names, deleted adjacent twin, moved section. No cell went from saved (pre-fix) to refused (fixed). Every cell that went from refused to saved is one of two kinds:
  - the mixed-ending shapes on 1.16.1 (the fix);
  - the section-8 conversion cells on both versions.

  Each of those saves is byte-verified.

### Jest fuzz

The fuzz is `zz-sc719-r3-fuzz.test.ts`, seeds 115 and 116, run on both slice models. Logs: `r3-jest-fuzz-fixed.log`, `r3-jest-fuzz-prefix.log`; diff: `r3-fuzz-diff.txt`.

- **Notes:** random CRLF / LF / per-line mixed / heading-only-CRLF endings, identical twins, blank runs, no-gap fences, same-named headings, text lines.
- **Outside edits:** none, toLF, toCRLF, toggling one line's ending, a line inserted (including `## Tracker` or a fence line), a line deleted, the card's value, another counter's value, heading renamed, and combinations.
- **Variants:** a live or a stale metadata cache (25%), and the preview redrawn or not.
- **Oracle:** the note after + is either the note at the click, or that note with only the card's own block (tracked by line identity) rewritten, with every other line and ending byte-identical.
- **Fixed:** 0 WRONG on both models. No-edit refusals of a note with a single `## Tracker` heading: 0.
- **Pre-fix:** 0 WRONG; 47 false refusals on the 1.16.1 model.
- **Fixed vs pre-fix:** refused→saved 133 cases (1.15.1 model) and 335 cases (1.16.1 model); saved→refused 0.

## Section 8 (priority): converted line endings while the hover is open

Every cell below is one real + in real Obsidian, judged on the note's bytes on disk. "Pre-fix" is the `060eff11` product.

| Cell (outside write while the hover is open) | 1.16.1 fixed | 1.15.1 fixed | 1.16.1 pre-fix | 1.15.1 pre-fix |
|---|---|---|---|---|
| CRLF→LF, `vault.modify` (`s-c2l-vp`), then a second + | SAVED, stays all-LF; second + SAVED (7) | same | REFUSED, 1 Notice | REFUSED, 1 Notice |
| CRLF→LF, external `fs` write (`s-c2l-fs`) | SAVED, all-LF, second + SAVED | same | REFUSED | REFUSED |
| CRLF→LF, Live Preview (`s-c2l-lp`) | SAVED, all-LF | same | REFUSED | REFUSED |
| CRLF→LF, hover of `#Other` (twin case) | SAVED into Other, [5,6], Tracker untouched | same | REFUSED | REFUSED |
| CRLF→LF, single counter | SAVED, all-LF | same | REFUSED | REFUSED |
| mixA→all-LF | SAVED, all-LF | same | REFUSED | REFUSED |
| CRLF→LF + `INSERTED` line above, vp and fs (`s-c2l-above*`) | SAVED, `INSERTED` kept, all-LF | same | REFUSED | REFUSED |
| CRLF→LF + twin's value 5→9 (`s-c2l-twinval`) | SAVED [6,9], the 9 kept, all-LF | same | REFUSED | REFUSED |
| CRLF→LF + hovered value 5→7 (vp, fs) | card re-rendered; + writes 8 from 7, nothing lost | same | (pre-fix 1.16.1 on all-CRLF: the same, 8) | same |
| CRLF→LF + names swapped | REFUSED, 1 Notice, note unchanged | same | REFUSED | REFUSED |
| CRLF→LF + upper adjacent twin deleted | REFUSED, 1 Notice | same | REFUSED | REFUSED |
| LF→CRLF, vp and fs (`s-l2c-*`) | SAVED, all-CRLF, second + SAVED | **REFUSED**, 1 Notice (unchanged) | SAVED | REFUSED |
| LF→CRLF + line above | SAVED, line kept, all-CRLF | REFUSED (unchanged) | SAVED | REFUSED |

The write is built from the fresh text:

- The `write` record shows `contentCR:false` and `pinTextEqContent:true`, and the bytes match the table.
- No outside edit was lost in any cell.
- In the twin case + lands in the hovered counter.

The 1.15.1 refusal of LF→CRLF is unchanged and safe. On 1.15.1 the redrawn part starts with the stray LF, and the card's LF snapshot does not line up with it, so drawn-from is null. The jest fuzz shows this LF→CRLF case also saves correctly on 1.15.1 when the preview is not redrawn, which real Obsidian does not do here.

## B. G-S112 honesty

All runs use the fixed bundle unless named.

| Run | Result | RC | Log |
|---|---|---|---|
| shadow control, no mutation, 1.16.1 | `1/1 ok` | 0 | `r3-lc-mut-ctl-shadow-on116.log` |
| `R3_FAKE_VERSION=1.15.1` on 1.16.1 | 8/8 cells red: "must start with `\n`, got `\r\n``" (g: got ` ``` `; h: want `\n\n``, got `\n``) | 1 | `r3-lc-mut-fake115-on116.log` |
| `R3_FAKE_VERSION=1.16.1` on 1.15.1 | 8/8 red: "must start with exactly `\r\n`` and not with an LF, got `\n\r\n`" | 1 | `r3-lc-mut-fake116-on115.log` |
| heads swapped, 1.16.1 / 1.15.1 | 8/8 red each | 1 / 1 | `r3-lc-mut-swapheads-on11{6,5}.log` |
| `R3_FAKE_VERSION=garbage` / `null` | 8/8 red: `not an x.y.z Obsidian version` | 1 / 1 | `r3-lc-mut-garbage-on116.log`, `r3-lc-mut-null-on116.log` |
| pre-fix bundle, real harness, 1.16.1 | `0/1`, only (h) red: values [5,5], unexpected Notice; (a)-(g) passed | 1 | `r3-lc-gs112-prefix-116.log`, `r3-G-S112-FAIL-prefix-116.png` |
| pre-fix bundle, 1.15.1 | `1/1 ok` | 0 | `r3-lc-gs112-prefix-115.log` |
| branch removed, 1.15.1 | `0/1`: (a),(b),(c),(d),(g),(h) red; (e),(f) passed | 1 | `r3-lc-gs112-nobranch-115.log`, `r3-G-S112-FAIL-nobranch-115.png` |
| branch removed, 1.16.1 | `1/1 ok` (INFO-2) | 0 | `r3-lc-gs112-nobranch-116.log` |
| `DSE_LIFECYCLE_ASAR=1.2.3` | `environment: … no …/obsidian-1.2.3.asar; installed: 1.15.1, 1.16.1`, before launch | 2 | `r3-lc-pin-absent.log` |
| `DSE_LIFECYCLE_ASAR=1.16` | `must be an x.y.z version …, got "1.16"` | 2 | `r3-lc-pin-malformed.log` |
| fake HOME, default | picked `obsidian-1.16.10.asar` (newest of 1.9.9, 1.16.1, 1.16.10); running and seen: 1.15.1 (INFO-4) | 0 | `r3-lc-pin-fakehome-default.log` |
| fake HOME, pin 1.16.1 | running and seen: 1.16.1 | 0 | `r3-lc-pin-fakehome-1.16.1.log` |

- **Semver.** The compare and the asar sort were extracted verbatim from the harness and run in node: 15/15 pass. The order is 1.9.9 < 1.16.1 < 1.16.10 (a plain `.sort()` would pick 1.9.9). `null`, `undefined`, `''`, `garbage`, `1.16` and `v1.16.1` all throw. Log: `r3-semver.log`.
- **Vacuity.**
  - No card or no section info gives `head === null`, which is red on both branches of the check.
  - An unparseable or missing `t.obsidianVersion` throws inside each cell's `try`, so the cell is red.
  - On ≥1.16.0, (a)-(g) are additionally red if the head starts with LF.
- **Outcome asserts (a)-(g) are unchanged from develop** (read from `git diff 060eff11..HEAD`). The only edits in the assertion region:
  - the fixture check gains a `want.mixed` alternative; for (a)-(g) it is still `allCrlf(before)`;
  - a new (h)-only byte check;
  - `!want.mixed &&` in front of the all-CRLF check;
  - the success label.

  `want.mixed` is undefined for (a)-(g), so they behave exactly as before.

## C. Jest runs two distinct models that match the runtime

- `describe.each` sets `slice` in `beforeEach`. Every `hoverPart` call happens inside a test, so both models really run (25 tests each, 50 in all, all passing: `r3-jest-crlf.log`).
- **Model mutation.** Giving the 1.16.1 rule `at + 1` makes 4 tests red, all in the 1.16.1 block: the model test, no-gap, mixA and mixC (`r3-jest-modelmut.log`). So the suite is not running one model twice.
- **Pre-fix product against the new suite:** 7 red (`r3-jest-prefix.log`):
  - mixA, mixA-single and mixC on the 1.16.1 model;
  - the two rewritten residual tests on both models. They expect "saved", and the pre-fix product refused.
- **Model against runtime.** The test file's `SLICES` / `hoverPart` / `secOf` were copied verbatim and applied to each heading-hover fixture of the four probe runs. They match Obsidian's `getSectionInfo()` text and `lineStart` byte for byte in 188 of 188 records (`r3-model-vs-runtime.log`). That covers CRLF, mixA, mixB, mixC, mixD, blank runs, CR-only, first-line and no-gap. The other version's model differs from the runtime in every note whose heading line ends CRLF.

## D. Gates

| Gate | Result | RC | Log |
|---|---|---|---|
| `npm run tsc` | clean | 0 | `r3-gate-tsc.log` |
| `npm run lint` | 0 errors, 1 warning | 0 | `r3-gate-lint.log` |
| `npx jest` | 337 suites passed + 1 skipped; 15587 passed, 2 skipped (same as the implementer) | 0 | `r3-gate-jest.log` |
| part 7 `G-S108,G-S112,G-S115`, 1.16.1 (worktree build `a1ded33f`) | `3/3 ok`, `asar: obsidian-1.16.1.asar (newest of 1.15.1, 1.16.1)`, 203 s | 0 | `r3-lc-gate-p7-116.log` |
| part 7, `DSE_LIFECYCLE_ASAR=1.15.1` | `3/3 ok`, `start: obsidian 1.15.1`, 202 s | 0 | `r3-lc-gate-p7-115.log` |

Not run, as out of scope: `lint:review`, the other six lifecycle parts, and e2e.

## E. Docs, comments and commits

- **Touched files, by grep:**
  - `ReadingModeBlockHost.ts`, the test header, the harness header (217-228), the G-S112 scenario comment and the README all state both slices. No comment presents the 1.15 slice as the only one.
  - CHANGELOG `## 7.0.3` line 391 (SC-619) is history and is left alone, which is correct.
  - The wording issues are LOW-1, LOW-2 and INFO-3.
- **Commits:** `git log --format=%B 060eff11..HEAD` has no co-author trailer and no AI attribution (grep RC 1). All four commits are authored by Scott Tomaszewski.

## Final state

- Submodule: `HEAD b53ea027`, `git status --porcelain` empty. Only the ignored build outputs exist (`main.js`, `main.css`, `styles.css`) besides `node_modules/` and `.devbox/`.
- `main.js` was rebuilt with `npm run build-no-check` (RC 0): sha256 `a1ded33f…` before and after.
- The superproject worktree shows ` M draw-steel-elements`, as it already did before this round (the r1 rebase moved the pointer).
- **Lifecycle temp dirs.** I deleted, by literal path, the 8 `/tmp/dse-obsidian-lifecycle-*` directories my red runs kept: `7eeg3W`, `ElQg1o`, `JPyKjF`, `KjQKVz`, `oTihlf`, `W3IIre`, `wvGfiK`, `Y5xAkn`. Two FAIL shots were copied into scratch first.

## Evidence index

All files are under `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r3-review/`.

- **Gates:** `r3-gate-tsc.log`, `r3-gate-lint.log`, `r3-gate-jest.log`, `r3-lc-gate-p7-116.log`, `r3-lc-gate-p7-115.log`
- **Probes in real Obsidian:**
  - raw logs: `r3-lc-probe-fixed-116.log`, `r3-lc-probe-fixed-115.log`, `r3-lc-probe-prefix-116.log`, `r3-lc-probe-prefix-115.log`
  - byte analyses: `r3-analysis-fixed-116.txt`, `r3-analysis-fixed-115.txt`, `r3-analysis-prefix-116.txt`, `r3-analysis-prefix-115.txt`
  - diff: `r3-fixed-vs-prefix.txt`
- **G-S112 red/green:** `r3-lc-gs112-prefix-116.log`, `r3-lc-gs112-prefix-115.log`, `r3-lc-gs112-nobranch-115.log`, `r3-lc-gs112-nobranch-116.log`, `r3-G-S112-FAIL-prefix-116.png`, `r3-G-S112-FAIL-nobranch-115.png`
- **Mutations and pin:** `r3-lc-mut-*.log` (7 files), `r3-lc-pin-absent.log`, `r3-lc-pin-malformed.log`, `r3-lc-pin-fakehome-default.log`, `r3-lc-pin-fakehome-1.16.1.log`, `r3-semver.log`
- **Jest:**
  - logs: `r3-jest-probes.log`, `r3-jest-fuzz.log`, `r3-jest-fuzz2.log`, `r3-jest-fuzz-fixed.log`, `r3-jest-fuzz-prefix.log`, `r3-jest-prefix.log`, `r3-jest-modelmut.log`, `r3-jest-crlf.log`
  - fuzz data: `fuzz-{fixed,prefix}-{1.15.1,1.16.1}.json`, `r3-fuzz-diff.txt`
- **Model against runtime:** `r3-model-vs-runtime.log`
- **Builds:** `r3-bundles.log`, `bundle-{fixed,probe,prefix,nobranch}/`, `exp-*/`, `r3-final-rebuild.log`
- **Sources and scripts:** `r3-probe-fixtures.js.txt`, `r3-probe-scenario.js.txt`, `r3-shadow.py`, `r3-instrument.py`, `r3-analyze.py`, `r3-model-vs-runtime.mjs`, `r3-semver.mjs`, `zz-sc719-r3-fuzz.test.ts`, `r3-lc.sh`, `r3-mutations.sh`, `r3-bundles.sh`, `r3-gates-static.sh`, `r3-jest-probes.sh`, `r3-jest-fuzz2.sh`, `r3-node-checks.sh`, `r3-final-rebuild.sh`; shadow harness in `shadow/`; fake HOME in `home-fake/`
