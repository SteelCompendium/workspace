Fixed. A hero sheet that cannot work out its max Stamina no longer lets a click overwrite your current Stamina with 0. The bar is read-only there, shows "31 / ?" instead of "31 / 0", and a line under it says why: "Max Stamina is not set, so Stamina cannot be changed here. Fix the hero's class, or add max_stamina to the block."

- With `max_stamina: 48` written in the block, the bar works as usual even when the class does not resolve.
- Respite and Catch Breath leave Stamina alone too when there is no max, and their tooltips say so.

**The released Stamina bar had the same fault.** With `max_stamina: 0`, Damage then the apply button wrote 0 over your Stamina. Its window now says max Stamina is not set, and changes nothing. With `max_stamina: .inf`, Catch Breath wrote `.inf` over it; that button is now off there.

**Four calls made while you were away. Say so if you want any of them changed:**

- The issue expected Damage 5 on 31 to save 26. I took its suggested fix instead, so nothing is saved until the hero has a max. Without one the sheet cannot know when the hero dies, what a full heal is, or how to draw the bar.
- `max_stamina: 0` counts as "not set", as it already does in the initiative tracker.
- On a `ds-stamina` block with `max_stamina: 0` you can no longer edit temporary Stamina in the window either.
- A max that is not a real number is written "?" on every Stamina bar, not only on the hero sheet.

Landed on `develop`: `647e826d`. Not released yet.

Found on the way and filed as #380: a hero sheet with no `state:` starts at 0 Stamina, and the first click saves that 0.

— opus-5.6 · ticket-owner · #181 · session d5835afc-d3ee-4766-98ad-2b1cc9849993 · wt gh181 @ 647e826d
