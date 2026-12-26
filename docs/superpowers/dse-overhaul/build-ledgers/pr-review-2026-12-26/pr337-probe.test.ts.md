// review probes, never committed
import { Notice } from '../../mocks/obsidian';
import { MANIFEST_PATH, STATE_PATH, captureWindows, control, makeSyncHarness, seedLegacyTree, settle, until, windowTitles, treeOf, diffTree } from '../../fakes/syncHarness';
import { sha256Hex } from '@/data/manifest';
const OLD = 'Old compendium folder';
const COMBO = process.env.COMBO === '1';
let windows: ReturnType<typeof captureWindows>;
beforeEach(() => { Notice.notices.length = 0; document.body.innerHTML = ''; windows = captureWindows(); jest.spyOn(console, 'error').mockImplementation(() => {}); jest.spyOn(console, 'warn').mockImplementation(() => {}); });
afterEach(() => { windows.restore(); jest.restoreAllMocks(); });
const J = (h: any, p: string) => { const r = h.vault.adapter.store.get(p); return r === undefined ? null : JSON.parse(r); };
const EDIT = 'legacy text PLUS MY OWN NOTES';

/** A has a real Sync; then two legacy files turn up (one edited), and the migration moves the edited one and is stopped. */
async function stoppedSecondMigration(firstTagReal = true) {
	const h = await makeSyncHarness('A');
	const [x, y] = seedLegacyTree(h.vault, 2, 'A');
	const legacy = { [x.oldRelative]: EDIT, [y.oldRelative]: 'legacy y' };
	for (const p of [x, y]) h.vault.files.delete(`A/${p.oldRelative}`);
	h.server.publish('v1', { 'kit/zz-probe.md': 'zz A' });
	if (firstTagReal) { await h.plugin.syncCompendium(); await settle(3); }
	for (const [k, t] of Object.entries(legacy)) h.vault.setText(`A/${k}`, t);
	const plan = await h.plugin.migrationService.plan('A');
	let moved = 0;
	const first = plan.renames[0];
	await h.plugin.migrationService.execute(plan, { writeReportNote: false, onProgress: (_d: number, _t: number, phase: string) => { if (phase === 'move') moved++; }, shouldAbort: () => moved >= 1 } as never);
	return { h, x, y, first };
}

test('P0 released-shape migrated: manifest, file edited before 7.0, Destination changed: not offered (the hold)', async () => {
	const h = await makeSyncHarness('B');
	h.vault.setText('A/kit/edited.md', EDIT); h.vault.setText('A/kit/plain.md', 'plain v7'); h.vault.setText('A/kit/stale.md', 'stale old');
	const hash = (t: string) => sha256Hex(new TextEncoder().encode(t));
	h.vault.adapter.store.set(MANIFEST_PATH, JSON.stringify({ schemaVersion: 1, source: 'SteelCompendium/data-unified', releaseTag: 'migrated:x', locale: 'en', format: 'md-dse', root: 'A', syncedAt: 'x',
		files: { 'kit/edited.md': await hash(EDIT), 'kit/plain.md': await hash('plain v7'), 'kit/stale.md': await hash('stale old') } }));
	// 7.0.7 state shape: no pending, no landed
	h.vault.adapter.store.set(STATE_PATH, JSON.stringify({ schemaVersion: 1, root: 'A', migrated: ['kit/edited.md', 'kit/plain.md', 'kit/stale.md'], declined: false, incomplete: false, updatedAt: 'x' }));
	h.server.publish('v2', { 'kit/edited.md': 'official', 'kit/plain.md': 'plain v7', 'kit/stale.md': 'stale new' });
	await h.plugin.syncCompendium(); await settle();
	expect(windowTitles()).toEqual([OLD]);
	control('sync.old-root.trash').click(); await settle();
	expect(h.fileManager.trashed).toEqual(['A/kit/plain.md']);
	expect(h.vault.text('A/kit/edited.md')).toBe(EDIT);
});

test.each([['empty new folder', false], ['new folder holding a user note', true]])('P1 second migration stopped, real tag, Destination -> %s: is the pre-migration edit offered?', async (_n, note) => {
	const { h, first } = await stoppedSecondMigration();
	const rel = first.newRelative;
	const text = h.vault.text(`A/${rel}`);
	console.info('P1', note, 'moved', rel, JSON.stringify(text), 'manifest tag', J(h, MANIFEST_PATH).releaseTag, 'state', JSON.stringify(J(h, STATE_PATH)));
	expect(text).toBe(EDIT);
	expect(J(h, MANIFEST_PATH).files[rel]).toBeDefined();
	h.plugin.settings.compendiumDestinationDirectory = 'B';
	if (note) h.vault.setText('B/mine.md', 'mine');
	h.server.publish('v2', { 'kit/zz-probe.md': 'zz A', [rel]: 'official text' });
	await h.plugin.syncCompendium(); await settle();
	console.info('P1 windows', windowTitles(), 'state after', JSON.stringify(J(h, STATE_PATH)));
	if (note) { control('sync.legacy.sync-into').click(); await settle(60); }
	console.info('P1 windows', windowTitles(), document.querySelector('.dse-modal__body')?.textContent);
	control('sync.old-root.trash').click(); await settle();
	console.info('P1 trashed', h.fileManager.trashed, Notice.notices.slice(-1));
	expect(h.fileManager.trashed).not.toContain(`A/${rel}`);
});

test('P2 turning the plugin off closes the old-folder window', async () => {
	const h = await makeSyncHarness('A');
	h.server.publish('v1', { 'kit/a.md': 'a' });
	await h.plugin.syncCompendium(); await settle(3);
	h.plugin.settings.compendiumDestinationDirectory = 'B';
	await h.plugin.syncCompendium(); await settle();
	expect(windowTitles()).toEqual([OLD]);
	(h.plugin as any)._loaded = true;
	h.plugin.unload(); await settle();
	const titles = windowTitles();
	if (titles.length) { control('sync.old-root.trash').click(); await settle(); }
	console.info('P2 after unload', titles, 'trashed', h.fileManager.trashed);
	expect(titles).toEqual([]);
});

test('P3 plugin turned off while the Sync runs: no old-folder window opens afterwards', async () => {
	const h = await makeSyncHarness('A');
	h.server.publish('v1', { 'kit/a.md': 'a' });
	await h.plugin.syncCompendium(); await settle(3);
	h.plugin.settings.compendiumDestinationDirectory = 'B';
	let go!: () => void; h.server.gate = new Promise<void>((r) => { go = r; });
	const s = h.plugin.syncCompendium(); await settle(3);
	(h.plugin as any)._loaded = true; h.plugin.unload(); go(); await s; await settle();
	expect(windowTitles()).toEqual([]);
});

test('P4 (develop behaviour) Phase 2, same folder: a file edited before the migration that the release dropped', async () => {
	const h = await makeSyncHarness('A');
	const [x, y] = seedLegacyTree(h.vault, 2, 'A');
	h.vault.setText(`A/${x.oldRelative}`, EDIT);
	await h.plugin.migrationService.execute(await h.plugin.migrationService.plan('A'), { writeReportNote: false });
	h.server.publish('v1', { [y.newRelative]: 'official y' });
	Notice.notices.length = 0;
	const before = treeOf(h.vault);
	await h.plugin.syncCompendium(); await settle();
	console.info('P4 trashed', h.fileManager.trashed, Notice.notices.slice(-1), 'backup copies', h.vault.paths().filter((p) => p.includes('backup')), Object.keys(diffTree(before, treeOf(h.vault))));
	expect(h.fileManager.trashed).not.toContain(`A/${x.newRelative}`);
});

test('P5 #278 end to end: migrate A, Destination -> B (user files), Sync now -> notice only; the next Sync asks about B', async () => {
	const h = await makeSyncHarness('A');
	seedLegacyTree(h.vault, 25, 'A'); h.vault.setText('B/mine.md', 'mine');
	h.server.publish('v1', { 'kit/zz.md': 'zz' });
	await h.plugin.syncCompendium(); await settle();
	control('migration.preview.move').click();
	await until(() => document.querySelector('[data-dse-control="migration.summary.sync-now"]') !== null, 'summary');
	h.plugin.settings.compendiumDestinationDirectory = 'B';
	const before = treeOf(h.vault);
	control('migration.summary.sync-now').click(); await settle();
	expect(treeOf(h.vault)).toEqual(before); expect(h.server.calls).toEqual([]);
	console.info('P5', Notice.notices.slice(-2));
	await h.plugin.syncCompendium(); await settle();
	expect(windowTitles()).toEqual(['This folder already has files in it']);
});

test('P6 #278 preview: Destination -> B, Sync without moving -> notice, nothing written; back to A still offers the move', async () => {
	const h = await makeSyncHarness('A');
	seedLegacyTree(h.vault, 25, 'A'); h.vault.setText('B/mine.md', 'mine');
	h.server.publish('v1', { 'kit/zz.md': 'zz' });
	await h.plugin.syncCompendium(); await settle();
	h.plugin.settings.compendiumDestinationDirectory = 'B';
	const before = treeOf(h.vault);
	control('migration.preview.sync-anyway').click(); await settle();
	expect(treeOf(h.vault)).toEqual(before); expect(h.server.calls).toEqual([]);
	h.plugin.settings.compendiumDestinationDirectory = 'A';
	await h.plugin.syncCompendium(); await settle();
	expect(windowTitles()).toEqual(['Move your compendium to the 7.0.0 layout']);
});
