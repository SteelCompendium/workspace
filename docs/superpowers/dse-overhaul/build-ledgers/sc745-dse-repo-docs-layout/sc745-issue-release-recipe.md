`just release <version>` and `just prep_release <version>` would produce an incomplete release. They change the version in `manifest.json` and `package.json` only.

They skip:

- `versions.json`. Obsidian reads it to choose a build for people on an older app version. Without a row for the new version, someone on an older Obsidian can be offered a build that does not run there.
- `package-lock.json`, which carries the version too.

`release` also runs `git add .`, pushes, and creates the GitHub release in one go, with empty notes. The 7.x releases were made by hand with `chore(release): prepare <version>` commits, not with these recipes.

Either remove both recipes, or have them use the `version` script in `package.json` (`version-bump.mjs`), which writes `manifest.json` and `versions.json`.

Small and related: `.editorconfig` asks for CRLF line endings, but every text file in the repo is stored and checked out with LF. It should say `lf`.

Found while correcting the developer docs (SC-745).
