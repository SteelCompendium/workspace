# SC-783 round 1: reviewer report

**Summary**
- Verdict: LAND. steel-etl 88f8b99 on 88c43e9, superproject f033663e on 100b0db4.
- No critical, important or medium finding. One low, cosmetic (L1), needs no fix before landing.
- L1: in 3 of the 16 places, the title on Muse of Fire is a lighter gray than the sentence around it. An existing v2 style for trait cards does this.
- Own base and tip builds: data identical, 16 places in 13 docs files changed, nothing else but two API timestamps.
- All gates pass on the tip; bench #1 98.4% (492/500). The new tests fail on the base code.
- Everything here was run by the reviewer; nothing is taken from the author's report.

## Findings

### L1 (low, cosmetic): title color on Muse of Fire inside a trait card

- Where: `v2/docs/stylesheets/steel-traits.css:146`, `.sc-trait__body em { font-style: italic; color: var(--md-default-fg-color--light); }`. The rule is older than this branch; the new `<em>` in `steel-etl/internal/site/ability_cards.go:676` is the first to meet it inside a nested ability card's tier row.
- What a reader sees: on the Elementalist class page, the 11-Essence Ability page and the Classes chapter under Books, "Draw Steel: Monsters" in the 11-or-lower row is lighter than the rest of the row. Light: rgb(85,89,96) in rgb(44,46,48). Dark: 0.62 opacity in 0.88. On Muse of Fire's own page the colors match.
- The other three abilities carry the title in effect text, which already has the lighter color, so they match everywhere.
- It is readable and italic in every case. Fix, if wanted: `.sc-trait__body .sc-ability em { color: inherit; }` in v2, as a patch in this folder (v2 is not pushed this session). Not a reason to hold.

### Notes, no action

- N1: `**a *b* c**` gives `**a <em>b</em> c**`: bold around italics is not supported, on base or tip. No text on the site has it.
- N2: `*[a*](b.md)` and `[*a](b.md)*` (a pair that crosses a link's edge) misnest the tags. `traitInline` did this before; it is new for `richInline`. No text has it. Same class as R5.

## Answers to the brief

1. Rendering. Every listed input gives balanced tags and keeps its text, except an asterisk pair inside a link target (R5). `***a***` gives `<em><b>a</b></em>`; `2 * 3 * 4`, a lone `*`, `word*` and text over two lines stay as written; `2*3*4` becomes `2<em>3</em>4`. Bold and link inputs give the same output as the base. Fuzz, 300,000 strings of asterisks, links and brackets: no text lost; misnested rich 380 on base, 2,050 on tip, trait 2,163 on base, 2,050 on tip, all the N2, R5 or crossed-bold shapes in the 12 samples printed.
2. Reach. Data 37,348 files each side, 0 differ. v2 tree 7,428 files each side, 13 differ, 16 replacements; every changed line in the built pages is the base line with the title's asterisks replaced by `<em>`. API: only the `generated` stamp in `v1/index.json` and `v1/scc.json`. No trait, featureblock, chip or distance box changed.
3. Output. The four sentences match source lines 5406, 9356, 14785 and 16177, title in `<em>`, no asterisk.
4. Look. 7 pages (four ability pages, Elementalist, 11-Clarity Ability, Classes chapter), light and dark, 1280 and 390 px: computed style italic inside normal, no asterisk in the visible text, no sideways overflow. I looked at 7 of the 12 screenshots: Muse of Fire on the class page (desktop, both schemes), on its own page (desktop in both schemes, dark 390), Doubt (dark desktop, light 390; in that one the phone settings sheet covers the title, so there I rely on the computed style). See L1.
5. Other places. Search index: 9,895 entries each side, 8 changed, each only by losing the two asterisks (8 held them on base, 0 on tip). No page description or other JSON holds the title with asterisks. The raw Markdown remains in frontmatter and in the hidden export template, as intended.
6. Tests. On the base code `TestRichInline_Italics` fails 9 checks and `TestRenderAbilityCard_ItalicBookTitle` fails both; the second goes through `renderAbilityCard`. No golden or testdata file changed.
7. Docs and comments. The CHANGELOG bullet and the comments in the three Go files are correct and readable. No stale comment about `richInline` and italics remains.
8. Gates on the tip: build 0, vet 0, `go test -count=1` 0 (8 packages ok), `validate --scc-stable` 0, `gen` 0 with 0 warnings, bench gate 0. gofmt list same as base. No attribution in either commit message. No other submodule pointer moved. The worktree's status is the same before and after.

Leftover asterisks in cards on the tip: only the footnote marks on project goals (`45*`, `90*`, `30*`, `240*`), as before.

## Artifacts

- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc783-monsters-title-asterisks/sc783-r1-rev-muse-on-class-page-dark-desktop.png` (L1)
- `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc783-monsters-title-asterisks/sc783-r1-rev-muse-own-page-dark-desktop.png` (for comparison)
- Scripts, builds, logs, all screenshots: `/tmp/claude-1000/s/281410877227/scratchpad/sc783-r1-rev`

## Round 2: re-review of the rebase

Verdict: LAND. steel-etl cb77815 on 222024e, superproject 07c1c07d on 9b52f071. No findings. Both bases equal `origin/main` as fetched during this check.

1. Patch. `git range-diff 88c43e9..88f8b99 222024e..cb77815` marks the commit `=`, and the patch id is the same (`ac718a16…`). SC-782's added and removed lines are the same in `88c43e9..222024e` as in `88f8b99..cb77815`, so its changes and tests are intact. cb77815 touches the same 4 files as before.
2. Superproject. Only `CHANGELOG.md` (one line added) and the steel-etl pointer (222024ee to cb77815f) differ; no other pin moved. The SC-782 bullet is the same as on 9b52f071, the SC-783 bullet the same as on f033663e. The subject names cb77815. Neither message has a co-author trailer or AI attribution.
3. Own builds of base and tip. Data: 37,348 files each side, 0 differ. v2 tree: 7,428 files each side, 13 differ, the same files as in round 1; 16 changed lines, each the base line with the title's asterisks replaced by `<em>`. API: only the `generated` stamp in `v1/index.json` and `v1/scc.json`. 0 `gen` warnings, 3,110 codes on both sides.
4. Tip gates: build 0, vet 0, `go test -count=1 ./...` 0 (8 packages ok), `validate --scc-stable` 0.

Not run in round 2, as the request says: mkdocs, search index comparison, search bench, browser and screenshots. Also not repeated: the inline probes and fuzz, and the new tests against the base code. The patch is the same as in round 1.

The worktree's status is the same before and after. Builds, scripts and logs: `/tmp/claude-1000/s/281410877227/scratchpad/sc783-r2-rev`
