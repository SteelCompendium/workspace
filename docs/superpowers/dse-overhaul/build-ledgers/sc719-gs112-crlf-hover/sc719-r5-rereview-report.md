# SC-719 round 5: scoped re-review of the delta (plugin `b53ea027..230514d0`, superproject `c82c9903..6b9f205a`)

## Executive summary

- **Verdict: APPROVE WITH FIXES** (one docs wording fix). Counts: 0 CRITICAL / 0 HIGH / 0 MEDIUM / 1 LOW / 3 INFO.
- **LOW-1:** `.claude/skills/dse-verify/SKILL.md:35` and `:509` say the mixed-ending refusal was part of why lifecycle read 63/64, and that it was "found by G-S112 going red". Round 1 measured otherwise: G-S112 had no mixed-ending cell and failed only on its precondition, and round 1's probe found the defect. Fix: reword both places (below).
- **A. All six folded findings are resolved as prescribed.** In `src/`, only `ReadingModeBlockHost.ts` changed, and 0 changed lines are not `//` comments. A clean `git archive 230514d0` build gives `main.js` sha256 `a1ded33f…b3af`, the same as the worktree rebuild and as round 2.
- **B. The below-1.16.0 head check is exact.** On 1.15.1, a mutated expected head that starts with `\n` but is otherwise wrong turns 8/8 cells red (RC 1). One 1.16.1 mutation turns 8/8 red. Unmutated G-S112 is 1/1 green on 1.15.1 (pinned) and on 1.16.1 (default), RC 0. The shadow control on 1.15.1 is green.
- **C. Pin mismatch** (a file named 1.16.10 that holds 1.15.1, pinned) exits 2 before any scenario: no `start:` line, no Obsidian or Xvfb process left, no temp folder left.
  - A correct pin (1.15.1) does not trip it.
  - An unpinned run still picks `obsidian-1.16.1.asar` as the newest.
  - An unpinned run on the mislabelled HOME is not tripped: it runs 1.15.1 and G-S112 passes.
  - `1.16.1-beta`, `1.16` and an absent `1.2.3` each exit 2.
  - Semver extracted from the harness: 18/18 pass, including end-anchoring.
- **D. Docs.** Every other statement I checked is true against round 1 and round 3 measurements. That includes all the CURRENT gate numbers (jest 15587 / 2; lifecycle 64/64, seven parts, plus 3/3 pinned to 1.15.1; e2e 1017/1030 with 564/564 pairs; lint 0/1; lint:review 0/42) and the 25-tests-per-slice breakdown, which I counted. The three INFO items are wording.
- **E.** No AI attribution or co-author trailer in any of the 6 new commits (grep RC 1). Both trees are git-clean, and `main.js` was rebuilt from the clean tree.

Evidence folder: `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r5-rereview/`.

## LOW-1: the docs say the mixed-ending defect caused the 63/64 and was found by G-S112

**Where:**

- `SKILL.md:35`, the lifecycle row: "it read 63/64 … **because** G-S112's precondition assumed the 1.15 hover slice **and `cardLinkLine` refused a mixed-ending note on 1.16.1**".
- `SKILL.md:509`: "Before SC-719 the drop fired on 1.16.1 too and removed that real blank line … (nothing written; **found by G-S112 going red on 1.16.1**, whose precondition also assumed the 1.15 slice)".

**What was measured.** Round 1 Q2: on 1.16.1 every G-S112 phase (a)-(g) wrote and refused correctly, and only the precondition failed. G-S112 then had no mixed-ending cell. Round 1 Q4 found the mixA / mixC defect with its own probe (`r1-lc2-mix116.log`). Cell (h) was added only in round 2. So the refusal did not contribute to 63/64, and G-S112 did not find it.

**Fix:**

- Line 35: "…because G-S112's precondition assumed the 1.15 hover slice; investigating it found a separate defect, `cardLinkLine` refusing a mixed-ending note on 1.16.1, now covered by cell (h)".
- Line 509: replace the parenthesis with "(nothing written; found while investigating G-S112's red on 1.16.1, whose precondition assumed the 1.15 slice; G-S112 had no mixed-ending cell until (h))".

## INFO

1. **mixA and mixC share one quoted part** (`SKILL.md:509`). The sentence on mixA / mixC gives one part, `"\n```ds-counter\r\n…"`, for both. For mixC (an LF note) the body ends in LF: `"\n```ds-counter\n…"` (`r3-model-vs-runtime.log`, m-mixC). Optional: quote the part for mixA only.
2. **"fixture" is ambiguous for a plain reader.**
   - `SKILL.md` CURRENT says shots, freeze and parity carry: "no stylesheet or fixture changed".
   - `docs/handoffs/HANDOFF.md` says "(no CSS or fixture change)".
   - The lifecycle harness gained a fixture (`gs112-h-rv-src.md`, the mixA note). The claim is true for the shots / visual-harness fixtures it means.
   - Prescribe "no stylesheet and no shots fixture changed".
3. **"On 1.16+ G-S112 stays green with the SC-619 drop removed"** (`SKILL.md:35`, HANDOFF CI bullet). This was measured on 1.16.1 only (round 3 `r3-lc-gs112-nobranch-116.log`). It is consistent with the stated assumption about the 1.16.0 boundary. Optional: "on 1.16.1".

## A. The six folded findings

| Finding | Where | Resolved as prescribed? |
|---|---|---|
| LOW-1 (comment) | `ReadingModeBlockHost.ts:1135-1139` | Yes. The snapshot "only confirms which block it was drawn from"; the write "is spliced into the note as `Vault.process` reads it, so the conversion and any outside edit are kept". LF→CRLF saves on 1.16 and is refused on 1.15. All of this matches round 3's measurements. |
| LOW-2 (CHANGELOG) | plugin `CHANGELOG.md:6-7` | Yes. "a heading line with a Windows (CRLF) line ending and, under it, an empty line with a Unix (LF) line ending"; "every line outside the counter keeps its own line ending"; and a new sentence on the converted-while-open save. Both match round 3 (mixD was not affected; the conversion saves on both versions). |
| INFO-1 (exact heads) | `obsidian-lifecycle.mjs:9051,9086` | Yes. Below 1.16.0 the expected heads are `def '\n\r\n'`, `g '\n``'`, `h '\n\n`'`, compared with `head !== headOld`. These equal the round-1 / round-3 runtime heads, and the run is green on 1.15.1 (part B). |
| INFO-3 (1.16.0 assumed) | harness header 228-229, `HEADS` comment, `visual-harness/README.md:135`, SKILL 509 | Yes. Each says it was measured on 1.15.1 and 1.16.1 and the boundary is assumed. |
| INFO-4 (pin mismatch) | `obsidian-lifecycle.mjs:9536-9537`, README | Yes. It calls `envFail`, which throws `EnvFailure` inside main's single try/finally, so cleanup still runs. Measured: RC 2, no process or temp folder left (part C). |
| INFO-5 (end-anchor) | `obsidian-lifecycle.mjs:9400` | Yes. `^(\d+)\.(\d+)\.(\d+)$`. `1.16.1-beta`, `"1.16.1 "` and `1.16.1.2` now throw (`r5-build.log`). |

**Nothing else in `src/`** (`r5-build.log`):

- Changed files: only `src/framework/host/ReadingModeBlockHost.ts`.
- Changed lines that are not `//` comments: 0.
- `git archive 230514d0` build: `main.js` `a1ded33f20fc27fe…5b3af`, `styles.css` `0e8d6e3c…`, the same as the worktree rebuild.

## B. G-S112 head checks

All runs used the same build (`a1ded33f`).

| Run | Result | RC | Log |
|---|---|---|---|
| unmutated, real harness, `DSE_LIFECYCLE_ASAR=1.15.1` | `1/1 ok` | 0 | `r5-lc-gs112-115.log` |
| unmutated, real harness, default | `asar: obsidian-1.16.1.asar (newest of 1.15.1, 1.16.1)`, `1/1 ok` | 0 | `r5-lc-gs112-116.log` |
| shadow control, 1.15.1 | `1/1 ok` | 0 | `r5-lc-mut-ctl-on115.log` |
| `R5_MUT_OLD=1` on 1.15.1: expected heads (a)-(f) `'\n\n`'`, (g)/(h) `'\n\r\n'`, each starting with `\n` but wrong | 8/8 red, e.g. "must start with exactly `\n\n`` (the stray LF), got `\n\r\n`" | 1 | `r5-lc-mut-old-on115.log` |
| `R5_MUT_NEW=1` on 1.16.1: expected head `'\n\r\n'` | 8/8 red, e.g. "must start with exactly `\n\r\n` and not with an LF, got `\r\n``" | 1 | `r5-lc-mut-new-on116.log` |

Round 2's prefix check (`startsWith('\n')`) would have accepted every head the old-side mutation expects. The exact check rejects them.

## C. Pin behaviour

| Run | Output | RC |
|---|---|---|
| fake HOME (`obsidian-1.16.10.asar` → the 1.15.1 bytes), `DSE_LIFECYCLE_ASAR=1.16.10` | `asar: obsidian-1.16.10.asar (pinned …)`, then `environment: DSE_LIFECYCLE_ASAR=1.16.10 launched Obsidian 1.15.1: the pinned file does not hold the version it is named for`; no `start:` line, no scenario output | 2 |
| `DSE_LIFECYCLE_ASAR=1.16.1-beta` | `must be an x.y.z version …, got "1.16.1-beta"` | 2 |
| `DSE_LIFECYCLE_ASAR=1.16` | the same, `got "1.16"` | 2 |
| `DSE_LIFECYCLE_ASAR=1.2.3` | `no …/obsidian-1.2.3.asar; installed: 1.15.1, 1.16.1` | 2 |
| `DSE_LIFECYCLE_ASAR=1.15.1` (correct pin) | runs, `1/1 ok` | 0 |
| unpinned, real HOME | `newest of 1.15.1, 1.16.1` gives 1.16.1 | 0 |
| unpinned, fake HOME | `asar: obsidian-1.16.10.asar (newest of 1.9.9, 1.16.1, 1.16.10)`, `start: obsidian 1.15.1`, `1/1 ok` (not tripped, as specified: only a pin is checked) | 0 |

**Cleanup after the mismatch** (`r5-procs.log`, `r5-dirs-*.txt`):

- Obsidian / Xvfb processes in my run: 0 before, 0 after, 0 at the end.
- No new `/tmp/dse-obsidian-lifecycle-*` folder.

## D. Docs fact-check (statements the delta adds)

**SKILL.md line 35, the lifecycle row:**

- True:
  - 64/64 again; 63/64 on 1.16.1 since 2026-12-09 (round 1 Q6).
  - Newest by semver; the pin behaviour and the two exit-2 cases (measured above).
  - `asar:` and `start:` lines.
  - Run part 7 pinned to 1.15.1, 3/3, about 202 s (round 3: 202 s; round 4: 202 s).
  - The 1.13-1.15 path is held only by the pinned run and the jest 1.15.1 model (round 3 INFO-2).
  - 8 cells; part 7 takes 202-203 s on both versions.
- The "because … and `cardLinkLine` refused…" clause: LOW-1.
- "On 1.16+": INFO-3.

**SKILL.md line 509, the CRLF heading hover paragraph:**

- True:
  - 1.15.1 `d = end.offset + 1`, 84 characters, `lineStart` 2.
  - 1.16.1 `d += startsWith("\r\n") ? 2 : 1`, 83 characters, `lineStart` 1.
  - The 1.16.0 boundary is assumed.
  - The as-is-first rule with no version check.
  - The two readings cannot both line up.
  - mixA heads on 1.15.1 and 1.16.1; saved on both.
  - mixD was never affected (round 3 pre-fix 1.16.1: SAVED).
  - CR-only notes start with `\r` (round 3 m-cr).
  - The old residual is gone; the write goes into the fresh text; outside edits are kept.
  - LF→CRLF saves on 1.16.1 and is refused on 1.15.1 (round 3 section 8).
  - Jest: `describe.each` over `SLICES`, 25 per slice = 1 model + 8 CRLF saves + 7 refusal parities + 4 controls + mixA + mixA-single + mixC + 2 converted-while-open. I counted the `test(` declarations at lines 203-456 of the test file.
  - G-S112 has 8 cells.
- "found by G-S112 going red": LOW-1. The mixC part: INFO-1.

**SKILL.md line 512, the heading hover shape paragraph:** true. It states the 1.15.1 stray LF and `lineStart` 2, the 1.16.1 shape and `lineStart` 1, and that the jest model must run both slices.

**SKILL.md line 1563, the new CURRENT block:**

- Branch, head `230514d0` and develop `060eff11` are correct.
- The steps are correct: `6f067850` is #317 (`e2e/` only, `git show --stat`); `fc741146..060eff11` is `fc06c6a5` docs plus `060eff11` `.gitignore`.
- Gate numbers equal the round-4 report and the requested list: tsc clean; lint 0 (1); lint:review 0 / 42; jest 15587 / 2 (15560 + 27, 23 → 50 tests); e2e `1017/1030 ok, 0 failed, 13 known-bug, coverage: 564/564 pairs`, 496 s, Obsidian 1.14.4; lifecycle 64/64 on 1.16.1 with the seven part times; part 7 3/3 pinned to 1.15.1, 202 s.
- "(h) red pre-fix on 1.16.1, green with the fix" matches round 3, measured.
- "fixture": INFO-2.

**Workspace `CHANGELOG.md:11`:** true. It gives the trigger as "heading line ends … (CRLF) over an empty line that ends … (LF)", 64/64 again, 63/64 since 2026-12-09, and the `DSE_LIFECYCLE_ASAR` pin.

**Plugin `CHANGELOG.md`:** see A, LOW-2.

**`docs/handoffs/HANDOFF.md`, the SC-719 entry:**

- The two causes are stated correctly as separate: (1) harness, "only the precondition failed"; (2) product.
- Branch and shas, gates, the CI facts (lifecycle runs the newest local asar while e2e and Plugin CI pin 1.14.4, per round 1 Q6), the pin exits, and the host needs are all true.
- "About 35 min" checks out: 183+324+403+294+391+292+203 = 2090 s, about 34.8 min.
- The rate-limit note matches round 3's observation.
- "(no CSS or fixture change)": INFO-2.

## E. Commits

- Plugin `230514d0` and superproject `02230b6e`, `a655e998`, `1760b77b`, `ae8b4d3a`, `6b9f205a` are all authored by Scott Tomaszewski.
- `git log --format=%B` over both ranges, grepped for co-author / claude / anthropic / generated / 🤖: no match (RC 1).

## Final state

- Plugin submodule: HEAD `230514d0`, `git status --porcelain` empty.
- Superproject worktree: HEAD `6b9f205a`, `git status --porcelain` empty.
- `main.js` was rebuilt with `npm run build-no-check` from the clean tree: `a1ded33f…`.
- **Temp folders.** The 2 `/tmp/dse-obsidian-lifecycle-*` folders my red mutation runs kept (`7qo7CS`, `FxEbYJ`) were deleted by literal path.
- **Not run, as instructed:** full lifecycle, jest, e2e.

## Evidence index

All files are under `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r5-rereview/`.

- **Builds and semver:** `r5-build.log`, `r5-build.sh`, `r5-semver.mjs`, `exp-230514d0/`, `bundle-230514d0/`
- **Lifecycle runs:**
  - G-S112: `r5-lc-gs112-115.log`, `r5-lc-gs112-116.log`
  - mutations: `r5-lc-mut-old-on115.log`, `r5-lc-mut-new-on116.log`, `r5-lc-mut-ctl-on115.log`
  - pin: `r5-lc-pin-mismatch.log`, `r5-lc-pin-beta.log`, `r5-lc-pin-twopart.log`, `r5-lc-pin-absent.log`, `r5-lc-fakehome-default.log`
  - first failed attempt, no bundle: the mutation logs were overwritten by the rerun
- **Cleanup proof:** `r5-procs.log`, `r5-dirs-before.txt`, `r5-dirs-after-mismatch.txt`, `r5-dirs-end.txt`
- **Docs delta:** `r5-docs-delta.diff`, `r5-skill-worddiff.txt`
- **Scripts:** `r5-lc.sh`, `r5-runs.sh`, `r5-muts.sh`; shadow harness (reviewed harness plus the `R5_MUT_*` hooks) in `shadow/`; fake HOME in `home-fake/`
