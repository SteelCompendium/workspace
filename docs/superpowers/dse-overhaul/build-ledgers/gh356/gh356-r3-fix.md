# gh356 round 3: fix round

## Executive summary
STATUS: DONE. Head `55718df9` on `gh356`, on develop `5c15674e`, not pushed. F1 to F4 fixed.
F1: no strict 4 + 1 left at default settings for default, companion or longest values (15/16px, 200 to 700px). Left: `SPECIAL`, Large text 120%, and 1px companion steps at 12px and 20px fonts.
F2: 0 ledger cut-offs at every swept state. F3: SBR-N01 to N04 compare with the row; N04 is red on the `f06726ab` stylesheet, N01/N03/N04 on the base one. F4: entry reworded.
One change beyond the ruled CSS: "one line + Letter and word" also scales with Small text (it showed 4 + 1 at 648-674px at 120%).
Above the fold widths: 306/306 PNGs identical to the stylesheet without the #356 block.
All short gates green on `55718df9`. Full e2e and lifecycle NOT run (next reviewer).

## Commits (on top of the two round 1 commits, now `f1539df8`, `1ecb3f74`)
- `9ba7e552` F1 to F4
- `22d9e32c` SBR-N04 opens the preview with a real pointer hover (a synthetic `hover-link` preview closed about half a second later)
- `55718df9` CSS comment only: names the 4 + 1 states left

One CHANGELOG conflict in the rebase onto `5c15674e` (#249); both entries kept.

## F1
One private property, `--dse-sb-fold`, set per row and preference pair; one `flex` rule reads it. No test objected to the name. `var(--dse-fs-small-scale, 1)` everywhere it appears.

| row / preference | `--dse-sb-fold` (m = max(1, small scale)) | one line of five from (16px, card) |
|---|---|---|
| stats | 15.5em*m + 6rem | 394 (was 370) |
| characteristics two/off | 19em*m | 369 |
| one/on | max(19em*m, 18.6rem) | 369 |
| two/on, two/onword | 11.7em*m + 9.9rem | 411 (was 369) |
| one/off | 19em*m + 2.6rem | 411 (was 369) |
| one/onword | 15.6em*m + 20.8rem (`m` added here) | 648 |

- Legacy `data-dse-theme`, no theme attribute, and `--dse-fs-small-scale` unset: basis stays a `clamp()`, shapes 3+2 at 300 and 5 at 500, same as Steel.
- Pixel identity at 500/700/900 (700/900 for one/onword), 6 pairs x grid/gridc/ledger x default/companion/longest x dark/light: 306 identical, 0 differ.

### What still shows one cell alone on the last line
Sweep: 1px steps 200 to 700; default, companion, longest and `SPECIAL` data; 6 pairs; fonts 12/15/16/20/24; Text size 80/120% (at 16 and 15px); Small and Large text 80/120%. The full list is in the appendix.
- Strict 4 + 1, excluding `SPECIAL`: companion stats at 332px (12px font) and at 456px (20px font), 1px each; Large text 120%: companion stats 394-410, characteristics two/on and two/onword 411-424 (411-417 companion).
- `SPECIAL` stats: 394-426 at 16px, and wider with larger fonts (456-502 at 20px, 518-569 at 24px, 444-486 at Text size 120%). The ledger's "up to 426px" is the 16px number.
- 2+2+1, 2+1+1+1 and 1+2+1+1: only on narrow cards, where three cells do not fit (min-content wrapping). At 16px, default settings: default stats 200-229, companion stats 214-275, characteristics 200-217. In the sidebar (15px): 200-216, 204-266, 200-208.
- Cut-offs (cell or text past its row or its own cell): only at 200-227px cards with 20 or 24px fonts: `SPECIAL` stamina (3.6px at 20px, 27.6px at 24px) and one/onword at 24px (9.1px, 200-208).

## F2
`min-width: 0; overflow-wrap: anywhere` on the ledger's `.dse-sb__kv-v`, inside the screen block. The sweep's ledger states show no cut-off at any font or width.

## F3
- Cells and text are compared with their row's box; line shapes are asserted exactly (N01 3+2 / 3+2, N02 5 / 5).
- SBR-N04: companion in a default-size hover preview (card asserted 370 to 386px): stats 3+2, characteristics 5. New fixture `Sidebar/narrow-companion.md`; `narrow-statblock.md` links it.
- On the `f06726ab` stylesheet: N01-N03 ok, N04 FAIL (stats 4+1).
- On the `5c15674e` stylesheet: N01 FAIL (Stability 11px, Free Strike 67px, Presence 43px past the row), N03 FAIL (Immunity 32px), N04 FAIL (`1 + M` 9px past), N02 ok.

## F4
"Now: on a narrow card both rows wrap, usually three above two, and ledger or centred secondary stats go one to a line where two do not fit. A wide card looks as before. Printing is unchanged."

## Gates, all on `55718df9` (base `5c15674e`)
| gate | result | rc |
|---|---|---|
| tsc (with `-p e2e`) | clean | 0 |
| lint | 0 errors, 1 warning | 0 |
| lint:review | 0 errors, 42 warnings | 0 |
| jest | 16348 passed, 1 skipped, 0 failed | 0 |
| strict shots (private HOME, 1.15.1 asar) | 656 PNGs, `shots strict: OK` | 0 |
| freeze | 320/320 | 0 |
| parity | 0 gaps, 0 undeclared, 24 declared | 0 |
| e2e `--only=SBR-N01,SBR-N02,SBR-N03,SBR-N04` | 4/4 ok | 0 |

- `main.js` sha256 `0d732a7f1b3189bb9d2d84099ce9faec5fe9a89139e858521c49f18481a5100e`
- `styles.css` sha256 `663a73e9d504426cad3298a327747abcf0db3b2f446759433f817c0067cedd37`
- Logs: `/tmp/claude-1000/s/281410877227/scratchpad/gh356-r3-impl-k4/gate-*-f2.log` / `.rc`
- One jest run on `22d9e32c` was cut off by my own 176s `timeout` at load 29 and rerun detached; it is not counted.

Measurement provenance: the main sweep ran on the F1 rules before the one/onword `m`; every one/onword state was re-swept on `9ba7e552` and replaces the first result. Pixel identity and theme checks ran on `9ba7e552`. `55718df9` builds the same `styles.css` bytes.

## Veto points
- D2 (ruled): ordinary stat rows fold below a 394px card.
- New: characteristics with boxes on two lines, "Letter and word" on two lines, and one line without boxes fold below 411px (369 before), and one line with "Letter and word" below 648px (369 before; it showed 4 + 1 up to 643px), as the ruled widths imply.

## Noted, not changed
- A companion's "= yours" breaks into "=" / "yours" in a three-to-a-line cell at 300 to 374px. It stays inside its cell. Not compared with base.

## Drive-by fixes
None.

## Follow-ups
None new.

## Not verified
- Full e2e and lifecycle (the next reviewer runs them).
- Chromium 106 with the new `max()` / custom-property rules.
- Real phone or popout; hover preview or sidebar with non-default fonts or size sliders in real Obsidian.

## Evidence (`/home/scott/code/steelCompendium/workspace/.superpowers/sdd/gh356/evidence/`)
- `gh356-r3-companion-374-dark.png`, `-374-light.png`, `-300-dark.png`, `-300-light.png`
- `gh356-r3-default-374-dark.png`, `-374-light.png`, `-300-dark.png`, `-300-light.png`
- `gh356-r3-obsidian-hover-companion-dark.png`, `-light.png` (real Obsidian 1.14.4, preview scrolled to the stats; both stat rows 3+2)

## Appendix: sweep output (one cell alone on the last line, and cut-offs)
```
== one-cell-last-line (4+1 etc.): items
  ('font 12', '200-239,332', '2+2+1/4+1') ['companion']
  ('font 12', '214-305,332-361', '2+2+1/4+1') ['special']
  ('font 15', '200-216', '2+2+1') ['default']
  ('font 15', '204-266', '2+2+1') ['companion']
  ('font 15', '200-211', '2+2+1') ['longest']
  ('font 15', '240-348,379-403', '2+2+1/4+1') ['special']
  ('font 16', '200-229', '2+2+1') ['default']
  ('font 16', '214-275', '2+2+1') ['companion']
  ('font 16', '200-223', '2+2+1') ['longest']
  ('font 16', '254-366,394-426', '2+2+1/4+1') ['special']
  ('font 20', '200-208,222-262', '2+1+1+1/2+2+1') ['default']
  ('font 20', '200-208,252-323,456', '2+1+1+1/2+2+1/4+1') ['companion']
  ('font 20', '200-208,222-257', '2+1+1+1/2+2+1') ['longest']
  ('font 20', '200-208,298-428,456-502', '2+1+1+1/2+2+1/4+1') ['special']
  ('font 24', '200-231,248-295', '2+1+1+1/2+2+1') ['default']
  ('font 24', '200-231,280-357', '2+1+1+1/2+2+1') ['companion']
  ('font 24', '200-231,248-287', '2+1+1+1/2+2+1') ['longest']
  ('font 24', '200-231,335-482,518-569', '2+1+1+1/2+2+1/4+1') ['special']
  ('text size 80%', '200-203', '2+2+1') ['default']
  ('text size 80%', '200-246', '2+2+1') ['companion']
  ('text size 80%', '218-314,345-367', '2+2+1/4+1') ['special']
  ('text size 120%', '200-202,215-253', '2+1+1+1/2+2+1') ['default']
  ('text size 120%', '200-202,244-314', '2+1+1+1/2+2+1') ['companion']
  ('text size 120%', '200-202,215-248', '2+1+1+1/2+2+1') ['longest']
  ('text size 120%', '200-202,289-416,444-486', '2+1+1+1/2+2+1/4+1') ['special']
  ('text size 80%, font 15', '200-239,332', '2+2+1/4+1') ['companion']
  ('text size 80%, font 15', '214-305,332-361', '2+2+1/4+1') ['special']
  ('text size 120%, font 15', '201-242', '2+2+1') ['default']
  ('text size 120%, font 15', '229-296', '2+2+1') ['companion']
  ('text size 120%, font 15', '201-235', '2+2+1') ['longest']
  ('text size 120%, font 15', '275-400,425-462', '2+2+1/4+1') ['special']
  ('small text 80%', '200-219', '2+2+1') ['default']
  ('small text 80%', '201-275', '2+2+1') ['companion']
  ('small text 80%', '241-366,394-398', '2+2+1/4+1') ['special']
  ('small text 120%', '200-202,215-248', '2+1+1+1/2+2+1') ['default', 'longest']
  ('small text 120%', '200-202,227-275', '2+1+1+1/2+2+1') ['companion']
  ('small text 120%', '200-202,267-366,444-457', '2+1+1+1/2+2+1/4+1') ['special']
  ('large text 80%', '200-223', '2+2+1') ['default', 'longest']
  ('large text 80%', '201-246', '2+2+1') ['companion']
  ('large text 80%', '231-314,394-395', '2+2+1/4+1') ['special']
  ('large text 120%', '200-241', '2+2+1') ['default']
  ('large text 120%', '231-314,394-410', '2+2+1/4+1') ['companion']
  ('large text 120%', '200-223', '2+2+1') ['longest']
  ('large text 120%', '276-393,396-455', '2+2+1/4+1') ['special']
== one-cell-last-line (4+1 etc.): chars
  ('font 12', '200-241', '2+2+1') ['default one/on', 'default two/on', 'default two/onword', 'longest one/on', 'longest two/on', 'longest two/onword', 'special one/on', 'special two/on', 'special two/onword']
  ('font 12', '200-203', '2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('font 12', '260-357', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('font 12', '200-236', '2+2+1') ['companion one/on', 'companion two/on', 'companion two/onword']
  ('font 12', '257-352', '1+2+1+1/2+1+1+1/2+2+1') ['companion one/onword']
  ('font 15', '200-208', '2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('font 15', '200-259', '2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('font 15', '200-231', '2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('font 15', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('font 15', '277-385', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('font 15', '200-253', '2+2+1') ['companion two/on', 'companion two/onword']
  ('font 15', '200-236', '2+2+1') ['companion one/on']
  ('font 15', '277-380', '2+1+1+1/2+2+1') ['companion one/onword']
  ('font 16', '200-217', '2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('font 16', '200-265', '2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('font 16', '200-238', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('font 16', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('font 16', '285-394', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('font 16', '200-258', '2+2+1') ['companion two/on', 'companion two/onword']
  ('font 16', '200-236', '2+2+1') ['companion one/on']
  ('font 16', '284-389', '1+2+1+1/2+1+1+1/2+2+1') ['companion one/onword']
  ('font 20', '200-252', '2+1+1+1/2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('font 20', '213-286', '2+1+1+1/2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('font 20', '206-282', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('font 20', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('font 20', '306-429', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('font 20', '205-278', '1+2+1+1/2+2+1') ['companion two/on', 'companion two/onword']
  ('font 20', '200-236', '2+2+1') ['companion one/on']
  ('font 20', '306-424', '2+1+1+1/2+2+1') ['companion one/onword']
  ('font 24', '204-276', '2+1+1+1/2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('font 24', '227-307', '2+1+1+1/2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('font 24', '227-315', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('font 24', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('font 24', '322-453', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('font 24', '220-300', '1+2+1+1/2+1+1+1/2+2+1') ['companion two/on', 'companion two/onword']
  ('font 24', '200-236', '2+2+1') ['companion one/on']
  ('font 24', '322-448', '2+1+1+1/2+2+1') ['companion one/onword']
  ('text size 80%', '200-247', '2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('text size 80%', '200-208', '2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('text size 80%', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('text size 80%', '267-369', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('text size 80%', '200-242', '2+2+1') ['companion two/on', 'companion two/onword']
  ('text size 80%', '200-236', '2+2+1') ['companion one/on']
  ('text size 80%', '267-364', '2+1+1+1/2+2+1') ['companion one/onword']
  ('text size 120%', '200-235', '2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('text size 120%', '209-280', '2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('text size 120%', '202-277', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('text size 120%', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('text size 120%', '296-412', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('text size 120%', '202-273', '1+2+1+1/2+2+1') ['companion two/on', 'companion two/onword']
  ('text size 120%', '200-236', '2+2+1') ['companion one/on']
  ('text size 120%', '296-407', '2+1+1+1/2+2+1') ['companion one/onword']
  ('text size 80%, font 15', '200-241', '2+2+1') ['default one/on', 'default two/on', 'default two/onword', 'longest one/on', 'longest two/on', 'longest two/onword', 'special one/on', 'special two/on', 'special two/onword']
  ('text size 80%, font 15', '200-203', '2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('text size 80%, font 15', '260-357', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('text size 80%, font 15', '200-236', '2+2+1') ['companion one/on', 'companion two/on', 'companion two/onword']
  ('text size 80%, font 15', '257-352', '1+2+1+1/2+1+1+1/2+2+1') ['companion one/onword']
  ('text size 120%, font 15', '200-232', '2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('text size 120%, font 15', '205-274', '2+1+1+1/2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('text size 120%, font 15', '200-256', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('text size 120%, font 15', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('text size 120%, font 15', '293-409', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('text size 120%, font 15', '200-267', '1+2+1+1/2+2+1') ['companion two/on', 'companion two/onword']
  ('text size 120%, font 15', '200-236', '2+2+1') ['companion one/on']
  ('text size 120%, font 15', '293-404', '2+1+1+1/2+2+1') ['companion one/onword']
  ('small text 80%', '200-265', '2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('small text 80%', '200-238', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('small text 80%', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('small text 80%', '267-369', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('small text 80%', '200-258', '2+2+1') ['companion two/on', 'companion two/onword']
  ('small text 80%', '200-236', '2+2+1') ['companion one/on']
  ('small text 80%', '267-364', '2+1+1+1/2+2+1') ['companion one/onword']
  ('small text 120%', '200-235', '2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('small text 120%', '200-265', '2+1+1+1/2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('small text 120%', '200-238', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('small text 120%', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('small text 120%', '296-412', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('small text 120%', '200-258', '2+2+1') ['companion two/on', 'companion two/onword']
  ('small text 120%', '200-236', '2+2+1') ['companion one/on']
  ('small text 120%', '296-407', '2+1+1+1/2+2+1') ['companion one/onword']
  ('large text 80%', '200-217', '2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('large text 80%', '200-247', '2+2+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('large text 80%', '200-238', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('large text 80%', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('large text 80%', '285-394', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('large text 80%', '200-242', '2+2+1') ['companion two/on', 'companion two/onword']
  ('large text 80%', '200-236', '2+2+1') ['companion one/on']
  ('large text 80%', '284-389', '1+2+1+1/2+1+1+1/2+2+1') ['companion one/onword']
  ('large text 120%', '200-217', '2+2+1') ['companion two/off', 'default two/off', 'longest two/off', 'special two/off']
  ('large text 120%', '209-280,411-424', '2+2+1/4+1') ['default two/on', 'default two/onword', 'longest two/on', 'longest two/onword', 'special two/on', 'special two/onword']
  ('large text 120%', '200-238', '2+1+1+1/2+2+1') ['companion one/off', 'default one/off', 'longest one/off', 'special one/off']
  ('large text 120%', '200-241', '2+2+1') ['default one/on', 'longest one/on', 'special one/on']
  ('large text 120%', '285-394', '2+1+1+1/2+2+1') ['default one/onword', 'longest one/onword', 'special one/onword']
  ('large text 120%', '202-273,411-417', '1+2+1+1/2+2+1/4+1') ['companion two/on', 'companion two/onword']
  ('large text 120%', '200-236', '2+2+1') ['companion one/on']
  ('large text 120%', '284-389', '1+2+1+1/2+1+1+1/2+2+1') ['companion one/onword']
== cut-off (cell or text past its row or own cell)
  ('items', 'font 20', 'special', '', '') worst 3.59 at 200-203
  ('chars', 'font 24', 'default', 'one/onword', '') worst 9.09 at 200-208
  ('chars', 'font 24', 'companion', 'one/onword', '') worst 9.09 at 200-208
  ('chars', 'font 24', 'longest', 'one/onword', '') worst 9.09 at 200-208
  ('items', 'font 24', 'special', '', '') worst 27.59 at 200-227
  ('chars', 'font 24', 'special', 'one/onword', '') worst 9.09 at 200-208
cut-off states 6
```
