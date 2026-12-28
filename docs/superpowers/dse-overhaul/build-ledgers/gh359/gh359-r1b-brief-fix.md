# gh359 r1b: one more commit, before review
Same rules as `gh359-r1-brief-implement.md`. Read D9 and D10 in `gh359-decisions.md`. One commit on top of `a6bf36f2`: `chore(release): npm version stages and tags nothing; the README points to the release steps (#359)`.
1. `package.json`: the `version` script becomes `node version-bump.mjs`. `.npmrc`: add `git-tag-version=false` on its own line (the file has no final newline now; end it with one). Fix `version-bump.mjs`'s header comment if it is now wrong ("before committing").
2. `.repo-docs/ci-cd.md` step 1: with the setting, the command without just is `npm version <version>`; say that `.npmrc` turns off npm's own commit and tag, and drop the sentence about staging. In "Release candidates", replace "once reached every user" with "once reached real users through Obsidian's updater". The recipe keeps its explicit `--no-git-tag-version`.
3. `README.md` "### Release": keep the first sentence and the docs-shots bullet; replace the other bullets with one pointing to `.repo-docs/ci-cd.md#release-process`.
4. Proof in a fresh throwaway clone (scratch bare origin, stub `gh`): `just prep_release 7.1.0` leaves all four files modified and nothing staged, no commit, no tag; and a bare `npm version 7.1.0` on a clean tree writes the same four files with no commit and no tag.
5. Gates on the new head: tsc, lint, lint:review, jest (16801 passed / 2 skipped), and `npm run build` hashes equal to r1's.
Append a "r1b" section to `gh359-r1-implement.md` and refresh its summary. Return raw facts.
