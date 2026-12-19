# gh323 r1b — survey: shots and the freeze check in CI (read + measure; NO repo edits, NO pushes)

Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-brief-common.md` first and
follow it. This round is a SURVEY with local experiments. Do not commit, do not push, do not edit tracked
files. NEVER edit `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/freeze-baseline.sha256` or
`check-freeze.sh` (read them, copy them into your scratch folder if you need to run them elsewhere).

## Question

How can Plugin CI (GitHub Actions `ubuntu-24.04`, 4 vCPU / 16 GB, no GPU) run `npm run shots`
(`visual-harness/shoot.mjs`, Playwright Chromium, with its in-run gates) and the byte-level freeze check, and
how can a contributor run both locally? From the task (ledger, verbatim):

> shots uses a cached copy of Obsidian's app.css (`npm run host-css`); find out what it needs in CI (network?
> committed baseline?) and whether results are deterministic on GitHub's runner versus Scott's machine (fonts,
> GPU). If freeze or shots baselines are machine-dependent, that is the main finding: report it with
> measurements before forcing anything green, and do not rebaseline to make CI pass without saying exactly
> what changed and why.

Known at dispatch (ledger): the freeze check is `check-freeze.sh` + `freeze-baseline.sha256` (280 lines,
`*--steel-print.png` + `*--steel-realprint.png`) in the WORKSPACE's gitignored `.superpowers/sdd/`, not in the
plugin repo, and PROJECT.md footgun 6 says the baseline is machine-local. The dse-verify skill sections
"In-run gates inside `npm run shots`" and "Freeze semantics" define the gates.

## Answer these, each with evidence (file:line, command + output)

1. **What `npm run shots` needs.** Everything it reads outside the repo or from the network:
   `visual-harness/fetch-obsidian-app-css.mjs` (`npm run host-css`: from where? pinned how —
   `obsidian-app-css.pin.mjs`, 1.13.7 by content? what happens offline / first run / when the cache
   `visual-harness/dist/obsidian-app.css` is absent?), the host-copy pin (`obsidian-host-pin.mjs`: newest
   `~/.config/obsidian/obsidian-*.asar`, "PARTIAL — expected" with no asar at/above 1.15.0), fonts (which
   font files does the harness load: bundled/vendored in the repo, or system fonts by name? list every
   `font-family` the frozen print shots resolve to and whether the file comes from the repo), Playwright
   browser (which chromium build, `chromium` vs `chromium-headless-shell`, launch flags, deviceScaleFactor,
   GPU/SwiftShader flags), locale/timezone/date dependence. Which in-run gates exist (host-copy pin, button
   host-leak, modal host-leak, capture-clip, print-twin parity, montage wheel check #208, others), their
   OK lines and CURRENT numbers (skill CURRENT block: shots 592, host-leak 163/978, modal host-leak 40/240, …
   verify), and which of them soft-degrade (PARTIAL / skipped / warning with rc 0) when an input is missing.
   A CI gate that silently degrades is a finding: say which inputs CI must provide for each gate to really run.
2. **Local determinism.** Run `npm run shots` twice in the worktree (output to unique logs; a run can exceed
   10 minutes under load — then run it detached and poll its own rc file). Record wall-clock, the summary
   lines, and `sha256sum` of every `visual-harness/shots/*.png` after each run into two hash lists in your
   scratch folder. Report: count of PNGs, how many are byte-identical across the two runs, which classes are
   not (name patterns), and whether the frozen class (`*--steel-print.png`, `*--steel-realprint.png`) is
   280/280 identical across runs AND against a scratch COPY of the baseline (run a copy of `check-freeze.sh`;
   expected `freeze OK (280/280 ...)`).
3. **What makes the bytes machine-dependent.** Without a second machine, establish this from mechanism:
   which inputs to a frozen print PNG come from the host (system fonts and fontconfig, FreeType/HarfBuzz
   builds — are they Chromium-internal?, GPU vs software rasterizer, Chromium build from Playwright's cache,
   PNG encoder) versus the repo. Check `~/.cache/ms-playwright` build ids versus `package-lock.json`'s
   playwright version; whether devbox/nix provides fonts or fontconfig to the run (`fc-match` inside the
   devbox shell for the families the print CSS asks for, versus what a stock `ubuntu-24.04` runner image has —
   look up the runner image's font packages; say what you could not verify). Cheap experiment if feasible: run
   the frozen subset (or `--element=` for 2-3 elements) with `FONTCONFIG_FILE` pointing at an empty config or
   a different default font and report how many frozen hashes move — that measures font sensitivity.
   Is `mcr.microsoft.com/playwright:<version>` (Docker) available on this machine (`docker --version`)? If so,
   one run of a small `--element=` subset inside it versus outside is the best available proxy for "GitHub
   runner versus Scott's machine"; do it if it costs under ~15 minutes, otherwise describe it.
4. **Design options for freeze in CI — recommend one, with costs.** At least these:
   (a) commit a baseline generated ON the GitHub runner (pinned image + pinned Playwright); contributors
       cannot reproduce it locally unless their machine matches — then what does a contributor run?
   (b) base-versus-head in one CI job: build + shoot the PR's merge base (or the target branch tip) and the
       head on the SAME runner, compare the frozen class byte for byte; no committed baseline, nothing
       machine-dependent; costs a second shots run; needs a rule for sanctioned changes (who approves bytes
       that legitimately move, and how the PR says so) and for files only one side produces. The same script
       runs locally (`git worktree` of the base).
   (c) make the bytes portable: run shots inside a pinned container (Playwright's image) both in CI and
       locally, with a committed baseline; contributors need Docker.
   (d) vendor every font and force software rendering so plain runs are portable; how far is the harness from
       that today?
   For each: what a contributor types, what CI does, minutes added, what happens to the maintainer's current
   flow (the machine-local baseline, the "agents never touch the baseline; sanctioned rebaseline" rules in the
   skill and PROJECT.md §7), and how a legitimate print change gets through. State which option keeps the
   gate's meaning ("an existing frozen print shot changed bytes") without anyone rebaselining to get green.
5. **Shots as a CI job.** Wall-clock locally (and `nproc`), estimate on 4 vCPU, whether shots can share the
   existing `test` job's Playwright cache + install step or should be its own job, what to upload on failure
   (which PNGs/logs), exit-code behaviour of each in-run gate (does every FAIL reach a non-zero exit?), and
   whether `npm run shots` and `npm run parity` interfere when run in one job (both run `harness:build`).
6. **What a contributor on macOS/Windows can run** of shots/freeze (does `shoot.mjs` run there at all?).

## Budget

Bounded survey: aim for at most ~70 tool calls. Two full shots runs, plus small `--element=` experiments.

## Report

`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh323-ci-gates/gh323-r1b-shots-freeze-survey.md` —
executive summary (≤10 lines) first: is the frozen class deterministic run-to-run locally (numbers), what is
machine-dependent and why, which shots gates degrade silently without host inputs, the recommended freeze
design and its cost in CI minutes, what shots needs from the network. Then the numbered answers. Put both hash
lists next to the report as `gh323-r1b-shots-run1.sha256` / `gh323-r1b-shots-run2.sha256`. Return the raw facts
and the paths as your final text.
