Fixed. A full `npm run shots` no longer fails because your machine has a newer Obsidian installed.

It now compares the harness's copy of Obsidian's button CSS with the pinned Obsidian, 1.15.1. That is the version CI and the lifecycle gate use. On a machine with 1.16.2 installed, the same strict run that failed before now passes, and the checks after the comparison run.

- `shots` reads the pinned version from `~/.config/obsidian/`, or from the cache that `npm run e2e` and `npm run obsidian-lifecycle` download into. If neither has it, the run says `host-copy pin PARTIAL`, prints the command that fetches it, and still passes. Strict mode fails there, as before.
- A newer installed Obsidian is still checked. If its button CSS differs, the run prints an `OBSIDIAN HOST COPY NOTICE` that lists the differences, and carries on.
- The whole difference in 1.16.2 is one added line, `-webkit-user-select: none`. It does not change how a button looks.

**Choices to veto**

- I did not refresh the copy to 1.16.2. That version is Insiders only, so CI cannot download it, and the next Obsidian update would have broken local runs again.
- A difference in a newer Obsidian is a notice, not a failure. The copy gets refreshed when the pin moves.

Nothing changes in the plugin: `main.js` and `styles.css` are the same bytes as before, and so are the frozen shots.

Landed on `develop`: `ee569d82`.
