#!/usr/bin/env node
/*
 * render_html_reel.js: render an HTML motion-graphics page to a silent MP4, frame by frame.
 *
 * The page must define window.renderAt(seconds) (draws that exact frame with no CSS
 * transitions) and window.reelDuration (seconds). The element #stage is captured.
 *
 * Usage:
 *   NODE_PATH=<folder with node_modules/puppeteer-core> node Tools/render_html_reel.js \
 *     page.html out.mp4 [--fps 30] [--scale 3] [--width 360 --height 640] [--from 0 --to 5]
 *
 * One-off setup (keeps node_modules out of the repo):
 *   mkdir -p /tmp/reel-render && cd /tmp/reel-render && npm i puppeteer-core@23.11.1
 * Uses the installed Google Chrome. Output: H.264, yuv420p, CRF 16 (1080x1920 at scale 3).
 */
const path = require("path");
const { spawn } = require("child_process");
const puppeteer = require("puppeteer-core");

const args = process.argv.slice(2);
const opt = (name, def) => { const i = args.indexOf("--" + name); return i >= 0 ? Number(args[i + 1]) : def; };
const [page, out] = args.filter((a, i) => !a.startsWith("--") && !(i > 0 && args[i - 1].startsWith("--")));
if (!page || !out) { console.error("usage: render_html_reel.js page.html out.mp4 [--fps 30] [--scale 3]"); process.exit(1); }
const FPS = opt("fps", 30), SCALE = opt("scale", 3), WIDTH = opt("width", 360), HEIGHT = opt("height", 640);
const CHROME = process.env.CHROME_PATH || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";

(async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: "new",
    args: ["--allow-file-access-from-files", "--force-color-profile=srgb", "--hide-scrollbars"] });
  const tab = await browser.newPage();
  await tab.setViewport({ width: WIDTH, height: HEIGHT, deviceScaleFactor: SCALE });
  // "#render" lets a page that doubles as a preview switch to its bare-stage mode.
  await tab.goto("file://" + path.resolve(page) + "#render", { waitUntil: "networkidle0" });
  await tab.evaluate(() => document.fonts.ready);
  // Pages with video clips expose loadShots(); wait for them before stepping frames.
  await tab.evaluate(() => (window.loadShots ? window.loadShots() : null));
  if (process.env.STILLS) {  // STILLS="1.5,20,38" -> PNGs next to out, no video
    for (const s of process.env.STILLS.split(",").map(Number)) {
      await tab.evaluate((t) => window.renderAt(t), s);
      await (await tab.$("#stage")).screenshot({ path: out.replace(/\.mp4$/, "") + "_" + s + ".png" });
    }
    await browser.close();
    return;
  }
  const duration = await tab.evaluate(() => window.reelDuration);
  const from = opt("from", 0), to = opt("to", duration);
  const first = Math.round(from * FPS), last = Math.round(to * FPS);
  const stage = await tab.$("#stage");

  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-i", "-",
    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
    "-r", String(FPS), out], { stdio: ["pipe", "inherit", "inherit"] });

  const started = Date.now();
  for (let f = first; f < last; f++) {
    await tab.evaluate((t) => window.renderAt(t), f / FPS);
    const png = await stage.screenshot({ type: "png" });
    if (!ff.stdin.write(png)) await new Promise((r) => ff.stdin.once("drain", r));
    if ((f - first) % (FPS * 5) === 0) process.stdout.write(`frame ${f - first}/${last - first}\n`);
  }
  ff.stdin.end();
  await new Promise((r) => ff.on("close", r));
  await browser.close();
  console.log(`done: ${out} (${last - first} frames, ${((Date.now() - started) / 1000).toFixed(0)} s)`);
})().catch((e) => { console.error(e); process.exit(1); });
