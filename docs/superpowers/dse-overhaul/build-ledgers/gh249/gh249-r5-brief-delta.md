# gh249 r5: scoped re-review of the r4 delta only

You reviewed `1c4eb710` in r3. Review only `1c4eb710..<r4 head>` against your L1 and L3 and `gh249-r4-fix.md`. Do not reopen the rest.
- Is L1's guard as prescribed, and does the new jsdom test go red without it? Does any true reset now stay silent (Reading view, Live Preview own-save redraw, sidebar, already-initial)?
- Can `undoIsStale` now show "not saved" when the reset WAS saved (the write lands, then the outside refresh replaces the model before the promise continues)? If so, say how likely and whether it matters.
- Is the L3 comment true?
- Run the negotiation jest suites and the new e2e scenarios (`--only=`). If develop was rebased in, confirm the patch is otherwise unchanged (`git range-diff`).
Leave the tree clean, no commits. Report `gh249-r5-rereview.md`; verdict LAND / FIX FIRST.
