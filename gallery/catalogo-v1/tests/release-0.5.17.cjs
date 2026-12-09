// node gallery/catalogo-v1/tests/release-0.5.17.cjs http://127.0.0.1:8000
const assert = require('node:assert/strict');
const { test } = require('node:test');
const { chromium } = require('playwright');
const manifest = require('../asset-manifest.json');

test('0.5.17: selezione, alias storici e anteprime nei confronti', async t => {
  const browser = await chromium.launch({channel: process.env.BROWSER_CHANNEL});
  t.after(() => browser.close());
  const page = await browser.newPage();
  const url = new URL(process.argv[2]);
  await page.goto(url.href);
  const data = await page.locator('#style-data').evaluate(node => JSON.parse(node.textContent));
  assert.equal(data.version, '0.5.17');
  assert.equal(data.items.length, 120);
  assert.equal(data.families.length, 11);
  assert.deepEqual(data.items.map(item => item.id), manifest.release_candidate_ids);
  const cards = page.locator('article[data-style-id]');
  const visibleIds = () => cards.evaluateAll(nodes => nodes.map(node => node.dataset.styleId));
  for (const [alias, id] of [['Raster Chorus', 'raster-chorus'], ['Second World', 'drawn-into-reality']]) {
    await page.getByRole('searchbox').fill(alias);
    assert.deepEqual(await visibleIds(), [id]);
  }
  const comparisons = [
    ['gouache', 'drawn-into-reality', 'color-field'],
    ['fracture', 'tape-type', 'visual-inventory'],
    ['copy-drag', 'raster-chorus', 'optical-motion'],
  ];
  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({width, height: 900});
    for (const ids of comparisons) {
      url.searchParams.set('confronta', ids.join(','));
      await page.goto(url.href);
      assert.deepEqual(await visibleIds(), ids);
      for (const id of ids) {
        const item = data.items.find(style => style.id === id);
        const image = page.locator(`article[data-style-id="${id}"] img`);
        const size = await image.evaluate(async img => {
          await img.decode();
          return [img.naturalWidth, img.naturalHeight];
        });
        assert.deepEqual(size, [item.width, item.height], id);
      }
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    }
  }
});
