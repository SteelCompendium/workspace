# SC-345 round 2: small fixes and rebase

Same worktree, working rules and return contract as `sc345-r1-implementer-brief.md` in this folder. Rulings are in `sc345-decisions.md` ("Rulings on the review findings"). F1, F3 and F7 are out of scope.

1. Rebase first. `git -C W/steel-etl fetch origin`, then rebase on `origin/main` (8235c7b when written; SC-761, kit files only). For the superproject, merge `origin/main` (31fe3717 when written) into the branch. Expected conflicts: `CHANGELOG.md` (keep both sides' bullets) and the steel-etl pointer (use your rebased tip). Take main's version of every other submodule pin, and check those submodules out at their pins.
2. F2: in `TestMonsterParser_KeepsEchelonProse` (`internal/content/monster_test.go`), add a statblock and a featureblock as DIRECT children of the group section. The expected body does not change. Prove the test now catches it: with the condition in `monsterGroupBody` (`internal/content/monster.go`) temporarily replaced by `if false`, it must fail. Restore the condition.
3. F4: the comment on `bookEchelonHeadingRe` (`internal/site/bestiary_cards.go`) should say it assumes every heading ending in "-Nth Echelon" in a group's text is that group's echelon section.
4. F5: the comment on `monsterGroupBody` should say only DIRECT `monster-group` children are kept.
5. F6: `steel-etl/docs/site-builder.md` near line 376, "books' echelon sections" should say "groups'".

Comments and one test only; production behavior must not change.

Then rerun on the rebased tip: `go build ./...`, `go vet ./...`, `gofmt -l internal cmd` (9 files are listed on main already; none may be one you touched), `go test -count=1 ./...`, `validate --scc-stable`, then `gen --config pipeline.yaml --all` and `site --config ../v2/site.yaml`. On that build: `sc345-gap-measure.py` must report 0 blocks for `Read/bestiary/monsters.md`, and the four landings (`Browse/monster/{demon,rival,undead,war-dog}/index.md`) must be identical to the reviewed build in `/tmp/claude-1000/s/281410877227/scratchpad/sc345-r1-review/head/v2/docs/`. Explain any difference. No mkdocs build or search bench is needed if they are identical. Check that `sc345-v2.patch` still applies to the new v2 pin.

Restore generated files as before, including `git -C W/steelCompendium.github.io clean -fdq docs/api/v1`. Commit in steel-etl, then the pointer in the superproject, with no co-author or AI attribution lines. All trees must end clean. Do not push or land.

Append a "Round 2" section to `sc345-r1-implementer-report.md`. Return the shas, ahead/behind counts against both `origin/main`s, the gate numbers and anything unexpected.
