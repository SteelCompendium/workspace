# gh181 r2 — independent review and full battery (read `gh181-brief-common.md`, then `gh181-decisions.md`)

You did not write this change. Execute and probe, do not only read. Review the diff `origin/develop..HEAD` (base `ebc24649`) on branch `gh181` (`gh181-r1-report.md` is the author's own account: check it, do not trust it).

## Probe (each: what you ran, what you saw)
1. The ticket's repro through the real pipeline and in real Obsidian (the repo's own e2e harness, experimental switch on): unresolved class, `current: 31`. Mouse click, Enter, Space, Reading view, Live Preview. Nothing may be written, no window, the reason visible.
2. Every other way to write a Stamina of 0 (or NaN, or `.inf`) from a sheet with no usable max: Respite, Catch Breath and its Undo, recovery markers and their Undo, sidebar host, "Edit definition" form Save, class missing / inline / resolved but without `starting_stamina`, `max_stamina: 0`, `-5`, `.inf`.
3. No regression with a usable max: resolved class, unresolved class + authored `max_stamina`, Damage / Healing / Full Heal / Kill / temp, Recoveries spend.
4. The shared window's new refusal: every caller of `StaminaEditModal` (stamina bar, hero, initiative hero and creature). Can any entry that worked before now be refused? A `ds-stamina` with `max_stamina: 0` and temp Stamina, a tracker entry with max 0, a creature with max 1.
5. The "?" text: which shipped blocks change what they draw (`ds-stamina` `max_stamina: .inf` and `1e999`, tracker rows)? Is any wrong or worse than before? Check the folded one-line summary too: does it now disagree with the bar?
6. CSS: the reason line at a 300 px pane, dark and light, and in print. Look at the images.
7. Tests: do they fail on the unfixed source (check at least three by reverting the source in a scratch clone)? Was any earlier coverage lost ([Q14], [Q16], [E06], [Q05])?
8. CHANGELOG bullet true and plain; no ds-hero mention there (deferred element).
9. A hero block with NO `state:` whose class resolves but has no authored `max_stamina`: what Stamina does the sheet show, and what does the first write (say a surge +) store? This is outside the ticket: report only, with the exact numbers.

## Full battery at HEAD (see `dse-verify`; run each once, in its order)
tsc, `tsc -p e2e`, lint, `lint:review`, jest, build + both sha256, lifecycle (full), e2e (full), `DSE_SHOTS_STRICT=1 npm run shots`, `npm run freeze`, parity. Lifecycle and e2e under the host lock. The freeze must stay 320/320 with no baseline edit. State the commit each gate ran on.

## Report
Findings by severity (CRITICAL / HIGH / MEDIUM / LOW / NIT) with file:line, failure scenario and prescribed fix; then the battery table; verdict LAND or FIX. Write `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh181/gh181-r2-review.md`. You change no code on the branch.
