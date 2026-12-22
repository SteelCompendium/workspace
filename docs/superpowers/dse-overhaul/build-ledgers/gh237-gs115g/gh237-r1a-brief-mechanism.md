# gh237 r1a — mechanism of the G-S115 (g) refusal: read, then force each path locally (reviewer; read + measure only)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-brief-common.md` first and
follow it. Then the ledger it names. Scratch: `/tmp/claude-1000/s/064837149387/scratchpad/gh237-r1a/`.

## What is known

Lifecycle scenario G-S115, cell (g): a counter card in a HOVER preview of `[[gs115-g-src#Tracker]]` (Reading view
host note), one outside `vault.process` that only turns the line `TOP` into `TOP edited` (no line moves, the
hovered part's text is unchanged), then a scripted `.click()` on the card's + . Expected: the + is saved into the
hovered counter (`current_value` values `[6,5]`), no Notice. Twice it went red with
`values [5,5], want [6,5]; unexpected Notice ["… gs115-g-src was not saved — the block changed on disk first."]`:
once on Scott's machine at load 17, once on a GitHub runner (1 red in about 28 part-7 runs). It does not
reproduce on a quiet machine. The runner artifact holds only that line. So the product REFUSED a save that should
land; which rule refused it, and why, is unknown.

The ledger's "Facts established" lists the refusal paths the owner found by reading and three candidate causes
(H1 outside write inside the hover mount window; H2 click before the product has what it needs after the write;
H3 the mount snapshot was never kept). Treat them as a starting list, not as the answer: an agent handed a
hypothesis tends to return it confirmed. Find the path by measurement.

## The owner's question (quoted from the ruling in the ledger)

> First decide what it is. Cell (g) is a save that should land: a red there means either the scenario clicked
> before the preview had settled after the outside write (harness), or the product REFUSED or MISPLACED a
> legitimate save in a hover after an outside edit, which a user could hit (product). [...] If it is a product
> bug, fix the product and keep the scenario honest. Never get green by weakening an assertion, adding a blanket
> retry, or lengthening a sleep without showing what the wait is for; wait on a state.

> [...] put most effort into making it fail on demand (injected delay between the outside write and the click, CPU
> throttle, forced ordering of the redraw) and then pass with the fix.

## Tasks (answer each under its own heading; measured, not argued)

**Q1. Every path to this exact outcome.** From the click to the Notice: list every code path in the product by
which cell (g)'s click ends in "nothing written + exactly this Notice" (`rebaseCardPin`, `cardLinkLine`,
`snapshotDrawn` / `metaMatchesText`, the `hoverDrawnText` check, `mapLineStrict` / `placedUniquely`, the write-time
checks in `replaceSource` / `pinnedTarget`, anything else). For each: file:line, the exact runtime condition, and
which timing in the scenario (`gs115Cell` hover branch ~:2564-2601, `K.hover`, `t.reset`) could produce that
condition. Say for each whether the refusal REPEATS on a second click 1-2 s later on the same open preview, or
heals by itself.

**Q2. Force each path on demand, in real Obsidian, on the default pinned 1.15.1.** For every path from Q1 that
timing can reach, build a local reproduction that fails cell (g) with the SAME fail line, by an injected delay or
ordering and nothing else. Candidates to try (not a complete list): the outside write issued N ms after the hover
opens for N from 0 upward (the mount window); the card's `vault.cachedRead` or the metadata cache's answer delayed
or held stale for N ms (monkeypatch in the page, in the harness cell only); the click at 0 / 17 / 50 / 250 ms
after the write; `Emulation.setCPUThrottlingRate` at 4x, 8x, 20x over the unmodified cell (SC-616 did this for
G-S91; search the skill and the harness for `setCPUThrottlingRate`); the write landing between Obsidian's own read
for the popover and the card's read. For each reproduction record: the knob and its value, runs failed / runs
tried, the fail line, and the discriminating state at the click (below). Do the experiments by running cell (g)
alone many times in one Obsidian session where possible (a private copy of the cell in a scratch harness file, or
a temporary local patch): do not spend 66 s per sample on the other eight cells.

**Q3. Margins on an unloaded machine, and what a slow machine does to them.** In normal runs of the unmodified
cell, measure (n >= 20 each): time from `K.hover` returning to the card's mount read settling (`drawnRead`
resolved, `drawn` set), i.e. how much of the fixed 700 ms is slack; time from the outside write to each thing the
product reads at the click being current (the vault's cached text, the metadata cache's entry for the file, the
popover's own record of the note, anything else Q1 found); and where the 250 ms fallback click falls relative to
those. Then the same under CPU throttle. The question: which margin can a 4-core GitHub runner or a load-17 host
plausibly lose, and which cannot be lost at any plausible slowdown? Give numbers.

**Q4. A diagnostic record.** Name the smallest set of values, readable from the page at the moment of the click
(and just before the outside write), that tells the Q1 paths apart, so that a natural red on GitHub names its
path. Check each is really readable in the BUILT plugin (`main.js`: are the host's private fields such as `drawn`,
`drawnSeq`, `drawnRead`, `lastWrite` reachable through
`app.plugins.plugins['draw-steel-elements'].viewRegistry.liveEntries()[i].host` and not renamed by the bundler?).
A parallel round (r1b) is already running a baseline on GitHub with a first diagnostic set the owner guessed
(`drawn` null or not, `drawn.text` null or equal to the note before / after the write, the popover's own record
equal to `drawn.text` or not, a metadata signature with offsets, elapsed times, and "does a second click 1.5 s
later save"); say what that set is missing.

**Q5. Verdict: harness or product, with the user story.** For the path(s) that can fire in cell (g): can a real
user hit it (who does what, in what time window, how wide), what do they see, does it heal or repeat until the
preview is reopened, is anything written wrongly (it must never be), and is that behaviour already ruled accepted
(quote the skill line: the SC-607 F1/F3 rulings, "The 17-44 ms window", "Still refused ... exactly", SC-621 item
2)? If the behaviour is accepted and the scenario simply did not wait for the state it needs, name that state and
how to wait on it (an event or a condition in the page, not a longer sleep), and show the forced reproductions
from Q2 pass with that wait, n >= 20 each, and that the cell still FAILS when the product is broken (for example
with the SC-621 rule or the drawn-from check disabled in a scratch build: the refused cells (a)-(f), (i) must
still catch it, and (g) must still require a real save). If instead the product refuses a save it should take
(not covered by an accepted ruling, or wider than the ruling says), say so plainly, with the reproduction, and
prescribe the product fix with file:line; do not soften this to fit the issue's guess.

**Q6. The cells that expect a refusal (brief).** (a)-(f) and (i) expect "nothing written, one Notice". If the
path that broke (g) fires in one of them, that cell passes for the wrong reason. For each, say whether it can
prove the refusal it saw is the one it is testing (SC-621's rule), or whether the Q2 reproductions make it pass
vacuously. One paragraph and a table; prescribe the smallest honest check if there is a gap. Also one line each
on whether G-S112 and G-S99 (named in the issue) share the timing assumption you found. Do not fix them.

## Limits

- Read + measure only. You may make temporary local edits (harness instrumentation, a scratch product build) in
  the worktree's plugin dir to measure, but **commit nothing**, and leave the worktree clean
  (`git -C <plugin dir> status --short` empty) when you finish: save every instrumentation change as a patch file
  in your scratch dir (`git -C <plugin dir> diff > <scratch>/<name>.patch`) and restore the files with
  `git -C <plugin dir> checkout -- <the exact files>`. Prefer a scratch COPY of the harness file
  (`visual-harness/gh237-r1a-probe.mjs`, untracked, deleted by exact path at the end) over editing the tracked one.
- No GitHub probe branches in this round (r1b owns `gh237-probe-base`). No pushes.
- Budget: this is one scoped round. Stop when Q1-Q5 are answered with numbers; if a question would take more than
  about 45 minutes of machine time on its own, give what you have and say what is missing.
- Machine load matters to every number here and the host is shared: write `uptime`'s load next to each batch.

## Gates / expected numbers (for sanity, not a landing battery)

Unmodified, at `5eca7d82`: `npm run obsidian-lifecycle -- --only=G-S115` → `OBSIDIAN-LIFECYCLE G-S115 ok (…)`,
`done: 1/1 ok, 0 failed`, about 66-75 s for the scenario; `--part=7/7` → `3/3 ok`, about 200 s.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh237-gs115g/gh237-r1a-mechanism.md`, opening with an
executive summary of at most 10 lines: the path that fires (file:line), the knob that reproduces it and its
fail rate, harness or product, the state to wait on or the product fix, and what is not proven. Patches and logs
stay in your scratch dir; list every path in the report and in your final text.
