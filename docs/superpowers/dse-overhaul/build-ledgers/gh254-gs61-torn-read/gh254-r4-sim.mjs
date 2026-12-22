// Runs the REAL recorder source (extracted from the harness) in Node against a fake page; old and new recorder side by side.
import fs from 'fs'; import os from 'os'; import path from 'path';
const S = process.argv[2];
function load(file) {
  const src = fs.readFileSync(file, 'utf8');
  const a = src.indexOf('P.recStart = (leaf) => {'); const b0 = src.indexOf('P.recStop = () => {', a); const b = src.indexOf('\n', b0);
  const js = (0, eval)('`' + src.slice(a, b) + '`');
  const w0 = src.indexOf('const CATCH_UP_CAP_MS = 1000;', src.indexOf("id: 'G-S61'")); const w1 = src.indexOf("const T3 = 'Lifecycle/", w0);
  const wrong = new Function(src.slice(w0, w1) + '; return { wrongCards, staleStats };')();
  return { js, ...wrong };
}
const recs = { old: load(S + '/old.mjs'), new: load(S + '/new.mjs') };
const dir = fs.mkdtempSync(path.join(S, 'simvault-'));
const txt = (vals) => vals.map((v) => '```ds-counter\ncurrent_value: ' + v + '\n```\n').join('');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function run(kind, name, fn) {
  const file = path.join(dir, kind + '-' + name.replace(/\W+/g, '_') + '.md'); const other = file + '.other.md';
  const w = { file, other, doc: [5, 5, 5], cards: [5, 5, 5], pend: new Set(), raf: [], ts: 0 };
  fs.writeFileSync(file, txt(w.doc)); fs.writeFileSync(other, txt([1, 1, 1]));
  const roots = [{}, {}, {}, {}];
  let impl = async (p, d) => { fs.writeFileSync(p, d); };
  const fsp = { writeFile(...a) { w.thisOk = this === fsp; return (w.lastPromise = impl(...a)); } };
  w.fsp = fsp; w.orig = fsp.writeFile; w.setImpl = (f) => (impl = f);
  const app = { vault: { adapter: { fsPromises: fsp, getFullPath: (p) => p } } };
  const leaf = { view: { file: { path: file }, editor: { cm: { state: { doc: { toString: () => txt(w.doc) } } } } } };
  const P = { rec: null, clickBlock: {}, cardsRaw: () => w.cards.map((value, block) => ({ block, root: roots[block], value })) };
  const reg = { liveEntries: () => roots.map((root, i) => ({ root, view: { hasPendingWrite: () => w.pend.has(i) } })) };
  new Function('P', 'reg', 'app', 'window', 'requestAnimationFrame', recs[kind].js)(P, reg, app, { require: (m) => (m === 'fs' ? fs : null) }, (f) => w.raf.push(f));
  w.P = P; w.leaf = leaf; w.start = () => P.recStart(leaf);
  w.frames = (n) => { for (let i = 0; i < n; i++) { w.ts += 16.7; const q = w.raf; w.raf = []; q.forEach((f) => f(w.ts)); } };
  // a write under manual control: truncate now, fill on .fill(), settle on .settle()
  w.manual = () => { const c = {}; w.setImpl((p, d) => { fs.writeFileSync(p, ''); return new Promise((res, rej) => { c.fill = () => fs.writeFileSync(p, d); c.settle = async () => { res(); await sleep(0); }; c.fail = async (e) => { rej(e); await sleep(0); }; }); }); return c; };
  w.write = (vals, f = file) => fsp.writeFile(f, txt(vals), 'utf8');
  w.start();
  const extra = await fn(w);
  const rec = P.recStop();
  const v = recs[kind].wrongCards(rec);
  return (v ? 'FAIL: ' + v.slice(0, 118) : 'pass') + (extra ? '  {' + extra + '}' : '') + (kind === 'new' ? `  T${rec.torn}/E${rec.tornExpl}/U${rec.tornLongest} k${JSON.stringify(rec.k)}` : '') + (fsp.writeFile === w.orig ? '' : '  NOT RESTORED');
}
const C = {
  'natural tear 10 fr, 2nd write, card ahead': async (w) => { w.frames(3); const c = w.manual(); w.cards = [6, 5, 5]; w.write([6, 5, 5]); w.frames(10); c.fill(); await c.settle(); w.frames(1); w.doc = [6, 5, 5]; w.frames(5); },
  'wrong card (neither) only during a tear of 5': async (w) => { w.frames(3); const c = w.manual(); w.write([6, 5, 5]); w.cards = [5, 5, 6]; w.frames(5); w.cards = [6, 5, 5]; c.fill(); await c.settle(); w.doc = [6, 5, 5]; w.frames(5); },
  'wrong card 2 frames inside a tear of 5': async (w) => { w.frames(3); const c = w.manual(); w.write([6, 5, 5]); w.frames(3); w.cards = [5, 5, 6]; w.frames(2); w.cards = [6, 5, 5]; c.fill(); await c.settle(); w.doc = [6, 5, 5]; w.frames(5); },
  'wrong card 2 frames, whole reads (parity of the row above)': async (w) => { w.frames(3); w.cards = [5, 5, 6]; w.frames(2); w.cards = [5, 5, 5]; w.frames(5); },
  'wrong VALUE written (block 2 not 0), card follows it': async (w) => { w.frames(3); const c = w.manual(); w.write([5, 5, 6]); w.cards = [5, 5, 6]; w.frames(5); c.fill(); await c.settle(); w.doc = [5, 5, 6]; w.frames(5); },
  'same wrong value, no tear': async (w) => { w.frames(3); await w.write([5, 5, 6]); w.cards = [5, 5, 6]; w.frames(5); w.doc = [5, 5, 6]; w.frames(5); },
  'tear never ends, write never settles': async (w) => { w.frames(3); w.manual(); w.write([6, 5, 5]); w.frames(100); },
  'tear never ends, write settled': async (w) => { w.frames(3); const c = w.manual(); w.write([6, 5, 5]); await c.settle(); w.frames(20); },
  'write rejects, note left empty': async (w) => { w.frames(3); const c = w.manual(); let got = ''; const p = w.write([6, 5, 5]).catch((e) => (got = e.message)); await c.fail(new Error('EIO')); await p; w.frames(20); return 'product saw ' + got; },
  'tear 5 fr, write of ANOTHER note in flight': async (w) => { w.frames(3); w.setImpl(() => new Promise(() => {})); w.write([9, 9, 9], w.other); fs.writeFileSync(w.file, ''); w.frames(5); fs.writeFileSync(w.file, txt([5, 5, 5])); w.frames(3); },
  'tear 5 fr, no write at all': async (w) => { w.frames(3); fs.writeFileSync(w.file, ''); w.frames(5); fs.writeFileSync(w.file, txt([5, 5, 5])); w.frames(3); },
  'write in flight with another value count, tear 5': async (w) => { w.frames(3); const c = w.manual(); w.write([6, 5]); w.frames(5); c.fill(); await c.settle(); w.doc = [6, 5]; w.cards = [6, 5]; w.frames(5); },
  'two queued writes issued together, cards ahead': async (w) => { w.frames(3); const c1 = w.manual(); w.write([6, 5, 5]); const c2 = w.manual(); w.write([6, 6, 5]); w.cards = [6, 6, 5]; w.frames(6); c1.fill(); await c1.settle(); w.frames(2); c2.fill(); await c2.settle(); w.frames(1); w.doc = [6, 6, 5]; w.frames(5); },
  'issued in order, disk ends on the OLDER one': async (w) => { w.frames(3); const c1 = w.manual(); w.write([6, 5, 5]); const c2 = w.manual(); w.write([6, 6, 5]); w.frames(2); c2.fill(); await c2.settle(); c1.fill(); await c1.settle(); w.frames(3); w.doc = [6, 5, 5]; w.cards = [6, 5, 5]; w.frames(3); },
  'write in flight when recStart wraps, then a seen write': async (w) => { w.P.recStop(); const c = w.manual(); w.write([6, 5, 5]); w.P.rec = null; w.start(); w.frames(2); c.fill(); await c.settle(); w.frames(3); w.doc = [6, 5, 5]; w.cards = [6, 5, 5]; w.setImpl(async (p, d) => fs.writeFileSync(p, d)); await w.write([6, 6, 5]); w.doc = [6, 6, 5]; w.cards = [6, 6, 5]; w.frames(3); },
  'data on disk, promise settles 5 frames late': async (w) => { w.frames(3); const c = w.manual(); w.write([6, 5, 5]); c.fill(); w.cards = [6, 5, 5]; w.frames(3); w.doc = [6, 5, 5]; w.frames(2); await c.settle(); w.frames(5); },
  'whole but not yet settled at recStop': async (w) => { w.frames(3); const c = w.manual(); w.write([6, 5, 5]); c.fill(); w.cards = [6, 5, 5]; w.doc = [6, 5, 5]; w.frames(5); },
  'write past the wrapper (append/rename route)': async (w) => { w.frames(3); await w.write([6, 5, 5]); w.doc = [6, 5, 5]; w.cards = [6, 5, 5]; w.frames(3); fs.writeFileSync(w.file, txt([6, 6, 5])); w.doc = [6, 6, 5]; w.cards = [6, 6, 5]; w.frames(3); },
  'only write is past the wrapper': async (w) => { w.frames(3); fs.writeFileSync(w.file, txt([6, 5, 5])); w.doc = [6, 5, 5]; w.cards = [6, 5, 5]; w.frames(3); },
  'wrapper bookkeeping throws (wErr)': async (w) => { w.frames(3); w.setImpl(async () => {}); let e0 = 'none'; try { await w.fsp.writeFile(w.file, { toString() { throw new Error('boom'); } }); } catch (e) { e0 = e.message; } w.frames(3); return 'product saw ' + e0; },
  'original throws synchronously': async (w) => { w.frames(3); w.setImpl(() => { throw new Error('sync'); }); let e0 = 'none'; try { w.write([6, 5, 5]); } catch (e) { e0 = e.message; } w.frames(3); return 'product saw ' + e0 + ' inFlight ' + (w.P.rec.inFlight ?? 'n/a'); },
  'same promise, this kept': async (w) => { w.setImpl(async (p, d) => fs.writeFileSync(p, d)); const p = w.write([5, 5, 5]); const same = p === w.lastPromise; await p; w.frames(3); return `same promise ${same}, this ${w.thisOk}`; },
  'recStart twice without recStop (cell (e) throws)': async (w) => { w.frames(3); w.start(); w.frames(3); await w.write([6, 5, 5]); w.doc = [6, 5, 5]; w.cards = [6, 5, 5]; w.frames(3); return 'writes ' + w.P.rec.writes; },
  'no frame ran at all': async () => {},
  'tear from frame 1, no whole read, no write, never ends': async (w) => { fs.writeFileSync(w.file, ''); w.frames(2); },
};
process.on('unhandledRejection', (e) => console.log('UNHANDLED', e.message));
for (const [n, f] of Object.entries(C)) { console.log('* ' + n); for (const k of ['old', 'new']) console.log('    ' + k + ': ' + (await run(k, n, f))); }
