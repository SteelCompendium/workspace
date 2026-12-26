Typing `success_limit: .inf` or `failure_limit: .inf` in a montage makes the plugin draw boxes for the track without end, which should freeze Obsidian as soon as the note is shown. `.inf` is YAML for infinity, so someone could type it to mean "no limit".

**Expected:** the montage draws. A limit that is not a finite number reads as 0, which the card already shows as "no limit set". #246 did the same for the two round values.

<details>
<summary>Agent notes</summary>

- The loop is `for (let i = 0; i < limit; i++)` in `buildTrackRow`, `src/elements/montage/OutcomeBandView.ts:140`.
- Fix: `readAs` in `src/elements/montage/model.ts` returns the limits as typed; read a non-finite one as its default. The note keeps the typed text until the montage changes it (#244, SC-628).
- Seen in jsdom on develop `a1e7fc3b`: both keys went past 50000 boxes before the test stopped them. Not tried in real Obsidian.
- A huge finite limit has the same cause; decide a cap or leave it.
- Found by the review of #372, which did not cause it.

</details>
