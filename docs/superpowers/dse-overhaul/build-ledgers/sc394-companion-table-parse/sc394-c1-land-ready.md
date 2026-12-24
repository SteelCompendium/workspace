Companion cards now get their stats from the same frontmatter fields as every other statblock, and the table parser is gone. The change is reviewed and ready to land. Nothing is needed from you.

Removing the parser changed nothing on the site: a full build before and after is identical across all 7,310 files, including `Browse/monster/companion/beastheart/**`.

**One visible fix comes with it, in its own commit.** On all 14 companion pages, the small header that appears as you scroll was showing raw link code, such as `Skills [Sneak](../../../skill/intrigue/sneak.md)`. It now reads `Skills Sneak`. The same cards also appear on the Beastheart class page and in the Beastheart book chapter, so those are fixed too. Readers will see this after the next deploy.

**The page body is still used for two things.** The frontmatter holds plain text only, but the cards link every companion's skill, and the drake's immunity links to Elementally Attuned. The site takes those links from the page text by matching the words, not by reading the table. The abilities also still come from the page's own sections, as before.

---

- steel-etl: `6c2c320` (parser removed), `ca89003` (mini header fix), `bf10776` (stronger test). Workspace: `f1f01694`, `80508b8a` (changelog, `DESIGN.md`, pointer). No v2 source change.
- Tests: 1,200 pass, 0 fail (1,197 before).
- The independent review rebuilt the site from scratch and got the same result: 0 files differ from the parser removal, and the header fix changes 16 files, in the mini header only.
