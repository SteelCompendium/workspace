# SC-346 round 2: review fixes and rebase

`sc346-decisions.md` has the review rulings (R6 is new). The round 1 brief's context, gates, working rules and return contract still apply. Scratch folder: `/tmp/claude-1000/s/281410877227/scratchpad/sc346-r2-impl`.

## 1. Rebase first

steel-etl main is f029984 (SC-775) and workspace main is past 46a97cd1. Fetch and rebase both, keeping the other CHANGELOG bullets. The final steel-etl branch must sit directly on f029984, or on a later origin/main if it has moved.

## 2. Fixes, with the reviewer's findings as written

**F1, Medium.** "`Read/` lost text that exists nowhere else, so searches for a book by description now fail. [...] Write `Read/index.md` as it was at base, with no wrapper and no boost. Keep both on the four book landings." Text that must change with it, by the reviewer's list:

- `build_test.go:1203-1218`, which expects the wrapper on both landings. It should now show that the section landing has neither the wrapper nor the boost and each book landing has both.
- the comments at `build.go:632-640` and `embed_cards.go:151-153`
- `docs/site-builder.md:58-62` and its later `landingGrid` sentence
- the comment at `search_coverage.go:15-17`
- `ARCHITECTURE.md:97`
- the spec's "Landing pages" bullet
- `sc346-v2.patch`: add NAMED "rulebook" to `Read/`, top 1

Say why the two kinds of landing differ: the cards on `Read/` carry book descriptions that are on no other page, while a book landing's cards repeat chapter text.

**F2, Low.** The header of `internal/site/search_boost.go:3-14` and `docs/site-builder.md:346-358` describe where boosts come from and say Read pages stay at 1. Add one sentence to each about the book landings. `v2/.repo-docs/decisions/2026-09-06-custom-search-worker.md` has the same gap: put that sentence in `sc346-v2.patch`, not in a v2 commit.

**F3, Low.** `embed_cards.go:175-179`: make the heading and id expressions case-insensitive (`(?i)`), with a test case for `<H3 ID="a">`. Leave the other forms the reviewer listed.

Check the CHANGELOG bullet against the result: it must be true for `Read/` as well as for the four book pages.

## 3. Rebuild and recheck, all on the new base

Two fresh builds (new base, new tip) with `mkdocs build` for each, then:

- `sc346-index-diff.py`: 60 entries from headings inside embedded cards to 0, nothing added, and only the FOUR book landings changed. The `Read/` entry is unchanged. If SC-775 changed the 60, show the base's own count.
- `Read/index.md` byte-identical to the base. Data identical. List every docs file that differs and why (7 expected).
- Heading ids identical on every page.
- Bench with `--gate`: unpatched on both indexes; on the new index with `sc346-v2.patch` alone, and with `sc345-v2.patch` in both orders.
- These queries on base and new, first result of each: "rulebook", "core rulebook", "hero book", "monster book", "draw steel books", "books", "flow of play", "the summoner", "the beastheart", "draw steel heroes", "draw steel monsters".
- All the gates in the round 1 brief.

No new screenshots are needed: the reviewer showed the landings look the same with and without the wrapper.

## 4. Commits

Leave a clean history: steel-etl commits that each build and pass tests, and ONE superproject commit whose pointer names the final steel-etl sha. Squash the unpushed superproject commits if there are several, so none points at a sha the rebase orphaned. No co-author trailer and no AI attribution. Restore generated files as in round 1; every tree ends clean.

Add a "Round 2" section to `sc346-r1-implementer-report.md` and update its summary. If that write is blocked, return it inline.
