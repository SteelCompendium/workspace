The two Draw Steel reference docs now give the book's Victory awards for montage tests. Nothing is needed from you; this is ready to land.

**Victories, per hero**

| Outcome | Easy | Moderate | Hard |
|---|---|---|---|
| Total success | 1 | 1 | 2 |
| Partial success | none | 1 | 1 |
| Total failure | none | none | none |

**What changed**

- `reference/draw-steel-agent-reference.md`: the wrong line from this ticket is replaced with the awards above.
- `reference/draw-steel-reference.md`: its montage paragraph said nothing about Victories. It now gives the same awards.
- Both files: the "Reward Cadence" line gave 2 Victories only for "hard encounters". It now also covers total success on a hard montage test.

**One addition beyond the ticket**

Both files said hero tokens only reroll tests. The book has three more uses: gain 2 surges, succeed on a failed saving throw, or spend 2 tokens to regain Stamina. I added those, plus how the token pool starts and refills, because it was a few lines in the same files.

These are docs for agents and contributors, so the site and the API do not change.

---

An independent review checked every added rule against `Draw Steel Heroes.md` and asked for one wording fix, which is in. No build or test applies.

Commits on `sc285-montage-victory-reference`: `e7042e15` (Victories), `48f4fba4` (hero tokens), `a3d201f1` (review fix). Base: `8e287bad`.
