Ability list cards now say "Free Triggered Action" on all 19 free triggered actions, For the Pack! among them. This is ready to land and goes live with your next deploy.

{{IMG:sc782-r1-list-card.png}}

**I also fixed two things the ticket did not ask for.** Tell me if you want either one left out.

- Four free maneuvers (Distraction Tactics, Blitz Tactics, Time Bomb and Make Peace With Your God!) said "Maneuver", even on their own pages. They now say "Free Maneuver" on the cards and the pages.
- This One's Yours (Beastheart, Level 2) was marked as an ordinary triggered action in our source, although the book calls it free. Its card, its page and the data files are now right.

**Search & Filter on the Features page needs a v2 push.** It draws its own cards, so it keeps the old labels until you apply `sc782-v2.patch`, before or after the deploy. The dispatcher keeps it with this ticket's ledger, under `docs/superpowers/dse-overhaul/build-ledgers/`. The Action filter works as before: "Triggered Action" still finds both kinds.

**The longer label squeezes some names on wide screens.** At 1440 px, 14 of the cards gain a line, and this is the worst one:

{{IMG:sc782-r1-narrow-title-worst-case.png}}

I left the layout alone, because other cards share it. SC-786 covers it.

**Older faults found on the way, both in Backlog:**

- SC-785 (High): the Summoner Level 1 and Level 3 ability lists are broken on the site, with a collapsed layout and HTML shown as text. Level 3 also has empty boxes.
- SC-787: This One's Yours says "Main Action" where its card sits inside a larger page, such as the Beastheart class page.

**Details:** no SCC code changed. An independent reviewer rebuilt the site and compared every ability's card with its page and with the book. steel-etl `222024e`, workspace `c6520d1c`.
