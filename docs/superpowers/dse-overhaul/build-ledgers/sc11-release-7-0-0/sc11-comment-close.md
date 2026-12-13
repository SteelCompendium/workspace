**7.0.0 is out. Obsidian users on 1.13.0 or newer are now offered 7.0.0 by the community store, and the docs site's front page opens the 7.0.0 docs. Closing this ticket.**

- **Release:** https://github.com/SteelCompendium/draw-steel-elements/releases/tag/7.0.0 was published 2026-12-13 01:30 UTC. It is marked Latest and is not a pre-release.
  - The tag 7.0.0 is at `2822d4ab`.
  - It has three files: `main.js`, `manifest.json` and `styles.css`. All three are identical to the clean build.
- **Branches:** dse `main` moved up to `2822d4ab` as a fast-forward, so `main` and `develop` are the same commit.
- **Docs:** I checked these after the deploy.
  - https://steelcompendium.io/draw-steel-elements/ redirects to `/latest/`.
  - `/latest/` and `/7.0.0/` both load.
  - The version menu lists 7.0.0 (latest) and dev.
- **Workspace bookkeeping (landing now):**
  - The workspace CHANGELOG has a dated "DSE plugin 7.0.0 released" section, which includes the two community PRs (#83, #84).
  - The handoff is updated.
  - The release ledger is saved under `docs/superpowers/dse-overhaul/build-ledgers/sc11-release-7-0-0/`.

Your standing order still applies: agents never tag or release `draw-steel-elements` without your explicit go. Hotfix releases and community PRs go through you, as you said.

Still open and unrelated to this release: SC-735, where Plugin CI's e2e job on GitHub sometimes fails one random spec (Backlog).
