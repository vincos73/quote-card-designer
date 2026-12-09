// node gallery/tests/candidates.cjs http://127.0.0.1:8000/
const assert = require('node:assert/strict');
const { test } = require('node:test');
const { chromium } = require('playwright');

test('Candidates, collegamento diretto e combinazione con gli altri filtri', {timeout: 120000}, async t => {
  const url = new URL(process.argv[2]);
  const browser = await chromium.launch({channel: process.env.BROWSER_CHANNEL});
  t.after(() => browser.close());
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  const release = value => page.locator('input[name=release-status][value=' + value + ']');
  const ids = selector => page.locator(selector).evaluateAll(nodes => nodes.map(n => n.id).sort());
  const visible = () => ids('article.style:visible');
  const params = () => new URL(page.url()).searchParams;
  for (const width of [1440, 320]) {
    await page.setViewportSize({width, height: 900});
    url.searchParams.set('candidates', '1');
    assert.ok((await page.goto(url.href)).ok());
    const candidates = await ids('article.style[data-v1-shortlisted=true]');
    assert.ok(await release('shortlisted').isChecked());
    assert.deepEqual(await visible(), candidates);
    await page.locator('#long-text-filter').check();
    assert.equal(params().get('candidates'), '1');
    assert.equal(params().get('testi-lunghi'), '1');
    await page.reload();
    assert.deepEqual(await visible(), await ids('article.style[data-v1-shortlisted=true][data-long-text=true]'));
    await page.locator('#reset-filters').click();
    assert.equal(params().has('candidates'), false);
    assert.deepEqual(await visible(), await ids('article.style'));
    await release('shortlisted').check();
    assert.equal(params().get('candidates'), '1');
    await release('selected').check();
    assert.equal(params().has('candidates'), false);
    assert.deepEqual(await visible(), await ids('article.style[data-release-candidate=true]'));
  }
  assert.deepEqual(errors, []);
});
