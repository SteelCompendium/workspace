# SC-765 round 1: implementer report

**Status: DONE.** Not pushed, no pointer bump, nothing committed in v2.
- steel-etl `ec86f60` (parent 0c6b329 = origin/main); superproject `ce8461cc` (on origin/main fd06a2b4).
- The Rivals page now lists the Rival Malice card after the group text, above `## 1st Echelon`.
- v2/docs: 1 of 7334 files differs (`Browse/monster/rival/index.md`, +8/-0). data: 0 differences in 37336 files.
- `go build`, `go vet` exit 0; `gofmt -l` empty (base empty); `go test ./...` 8/8 packages ok; gen 0 WARN, site 0 WARN.
- New test fails on the unfixed 0c6b329 code (each of the 3 hrefs appears 0 times).
- Screenshot: `sc765-rivals-after.png`; clicking the card opens the Rival Malice page.

## Change

`internal/site/bestiary_cards.go`, `buildMonsterGroupContent`: the echelon early-return path is gone.
Every group lists its own featureblocks, statblocks and non-echelon folders, then the echelon sections
(through SC-345's `echelonSectionHeading`). Doc comment updated. Test
`TestMonsterGroupContent_EchelonWithOwnFiles`; one sentence in `docs/site-builder.md`; one CHANGELOG bullet.

## Base moves and conflicts

1. Started on d677241 / bcd7645b. After the owner's message, rebased onto 0c6b329 (SC-345). Three conflicts:
   - `bestiary_cards.go`: kept the no-early-return body, and used `echelonSectionHeading(ech)` in the loop
     (git's auto-merge of that loop would have left the literal `"## " + dirToTitle(ech)`).
   - `bestiary_cards_test.go`: kept both sides' tests, closed SC-345's last function before mine.
   - `docs/site-builder.md`: kept both sentences.
2. CHANGELOG.md conflict: kept both bullets, SC-765 first.
3. origin/main of the superproject moved again during the work (SC-745, fd06a2b4: ledger files and a
   draw-steel-elements pin bump). Rebased again with no conflict and fast-forwarded draw-steel-elements to
   1ca93051. steel-etl and CHANGELOG.md were untouched by it, so builds and gates were not rerun.

All submodules except steel-etl are at origin/main's pins, on branch `sc765-rival-malice-card`, clean.
`git status` in steel-etl, v2 and the org site: clean. Superproject shows only ` M steel-etl`.

## Page checks (AFTER build, on the rebased tip)

Rivals: group text (lines 9-81), `---`, Malice card (84-91), `## 1st Echelon` (92), prose, cards (114),
then 2nd, 3rd, 4th. The diff removes no line. Card href `rival-malice-level-1-malice-features/` resolves
to an existing .md and built page. Demon, undead and war-dog pages are identical to BEFORE, with prose under
each echelon heading. Echelon sub-pages are unchanged.

## Notes

- The org restore command alone leaves 12 untracked files that `gen` creates under
  `docs/api/v1/resolve/mcdm.heroes.v1/feature.conduit.level-4/` (the committed org API is older than
  steel-etl). Removed with `git clean -fdq --` limited to that directory.
- Screenshot uses the fallback font (licensed fonts not fetched). mkdocs exit 0 in 261 s, 0 WARNING lines.
- Playwright was loaded read-only from the main checkout's `draw-steel-elements/node_modules`.
- One stale-base mkdocs build of mine was stopped by PID when the base moved.
- `W/data` holds the AFTER output (ignored by git).

## Evidence

Ledger folder `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc765-rival-malice-card/`:
- `sc765-rival-index.diff` (BEFORE 0c6b329 vs AFTER ec86f60)
- `sc765-rivals-after.png`
- `sc765-on-sc345-resolved.patch` (made before the rebase instruction; same diff as ec86f60, can be ignored)

Scratch `/tmp/claude-1000/s/281410877227/scratchpad/sc765-impl-r1/`:
- BEFORE `base0c/v2/docs`, `base0c/data`; AFTER `after2/v2-docs`, `after2/data`
  (`before/` and `after/` are the superseded d677241 pair)
- `final/gate-test.log`, `final/test-oldcode-0c6b329.log`, `final/mkdocs-final.log`, `after2-gen.log`,
  `after2-site.log`

## Drive-by fixes

None.

## Follow-ups

- Pre-existing, seen in the screenshot: the sidebar says "Rival" while the page title is "Rivals" (the nav
  title comes from the folder name).
