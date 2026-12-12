**7.0.0 is restaged at `326bc19c`, with the two community PRs in. When you're ready, run the five steps below. The earlier comment's sha (`cc14c530`) is out of date, so don't use it.**

I ran none of the steps: no tag, no 7.0.0 release, no push to main. rc.5 is out from this same sha as a BRAT pre-release. Latest is still 6.0.2.

## What changed since the last staging

- **#83:** an initiative tracker creature written without `amount` now counts as one creature, or as many as its `instances` list holds, instead of showing an error.
- **#84:** the negotiation's ⋮ menu has a **Reset argument** item. It stays a menu item, as you said.
- **The 7.0.0 release notes** mention both. They also gain one known issue: picking a field name in the middle of a word doubles the rest of the word (SC-678, still open).

## Checked again at `326bc19c`

The battery ran on a tree byte-identical to `326bc19c`, and every gate matches baseline.

| Gate | Result |
|---|---|
| tsc, lint | clean |
| jest | 15432 passed / 2 skipped |
| lifecycle | 63/64 (G-S112 = SC-719) |
| e2e | 1008/1024 ok, 0 failed, 16 known-bug, coverage 560/560 |
| shots / freeze / parity | 656 / 280 of 280 / 0 gaps, 24 declared deferrals |

**Other checks:**
- **Build:** a clean clone from GitHub, built twice independently, gave the same hashes both times. Those hashes are in step 2.
- **Docs screenshots:** regenerated again. Only 3 images changed, all noise: two dice rolls and one tab strip. No screenshot shows the #83/#84 changes, so the release keeps the set refreshed at `cc14c530`.
- **Main push:** it is still a fast-forward from 6.0.2.
- **GitHub CI at `326bc19c`:** the docs deploy is green. Plugin CI's jest job is green, which confirms the test-race fix. Its e2e job failed 2 specs: a compendium-search test and a counter test. Neither touches the initiative or negotiation code that #83/#84 changed, the counter spec failed the same way on earlier runs, and both pass in the local battery on the same tree. That is the SC-735 flake, not a regression.

## The steps

Publish the release first, then push main. Obsidian's updater reads `manifest.json` on main and then downloads the files from the release with that tag, so moving main first would offer 7.0.0 before there is anything to download.

The script is at `/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc11-release-7-0-0/sc11-release-commands.sh`.

```bash
SHA=326bc19c80d1afa5215252569ccffc820b912550
NOTES=/home/scott/code/steelCompendium/workspace/.superpowers/sdd/sc11-release-7-0-0/sc11-release-notes-7.0.0.md
REL=/tmp/dse-7.0.0-release        # must not exist yet

# 1. Clean clone at the release sha, and check it
git clone git@github.com:SteelCompendium/draw-steel-elements.git "$REL"
git -C "$REL" checkout --detach "$SHA"
git -C "$REL" rev-parse origin/develop          # must print $SHA; if develop has moved on, stop and ask
grep '"version": "7.0.0"' "$REL/manifest.json"  # must print one line

# 2. Build (the plugin's own devbox, node 24)
devbox run -c "$REL" -- bash -c "cd $REL && npm ci && npm run build"
sha256sum "$REL/main.js" "$REL/styles.css"
#   expect main.js    e7c3b72050e3f90a8b9b00f43447a913b41264bb84500685aa13a595a8960174
#   expect styles.css cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1

# 3. Publish the release. GitHub creates the tag 7.0.0 at $SHA.
gh release create 7.0.0 "$REL/main.js" "$REL/manifest.json" "$REL/styles.css" \
  -R SteelCompendium/draw-steel-elements \
  --target "$SHA" --title "7.0.0" --latest --notes-file "$NOTES"

# 4. Check it: 7.0.0 is Latest, not a pre-release, with three files
gh release list -R SteelCompendium/draw-steel-elements -L 3
gh release view 7.0.0 -R SteelCompendium/draw-steel-elements --json tagName,isPrerelease,assets --jq '{tagName, isPrerelease, assets: [.assets[].name]}'

# 5. Move main up to the release. From here Obsidian offers 7.0.0 to users,
#    and the docs deploy starts (7.0.0 docs at /latest/, root redirects there).
git -C "$REL" push origin "$SHA:refs/heads/main"
```

## Things to expect

- **`--target` is required.** Without it, GitHub tags main's current tip, which is still the 6.0.2 code.
- **The release notes' docs links return 404 for a few minutes.** They point at `/latest/`, which exists once the docs job started by step 5 finishes.
- **Plugin CI's e2e job on main may show red.** It fails one random spec on GitHub's runners (SC-735). It does not affect the release files.

After you release, tell me. I'll move the workspace CHANGELOG's Unreleased section under a dated 7.0.0 header, add #83 and #84 there, close this ticket and update the handoff.

+++ Release notes (the full text of the notes file, in case you run this from another machine)

Draw Steel Elements 7.0.0 is a major release. Every element is redrawn in the look of steelcompendium.io, the settings are rebuilt, there is a new Montage Test tracker and a new block that shows any compendium entry, and the compendium now downloads from a new source. It needs Obsidian 1.13.0 or newer.

If you are coming from 6.0.2, read **Upgrading from 6.x** below before you sync the compendium for the first time.

## What's new

- **A new look.** Every element now uses the High-Fantasy Steel design of steelcompendium.io: forged cards, embossed titles, crest badges, and statblocks coloured by role. It works in light and dark themes. It replaces the old look, and there is no setting to go back to it.
- **Rebuilt settings.** The settings are split into ten pages and can be found with Obsidian's own settings search. Five of the pages end with a live preview of the card you are changing. A new Typography page sets the fonts, the text sizes and the card size (30% to 120%). Seven more of the website's display options for statblocks and featureblocks are available, and statblocks have three presets.
- **One block for any compendium entry.** After you sync the compendium, a `ds-scc` block whose body is an entry's code (for example `mcdm.heroes.v1/kit/panther`) draws that entry as a card: kits, conditions, rules, classes, ancestries, careers, treasures, statblocks, abilities and more. The commands **Insert Draw Steel: compendium reference** and **Insert Draw Steel: compendium block (snapshot)** search the compendium and write the block for you. Statblock, feature and featureblock blocks also accept a reference (`scc.v1:` code, `@path` or `[[wikilink]]`) instead of YAML.
- **`scc.v1:` links work everywhere**: in compendium notes, inside element text and as references. They use your synced compendium first, and can fall back to steelcompendium.io.
- **Montage Test tracker (`ds-montage`).** A board with one row per hero and one column per round. Click a cell to log a success, failure or assist, with an optional skill and note. Set the limits by difficulty, add or remove heroes, and read the result when the montage ends.
- **Initiative tracker.** A Malice panel with a log and a quick-add, a per-turn action checklist, a Conditions window with custom conditions, colours, icons and durations, and minion squads with a captain (several squads per group, and the captain's Stamina bonus on the pool). You can name a tracker. A creature whose statblock has no Stamina number, such as a beastheart companion, shows a "Stamina not set" row instead of NaN. A creature written without an `amount` line counts as one creature, or as many as its `instances` list holds.
- **Stamina bar.** Redesigned: temporary Stamina is part of the bar, Recovery markers are clickable, Catch Breath is a button, and Winded and Dying are easier to see.
- **Negotiation tracker.** Redesigned: Patience and Interest are numbered seals, the tracker says when the negotiation is over, the result tiers update as soon as you pick a motivation, and the menu has a **Reset argument** item that starts the argument in progress over.
- **Writing blocks.** Type `/ds` in the editor and pick an element to get a filled-in example block. Every element also has an **Insert Draw Steel: …** command. Inside an initiative tracker, Stamina bar or Skills block, field names are suggested as you type.
- **Element menu.** Hover a card to get a small menu at its top right. A collapsed element takes one line.
- **Rolling on ability cards**, off by default (Settings → Draw Steel Elements → Rolling).
- **New documentation**, written for people who have never written YAML, with a page for each element and a list of what works and what doesn't yet.

There are also many fixes to saving, keyboard focus, scrolling, and notes that hold identical blocks. The CHANGELOG has the full list.

## Upgrading from 6.x

**Obsidian 1.13.0 or newer is required.** Obsidian updates itself by default, so most installs already qualify (Settings → General → Current version). On an older Obsidian you stay on 6.0.2, which keeps working. You will be offered 7.0.0 after you update Obsidian.

**Sync the compendium again.** The compendium now downloads from a new source, and the update clears your old compendium release setting. Open Settings → Draw Steel Elements → Compendium and click **Sync**, or run the command **Sync compendium**.

**The first sync offers to move your old compendium files.** The new compendium uses new file paths: `Rules/Careers/Disciple.md` is now `career/disciple.md`, for example. If your vault has a compendium from 6.x, the first Sync opens a window titled "Move your compendium to the 7.0.0 layout". The move uses Obsidian's own move, so Obsidian updates your links to those notes. The window shows how many files will move, how many differ from the official text, and how many can't be moved. You can choose:

- **Not now**: nothing happens, and the compendium is not synced either. You are asked again next time.
- **Sync without moving**: the new compendium is downloaded beside the old files. Your links to compendium notes stop working, and the move can't be done afterwards.
- **Move N file(s)**: the files are moved.

Before anything moves, every compendium file that differs from the release it came from (a file you edited, for example) is copied into a folder beside your compendium, named after it with ` backup (pre-7.0.0)` added. The plugin never reads or changes that folder again. Delete it yourself when you no longer need it. The move never deletes or overwrites anything. Afterwards a report note in your vault lists every file that was flagged, skipped or left alone. You can run the move at any time with the command **Migrate compendium from the pre-7.0.0 layout**.

Things to know about the move:

- **A compendium file you edited is replaced by the next sync after it is moved.** Your version is in the backup folder. From then on, Sync keeps a note you edit and tells you which notes it kept.
- The old folders (`Rules/`, `Bestiary/` and so on) stay where they are, holding anything that was not moved. Delete them when you are done.
- About 17% of the old files have no counterpart in the new layout, mostly index pages and whole-book pages. Links to those files break.

**Hand-written statblocks: two keys were renamed.** In your own `ds-sb` or `ds-statblock` blocks, `roles:` is now `role:` plus `organization:`, and `ancestry:` is now `keywords:`. Old blocks keep working through 7.x, with a warning in the developer console. Support for the old keys ends in 8.0.0.

**Also changed:**

- The command "Sync compendium (legacy alias)" is removed. If you had a hotkey on it, assign the hotkey to **Sync compendium**.
- The Stamina bar's own "Stamina Bar" header is gone. Collapse the bar from its hover menu instead. `collapsible: false` on a Stamina bar now works.

The migration guide has the details: https://steelcompendium.io/draw-steel-elements/latest/migrating-to-7/

**Using the 7.0.0-rc.3 beta through BRAT?** Update it through BRAT. Or remove it from BRAT's list and install 7.0.0 from the community store.

## Known issues

- An embedded tracker (`![[Tracker note]]`) can show an old state after its note goes back to earlier text, for example after Undo, or after damage that is later healed. A click on the old card is refused and the note is not changed. Reopening the note that holds the embed fixes it. This comes from how Obsidian refreshes embeds.
- Live Preview doesn't draw a block inside a plain quote (a line starting with `>` that is not a callout). Use a callout, or Reading view. This is an Obsidian limit.
- A block inside a list item draws, but a click on it can't be saved, and a notice says so. Move the block out of the list or into a callout.
- Picking a field name from the suggestion list while the cursor is in the middle of a word doubles the rest of the word.
- On a Canvas, elements are read-only.
- Summoner minions can't be added to an initiative tracker yet.
- Field suggestions while you type exist only for the initiative tracker, the Stamina bar and Skills.

The full list is on the "What works and what doesn't yet" page: https://steelcompendium.io/draw-steel-elements/latest/known-limitations/

## Links

- Full changelog: https://github.com/SteelCompendium/draw-steel-elements/blob/7.0.0/CHANGELOG.md
- Documentation: https://steelcompendium.io/draw-steel-elements/latest/
- Report a bug: https://docs.google.com/forms/d/e/1FAIpQLSc6m-pZ0NLt2EArE-Tcxr-XbAPMyhu40ANHJKtyRvvwBd2LSw/viewform?usp=sharing&ouid=105036387964900154878

+++
