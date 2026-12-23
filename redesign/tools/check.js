const { chromium } = require('playwright');
(async () => {
  const file = 'file://' + process.argv[2], out = process.argv[3];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto(file + '#open-source'); await p.waitForTimeout(1500);
  const oss = await p.$('#open-source .hud-panel'); await oss.screenshot({ path: out + '/oss.png' });
  await p.goto(file + '#writing'); await p.waitForTimeout(800);
  await p.screenshot({ path: out + '/writing.png' });
  for (const id of ['post-third-option', 'post-aligned']) {
    await p.goto(file + '#' + id); await p.waitForTimeout(1000);
    await p.screenshot({ path: out + '/' + id + '-top.png' });
    await p.evaluate(() => window.scrollTo(0, 900)); await p.waitForTimeout(300);
    await p.screenshot({ path: out + '/' + id + '-mid.png' });
    await p.click('#' + id + ' .notes summary'); await p.waitForTimeout(300);
    await p.evaluate(id => document.querySelector('#' + id + ' .notebook').scrollIntoView(), id); await p.waitForTimeout(300);
    await p.screenshot({ path: out + '/' + id + '-open.png' });
  }
  const m = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
  m.on('pageerror', e => errs.push('m:' + e.message));
  await m.goto(file + '#post-aligned'); await m.waitForTimeout(1000);
  await m.screenshot({ path: out + '/m-top.png' });
  await m.evaluate(() => window.scrollTo(0, 1300)); await m.waitForTimeout(300);
  await m.screenshot({ path: out + '/m-mid.png' });
  const sw = await m.evaluate(() => document.documentElement.scrollWidth);
  console.log('mobile scrollWidth', sw, 'errors', JSON.stringify(errs));
  await b.close();
})();
