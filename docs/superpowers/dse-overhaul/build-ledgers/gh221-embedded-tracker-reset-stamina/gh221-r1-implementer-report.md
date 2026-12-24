# GH221 r1 implementer report

## Executive summary
- Verdict: FIXED AT HEAD (dse `ceb80e08`). Embedded tracker shows full stamina after Reset, in Reading view and Live Preview.
- Commit `323512cb8666db1ad618ddb0542d6a151b736879` (tests only, not pushed): INIT-X08 (Reading), INIT-X09 (Live Preview).
- Green: heroes 30/30 and 40/40, no Dying chip; next 7 damage shows 23/30 and writes `current_stamina: 23`.
- Red with the pre-SC-576 reset callback: 0/30 and 0/40, both chips "Dying", X08 and X09 both fail (file on disk correct).
- Obsidian 1.15.1 (app + installer): 2/2 ok. Pinned 1.14.4: whole spec file 9/9 ok.
- Gates: tsc clean, lint 0 errors / 1 warning, lint:review 0 / 42, jest 15913 passed / 2 skipped, `main.js` `226bc0f8...c08c4`.

## What was added
- `e2e/specs/initiative/reset-encounter.e2e.ts`: INIT-X08, INIT-X09 and their helpers.
- `e2e/vaults/shipped/Initiative/rich-embed.md`: only `![[Initiative/rich]]`.
- `e2e/manifest/initiative.ts`: X08, X09 added to the `init.reset-encounter` rows.
- `e2e/README.md`: fixture table row.

Each case: damage Alice by 5 (25/30), Reset encounter, Yes (exactly one write to `rich.md`), read every hero card
(numeric readout, `data-state`, row bar, state chip) after write-idle and again after 2 s without a DOM mutation;
`rich.md` holds no `current_stamina`; the host note is byte-identical; damage Alice by 7, same two reads at 23/30
and 40/40, file holds `[23, undefined]`.

The embedded tracker is `rich.md`, which has 2 heroes (the report's note had 4; no existing tracker fixture has 4).

## Positive control
- Mutant (`gh221-r1-mutant.diff`): reset callback `rebuildFromWrittenReset(focus)` replaced by `rebuildAndPersist()`.
  It matches the callback at `97a9c93b` (parent of `61a7918e`), read with `git show`.
- This is a one-line mutant on head, not a build of `97a9c93b` itself (the brief ruled out checking it out).
- Result: 0/2 ok, both fail at the first read after the reset. Received `0/30`, bar `0`, chip `Dying`;
  `0/40`, bar `0`, chip `Dying`. The screenshot also shows both enemy groups with empty rosters.
- Restored by reverse edit; `git diff -- src` was empty (0 lines).

## 1.15.1 probe
`PINNED` in `e2e/run.mjs` set to `1.15.1` locally, run, set back (0 diff lines). Session line:
`obsidian app 1.15.1, installer 1.15.1`. INIT-X08 ok, INIT-X09 ok. The red mutant was not run on 1.15.1.

## Gates
| Gate | Result |
|---|---|
| `npm run tsc` (both projects) | rc 0 |
| `npm run lint` | 0 errors, 1 warning |
| `npm run lint:review` | 0 errors, 42 warnings |
| `npx jest` (after removing `main.js`, `styles.css`) | 15913 passed, 2 skipped; 347 suites passed, 1 skipped |
| e2e `--only=INIT-X01..X09` on the commit | `9/9 ok, 0 failed`, coverage gate skipped (partial) |
| `npm run build` | `main.js` `226bc0f8cf0d0f181f4361d4d2f5ee9f27b86f4e2536c80ebee7d24b4e7c08c4`, `styles.css` `9209e9851e0fa65cc3540273c7973059a28f62ec6d77c230d5968dde54b4c09a` |

jest, lint and lint:review ran before a final one-line comment rewording in the spec; after the commit,
`tsc -p e2e`, eslint on the two edited TS files, the 9 e2e cases and the `main.js` hash were re-run.

Not run (by the brief): full e2e, lifecycle, shots, freeze, parity.

Base: fetch + rebase was a no-op at `ceb80e08`. `npm ci` was needed (fresh worktree).

## Follow-ups
- The 2 s "DOM quiet" wait is now written twice (`stamina-bar/chrome-focus.e2e.ts` has `waitDomQuiet`, the new
  cases inline the same expression). It could move into `e2e/driver/dse.ts`.
