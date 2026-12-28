# gh359 r3: rebase, two more CHANGELOG entries, review findings
Same rules as `gh359-r1-brief-implement.md`. Read D11, D12 and later in `gh359-decisions.md`.
1. `git -C <worktree dse> fetch origin`, then `rebase 28e575db`. No conflict is expected.
2. In `CHANGELOG.md`, after the `[FEATURE]` #238 entry and before the #269 entry, add exactly:

```markdown
- [FIX] **Montage: Enter works in the Add a hero and Set limits windows** (#236).
  Before: pressing Enter in the hero name or a limit field did nothing.
  Now: it adds the hero, or saves the limits, like the window's main button. With a blank name, or one already on the board, it still does nothing.

- [FIX] **The − and + in the Recoveries popover are easy to read in the Steel theme** (#211).
  Before: the signs were nearly the same shade as the metal buttons.
  Now: they are dark on light metal in dark mode, and light on dark metal in light mode.
```

   Commit: `docs(changelog): entries for Enter in the montage windows and the Recoveries popover (#236, #211)`. No entry for #206 (D11).
3. The review findings listed in the message that sent you here.
4. Gates on the final head: tsc, lint, lint:review, jest, build. Measure `main.js`/`styles.css` sha256 at `28e575db` too; they must equal the head's. jest base is reported as 16805 passed / 2 skipped at `28e575db`, so expect 16814 / 2 plus any test you add.
Run the gates as separate foreground calls under 170 s each (jest alone), so none is moved to the background.
Append an "r3" section to `gh359-r1-implement.md`, refresh its summary, and return raw facts.

## Review findings to fix (one commit after the CHANGELOG one: `chore(release): review fixes for prep_release and the release steps (#359)`)
Findings and tested fixes are in `gh359-r2-review.md`; read M1 and L1 to L3 there.
- M1 `test/unit/build/checkVersions.test.ts`: red on a correct release that raises `minAppVersion`. Use the reviewer's snippet. Prove it with a temporary `minAppVersion` 1.14.0 in a throwaway clone.
- L1 `.repo-docs/conventions.md:22`: say LF.
- L2 `justfile`: pass `--ignore-scripts=false` to `npm version`. Prove with `ignore-scripts=true` set in a throwaway clone.
- L3 `.repo-docs/ci-cd.md` rc steps: add `jq -r .version rc/manifest.json   # prints <x.y.z-rc.N>` between the `jq` write and `gh release create`; the title becomes `--title "<x.y.z-rc.N> (beta, BRAT only)"`.
- Info, folded: "Publish it" step 4 also checks that `gh api repos/SteelCompendium/draw-steel-elements/releases/latest --jq .tag_name` prints `<version>`.
Nothing else from the review is in scope.
