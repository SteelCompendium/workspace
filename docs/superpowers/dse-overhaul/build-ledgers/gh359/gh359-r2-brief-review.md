# gh359 r2: independent review (small tooling + docs change)

Read `gh359-decisions.md` (D1 to D8), `gh359-r1-brief-implement.md` (the spec) and `gh359-r1-implement.md` in `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh359/`.
Review `58b9c13a..HEAD` in `/home/scott/code/steelCompendium/worktrees/gh359/draw-steel-elements` (branch `gh359`). Read-only there: you change nothing, commit nothing.

Rules: never push, tag, release or publish; never call `gh` for a write, and never run a recipe outside a throwaway clone whose `origin` is a bare repo in your own scratch folder and with a stub `gh` first on PATH (check `git remote -v` first). Read-only `gh` (`release view`, `pr view`, `issue view`) is allowed only to check facts in the docs and notes. Use `git -C <abs path>`. Scratch: `/tmp/claude-1000/s/281410877227/scratchpad/gh359-r2/`. No `rm` with variables or globs. No background jobs. `node`/`npm`/`just` come from devbox (`devbox run -c <abs path> -- bash <script file>`; record exit codes inside the script; `just` is in the workspace devbox `/home/scott/code/steelCompendium/worktrees/gh359`). Never start Obsidian. The main checkout's dirty `draw-steel-elements/demo-vault` is expected.

Execute, do not just read:
1. `prep_release` in a throwaway clone: 7.1.0 makes all four files right and formatted as the last hand-made release commits (`e3815d85`) did, with no commit, tag, push or gh call. Then attack it: rc, `v`, `minor`, equal, lower, 7.0.10 vs 7.0.9, empty, shell metacharacters, quotes, a dirty tree, run from a subfolder, `ignore-scripts=true` in npm config, node_modules missing. A refusal must leave the tree untouched.
2. Is there any path left (just, devbox, npm script, doc snippet) by which one command makes a real release? Does removing the devbox script leave a valid `devbox.json`?
3. `check-versions.mjs` and its tests: mutate each rule and see a test go red.
4. The "Release Process" docs against what was really done: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/pr-intake-2026-12-15/sc738-release-commands-7.0.2.sh` and `/home/scott/code/steelCompendium/workspace/docs/working-preferences.md` ("How a beta is shipped safely"). Would someone following the doc literally put an rc in front of store users, or move `main` before the release exists? Is anything stated that is false?
5. `CHANGELOG.md`: the four new entries against the code of `58b9c13a`, `f218ad59`, `0db6dcb8`; header still `## Unreleased`; every other line unchanged; the file's own format.
6. `gh359-rc-notes.md` in the ledger dir: every entry of `## Unreleased` is there once, nothing misstated, install/update lines right (compare with `gh release view 7.0.0-rc.5 -R SteelCompendium/draw-steel-elements`).
7. Rerun tsc, lint, lint:review and `npx jest` on HEAD; confirm no product file changed (`git diff --stat`), so that skipping lifecycle, e2e, shots and freeze is safe. Check whether any of those gates reads a changed file.

Write `gh359-r2-review.md` in the ledger dir, opening with a summary of at most 10 lines: verdict, then findings by severity with file:line, failure scenario and exact fix. Your final text goes to the ticket-owner: raw facts, no prose. If you need input, end with `STATUS: NEEDS_CONTEXT`.
