The preview cards on the Beastheart companion page no longer hold broken links. Nothing is needed from you. The change is ready to land and goes live with your next deploy.

The 14 skill names, and "Elementally Attuned" on the drake's card, are now plain text. Clicking a card still opens that companion's page, and the same links work there.

{{IMG:sc768-after.png}}

*The page from a local build, with "Secondary" turned on so that Skills shows. It is off by default.*

**Why plain text and not corrected links:** the whole card is already one link to the companion's page, and it covers anything inside it. A mouse click on "Sneak" opened the companion's page even before this change. The broken addresses were reached by keyboard and by link checkers. Preview cards are designed to hold no other links, and no other creature's card has any. Making the skill names clickable would need a change to the site's CSS.

**Details**

- Cause: the cards reused the links from each companion's own page, which is served one folder deeper than the page that lists the cards.
- Commits: steel-etl `478caf4`, workspace `997f585b` (changelog).
- Comparing the generated site before and after, only this page differs, and its text is the same. The data files are identical.
- An independent review rebuilt both versions and confirmed this. The comparison was repeated after a rebase onto SC-766, with the same result. The review also checked all 704 creature preview cards on the site: each holds one link, and it works. All tests pass.
- While checking this, the reviewer also found broken links in the downtime project text. Those were already filed as SC-769.
