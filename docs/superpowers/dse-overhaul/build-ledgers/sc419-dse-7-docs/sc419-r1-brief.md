# SC-419 R1 brief — docs audit, information architecture, style guide, one exemplar page

You are the R1 design worker for SC-419 ("DSE 7.0.0 documentation"). Your final text goes to
the SC-419 ticket-owner, not a human.

## 0. Context loading (do this first)

- Read `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/decisions.md`
  — Scott's ticket text is quoted there verbatim. It is your requirements. Re-read it before
  you write the style guide.
- **Workers never call the tracker** (Linear) — not to read history, not to post.
- Worktree: `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs`. The plugin is the
  `draw-steel-elements/` submodule there, on branch `sc419-dse-7-docs`, cut at dse `develop`
  `44bab481`. First: `git -C <dse path> fetch origin && git -C <dse path> log -1 origin/develop`;
  if origin/develop moved past 44bab481, rebase onto it and note the new sha.
- **Verify `pwd`/paths before every write. Everything you edit is under
  `/home/scott/code/steelCompendium/worktrees/sc419-dse-7-docs/` — never under
  `/home/scott/code/steelCompendium/workspace/` (the shared main checkout), except your report
  in the ledger dir.** The main checkout's dse dirt (modified `demo-vault/Welcome.md`,
  untracked `compendium-manifest.json` / `demo-vault/*.md`) is Scott's live vault — expected,
  not yours, leave it alone.
- Read: `draw-steel-elements/AGENTS.md`, `draw-steel-elements/mkdocs.yml`, `README.md`, every
  `docs/*.md` (skip `docs/superpowers/`, but DO read
  `docs/superpowers/dse-7.0.0-release-audit.md` §§ on which elements Ship vs Defer, and §11),
  `visual-harness/docs-manifest.mjs`, `visual-harness/docs-deferred-guard.cjs`,
  `visual-harness/README.md` (docs-shots section only), `.github/workflows/ci.yml` (docs job).

## 1. Who the docs are for (Scott's words, from the ledger)

> We have a lot of users that can function in obsidian, but have never coded before.  Assume
> our audience is not super technical. Things like yaml are foreign to them and I want the
> docs to really help them.  The goal is for the docs to be comprehensive, but not
> overwhelming.

> I think the elements can have a couple different parts: there is the creation of Elements
> (commands, raw yaml, the yaml schema, options, etc) and also the usage of the Element in its
> rendered form (how to edit health in the initiative tracker, etc).  You will need to develop
> the doc pages in a way that make both of these easy to digest.

## 2. The task — two deliverables

### A. Design report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc419-dse-7-docs/sc419-r1-design.md`

Opens with a **≤10-line executive summary**. Then, concise (aim for a report the owner can
act on, not an essay; tables over paragraphs):

1. **Inventory**: every element that ships in 7.0.0 (public, not `hidden`, not experimental)
   with its codeblock names, and which current page documents it. Every current page, with a
   one-line verdict (keep / rewrite / split / merge / retire) and the main problem for a
   non-technical reader.
2. **Information architecture**: the "best practice" Scott asked about is most likely
   **Diátaxis** (tutorials / how-to guides / reference / explanation). Propose how to apply it
   here *for this audience* — do not apply it dogmatically if a plainer structure serves
   non-coders better; say why. Deliver the proposed mkdocs `nav:` tree (every page, new and
   existing, with its file name). Note: today `mkdocs.yml` has **no `nav:`** (nav is the
   directory tree).
3. **Element page template**: how each element page handles the two parts Scott named —
   *using* the rendered element vs *creating/configuring* it (commands, YAML, options).
   Decide between: one page with two clearly separated halves, Material content tabs, or
   two pages per element. Recommend one with a reason. Show the template skeleton.
4. **Style guide** (≤ one page): reading level, sentence length, how to introduce YAML to
   someone who has never seen it (one shared "YAML in 5 minutes" page linked from every
   element page?), option-table format, screenshot/GIF placement rules, admonition use,
   colour-free wording (Scott is colorblind: never "click the red button" — name the control
   by its label/icon/position), what-works / what-doesn't-yet sections (rule quoted in the
   ledger).
5. **mkdocs features**: which Material extensions/features to turn on (e.g. `admonition`,
   `pymdownx.details`, `pymdownx.tabbed` alternate style, `attr_list`, `md_in_html`,
   `content.code.copy`, code annotations, `navigation.*` features, image lightbox). For each,
   whether it needs a new pip package — **any new plugin must also be added to the CI
   `pip install` list in `.github/workflows/ci.yml`**, so prefer built-ins.
6. **Media**: every file in `docs/Media` → which page uses it (or unused). A gap list of
   screenshots/GIFs the new pages need, and for each whether `npm run docs-shots`
   (`docs-manifest.mjs`) can already produce it or needs a new manifest entry / camera step.
   Do not capture new media in R1 unless the exemplar needs it.
7. **Implementation plan**: page groups for later rounds (~4–6 rounds), each sized, ordered,
   with dependencies (e.g. the YAML primer first).
8. **Questions for Scott**: only genuine forks you cannot settle from his ticket text, each
   with your recommended answer. Keep it to the ones that change the shape of the work.

### B. Exemplar, rendered — in the worktree

Rewrite **`docs/initiative-tracker.md`** to your template (it has both a heavy "use it" part
and a heavy YAML part, so it is the hardest representative). Use existing media in
`docs/Media`. Add the `nav:` and the extensions from A.5 to `mkdocs.yml` so it renders as
proposed. For nav entries whose page does not exist yet, either leave them out or add a
short stub page clearly marked as a placeholder — your choice, say which.

Rules for the rewrite:
- Do not drop facts. Everything true in the current page must survive somewhere (this page,
  or a named destination page in your plan). List any fact you moved or cut and why.
- Do not document anything the code doesn't do. When unsure whether a behaviour is real,
  check `src/` (read-only) — don't guess.
- Do not resurrect anything SC-407 removed (release audit §11; `docs-deferred-guard.cjs`).

Then build and render:
- Make a Python venv in your private scratch folder (below) using the workspace devbox
  python: `devbox run -c /home/scott/code/steelCompendium/workspace -- python3 -m venv <scratch>/venv`,
  then `<scratch>/venv/bin/pip install mkdocs-material mkdocs-roamlinks-plugin mkdocs-rss-plugin mike`
  (plus anything you added — the CI list must match).
- **Baseline first**: on a clean checkout of `44bab481` (a `git worktree add` into your
  scratch folder, by absolute path), run `mkdocs build` and record the WARNING count. Then on
  your branch. Report both. Your branch must not add warnings.
- Serve your built site (`python3 -m http.server` on a free port, from the built `site/`
  dir in scratch — build with `-d <scratch>/site`, never into the repo) and screenshot with
  `visual-harness/shoot-url.mjs` (see `visual-harness/README.md`; run it through
  `devbox run -c <dse worktree path> -- …`). Capture: (1) the new initiative-tracker page
  top at desktop width, showing the nav sidebar; (2) the same page full-length; (3) the OLD
  page full-length from the baseline build, for before/after. Write PNGs into your scratch
  folder with `sc419-r1-` prefixed names. Stop the http server by its PID when done.
- Run full jest once at the end (`devbox run -c <dse worktree path> -- npx jest > <scratch>/sc419-r1-jest.log 2>&1`),
  some tests read `docs/`. Expected at 44bab481: **14806 passed / 1 skipped** with the shots
  cache, or **one fewer passed / 2 skipped** in a fresh worktree without it. Report yours.
  No `src/` change is allowed in this round, so tsc/lint/lifecycle/e2e/shots are not needed.
- **Commit** in the dse submodule on `sc419-dse-7-docs` after each coherent step (message
  prefix `docs(SC-419):`). No co-author trailers, no AI attribution in commit messages. Do
  not push.

## 3. Footguns (each has cost real time)

- Private scratch: make `/tmp/claude-1000/-home-scott-code-steelCompendium-workspace/e255a3cd-5cdb-4dc4-83be-b58e80eb1057/scratchpad/sc419-r1-<your agentId or a random suffix>/`
  and keep every script, log, venv, build and PNG there with unique names. Never a generic
  name like `gate.sh` in the shared scratchpad.
- Use `git -C <absolute path>` for every git command; never `cd X; git …`.
- Devbox: `devbox run -c <abs dir> -- <cmd>`; never `cd` inside a compound command. Devbox
  eats `$?` — capture exit codes from a script file run via `devbox run -c <dir> -- bash <script>`,
  and read each tool's own summary line.
- No `rm` with a shell-variable path, no glob `rm`, never `rm -rf` anything under
  `.superpowers/` or `/tmp` that you did not create and record. Never `pkill`/`killall` by
  pattern — kill only by a PID you started.
- Run every command as one blocking foreground call; redirect long output to a file in your
  scratch folder. Do not use `run_in_background` or Monitor and then wait for a notification —
  it never comes. If something must run in the background (the http server), poll it yourself.
- Use the Write tool for scratch files, not heredocs.
- Never key a wait on a scratch filename or contents someone else might have written.
- If the report-file write is blocked by your harness, return the report inline.
- You cannot `SendMessage` me — a depth-2 agent cannot address its parent, and `to: 'main'`
  reaches the dispatcher, not me. If you need input mid-task, end your turn with
  `STATUS: NEEDS_CONTEXT` and the question. If you ever message anyway, the first word must be
  `SC-419:`.

## 4. Return contract

Final text: raw facts, no prose. `STATUS: DONE | NEEDS_CONTEXT | BLOCKED`; dse branch head sha
and the commit list; mkdocs warning counts (baseline vs branch); jest numbers; absolute paths of
the design report and every PNG/log you produced; the list of questions for Scott (one line
each, with your recommendation); `Drive-by fixes:` (made) and `Follow-ups:` (not made) lists.
