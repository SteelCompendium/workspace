# SC-313 round 2: implementer report

**Summary**
- Status: DONE. steel-etl `e4c2b0f`, superproject `3f7765ae`, one commit each, not pushed, all trees clean.
- Main moved in the superproject only (670a945d to 5bc9b61a, SC-420); rebased. steel-etl main is still df253f3.
- MED-1 fixed. The prescribed one-line condition was not enough: a stand-alone list also needs `detach()`.
- All 12 mutations (the nine listed, plus three around the fix) are now caught.
- Full rebuild: `data-unified` byte-identical to round 1's (37348 files), `v2/docs` identical, API differs only in `generated`.
- Gates: build, vet, gofmt (touched files), `go test` 8/8 packages, `validate --scc-stable` all pass.

## MED-1
With only `eligible && len(b.held) == 0`, a full headed list after an entry holding just `12-16` passes the stand-alone test but `b.attach` still finds `≤11` free on the old entry:

```
{effect: "Lead.", roll: "Power Roll + Reason", tier1: …, tier2: "mid."}
{roll: "Power Roll + Reason", tier2: …, tier3: …}      <- no effect, no tier1: breaks anyOf
```

The fix detaches before attaching a stand-alone list. Tests cover both of the reviewer's inputs and this third one. Against the unfixed code all three fail; against the one-line version the third fails.

## Tests
Added nine table cases in `feature_effects_test.go`; all pass.

## Mutations (`/tmp/claude-1000/s/281410877227/scratchpad/sc313-r2-impl/mutations.txt`, script `mutate.py` beside it)

| Mutation (lines at 2c976a8) | Caught by |
|---|---|
| :214 wrapped tier line dropped | a wrapped tier line stays with its tier |
| :67 no flush before tiers | a heading stays ahead of the tier list it heads |
| :241 list swallows heading/table/label | a label, table or heading directly under a list |
| :211 tier list swallows the same | a wrapped tier line ... a label under the list |
| :115-127 one entry per wrapped line | wrapped prose and label lines join their paragraph |
| :239 nested indentation lost | nested bullets keep their indentation |
| :61 held check removed | the three second-roll cases |
| :64 full headed list refused | a headed tier list may stand alone, and one other |
| tierList accepts an item with its own paragraph | tier item with a paragraph of its own |
| new: no `detach()` before a stand-alone list | a full headed list after a partial one |
| builder: `detach` does nothing | the same |
| builder: `attach` never records the tier | the three second-roll cases |

## Docs
- `docs/statblocks.md`: removed the "line-based" wording; added the one-tier-list rule and the not-recognized sentence; "the three above" (made wrong by round 1) is now "those above".
- `steel-etl/AGENTS.md`: `collectAbilityChildren()`.
- CHANGELOG: bullet is 1214 characters (was 1215). It says a sub-heading sits atop the text after it "or alone before a labeled paragraph", because the brief's wording alone would be wrong for "Minions in Combat". It says Markdown frontmatter carries the list "except on 12 summoner fixture features".

## Other
- `data-sdk-npm` in the worktree was fast-forwarded to the new pin, 59343cb, so the tree is clean after the rebase.
- Round 2 outputs: `/tmp/claude-1000/s/281410877227/scratchpad/sc313-r2-impl/after`.

## Drive-by fixes
None.

## Follow-ups
- The ability and statblock parsers still attach a second tier list with different tiers to the same entry, so a second roll header would overwrite the first there too. It predates SC-313 (C10: their output must not change), and needs a partial tier list to occur.
