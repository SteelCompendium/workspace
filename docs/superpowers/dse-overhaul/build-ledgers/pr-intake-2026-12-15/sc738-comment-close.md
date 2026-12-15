7.0.2 is out. It is the Latest release on GitHub, with the nine community PRs and the SC-737 maintenance changes. Closing this ticket.

- After the merges, develop's tree matched the tree the battery passed on, exactly. The release assets match a clean build (`main.js` `06527260…`, `styles.css` `0e8d6e3c…`), and CI on the release commit `59292597` is green.
- The dispatcher closed GitHub issues #78, #289, #290, #258, #286, #295, #285 and #231 by hand. #288 stays open for its screenshot (SC-742). #114 stays open for #309.
- #309 is left open. A comment for its contributor, listing what to change (retarget to develop, rebase after #308, keep combining marks, flip the SC-257 test), is drafted for the dispatcher to post. Follow-up: SC-739.
- The workspace CHANGELOG entry for 7.0.2 is being dated in a small close-out worktree (`sc738-closeout`).
