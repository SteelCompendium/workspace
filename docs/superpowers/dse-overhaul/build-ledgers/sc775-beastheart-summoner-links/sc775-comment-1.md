The project labels on all 27 Beastheart and Summoner treasures are now links, and so are the other mentions the ticket lists. This is ready to land and goes live with your next deploy. Nothing is needed from you.

**Visible change on the Heroes treasure cards:** they now show "Prerequisite" and "Source" lines, as the Beastheart and Summoner cards already did.

{{IMG:sc775-r2-cards-after.png}}

The card code found those labels only when they were plain text. The Heroes labels are links, so 97 Heroes cards had never shown the two lines, and linking the other two books would have removed theirs as well. The same fix separates seven Beastheart cards, such as Precious Collar, where several fields ran together.

**Links beyond the ticket's list:**

- a fifth "See Perks in Draw Steel: Heroes", at Summoner line 3159
- the characteristics on Beastheart's project roll lines, such as "Reason or Intuition"
- "Follower Types" and "Attract Followers" in Heroes, and the "Minions" section of Monsters, all named in the Summoner book
- the elementalist class, at Summoner line 495

**Follow-ups, both in Backlog:**

- SC-776: the rest of the Beastheart book never had a full linking pass, so most rules terms in its abilities, features and treasures are still plain text.
- SC-778: four Heroes treasure cards lose the closing quote mark at the end of their description. This is an older fault.

**Details:** 155 links added, 94 in Beastheart and 61 in Summoner. The text of both books is otherwise identical, and no SCC code was added or changed. An independent reviewer rebuilt the site and checked the links and cards. steel-etl `f029984`, workspace `5e43f192`. There is no v2 source change.
