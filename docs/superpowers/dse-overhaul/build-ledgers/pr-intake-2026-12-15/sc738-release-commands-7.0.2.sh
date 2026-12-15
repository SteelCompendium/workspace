# SC-738 — DSE 7.0.2 release (supersedes the SC-737 kit). Run step by step on Scott's go
# ("then release 7.0.2", given 2026-12-15). Same shape as 7.0.1 (SC-736) and 7.0.0 (SC-11).
#
# 7.0.2 = SC-737 maintenance (bd07269a) + nine community PRs squash-merged in this order:
#   #304 2d39cea3, #302 5ebe709f, #301 cb63558d, #305 7f4afca7, #303 bf864c4a,
#   #306 1ab7cd1a, #307 475b11dd, #308 6a2c5b02, #300 7087d454      (#309 left out)
#   -> develop tree must be 94abee38046b679478ecc569a3144decedc93f8d (the gated tree)
# then the SC-738 docs commit (CHANGELOG + two doc sentences) landed on top of that.

SHA=59292597d7e1c113868addb794f5382dae9910f3   # dse develop after the SC-738 docs commit landed (filled in by the dispatcher)
NOTES=/home/scott/code/steelCompendium/workspace/.superpowers/sdd/pr-intake-2026-12-15/sc738-release-notes-7.0.2.md
REL=/tmp/dse-7.0.2-release        # must not exist yet

# 1. Clean clone at the release sha, and check it
git clone git@github.com:SteelCompendium/draw-steel-elements.git "$REL"
git -C "$REL" checkout --detach "$SHA"
git -C "$REL" rev-parse origin/develop          # must print $SHA; if develop has moved on, stop and ask
grep '"version": "7.0.2"' "$REL/manifest.json"  # must print one line

# 2. Build (the plugin's own devbox, node 24). The build itself fails if fs/eval ever comes back.
devbox run -c "$REL" -- bash -c "cd $REL && npm ci && npm run build"
sha256sum "$REL/main.js" "$REL/styles.css"
#   expect main.js    06527260a69487b3a7b92fc994c2353f79d6eddd087d152363838955988e0f82
#   expect styles.css 0e8d6e3c05fc991bebfd0db80e7a861fdc4ce4859e71598209c4412b953ed536   (changed by #300; was cd9f2a2b… in 7.0.1)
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
