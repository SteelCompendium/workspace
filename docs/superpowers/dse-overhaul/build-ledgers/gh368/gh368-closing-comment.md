Fixed. Pressing Space on a card's button now counts even if the card is redrawn before you let go of the key. It counts once, on the button you pressed.

- It works in Reading view, Live Preview, callouts, embeds, hover previews and popout windows.
- If you move to another control, press another key, click somewhere or switch windows before letting go, nothing happens.
- Enter never had this problem: 36 of 36 presses counted before the fix.

Measured in Obsidian 1.15.1 with the redraw forced during the press: 36 of 36 Space presses were lost before, none after.

**Also fixed, for the mouse too:** collapse headers and tabs (such as "Malice log") still lost a press after #342.

**Still lost**

- In Live Preview, Space on a task checkbox or a collapsible `<details>` line inside a card's text, when that same card saves.
- One press on a card that you collapsed and expanded again, if the card is replaced during that press.
- A press on a block pinned in the sidebar, as in #342.

**Choices made without you. Say so if you want any of them changed:**

- The fix does not move focus. If another card's save redraws the card you are on, the press counts but nothing has focus afterwards, as before. That is #256. A related case in Live Preview is #373.
- Space with Ctrl, Alt or Cmd held is not covered. Space with Shift is.
- The changelog entry for #342 was extended to cover this, instead of adding a second one.

Landed on `develop`: `@@SHA@@`.
