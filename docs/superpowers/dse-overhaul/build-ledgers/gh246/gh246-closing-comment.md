Fixed. **Reopen** on a montage now always gives you a round to play, and the round counts on the card are always whole numbers of 0 or more.

- `rounds: 2` with `current_round: 99`: Reopen gives round 3 of 3, and the note is saved with both numbers. The same goes for a montage where you lowered `rounds` below the round in play.
- `rounds: -1` reads as 0 and `rounds: 2.5` reads as 2, so the card says "0 rounds used" and "2 rounds used".
- `rounds: 0` with `current_round: 0` reads as finished, not as a live "Round 0 / 0".

**Decided without you, easy to change**

- A round number that makes no sense is read as the nearest one that does. The other option in the issue was an error card in place of the montage.
- Your note keeps what you typed until the montage changes that value.
- Only the two round values are covered. A negative or fractional success, failure or limit is still shown as typed.

Also filed: #372, the folded line of a finished 2-round montage says "round 3".

Landed on `develop`: `b16117e2`.
