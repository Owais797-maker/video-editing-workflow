const { chromium } = require('playwright'); const path = require('path'); const D = process.argv[2];
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 1056 }, deviceScaleFactor: 3.125 });
  await pg.goto('file://' + path.join(D, 'shopper.html')); await pg.waitForTimeout(800);
  await pg.screenshot({ path: path.join(D, 'KT-shopper-10x11-300dpi.png') });
  await pg.pdf({ path: path.join(D, 'KT-shopper-10x11.pdf'), width: '10in', height: '11in', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await pg.evaluate(() => document.body.classList.add('guide')); await pg.screenshot({ path: path.join(D, 'preview-with-handle.png') }); await b.close(); })();
