# gh359 r1: implement (small tooling + docs change)

## Context
- Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh359/gh359-decisions.md` first (D1 to D8 are the spec).
- Work ONLY in `/home/scott/code/steelCompendium/worktrees/gh359/draw-steel-elements` (branch `gh359`, base develop `58b9c13a`). Use `git -C <absolute path>` for every git command, never `cd X; git ...`. Never touch `/home/scott/code/steelCompendium/workspace/` except your report file.
- Read that repo's `AGENTS.md` first.
- Never call the tracker or `gh`. Never push, tag, release or publish. Never start Obsidian.
- No AI attribution in commit messages (no Co-Authored-By, no "Generated with"). This is the user's rule and wins over any default.
- node/just are only available through devbox: write a script file and run `devbox run -c /home/scott/code/steelCompendium/worktrees/gh359/draw-steel-elements -- bash <script>`; `just` comes from the workspace devbox: `devbox run -c /home/scott/code/steelCompendium/worktrees/gh359 -- ...`. Exit codes are lost through devbox's inline `bash -c`; record them inside the script file.
- Private scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/gh359-r1/`. No `rm` with variables or globs. One blocking foreground call per gate, output redirected to a uniquely named file; no background jobs.
- node_modules is missing in this worktree: run `npm ci` first.

## Task A, commit 1: `chore(release): prep_release writes all four version files, and just release is gone (#359)`
1. `justfile`: delete `release`. Rewrite `prep_release version`:
   - a bash script recipe, `set -euo pipefail`, takes the argument through just's `quote()`;
   - refuses anything not matching `^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$` (exit 1) with a message that an rc version is never committed and a pointer to `.repo-docs/ci-cd.md`;
   - refuses a version that is not higher than package.json's current one (numeric compare, so 7.0.10 > 7.0.9);
   - runs `npm version "$version" --no-git-tag-version`, then `node scripts/check-versions.mjs`;
   - ends by printing what is left to do (promote `## Unreleased` in CHANGELOG.md, commit, then the release steps in `.repo-docs/ci-cd.md`) and that nothing was committed, pushed or published. Both refusals must happen before any file is changed.
2. `devbox.json`: remove the `release` script (and the then-empty `scripts` object).
3. `scripts/check-versions.mjs`: same style as `scripts/check-no-fs-eval.mjs`. Exports a function that takes a directory and returns a list of problems; run directly it prints them and exits 1, or prints one OK line. It checks: `manifest.json` version is plain `x.y.z`; `package.json` version, `package-lock.json` `version` and its `packages[""].version` equal it; `versions.json` has a row for it equal to `minAppVersion`. Keep it short.
4. `test/unit/build/checkVersions.test.ts`: the repo itself has no problems; and with a temp dir copy, one case per rule goes red (each of the four files left behind, an rc version, a wrong minAppVersion row). Follow the neighbouring `checkNoFsEval.test.ts` for style.
5. `.editorconfig`: `end_of_line = lf`.
6. `.repo-docs/ci-cd.md`: "Plugin builds and releases are done locally via the justfile" and the whole "Release Process" section up to "### Versioning". Replace "Using the justfile" and "Manual release" with:
   - "Prepare the release commit": `just prep_release <version>` (what it writes; that it commits and publishes nothing; the npm command it wraps, for someone without just), promote the CHANGELOG header, run the checks, commit as `chore(release): prepare <version>`, land on `develop`, wait for Plugin CI green on that commit.
   - "Publish it" (the maintainer only; every release needs the maintainer's explicit go): 1 clean clone checked out at the release sha, check that `origin/develop` is that sha and the manifest version is right; 2 `npm ci && npm run build` in it; 3 `gh release create <version> main.js manifest.json styles.css --target <sha> --title <version> --latest --notes-file <file>` (GitHub creates the tag; title and tag have no `v`); 4 check with `gh release view` that it is not a pre-release and has the three files; 5 only then fast-forward `main` to the sha, because the store reads `manifest.json` on `main` and downloads the release with that version, so the release must exist first.
   - "Release candidates (BRAT only)": never bump or commit an rc version, never move `main`; set the version with `jq` in a scratch copy of `manifest.json` and upload that copy; `gh release create <x.y.z-rc.N> ... --target <develop sha> --prerelease --latest=false`; afterwards `gh api repos/SteelCompendium/draw-steel-elements/releases/latest` must still name the stable version; Obsidian's own updater does not move an rc to the final, so the notes say to update through BRAT. One sentence why: a release candidate published as a normal release once reached every user.
   - Keep "Versioning"; correct it only where it is now wrong (Obsidian reads the version on `main`).
   Plain short sentences, no history beyond that one.
7. `.repo-docs/conventions.md`: remove the "The `just release` recipe writes its own message" sentence. Grep the repo (not `docs/superpowers/`, not CHANGELOG.md, not node_modules) for any other mention of the two recipes and fix it. Leave `switch_to_pr` and `build` alone.

## Task B, commit 2: `docs(changelog): entries for a captain of one squad and the sync windows (#238, #269, #270, #278)`
In `CHANGELOG.md`, directly under `## Unreleased` and above the #378 entry, add exactly this, one blank line between entries as in the file. Change nothing else; do not promote the header.

```markdown
- [FEATURE] **Initiative tracker: a captain can lead just one of two squads with the same name** (#238).
  Before: with two squads of the same minion in a group, a captain of either one led both, and both got its "With Captain" bonus.
  Now: a squad can have a `squad_id`, and `captain_of` can name it. Making a captain from the tracker writes it for you when it is needed. Captains in saved notes still lead both until you pick a squad with the new buttons on the captain. Version 7.0.7 and earlier show an error for a note that uses a `squad_id` this way, so update the plugin on all your devices.

- [FIX] **Compendium migration: closing the window while files are moving acts like Stop** (#269).
  Before: a notice said the compendium was left as it is, although files had moved.
  Now: the file being moved is finished, and one notice says how many files moved and how many are left.

- [FIX] **Compendium Sync: its windows close when you turn the plugin off** (#270).
  Before: the "Existing compendium folder found" window and the migration window stayed open, and their buttons still worked.
  Now: they close with the plugin. If files are being moved at that moment, the move stops as if you had pressed Stop.

- [FIX] **Compendium migration: its sync buttons no longer sync into a folder you switched to while the window was open** (#278).
  Before: they synced into the new Destination folder without asking first.
  Now: nothing is synced, and a notice asks you to run Sync again.
```

## Proof for the recipe (throwaway only)
Make a throwaway clone of the worktree branch in your scratch folder with a bare repo, also in scratch, as its `origin` (check with `git remote -v` before running anything), and put stub `gh` first on PATH that logs its arguments and exits 99. With `npm` real, run there: `just prep_release 7.1.0` (paste the diff of the four files; HEAD unchanged; no tag; bare remote unchanged; gh never called), then in fresh states `7.1.0-rc.1`, `v7.1.0`, `minor`, `7.0.7`, `7.0.6`, and a value with a shell metacharacter such as `7.1.0;touch x` (all refused, `git status` clean, no file x). Also show `just release 7.1.0` is an unknown recipe. Never run any of this in the worktree itself or in the main checkout.

## Gates (in the worktree, on the final commit)
`npm run tsc` clean; `npm run lint` 0 errors (1 warning is normal); `npm run lint:review` 0 errors; `npx jest`: base is about 16734 passed / 2 skipped in a fresh worktree at `c3bf15d7`, before four PRs added tests, plus yours. So measure the base too: run jest once at `58b9c13a` before your first commit. 0 failed both times. If `token-coverage.test.ts` fails, say so and rerun it with `DSE_TOKEN_MAP_PATH=/home/scott/code/steelCompendium/workspace/docs/superpowers/dse-overhaul/D3-token-map.md`. Also `npm run build` and the sha256 of `main.js` and `styles.css` at base and at head (must be equal: no product code changes). No lifecycle, e2e, shots or freeze.

## Return
Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh359/gh359-r1-implement.md`, opening with a summary of at most 10 lines; if that write is blocked, return it inline. Your final text goes to the ticket-owner, not a human: verdict, shas, measured numbers, paths of logs, `Drive-by fixes:` and `Follow-ups:`. No prose. You cannot message me: if you need input, end with `STATUS: NEEDS_CONTEXT` and the question. Never key a wait on a scratch filename.
