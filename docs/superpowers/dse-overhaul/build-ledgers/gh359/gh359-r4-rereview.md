# gh359 r4: scoped re-review of the r3 delta, head `f70afc0bacdb81e9f67093723236c83f86370e85`

- Verdict: APPROVE. 0 critical, 0 high, 0 medium, 0 low, 3 info. Ready to land; notes ready to publish.
- (1) Range-diff: all three commits `=` (unchanged). Base is `28e575db`, still `origin/develop`.
- (2) M1, L1, L2, L3 and the "Latest" check are fixed; nothing else broke. `prep_release 7.1.0` writes the four files, nothing staged, no commit, no tag.
- (3) #236 and #211 entries match the code. D11 agrees with `AGENTS.md:182-184` and with the code's gating.
- (4) rc notes: 27 bullets for 27 `## Unreleased` entries, one to one.
- (5) `git diff --stat 28e575db..HEAD`: 13 files, no product file.
- Run here: `checkVersions.test.ts` only, 9/9. The rest of the battery is the author's report, not rerun.

## 1. Range-diff
`8a3c4869 = 9c28b541`, `a6bf36f2 = 0c1666af`, `75515517 = 61ae2e0a`. No AI attribution in the five commits.

## 2. Fixes (throwaway clones, scratch bare origin, stub `gh`)
| check | result |
|---|---|
| `just prep_release 7.1.0` | rc 0; four files ` M`, 0 staged, HEAD same, tags 59 to 59 |
| same, `npm_config_ignore_scripts=true` (L2) | rc 0; diff identical |
| same, `ignore-scripts=true` in the user npmrc (L2) | rc 0; diff identical |
| `7.1.0-rc.1`, `7.0.7`, `7.1.0;touch x` | rc 1, tree clean |
| `just release 7.1.0` | rc 1, unknown recipe |
| M1: `checkVersions.test.ts` on HEAD | 9 passed |
| M1: with `minAppVersion` 1.14.0 and `npm version 7.1.0` | check OK, 9 passed |
| L1: `.repo-docs/conventions.md:22` | says LF |
| L3: rc steps run literally with stub `gh` | `jq -r` prints `7.1.0-rc.1`; the title arrives as one argument, `7.1.0-rc.1 (beta, BRAT only)` |

The `prep_release` and refusal runs never called `gh` and left the scratch origin's refs unchanged.

ci-cd.md read literally:
- Release: clean clone, sha and version checks, build, `gh release create ... --latest`, then pre-release / assets / `releases/latest`, and only then `main`.
- Rc: `--prerelease --latest=false`, version only in the uploaded copy, `main` never moved, `releases/latest` must still print the stable version.
- Neither path puts an rc in front of store users or moves `main` early. No false statement found.

## 3. CHANGELOG
- #236 (`5cc328c0`, `src/elements/montage/ConfigModals.ts`): Enter in the name field and in both limit fields runs the same function as the main button. A blank or taken name returns without adding. Before, there was no key handler. Entry correct.
- #211 (`fb40227f`, `styles-source.css`): only the Steel rule changed, to `--dse-surface`. Dark mode: `#1a1e21` on light metal. Light mode: `#f6f8f8` on dark metal. Entry correct. Contrast computed at the gradient's middle stop: dark 1.59 to 7.64, light 2.75 to 4.65.
- D11: `AGENTS.md:182-184` says the CHANGELOG describes only the shipped set and names the form editor. In code, the pencil needs the `authoringControls` pref, which does not exist while `experimental` is off; the other caller is the deferred `ds-hero`. No #206 entry is right. #296 and #287 are the two earlier entries that name the form, as D11 says.
- Header still `## Unreleased`; the diff only adds lines (+24).

## 4. rc notes
- The issue ids of the bullets equal those of the changelog entries; the only difference is SC-740, whose bullet carries no id (it is there: "A roll line that ends in two numbers or a minus").
- L4 fixed ("Stamina and rolls"). No #206 line.
- Credits right: #382 and #383 are by LegendaryGatz, as are the four earlier ones.
- Latest is still 7.0.7, `main` is still `e3815d85`, and no `7.1.0*` tag exists. The two `blob/7.1.0-rc.1/` links work only once the tag exists.

## 5. Product files
None under `src/`, `main.ts`, `styles-source.css`, `e2e/`, `visual-harness/`, `docs/`.

## Info (no change needed)
- I1: with `ignore-scripts=true`, the bare `npm version <version>` that ci-cd.md step 1 gives for people without `just` still writes only `package.json` and the lockfile. Confirmed; `check-versions` then exits 1, and jest in step 3 would go red. Already in the author's follow-ups. Optional: add `--ignore-scripts=false` to that command.
- I2: #211's "nearly the same shade" fits dark mode (1.59) better than light mode (2.75).
- I3: the header of `gh359-decisions.md` still gives base `58b9c13a`; it is now `28e575db`.

## State
Worktree clean before and after, HEAD `f70afc0b`. Nothing pushed, tagged, released or published; `gh` used for reads only.
Log and script: `/tmp/claude-1000/s/281410877227/scratchpad/gh359-r2/r4.log`, `/tmp/claude-1000/s/281410877227/scratchpad/gh359-r2/r4.sh`.
