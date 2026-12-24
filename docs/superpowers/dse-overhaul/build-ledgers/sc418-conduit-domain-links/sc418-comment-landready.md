The Conduit's domain tables now open the Conduit's own features, not the Censor's. This is ready to land; nothing is needed from you.

The screenshot shows the Conduit's 4th-level Domain Feature page after the change. All twelve rows are links, and each feature below the table uses the Conduit's rules (Intuition and Healing Grace, where the Censor uses Presence and My Life for Yours).

{{IMG:sc418-conduit-level4.png}}

**The decision the ticket left open.** I gave the Conduit its own codes for its twelve 4th-level domain features, such as `feature.conduit.level-4/blessing-of-life`. It already had its own at 1st and 7th level, and the two classes' rules differ. Codes are permanent once they are published, so if you want this done another way, say so before the next deploy.

**What else changed in the Heroes book**

- The fault was wider than the ticket listed: 32 links in the Conduit chapter went to the Censor, and all of them are fixed.
- The Talent chapter had the same fault. Four links (Psionic Augmentation, Psi Boost, Force Augmentation) opened the Null's features and now open the Talent's.
- Nine domain table rows that had no link now have one: six Conduit, three Censor.
- Eight "triggered action" links in the Conduit chapter now open the general rule, not the Conduit's own Triggered Action feature. "A ray of morning light" is no longer a link.
- The book's wording is unchanged.
- A test now fails if a link in a class's section goes to another class's feature when that class has its own by the same name.

**Filed separately, all of it older than this change**

- SC-756: ordinary phrases such as "divine power" that link to a class feature.
- SC-757: Domain Feature cards in the Browse listings show text from one of the nested features.
- SC-758: index files list same-named entries in a different order on each run.
- [DSE #354](https://github.com/SteelCompendium/draw-steel-elements/issues/354): the plugin's migration sends eleven old Conduit notes to the Censor's version. It can only be fixed after a data release that includes the new pages.

The site changes at your next deploy. No v2 commit is part of this.

---

Mechanics: steel-etl `66b41e1`, `709daea`, `0a3984f` on main `6ffde40`; workspace `2fbc802f`, `c3584818` (AGENTS.md, CHANGELOG.md, docs/scc-log.md, docs/scc-reference.md). The registry goes from 3,097 to 3,109 codes (heroes 1,975); none removed or renamed. All 8 test packages pass, and the data and site builds print no warnings. An independent review rebuilt everything, checked all 72 domain table rows, and found nothing that needed fixing.
