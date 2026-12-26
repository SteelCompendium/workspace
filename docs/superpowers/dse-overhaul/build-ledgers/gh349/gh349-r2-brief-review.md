# gh349 r2: independent review (read `gh349-brief-common.md`, `gh349-decisions.md`, `gh349-r1-implement.md` first)

You wrote none of this code. Review `git -C <plugin dir> diff origin/develop...gh349`. Execute and probe, do not only read. Findings by severity with file:line, a failure scenario and a prescribed fix. Work in your OWN clone or worktree in your scratch folder for anything that changes files (a second worker may be running gates in the worktree); never edit the branch.

Probe at least:
1. **Can the gate now pass without having compared anything?** Every path to `host-copy pin OK`: wrong file picked, wrong version, unreadable, empty app.css, no button rules extracted on either side (0 against 0), tokens resolving to empty on both sides. Compare with the base's behaviour: anything newly weaker is a finding.
2. **Can it still fail for a reason unrelated to the change?** Scott's machine: config dir with 1.15.1 and 1.16.2; Obsidian later prunes 1.15.1 (cache only); a machine with only 1.16.2; an empty machine; a config dir copy truncated mid-download; `OBSIDIAN_CACHE` relative or empty; `XDG_CACHE_HOME` empty.
3. **CI**: the `shots-freeze` job's steps still give OK with only `$HOME/.config/obsidian/obsidian-1.15.1.asar`. Reproduce it with a private HOME.
4. **The notice**: it cannot throw, cannot change the exit code, cannot trip strict mode's greps, is silent when the installed app is not newer or does not differ, and tells the truth about 1.16.2 (one declaration, `-webkit-user-select: none`).
5. **`findObsidianAsar` callers**: `fetch-obsidian-app-css.mjs` behaves as on base (offline fallback, `OBSIDIAN APP.CSS PIN DRIFT` line).
6. **Mutation**: break each new rule in the source; a test must go red. Name any mutant that survives.
7. **Docs and comments**: every statement touched is true, and none left behind still says the pin reads the newest installed Obsidian (`grep -rni` for "newest installed", "installed Obsidian", "1.15.0 or newer", "at or above"). Plain, short, no needless history.
8. Run the full `DSE_SHOTS_STRICT=1 npm run shots` with the ordinary HOME, then `npm run freeze`; plus jest, tsc, lint, `lint:review`. Not lifecycle, not e2e.

Verdict APPROVE or CHANGES REQUESTED. Report: `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh349/gh349-r2-review.md`.
