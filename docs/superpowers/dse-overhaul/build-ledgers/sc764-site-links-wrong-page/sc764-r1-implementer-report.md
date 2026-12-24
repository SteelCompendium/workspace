# SC-764 round 1: implementer report

**DONE_WITH_CONCERNS.** Current: steel-etl `fa4403b` (on `3c507f1`), superproject `8988debf` (on `9b9da243`), see "Round 2". Nothing pushed.
Same-folder links are now written `./name.md`; the built site has 1,931 of them and all open the page in their own folder.
Concern: the built site had **10** wrong links, not 14. The other 4 are in frontmatter, which the plugin never sees.
Gates on `73eea8a` pass: build, vet, tests, gofmt (9, same as before), validate (2,980 sections), bench #1 98.2%.
Data output is unchanged. No v2 change, so no patch.
Found, not fixed: 1,703 broken internal links on 21 pages, the same set with and without this change.

## The change

- `steel-etl/internal/site/bare_links.go` (new): `dotSlashBareLinks` and `applyDotSlashLinks`, one pass over every `.md` under `docs_dir`.
- `build.go`: the pass runs after static content is copied, which is after the last step that writes page bodies. Card renderers (`cardHref`, `dirURL`, `rebaseLinks`) have already read the bare form by then. Changing `rewriteSectionLinks` instead would have turned card hrefs into `.././x/`.
- It skips frontmatter, raw HTML `href`s, `data-src` text, `#anchor` targets and anything containing a slash or `:`.
- Tests (`bare_links_test.go`): a table test of the function, and a `Build` test that no written page has a link matching the plugin's `AUTOLINK_RE`. With the call disabled the `Build` test fails on 4 links.
- One existing assertion now expects `./` (`TestBuildGroupByBookRewritesIntraBookLinks`).
- Docs: `steel-etl/docs/site-builder.md` (bullet and a per-file section), code comments, one `CHANGELOG.md` bullet. A search of the non-v2 docs found nothing else describing the old form.

## 10, not 14

A scan of the whole `.md` files finds 14 links the plugin would redirect on this machine. Four of them are in frontmatter (Devil Malice "devils" twice, Practical Magic "Hurl Element" twice). mkdocs strips frontmatter before the plugin runs, and those two pages show card HTML whose hrefs were already right (`../`, `../hurl-element/`). The CHANGELOG bullet therefore names neither.

The 10 real ones, all old target `/Read/heroes/`, are in `sc764-changed-targets.txt`: demons (twice), devils, draconians, Dragons, shambling mound, time raiders, trolls, undead, Mournlings.

Which links go wrong depends on the machine's directory order. 57 bare body links (8 filenames, 10 of them `index.md`) have a filename that exists in more than one folder, so those were the ones at risk. I did not check the live site.

## Comparison A: base `0c6b329` against `8326805` (same change, before the rebase)

Both built with gen, site and mkdocs, one after the other in the same place.

- Bare links whose target is not in their own folder, in the base: **0**. Nothing needed fixing at the source.
- Docs source: 7,334 files in each, 232 changed, 1,170 lines, **1,931 links** given `./` (Browse 1,751, Read 180). Lines differing in any other way: 0. No bare link had an anchor.
- Data: 37,336 files, no difference. API: only the `generated` timestamp in `index.json` and `scc.json`.
- HTML: 6,703 pages, **427,357 links** compared, 10 targets changed, 8 pages differ and only in `href` values. Non-HTML files identical.
- Bare links followed into the built page: base 1,921 right and 10 wrong; new **1,931 right, 0 wrong**. Own-folder page missing: 0.
- Internal links with a missing target: 1,703 in both, the same set.
- mkdocs warnings: 0 and 0, logs identical apart from the build time.
- Search index: identical (9,950 entries).

## Comparison B: base `ec86f60` (SC-765) against `73eea8a` (rebased tip)

The rebase was clean in steel-etl. In `CHANGELOG.md` the one conflict was two new bullets; both are kept.

- Docs source: 232 files, 1,170 lines, 1,931 links given `./`, 0 other differences. Data: 37,336 files, no difference.
- Page bodies with a link the plugin would rewrite: base 1,931, tip **0**. Frontmatter keeps 78 bare links in both.
- mkdocs built once, on the tip: 0 warnings.
- Same-folder links opening the existing page in their own folder: **1,931 of 1,931**, 0 missing.
- Broken internal links: 1,703 of 382,201, the same set as the old base's.
- Rival Malice card: on the Rivals page in both docs trees. In the tip's build its link `rival-malice-level-1-malice-features/` exists. The Rivals page has 145 internal links and the Malice page 109, none missing. Neither page has a bare link.
- A second full HTML comparison was not run; nothing unexpected showed.

## Gates, on `73eea8a`

| Gate | Result |
|---|---|
| `go build ./...`, `go vet ./...` | exit 0 |
| `gofmt -l internal cmd` | 9 files, none of mine |
| `go test -count=1 ./...` | all packages ok |
| `validate --scc-stable` | passed, 2,980 sections |
| `bench.cjs --gate` | PASS, #1 98.2% (491 of 500), all named and absent queries ok |

## Notes

- mkdocs ran from the worktree's devbox venv (`.venv`, roamlinks 0.3.2, material 9.8.3).
- The superproject commit moves only the steel-etl pin. I fast-forwarded the worktree's `draw-steel-elements` checkout to `1ca93051` so it matches `origin/main`.
- Commit messages carry no trailers. v2 and the org site were restored; all trees are clean.

## Drive-by fixes

None.

## Follow-ups

- **1,703 broken internal links on 21 built pages**, present without this change. By source tree: `Browse/rule` 678, `Browse/project` 505, `Read/heroes` 505, `Browse/monster` 15. Example: `Browse/project/build-airship/` links `../rule/downtime/project-roll/`, which resolves under `/Browse/project/rule/`. These are raw HTML hrefs, which mkdocs does not check, so it reports no warning.

## Artifacts

- This report and `sc764-changed-targets.txt`, in this folder.
- In `/tmp/claude-1000/s/281410877227/scratchpad/sc764-r1-impl/`: `base/`, `new/` (comparison A: `docs`, `site`, `data`, `api`), `base2/`, `new2/` (comparison B: `docs`, `data`; `new2/site`), `logs/`, and the comparison scripts `cmp_docs.py`, `cmp_html.py`, `check_new2.py`.

## Round 2: rebase onto `3c507f1` and the review's text fixes

Everything in this section was measured on the new bases. The sections above are round 1's.

**Commits** (after a fresh fetch)

| Repo | `origin/main` | Branch | Behind / ahead |
|---|---|---|---|
| steel-etl | `3c507f1` | `ad7f048` (the change), `fa4403b` (text fixes) | 0 / 2 |
| superproject | `9b9da243` | `8988debf` (one commit) | 0 / 1 |

**Rebase.** steel-etl was clean. The superproject had two mechanical conflicts: `CHANGELOG.md` (every upstream bullet kept, mine replaced by the given text) and the steel-etl pin (set to `fa4403b`). Git also printed `Could not read d698455...` while trying to merge the pin itself; the commit is in the worktree's steel-etl history, and the pin was set by hand. All other pins equal `origin/main`'s and are checked out.

**Text fixes.** F1 CHANGELOG text as given. F2, F3, F5 in `docs/site-builder.md`; F3 also in the `bare_links.go` comment. No Go code changed outside that comment. F6 done in every restore.

**Comparison, `3c507f1` without the change against `fa4403b`** (base binary built from a `git archive` of `3c507f1` in scratch; inputs are the same at both, since the branch touches only `internal/site` and docs)

- Docs: 7,334 files each, 232 changed, 1,170 lines, 1,931 links given `./`, 0 other differences.
- Data: 37,336 files each, no difference.
- Page bodies with a link the plugin would rewrite: base 1,931, tip 0. Frontmatter keeps 78 in both.

**mkdocs build on the tip:** 0 warnings.

- Same-folder links opening the existing page in their own folder: **1,931 of 1,931**.
- Missing-page links: **1,688** of 382,190, on 20 pages (`Browse/project` 505, `Browse/rule` 678, `Read/heroes` 505). None is new against the `0c6b329` build; the 15 gone are SC-768's.
- SC-766: the four "Summoner" folder cards on the Rivals page (`1st-` to `4th-echelon/summoner/`) each open an existing page. Each of those pages has 113 internal links, none missing.
- SC-762: 18 callout boxes, 75 links on 10 pages, none missing.

**Gates on `fa4403b`:** build and vet exit 0; gofmt 9 files, none mine; all test packages ok; `validate --scc-stable` passed, 2,980 sections; search bench `--gate` PASS, #1 98.2% (491 of 500), all 14 named and absent queries ok.

Logs and builds: `base3/`, `new3/` and `logs/*3*` in the scratch folder above; `check_new3.py`.
