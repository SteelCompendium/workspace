# SC-313 decisions ledger

Ticket: FeatureParser emits no structured effects[] for plain feature/trait sections.
Worktree: `/home/scott/code/steelCompendium/worktrees/sc313-featureparser-structured-effects`. Base: steel-etl df253f3, superproject 670a945d.

## Scott's rulings
None on the ticket. He is unavailable this session. Dispatcher's instruction (2026-12-25): make sensible calls, record them, flag anything he may want to veto; stop only for a decision only he can make; never deploy, tag, release, publish or push v2.

Standing preference that decides several calls below (`docs/working-preferences.md`, 2026-06-19): "When an existing pattern already solves a parallel problem, mirror it fully rather than approximating it."

## Facts (from the generated data in the main checkout, steel-etl 6970c07)
- 972 plain features and traits. Today each has exactly one `effects` entry holding the whole body as markdown; nothing is lost, nothing is structured.
- 699 are one paragraph. 273 have two or more blocks.
- Blocks: 1351 prose, 249 headings (each its own block, in 132 features), 73 tables (72 features), 49 bullet lists, 39 labeled paragraphs (10 features), 6 blockquotes (2 preceded by a `<!-- @type: callout … -->` line that leaks into the data).
- Tier lists in 3 features: tactician Studied Commander (2 lists), troubadour Hear Ye, Hear Ye!, summoner Fairy Whispers.
- 8 labels contain a link, all in summoner `minions` ("**Start of [Turn](scc…):**").
- One list has indented continuation paragraphs between items: beastheart `companion-rules`.
- 67 features embed one child ability; the body already leaves it out.
- `feature.schema.json` has no entry kind for a heading or a table. `metadata` allows any key. Abilities already ship their raw body as `metadata.content`.
- The DSE plugin draws each entry as its own panel and a `name` as plain text. Inside one entry it draws paragraphs inline, so a multi-paragraph feature runs together today.

## Owner calls (2026-12-25), V = flagged to Scott as open to veto
- C1 (V): the ticket's open question, "whether the flat raw body stays alongside": yes, as `metadata.content` in JSON and YAML, exactly as abilities do. No schema change.
- C2: `FeatureParser` sets `fm["effects"]`, as `AbilityParser` does, so all formats pick it up the same way. As with abilities, the md formats' frontmatter then carries the list too (V).
- C3: one entry per block, in book order, following `steel-etl/docs/statblocks.md` "The effects[] list is the authoritative body order": a labeled paragraph gives `name` (or `cost` by `IsCostLabel`) plus `effect`; prose gives `effect`; a tier list attaches to the entry just before it.
- C4 (V): a heading stays as markdown at the top of the entry of the block that follows it ("#### Essence in Combat\n\nAt the start…"). Not `name`: a heading covers every block below it, not one, and `name` would lose its level. If a labeled paragraph follows, the heading is its own entry. Consecutive headings stack.
- C5: a table is its own entry, rows verbatim, one per line. A blockquote is its own entry, lines verbatim.
- C6: a bullet list set off by a blank line is its own entry (as in Judgment), items one per line. Indented paragraphs after an item, and the items after them, stay in that same entry with their indentation and blank lines.
- C7: annotation comment lines (`<!-- … -->`) are left out of `effects`.
- C8: a linked label gives a plain-text `name` ("Start of Turn"); the link stays in `metadata.content`.
- C9: an italic first paragraph is ordinary prose here, not flavor; a "Trigger" label is an ordinary named entry. Nothing in the body may be dropped except C7.
- C10: ability, statblock and featureblock output must not change. SC-311 (one shared parser) is out of scope, but do not add a fourth copy of the attachment rule if it can be shared cleanly.

## After round 1 implementation (steel-etl 2c976a8, superproject e7d5beaf), 2026-12-25
Count correction: 984 plain features and traits (972 from `FeatureParser`, 12 fixture members that keep a single entry); 273 change.
- C11 (V): in the plugin each entry is its own panel, so multi-block features get taller (Minions 2591 to 4549 px). Accepted: abilities already draw this way, and paragraphs no longer run together. I looked at the Studied Commander and Minions after-pictures.
- C12: only Minions has a heading-only entry ("Minions in Combat", drawn as a panel with just the heading). Accepted, no ticket: one case, no text lost.
- C13: a tier list that would stand alone without the full `{roll, tier1-3}` stays an ordinary list (schema `anyOf`). No such case in the books. Accepted.
- Follow-up `steel-etl/AGENTS.md` names `findAbilityChild()` for `FeatureParser`; it is `collectAbilityChildren()`: fold into the next fix round.
- Follow-up gofmt on `aggregate.go`, `generator.go`, `json.go`, `yaml.go`: dropped, older and unrelated.

## Round 1 review rulings, 2026-12-25 (verdict: fix first, small; 0 HIGH, 1 MED, 6 LOW)
Reviewer returned its report inline (its harness blocks report files). Its own build and check: 984 features, 0 lost text, 0 out of order, 0 schema-invalid; abilities, statblocks, featureblocks and site page bodies identical; gates pass.
- MED-1 (second roll header overwrites the first): fix, with the prescribed condition and a test.
- LOW-1 (11 of 29 mutations survive): add tests for the nine in `feature_effects.go`. The two in `effects_builder.go` (`attach`, `detach`) are the older shared rule: cover only if one line in an existing test does it.
- LOW-5 (CHANGELOG), LOW-6 (AGENTS.md), and the "line-based"/"block-based" contradiction in `docs/statblocks.md`: fix.
- LOW-2, LOW-3, LOW-4 (code fences, numbered lists, `+` bullets, multi-line comments): no code; no book has them and `metadata.content` keeps the text. One sentence in `docs/statblocks.md` names them as not recognized. No ticket.
- INFO, a lead-in ending in ":" is split from its table or list in 20 features (V): kept, it is what abilities do (Judgment).

## Round 2 (2026-12-25): steel-etl e4c2b0f on df253f3, superproject 3f7765ae on 5bc9b61a
- The prescribed MED-1 condition was not enough alone; the implementer added `b.detach()` before a stand-alone list. New logic, so a scoped re-review by the round 1 reviewer was sent.
- Follow-up (ability and statblock parsers can also let a second roll header overwrite the first when the first tier list is partial): DROP. Needs a tier list missing tiers, which no book has; SC-311 (one shared parser) is where it would go away.
- Scoped re-review of e4c2b0f / 3f7765ae: LAND, no findings. 549,461 block combinations probed, 0 faults; data byte-identical to round 1; gates pass.
- LAND-READY 2026-12-25: steel-etl e4c2b0f (1 commit on df253f3), superproject 3f7765ae (pointer and CHANGELOG, on 5bc9b61a). No v2 change, no patch. Ticket comment sc313-comment-1.md posted with the V items; ticket left on Awaiting for the landing.
