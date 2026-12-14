# SC-737 — DSE 7.0.2 release. Scott runs this, step by step. No agent runs steps 3 or 5.
# Paste into a bash shell from any directory. Same shape as 7.0.1 (SC-736) and 7.0.0 (SC-11).

SHA=bd07269a58000a15063c12a0cee1e7db45b98297  # dse develop after SC-737 lands (if landing rebased, use the new develop sha)
NOTES=/home/scott/code/steelCompendium/workspace/.superpowers/sdd/dse-review-warnings-701/sc737-release-notes-7.0.2.md
REL=/tmp/dse-7.0.2-release        # must not exist yet

# 1. Clean clone at the release sha, and check it
git clone git@github.com:SteelCompendium/draw-steel-elements.git "$REL"
git -C "$REL" checkout --detach "$SHA"
git -C "$REL" rev-parse origin/develop          # must print $SHA; if develop has moved on, stop and ask
grep '"version": "7.0.2"' "$REL/manifest.json"  # must print one line

# 2. Build (the plugin's own devbox, node 24). The build itself fails if fs/eval ever comes back.
devbox run -c "$REL" -- bash -c "cd $REL && npm ci && npm run build"
sha256sum "$REL/main.js" "$REL/styles.css"
#   expect main.js    53d6b11f41b6f7f63f1f82c2cde3fe651f200e43f807a64a8126b9b1d15afd96
#   expect styles.css cd9f2a2b0a5dff987b423edb6159d31c5b4f2a597e187e530515a2f6befb49d1   (same as 7.0.0 and 7.0.1)
grep -c 'require("fs")' "$REL/main.js"          # must print 0

# 3. Publish the release FIRST. GitHub creates the tag 7.0.2 at $SHA.
gh release create 7.0.2 "$REL/main.js" "$REL/manifest.json" "$REL/styles.css" \
  -R SteelCompendium/draw-steel-elements \
  --target "$SHA" --title "7.0.2" --latest --notes-file "$NOTES"

# 4. Check it: 7.0.2 is Latest, not a pre-release, with three files
gh release list -R SteelCompendium/draw-steel-elements -L 3
gh release view 7.0.2 -R SteelCompendium/draw-steel-elements --json tagName,isPrerelease,assets --jq '{tagName, isPrerelease, assets: [.assets[].name]}'

# 5. Move main up to the release. From here Obsidian offers 7.0.2 to users, and the docs deploy starts.
git -C "$REL" push origin "$SHA:refs/heads/main"

# 6. Obsidian's review re-scans a new release on its own; if the plugin page still shows 7.0.1, press
#    "Check for new releases" on community.obsidian.md (needs a community-site login).
