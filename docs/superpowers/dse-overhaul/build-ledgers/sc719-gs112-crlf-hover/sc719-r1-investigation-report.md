# SC-719 r1 investigation report: G-S112 on Obsidian 1.16.1

## Executive summary

- **Verdict: BOTH.** The G-S112 failure is a **harness assumption**. Every write and refusal in phases (a) to (g) is byte-correct on 1.16.1; only the anti-vacuity precondition fails. Separately, 1.16.1 exposes a **product defect** that G-S112 does not exercise: see the next point.
- **Product defect (the headline; it is a safe failure, not a wrong write):** in a hover of `[[note#Heading]]` where the heading line ends in CRLF and the line under it ends in LF only (a mixed note, the shape SC-619's docs say is saved), a + on 1.16.1 writes nothing and shows a false "changed on disk first" Notice. It saves on 1.15.1. It also fails with a single counter, in Live Preview, and in an LF note whose only CRLF is the heading line. Cause, measured: `cardLinkLine`'s SC-619 branch fires and drops a real blank line. With the branch turned off, the case saves on 1.16.1, and the SC-619 bug comes back on 1.15.1.
- **The one value that changed:** where Obsidian starts a heading hover's part (`getSectionInfo().text` / `lineStart`). On 1.15.1 it starts at heading content end + 1 (in a CRLF note that is `"\n\r\n```…"`, lineStart 2). On 1.16.1 it starts at content end + the length of the heading line's ending (2 for CRLF), so the part is `"\r\n```…"` with lineStart 1, the same as an LF note. In `app.js`, `d=e.current.position.end.offset+1` became `d=e.current.position.end.offset,d+=o.startsWith("\r\n",d)?2:1`.
- **No CRLF write on 1.16.1 lands in the wrong place.** This holds for 24 shapes probed, plus the 7 G-S112 phases. Every write hit the hovered counter, left the twin byte-identical, kept every line ending outside the written block, and left the text outside the fences byte-identical.
- **Recommendation:**
  - Scenario: option A. Assert the exact slice for the running version, read from the version line the harness already prints: below 1.16.0, the stray LF and the branch reached; 1.16.0 and up, the CRLF line break and no stray LF. Fail on anything else. Keep every outcome assert, and add a mixed-EOL phase. Optionally add option B, a `DSE_LIFECYCLE_ASAR` pin, so the 1.15 path still runs in real Obsidian.
  - Product: make the SC-619 branch alignment-based rather than prefix-based (candidate P1; not measured), and add a 1.16 slice model to the jest CRLF suite.

Worktree: dse `sc719-gs112-crlf-hover` rebased to `6f067850` (= origin/develop). The submodule is git-clean. The superproject worktree shows ` M draw-steel-elements` because the ordered rebase moved the pin from fc741146 to 6f067850. Clean `main.js` sha256 is `82629f40…9384`, and the same sha after I rebuilt it at the end. Evidence lives in `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r1-investigate/` (named per section below). All probe edits are saved as `r1-probe.diff` and were reverted.

## Q1. Reproduce

The command for every run was `node visual-harness/obsidian-lifecycle.mjs --only=G-S112`, launched from `r1-lc.sh`, which writes the real exit code into the log. To pin 1.15.1, I set `HOME` to my own folder `home115/` holding only `.config/obsidian/obsidian-1.15.1.asar`.

| Run | Obsidian | Summary line | RC | lifecycle s | build s | log |
|---|---|---|---|---|---|---|
| with build | 1.16.1 | `OBSIDIAN-LIFECYCLE done: 0/1 ok, 1 failed` | 1 | 66 | 0 (esbuild, under 1 s) | `r1-lc-116-build.log` |
| no build | 1.16.1 | `done: 0/1 ok, 1 failed` | 1 | 65 | – | `r1-lc-116-nobuild.log` |
| no build, HOME pin | 1.15.1 | `done: 1/1 ok, 0 failed` | 0 | 66 | – | `r1-lc-115-nobuild.log` |
| instrumented G-S112 | 1.16.1 | `done: 0/1 ok, 1 failed` | 1 | 66 | – | `r1-lc-gs112raw116.log` |
| instrumented G-S112 | 1.15.1 | `done: 1/1 ok, 0 failed` | 0 | 66 | – | `r1-lc-gs112raw115.log` |

- `npm ci` returned RC 0 and the build RC 0 (`r1-npmci.log`).
- G-S112 alone takes about 65 to 66 s, mostly Obsidian start-up. The build adds under 1 s.
- The 1.16.1 failure appears once in each of the 7 cells: "the hover's part does not start with the heading line's LF". The head it got was `"\r\n`"` in (a) to (f) and `"```"` in (g).
- FAIL screenshots: `r1-G-S112-FAIL-116-build.png`, `r1-G-S112-FAIL-116-nobuild.png`, `r1-G-S112-FAIL-116-raw.png`. I copied them out of the three temp dirs my runs kept, then deleted those dirs by literal path.

## Q2. Is the product correct on 1.16.1?

**Yes, in every phase.** I judged this from the note bytes, not from the scenario's own text. A temporary `console.log('SC719G …')` in the G-S112 loop dumped `before`, `edited`, `note`, the notices and the `cardLinkLine` inputs. `r1-analyze-gs112.py` then rebuilt each fixture and each outside edit independently in Python, from the harness definitions, and compared bytes. Output: `r1-gs112-analysis.txt`.

| Phase | 1.16.1 head | Result on 1.16.1 (bytes) | 1.15.1 head | Result on 1.15.1 |
|---|---|---|---|---|
| (a) RV + #Tracker | `"\r\n`"` | values [6,5]; only fence 0 changed; fence 1 byte-identical; outside-fences byte-identical; all-CRLF 25/25; 0 Notices: CORRECT | `"\n\r\n"` | CORRECT |
| (b) LP + #Tracker | `"\r\n`"` | as (a): CORRECT | `"\n\r\n"` | CORRECT |
| (c) RV + #Other | `"\r\n`"` | values [5,6]; only fence 1 changed: CORRECT | `"\n\r\n"` | CORRECT |
| (d) RV form Save | `"\r\n`"` | names [Edited, Twin], values [5,5], only fence 0 changed: CORRECT | `"\n\r\n"` | CORRECT |
| (e) names swapped, + | `"\r\n`"` | note == the expected outside edit (rebuilt in Python); nothing written; exactly 1 Notice "…gs112-e-rv-src was not saved — the block changed on disk first.": CORRECT | `"\n\r\n"` | CORRECT |
| (f) adjacent twin deleted, + | `"\r\n`"` | note == expected edit; exactly 1 Notice; all-CRLF (16 CRLF, as the edit left it): CORRECT | `"\n\r\n"` | CORRECT |
| (g) fence under heading | `"```"` | values [6,5], only fence 0 changed, all-CRLF 23/23: CORRECT | `"\n``"` | CORRECT |

Fixture bytes matched the Python rebuild in all 14 records.

`cardLinkLine` behaves differently by version:

- On 1.16.1 every phase reports `crlfHover=false`: the branch is never taken. It returns line 6 (or 15, or 5) directly, and `null` in (f).
- On 1.15.1 every phase reports `crlfHover=true`, with the same result lines.

**Does the scenario stop at the failed precondition?** No. At `visual-harness/obsidian-lifecycle.mjs:9070-9071` the precondition only does `bad.push(...)`; it does not throw. The click, the waits and every outcome check after it (9079-9108) still run. On 1.16.1 each phase's failure text lists only the precondition, which means its own outcome checks passed. My byte analysis confirms that independently.

## Q3. What changed in Obsidian between 1.15.1 and 1.16.1

**Runtime capture.** The probe dumped `getSectionInfo()` and the `cardLinkLine` inputs for each shape. Logs: `r1-lc-probe116.log` and `r1-lc-probe115.log`; analysis in `r1-probe-analysis.txt`. The CRLF note is `## Tracker\r\n\r\n```ds-counter…`; the hover is `[[…#Tracker]]`.

| Value | 1.15.1 | 1.16.1 |
|---|---|---|
| `sectionInfo.text` first char codes | `[10, 13, 10, 96, …]` (`"\n\r\n```"`) | `[13, 10, 96, 96, …]` (`"\r\n```"`) |
| `sectionInfo.text.length` | 84 | 83 |
| `sectionInfo.lineStart` / `lineEnd` (the card's line within the part) | 2 / 7 | 1 / 6 |
| `cardLinkLine` `relLine` | 2 | 1 |
| `cardLinkLine` `start` (the heading's line, from the cache) | 4 | 4 (unchanged) |
| eol at the heading line in the note (`eols[start]`) | `"\r\n"` | `"\r\n"` (unchanged) |
| `crlfHover` (the branch) | true | **false** |
| `cardLinkLine` result | 6 | 6 |
| tail char codes | `[96,96,13,10,13,10]` | the same (no new stray CR at the end) |
| no-gap note (g): head / lineStart | `[10, 96, …]` / 1 | `[96, …]` / 0 |
| LF note: head / lineStart | `[10, 96, …]` / 1 | the same |
| CR-only note: head / lineStart | `[13, 96, …]` / 1 | the same |

The one differing value: the **start offset of a heading hover's part**. In a CRLF heading line, 1.16.1 skips the whole `\r\n` where 1.15.1 skipped one character. As a result `lineStart` / `relLine` drop by 1, and the part no longer begins with `\n`.

**asar diff (bonus, located).** I extracted `app.js` from both asars with `r1-asar-extract.py`; the extracted copies are `asar115/app.js` and `asar116/app.js`. The function is the shared section slicer. It is `Mh(o,t,e,i)` in 1.15.1 and `hm(…)` in 1.16.1. Callers pass `i = this.editable`, which is true for hover popovers, so the heading line is left out of the part. Quoted in `r1-asar-slice-diff.txt`:

- 1.15.1 (app.js offset 678942): `i&&e.type==="heading"&&(d=e.current.position.end.offset+1,s=o.substring(l,d))`
- 1.16.1 (offset 687142): `i&&e.type==="heading"&&(d=e.current.position.end.offset,d+=o.startsWith(`\r\n`,d)?2:1,s=o.substring(l,d))`

Asar sha256: 1.15.1 `42bf7f34…b2eb`; 1.16.1 `2a9a73f4…d855`.

## Q4. Is the SC-619 branch dead on 1.16.1, or still reachable?

It is **dead for every all-CRLF shape**, and **still reachable, and wrong, for mixed EOLs**. Each shape below got one real +, and the note bytes were checked as in Q2. Logs: `r1-lc-probe116.log`, `r1-lc-probe115.log`, `r1-lc2-mix116.log`, `r1-lc2-mix115.log`. Analysis: `r1-probe-analysis.txt` and `r1-probe-analysis-mixed-and-nobranch.txt`.

| Shape | Stray leading LF on 1.16.1? | Branch on 1.16.1 | + on 1.16.1 | + on 1.15.1 |
|---|---|---|---|---|
| hover `[[n#Tracker]]` CRLF, twin, RV / LP / `#Other` | no (`\r\n` first) | not taken | saved, correct | saved |
| hover, heading is the note's FIRST line (CRLF) | no | not taken | saved, correct | saved (branch taken) |
| hover, LF controls (twin, first line) | – | not taken | saved | saved |
| hover, no blank line under the heading (CRLF) | no (fence first) | not taken | saved | saved (branch taken) |
| hover `[[n#^p]]` block, CRLF / LF | no (the part starts at the fence) | not taken | saved (lower twin, correct) | saved |
| embed `![[n#Tracker]]` CRLF, RV / LP; first-line heading; LF control | no (the part starts at the heading, lineStart 2) | not taken (an embed) | saved | saved |
| embed `![[n#^p]]` CRLF, RV / LP | no | not taken | saved | saved |
| CR-only note, hover / embed | no (`\r` first) | not taken | saved | saved |
| **mixA: CRLF note, heading line CRLF over an LF-only blank line**, hover RV | part `"\n```ds-counter\r\n…"`, lineStart 1: the LF is the REAL blank line | **taken** (`startsLF` and `eols[start]=="\r\n"`) | **refused: nothing written, 1 false Notice** (2 of 2 runs) | saved |
| mixA, hover LP | the same | taken | **refused, 1 Notice** | saved |
| mixA with a single, unique counter (no twin) | the same | taken | **refused, 1 Notice** | saved |
| **mixC: LF note whose only CRLF is the heading line** | part `"\n```…"` | taken | **refused, 1 Notice** (2 of 2) | saved |
| mixB: heading line LF over a CRLF blank line | no | not taken | saved | saved |
| mixD: heading CRLF, fence right under it, the fence line LF-only | no | not taken | saved; the rewritten block comes out all-CRLF (the fence line's LF becomes CRLF) | the same on 1.15.1 |
| embed mixA | – | not taken | saved | saved |

mixD is not version-related. It is the documented "CRLF-dominant mixed note: the block is written CRLF" rule (`test/unit/framework/lineEnding.test.ts:139`), and nothing outside the block changed.

**Causality (counterfactual).** I added a runtime switch that turns off `crlfHover`. Logs: `r1-lc3-nobranch116.log` and `r1-lc3-nobranch115.log`.

- On 1.16.1 with the branch off, mixA, mixC and mixA-single all **save correctly**, and CRLF twin, no-gap and LF still save.
- On 1.15.1 with the branch off, CRLF twin, no-gap, mixA, mixC and mixA-single are all **refused**: the original SC-619 bug.

So the branch is required on 1.13 to 1.15 (`minAppVersion` is 1.13.0) and harmful for mixed EOLs on 1.16+.

**Minimal reproduction (product defect).** Use Obsidian 1.16.1. The note `n.md` has these bytes:

```
"# n\r\n\r\nTOP\r\n\r\n## Tracker\r\n\n```ds-counter\r\nname: Twin\r\ncurrent_value: 5\r\nmax_value: 20\r\nmin_value: 0\r\n```\r\n\r\n## After\r\n\r\nEND\r\n"
```

1. Open a host note containing `see [[n#Tracker]] here` in Reading view.
2. Ctrl-hover the link.
3. Press + in the preview card.

Result: the note is unchanged, and the Notice "a change to a block in n was not saved — the block changed on disk first." appears. Expected: `current_value: 6`, no Notice; that is what 1.15.1 does.

Why it happens: `ReadingModeBlockHost.ts:1129` is `crlfHover = hovered && !blockId && sectionText.startsWith('\n') && eols[start]==='\r\n'`. It drops a `\n` that on 1.16.1 belongs to the next line. The part then starts at the fence, while the note's line `start+1` is blank, so `partStart` is null at line 1143, then `return null` and the write is refused.

**No new wrong write on 1.16.1.** No shape wrote the twin or any other counter, and none changed a line ending outside the rewritten block.

## Q5. Recommended scenario change (not implemented)

What the harness already knows: `main()` reads the version at `visual-harness/obsidian-lifecycle.mjs:9484` (`require("electron").ipcRenderer.sendSync("version")`) and prints it at 9485. The version is not handed to scenarios (`makeHarness(cdp)` at 9467 has no version field). A scenario can read the same value itself with one `t.ev`, as my probe did.

**Option A (recommended): a version-exact precondition, with outcomes asserted on both versions.**

- Pass the version into `t` (for example `t.obsidianVersion = version` after 9483), and use a real semver compare.
- In G-S112, replace 9069-9071 with:
  - **version < 1.16.0:** the head must start with `\n` (the stray LF; (g) is `"\n``"`).
  - **version ≥ 1.16.0:** the head must equal the CRLF line break exactly (`"\r\n`"` in (a) to (f), `"```"` in (g)) and must NOT start with `\n`.
  - Anything else fails, naming the version and the head.
- Keep 9094-9108 exactly as they are (byte outcomes, Notice counts, all-CRLF).
- Add a phase (h): the mixA note (CRLF heading over an LF blank line), with a real + expected **saved** on both versions. Its head should be `"\n\n``"` on <1.16 and `"\n``…"` on ≥1.16. Today (h) is red on 1.16.1. It is the regression test for the product fix, so it lands with that fix, never alone.
- Trade-offs:
  - For: honest. A third behaviour (a future slice change, or 1.16 reverting) fails loudly, and every write and refusal stays asserted on both versions.
  - Against: on a host with only 1.16+, the SC-619 branch's real-Obsidian coverage for the 1.15 slice is gone. It survives only in jest, and in option B when an older asar is present.

**Option B (complement to A): run G-S112 against an older asar when one is present.**

- Measured to work: a `HOME` holding only `obsidian-1.15.1.asar` launches 1.15.1 with this host's installer, `/usr/bin/obsidian` → `/opt/Obsidian`, dpkg version 1.1.16.
- Cleaner than overriding HOME: a `DSE_LIFECYCLE_ASAR=<file or version>` env at 9410-9430 that picks which `~/.config/obsidian/obsidian-*.asar` is copied into the udd.
- Part 7 could then run twice where two asars exist. A missing older asar must be a visible "not run", never a pass.
- Trade-offs: depends on what the host holds. CI would have to download the asar; wdio-obsidian-service already caches `obsidian-app/obsidian-<v>.asar` for e2e (see Q6). It adds about 65 s per extra version.

**Option C (simpler, weaker): a two-model precondition.** Compute both expected parts from the fixture bytes in the harness (old rule content+1, new rule content+eol length), require the head to equal one of them, and log which. It is not "accept anything", but it does not tie the behaviour to the version, so a 1.16 host producing the old slice would pass unnoticed. I do not recommend it over A.

**Jest coverage.** `test/dom/framework/reading-mode-host-crlf-hover.test.ts` has 23 tests on the 1.15.1 slice model only. The model `hoverPart` at 63-82 uses `from = at + 1`. Coverage of the branch FIRING (CRLF saves, LF/CRLF refusal parity, the mixed note, the residual) is good. There is **no model of the 1.16 slice**, so jest cannot see the mixA regression: the test at 364-380 asserts mixA "saved" using only the 1.15 slice.

So losing real-Obsidian coverage of the branch on 1.16.1 is acceptable only if both of these hold:

- jest keeps the 1.15 model and gains a `hoverPart116`, with the CRLF suite (at least the save, mixed and refusal-parity tests) parameterised over both models;
- option B (or a pinned-old-asar run) is available somewhere.

e2e pins 1.14.4, but no e2e spec covers a CRLF heading hover. I grepped `e2e/specs`: CRLF appears only in AUTH-I20, the insert command.

**Product fix candidates (not measured).**

- **P1 (preferred), alignment instead of prefix.** When the branch condition holds, try the part as-is first, and drop the LF only if the as-is lines fail the every-line compare. Both readings cannot align while a fence is in the part: that would need every compared line to equal its neighbour. This handles 1.15 (stray LF), 1.16 (no stray LF) and mixA on both, with no version check. It probably also removes the documented "CRLF note converted to LF while open" residual on 1.16, but that is not measured.
- **P2, a version gate.** `requireApiVersion('1.16.0')` skips the branch on 1.16+. It fixes mixA on 1.16+ (mixA already saves on <1.16) and is simple. But it couples the plugin to Obsidian's internal slice by version number, so an Obsidian that reverts the slice, or changes it again, breaks it silently.

**Every file and line that states the old assumption and would change:**

- `visual-harness/obsidian-lifecycle.mjs`:
  - 217-223 (G-S112 header: "Obsidian cuts such a preview's part from ONE character after the heading line's content…");
  - 710-736 (fixtures: add the mixA note);
  - 9017-9018 (scenario comment);
  - 9031-9039 (cells: add (h));
  - 9069-9071 (the precondition);
  - 9467 / 9483-9485 (expose the version);
  - 9410-9430 (option B asar choice; also the lexicographic `.sort()` at 9411, see Follow-ups).
- `src/framework/host/ReadingModeBlockHost.ts`: 1125-1131 (the SC-619 comment "measured, 1.15.1", and the condition at 1129), for the product fix.
- `test/dom/framework/reading-mode-host-crlf-hover.test.ts`: 1-10 (header "Measured (SC-619 r1, Obsidian 1.15.1)…"), 63-82 (`hoverPart` and its doc comment), 190-200 (the model test), 364-380 (the mixed test); plus a new 1.16 model.
- `.claude/skills/dse-verify/SKILL.md` in the worktree superproject:
  - 509 ("A CRLF heading hover (SC-619, measured in Obsidian 1.15.1)…", the residual text);
  - 512 ("Heading hover shape … in a CRLF note the part starts with a stray `\n` … `lineStart` is 2");
  - 35 (lifecycle count, 64/64);
  - the CURRENT block, about 1564 ("63/64 (G-S112 = SC-719)").
- `CHANGELOG.md:385` (the SC-619 entry is history; leave it, and add an Unreleased entry for the fix).
- `docs/handoffs/HANDOFF.md` (G-S112 / SC-719 mentions).

## Q6. Facts for a later CI ticket (report only)

1. **Which Obsidian lifecycle launches.**
   - The binary is `DSE_LIFECYCLE_BIN ?? '/usr/bin/obsidian'` (`visual-harness/obsidian-lifecycle.mjs:256`). On this host that is `/opt/Obsidian`, installer 1.1.16.
   - The app is the **last of `~/.config/obsidian/obsidian-*.asar` after a plain lexicographic `.sort()`** (9410-9412), copied into the run's user-data-dir (9430).
   - Nothing pins it: it follows Obsidian's self-update. Per the dse-verify CURRENT notes it moved to 1.16.1 on 2026-12-09. `HOME` is the only override; no env var picks the asar.
2. **Which Obsidian `npm run e2e` uses.** It is pinned to app 1.14.4 plus installer 1.14.4 by default: `const PINNED = '1.14.4'` at `e2e/run.mjs:48`, `resolveObsidian` at 206-207. It passes `DSE_E2E_APP_VERSION` / `DSE_E2E_INSTALLER_VERSION` to `e2e/wdio.conf.mts:15-16,29-31`, and `wdio-obsidian-service` 3.3.0 (`package.json:76`) downloads and caches it. CI reads the same `PINNED` (`.github/workflows/plugin-ci.yml:148-186`), which caches `obsidian-app/obsidian-<v>.asar`. `--obsidian=installed` uses `/usr/bin/obsidian` and the newest asar by a real semver compare (run.mjs:210-213). So **lifecycle (newest local, 1.16.1 here) and e2e (1.14.4) run different Obsidians**, and e2e's 1.14.4 almost certainly has the old slice; that is not measured.
3. **Host dependencies of lifecycle.**
   - Xvfb: `XVFB_BIN`, else PATH, else `draw-steel-elements/.devbox/nix/profile/default/bin/Xvfb` (825-833). It starts its own display in `:160-:199` (835-856).
   - An installed Obsidian at `/usr/bin/obsidian` (or `DSE_LIFECYCLE_BIN`).
   - At least one `~/.config/obsidian/obsidian-*.asar`; it fails without one (9412).
   - `bash` and `tar` (the vault copy at 9415), plus a free CDP port (`DSE_LIFECYCLE_PORT`, default ephemeral).
   - No network use by the harness itself. Whether Obsidian tries to self-update during a run: not measured.
   - Runtime: about 65 s for part 7's G-S112 alone, including start-up.
4. **Other lifecycle comments tied to a specific Obsidian version** (from a clean copy, `r1-lifecycle-clean.mjs`; not run):
   - 22 (G-S6g, 1.14.2);
   - 481 (the SC-479 fixture comment, 1.15.0);
   - 2705 (G-S6u, 1.14.4 lineEnd = last line);
   - 2978 (G-S5, 1.14.2);
   - 3098 (G-S6f, 1.14.2);
   - 3209 and 3212 (G-S6i, 1.14.4);
   - 3529 (G-S10, 1.14.4);
   - 3971 (G-S14, 1.14.4);
   - 4579 (G-S45, `contain: paint` since 1.15.0);
   - 5557 (G-S54, 1.15.0);
   - 7999 (G-S59, "runs the newest installed Obsidian (1.15.0)");
   - 8727 (G-S96, app.js 1.15.1).

   G-S112's own header (217-223) states the slice with no version.

## Evidence index

All under `/tmp/claude-1000/s/064837149387/scratchpad/sc719-r1-investigate/`:

- **Scripts:** `r1-npmci.sh`, `r1-lc.sh`, `r1-lc2.sh`, `r1-lc3.sh`, `r1-rebuild.sh`, `r1-analyze.py`, `r1-analyze-gs112.py`, `r1-asar-extract.py`.
- **Probe source:** `r1-probe-fixtures.js.txt`, `r1-probe-scenario.js.txt`; the full temporary diff is in `r1-probe.diff`.
- **Logs:**
  - `r1-npmci.log`, `r1-rebuild.log`;
  - `r1-lc-116-build.log`, `r1-lc-116-nobuild.log`, `r1-lc-115-nobuild.log`;
  - `r1-lc-gs112raw116.log`, `r1-lc-gs112raw115.log`;
  - `r1-lc-probe116.log`, `r1-lc-probe115.log`;
  - `r1-lc2-mix116.log`, `r1-lc2-mix115.log`;
  - `r1-lc3-nobranch116.log`, `r1-lc3-nobranch115.log`.
- **Analyses:** `r1-gs112-analysis.txt`, `r1-probe-analysis.txt`, `r1-probe-analysis-mixed-and-nobranch.txt`, `r1-asar-slice-diff.txt`.
- **Screenshots:** `r1-G-S112-FAIL-116-build.png`, `r1-G-S112-FAIL-116-nobuild.png`, `r1-G-S112-FAIL-116-raw.png`.
- **Extracted app.js:** `asar115/app.js`, `asar116/app.js`. **Pin home:** `home115/`. **Clean harness copy:** `r1-lifecycle-clean.mjs`.
