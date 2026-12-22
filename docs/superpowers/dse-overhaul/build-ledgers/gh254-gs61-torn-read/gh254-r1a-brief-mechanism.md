# gh254 r1a — mechanism and product exposure (reviewer; read, probe and measure; commit nothing)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-brief-common.md` first and
follow it. Your scratch folder: `/tmp/claude-1000/s/064837149387/scratchpad/gh254-r1a-reviewer/`.

Another worker (r1b) is implementing the recorder fix in the worktree at the same time. **You do not edit the
worktree.** Work from your own copy: `git -C /home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements archive 5eca7d82 | tar -x -C <your scratch>/tree`,
`ln -s /home/scott/code/steelCompendium/worktrees/gh254-gs61/draw-steel-elements/node_modules <your scratch>/tree/node_modules`,
build there (`node esbuild.config.mjs production`), and run scratch copies of the harness from that tree's
`visual-harness/` (SC-557 proposal §3 has the recipe).

## Why this round exists

The cause on record ("Obsidian's non-atomic `fsPromises.writeFile` leaves the note empty between truncate and
write, and the recorder's per-frame `readFileSync` sees it") comes from reading code. Nobody has observed a torn
frame with a write known to be in flight, and nobody has produced a tear on demand. The owner must decide, with
evidence: **harness artefact, or a product frame a user could hit?** Answer the two questions below.

## Q1 — what is on disk in a torn frame, and why does it last 5 to 12 frames?

Facts to explain (ledger, "Evidence at pickup"): tears are rare and long. In 31 runner runs of part 4 only 3
cell-runs tore at all (runs of 5, 12, 5 frames in the red ones; 4 torn frames with runs of at most 2 in one green
one); every other recorded cell reads `torn in 0 frame(s)`. The runner's frame rate was normal in the red runs.

1. In the pinned Obsidian 1.15.1 asar (the pinned runner caches it; find the path from
   `visual-harness/obsidian-lifecycle.pin.mjs` and the harness's pinned-mode code, or under `~/.config/obsidian`
   / the obsidian-launcher cache), read the real code of `FileSystemAdapter.write`, `.process`, `.read`, `.append`
   and any per-file queue, and of `Vault.process` / `Vault.modify` / `Vault.read` / `Vault.cachedRead`. Quote the
   minified source with offsets. State: is the write a plain `fsPromises.writeFile` (O_TRUNC then write)? Is
   `this.fsPromises.writeFile` looked up at call time (so a wrapper installed on `app.vault.adapter.fsPromises`
   is honoured), or captured once? Are writes and reads of one file serialized by a queue, and which entry points
   go through it? Check the same on the machine's installed Obsidian (`--obsidian=installed` path) if it differs.
2. Build a DIAGNOSTIC scratch copy of the harness (scratch only, never committed) whose G-S61 recorder, without
   changing any verdict, logs for every torn frame: the byte size of the file, the count of values read, the
   document's count, whether a write of this note is in flight (wrap `app.vault.adapter.fsPromises.writeFile`
   pass-through: count issued/settled for the note's path, record issue and settle times), and a main-thread
   responsiveness gauge (the latency of a `setTimeout(0)` / `MessageChannel` ping per frame, to tell "ordinary
   tasks starve while frames keep running" from "the write is slow off-thread"). Print a per-cell summary in the
   outcome line and the full torn-frame list on a FAIL.
3. Try to produce a NATURAL tear locally with it (no change to the write path), each condition a handful of
   `--only=G-S61` runs, load recorded: (a) quiet; (b) CPU load (12-16 busy loops; the SC-557 ledger has
   `sc557-r1-tool-s557-loadstart.sh` / `-loadstop.sh`, copy them, kill only your own pids); (c) the whole tree
   pinned to 1-2 CPUs with `taskset` plus busy loops on those CPUs (a 2-4 core runner); (d) I/O pressure on the
   filesystem that holds the vault (`/tmp`): a loop of small writes with `fsync`, and a large `dd ... conv=fsync`,
   in your scratch folder ON THE SAME FILESYSTEM as the vault; (e) main-thread pressure inside the page: an rAF
   callback that burns 10-14 ms per frame while the recorder runs. Report, per condition: runs, torn frames,
   longest run, and what the diagnostics show at the torn frames. If a condition tears reliably, that is the
   reproduction: say which, and say what it tells about the 5-12 frame length on the runner.
4. FORCED tear (changes the observed system, in the scratch copy only): install, before the recorder starts, a
   wrapper on `app.vault.adapter.fsPromises.writeFile` that for the recorded note first empties the file
   (`fs.writeFileSync(path, '')`), waits D ms, then calls the original. Run D = 50, 100, 200, 500 with the
   UNCHANGED develop recorder. Expected: the phase fails by the torn-run rule at D >= ~50. Record the failing
   cells and N per D. This is the on-demand red that the fix will be proven against; r1b builds the same knob into
   the probe patch, so report the exact snippet you used.

## Q2 — is the product exposed to the same window?

1. Read the plugin (`src/`, start at `ReadingModeBlockHost.replaceSource` and whatever the Live Preview host
   uses; `grep -rn -E "vault\.(process|modify|read|cachedRead)|adapter\.(read|write)" src main.ts`). For every
   path that writes a block into a note, and every path that reads the note to draw or re-bind a card after a
   write: which Obsidian call does it use, and can that call run while another write of the same note is between
   truncate and write? Name file:line for each. Conclude per path: cannot see an emptied file (why), or can (how).
2. Test it empirically with the forced tear of Q1.4 at D = 200 and D = 1000: ignore the recorder's torn-run
   failure and read everything else in the G-S61 FAIL / outcomes line — the final disk values, the cards per
   block, the names, "the note's text outside the blocks changed", pending-on-another-block frames, counted stale
   frames, page errors, Notices. Does the product still write the right block and draw the right card in every
   cell (a)-(j) when the write is slow? If any cell shows a wrong value, a lost write, a Notice or an error that
   the quiet run does not show, that is a candidate PRODUCT finding: give the cell, the numbers, a minimal
   explanation from the code, and whether a user could hit it (a slow or synced disk, a second click inside the
   write).
3. State plainly, with the evidence for each: harness-only, or product exposure (and how severe).

## Bounds

- Scratch copies only. No commits, no pushes, no GitHub runs this round.
- Keep it to about 30 harness runs in total. If natural reproduction (Q1.3) fails after the listed conditions,
  say so and stop; do not widen the search.
- Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh254-gs61/gh254-r1a-mechanism.md`
  (executive summary of at most 10 lines first: Q1 answer, Q2 answer, natural repro yes/no and under what, forced
  repro numbers, anything that contradicts the ledger's chosen fix design). Save the diagnostic harness copy, the
  forced-tear snippet and every log under your scratch folder and list their absolute paths.
- Also give your opinion, in at most 10 lines, of the fix design in the ledger ("Owner decisions", the item
  starting "Fix design chosen by the owner"): any way it could hide a wrong card that today's recorder catches,
  or raise a false failure.
