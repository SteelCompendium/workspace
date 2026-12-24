Fixed on `develop` (`<SHA>`): "Send block to sidebar" no longer changes a block that is just text, such as `hello`. The note stays exactly as it was, no sidebar panel opens, and a Notice says why:

> Draw Steel Elements: this block was not sent to the sidebar, and the note was not changed. The sidebar only works with a block written as `key: value` lines that start at the left edge.

**Decision on the question above:** yes, the command refuses. The rule is slightly wider than "not a list of `key: value` lines": it refuses any block that can be read now but could not be read once the `_dse_anchor` line is added. That also covers a list, a number, `null`, `{a: 1}` on one line, and a block whose lines are all indented.

**What still works as before**
- An empty block, or one with only comments, can be sent.
- A block whose YAML does not parse at all still gets the line (SC-360).

The same check covers the card's Pin item, "Send initiative tracker to sidebar" and the encounter's "Open in sidebar".

**#215 stays open.** Pinning a block that is only a reference (`@Ref.md`) no longer damages the note, but it is refused, not pinned.

The sidebar is still behind the experimental switch (#173), so there is no changelog entry.
