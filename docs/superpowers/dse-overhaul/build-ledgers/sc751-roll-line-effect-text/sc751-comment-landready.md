**Laser Lancet and Flashing Fangs now have their roll in the roll field, and their site cards show it as a power roll.** Nothing needed from you. The site and data change at your next deploy.

The published value is `roll: "2d10 + highest characteristic"`, the book's own wording. Three Summoner retainer abilities, such as Diabolic Probe, already publish the same text.

The site cards had the same mistake in a separate piece of code, so I fixed both. The roll used to be a loose bold line above the results. It is now the heading of the results box.

Laser Lancet, before:

{{IMG:shot-time-raider-mind-healer-before.png}}

Laser Lancet, after:

{{IMG:shot-time-raider-mind-healer-after.png}}

Flashing Fangs, after:

{{IMG:shot-vampire-rebel-after.png}}

Details: steel-etl `e9b8770` and `6ffde40`. All steel-etl tests pass. An independent review compared the full output before and after: only these two abilities, and the pages that contain them, changed. No SCC codes changed, and there is no commit to the v2 repo.
