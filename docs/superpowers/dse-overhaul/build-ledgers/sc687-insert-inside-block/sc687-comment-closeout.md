Closed as built: an insert with the cursor inside an existing block or the note's properties writes nothing and shows a message. Nothing is needed from you.

Scott ruled on 2026-12-12 to "go with the recommended approach", so the three calls in the comment above stand: the insert is refused (not moved below), the two messages keep their wording, and a note that starts with an unclosed `---` is not treated as properties.

The fix is already on dse `develop` (landed at `bb3a3d10`, now part of `326bc19c`), so no new code and no change to the staged 7.0.0 sha. The leftovers stay where they were filed: SC-676 (the `/ds` list still appears in those places) and SC-692 (several cursors).
