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
