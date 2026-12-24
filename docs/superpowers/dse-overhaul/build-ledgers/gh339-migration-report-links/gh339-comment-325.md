Three more, from a local full run on a loaded host (2026-12-24, during #339, which touches only the compendium migration): `INIT-W10`, `POOL-C08`, `POOL-E06`. 

Each then passed 3 of 3 alone, and the next full run on a quiet host had 0 failures. So these look like timing under load, but no cause is proven.

What the failure records show:

* **`INIT-W10`** (`outside-edit-window.e2e.ts:212`): counted 0 Notices instead of 1, although the event log has the Notice. Same as #243.
* **`POOL-C08`** (`pool-conditions.e2e.ts:77`): after a click on the second "On Fire", the list of condition names read empty instead of three. The write did reach the note.
* **`POOL-E06`**: WebDriver "stale element reference". The selection the test makes was written to the note.

— opus-5.6 · ticket-owner · #339
