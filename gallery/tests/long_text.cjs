// node gallery/tests/long_text.cjs http://127.0.0.1:8000/
const assert = require('node:assert/strict');
const { test } = require('node:test');
const { chromium } = require('playwright');
const catalog = require('../catalogo-v1/src/style-data.json');

test('Libreria di sviluppo, filtro testi lunghi e combinazioni', {timeout: 120000}, async t => {
  const url = new URL(process.argv[2]);
  url.searchParams.set('testi-lunghi', '1');
  const browser = await chromium.launch({channel: process.env.BROWSER_CHANNEL});
  t.after(() => browser.close());
  const page = await browser.newPage();
  page.setDefaultTimeout(9000);
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));

  const length = page.getByRole('checkbox', {name: 'Adatti ai testi lunghi'});
  const search = page.locator('#search');
  const release = status => page.locator('input[name=release-status][value=' + status + ']');
  const visible = page.locator('article.style:visible');
  const visibleIds = () => visible.evaluateAll(nodes => nodes.map(node => node.id).sort());
  const published = catalog.items.map(item => item.id).sort();
  const longPublished = catalog.items.filter(item => item.long_text).map(item => item.id).sort();
  assert.ok(longPublished.length > 0);

  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({width, height: 900});
    const response = await page.goto(url.href);
    assert.ok(response.ok());
    const library = await page.locator('article.style').evaluateAll(nodes => nodes.map(node => node.id).sort());
    const unreleased = library.filter(id => !published.includes(id));
    assert.ok(await length.isChecked());
    const allLong = await visibleIds();
    assert.deepEqual(allLong, longPublished);
    await release('selected').check();
    assert.deepEqual(await visibleIds(), longPublished);

    for (const id of longPublished) {
      const card = page.locator('#' + id);
      await card.locator('img').evaluateAll(images => Promise.all(images.map(image => {
        image.loading = 'eager';
        return image.decode();
      })));
      await card.locator('.preview:visible').first().click();
      await page.locator('dialog[open] img').evaluate(image => image.decode());
      await page.keyboard.press('Escape');
    }

    const target = page.locator('#racconto-sul-margine');
    const family = await target.getAttribute('data-family');
    await page.locator('.family-option[data-family-filter="' + family + '"]').click();
    for (const query of ['Story in the Margin', 'Racconto sul margine']) {
      await search.fill(query);
      assert.deepEqual(await visibleIds(), ['racconto-sul-margine']);
      assert.equal(await target.locator('h2').innerText(), 'Story in the Margin');
    }
    // Inspect the copied YAML without replacing the user's clipboard.
    await page.evaluate(() => {
      navigator.clipboard.writeText = async text => { window.copiedProfile = text; };
    });
    await target.locator('summary').click();
    await target.locator('[data-copy]').click();
    const copied = await page.evaluate(() => window.copiedProfile);
    assert.match(copied, /^  Name: Story in the Margin$/m);
    assert.equal(copied, await target.locator('pre.yaml').textContent());
    await target.locator('summary').click();
    await release('unreleased').check();
    assert.equal(await visible.count(), 0);
    await page.locator('#reset-search').click();
    assert.deepEqual(await visibleIds(), library);
    assert.equal(await search.inputValue(), '');
    assert.ok(await release('all').isChecked());
    assert.ok(!(await length.isChecked()));
    await page.waitForURL(url => !url.searchParams.has('testi-lunghi'));

    await release('selected').check();
    assert.deepEqual(await visibleIds(), published);
    await release('unreleased').check();
    assert.deepEqual(await visibleIds(), unreleased);
    await release('all').check();
    await length.focus();
    await page.keyboard.press('Space');
    await page.waitForURL(url => url.searchParams.get('testi-lunghi') === '1');
    assert.deepEqual(await visibleIds(), allLong);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.locator('#reset-filters').click();
    assert.deepEqual(await visibleIds(), library);
    assert.ok(await page.locator('#reset-filters').isDisabled());
  }
  assert.deepEqual(errors, []);
});
