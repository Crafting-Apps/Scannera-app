const { chromium } = require('playwright');
const path = require('path');
const dir = __dirname + '/';
const out = path.join(__dirname, '../../docs/assets/blog/');

(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1200, height: 630 } })).newPage();
  const names = process.argv.slice(2);
  for (const n of names) {
    await p.goto('file://' + dir + n + '.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: out + n + '.jpg', type: 'jpeg', quality: 88 });
    console.log('rendered', n);
  }
  await b.close();
})();
