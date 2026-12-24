The link audit finds unlinked game terms again, and it now covers all four books. It is ready to land. Nothing is needed from you.

One script, `steel-etl/scripts/link_audit.py`, replaces the three broken ones. It can also search one book for another book's terms, which SC-219 needs: the Heroes book has 430 possible links to Monsters entries.

If the script cannot read its data or a book's links, it now stops with an error. Before, it reported nothing to link.

What it lists today, before anyone judges which ones are real:

| Book | Unlinked occurrences |
| -- | -- |
| Heroes | 3,471 |
| Monsters | 2,586 |
| Summoner | 806 |
| Beastheart | 741 |

Many of these are ordinary words, so they are candidates and not a to-do count. No links or book text changed in this ticket.

Run `gen --all` before an audit. The commands are in the new Tooling section of `steel-etl/docs/linking-guide.md`, which now shows the current `scc.v1:` link format throughout its instructions.

I also fixed `link_apply.py`, which could put a link inside a heading deeper than six `#`.

---

steel-etl `f1db0fd`, on main `1101c28`. Go build, vet and tests pass; the scripts' own tests pass 15 of 15. An independent reviewer cleared the code; only a rebase came after that. No v2 change and no site change.
