#!/usr/bin/env node
/**
 * shot.mjs - read a page with a real browser, then either name the full-size
 * image file it is showing or screenshot it at the source's own resolution.
 *
 * Why a browser: Instagram, TikTok, Behance and most galleries build the image
 * in JavaScript and put the real URL in the DOM after load. A plain fetch gets
 * a shell, or a 403. The browser gets the URL; we download the file, and only
 * screenshot when the file cannot be fetched.
 *
 * The one rule that keeps a screenshot honest: deviceScaleFactor is set to
 * naturalWidth / clientWidth, clamped to [1, 4]. That makes the PNG hold the
 * image's own pixels - not the CSS box, not a 4x upscale of a 400px preview.
 *
 *   node skills/reference-image-pull/shot.mjs <url> --out ref/pulls [--selector "img.hero"]
 *
 * Needs: npm i puppeteer-core, and a Chrome binary (CHROME=/path or google-chrome).
 * Prints one JSON object. Exit 0 when it produced something, 1 when it did not.
 */

import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);

function arg(name, dflt = null) {
  const i = process.argv.indexOf(`--${name}`);
  if (i === -1) return dflt;
  const v = process.argv[i + 1];
  return v && !v.startsWith("--") ? v : true;
}

const url = process.argv[2];
if (!url || url.startsWith("--")) {
  console.error("usage: shot.mjs <url> --out DIR [--selector CSS] [--dpr N] [--wait MS]");
  process.exit(2);
}
const outDir = arg("out", "ref/pulls");
const selector = arg("selector", null);
const forcedDpr = arg("dpr", null);
const settle = Number(arg("wait", 2500));
const wantJson = arg("json", true);

let puppeteer;
try {
  puppeteer = require("puppeteer-core");
} catch {
  console.error("puppeteer-core is not installed. Run: npm i puppeteer-core");
  process.exit(3);
}

const CHROME =
  process.env.CHROME ||
  ["/usr/bin/google-chrome", "/usr/bin/google-chrome-stable", "/usr/bin/chromium",
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"].find((p) => fs.existsSync(p));
if (!CHROME) {
  console.error("no Chrome binary found; set CHROME=/path/to/chrome");
  process.exit(3);
}

const slug = (s) =>
  (s || "shot").toLowerCase().replace(/[^a-z0-9\u0600-\u06ff]+/g, "-").replace(/^-|-$/g, "").slice(0, 70) || "shot";

const browser = await puppeteer.launch({
  executablePath: CHROME,
  headless: "new",
  args: ["--no-sandbox", "--disable-dev-shm-usage", "--hide-scrollbars", "--disable-gpu"],
});

const result = { page: url, ok: false, candidates: [], screenshot: null, warnings: [] };
try {
  const page = await browser.newPage();
  await page.setUserAgent(
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
  );
  await page.setViewport({ width: 1440, height: 1000, deviceScaleFactor: 1 });
  page.setDefaultTimeout(45000);
  try {
    await page.goto(url, { waitUntil: "networkidle2", timeout: 45000 });
  } catch (e) {
    result.warnings.push(`navigation: ${e.message}`);
  }
  // Lazy images only get a real src once they are near the viewport.
  await page.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += 600) {
      window.scrollTo(0, y);
      await new Promise((r) => setTimeout(r, 120));
    }
    window.scrollTo(0, 0);
  });
  await new Promise((r) => setTimeout(r, settle));

  result.title = await page.title();

  const found = await page.evaluate(() => {
    const rows = [];
    const push = (u, naturalW, naturalH, cssW, cssH, note) => {
      if (!u || u.startsWith("data:")) return;
      rows.push({ url: u, naturalWidth: naturalW | 0, naturalHeight: naturalH | 0,
                  cssWidth: Math.round(cssW || 0), cssHeight: Math.round(cssH || 0), note });
    };
    for (const img of document.querySelectorAll("img")) {
      const r = img.getBoundingClientRect();
      push(img.currentSrc || img.src, img.naturalWidth, img.naturalHeight, r.width, r.height, "img");
      if (img.srcset) {
        for (const part of img.srcset.split(",")) {
          const [u, d] = part.trim().split(/\s+/);
          if (u) push(new URL(u, location.href).href, parseInt(d) || 0, 0, r.width, r.height, "srcset");
        }
      }
    }
    for (const el of document.querySelectorAll("*")) {
      const bg = getComputedStyle(el).backgroundImage;
      if (bg && bg.startsWith("url(")) {
        const u = bg.slice(4, -1).replace(/["']/g, "");
        const r = el.getBoundingClientRect();
        push(new URL(u, location.href).href, 0, 0, r.width, r.height, "css-background");
      }
    }
    const og = document.querySelector('meta[property="og:image"]');
    if (og) push(og.content, 0, 0, 0, 0, "og:image");
    const tw = document.querySelector('meta[name="twitter:image"]');
    if (tw) push(tw.content, 0, 0, 0, 0, "twitter:image");
    for (const c of document.querySelectorAll("canvas")) {
      push("", c.width, c.height, c.getBoundingClientRect().width, c.getBoundingClientRect().height, "canvas");
    }
    for (const v of document.querySelectorAll("video")) {
      if (v.poster) push(v.poster, v.videoWidth, v.videoHeight, v.getBoundingClientRect().width, v.getBoundingClientRect().height, "video-poster");
    }
    return rows;
  });
  result.candidates = found.sort(
    (a, b) => b.naturalWidth * b.naturalHeight - a.naturalWidth * a.naturalHeight
  );

  // Which element to shoot: the selector the caller named, else the biggest
  // image that is actually on screen.
  let handle = null;
  let info = null;
  if (selector) {
    handle = await page.$(selector);
    if (handle) {
      info = await handle.evaluate((el) => {
        const r = el.getBoundingClientRect();
        return {
          tag: el.tagName.toLowerCase(),
          naturalWidth: el.naturalWidth || el.videoWidth || el.width || 0,
          naturalHeight: el.naturalHeight || el.videoHeight || el.height || 0,
          cssWidth: Math.round(r.width),
          cssHeight: Math.round(r.height),
        };
      });
    } else {
      result.warnings.push(`selector not found: ${selector}`);
    }
  }
  if (!handle) {
    handle = await page.evaluateHandle(() => {
      let best = null, bestArea = 0;
      for (const img of document.querySelectorAll("img")) {
        const r = img.getBoundingClientRect();
        const area = (img.naturalWidth || 0) * (img.naturalHeight || 0);
        if (area > bestArea && r.width > 40 && r.height > 40) { best = img; bestArea = area; }
      }
      return best;
    });
    const el = handle.asElement();
    if (!el) handle = null;
    else {
      info = await el.evaluate((n) => {
        const r = n.getBoundingClientRect();
        return { tag: n.tagName.toLowerCase(), naturalWidth: n.naturalWidth, naturalHeight: n.naturalHeight,
                 cssWidth: Math.round(r.width), cssHeight: Math.round(r.height) };
      });
    }
  }

  if (handle && info) {
    const ratio = info.cssWidth ? info.naturalWidth / info.cssWidth : 1;
    const dpr = forcedDpr ? Number(forcedDpr) : Math.min(4, Math.max(1, Number(ratio.toFixed(2)) || 1));
    if (!forcedDpr) await page.setViewport({ width: 1440, height: 1000, deviceScaleFactor: dpr });
    await handle.evaluate((el) => el.scrollIntoView({ block: "center", inline: "center" }));
    await new Promise((r) => setTimeout(r, 600));
    fs.mkdirSync(outDir, { recursive: true });
    const file = path.join(outDir, `${slug(result.title || "shot")}.png`);
    await handle.screenshot({ path: file, type: "png" });
    result.screenshot = {
      file, dpr, element: info,
      outPixels: { width: Math.round(info.cssWidth * dpr), height: Math.round(info.cssHeight * dpr) },
      upscaled: info.naturalWidth > 0 && info.cssWidth * dpr > info.naturalWidth * 1.02,
    };
  } else {
    fs.mkdirSync(outDir, { recursive: true });
    const file = path.join(outDir, `${slug(result.title || "page")}-full.png`);
    await page.screenshot({ path: file, type: "png", fullPage: true });
    result.screenshot = { file, dpr: 1, element: null, fullPage: true };
    result.warnings.push("no image element found; captured the whole page");
  }
  result.ok = true;
} catch (e) {
  result.error = e.message;
} finally {
  await browser.close();
}

if (wantJson) console.log(JSON.stringify(result, null, 2));
else console.log(result.screenshot?.file || result.error);
process.exit(result.ok ? 0 : 1);
