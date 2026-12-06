// Run after browser.cjs against the local build and then against the published Sites URL.
// node gallery/catalogo-v1/tests/release-0.5.16.cjs http://127.0.0.1:8000
const assert = require('node:assert/strict');
const { createHash } = require('node:crypto');
const { test } = require('node:test');
const { chromium } = require('playwright');
const manifest = require('../asset-manifest.json');
const catalog = require('../src/style-data.json');

test('release 0.5.16: version, selection, categories and published image bytes', {timeout: 180000}, async t => {
  const base = new URL(process.argv[2]);
  base.search = '';
  base.hash = '';
  const browser = await chromium.launch({channel: process.env.BROWSER_CHANNEL});
  t.after(() => browser.close());
  const page = await browser.newPage({viewport: {width: 1440, height: 900}});
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  const response = await page.goto(base.href);
  assert.ok(response && response.ok(), 'Catalog page must load');
  const data = await page.locator('#style-data').evaluate(node => JSON.parse(node.textContent));
  assert.equal(data.version, '0.5.16');
  assert.equal(manifest.v1_catalog_version, '0.5.16');
  assert.equal(data.items.length, 112);
  assert.equal(data.families.length, 11);
  const expected = new Map(manifest.assets.map(asset => [asset.style_id, asset]));
  assert.equal(expected.size, 112);
  assert.deepEqual(data.items.map(item => item.id).sort(), [...expected.keys()].sort());
  assert.equal(await page.locator('article[data-style-id]').count(), 112);
  assert.match(await page.locator('.header-meta').innerText(), /0\.5\.16/);
  assert.match(await page.locator('.site-footer').innerText(), /0\.5\.16/);
  assert.equal(await page.locator('.card-meta').filter({hasText: 'Incluso nella 0.5.16'}).count(), 112);
  assert.equal(await page.locator('#family-filter option').count(), 12);
  assert.deepEqual(data.items.map(item => item.index), Array.from({length: 112}, (_, i) => i + 1));
  assert.deepEqual(data.items.map(item => item.id), manifest.release_candidate_ids);
  for (const id of ['surreal-editorial', 'screened-forms', 'motion-proof', 'impronta-di-gusto', 'carta-comune']) {
    assert.ok(!expected.has(id), id);
  }
  const search = page.getByRole('searchbox');
  for (const [query, ids] of [
    ['Story in the Margin', ['racconto-sul-margine']],
    ['Racconto sul margine', ['racconto-sul-margine']],
    ['blueprint', ['blueprint', 'digital-blueprint']],
    ['spec sheet', ['spec-sheet']],
    ['tavola di dettaglio', ['spec-sheet']],
    ['cianografia', ['blueprint']],
    ['blueprint digitale', ['digital-blueprint']],
  ]) {
    await search.fill(query);
    assert.deepEqual(await page.locator('article[data-style-id]').evaluateAll(
      cards => cards.map(card => card.dataset.styleId)), ids);
  }
  await search.fill('');
  for (const [id, label, sha] of [
    ['spec-sheet', /Trama · i fili dello strappo/, '24f2cac39fb0de39850d18f1cc0fb6f209b1cdb608cdba81938e31f4cd525396'],
    ['blueprint', /Battente/, '24ba2b45b93293293647224f2bb74dad53cbfc223d3312073c72375959ee80d3'],
    ['digital-blueprint', /Ottica di precisione/, '181fe9b3e884e93c965b83884ba2288458edb28dfd9d4795e59b64e10214aefa'],
    ['art-deco', /Chiave e portici/, '212a85198dd619b3181d8e2bf8ffb2b02dd30b7f280a3f1a185f4ec81bdb40db'],
    ['art-nouveau', /Figura e pendolo/, '9b4f546b1a476c36655ff9c480626ecc4c5ea88729882b8f83850e14bceb4235'],
    ['pixel-art', /Strada/, '23773a4f8f032aeffa59f973e191201d2d1de8874d90a499b00262c0fbd50641'],
    ['dynamic-gradient', /DG7.*petrolio e lime/, '22d39f4e8b89d57d54dd47c627f54f34b419209c10550c9d6a604f34f563fe0a'],
    ['optical-motion', /Hidden Typography.*onde in bianco e nero/, '6540b82806f0b52c1b0347f0bbd3a6f50d844d2d6ca4f6546215745467121b84']
  ]) {
    const item = data.items.find(style => style.id === id);
    assert.ok(item, id);
    assert.match(item.exampleLabel, label);
    assert.equal(expected.get(id).asset_sha256, sha);
    const card = page.locator('article[data-style-id="' + id + '"]');
    await card.locator('.sample-button').click();
    assert.match(await page.locator('#dialog-caption').innerText(), label);
    await page.locator('#dialog-image').evaluate(img => img.decode());
    await page.keyboard.press('Escape');
  }
  const longIds = catalog.items.filter(item => item.long_text).map(item => item.id);
  assert.deepEqual([...longIds].sort(), [
    'editorial-matrix', 'filament-collage', 'grottesco-editoriale-doppia-lettura',
    'literary-editorial', 'marker-editorial', 'racconto-sul-margine',
  ]);
  for (const id of longIds) {
    const card = page.locator('article[data-style-id="' + id + '"]');
    await card.locator('.sample-button').click();
    await page.locator('#dialog-image').evaluate(img => img.decode());
    await page.keyboard.press('Escape');
  }
  const byLength = page.getByRole('checkbox', {name: 'Adatti ai testi lunghi'});
  const visibleIds = () => page.locator('article[data-style-id]').evaluateAll(
    nodes => nodes.map(node => node.dataset.styleId));
  const legacyLink = new URL(base);
  const comparison = ['racconto-sul-margine', 'literary-editorial', 'spec-sheet'];
  legacyLink.searchParams.set('confronta', comparison.join(','));
  await page.goto(legacyLink.href);
  assert.deepEqual(await visibleIds(), comparison);
  const title = 'Story in the Margin';
  await page.getByRole('button', {name: 'Ingrandisci esempio di ' + title}).click();
  assert.equal(await page.getByRole('dialog').getByRole('heading').innerText(), title);
  await page.keyboard.press('Escape');
  // Capture the name sent to the clipboard without changing the user's clipboard.
  await page.evaluate(() => {
    navigator.clipboard.writeText = async text => { window.copiedName = text; };
  });
  await page.getByRole('button', {name: 'Copia nome ' + title}).click();
  assert.equal(await page.evaluate(() => window.copiedName), title);

  const filtered = new URL(base);
  filtered.searchParams.set('testi-lunghi', '1');
  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({width, height: 900});
    await page.goto(filtered.href);
    assert.ok(await byLength.isChecked());
    assert.deepEqual(await visibleIds(), longIds);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await byLength.focus();
    await page.keyboard.press('Space');
    assert.equal((await visibleIds()).length, 112);
    await page.waitForURL(url => !url.searchParams.has('testi-lunghi'));
    await byLength.check();
    await page.waitForURL(url => url.searchParams.get('testi-lunghi') === '1');
    const target = catalog.items.find(item => item.id === 'editorial-matrix');
    if (width > 850) await page.locator('[data-category="' + target.family + '"]').click();
    else await page.locator('#family-filter').selectOption(target.family);
    const matches = catalog.items.filter(item => item.long_text && item.family === target.family);
    assert.deepEqual(await visibleIds(), matches.map(item => item.id));
    await search.fill(target.name);
    assert.deepEqual(await visibleIds(), [target.id]);
    await search.fill('nessunrisultato0123');
    await page.locator('#reset-empty').click();
    assert.ok(!(await byLength.isChecked()));
    assert.equal((await visibleIds()).length, 112);
    assert.equal(await page.locator('#family-filter').inputValue(), '');
    await byLength.check();
    await page.locator('#reset-filters').click();
    assert.ok(!(await byLength.isChecked()));
    assert.equal((await visibleIds()).length, 112);
  }
  // Check all published JPEG bytes against the approved manifest, in bounded batches.
  for (let i = 0; i < data.items.length; i += 6) {
    await Promise.all(data.items.slice(i, i + 6).map(async item => {
      const asset = expected.get(item.id);
      assert.equal(item.asset, asset.asset_path, item.id);
      assert.equal(item.width, asset.asset_width, item.id);
      assert.equal(item.height, asset.asset_height, item.id);
      const url = new URL(item.asset, page.url());
      const image = await page.request.get(url.href, {timeout: 15000});
      assert.ok(image.ok(), item.id + ': HTTP ' + image.status());
      try {
        const bytes = await image.body();
        assert.equal(createHash('sha256').update(bytes).digest('hex'), asset.asset_sha256, item.id + ': incorrect image bytes');
      } finally { await image.dispose(); }
    }));
  }
  await page.setViewportSize({width: 390, height: 844});
  await page.locator('#family-filter').selectOption('disegno-tecnico');
  const ids = await page.locator('article[data-style-id]').evaluateAll(nodes => nodes.map(node => node.dataset.styleId).sort());
  assert.deepEqual(ids, data.items.filter(item => item.family === 'disegno-tecnico').map(item => item.id).sort());
  assert.deepEqual(errors, []);
});
