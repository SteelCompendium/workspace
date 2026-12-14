**Ask: release 7.0.1 when you're ready — paste the commands at the bottom (same steps as 7.0.0).** It fixes all 5 errors that made Obsidian's review reject 7.0.0; no features or visible text change.

(Run them after the dispatcher has landed SC-736 — step 1 checks that develop is at the release sha.)

---

Details (no action needed):

- **The 5 errors are fixed in the code**, not hidden: the trash call, the TFile cast, the two timers, the `any`, and the `innerHTML` in the test harness.
- **One trash call stays a warning on purpose.** The "trash existing compendium folder" button keeps moving the folder into the vault's `.trash` folder. It never permanently deletes the user's notes (SC-653).
- **Warnings in shipped code are fixed, except two kept on purpose:** that trash call, and one `<style>` element in the Live Preview scroll fix (the alternative was dodging the lint rule). Other leftover warnings are in test code that never ships in the plugin, such as `node:fs` imports in the e2e driver.
- **`npm run lint:review` is new.** It reproduces the review's checks locally, and today it reports 0 errors. `npm run lint` now fails on the kind of disable comment that got us rejected.
- **No visual change.** All 280 frozen screenshots are byte-identical, and `styles.css` is the same file as 7.0.0.
- **Dependencies:** `builtin-modules` and `js-yaml` are removed, since the review flagged both.
- **Battery at dse `1c7300bd`:**
  - jest 15477 passed
  - lifecycle 63/64 (G-S112 is SC-719, already known)
  - e2e 1008/1024 ok, 0 failed, 16 known-bug, coverage 560/560
  - parity 0/0/24


Release notes (the file step 3 uses):

```
Draw Steel Elements 7.0.1 is a maintenance release. It changes no features and no behaviour.

It fixes the code issues that Obsidian's automated community review flagged in 7.0.0, so the plugin passes that review. It still needs Obsidian 1.13.0 or newer.

If you are coming from 6.0.2, read the 7.0.0 release notes first: https://github.com/SteelCompendium/draw-steel-elements/releases/tag/7.0.0

## Links

- Full changelog: https://github.com/SteelCompendium/draw-steel-elements/blob/7.0.1/CHANGELOG.md
- Documentation: https://steelcompendium.io/draw-steel-elements/latest/
- Report a bug: https://docs.google.com/forms/d/e/1FAIpQLSc6m-pZ0NLt2EArE-Tcxr-XbAPMyhu40ANHJKtyRvvwBd2LSw/viewform?usp=sharing&ouid=105036387964900154878
```

Commands:

```bash
# SC-736 — DSE 7.0.1 release. Scott runs this, step by step. No agent runs steps 3 or 5.
# Paste into a bash shell from any directory. Same shape as the 7.0.0 release (SC-11).

SHA=1c7300bdfa90b2a6eaa716c6100046aa143fdfd2   # dse develop after SC-736 lands (re-check: if landing rebased, use the new develop sha)
NOTES=/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-obsidian-review-701/sc736-release-notes-7.0.1.md
REL=/tmp/dse-7.0.1-release        # must not exist yet

# 1. Clean clone at the release sha, and check it
git clone git@github.com:SteelCompendium/draw-steel-elements.git "$REL"
git -C "$REL" checkout --detach "$SHA"
git -C "$REL" rev-parse origin/develop          # must print $SHA; if develop has moved on, stop and ask
grep '"version": "7.0.1"' "$REL/manifest.json"  # must print one line

# 2. Build (the plugin's own devbox, node 24)
devbox run -c "$REL" -- bash -c "cd $REL && npm ci && npm run build"
sha256sum "$REL/main.js" "$REL/styles.css"
#   expect main.js    eea54dfe58f8af44c3b3fe963d821d070a4eeb97431436976f1a132969447082
#   expect styles.css cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1   (same as 7.0.0)

# 3. Publish the release FIRST. GitHub creates the tag 7.0.1 at $SHA.
gh release create 7.0.1 "$REL/main.js" "$REL/manifest.json" "$REL/styles.css" \
  -R SteelCompendium/draw-steel-elements \
  --target "$SHA" --title "7.0.1" --latest --notes-file "$NOTES"

# 4. Check it: 7.0.1 is Latest, not a pre-release, with three files
gh release list -R SteelCompendium/draw-steel-elements -L 3
gh release view 7.0.1 -R SteelCompendium/draw-steel-elements --json tagName,isPrerelease,assets --jq '{tagName, isPrerelease, assets: [.assets[].name]}'

# 5. Move main up to the release. From here Obsidian offers 7.0.1 to users, and the docs deploy starts.
git -C "$REL" push origin "$SHA:refs/heads/main"

# 6. If Obsidian's review does not re-scan 7.0.1 by itself, re-submit it on community.obsidian.md.
```
