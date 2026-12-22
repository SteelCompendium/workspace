#!/usr/bin/env python3
"""usage: gh254-tool-probe-patch.py <in.mjs> <out.mjs>   -- GH254 PROBE harness (scratch only, never committed).

Patches a scratch copy of visual-harness/obsidian-lifecycle.mjs by text anchors. Faults go into the OBSERVED system or into the recorder's READ, never into its
judgement. The patch detects which recorder it is looking at:
  - the #254 recorder (has `R.inFlight`): all knobs below;
  - the UNCHANGED develop recorder (5eca7d82, no `R.inFlight`): only GH254_WRITE_GAP_MS (the "old recorder goes red on demand" row, W0). For the SC557_* knobs on the old
    recorder use sc557-r5-tool-probe-patch.py (SC-557 ledger) as before.

Env (read by the patched harness at run time):
  SC557_DOC_DELAY_MS=D   while a recorder runs, every editor transaction that changes the document is held back D ms (the document lags the disk by ~D ms)   [X1, X2]
  SC557_INJ=b:v:ms       from the first write of the note, for ms ms, the card of block b shows v (its input is overwritten every frame), then restored   [X5]
                         (with GH254_WRITE_GAP_MS the window starts when the slow write is ISSUED, so the wrong card sits inside the tear   [W2])
  SC557_BADREAD=1|alt|torn  the recorder's per-frame disk read fails every frame (1) / every other frame (alt), or loses its last value every frame (torn)   [X6, T]
                         (the final read at recStop is not faulted: it is the recorder's honesty check, not the per-frame read)
  GH254_WRITE_GAP_MS=D   a slow, non-atomic write in the observed system: a wrapper on app.vault.adapter.fsPromises.writeFile installed at PAGE SETUP (before any recorder,
                         so the recorder's own wrapper sits OUTSIDE it and its in-flight window covers the gap) which, for a path under /Lifecycle/, first EMPTIES the file
                         (fs.writeFileSync(path, '')), waits D ms, then calls the original   [W0, W1, W1b, W2]
  GH254_BYPASS=1         a write the recorder cannot see: 200 ms after the first `modify` event of a note under Lifecycle/ during a recording, the note's current text is written back
                         with ONE value changed (the first current_value + 1) straight through Node (fs.writeFileSync), not through the adapter. It fires on the first modify of each
                         recording, which is the first write of the click's debounce; settle() keeps recording for at least 600 ms after the last modify, so it lands inside the recording   [W3]
The outcome line gets ' probe{...}' with what the probe did (#254 recorder only)."""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
NEW = 'R.inFlight' in s


def sub(a, b):
    global s
    assert s.count(a) == 1, f'anchor matched {s.count(a)}: {a[:90]}'
    s = s.replace(a, b, 1)


# --- node side: the knobs
sub("\t\t\tconst CATCH_UP_CAP_MS = 1000;\n",
    "\t\t\tconst CATCH_UP_CAP_MS = 1000;\n"
    "\t\t\tconst SC557 = { delay: Number(process.env.SC557_DOC_DELAY_MS ?? 0), inj: process.env.SC557_INJ ?? '', badread: process.env.SC557_BADREAD ?? '' };\n"
    "\t\t\tconst GH254 = { gap: Number(process.env.GH254_WRITE_GAP_MS ?? 0), bypass: process.env.GH254_BYPASS === '1' };\n")

# --- page setup (both recorders): the slow-write wrapper (outside-in: installed BEFORE any recorder) and the bypass hook
modify_old = "\t\t\t\tP.modRef = app.vault.on('modify', () => P.mods.push(now()));\n"
gap = (
    "\t\t\t\tconst GP = ${J(GH254)};\n"
    "\t\t\t\tconst GS = (window.__gh254ps = { gapWrites: 0, wstart: 0, bypassFired: false, bypassed: 0, bypassLate: 0, err: '' });\n"
    "\t\t\t\tif (GP.gap > 0) {\n"
    "\t\t\t\t\tconst fsx = (window.require ?? require)('fs');\n"
    "\t\t\t\t\tconst fsp0 = app.vault.adapter.fsPromises;\n"
    "\t\t\t\t\tconst o0 = fsp0.writeFile;\n"
    "\t\t\t\t\tfsp0.writeFile = async function (p, data, ...rest) {\n"
    "\t\t\t\t\t\tif (typeof p === 'string' && p.includes('/Lifecycle/')) {\n"
    "\t\t\t\t\t\t\tGS.gapWrites++;\n"
    "\t\t\t\t\t\t\tif (!GS.wstart) GS.wstart = performance.now();\n"
    "\t\t\t\t\t\t\tfsx.writeFileSync(p, '');\n"
    "\t\t\t\t\t\t\tawait new Promise((r) => setTimeout(r, GP.gap));\n"
    "\t\t\t\t\t\t}\n"
    "\t\t\t\t\t\treturn o0.call(this, p, data, ...rest);\n"
    "\t\t\t\t\t};\n"
    "\t\t\t\t}\n"
)
if NEW:
    bypass = (
        "\t\t\t\tP.modRef = app.vault.on('modify', (file) => {\n"
        "\t\t\t\t\tP.mods.push(now());\n"
        "\t\t\t\t\tif (GP.bypass && P.rec && !P.rec.stop && !GS.bypassFired && file && file.path && file.path.startsWith('Lifecycle/')) {\n"
        "\t\t\t\t\t\tGS.bypassFired = true;\n"
        "\t\t\t\t\t\tsetTimeout(() => {\n"
        "\t\t\t\t\t\t\ttry {\n"
        "\t\t\t\t\t\t\t\tif (!(P.rec && !P.rec.stop)) { GS.bypassLate++; return; }\n"
        "\t\t\t\t\t\t\t\tconst fsb = (window.require ?? require)('fs');\n"
        "\t\t\t\t\t\t\t\tconst full = app.vault.adapter.getFullPath(file.path);\n"
        "\t\t\t\t\t\t\t\tconst txt = fsb.readFileSync(full, 'utf8');\n"
        "\t\t\t\t\t\t\t\tconst i = txt.indexOf('current_value: ') + 15;\n"
        "\t\t\t\t\t\t\t\tlet k = i;\n"
        "\t\t\t\t\t\t\t\twhile (txt[k] >= '0' && txt[k] <= '9') k++;\n"
        "\t\t\t\t\t\t\t\tfsb.writeFileSync(full, txt.slice(0, i) + (Number(txt.slice(i, k)) + 1) + txt.slice(k));\n"
        "\t\t\t\t\t\t\t\tGS.bypassed++;\n"
        "\t\t\t\t\t\t\t} catch (e) { GS.err = String(e).slice(0, 80); }\n"
        "\t\t\t\t\t\t}, 200);\n"
        "\t\t\t\t\t}\n"
        "\t\t\t\t});\n"
    )
    sub(modify_old, gap + bypass)
else:
    sub(modify_old, gap + modify_old)

if NEW:
    # --- outcome line
    sub("${rec.odd.length ? '; counted: ' + rec.odd.join(', ') : ''}]`;",
        "${rec.odd.length ? '; counted: ' + rec.odd.join(', ') : ''}]` + ` probe{delayed ${rec.probe?.delayed}, applied ${rec.probe?.applied}, injected ${rec.probe?.injected}, badreads ${rec.probe?.badreads}, gapWrites ${rec.probe?.gapWrites}, bypassed ${rec.probe?.bypassed}, bypassLate ${rec.probe?.bypassLate}, wfn ${rec.probe?.wfn}, err ${rec.probe?.err || rec.probe?.applyErr}}`;")

    # --- recorder start: the doc-delay hook and the per-recording resets
    sub("\t\t\t\t\tconst R = (P.rec = { frames: 0,",
        "\t\t\t\t\tconst PR = ${J(SC557)};\n"
        "\t\t\t\t\tconst PS = (window.__sc557ps = { delayed: 0, applied: 0, injected: 0, badreads: 0, applyErr: '' });\n"
        "\t\t\t\t\twindow.__sc557on = true;\n"
        "\t\t\t\t\twindow.__gh254ps.wstart = 0;\n"
        "\t\t\t\t\twindow.__gh254ps.bypassFired = false;\n"
        "\t\t\t\t\tconst cm0 = leaf.view.editor.cm;\n"
        "\t\t\t\t\tif (PR.delay > 0 && !cm0.__sc557wrapped) {\n"
        "\t\t\t\t\t\tcm0.__sc557wrapped = true;\n"
        "\t\t\t\t\t\tconst orig = cm0.dispatch;\n"
        "\t\t\t\t\t\tlet target = null;\n"
        "\t\t\t\t\t\tlet timer = null;\n"
        "\t\t\t\t\t\tconst applyHeld = () => {\n"
        "\t\t\t\t\t\t\ttimer = null;\n"
        "\t\t\t\t\t\t\tconst want = target; target = null;\n"
        "\t\t\t\t\t\t\tconst have = cm0.state.doc.toString();\n"
        "\t\t\t\t\t\t\tif (want === null || want === have) return;\n"
        "\t\t\t\t\t\t\tlet a = 0; while (a < have.length && a < want.length && have[a] === want[a]) a++;\n"
        "\t\t\t\t\t\t\tlet b = 0; while (b < have.length - a && b < want.length - a && have[have.length - 1 - b] === want[want.length - 1 - b]) b++;\n"
        "\t\t\t\t\t\t\ttry { orig.call(cm0, { changes: { from: a, to: have.length - b, insert: want.slice(a, want.length - b) } }); window.__sc557ps.applied++; } catch (e) { window.__sc557ps.applyErr = String(e).slice(0, 80); }\n"
        "\t\t\t\t\t\t};\n"
        "\t\t\t\t\t\tcm0.dispatch = function (...args) {\n"
        "\t\t\t\t\t\t\tif (!window.__sc557on) return orig.apply(cm0, args);\n"
        "\t\t\t\t\t\t\tlet tr;\n"
        "\t\t\t\t\t\t\ttry { tr = args.length === 1 && args[0] && args[0].startState ? args[0] : cm0.state.update(...args); } catch (e) { return orig.apply(cm0, args); }\n"
        "\t\t\t\t\t\t\tif (!tr.docChanged) return orig.apply(cm0, args);\n"
        "\t\t\t\t\t\t\tif (tr.startState !== cm0.state) return orig.apply(cm0, args);\n"
        "\t\t\t\t\t\t\ttarget = tr.newDoc.toString();\n"
        "\t\t\t\t\t\t\twindow.__sc557ps.delayed++;\n"
        "\t\t\t\t\t\t\tif (timer === null) timer = setTimeout(applyHeld, PR.delay);\n"
        "\t\t\t\t\t\t};\n"
        "\t\t\t\t\t}\n"
        "\t\t\t\t\tconst R = (P.rec = { frames: 0,")

    # --- the card injection (starts at the first modify, or, with a write gap, when the slow write is issued) and the failing / torn read
    sub("\t\t\t\t\tconst diskFile = app.vault.adapter.getFullPath(leaf.view.file.path);\n",
        "\t\t\t\t\tconst diskFile0 = app.vault.adapter.getFullPath(leaf.view.file.path);\n"
        "\t\t\t\t\tconst diskFile = diskFile0;\n"
        "\t\t\t\t\tlet rf = 0;\n"
        "\t\t\t\t\tif (PR.inj) {\n"
        "\t\t\t\t\t\tconst [ib, iv, ims] = PR.inj.split(':').map(Number);\n"
        "\t\t\t\t\t\tlet t0 = null;\n"
        "\t\t\t\t\t\tlet done = false;\n"
        "\t\t\t\t\t\tconst inj = (ts) => {\n"
        "\t\t\t\t\t\t\tif (R.stop || done) return;\n"
        "\t\t\t\t\t\t\tif ((P.mods.length || window.__gh254ps.wstart) && t0 === null) t0 = ts;\n"
        "\t\t\t\t\t\t\tconst c = P.cardsRaw(leaf).find((x) => x.block === ib);\n"
        "\t\t\t\t\t\t\tconst inp = c ? Array.from(c.root.querySelectorAll('input')).find((i) => i.value !== '') : null;\n"
        "\t\t\t\t\t\t\tif (t0 !== null && ts - t0 <= ims) {\n"
        "\t\t\t\t\t\t\t\tif (inp && inp.value !== String(iv)) { if (inp.__sc557orig === undefined) inp.__sc557orig = inp.value; inp.value = String(iv); }\n"
        "\t\t\t\t\t\t\t\tif (inp) window.__sc557ps.injected++;\n"
        "\t\t\t\t\t\t\t} else if (t0 !== null) {\n"
        "\t\t\t\t\t\t\t\tfor (const cc of P.cardsRaw(leaf)) for (const i of Array.from(cc.root.querySelectorAll('input'))) if (i.__sc557orig !== undefined) { i.value = i.__sc557orig; delete i.__sc557orig; }\n"
        "\t\t\t\t\t\t\t\tdone = true;\n"
        "\t\t\t\t\t\t\t\treturn;\n"
        "\t\t\t\t\t\t\t}\n"
        "\t\t\t\t\t\t\trequestAnimationFrame(inj);\n"
        "\t\t\t\t\t\t};\n"
        "\t\t\t\t\t\trequestAnimationFrame(inj);\n"
        "\t\t\t\t\t}\n")
    sub("\t\t\t\t\t\t\tconst read = valuesOf(fs.readFileSync(diskFile, 'utf8'));\n",
        "\t\t\t\t\t\t\trf++;\n"
        "\t\t\t\t\t\t\tconst diskFile = (PR.badread === '1' || (PR.badread === 'alt' && rf % 2 === 0)) ? diskFile0 + '.sc557-missing' : diskFile0;\n"
        "\t\t\t\t\t\t\tif (diskFile !== diskFile0) window.__sc557ps.badreads++;\n"
        "\t\t\t\t\t\t\tconst read = valuesOf(fs.readFileSync(diskFile, 'utf8')).slice(0, PR.badread === 'torn' ? -1 : undefined);\n")

    # --- recorder stop: the probe state in the result, the doc-delay hook off
    sub("R.stop = true; if (R.finish) R.finish();", "R.stop = true; window.__sc557on = false; if (R.finish) R.finish();")
    # wfn: the NAME of adapter.fsPromises.writeFile after recStop ('writeFile' = the original is back; 'wrapped' = the recorder's own wrapper is still installed)
    sub("return (R.done = { frames: R.frames,", "return (R.done = { probe: { ...window.__sc557ps, ...window.__gh254ps, wfn: app.vault.adapter.fsPromises.writeFile.name }, frames: R.frames,")

open(dst, 'w').write(s)
print('wrote', dst, '(#254 recorder)' if NEW else '(UNCHANGED develop recorder: GH254_WRITE_GAP_MS only)')
