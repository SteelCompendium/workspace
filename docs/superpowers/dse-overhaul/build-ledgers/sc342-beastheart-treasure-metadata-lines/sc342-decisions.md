# SC-342 decisions ledger

Ticket: in the Beastheart book source, several treasures have two or three project fields run together on one line, for example `**Keywords:** Heavy Weapon, Magic **Item Prerequisite:** The horns of a minotaur **Project Source:** …`. On the site they show as one run-on paragraph. The ticket says: "**Fix:** split each merged line into separate `**Field:** value` paragraphs, the way Scorpion Tails and Glancing Bow already are. It's a source-only edit." It also asks to check whether the data fields picked up the trailing text.

Worktree (W) `/home/scott/code/steelCompendium/worktrees/sc342-beastheart-treasure-metadata-lines`, branch `sc342-beastheart-treasure-metadata-lines` in every submodule. Bases: steel-etl 58a0654, workspace f29263fd.

## Scott

- 2026-12-25 (via the dispatcher's launch message, not a ticket comment): he is unavailable this session. The owner makes the calls, records them here and on the ticket, and flags what he may want to veto. Never deploy, tag, release, or push v2; a v2 change is saved as a patch in this folder.
- No comments on the ticket as of 2026-12-25.

## Facts (owner, at steel-etl 58a0654)

- The ticket's nine Beastheart line numbers are still right: 2476, 2550, 2572, 2594, 2636, 2653, 2694, 2711, 2713 (eight treasures; 2711 and 2713 are both Longclaw). The labels are links now (SC-775). A scan of all four books with links stripped finds no other merged project fields in the Beastheart, Monsters or Summoner books.
- The same scan finds one in Heroes, line 24192, in Portable Cloud: `**Item Prerequisite:** An ounce of undead flesh. **Thunderhead Cloud:** Small lightning bolts…`. The first part belongs to Noxious Cloud; Thunderhead Cloud is the next variation and should start its own paragraph.
- The data fields were already right: `extractLineFields` (`steel-etl/internal/content/perk.go`) splits several fields on one line. Precious Collar, Horned Champion and Longclaw were checked in the generated data. So the frontmatter must not change; only bodies do.

## Owner rulings

- R1: split the nine Beastheart lines, one field per paragraph, field order and text unchanged.
- R2: split Heroes 24192 before "Thunderhead Cloud" as well. Same fault, one line. (Outside the ticket's title; Scott may veto.)
- R3: the parser keeps its support for several fields on one line, and its tests stay. Only comments that say the books are written that way get corrected.

## Progress

- 2026-12-25: ticket to Awaiting, worktree created, round 1 brief written.
- 2026-12-25: round 1 dispatched (implementer). Reviewer brief written: sc342-r1-reviewer-brief.md.
- 2026-12-25: round 1 done, steel-etl 0a41049 on 58a0654, superproject d02c92d9 on f29263fd. The author reports: 12 breaks in Beastheart, 1 in Heroes, text otherwise identical; frontmatter unchanged; 12 site pages changed, no card text changed; gates pass. Owner looked at the Horned Champion "after" screenshot: each field on its own line.
- R4: two more lines in Heroes have the same fault. FOLDED IN (Scott may veto with R2):
  - 25780, Third Eye Seeker: `**5th Level:**` follows the 1st Level text on one line. Here the data is wrong too: `level_effects` has no `5th`, and `1st` holds both texts. The split fixes both, so this treasure's data fields are meant to change.
  - 6370, Blessing of Fortunate Weather (Conduit, storm domain): `**Overcast:**` follows `**Foggy:**` on one line.
- Owner scan of all four books (any bold label ending in a colon in mid-line, tables excluded) at 0a41049: only those two are left.
- 2026-12-25: round 2 (R4) sent to the same implementer.
- 2026-12-25: round 2 done, steel-etl c0c9fb6 (second commit, on 0a41049), superproject 4856098f on f29263fd. The author reports: Third Eye Seeker's `level_effects` now has 1st, 5th and 9th, each with its own text; 18 site pages changed in all; the Blessing of Fortunate Weather card is the only card changed; gates pass.
- R5: Blessing of Fortunate Weather's `effects[0].effect` gains the same paragraph break in JSON and YAML. ACCEPTED: the field is the body text, so this is the fix itself.
- The `cb2f05c` build stamp in the screenshots' footer is v2's committed deploy stamp, not a wrong build.
- 2026-12-25: independent review dispatched on c0c9fb6 / 4856098f, brief sc342-r1-reviewer-brief.md.

## Review (2026-12-25)

Independent review of c0c9fb6 / 4856098f: LAND, no findings. Its own build matches the author's output; all 6,705 built pages have the same text as the base, 18 differ in paragraph breaks; Portable Cloud's fields unchanged; Third Eye Seeker's three level texts right; all gates pass. The report came as a message, so there is no report file.

- R6: the Sailor career's Inciting Incident table has lost its cells (Heroes 4098 to 4103). Older, a different fault. FILED as SC-803 (Backlog, Low, related).
- LAND-READY: steel-etl c0c9fb6 on 58a0654 (two commits), superproject 4856098f on f29263fd. Both bases are still origin/main. No v2 change. Ticket comment: sc342-comment-1.md. If SC-802 or SC-314 lands first, rebase; CHANGELOG.md is the likely conflict.
