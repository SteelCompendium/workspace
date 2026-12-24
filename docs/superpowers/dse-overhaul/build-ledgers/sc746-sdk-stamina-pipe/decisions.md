# SC-746 decisions ledger

Worktree: /home/scott/code/steelCompendium/worktrees/sc746-sdk-stamina-pipe (branch sc746-sdk-stamina-pipe)
Repo touched: data-sdk-npm only. Tracked branch `v3`; base 940f281 (= origin/v3 on 2026-12-24).
Baseline at 940f281 (SC-415's reported numbers): 16/16 suites, 448 tests.

## Ticket ask (verbatim, SC-746 description, no comments on the ticket)
"**1. A pipe in stamina breaks the table (46 statblocks).** `MarkdownStatblockWriter` writes `5 | 5` into a table cell
without escaping it. Reading it back loses `stamina` and `free_strike`; the 18 with two pipes also lose `stability`. Both
sides need the fix: the writer must emit `\|`, and `splitRow` in `MarkdownStatblockReader` must respect and unescape it."
"**2. An empty EV disappears (85 statblocks).** The writer emits a bare `EV`, and the reader's pattern needs a value after
it, so `ev: ""` comes back missing."
"**3. Published md headers are not split (463 statblocks).** The published files write `Minion Ambusher` with a space; the
reader expects `Minion, Ambusher`. Decide first whether the SDK is meant to read the published `md` files at all. If not,
document that and close this part."
"Suggested test: a round trip over stamina `5 | 5` and `5 | 5 | 5`, and one with `ev: ""`."

## Session note (dispatcher, 2026-12-24)
Scott is at work; owner makes the calls the ticket and conventions allow. Never deploy, never npm publish.

## Facts measured by owner (2026-12-24, data-unified 9638b880c, dist of the main checkout)
- Reading the 527 published `en/unified/md` statblocks with MarkdownStatblockReader and comparing with the JSON sibling:
  0 of 527 come back intact. `name` is missing from all 527 (published files carry it only in frontmatter, which the
  reader skips), `features` differ in 477, and about 49 lose the whole table (a flavor line precedes it).
- No code in the workspace feeds published md to the SDK readers (DSE does not call any Markdown*Reader).
- `|` occurs in statblock data only in `stamina` (46). No ability field has one.

## Owner rulings (2026-12-24)
- Part 3: the SDK is NOT meant to read the published md. Splitting the header alone would not make any file readable, and
  every published md file has lossless json/yaml siblings the SDK already reads. Document it (README + reader class
  comment); no header-splitting code.
- Escape/unescape applies to EVERY table cell, not just stamina.
- No regex lookbehind: the SDK is bundled into the Obsidian plugin, and older iOS WebKit fails to parse it.
- `ev: undefined` still writes "EV 0": pre-existing, not in the ticket, unchanged.
- MarkdownFeature* and MarkdownFeatureblock* readers/writers: out of scope (no data has a pipe there).
- Changelog bullet under the existing `## Unreleased`. No version bump: publishing is Scott's.
- No attribution trailers in commits (Scott's global CLAUDE.md).

## Follow-ups filed
- 2026-12-24: SC-748 (Backlog): two Monsters book table rows missing an outer pipe break Iron Jaws and Net Trap. Out of
  scope here (steel-etl content).

## Round 1 (2026-12-24)
- Implementer (Sonnet) dispatched from base 940f281.
- Implementer committed 210cdd4. Reported: 16/16 suites, 460 tests (448 + 12); corpus stamina 46->0, free_strike 46->0,
  stability 18->0, ev 85->0; writer output differs only for the 46 piped records.
- Owner read the full diff: in scope, no trailer.
- Reviewer (Opus, different identity) dispatched; also asked to diagnose, not fix, the `features` round-trip loss (160 records).
- Follow-up `metadata` not in sc-md round trip (527) -> DROPPED: sc-md is a display text format with no frontmatter by
  design; json/yaml carry metadata.

## Review r1 (2026-12-24, inline return): LAND, no critical/high/medium
Reviewer reproduced all numbers with an own corpus script; cmark-gfm and marked parse the escaped output correctly.
Owner rulings:
- L1 (header-row escape untested), L2 (lone-backslash branch untested), N1 (README understates featureblocks: the reader
  throws on published md), N2 (class comment wording) -> FOLD into fix round r2 (tests + docs only, no source logic).
- `features` round-trip loss (causes 1-7) and CRLF-with-title loses the table (both pre-existing) -> new Backlog ticket.
  OUT OF SCOPE for r2.
- Statblock model drops cost/flavor -> already SC-747.
- EV-regex looseness mutants, whitespace-only ev -> DROPPED: no data has it, not worth a test.
- 2026-12-24: features losses + CRLF filed as SC-749 (Backlog).
- Fix round r2: efeecb5 on top of 210cdd4 (tests + docs). Reported 461 tests. Scoped re-review sent to the r1 reviewer.
- Re-review r2 (2026-12-24): LAND, no findings. 16/16 suites, 461 tests; both mutants killed; no emitted-code change.
LAND-READY at data-sdk-npm efeecb5 (210cdd4 + efeecb5, base v3 940f281, fast-forward). Superproject pointer bump left for landing.
