// Screenshot a 1080x1920 HTML page to PNG. Usage: NODE_PATH=.../node_modules node shot.cjs page.html out.png
const path = require('path'); const { chromium } = require('playwright-core');
(async () => {
  const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--force-color-profile=srgb'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + encodeURI(path.resolve(process.argv[2]))); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300); await p.screenshot({ path: process.argv[3], type: 'png' }); await b.close();
})();
