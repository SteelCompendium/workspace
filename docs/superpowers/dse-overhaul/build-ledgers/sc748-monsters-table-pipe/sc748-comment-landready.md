**Iron Jaws and Net Trap now come out as whole abilities, and the build warns about the next typo of this kind.** Nothing needed from you. The site and data change at your next deploy.

**Iron Jaws** (Gnoll Malice) is one ability again, with its effects and its Agility test. It was split in two.

**Net Trap** (Lizardfolk Malice) has its keywords, usage, distance and target back. They were stuck in the effect text.

The fixes also show on the 18 gnoll and lizardfolk statblock pages that include the malice features.

Two more typos turned up in the Monsters book and are fixed:

- "Absence of All Light" (Gloom Dragon) had a table divider with no closing pipe. It did no visible damage.
- "Claw and Blade" (Ashen Hoarder) ended its effect with two stray pipe characters, which were published.

**The warning:** I chose to warn about a broken table row, not to accept it, because an accepted row would still ship as a broken table in the markdown files. `gen`, which every deploy runs, now prints the file and line. It does not stop the deploy. A test also fails if any of the four books contains such a row.

Details: steel-etl `4100447`, `7854560`, `bd122b4`, `c29e442`. All steel-etl tests pass, the four books give no warnings, and an independent review found nothing blocking. No SCC codes changed, and there is no commit to the v2 repo.
