const { chromium } = require('playwright');
(async () => {
  const file = 'file://' + process.argv[2], out = process.argv[3];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(file + '#post-aligned'); await p.waitForTimeout(1200);
  const y = await p.evaluate(() => document.querySelector('#post-aligned [data-shift-point]').getBoundingClientRect().top + scrollY);
  for (const [k, off] of [['a', 1100], ['b', 700], ['c', 450], ['d', 200]]) {
    await p.evaluate(v => window.scrollTo(0, v), y - off); await p.waitForTimeout(250);
    const s = await p.evaluate(() => getComputedStyle(document.getElementById('post-aligned')).getPropertyValue('--shift'));
    console.log(k, s);
    await p.screenshot({ path: out + '/shift-' + k + '.png' });
  }
  await p.goto(file + '#post-third-option'); await p.waitForTimeout(800);
  await p.evaluate(() => window.scrollTo(0, 1500)); await p.waitForTimeout(300);
  await p.screenshot({ path: out + '/faith-src.png' });
  console.log('errors', JSON.stringify(errs));
  await b.close();
})();
