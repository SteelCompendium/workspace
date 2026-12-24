The plugin's developer docs now describe the code as it is today, not the Vue 3 version. An outside contributor who follows `CONTRIBUTING.md` into `.repo-docs/` gets a correct file tree and working steps for adding an element. The change is reviewed and ready to land. Nothing here needs you.

**What changed**

* `index.md` has the current stack and a file tree rebuilt from the real folders.
* `project.md` no longer mentions Vue, and no longer says there are no tests, no dice rolling and no Live Preview.
* The ticket named two files and suggested checking `architecture.md`. The same stale picture was in most of `.repo-docs/` and in one part of `AGENTS.md`, so I had all of those pages corrected.
* `development.md` has new steps for adding an element. The reviewer followed the code steps in a scratch copy, and the new element registered and drew.
* The manual release steps in `ci-cd.md` now include `versions.json` and `package-lock.json`, which they left out before.
* The dated decision records stay as they were written. Only their index table changed: it had five dead links.

**Filed on GitHub, not done here**

* [#358](https://github.com/SteelCompendium/draw-steel-elements/issues/358): old element code the plugin no longer needs, and the comments that still describe it.
* [#359](https://github.com/SteelCompendium/draw-steel-elements/issues/359): `just release` skips `versions.json`, so please don't use that recipe until it is fixed.

---

Mechanics:

* dse branch `sc745-dse-repo-docs-layout`: one commit, `1ca93051`, on develop `480d0381`. 11 Markdown files, no code.
* Gates at `1ca93051`: tsc clean; lint 0 errors / 1 warning; lint:review 0 errors / 42 warnings; build ok. `main.js` and `styles.css` have the same hashes as develop's, so the plugin itself is unchanged.
* jest: 15886 passed / 2 skipped at `12f21e31`. Not re-run for the last commit, which changed three Markdown files that no test reads.
* Lifecycle, e2e, shots, freeze and parity were not run locally. Plugin CI runs all of them on the pushed commit.
* Review: an independent review found 0 high / 9 medium / 12 low, and its re-check found 1 medium / 2 low. All are fixed. I checked the last three edits myself against the reviewer's text.
* The long older passages on save and redraw behaviour in `architecture.md` and `integration.md` were checked only for names that no longer exist, not sentence by sentence.
