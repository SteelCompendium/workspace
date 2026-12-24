Search now finds the echelon text of the Demons, Rivals, Undead and War Dogs groups, and each group's Browse page shows it. It is ready to land and will appear on the site at your next deploy. Nothing is needed from you.

Each group's page now has the book's text under "1st Echelon", "2nd Echelon" and so on, above that echelon's cards. This is the Demons page:

{{IMG:sc345-demon-1st-echelon.png}}

Searching for "vampires and sunlight" now opens that sidebar on the Undead page:

{{IMG:sc345-search-vampires-and-sunlight.png}}

I put the text on the Browse pages rather than sending search to the book, so people browsing monsters can read it too. The cards sit further down the page as a result. Undead's Bonecage and Lithgekh text moved from the top of the page to the 4th Echelon, where it belongs in the book. The unified data's four group pages carry the text as well.

Two other bugs turned up and are filed in Backlog:

- SC-764: 14 links on the site open the wrong page. One is new with this change: "Mournlings" on the Undead page.
- SC-765: the Rivals page has no card for "Rival Malice (Level 1+)". This was already so.

---

**Details**

- Cause: the ETL left the echelon sections out of the group pages, because they are typed containers with no page of their own.
- Text that search could not reach on the Monsters page: 82 blocks (3,855 words) before, 0 after. An independent review matched all 16 sections to the book source.
- steel-etl tests pass. The search bench passed before the final rebase, with the right page first for 98.2% of queries. After the rebase the four pages are byte-identical, so it was not rerun.
- Commits: steel-etl `ddbebbd`, workspace `4fe706c6`.
- v2 has no commit, because pushing it deploys the site. A corrected comment in `v2/site.yaml` and three new search test cases are saved as `sc345-v2.patch` in the effort's ledger, to apply with or after the deploy that carries this change.
