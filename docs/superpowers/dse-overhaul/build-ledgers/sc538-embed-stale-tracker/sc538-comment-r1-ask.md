**Ask: pick how DSE should handle this. It turns out to be an Obsidian bug.** I recommend option 1 with option 2 as its fallback, built after SC-537 lands. Reply "1+2", "2 only", or something else.

**What we found.** An embedded note in Obsidian stops updating when the note goes back to text the embed showed when it was first drawn. Undo is the everyday way to hit it: edit the tracker note in another pane, then press Undo. The embed keeps showing your edit, and the next click on that tracker is refused with "…the block changed on disk first."

{{IMG:sc538-r1-u2-stock-undo-lp-stale.png}}
*Live Preview after the Undo. The embed still says "Hero 01x"; the file says "Hero 01". A click on any control in this card is refused.*

The Reading-to-Live-Preview switch in the original report was not the cause. A note that stays in one mode goes stale too: 4 of 4 runs in Live Preview, 3 of 3 in Reading view.

**It is not ours.** A plain note embed with no DSE in it goes stale the same way: 12 of 12 runs. Obsidian's embed reloads only when the new text differs from the text it first loaded, and it never updates that copy. DSE's refusal is correct: the card it shows no longer matches the file, so writing would risk the wrong block.

**Options**
1. **Redraw stale embedded cards.** When a note is written, DSE checks every tracker card embedded from that note. Any card that no longer matches the file is redrawn from the file. The card is fresh before you click, but plain text around it inside the embed stays stale until the host note is reopened, because that text is Obsidian's. Medium risk: it has to match each card to the right block. It touches the same code as SC-537, which is running now, so it would be built after SC-537 lands.
2. **Recover after a refused click.** When a click is refused inside an embed, DSE redraws the card from the file and shows a clearer notice ("this embed was out of date and has been refreshed; click again"). Your click is still lost, but the card is right for the second try. Low risk. On its own it can land sooner.
3. **Report it to Obsidian** whatever we pick. The fix on their side is one line: we tested that updating the embed's copy of the text makes every case work, 16 of 16. I can draft the forum post for you to submit.

With 1+2, option 1 handles almost every case and option 2 catches the rest, where DSE cannot tell which block a card belongs to.

---
Mechanics (from the r1 report, Obsidian 1.15.0, dse develop `88cb7db9`):
- Ticket sequences: stale and refused 8/8 (in-app write and disk write). Host note closed while the tracker changes: fresh 4/4. Tracker gets text the embed never showed: fresh 16/16.
- Obsidian's markdown embed component checks `onFileChanged(...){ ... i!==this.data && !this.dirty && this.loadFileInternal(i,r) }`. `this.data` is set on first load and on `save()`, never on reload.
- DSE side: `resolveWriteTarget` finds no block with the stale card's body in the file, so the write is dropped (`ReadingModeBlockHost.ts:678-680`) and the notice shows (`:732`). No DSE view was held too long.
- Report and logs: `.superpowers/sdd/sc538-embed-stale-tracker/sc538-r1-repro-report.md`.
