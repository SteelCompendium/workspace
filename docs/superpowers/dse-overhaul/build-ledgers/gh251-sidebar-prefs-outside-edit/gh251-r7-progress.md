# gh251 r7 progress

- 19:40 started. Read brief, failing log, scenario. Case (b)'s real gap is 250 ms (runCase gap: 250), not 120. In the red run a write of the note was in flight 125 ms (1 ms in all 7 greens).
- bundles built (head main.js hash = gate build's), trimmed harness smoke green on both; forced sweep 300..500 step 10 (10 per step per bundle) then unforced running since 19:42
- hold test on base: click 3 pressed before the redraw and released after it is lost every time (node pressed is gone at release, note [6,6,5]); sweeps still running
- forced (b): the original harness goes red with the gate's exact message on base AND head; harness patch written (gh251-r7-gs61-harness.patch), green on both; sweeps still running
- forced sweep done; a stalled second write (as in the red run) reproduces the loss on BASE with the scenario's own timing (no hold); dense stall sweep running, base/head interleaved
- unforced done: 0/60 lost per bundle at 250 ms, 0/20 at 120 ms. Dense stall sweep half way: base 9/96, head 17/99; second dense lane started for power
- DONE: verdict SAME ON BASE, report gh251-r7-gs61.md, patch gh251-r7-gs61-harness.patch
