// Renders Edit/index.html frame by frame with headless Chrome.
// Usage: NODE_PATH=<dir with playwright-core>/node_modules node render.cjs --frames <footage frames dir> --out <output dir> [--times 1.6,7.5]
// Without --times it renders every frame (30 fps) of the whole timeline as f_00001.jpg ...
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright-core');

const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const framesDir = path.resolve(arg('frames'));
const outDir = path.resolve(arg('out'));
const times = arg('times');
const from = +arg('from', 0), to = +arg('to', 1e9);

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true, args: ['--allow-file-access-from-files', '--force-color-profile=srgb'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => { console.error('PAGE ERROR', e.message); process.exitCode = 1; });
  const url = 'file://' + encodeURI(path.join(__dirname, 'index.html')) + '?frames=' + encodeURIComponent('file://' + encodeURI(framesDir));
  await page.goto(url);
  await page.waitForFunction('window.READY === true');
  const { DUR, FPS } = await page.evaluate(() => ({ DUR: window.DUR, FPS: window.FPS }));
  if (times) {
    for (const t of times.split(',').map(Number)) {
      await page.evaluate(t => window.renderAt(t), t);
      await page.screenshot({ path: path.join(outDir, `t_${t.toFixed(2).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 88 });
    }
  } else {
    const total = Math.round(DUR * FPS);
    const t0 = Date.now();
    for (let i = Math.max(0, from); i < Math.min(total, to); i++) {
      await page.evaluate(t => window.renderAt(t), i / FPS + 0.0001);
      await page.screenshot({ path: path.join(outDir, `f_${String(i + 1).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 95 });
      if (i % 100 === 0) console.log(`frame ${i}/${total} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
  }
  await browser.close();
})();
