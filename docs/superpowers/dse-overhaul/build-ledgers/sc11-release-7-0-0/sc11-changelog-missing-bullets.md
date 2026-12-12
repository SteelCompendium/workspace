# SC-11 — dse CHANGELOG 7.0.0: missing bullets (ready to paste)

Survey worker r1, 2026-12-12, against dse `origin/develop` 294372be. Source of every bullet except SC-417:
the workspace `CHANGELOG.md` `## Unreleased` entry of the same key, reworded to the dse style (`[TAG] **Head** (SC-N).`)
and trimmed of anything that only exists with the undocumented `experimental` switch on (sidebar, block edit form /
pencil, hero sheet, project/party/encounter, print preview). SC-417 is written from its commits (ae69587b, 91cf89fe,
d7ba6beb, be4f0029) and docs commit 0e0d2664; it is in neither changelog.

80 bullets in four blocks. Paste each block at the anchor named in its heading (line numbers are dse `CHANGELOG.md`
at 294372be, before any paste; paste bottom-up — Block D first — so the earlier anchors keep their line numbers).
Copy only the bullets, not the `##` headings or these notes.

Corrections to existing 7.0.0 text (not bullets; edit in place):
- line 1083: "`versions.json` pins pre-1.13 clients to 6.0.1" -> "6.0.2" (versions.json maps 6.0.2 -> 0.15.0; 6.0.1 is not in it).
- line 1331: "the way Draw Steel elements looked in 6.0.1 and earlier" -> "6.0.2 and earlier".
- line 1306: "a fuzzy search command ("Search compendium")" — no command has that name; the commands are
  "Insert Draw Steel: compendium reference" and "Insert Draw Steel: compendium block (snapshot)".

---

## Block A — paste directly ABOVE line 102 (the SC-679 bullet). rc.2-era fixes (landed after rc.1).

- [FIX] **A Counter block that holds plain text, a list or a lone number now shows an error and is left alone, and an empty Counter block is a counter at 0** (SC-672).
  A block with plain text, a bulleted list or a number in it used to draw a working counter at 0, and the first click on + replaced your text with `current_value: 1`.
  It now shows a plain error card ("Invalid data: the block must be a map of keys.") with no buttons, so the card can't change your note.
  An empty block (nothing inside the fence, blank lines, or only a comment) used to show a raw error ("Cannot read properties of null"). It now draws a counter at 0 with no name and no maximum, and the first click on + fills the block in (`current_value: 1`); a number typed into the box fills it in with that number.
  A comment inside an empty block goes on that first click, as it does for every block.

- [FIX] **Pressing - or + on a Counter no longer deletes the keys it does not use** (SC-671).
  Any change that saves a `ds-counter` block (the - and + buttons, a typed value, in Reading view and Live Preview) used to remove
  every line the counter does not know: your own notes in the block (`note_to_self: keep me`, `extra: {a: 1}`). They are now kept, with the same
  values (the block's layout may still change on a write: your extra keys follow the counter's own keys, except a key that is a number, like `2024:`, which moves to the top and comes back in quotes, `extra: {a: 1}` comes back as a
  block map, a comment in the block is still removed, and a flow list `[a, b]` is rewritten one item per line).

- [FIX] **Inserting a block no longer breaks it when the cursor is not on an empty line** (SC-675, also fixes SC-462).
  The Insert Draw Steel commands, the `/ds` pick and the compendium reference and full-block inserts now always give the block lines of its own: text before the cursor stays on the line above it, and text after the cursor moves to a line below it.
  Inside a callout every inserted line keeps the `>`. Inside a list item every line is indented under the item. A block inside a list item still can't save its changes yet.

- [FIX] **A Negotiation tracker that leaves Interest out now opens at Interest 2, and Reset no longer ends it** (SC-641).
  A block with no `initial_interest` and no `current_interest` (for example just `name:`) used to start
  at Interest 0, so it opened already over: "Negotiation over", with no appeals to make. It now starts at Interest 2
  (a Neutral NPC in the rulebook), with Patience 5 as before. Reset Negotiation goes back to the block's
  `initial_interest` / `initial_patience` when the block writes them, and otherwise to Interest 2 / Patience 5, so a
  block that only wrote its current standing (`current_interest`, `current_patience`) is live after Reset instead of
  ended. Reset adds no keys to your note. An Interest of 0 that you write yourself still counts as written. One thing
  to know: a note saved before this change with no Interest key at all reads as Interest 2 now, even if that
  negotiation had been played down to Interest 0. The Negotiation tracker page now says what a block that leaves
  these out starts at.

- [FIX] **"Collapsible by default" now takes effect on blocks that are already open** (SC-644).
  Switching the setting used to change nothing on screen until you reopened the note. Now a Collapse button comes
  or goes at once, and keyboard focus stays on the button you were on. A block that is collapsed when you switch
  "Collapsible by default" off is expanded, since it would have no button left to open it, and stays expanded when
  you switch the setting back on. A block's own `collapsible:` line still wins over the setting. "Start collapsed"
  does not change blocks that are already open: it applies to blocks drawn afterwards, when you open or re-render a note.

---

## Block B — paste directly ABOVE line 115 (the SC-563 `[STEEL]` bullet), i.e. right after the SC-569 bullet. Nov 10-15, before rc.1.

<!-- order inside: sync/settings; negotiation; montage; saving & identical counters; conditions; initiative; hover previews & compendium search -->

- [FIX] **Sync no longer offers to move your whole vault to the trash when the Destination folder is empty** (SC-643). With the Destination folder field cleared (or set to `/`), Sync treated the vault root as an old
  compendium folder and opened the "Existing compendium folder found" window, whose "Move old compendium to
  trash" button would have trashed every file in the vault. Now an empty or spaces-only Destination folder means
  the default folder, `DS Compendium` (the folder the field's placeholder shows), for Sync and for compendium
  links alike. A Destination that points at the vault root (`/`, `.`, `./`) or outside the vault (`..`) is
  refused: Sync and Migrate do nothing and show a Notice asking you to choose a folder. Spaces at the start or end
  of the folder name are ignored. The vault root is never offered for the trash, however it is reached.

- [FIX] **A failed compendium Sync no longer leaves an "Uncaught (in promise)" error in the developer console** (SC-646).
  When Sync failed (for example, the GitHub release lookup answered 404), you saw the "compendium sync failed" Notice, and the
  console also got an unhandled `Uncaught (in promise) Error: GitHub release lookup failed (HTTP 404)`. That no longer
  happens, whether Sync was started from the settings tab, the "Sync compendium" command, or the compendium search
  window's Sync button. The failure Notice and its one console line are unchanged.

- [FIX] **In the plugin settings, picking Custom in the statblock Preset dropdown no longer leaves it reading Custom when nothing changed** (SC-651).
  The dropdown only reads Custom when your statblock options match none of Steel card, Sourcebook or Index card:
  Custom is not a preset you can apply. Picking it used to leave the dropdown on Custom until you opened another
  settings page and came back, when it read Steel card again. The dropdown now goes straight back to the preset your
  options match (or stays on Custom when they match none), and nothing is saved.

- [FIX] **An outside change to the note no longer drops keyboard focus out of a Negotiation card** (SC-656).
  When Sync, another pane or another plugin changed the note while a control on a Negotiation card had keyboard focus, the card was redrawn and focus fell to the top of the page.
  Now focus stays on the same control in the redrawn card, in Reading view and Live Preview. The tier you picked for the current argument is kept too, so Complete Argument stays usable, unless the outside change altered that argument.
  When the focused control is gone or turned off in the redrawn card, focus goes to the nearest control (Complete Argument → the first Motivation chip; "Argument has already been made" and "Reuses a Motivation" → the Lie box), or to the card itself when nothing near it can take focus (for example, the outside change collapsed the card).
  Focus is never pulled into a card that did not have it, and when the outside change adds or removes a Negotiation block above, focus is not moved.

- [FIX] **A Negotiation's power roll counts only the Motivations, Pitfalls and modifier boxes the card shows as chosen** (SC-649).
  If the argument in the note named a Motivation or Pitfall the block no longer has (renamed or deleted in the YAML),
  no button showed as pressed, but the result tiers still used the Motivation (or Pitfall) table, a missing Motivation
  still greyed out Same Argument, and Complete Argument applied that table to Interest and Patience. The same happened with a hand-typed
  `reusedMotivation: true` when the Reuse box was drawn unchecked. The tiers, the Same Argument box and Complete
  Argument now follow what the card shows: a name with no matching Motivation or Pitfall counts as no appeal, and Reuse
  counts only when its box is checked. The reverse case is fixed too: checking Same Argument and then pressing a
  Motivation left the greyed-out Same Argument box drawn checked although the roll ignored it; it is now drawn
  unchecked while a Motivation is chosen. Opening the note does not change the YAML, and restoring a renamed
  Motivation's name makes it count again.

- [FIX] **In a Negotiation, the options menu opens beside its button when you use the keyboard** (SC-648).
  Tab to the options button (the three dots) and press Enter or Space: the menu with "Reset negotiation" appeared in the
  top-left corner of the Obsidian window, far from the card. It now opens right under the button, as it already did for
  a mouse click, in Reading view and Live Preview.

- [FIX] **In a Negotiation, the keyboard stays on the card after you press Complete Argument** (SC-642).
  Tab to Complete Argument and press Enter: the argument was recorded, but keyboard focus dropped to the page, so the
  next Tab started again from the top of the note. Focus now moves to the first Motivation button of the next argument
  (or the first Pitfall button, or the Lie box when there are none), in Reading view and Live Preview. A write while you
  are typing somewhere else never pulls focus into the negotiation.

- [FIX] **A Negotiation now handles two Motivations (or Pitfalls) with the same name, and ones with no name** (SC-640).
  With two Motivations both named "Higher Authority", the first appeal button on the Make an Argument tab was drawn
  empty and the first Spent button was blank; only the second worked. A Motivation with no name drew a bare "◆" that a
  screen reader announced as "Appeal to ". Two entries with the same name now share one labelled button, with a line
  under it saying so ("Higher Authority is listed twice; this chip stands for both."), and the Motivations and
  Pitfalls cards show the same note and keep every row. Each row's Spent button works on its own, the shared button is
  drawn spent when any of them is, and Complete Argument marks all of them. A Motivation or Pitfall with no name is
  labelled "Unnamed Motivation" / "Unnamed Pitfall" and its button works; the note keeps it without a name. Casing and
  extra spaces are ignored when names are matched ("power" is "Power"), including the names already chosen in the
  argument.

- [FIX] **In a Negotiation, the keyboard stays on the card after you choose Reset** (SC-639).
  Open the options menu (the ⋮ button) from the keyboard and choose Reset: the negotiation was reset, but keyboard
  focus dropped to the page, so the next Tab started again from the top of the note. Focus now returns to the ⋮ button
  of the reset card, in Reading view and Live Preview. A Reset never pulls focus into the negotiation when you were
  working somewhere else on the page.

- [FIX] **A Negotiation with a hand-typed value of the wrong type no longer shows a raw error or loses data, and its ending matches its seal** (SC-638).
  A number or true/false typed where text is expected (`name: 2024`, a motivation `name: 5` or `reason: 42`, `motivationsUsed: [5]`)
  is now read as text and written back as the same number or true/false you typed (not as quoted text). A block of the wrong shape (`motivations: foo`, `pitfalls: {a: 1}`,
  a motivation written `- Legacy` instead of `- name: Legacy`, a blank `-` item, `currentArgument: hello`, a text value for
  `motivationsUsed`) now shows a plain message naming the key (for example `Invalid data: 'motivations' item 2 must be an object.`)
  instead of `is not a function`, and the card cannot save, so the note is never changed (before, `- Legacy` and `currentArgument: hello`
  were silently replaced the first time you clicked). The seal and the ending now agree for fractional and junk standings:
  `current_interest: 0.4` is seal 0 and a hostile ending, `4.5` is seal 5 and a deal, and `current_patience: banana` is Patience 0 and a final offer.

- [FIX] **Writing to a Negotiation no longer deletes the keys it does not use** (SC-637).
  Any click that saves a `ds-negotiation` block (a Patience or Interest seal, a motivation or pitfall chip, Spent, Complete Argument,
  Reset negotiation) used to remove every line the negotiation does not know: your own notes at the top of the block
  (`note_to_self: keep me`) and any extra field on a motivation, a pitfall or the argument under way (`gm_note: ask about the sister`). They are now kept,
  with the same values, in Reading view and Live Preview (the block's layout may still change on a write: your extra keys
  follow the negotiation's own keys, at the top of the block and inside each motivation, pitfall and the argument; an argument's extra
  keys go when Complete Argument or Reset negotiation ends that argument; and a comment in the block
  is still removed, and a flow list `[a, b]` is rewritten one item per line).

- [FIX] **An outside change to the note while a Montage window is open now closes the window with a Notice and returns keyboard focus to the Montage** (SC-650).
  The windows are Log an action, the edit sheet of a logged action, Add a hero and Set limits; in Reading view and Live Preview.
  A change from outside (Sync, another pane, another app) that alters the Montage redraws it; the window used to vanish silently and focus fell to the top of the page.
  Now a Notice says "The note changed outside, so this window closed without saving" (what you typed in it is dropped, so it can never overwrite the outside change)
  and focus goes to the control in the redrawn Montage that you opened the window from, or the nearest one when that control is gone. A window opened with the mouse shows the Notice but moves no focus.
  A change elsewhere in the note that leaves the Montage alone keeps the window open, and the Montage's own saves and Escape are unchanged (no Notice).
  The same fix also shows the Notice for an initiative tracker window when one outside change removes a tracker above it and changes this one.

- [FIX] **In a Montage, the "already used this skill" warning now ignores casing and extra spaces** (SC-631).
  In the Log an action window, a hero who had used "Nature" got the warning when you typed "Nature" again, but not when
  you typed "nature" or " nature ". The warning now shows for any of them, and it names the skill as the board has it:
  "Kira already used Nature in this montage — reuse is not allowed". It is still only a reminder: Log stays enabled and
  the skill is logged as you typed it. Editing an entry never warns against its own skill, whatever the casing.

- [FIX] **A Montage that ran out of rounds with nothing logged now reads "Total Failure"** (SC-629).
  If the Director pressed End round on the last round with no actions logged, the result band showed "Final result"
  and "2 rounds used" but the verdict word "Not started", directly above the rule line "Total Failure — no Victories
  awarded." The verdict word now agrees with the rule line and says "Total Failure" with the skull icon, as the book
  says when time runs out without two more successes than failures. A Montage that is still running with nothing
  logged still reads "Not started", and adding a round to a finished one brings it back to "Not started".

- [FIX] **A Montage reads a number or true/false as its title, and a number typed in quotes as a number** (SC-628).
  `title: 2024` or `title: true` used to turn the whole card into "Montage Test tracker: failed to render". It is now
  shown as the text "2024" or "true". `rounds: "3"` used to make Add a round write `rounds: "31"` and draw 31 columns,
  and `current_round: "1"` made End round write `"11"`. A number typed in quotes in any of `rounds`, `success_limit`,
  `failure_limit`, `successes`, `failures` and `current_round` is now read as that number, so Add a round gives 4 and
  End round gives 2. A value Montage does not change is written back as you typed it (`title: 2024` stays `title: 2024`,
  `current_round: "1"` stays `"1"` after Add a hero); a value it changes is written as a plain number. A value in those
  six keys that is not a number (`banana`, `true`, a list) is read as the key's default (2 rounds, no limit, 0 tallies,
  round 1) and kept as typed until Montage changes it. A map or list as the title shows a plain error card naming
  `title` and writes nothing.
  The same goes for `description:`: `description: 5` is shown as "5" and kept as `5` (it used to be deleted by the next
  write), and a map or list there shows a plain error card naming `description`. A block whose whole body is text,
  a number or a list (for example just `hello`) used to be replaced by `rounds: 3` on the next write; it now shows a
  plain error card ("the block must be a map of keys") and writes nothing. An empty block still draws a new Montage.

- [FIX] **In a Montage, Add a hero refuses a name already on the board** (SC-627).
  Adding "Kira" to a board that already had Kira used to write a second Kira. The board then showed two Kira rows
  that mirrored each other: a logged action or a quick Success on either row filled both, and the second row could
  never be logged on its own. Now Add stays disabled and the window says "Kira is already on the board", and nothing
  is written. The check ignores case and spaces at the start or end, so "kira" and " KIRA " are refused too. A note
  you wrote by hand that already has two heroes with the same name is drawn as before.

- [FIX] **In a Montage, the keyboard stays where you were after you press a button** (SC-626).
  Tab to a montage button (End round, a quick Success, the round strip's header, Log an action) and press Enter: the card
  was redrawn and keyboard focus went back to the top of the note, so you had to tab all the way back. Focus now stays on
  the same button in the redrawn card, in Reading view and Live Preview, and also after you save Log an action, Add a hero
  or Set limits (focus returns to the button that opened the window). When the button is gone after the press, focus goes
  to the closest one: End round on the last round lands on "Back to round N", and removing an entry from the round in play
  lands on that cell's Success button. A click while you are typing somewhere else never pulls focus into the montage.

- [FIX] **Writing to a Montage no longer deletes the keys it does not use** (SC-625).
  Any click that saves a `ds-montage` block (a quick Success / Failure / Assist, Log an action, End round, Add a hero, Set limits)
  used to remove every line the montage does not know: your own notes at the top of the block (`table_notes: keep me`) and
  any extra field on a logged action (`dc: 12` next to its `skill`). They are now kept, with the same values (the block's layout
  may still change on a write: your extra keys follow the montage's own keys, at the top of the block and on each logged action,
  and a comment in the block is still removed, and a flow list `[a, b]` is rewritten one item per line). A hero's extra keys were already kept.

- [FIX] **Montage: a hand-typed block whose hero list has an empty item, a bare word or number, or a hero with no name no longer breaks the board** (SC-610).
  An empty item (`- `) used to stop the board drawing at all. The other shapes drew a row labelled "undefined" and could leave
  the Log an action button with nothing to open. Such an item is now skipped on the board and reported in the developer console.
  When you change the board, the note keeps the item as you typed it, in its place. An item with nothing in it (`- `, `- {}`, or
  `- name:` with no value) is removed when the board next saves the note.

- [FIX] **Montage: clicking a logged action to edit it now opens its window when the hero's entry has no skills list** (SC-606).
  The window used to open half-built and throw an error, and in a hover preview the half-built window and the preview then
  closed on the next click. A hero with no `skills_used` list now works everywhere on the board (editing, logging,
  correcting, removing, resetting), and your note only gains a `skills_used` list for a hero once a skill is logged for them.

- [FIX] **A click that saves a block no longer deletes a `prefs:` line or a `collapsed:` line the plugin cannot use** (SC-652).
  Any write to a block (a button or a typed value in the block) used to delete
  two kinds of hand-written line without a warning: a `prefs:` map whose keys the plugin does not use (for example
  `prefs: {boardDensity: compact}`, or a misspelled preference name), and a `collapsed:` line that is not `true` or
  `false` (for example `collapsed: yes`). Both are now written back with the same values. They still do nothing on
  screen: the console warning is the same, and `collapsed: yes` still leaves the block's collapse state to the
  global setting. The same goes for `collapsible:` and `collapse_default:`.

- [FIX] **A + / - in a hover preview or an embed of part of a note no longer writes the other of two identical counters when an outside change removed the one it shows** (SC-621).
  A hover preview or an embed shows part of a note (`[[Note#Heading]]`, `[[Note#^id]]`) that has two identical counters, separated only by blank lines or by two sections of the same
  look. An outside change (Sync, another app) removes the counter the preview shows and, in the same change, edits a line just above or below the pair. A + / - in that
  preview could then be written into the other counter, with no message. It is now refused, nothing is written, and the "changed on disk first" Notice shows. The same holds when, in the
  same outside change, an identical counter next to yours was added or removed (the note then reads the same either way). Because such a preview or embed is often not redrawn by Obsidian,
  it keeps refusing on every click until you reopen it (move the pointer away and hover again, or reopen the note); the reopened preview saves as usual. Three cases are still written, as
  before: an identical counter moved to another place among the identical ones, and the shown section deleted while a neighbouring section is renamed to its name (the note's text cannot tell
  these apart); and, in a note with identical counters, an outside change of more than about 400 lines in the same write (too large for the plugin to compare). A note without identical counters, and a note open in its own
  pane (SC-612), are not affected.

- [FIX] **A + / - in a hover preview of a heading, in a note saved with Windows line endings, is saved again** (SC-619).
  Hover a link to a heading (`[[Note#Heading]]`) of a note whose lines end in CRLF, a Windows-style file, and press + / - on the counter in the preview: nothing was written and the
  "changed on disk first" Notice showed although nothing had changed. The change is now saved into the counter you hovered, and the note keeps its Windows line endings. The same
  note saved with plain line endings, a block link (`[[Note#^id]]`), an embed and a whole-note preview were not affected. When a note really did change underneath the preview (two heading
  names swapped, the hovered section deleted), the write is still refused with the Notice, as before.

- [FIX] **A + / - on one of two identical counters no longer writes the other one when an outside change deleted it** (SC-612).
  A note with two identical counters separated only by blank lines, one of them deleted from outside (Sync, another app) just after you pressed
  + / -: the click used to land in the counter that was left, which is a different block that
  only looks the same, with no message. It is now refused, nothing is written, and the "changed on disk first" Notice shows. It is also refused when, in the same outside change, an identical counter was added or removed beside yours, because then the note
  cannot tell which counter was yours. An edit elsewhere in the note, or a sibling's + / -, does not cause a refusal. The next click
  saves as usual. A note without identical counters is not affected. This fix is for a note open in its own pane; embeds and
  hover previews were already covered (SC-607).

- [FIX] **In the Conditions window, "or just start typing" now also works after you click the window's title or an empty part of it** (SC-613).
  Click a row's Add Condition, click the window's title (or a blank spot), then type `daz`: nothing happened, because that click moved the keyboard out of the window to the page behind it. The Add
  search now opens with what you typed, and Escape closes just the search and puts focus on "+ Add condition". Keys stay yours when another window is open on top of this one, or a menu is showing.

- [FIX] **The Conditions window now matches two things you can write by hand in a note** (SC-586).
  A condition written with a color name or short form, such as `color: teal`, showed the custom color as selected, but the eyedropper's color chooser
  opened at white. It now opens at that color (`#008080` for teal), whether you wrote a name, `#abc`, `rgb()`, `hsl()` or a newer spelling such as `oklch()`; a color the browser cannot
  read still opens at white. And a condition with a blank icon (`icon: ""`) drew the default icon while "Use default" was not shown as selected; it is now, and an
  icon written with stray spaces (`icon: "skull "`) shows its icon as selected too. Looking at either writes nothing to the note.

- [FIX] **Removing the last condition by keyboard with the Add search open no longer drops keyboard focus** (SC-585).
  In the Conditions window, if you had the "+ Add condition" search open, Shift+Tabbed back to a condition's trash button and pressed Enter to remove the last
  remaining condition, focus fell to the page and the search stayed open with nothing focused, so you had to click back into the window. Focus now moves
  to the search box, which stays open and keeps whatever you had typed. With the search closed, removing the last condition still focuses "+ Add condition",
  and removing any other condition still moves focus to the next condition (or the one above it, if you removed the bottom one).

- [FIX] **The Conditions window can take a color off a condition again** (SC-581).
  In a condition's editor (the cog), once you picked a color swatch nothing could put the condition back to no color, unlike Icon, Duration and Effect, which each
  have a reset choice. The Color row now starts with a **Default** button. Press it and the condition's `color` is removed from the note, the row's icon goes back to
  its plain look, and Default shows as selected, as it also does for a condition that has no color (or one whose color the plugin cannot read). It is a text button,
  so it can be told apart without relying on color. Pressing the swatch that is already selected still keeps that color.

- [FIX] **A hand-written condition key in capitals, such as `key: Dazed`, is now the standard condition** (SC-583).
  Condition keys used to match only in lowercase, so `Dazed` showed as a custom condition, and picking Dazed in the Conditions
  window added a second, lowercase `dazed`. A standard condition key now matches whatever its capitals: `Dazed` shows Dazed's
  name and icon, and picking Dazed again adds nothing. The key keeps the spelling you wrote; the plugin never rewrites it.
  Custom condition keys match the same way, so adding a custom "hexed" next to a hand-written `Hexed` does not add a second one.

- [FIX] **Conditions window: typing a letter now opens the Add search with it typed** (SC-580).
  The docs said "Click + Add condition (or just start typing)", but typing did nothing. With the window open and focus on a button
  (the first thing focused is + Add condition), typing a letter now opens the search with that letter in it, so typing `daz`
  shows Dazed. If the search is already open and focus has moved to another control in the window, the next letter goes to the
  end of what you typed and focus returns to the search. Space, Enter, Tab, the arrow keys, Escape, shortcuts held with Ctrl,
  Cmd or Alt, and anything typed into a text field keep working as before. Pressing Escape in a search that a typed letter
  opened (nothing picked) closes just the search and puts focus back on the control you typed from.

- [FIX] **Conditions you typed as plain names stay plain names when the initiative tracker saves** (SC-592).
  Removing one condition in a minion's pool window, or any other tracker action that saves (a turn, damage, Malice), rewrote
  every condition you had written as `- grabbed` into `- key: grabbed`. Now those stay as you wrote them, and a removal
  changes only the line you removed. A condition you give a colour, icon, effect or duration in the Conditions window still
  becomes the longer form, since a plain name cannot hold that. Conditions the tracker adds itself, and ones you wrote as
  `- key: hexed`, are written as before. Extra fields you put on a condition (`source: trap`) are no longer deleted, and the
  fields keep your order. Quotes, comments and `[a, b]` lists in the block are still rewritten on a save (SC-599).

- [FIX] **Initiative tracker: hand-editing a creature's `amount` now keeps the existing creatures** (SC-600).
  Change `amount: 3` to `amount: 4` in an encounter that is already running and the tracker used to throw away every creature of that
  type: conditions gone, stamina back to full. Now the creatures you already have keep their conditions and stamina. New ones are added
  at the end (full stamina, no conditions) and, if you lower the number, creatures are removed from the end of the list. This applies the
  same way to squad minions (they keep their conditions; the squad's shared stamina pool is not changed), captains and regular creatures.

- [FIX] **Clicking in the Compendium search no longer closes a hover preview you are editing, and a pick can no longer vanish silently** (SC-601).
  Open a hover preview of a note, click into its text to edit it, and run "Insert Draw Steel: compendium reference" or "compendium
  block (snapshot)". A click in the search box, on its list or on the dimmed background used to close the preview behind the
  search, and the entry you then picked was written into the closed preview and lost, with no message. The preview now stays open
  while the search is open, and the pick lands in the note you were editing. Clicking the dimmed background still closes just the
  search. If the note you were editing is closed some other way while the search is open, picking an entry now shows "The note you
  were editing was closed, so nothing was inserted." instead of doing nothing. Obsidian's own Quick switcher, Command palette and
  Insert template still close an editing preview, as they did before.

- [FIX] **A second click inside a window opened from a hover preview, right after the opening click, no longer closes it** (SC-598).
  A second click inside a window opened from a hover preview, right after the click that opened it, no longer closes the
  window and the preview. Opening the window again from the same preview and clicking inside it at once no longer switches
  the preview to the note's source text. A quick double-click on the stamina bar's numbers in a preview still closes the
  window, as it does in a note, but the preview now stays open.

- [FIX] **A window opened from a hover preview with the keyboard stays open** (SC-597).
  Hover over a link to a note that holds a Stamina bar, focus the bar in the preview and press Enter or Space: the Stamina
  window used to open and then close by itself about a third of a second later, taking the preview with it. It now opens and
  stays, exactly as it does for a mouse click: clicks inside it do not close it, Apply saves, Escape closes the window and
  the preview stays until you click outside it. The same goes for pressing Enter or Space on a cell of a Montage board in a
  preview, which opens the Montage log window. Enter and Space work as before outside a preview. On a Montage cell,
  Ctrl, Cmd or Alt with Enter no longer opens the window, as on the Stamina bar.

## Block C — paste directly after Block B (same anchor). Oct 17 - Nov 6, before rc.1.

<!-- order inside: stamina; write fidelity; scrolling, Live Preview, callouts, identical blocks, hover menu; chips & links -->

- [FIX] **Escape now backs out of the one thing you are in before it closes the window** (SC-431).
  In the Stamina and Temporary Stamina fields of the Stamina editor, Escape used to close the whole
  editor and throw away every pending change (a Damage you had just pressed, for example). Now the
  first Escape puts the field back to its last value and leaves the editor open with your other
  changes intact; a second Escape closes it. The same applies to the pool Stamina field in the
  initiative minion Stamina window, and to the Conditions window's "Add condition" dropdown (the
  first Escape closes just the dropdown instead of the whole window).

- [FIX] **Spend Recovery no longer heals for free** (SC-432).
  In the Stamina editor, Spend Recovery used to heal one Recovery's worth every press for
  creatures and for heroes whose block tracks no Recoveries, without spending anything. Now it is
  disabled for creatures (hover it: "Creatures have no Recoveries"). For a hero with no Recoveries
  pool (a standalone stamina bar without `recoveries_max`, and every hero in the initiative
  tracker) the button is renamed "Heal Recovery Value", and its first press in an editor window
  asks you to confirm that it heals one Recovery's worth and spends no Recovery; Cancel (or Escape)
  changes nothing. A hero with a Recoveries pool works exactly as before.

- [FIX] **The Temporary Stamina "−" button and a lower typed value now lower temp** (SC-433).
  In the Stamina editor, the Temporary Stamina field is now edited directly, the same as the Stamina
  field. "−" takes one off, "+" adds one, and a typed number sets temp to exactly that number (a
  negative number becomes 0). Before, "−" and a lower typed number did nothing, so a mistyped 50
  instead of 5 could not be fixed after Apply. Damage, Kill and Full Heal still use up temp as before.

- [FIX] **Keyboard focus now stays in the Stamina window when a heal fills Stamina** (SC-465).
  In the Stamina editor, pressing Spend Recovery (or Heal Recovery Value, after you confirm) with the keyboard
  could heal you to full, or use your last Recovery, and turn the button off while you were on it. Focus then fell out of the window, and
  the next Tab started again from the top of the page. Focus now moves to the next button in the window
  (Reset), with the usual focus outline when you used the keyboard, so Tab carries on from there.

- [FIX] **Changing Stamina on an older Stamina Bar block no longer adds lines you never wrote** (SC-466).
  A `ds-stamina` / `ds-stamina-bar` block that held only its stamina numbers used to gain `collapsible`,
  `collapse_default`, `temp_stamina`, `height` and `style` lines the first time you applied Damage, Healing,
  Catch Breath or a Recovery change. A write now changes only the fields it touched; anything you did write,
  including `collapse_default: true`, is kept as before.

- [FIX] **The stamina bar can be opened from the keyboard** (SC-498).
  Tab now stops on the bar (in the Stamina Bar element), a teal outline shows it has focus,
  and Enter or Space opens the Stamina window, the same as a click. The Collapse button in
  the bar's menu keeps doing only its own job when pressed from the keyboard. A read-only bar (print, canvas)
  is not a tab stop.

- [FIX] **The − / + steppers keep keyboard focus when a press reaches the lowest or highest value** (SC-495).
  Steppers (Temporary Stamina, Stamina, counters, the roll controls' Edges and Banes, and the like)
  turn the − button off at the lowest value and the + button off at the highest. If you pressed that button with the
  keyboard, it used to lose focus when it turned off, so Enter and Space did nothing until you tabbed again, the
  focus outline vanished, and a screen reader lost its place. Focus now moves to the number beside the button, with
  the usual focus outline, so you can carry on from there. Steppers that only display their number (Edges and Banes)
  get the same, without making the number a Tab stop. Using the mouse behaves as before.

- [FIX] **The buttons in a Stamina bar's menu panel no longer also open the Stamina window** (SC-492).
  Clicking the panel's collapse button used to open the Stamina window as well as collapsing the bar. The panel's buttons now do only their own job; clicking anywhere else on the bar still opens the
  Stamina window.

- [FIX] **The Recoveries popover's −, + and Catch breath buttons keep the plugin's own compact look in Obsidian** (SC-526).
  With the "Edit Recoveries with a popover" setting on, clicking the Recoveries markers opens a small popover with −, + and Catch
  breath buttons. In Obsidian those three took Obsidian's own button look: taller (30px instead of about 18px for − and +),
  with Obsidian's drop shadow, text colour and font size. They now keep the plugin's compact buttons (− and + about 18px,
  Catch breath about 26px, on desktop and phone) in the card's font, without Obsidian's shadow. Keyboard focus on them
  shows the plugin's usual teal-cyan ring instead of Obsidian's grey halo.

- [FIX] **Minion pool window: damage beyond what the squad has left kills every minion still standing, and a heal can't bring back a dead one** (SC-417).
  Damage larger than the pool could take (an area attack that overkills, or a pool already below its next kill)
  asked you to kill more minions than were alive, so Apply stayed disabled. The kill count now comes from the
  minions still alive, and a pool at 0 kills them all. A heal never asks for a kill, and it can't lift the pool
  above what the living minions are worth: the window states that limit, and Apply is disabled with the reason
  (also read out by a screen reader) instead of applying the heal. An edit to a squad's pool from the detail row
  now updates every cell of the squad at once, so a killed minion's cell shows DEAD straight away. 6.0.2 had all
  of these.

- [FIX] **Counters, montages and negotiations no longer add lines you never wrote when the plugin saves a change** (SC-482).
  A counter holding only a name and a value used to gain `min_value: 0`, `value_height: 3` and `name_height: 1`
  the first time you pressed + or -, a montage gained `successes: 0` and `current_round: 1`, and a negotiation its `currentArgument` and
  `i5`..`i0` lines. A save now changes only the fields it touched; anything you
  did write is kept as before.

- [FIX] **The initiative tracker no longer adds keys you never wrote when you click in it** (SC-485).
  A tracker with a hero and an enemy group used to gain `isHero`, `conditions: []`, `current_stamina`,
  `temp_stamina`, `has_taken_turn`, `is_squad`, a full `instances` list for every creature and a `malice` line
  the first time you toggled a turn or changed Stamina. Values the tracker fills in for you now stay out of the
  note until they change; damaging one creature writes that group's instance list, and everything you wrote is
  kept as before. A hero or creature written as just a `statblock:` keeps following that statblock instead of
  copying its name, Stamina and image into the block on the first click.

- [FIX] **A Reading view no longer jumps to the top when a tracker in it changes from another pane, a popout, or an outside edit such as Sync** (SC-470).
  Clicking a tracker in one pane used to throw a second pane on the same note back to the top, and so did an edit
  arriving from Sync, git or another plugin. Every open Reading view of the note now keeps its scroll position.
  Setting and releasing that hold is also much cheaper, so large tracker notes stutter less after a click.

- [FIX] **Live Preview no longer jumps when a tracker in the note changes from another pane, a popout, your own click, or an outside write such as Sync, git or another plugin** (SC-478).

- [FIX] **A Reading-view note no longer jumps to the top when a tracker in a note it embeds changes** (SC-479).
  With `![[Tracker note]]` in a note you are reading, a change to the tracker (from another pane or an outside edit)
  could throw the embedding note back to its title when the embed filled most of the page and you were scrolled to
  its end. The embedding note now keeps its scroll position. (Live Preview: see SC-522 above.)

- [FIX] **A Live Preview note no longer jumps when a tracker in a note it embeds changes or is clicked** (SC-522).
  With `![[Tracker note]]` in a note open in Live Preview, a change to the tracker (from another pane or an outside
  edit) could throw the embedding note elsewhere when you were scrolled near the end or below the
  embed (for example from the end of the note up into the middle of it), and a click on a control in the embedded
  tracker scrolled the note to the top of the embed. The embedding note now keeps its scroll position and the text on
  screen in both cases. One visible change inside Live Preview embeds: clicking a tracker card in the embed no longer
  selects the embed (the cursor does not move onto it and the selected-embed outline does not appear); clicking the
  rest of the embed still does. Reading view and trackers placed directly in a Live Preview note are unchanged.

- [FIX] **On a slow or busy computer a note no longer jumps up after a tracker changes, and the end of a note no longer snaps back 64 px** (SC-472).
  When a tracker in an open note changes (a click, Sync, another pane or another plugin writing the note), Obsidian
  redraws it, and the plugin holds the note's height so your reading position stays put. That hold was dropped after
  a fixed 2.5 seconds. When the computer was slow or busy, for example with the same note open in a second pane,
  Obsidian often had not started to redraw yet, the hold ended too early, and the note jumped up (in our tests it
  scrolled from 2779 px to 2001 px in Reading view, and from 7486 px to 3745 px in a Live Preview note that embeds the
  tracker). The hold now ends when Obsidian has finished redrawing the tracker, and the 2.5 seconds are only a safety net,
  so a redraw that comes late no longer jumps, even if you scroll while you wait for it (a reader who scrolls to the very end of a long note can still settle up to about 500 px higher, as before). A change that
  Obsidian never redraws still lets go after about 3 seconds, and the hold lets go at once when you open another note
  in the same pane. Also fixed: holding the position added 64 px of empty space below a note, so if you were reading at
  the very end, the page snapped back 64 px when the hold ended. One small trade: when a change makes the end of a note
  shorter (you delete the last tracker), the empty space under the note stays about 1 second longer than before, and
  the page ends in the same place.

- [FIX] **Turning Draw Steel Elements off and back on no longer leaves cards in Live Preview callouts and embeds unclickable** (SC-545).
  With a note open in Live Preview, turning the plugin off and on in Community plugins left the cards inside a
  `> [!note]` callout, or inside a note embedded with `![[note]]`, on screen but dead: a click on + saved nothing and
  no error showed. The cards are now redrawn when the plugin is back on, so the click saves; a card that was scrolled
  out of the page at that moment (about a screen or more away) is redrawn when you scroll back to it. A note whose
  callout was changed while the plugin was off (a click's save still pending when you turned it off), or that was
  opened while the plugin was off, is redrawn as a whole once the plugin is on, which clears that note's undo
  history. The update that installs this fix does the same once for each open note that has such a card, and during that
  one update a card scrolled out of the page stays unclickable until you reopen the note. Not covered: cards on a
  canvas and in hover previews.

- [FIX] **In Live Preview, typing and scrolling in a note with a callout holding many blocks is no longer slowed by the identical-callout check** (SC-547).
  Since SC-537 the plugin checks, after every edit, scroll and cursor move, whether a callout's cards still sit on
  their own blocks. For a callout holding many blocks (forty counters, say) that check re-read the whole callout once
  for every block in it, so it got much slower with each block added and made typing and scrolling in such a note
  feel heavier. It now reads each callout once per check. Which cards are redrawn, and when, is unchanged, with one fix: in two
  identical callouts that each hold two or more blocks of two kinds, a click could leave a card of one kind in the other callout
  showing the clicked value, and that card's next click wrote the callout you had clicked first. Both kinds are checked now.

- [FIX] **Two quick clicks on identical blocks each count in the block you clicked** (SC-544).
  When a note has three or more blocks that read the same (three counters set to 5, or three callouts each holding
  the same counter) and you clicked + on one and then + on another within about half a second, the second click
  could be saved into the block below it. Disk went from `[5,5,5]` to `[6,5,6]` instead of `[6,6,5]`, and the lower
  card briefly showed the other card's number. Now each click is saved into the block you clicked and each card shows
  its own number. This holds in Live Preview (callouts and plain code blocks), in Reading view (callouts and plain
  code blocks), with one pane or two panes of the same note.

- [FIX] **In Live Preview, clicking a button on a card inside a callout no longer turns the callout into its markdown text** (SC-540).
  A card inside a `> [!note]` callout (a counter, for example) used to be replaced by the callout's markdown, with
  the cursor inside it, after a click on one of its buttons (+ on a counter) or on its text. The card now stays drawn, the cursor and scroll
  position do not move, and the click still does its job. Clicking the callout's own text or title, its `</>` button
  and its fold arrow work as before, and links inside a card in a callout still open.
  The same holds for buttons that redraw the whole card (an initiative tracker's Advance round), and an initiative tracker embedded with `![[note]]` is no longer selected by such a click either.

- [FIX] **In Live Preview, with two identical callouts in a note, a click in one no longer changes the other callout's number or its block** (SC-537).
  Put two callouts with exactly the same text in one note, each holding the same block (two `ds-counter` blocks at 5,
  say), and click + in the upper one in Live Preview. The note was right (6 and 5), but the lower callout then showed
  6, and a click on it changed the upper block instead of the lower one. Each callout now keeps
  its own card and value, and its clicks and saves go to its own block. This holds when the two callouts are far apart
  in the note (the lower one off screen when you click, shown correctly when you scroll to it), when you click the
  other callout's title straight after the +, for three identical callouts, for callouts holding two blocks, and for
  callouts inside callouts.

- [FIX] **With two identical blocks in a note, editing one no longer makes the other disappear, show the wrong number, or write into the first block** (SC-481).
  Put two blocks with exactly the same text in one note (two identical counters, say), open it in Reading view or
  Live Preview, and click a control in the upper one. The lower block could vanish until you reopened the note,
  show the upper one's new value, and a click on it then changed the upper block instead of the lower one. Each block now keeps
  its own card, its own value, and its clicks and saves go to its own block. Three identical blocks, identical
  montages, blocks inside a callout or a quote, and the view adoption setting turned off are covered too.

- [FIX] **A reference that points back to itself now shows one "Reference loop" card instead of nesting forever, and a note open in two panes no longer shows a false "Reference nesting too deep"** (SC-536).
  A card whose text holds a reference back to itself (a feature whose effect shows `@Self.md`, or two notes that
  show each other) used to open card inside card without end in Reading view and Live Preview, until Obsidian
  slowed down. It now stops at one card with a "Reference loop: … is already shown by a card this one is inside"
  card nested in it. References nested more than 5 deep stop with "Reference nesting too deep: more than 5
  references inside one another". The check follows what is actually inside what, so the same note shown in two
  panes, after turning the plugin off and on, or redrawn twice quickly, shows its card each time instead of a
  "Reference nesting too deep" error in one of them.

- [FIX] **A tracker redraws about 40 % faster after a change** (SC-533).
  Each time a tracker was redrawn (a stamina change, a hero added, a write from another pane or from Sync), the
  hover menu's placement code made the browser restyle the whole tracker twice more before anything was drawn.
  For a 25-hero tracker that was about 340 ms of an 850-900 ms redraw, in Reading view and Live Preview alike.
  The menu now measures its card in the next frame, once for every card drawn in that frame, and the redraw takes
  about 500 ms. Also fixed on the way: in Reading view, the hover menu of a block that starts below the first
  screen sat 1 px too low and 1 px too far left, on the card's top border; it now sits where it does on every other block.

- [FIX] **The hover menu of a block at the top of a callout can be clicked** (SC-520).
  When a block (a stamina bar, a counter, a statblock, ...) is the first thing inside a `> [!note]` callout, the
  hover menu above it (Collapse) sits over the callout's title row,
  and Obsidian cut it off there in Live Preview and in Reading view: it was never drawn, and a mouse click on the
  spot landed on the callout title instead (in Live Preview that turned the callout into its source text; on a
  foldable callout it folded it). The menu now shows above the block when you hover it, its buttons work with
  the mouse, and clicking one no longer opens the callout's source. In Live Preview the menu sits a little
  further left in such a callout, so Obsidian's own `</>` button no longer covers the Collapse button. The
  callout's own title, fold arrow and `</>` button work as before. If the same callout also holds something wider
  than it (a wide table), the whole callout scrolls sideways, title included, instead of only its body.
  Blocks with text above them in the callout were not affected.

- [FIX] **The hover menu above an element can be clicked in Live Preview** (SC-502).
  In Live Preview, a mouse click on the menu above a block (Collapse)
  did nothing and moved the editor cursor to the line above the block: Obsidian cut the menu off at the block's top
  edge, so it was never drawn there. The menu now shows above the block when you hover it, the same place as in
  Reading view, its buttons work with the mouse, and it stays up while the pointer passes over Obsidian's own `</>`
  button on the way to Collapse. On the collapsed one-line bar, Expand now sits just left of that `</>` button
  (it used to be underneath it, so clicking it opened the block's source instead of expanding); the `</>` button
  works as before.

- [FIX] **Keyboard Collapse and Expand no longer drop you out of the block** (SC-505).
  Pressing Enter on an element's Collapse button used to throw keyboard focus to the page, so the next Tab started
  again from the top of the note; Expand on the collapsed one-line bar did the same. Now Collapse
  moves focus to the one-line bar's Expand button and Expand moves it back to the Collapse button, each with the
  focus outline. This applies to every element with the hover menu, not
  only the stamina bar. Clicking with the mouse behaves as before.

- [FIX] **The option chips in the Conditions modal and the Log-an-action form now use the plugin's own fill and text color, and keep their height** (SC-356).
  The Duration, Effect and icon chips in the Conditions modal and the Result chips in the Log-an-action form
  were painted with Obsidian's button gray and text color instead of the plugin's. They now match the rest
  of the plugin's controls. The chips are the same height as before, and still follow Obsidian's button height
  on a phone, so nothing gets harder to tap.

- [FIX] **The "View on steelcompendium.io" link in the not-installed card now uses the plugin's teal-cyan link colour** (SC-366).
  When a referenced compendium entry is not installed locally, the card's link (and its external-link
  arrow) used to show in Obsidian's own purple-blue link colour; it now matches every other plugin
  link (print keeps its link colour). The card's blue left stripe is also gone, from this card and
  from the other compendium-reference notice card; both now have a plain border all round.

---

## Block D — paste directly ABOVE line 510 (the first SC-377 bullet, "You can now name an initiative tracker"). Aug 25 - Oct 9, Steel-era.

- [FEATURE] **The negotiation tracker is redesigned in the Steel style** (SC-379). Patience
  runs across and Interest runs down, both as numbered seals with the current value in solid
  teal; the tracker now says when the negotiation is over (final offer, deal, or hostile) and
  stops offering Complete Argument; tier results update the moment you pick a motivation or
  modifier; Motivations are marked spent from their card; argument results can no longer push
  Interest or Patience outside 0–5.

- [STEEL] **Card-head names read at the site's own size, per family** (SC-232). Every card name — a kit head, a standalone ability card, a
  statblock band, a featureblock band — used to
  share one 20px rule regardless of family, well under the site's own
  per-family scale (the site gives a statblock name nearly twice the
  plugin's size). Names now match the live site's computed pixels exactly
  for each family: generic 27px, ability card 33.3px, statblock 41.4px,
  featureblock 37.8px. At a narrow pane width (a card head
  480px wide or less) names step back down to today's shared 20px, so a
  narrow pane never reads worse than before.

- [STEEL] **Card heads now show their provenance, kind-noun, level and usage,
  matching the site** (SC-232). A trait or ability card's head was missing its
  lower-left provenance line — e.g. the "Determination" trait never showed "Human"
  — even though the synced entity already carried the field; the head simply
  never read it. Traits and class features now show ancestry/class/kit (+
  subclass); abilities show class (+ subclass), falling back to a kit's own name
  for a kit's own inline signature ability (a synced kit's nested signature
  ability doesn't carry its kit's name yet — filed as a follow-up). A plain class
  feature's left-eyebrow now correctly reads "Feature" instead of "Trait". A
  malice featureblock's left-eyebrow now reads "Malice" when the synced entity
  carries that kind, instead of falling silent. A statblock's left-eyebrow now
  reads its real kind ("Monster", "Companion", "Retainer", "Summon") instead of
  always showing its keywords, which moved to their own provenance line under the
  name. A standalone ability or kit signature ability's cost, level and usage now
  read where the site puts them — cost (or "Signature" for a kit's own signature
  ability) beside the name, level as its own chip, usage as its own chip —
  instead of a single mixed cost/type chip pair; a statblock or featureblock
  ability keeps its action type in the keyword band (the site's own placement),
  and its cost now reads beside the name. The book's own "Signature Ability"
  wording is shortened to "Signature" to match.

- [STEEL] **Every display family now renders a full Steel card, not a prose wall** (SC-120). Kit was the only family with a Steel composition; the other ten (class,
  career, ancestry, culture, title, perk, complication, treasure, condition, rule) fell
  back to a plain bold title, pill badges, and a loose label/value list. Each family now
  renders its site counterpart's composition: crest + small-caps family label in the
  head, stat-tile strips (class Basics/Potency, career's four-slot benefits row,
  treasure's two-slot Project row), and structured bands (Benefit/Drawback,
  Prerequisite/Effect, Skill Options, per-tier treasure level effects). Body lines a band
  replaces are stripped by band-gated, segment-aware stripping that never deletes content
  it cannot replace — which also fixes the treasure card's double-rendered Project
  values.

- [FIX] **Buttons finally look the way the plugin designed them** (SC-203). In a real
  vault, Obsidian's own `button` styling was overriding ours on **every** button — its rule is
  more specific than the plugin's, which nothing had noticed because the screenshot harness
  renders the plugin with none of Obsidian's CSS present. The visible cost: accent buttons like
  **Roll** lost their accent fill and rendered as dark plates with a thin outline, "ghost"
  buttons rendered as filled grey plates instead of transparent ones, every button's text
  colour came from Obsidian rather than the Steel palette, and a forced height *crushed* the
  taller controls — the initiative roster cell rendered at 30px instead of 108. All of it is fixed.

- [FIX] **Card borders no longer fade at their corners** (SC-204). A shared corner-radius
  token is expressed in `em`, so it silently resolved to a different size for each element that
  used it — anything sitting flush inside a rounded parent could round *differently* from the
  parent and either paint over its border or expose the surface beneath. The visible case: the
  initiative turn button chewed its own hairline at all four corners. Fixed in both colour schemes.

- [STEEL] **External links now carry an arrow icon** (SC-317). Any plugin link
  that leaves the vault — an SCC link falling back to steelcompendium.io, the "not
  installed locally" reference card's link, a plain external link in card prose —
  now shows Obsidian's own external-link arrow, drawn by the plugin itself so it
  follows the link's teal-cyan color (and hover color) in both light and dark. Screen
  only; print is unaffected.

- [FIX] **Option chips now show a visible keyboard focus ring** (SC-338). The
  Result chips on the "Log an action…" form and the icon/duration/effect choices in the
  Conditions dialog were the one control family that never joined the plugin's shared
  focus ring: a pressed chip showed no focus indicator at all, and an unpressed one only
  got Obsidian's own faint grey ring. Both now draw the same outlined ring every other DSE
  control uses, with the pressed chip's own bevel look untouched. Unpressed chips also
  drop Obsidian's own drop-shadow plate at rest and on hover, matching every other DSE
  button — they never asked for that plate in the first place, and this makes them
  consistent with the rest of the plugin.

- [FEATURE] **Conditions window: a standard or custom condition can keep an icon you choose, with search and a reset to the default** (SC-277).
  Color swatches now show their colors in Obsidian.

- [FIX] **`taunted` sorts with the other eight conditions in the Add condition list** (SC-197).
  The plugin had filed it with the pseudo-conditions (marked, hidden, winded and so on).
