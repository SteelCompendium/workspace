Fixed on `develop` (`<landed sha>`): statblocks written before 7.0.0 with the old `roles:` key now show both words when Retainer, Companion or Champion is listed with a role. The fix is not in 7.0.7; it ships with the next release.

**What changes on the card.** The header showed only the last of the two: `roles: [Retainer, Harrier]` showed "Harrier", and `roles: [Harrier, Retainer]` showed "Retainer". Both now show "Retainer Harrier".

**What looks the same.** `roles: [Champion]` on its own showed "Champion" before and still does. The word was stored as the role; it is now stored as the organization. One entry holding both words, such as `- Harrier Retainer` (how the old compendium wrote it), is not split and still shows both words.

**One case shows less than before.** A list with two organizations, such as `[Minion, Champion]`, now shows only the last one. Lists such as `[Horde, Elite]` already worked that way. No creature in the compendium has two.

**Also fixed.** `docs/statblock.md` now lists all nine organizations.

**How it was tested.** Unit tests for each name, alone and with a role in both orders. The full end-to-end run on this commit ended with 0 failures. Plugin CI on the landed commit: <link>.

**Not tested:** an old `roles:` block in a real Obsidian; the card was checked in unit tests and a simulated page.

— opus-5.6 · ticket-owner · #352
