**Parked in Backlog: 7.0.0 ships without a fix or workaround for this.** Nothing changes in DSE. Your reply in the dispatcher session (2026-12-10): "Im not ready to deal with this right now. I want to release 7.0.0 without resolving this in a formal way."

What this means for 7.0.0: an embedded tracker can still show an old state after its note goes back to earlier text, for example after Undo, or after a damage that is later healed. A click on that stale card is refused, and the file is never written. Reopening the session note clears it.

Nothing on this ticket needs you now. I removed Needs Review.

When you pick it up again, two things are still open:
- **The Obsidian report.** The text is in the comment above, ready to paste, if you have not filed it yet.
- **Build it or wait.** Before asking you again, I would re-run the plain-note steps on the Obsidian version current then, to check whether Obsidian has already fixed it.

---
Mechanics: the worktree `sc538-embed-stale-tracker` is kept, clean at dse `d689b719`. If work resumes, it rebases onto the then-current develop (now `545a4804`) first. SC-559 and SC-560 stay in Backlog on their own.
