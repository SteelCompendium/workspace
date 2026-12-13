# SC-11 close-out report (worker)

Summary
- STATUS: DONE. Base `08bb55cd` (origin/main did not move). Worktree `/home/scott/code/steelCompendium/worktrees/sc11-closeout`, branch `sc11-closeout`. Local commits only, no push.
- Commit 1 `a85a2aff` docs(changelog): `CHANGELOG.md` gets a new `## 2026-12-13 — DSE plugin 7.0.0 released (draw-steel-elements 2822d4ab)` section. #83 and #84 bullets added (right after the SC-733 bullet, #84 first).
- Counts: bullets before = 212; Unreleased after = 8; 7.0.0 section after = 206 (204 moved + 2 new); 212 = 8 + 206 - 2. Verified with a sorted-line diff of old vs new file: only the 2 new bullets (+continuation lines), the new header and heading changes differ; no bullet lost or duplicated; everything below the Unreleased/7.0.0 sections (`## 2026-12-12` onward) is byte-identical.
- Commit 2 (handoff + ledger snapshot): see git log in the worktree; handoff changed in 3 places (below).
- Heading edits (not bullets): `### Added (pending plugin 7.0.0 release)` became `### Added` in the 7.0.0 section; `### Internal` / `### Fixed` sub-headings mirrored into whichever section has bullets under them; the second consecutive `### Internal` in Unreleased was dropped (the two Internal runs there merged into one).

Stayed in Unreleased (8):
1. Site: the home pages say the project is no longer actively developed.
2. v2 site: the display face is now Cinzel, at the weight the design always wanted (SC-325)
3. Display headers: the outline now scales with size (SC-315) (site)
4. Filter abilities by condition (SC-90) (site)
5. Site: crest glyphs optically centered (SC-129)
6. SC-4 (D2/D3 polish) audited to closure -- AMBIGUOUS: audit/closure record of dse items, "No code changed"; kept in Unreleased
7. Circle of Storms minions were missing their essence-cost traits (SC-137) (data)
8. Portfolio Champion Level 10 advancements are labelled again (SC-138) (data)

Judgment calls that MOVED (flagging in case the owner disagrees): "Parity gate now catches wrong-polarity backgrounds (SC-126)" (plugin/site parity test harness), "Draw Steel Elements visual-harness coverage", "Draw Steel Elements font token vocabulary (SC-105)" (plugin CI/tests/internal), and the four untagged "Fixed:/Edits in Reading view" sidebar/save bullets (plugin). The r1 survey had classed some of these as "internal, not carried" to the dse changelog; I moved them because they describe the plugin.

Handoff (`docs/handoffs/HANDOFF.md`): 08bb55cd already had the "7.0.0 RELEASED" paragraph (kept). Changed: (1) removed the stale "- SC-11 (cut the release), which is Scott's." from the 2026-12-11 "Still open" list; (2) the RELEASED paragraph's "Resumed SC-11 owner ... for close-out" now says the owner closed it out, SC-11 closed, with GitHub's publish time 2026-12-13T01:30:29Z; (3) "Active efforts" entry "7.0.0 NOT cut ... no agent action pending" now says DONE (released 2026-12-13T01:30:29Z, tag 2822d4ab, main = develop; SC-11 closed). The NEVER TAG OR RELEASE banner is untouched. Older dated sections (2026-11-27 "Not queued: SC-11", etc.) left as history.
