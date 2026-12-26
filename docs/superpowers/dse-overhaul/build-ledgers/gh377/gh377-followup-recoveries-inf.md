Typing `recoveries_max: .inf` in a stamina bar crashes the Obsidian tab as soon as the note is shown, because the plugin draws recovery markers without end. `.inf` is YAML for infinity. The hero sheet (`ds-hero`, behind the experimental setting) does the same.

```yaml
max_stamina: 48
current_stamina: 31
recoveries: 6
recoveries_max: .inf
```

**Expected:** an error card that says "recoveries_max must be a whole, non-negative number", as `-.inf` and `.nan` already give in the stamina bar.

<details>
<summary>Agent notes</summary>

- Seen in real Obsidian with both elements: "tab crashed" within 20 s, under a 5 GB memory cap. `1e999` does the same.
- The loop is `for (let i = 0; i < opts.max; i++)` in `src/framework/kit/RecoveriesStrip.ts:145`. The schema's `type: integer` lets infinity through.
- Where the value comes in: `src/model/StaminaBar.ts:59` and `src/elements/hero/model.ts:168`. Fix: refuse a value that is not finite in both, with the message above.
- Setting each number in the example and fixture YAML of all 22 elements to `.inf` turned up no other endless drawing except the montage limits, fixed in #377.
- Found by the review of #377.

</details>
