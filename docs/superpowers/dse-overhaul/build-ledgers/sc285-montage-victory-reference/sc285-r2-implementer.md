# SC-285 r2 implementer report

## Executive summary
- Status: DONE. All three Hero Token edits made verbatim as a second commit; e7042e15 not amended.
- Commit: `48f4fba45f1f59f9507662929bc1db84d4a2bb5f`, parent `e7042e15`; not pushed.
- Diffstat: 2 files, 5 insertions, 3 deletions. `git status --short` is empty.
- Book check (L788-806): no disagreement; one omitted qualifier, noted below.
- No build or test battery applies. Drive-by fixes: none. Follow-ups: none new.

## Edits
| File | Place | Change |
|---|---|---|
| `reference/draw-steel-agent-reference.md` | Test Types bullet | Replaced; points to Part 12, where the `## Hero Tokens` section sits |
| `reference/draw-steel-agent-reference.md` | `## Hero Tokens` | Paragraph replaced with two paragraphs |
| `reference/draw-steel-reference.md` | Hero Tokens bullet | Replaced |

## Note on the book check
The book says unused tokens disappear at the end of a session "Unless the Director decides
otherwise", followed by an optional "Hero Tokens Don't Reset" rule. The new `## Hero Tokens` text
states the default only. The wording was used as given.

## Commit message
`docs: list every hero token use in the reference docs (SC-285)`, with no trailer.
