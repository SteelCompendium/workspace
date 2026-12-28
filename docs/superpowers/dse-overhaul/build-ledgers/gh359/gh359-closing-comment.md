`just release` is gone, and `just prep_release <version>` now writes all four version files: `package.json`, `package-lock.json`, `manifest.json` and `versions.json`. On `develop` since `<landed sha>`.

- `prep_release` only edits files. It commits, tags, pushes and publishes nothing. It refuses anything but `x.y.z`, and a version that is not higher than the current one.
- A new test fails when the four files disagree.
- `npm version` no longer commits or tags in this repo.
- `.repo-docs/ci-cd.md` describes how a release and a release candidate are really made.
- `.editorconfig` says `lf`.
