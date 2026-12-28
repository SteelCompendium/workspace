// re-review probes for PR #337 at 99b58672, never committed. Lives in test/dom/framework/ of the scratch clone.
import { Notice } from '../../mocks/obsidian';
import { MANIFEST_PATH, STATE_PATH, captureWindows, control, makeSyncHarness, seedLegacyTree, settle, until, windowTitles } from '../../fakes/syncHarness';
import type { SyncHarness } from '../../fakes/syncHarness';
import { sha256Hex } from '@/data/manifest';

const OLD = 'Old compendium folder';
const FILES = 'This folder already has files in it';
const EDIT = 'legacy text PLUS MY OWN NOTES';
let windows: ReturnType<typeof captureWindows>;
beforeEach(() => { Notice.notices.length = 0; document.body.innerHTML = ''; windows = captureWindows(); jest.spyOn(console, 'error').mockImplementation(() => {}); jest.spyOn(console, 'warn').mockImplementation(() => {}); });
afterEach(() => { windows.restore(); jest.restoreAllMocks(); });
const J = (h: SyncHarness, p: string) => { const r = h.vault.adapter.store.get(p); return r === undefined ? null : JSON.parse(r); };
const hash = (t: string) => sha256Hex(new TextEncoder().encode(t));
const dest = (h: SyncHarness, d: string) => { h.plugin.settings.compendiumDestinationDirectory = d; };
const has = (id: string) => document.querySelector(`[data-dse-control="${id}"]`) !== null;
const sync = async (h: SyncHarness) => { await h.plugin.syncCompendium(); await settle(10); };
const trash = async (h: SyncHarness) => { if (has('sync.old-root.trash')) { control('sync.old-root.trash').click(); await settle(30); } };

/** A: real Sync, then a later migration in A moves an EDITED file and is stopped. */
async function stopped(count = 2) {
	const h = await makeSyncHarness('A');
	h.server.publish('v1', { 'kit/zz.md': 'zz' });
	await sync(h);
	const pairs = seedLegacyTree(h.vault, count, 'A');
	for (const p of pairs) h.vault.setText(`A/${p.oldRelative}`, EDIT);
	let moves = 0;
	h.fileManager.beforeRename = () => { moves++; };
	const run = await h.plugin.migrationService.execute(await h.plugin.migrationService.plan('A'), { writeReportNote: false, shouldAbort: () => moves >= 1 });
	h.fileManager.beforeRename = null;
	const rel = run.migrated[0].newRelative;
	expect(J(h, MANIFEST_PATH).releaseTag).toBe('v1');
	h.server.publish('v2', { 'kit/zz.md': 'zz', [rel]: 'official' });
	return { h, rel };
}
const manifestJson = async (root: string, tag: string, files: Record<string, string>) => JSON.stringify({ schemaVersion: 1, source: 'SteelCompendium/data-unified', releaseTag: tag, locale: 'en', format: 'md-dse', root, syncedAt: 'x',
	files: Object.fromEntries(await Promise.all(Object.entries(files).map(async ([k, v]) => [k, await hash(v)]))) });

describe('finding 1 variants: the pre-migration edit must stay', () => {
	test('A1 empty new folder', async () => {
		const { h, rel } = await stopped(); dest(h, 'B'); await sync(h);
		expect(windowTitles()).toEqual([OLD]); await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/kit/zz.md']); expect(h.vault.text(`A/${rel}`)).toBe(EDIT);
	});
	test('A2 non-empty B cancelled, then C (non-empty), sync into C', async () => {
		const { h, rel } = await stopped(); h.vault.setText('B/m.md', 'm'); h.vault.setText('C/m.md', 'm');
		dest(h, 'B'); await sync(h); expect(windowTitles()).toEqual([FILES]);
		windows.legacy[0].close(); await settle(5);
		dest(h, 'C'); await sync(h); control('sync.legacy.sync-into').click(); await settle(40);
		expect(windowTitles()).toEqual([OLD]); await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/kit/zz.md']); expect(h.vault.text(`A/${rel}`)).toBe(EDIT);
	});
	test('A3 B cancelled, back to A, migration in A run to its end, then B', async () => {
		const { h, rel } = await stopped(3); h.vault.setText('B/m.md', 'm');
		dest(h, 'B'); await sync(h); windows.legacy[0].close(); await settle(5);
		dest(h, 'A');
		const run = await h.plugin.migrationService.execute(await h.plugin.migrationService.plan('A'), { writeReportNote: false });
		const rels = [rel, ...run.migrated.map((r) => r.newRelative)];
		h.server.publish('v3', Object.fromEntries([['kit/zz.md', 'zz'], ...rels.map((r) => [r, 'official'])]));
		dest(h, 'B'); await sync(h); control('sync.legacy.sync-into').click(); await settle(40);
		await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/kit/zz.md']);
		for (const r of rels) expect(h.vault.text(`A/${r}`)).toBe(EDIT);
	});
	test('A4 the Sync into B fails (download), is retried', async () => {
		const { h, rel } = await stopped(); h.vault.setText('B/m.md', 'm');
		dest(h, 'B'); h.server.downloadStatus = 500; await sync(h); control('sync.legacy.sync-into').click(); await settle(40);
		expect(windowTitles()).toEqual([]);
		h.server.downloadStatus = null; await sync(h); control('sync.legacy.sync-into').click(); await settle(40);
		expect(windowTitles()).toEqual([OLD]); await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/kit/zz.md']); expect(h.vault.text(`A/${rel}`)).toBe(EDIT);
	});
	test('A5 a write into B fails half-way, is retried', async () => {
		const { h, rel } = await stopped(); h.vault.failWrites.add(`B/${rel}`);
		dest(h, 'B'); await h.plugin.syncCompendium().catch(() => {}); await settle(10);
		expect(windowTitles()).toEqual([]); expect(h.fileManager.trashed).toEqual([]);
		h.vault.failWrites.clear(); await sync(h); if (has('sync.legacy.sync-into')) { control('sync.legacy.sync-into').click(); await settle(40); }
		expect(windowTitles()).toEqual([OLD]); await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/kit/zz.md']); expect(h.vault.text(`A/${rel}`)).toBe(EDIT);
	});
	test('A6 B holds an old-layout compendium; "sync without moving" there', async () => {
		const { h, rel } = await stopped(); seedLegacyTree(h.vault, 25, 'B');
		dest(h, 'B'); await sync(h); control('migration.preview.sync-anyway').click(); await settle(60);
		expect(h.vault.text(`B/kit/zz.md`)).toBe('zz'); await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/kit/zz.md']); expect(h.vault.text(`A/${rel}`)).toBe(EDIT);
	});
	test.each([['a string', '"x"'], ['a list with non-texts', '[null, 3, {}]'], ['null', 'null']])('A7 stored movedElsewhere is %s: the Sync works; migrated list still counts', async (_n, raw) => {
		const { h, rel } = await stopped();
		const s = J(h, STATE_PATH); s.movedElsewhere = JSON.parse(raw); h.vault.adapter.store.set(STATE_PATH, JSON.stringify(s));
		dest(h, 'B'); await sync(h); expect(windowTitles()).toEqual([OLD]); await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/kit/zz.md']); expect(h.vault.text(`A/${rel}`)).toBe(EDIT);
	});
});

describe('Destination shapes', () => {
	const REL = { 'a.md': '1', 'New/a.md': '2', 'x/New/a.md': '3', 'x/a.md': '4' };
	test.each([['A', 'A/New'], ['A/New', 'A'], ['A', 'A/x'], ['A/x', 'A'], ['A/x/New', 'A/x'], ['A', 'B']])('B1 %s -> %s: every release file is in the new folder after the trash, user files stay', async (from, to) => {
		const h = await makeSyncHarness(from); h.server.publish('v1', REL); await sync(h);
		h.vault.setText(`${from}/mine.md`, 'mine'); h.vault.setText('mine.md', 'mine');
		dest(h, to); await sync(h);
		if (has('sync.legacy.sync-into')) { control('sync.legacy.sync-into').click(); await settle(40); }
		await trash(h);
		for (const k of Object.keys(J(h, MANIFEST_PATH).files)) expect([k, h.vault.text(`${to}/${k}`)]).toEqual([k, (REL as Record<string, string>)[k]]);
		expect(h.vault.text(`${from}/mine.md`)).toBe('mine'); expect(h.vault.text('mine.md')).toBe('mine');
	});
	test('B2 changed twice with the first window open; both windows answered with trash', async () => {
		const h = await makeSyncHarness('A'); h.server.publish('v1', { 'a.md': '1' }); await sync(h);
		dest(h, 'B'); await sync(h); dest(h, 'C'); await sync(h);
		expect(windowTitles()).toEqual([OLD, OLD]);
		await trash(h); await trash(h);
		expect(h.fileManager.trashed.sort()).toEqual(['A/a.md', 'B/a.md']); expect(h.vault.text('C/a.md')).toBe('1');
	});
	test('B3 changed back to A and Synced while the window about A is open, then the Destination set to B again: nothing of the tracked folder is trashed', async () => {
		const h = await makeSyncHarness('A'); h.server.publish('v1', { 'a.md': '1' }); await sync(h);
		dest(h, 'B'); await sync(h); dest(h, 'A'); await h.plugin.syncCompendium(); await settle(10);
		if (has('sync.legacy.sync-into')) { control('sync.legacy.sync-into').click(); await settle(40); }
		dest(h, 'B');
		const first = document.querySelectorAll<HTMLButtonElement>('[data-dse-control="sync.old-root.trash"]')[0]; first.click(); await settle(30);
		expect(J(h, MANIFEST_PATH).root).toBe('A'); expect(h.vault.text('A/a.md')).toBe('1');
	});
	test('B4 same name as a compendium file, the user\'s own text, never synced there; edits during the open window', async () => {
		const h = await makeSyncHarness('A'); h.vault.setText('A/kit/k.md', 'MINE'); h.server.publish('v1', { 'a.md': '1', 'b.md': '2', 'kit/k.md': 'official' });
		await sync(h); if (has('sync.legacy.sync-into')) { control('sync.legacy.sync-into').click(); await settle(40); }
		dest(h, 'B'); await sync(h); h.vault.setText('A/a.md', 'edited now'); await trash(h);
		expect(h.fileManager.trashed).toEqual(['A/b.md']); expect(h.vault.text('A/kit/k.md')).toBe('MINE');
	});
	test('B5 case-only change on a case-insensitive disk: no window, nothing trashed', async () => {
		const h = await makeSyncHarness('DS Compendium'); h.vault.caseInsensitive = true; h.server.publish('v1', { 'a.md': '1' }); await sync(h);
		dest(h, 'ds compendium'); await h.plugin.syncCompendium().catch(() => {}); await settle(20);
		expect(windowTitles()).not.toContain(OLD); expect(h.fileManager.trashed).toEqual([]);
	});
	test('B6 malformed manifest (files null / root not a text): nothing trashed', async () => {
		for (const patch of [{ files: null }, { root: 5 }, { root: '' }, { root: '..' }, { root: '/' }, { files: { '../out.md': 'x', 'a.md': 5 } }]) {
			const h = await makeSyncHarness('A'); h.server.publish('v1', { 'a.md': '1', '../out.md': 'q' }); h.vault.setText('A/a.md', 'MINE'); h.vault.setText('a.md', '1');
			h.vault.adapter.store.set(MANIFEST_PATH, JSON.stringify({ ...JSON.parse(await manifestJson('A', 'v0', { 'a.md': '1' })), ...patch }));
			dest(h, 'B'); await h.plugin.syncCompendium().catch(() => {}); await settle(20); await trash(h);
			expect([JSON.stringify(patch), h.fileManager.trashed]).toEqual([JSON.stringify(patch), []]);
			document.body.innerHTML = '';
		}
	});
});

// Known-gap probes: written to state the SAFE outcome. A red here is a finding.
describe('gaps', () => {
	test('G1 7.0.7 had already replaced the record (state root B, empty, no movedElsewhere) before the update', async () => {
		const h = await makeSyncHarness('B');
		h.vault.setText('A/kit/edited.md', EDIT); h.vault.setText('B/m.md', 'm');
		h.vault.adapter.store.set(MANIFEST_PATH, await manifestJson('A', 'v1', { 'kit/edited.md': EDIT }));
		h.vault.adapter.store.set(STATE_PATH, JSON.stringify({ schemaVersion: 1, root: 'B', migrated: [], pending: {}, declined: false, incomplete: false, updatedAt: 'x' }));
		h.server.publish('v2', { 'kit/edited.md': 'official' });
		await sync(h); control('sync.legacy.sync-into').click(); await settle(40); await trash(h);
		expect(h.fileManager.trashed).toEqual([]);
	});
	test('G2 the record is cleared, then the manifest save fails; the retry', async () => {
		const { h, rel } = await stopped(); dest(h, 'B');
		const spy = jest.spyOn(h.plugin.manifestStore, 'save').mockRejectedValueOnce(new Error('ENOSPC'));
		await h.plugin.syncCompendium().catch(() => {}); await settle(10); spy.mockRestore();
		expect(windowTitles()).toEqual([]);
		await sync(h); if (has('sync.legacy.sync-into')) { control('sync.legacy.sync-into').click(); await settle(40); }
		await trash(h);
		expect(h.fileManager.trashed).not.toContain(`A/${rel}`);
	});
	test('G3 edited before the migration, edited again after it, Sync in A keeps it, the second edit is undone, Destination -> B', async () => {
		const h = await makeSyncHarness('A');
		const [x] = seedLegacyTree(h.vault, 1, 'A'); h.vault.setText(`A/${x.oldRelative}`, EDIT);
		await h.plugin.migrationService.execute(await h.plugin.migrationService.plan('A'), { writeReportNote: false });
		h.vault.setText(`A/${x.newRelative}`, `${EDIT} and more`);
		h.server.publish('v1', { [x.newRelative]: 'official' }); await sync(h);
		expect(h.vault.text(`A/${x.newRelative}`)).toBe(`${EDIT} and more`);
		h.vault.setText(`A/${x.newRelative}`, EDIT);
		dest(h, 'B'); await sync(h); await trash(h);
		expect(h.fileManager.trashed).toEqual([]);
	});
	test('G4 the migration state file is unreadable', async () => {
		const { h, rel } = await stopped(); h.vault.adapter.store.set(STATE_PATH, '{ broken');
		dest(h, 'B'); await sync(h); await trash(h);
		expect(h.fileManager.trashed).not.toContain(`A/${rel}`);
	});
});

test('U1 unload while the window is open, then a click on the detached trash button', async () => {
	const h = await makeSyncHarness('A'); h.server.publish('v1', { 'a.md': '1' }); await sync(h);
	dest(h, 'B'); await sync(h); const btn = control('sync.old-root.trash');
	h.plugin.unload(); await settle(5); btn.click(); await settle(30);
	console.info('U1 trashed after a click on a detached button:', h.fileManager.trashed);
	expect(windowTitles()).toEqual([]);
});
test('U2 a release-tagged 7.0.7 vault, nothing migrated, dismissed by Escape: tree unchanged', async () => {
	const h = await makeSyncHarness('B'); h.vault.setText('A/a.md', '1'); h.vault.adapter.store.set(MANIFEST_PATH, await manifestJson('A', 'v1', { 'a.md': '1' }));
	h.server.publish('v2', { 'a.md': '2' }); await sync(h); expect(windowTitles()).toEqual([OLD]);
	document.querySelector<HTMLButtonElement>('[data-dse-control="sync.old-root.keep"]')!.click(); await settle(10);
	expect([h.fileManager.trashed, h.vault.text('A/a.md'), h.vault.text('B/a.md')]).toEqual([[], '1', '2']);
	void until;
});
