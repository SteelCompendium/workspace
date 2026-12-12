# SC-11 — DSE 7.0.0 release. Scott runs this, step by step. No agent runs steps 3 or 5.
# Paste into a bash shell from any directory.

SHA=cc14c530dbcbbaac53898318804577476420e176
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
#   expect main.js    4604d97cbd0bad6eb3e1d696cc3507a9dd4a9a5d7b1d918b8d822e2c092312ce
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
