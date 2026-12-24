# SC-761 independent review brief

W = /home/scott/code/steelCompendium/worktrees/sc761-stormwight-kit-bonus-dash (branch `sc761-stormwight-kit-bonus-dash`).
LEDGER = /home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc761-stormwight-kit-bonus-dash.

You did not write this change. Execute and probe; do not only read. You change no tracked file and commit nothing.
Never call the tracker (Linear).

## Context
Read LEDGER/decisions.md (findings and R1 to R9 are the spec), then the diff `git -C W/steel-etl diff $(git -C W/steel-etl
merge-base HEAD origin/main)..HEAD` and the superproject diff against its merge-base. Read the implementer's report last.

## Probe
1. Values: read the four kits in W/steel-etl/input/heroes/Draw Steel Heroes.md yourself (Boren, Corven, Raden, Vuken, from
   line ~10864) and compare every bonus, the equipment text and the signature ability with the generated JSON, YAML, md and
   md-dse files, the site page, and the kit index tile. Nothing may appear that the book does not give.
2. Your own gen --all and site build for merge-base and HEAD, then a full diff. Allowed to change: the four kits' files, their
   pages, the kit index, and pages that embed them; plus (R8) martial-artist.md, pugilist.md and their tiles, only the equipment
   link. The other 19 kits are byte-identical. SCC registry identical. JSON of the
   four kits valid against W/data-sdk-npm/src/schema/kit.schema.json.
3. Site page: the signature ability directly after the plate, then the other features in book order, each once, no Kit Bonuses
   card. Links on the plate and in the cards open existing pages; no raw `scc.v1:` text. Heading levels and the page's table of
   contents make sense. Search: embedded copies stay excluded as on other kit pages (`.sc-embed`, `data-search-exclude`).
4. Edge cases with throwaway tests (do not commit): a kit with annotated Kit Bonuses AND a body field; an Animal Form child that
   has a `**Speed Bonus:**` line; a kit in a feature-group without Equipment; a kit in a chapter whose sibling has an
   "Equipment" heading; a kit whose signature ability is missing; a group whose Equipment is under another kit (must not leak
   from one kit to another).
5. Mutation check: undo each part of the fix in a scratch copy; at least one test must fail for each part.
6. Look at the screenshots in LEDGER/shots/ and check against your own build: widths aligned, no doubled titles, dark and light.
7. Docs: the CHANGELOG bullet and the DESIGN.md row are true and plainly worded.
8. Gates: go build, go vet, go test ./... (8 packages ok), gen --all 0 WARN. No Co-Authored-By or AI attribution in commit
   messages. No v2 commit, no submodule pointer bump, trees clean.

Known and out of scope: SC-762 (literal ">" sidebars in feature cards), SC-298 (no export template on kit pages), mid-word
breaks of ability names on tiles, gofmt drift. Do not report them again.

## Footguns
- Go is not on PATH: `devbox run -c W -- bash <script file>` (if it fails fetching jq, use the toolchain installed in the main
  workspace's .devbox profile, as the implementer's report describes); record exit codes inside the script file. Piping a gate through
  tail hides failures.
- Never run `steel-etl site` with pipeline.yaml. Only `--config ../v2/site.yaml`.
- `git -C <abs path>` for every git command. Leave the trees clean: restore v2 ONLY with `git -C W/v2 clean -fdq docs site`
  and `git -C W/v2 checkout -- docs/Browse docs/Read docs/scc docs/pins.md`, and `git -C W/steelCompendium.github.io checkout
  -- docs/api/v1/`.
- Scratch: private folder /tmp/claude-1000/s/281410877227/scratchpad/sc761-review-r1/, unique file names. No `rm` with a
  variable or glob, no pkill by pattern. Gates as blocking foreground calls, no background jobs or monitors.
- You cannot message me. If you need input, end your turn with STATUS: NEEDS_CONTEXT and the question.

## Return
Report to LEDGER/sc761-review-r1-report.md, opening with a summary of at most 10 lines; if the write is blocked, return it
inline. Findings by severity with file:line, a failure scenario and a prescribed fix. Verdict LAND or FIX FIRST. Your final
text goes to the ticket-owner, not a human: raw facts only.
