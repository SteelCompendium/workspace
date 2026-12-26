Fixed. When a lifecycle scenario fails, `<id>-FAIL.png` now shows the page at the moment the check failed, before the scenario cleans up.

- `<id>-FAIL.png` is the first failure. `-FAIL-2.png` and up are further failing cells, five pictures at most.
- `<id>-FAIL-end.png` is the old picture, taken after the scenario ended.
- The `FAIL:` line in the log names each file. If there is no picture of the failure, it says so.
- CI uploads all of them in the same artifact as before.

Checked by breaking checks on purpose in real Obsidian. For `G-S52` and `G-S62`, the two scenarios in this issue, the old picture showed the note `other`. The new one shows the note, the card and the open form that failed.

What the scenarios check has not changed, and a green run takes no pictures. In 11 scenarios the result is now judged before the cleanup instead of after it.

**What a picture still does not show**

- Popout windows. Only the main window is in the picture.
- In the form cells of `G-S83`, and in `G-S87` and `G-S91`, a wrong value from an early step is pictured at the last step. The message still gives the value.
- An error that is not a check, such as a `TypeError`, may be pictured late or not at all.

**Choices made without you. Say so if you want any of them changed:**

- `<id>-FAIL.png` keeps its name but now holds a different picture; the old one moved to `-FAIL-end.png`.
- New scenarios must collect failures with `t.problems()` and throw with `t.fail()`. The rules are in `visual-harness/README.md`.
- There is no changelog entry, because nothing changes for users of the plugin.

Landed on `develop`: `9e399530`.
