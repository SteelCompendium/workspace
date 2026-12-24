# SC-394 round 1 brief: implementer

## Context
- Ledger (read first): /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc394-companion-table-parse/decisions.md
- Worktree W = /home/scott/code/steelCompendium/worktrees/sc394-companion-table-parse
  Every submodule is on branch `sc394-companion-table-parse`. steel-etl base = origin/main cf6b486.
- First: `git -C W/steel-etl fetch origin`, confirm HEAD contains origin/main (rebase if it moved, and record the sha).
- Read W/AGENTS.md, W/steel-etl/AGENTS.md, and in W/steel-etl/internal/site: companion_statblock.go (+ _test), statblock_page.go
  (buildStatblockIsland, statblockMeta4), statblock_card.go (richSb, renderStatblockSticky), advancement_pairs.go, build.go ~line 427.
- Never touch the tracker (Linear), not to read and not to post.
- NEVER write under /home/scott/code/steelCompendium/workspace/ except your report/evidence files in the ledger dir.
  Workspace-level files (CHANGELOG.md, DESIGN.md) are edited in W/, never in workspace/.

## Ask (verbatim from the ticket)
> Ask: drop the table parser in favour of the frontmatter-driven island, with a before/after site diff proving `Browse/monster/companion/beastheart/**` is unchanged.

## Step 0: BEFORE baseline (before any code change)
Build the binary to a scratch path, then from W/steel-etl run:
  steel-etl gen --config pipeline.yaml --all
  steel-etl site --config ../v2/site.yaml      <- ONLY this config; never `site` with pipeline.yaml (it can wipe the tree)
Copy W/v2/docs to a private scratch dir as `before`. The data in W/data does not change in this ticket, so gen runs once;
only `site` is re-run for each later snapshot. Run `site` twice on the base code first and diff the two outputs, so you know
whether the build is deterministic before you trust a diff.

## Commit 1 (steel-etl): retire the table parse, zero site change
Rewrite buildCompanionStatblockIsland(fm, baseBody) to start from the shared `buildStatblockIsland(fm, baseBody)` and override only
what is companion-specific:
- KindNoun: stays "" as today (the shared builder returns "Companion"; that would add a new eyebrow to the page).
- Meta.Captain: {Label: "Skills", Value: skills list, or an em-dash when there are none}.
- Features: companionFeatures(baseBody), as today.
- Role / RoleKey: the shared builder should already give "Companion" / "leader" from `organization: Companion`. Verify; do not re-hardcode if it does.
Links: the frontmatter is link-free on purpose, but today's card links Skills (all 14 species) and the drake's Immunity
("see Elementally Attuned"). Put them back with a small helper that takes a plain value and the page body text before the first "## ",
finds that text's markdown links with the existing mdLinkRe, and wraps the first whole-word occurrence of each link's TEXT in the value
with that link. It must know nothing about table rows, cells, or labels. It must not wrap text already inside a link, and must not
match inside a longer word ("Hide" in "Hidebound"). Apply it to Skills and Immunity only.
Delete parseCompanionGrid, splitCompanionCell, companionGrid, companionLevelRe, and their test. Remove anything left unused.
Tests: move the panther fixture's stats into its frontmatter (that is what real pages carry); add a drake-shaped case for the
linked Immunity; add a test that a stat in the frontmatter wins over a different value in the body table (this fails on the old
code, which proves the parser is gone); unit-test the link helper including the longer-word and already-linked cases.
TDD: record the red run.
Gate: re-run `site`, `diff -r before after1` over ALL of v2/docs must be EMPTY (not only the companion dir). If it is not,
do not explain it away: stop and return the diff.

## Commit 2 (steel-etl): mini header prints raw markdown
renderStatblockSticky puts the 4 meta values through sbEsc only, so all 14 companion pages show e.g. `Skills [Sneak](../../../skill/...)`
in the bar that appears on scroll. Strip links with the existing linkText before escaping, for the meta values only (plain text: the bar is
aria-hidden, so no anchors there). Add a test (red first).
Gate: re-run `site`; `diff -r after1 after2` must touch exactly the 14 companion Browse pages plus any page that embeds the same
cards (the beastheart class chapter in Read is expected if it embeds them). Every changed line may differ only in the mini header.
List the changed files and counts, and grep that no `</b>[^<]*](` remains anywhere in v2/docs.

## Docs (in commit 1 unless noted)
- companion_statblock.go header comment and the build.go comment at the call site ("built from the body stat table"): make them true.
- steel-etl/docs/statblocks.md: the "Beastheart companions are statblocks" paragraph's "keeps parsing the body table (SC-394 retires that)" sentence.
- W/DESIGN.md line ~277: "companions via the `feature-group -> sbIsland` adapter" is stale; correct that phrase only.
- W/CHANGELOG.md under `## Unreleased`: one bullet for the mini-header fix, and one line under `### Internal` for the parser removal.
  Match the neighbouring style; plain words.
- Other stale comments that describe the retired parse: fix them if they are in files you already touch.

## Gates (all foreground, all recorded)
- `go build ./...`, `go vet ./...`, `go test ./...` in W/steel-etl: 0 failures. Record the base count before you start and the final count.
- gofmt clean on the files you touched (about 10 untouched files have old drift; leave them).
- The three site diffs above (determinism, after1, after2).

## Commits
- steel-etl: the two commits above. Then in W: commit the docs plus the steel-etl pointer bump (`chore: bump steel-etl to <sha> (SC-394: ...)`).
- NO co-author trailers and no AI attribution in any commit message (Scott's global rule).
- Never push. Never run `just deploy*`, `just wt-finish`, or `just wt-rm`.
- Do NOT commit generated output. When finished, restore exactly:
    git -C W/v2 clean -fdq docs site
    git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md
    git -C W/steelCompendium.github.io checkout -- docs/api/v1/
  NEVER a blanket `checkout -- docs` in v2: docs/javascripts and docs/stylesheets are hand-written source.
  End state: `git status --short` clean in W, W/steel-etl, W/v2, W/steelCompendium.github.io.

## Footguns
- go/just are not on PATH. Use `devbox run -c W -- bash <script file>`; devbox eats `$?` and `$PIPESTATUS`, so record exit codes from inside
  a script file and read each gate's own summary line. Do not pipe a gate into tail.
- Use `git -C <absolute path>` for every git command, never `cd X; git ...`. No `cd` inside compound commands outside script files.
- Private scratch only: /tmp/claude-1000/s/281410877227/scratchpad/sc394-r1/ with uniquely named scripts and logs. The parent dir is shared.
- No `rm` with a shell variable or glob (it hangs on a permission prompt). Overwrite, or use fresh names.
- Never pkill/killall by pattern.
- Run every gate as one blocking foreground call with output redirected to a file. No background jobs, no Monitor, and never key a wait-loop on a
  scratch filename: stale logs from other branches will match.
- If the report-file write is blocked by your harness, return the report inline.
- You cannot SendMessage me; `to: "main"` reaches the dispatcher. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.
  If you ever do send a message, its first word must be `SC-394:`.

## Report
Write /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc394-companion-table-parse/sc394-r1-report.md, opening with an executive
summary of at most 10 lines. Include `Drive-by fixes:` and `Follow-ups:` sections (or "none"). Leave the `before`, `after1` and `after2` trees in your
scratch dir for the reviewer and give their paths.
Your final text goes to the ticket-owner, not a human: raw facts (status, shas, measured numbers) and the absolute path of every evidence file.
