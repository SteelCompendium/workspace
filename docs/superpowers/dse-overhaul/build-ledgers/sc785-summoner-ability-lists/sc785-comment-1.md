Ten ability cards on the Summoner Level 1 and Level 3 lists now show "Summoner's Range" as their distance, instead of `Summoner&#39;s Range`. This is ready to land and goes live with your next deploy.

{{IMG:sc785-r1-level3-after.png}}

**The scrambled layout in the ticket is not on the live site.** I checked both live pages today: the cards are whole, and only the distance text is wrong. The empty boxes and the one-letter-wide card appear only when the site is built locally, because devbox has an older Python than the build of the live site. With this fix, local builds are right too.

**Three new tickets, all in Backlog:**

- SC-790: devbox and the live site's build use different Python versions, so a local build can show faults the site does not have, or hide real ones.
- SC-788: the copy-link and pin buttons cover the end of the title on these two pages, as you can see in the image. Other pages with long titles probably have it too.
- SC-791: some short searches, such as `lt`, show codes like `&lt;` in the results.

I also filed SC-789 and canceled it the same day, because it assumed the scrambled pages had gone live.

**Details:** the code that puts numbers in bold also put the 39 of `&#39;` in bold. It now finds the numbers before the text is escaped. Nothing else on the site or in the data files changed. An independent reviewer built the site from both versions and compared them. steel-etl `4731c3a`, workspace `1b183ff3`.
