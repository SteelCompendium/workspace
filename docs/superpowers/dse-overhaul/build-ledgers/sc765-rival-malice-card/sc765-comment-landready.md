The Rivals page now has a card for "Rival Malice (Level 1+ Malice Features)", and the card opens its page. Nothing is needed from you. The change is ready to land and goes live with your next deploy.

The card sits under the introduction, above "1st Echelon". That is where the book has it.

{{IMG:sc765-rivals-after.png}}

*The Rivals page from a local build. The Malice card is under the end of the Rival Ancestries table. The local build uses a fallback font.*

Any monster group with echelons now lists what sits in its own folder. Rivals is the only group where that changes the page today.

**Filed separately**

- The Rivals page also leaves out the Rival Summoner's minions (SC-766).
- 15 links on the Beastheart companion preview cards open a missing page (SC-768). They were broken before this change.

**Details**

- Cause: the page builder skipped a group's own files as soon as the group had echelon folders.
- Commits: steel-etl `ec86f60`, workspace `ce8461cc` (changelog).
- Comparing the generated site before and after, only the Rivals page differs, by this one card. The data files are identical.
- An independent review rebuilt both versions and confirmed this. All tests pass.
