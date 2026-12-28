# gh359 decisions (GitHub draw-steel-elements#359 + CHANGELOG prep for 7.1.0)

Worktree: `/home/scott/code/steelCompendium/worktrees/gh359/draw-steel-elements`, branch `gh359`, head `f70afc0b`, base develop `28e575db` (first cut from `58b9c13a`).

## Rulings
- Scott, 2026-12-27, in-session, verbatim: "lets get ready for a 7.1.0 rc release. Update the changelog in preparation; handle #359 - implement or whatever is needed; then cut the rc release."
- Dispatcher, 2026-12-27: this effort does the first two only. Never tag, release, publish, push or run a release recipe against the real repo. CHANGELOG header stays `## Unreleased`; no version file is bumped.

## Owner calls (veto points)
- D1: `just release` is removed, and the `release` script in `devbox.json` with it. It built, committed `git add .`, pushed and published a Latest release from whatever was checked out, with one command. Every 7.x release used the five-step procedure instead.
- D2: `just prep_release <version>` stays, and edits files only: it runs `npm version <version> --no-git-tag-version` (package.json, package-lock.json, and through `version-bump.mjs` manifest.json and versions.json). It never commits, pushes, tags or publishes.
- D3: it refuses anything but `x.y.z`, and a version not higher than the current one. An rc version is never committed; it goes only into the uploaded manifest copy.
- D4: `scripts/check-versions.mjs` checks that the four files agree; the recipe runs it at the end and jest runs it on the repo, so a hand-made bump that forgets a file turns `test` red.
- D5: `.repo-docs/ci-cd.md` "Release Process" describes the procedure really used (release first, then `main`), and the rc one.
- D6: `.editorconfig` says `lf` (the issue asks; every text file is LF).
- D7: no CHANGELOG entry for #359 (nothing a plugin user sees). #364 none (test-only). #370, #266, #251 have none on purpose: behind `experimental`.
- D8: the #329 entry is `[FEATURE]`, first in Unreleased; then #269, #270, #278.
- D9 (r1 follow-up, folded): the `git add` leaves the package.json `version` script. After `prep_release` two of the four files were staged, so a plain `git commit` would have recorded a half bump. With it, `.npmrc` gets `git-tag-version=false`, so a bare `npm version` can no longer commit and create a tag.
- D10 (r1 follow-up, folded): README "Release" keeps the screenshot step and points to `.repo-docs/ci-cd.md` for the rest.
- Dispatcher, 2026-12-27, verbatim: "dse `develop` moved to `28e575db`: PRs #382 (`5cc328c0`), #383 (`fb40227f`) and #384 (`28e575db`) are merged. Rebase onto it and add their CHANGELOG entries and rc-notes lines. The PR reviewer proposed these (adjust to the file's style)". On #384 it says: "for your call (record it as a veto point)": the Edit form is behind `experimental`, but 7.0.4 has an Edit form entry (#296).
- D11: #384 (#206) gets no CHANGELOG entry and no rc-notes line. The Edit form is behind `experimental`, and the plugin's AGENTS.md (SC-407) says the CHANGELOG describes only the shipped set and names the form editor. #296 (7.0.4) and #287 broke that rule; #370, #266 and #251 kept it. Veto = paste the reviewer's entry back in.
- D12: #382 and #383 entries go in as proposed, plus one sentence in #236's "Now" (a blank or taken name).
- r2 review rulings: M1, L1, L2, L3 folded into r3; L3's title suffix "(beta, BRAT only)" goes into the documented rc command. L4 fixed in the notes by the owner. Info "Publish it step 4 does not check Latest": folded. Dropped: regex mutants (the recipe's own regex covers them); dirty tree accepted (it edits files only; the commit is made by hand); an environment variable beating `.npmrc` (deliberate act).
- CI: run 52223180923 (`5cc328c0`, #382) red on e2e NEGO-O22 only; first red in the last 40 runs, green on `fb40227f`; pinned sidebar only, not shipped. Issue filed (tooling).
- r4 re-review: APPROVE on `f70afc0b`. I1 (bare `npm version` with `ignore-scripts=true` writes two files) dropped: the check in jest catches it, and the recipe covers it. I2 dropped: wording is fine.
- 2026-12-27: landed as `f70afc0b` (workspace `0dd5c797`); closing comment posted, #359 closed.
