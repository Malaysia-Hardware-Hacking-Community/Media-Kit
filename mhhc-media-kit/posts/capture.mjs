// Offline check: node posts/capture.mjs
// Opt-in refresh, from mhhc-media-kit, with a math font such as DejaVu Math TeX Gyre installed:
// npm install --prefix .audit --ignore-scripts --no-fund --no-audit playwright@1.66.1
// .audit/node_modules/.bin/playwright install chromium
// NODE_PATH="$PWD/.audit/node_modules" node posts/capture.mjs --write
// Set CHROMIUM to use an existing Chromium executable.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { mkdir, readFile, readdir, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';

const origin = 'https://myhardwarehacking.org';
const folder = new URL('stills/', import.meta.url);
const manifest = new URL('sources.json', folder);
const pwm = '/resources/library/signals/#pwm';
const views = [
  ['home', 'MHHC home', '/', 1280],
  ['library', 'Open library', '/resources/library/', 1440],
  ['signals', 'Pulse-width modulation', pwm, 1360],
  ['events', 'Events', '/events/', 1280],
  ['roadmaps', 'Learning paths', '/resources/roadmaps/', 1240],
  ['languages', 'Bahasa Melayu and the language menu', '/ms/', 1280],
  ['home-mobile', 'MHHC home on mobile', '/', 390],
  ['signals-mobile', 'Pulse-width modulation on mobile', pwm, 390],
].map(([name, label, path, cssWidth]) => {
  const mobile = cssWidth === 390;
  const width = mobile ? 1170 : 1920;
  return {
    file: name + '.png', label, url: origin + path,
    width, height: mobile ? 2532 : 1200,
    viewport: { width: cssWidth, height: mobile ? 844 : cssWidth * 5 / 8 },
    deviceScaleFactor: width / cssWidth, mobile,
  };
});

// The translated homepages wrap at different heights. Keep the same 1113 × 894 booth card.
for (const [lang, height, bench, booth] of [
  ['', 916, 'Rotary encoder build in the MHHC Sandbox', 'MHHC at CyberDSA 2026 · Booth 6041'],
  ['ms', 878, 'Pengekod putar dalam kotak pasir MHHC', 'MHHC di CyberDSA 2026 · Reruai 6041'],
  ['zh', 876, 'MHHC 实验台上的旋转编码器', 'MHHC 在 CyberDSA 2026 · 展台 6041'],
  ['ta', 912, 'MHHC ஆய்வகக் களத்தில் சுழல் குறியாக்கி', 'CyberDSA 2026 இல் MHHC · அரங்கு 6041'],
]) {
  const suffix = lang ? '-' + lang : '';
  const home = lang ? '/' + lang + '/' : '/';
  views.push(
    {
      file: 'workbench' + suffix + '.png', label: bench,
      url: origin + home + 'sandbox/#build-rotary-encoder-input', width: 1266, height: 942,
      viewport: { width: 460, height: 750 }, deviceScaleFactor: 3, mobile: true,
      selector: 'canvas.mujoco-canvas',
    },
    {
      file: 'booth' + suffix + '.png', label: booth,
      url: origin + home, width: 1113, height: 894,
      viewport: { width: 680, height }, deviceScaleFactor: 3, mobile: false,
      selector: 'a.people.selfie[href="' + home + 'events/cyberdsa-2026/"]',
    },
  );
}

function digest(png, view) {
  assert.equal(png.subarray(0, 8).toString('hex'), '89504e470d0a1a0a', view.file);
  assert.equal(png.readUInt32BE(16), view.width, view.file + ' width');
  assert.equal(png.readUInt32BE(20), view.height, view.file + ' height');
  return createHash('sha256').update(png).digest('hex');
}

async function capture(browser, view) {
  const { viewport, deviceScaleFactor, mobile, url } = view;
  const page = await browser.newPage({
    viewport, deviceScaleFactor, isMobile: mobile, hasTouch: mobile,
    locale: 'en-MY', timezoneId: 'Asia/Kuala_Lumpur', reducedMotion: 'reduce',
    colorScheme: 'dark', serviceWorkers: 'block',
  });
  try {
    await page.route('**/*', route => {
      const request = route.request();
      return request.method() === 'GET' && new URL(request.url()).origin === origin
        ? route.continue() : route.abort();
    });
    const response = await page.goto(url);
    assert.equal(response.status(), 200, url);
    assert.equal(page.url(), url);
    const title = await page.title();
    assert.match(title, /MHHC|Malaysia Hardware Hacking Community/);
    await page.evaluate(() => document.fonts.ready);
    const target = view.selector ? page.locator(view.selector) : page;
    if (view.file.startsWith('workbench')) {
      await page.getByText(/20.*A\/B/).first().waitFor();
      await page.getByRole('button', { name: /^(3D view|Paparan 3D|三维视图|3D காட்சி)$/ }).click();
      await target.waitFor();
      await page.getByRole('button', { name: /^(Fit all|Lihat semua|查看全部|அனைத்தும்)$/ }).click();
    } else if (url === origin + pwm) {
      // Missing MathML glyphs appeared as identical boxes in minimal Linux images.
      const math = await page.evaluate(() => {
        const ctx = new OffscreenCanvas(1, 1).getContext('2d');
        ctx.font = '20px math';
        return new Set(Array.from('𝐷𝑡𝑉𝑇𝑆', glyph => ctx.measureText(glyph).width)).size > 1;
      });
      assert(math, 'Install a math font such as DejaVu Math TeX Gyre before capturing equations');
      const panel = page.locator('#eq-pwm-average + [data-equation-view]');
      await panel.locator('[data-expand-plot]').click();
      await panel.locator('canvas:visible').waitFor();
      if (mobile) await page.locator('#eq-pwm-average').evaluate(element => {
        window.scrollBy(0, element.getBoundingClientRect().top - 80);
      });
    } else if (view.file === 'languages.png') {
      await page.locator('details.languages summary').click();
      await page.locator('details.languages[open] nav').waitFor();
    }
    await page.mouse.move(0, 0);
    const fonts = await page.evaluate(async () => {
      await document.fonts.ready;
      const visible = Array.from(document.images).filter(image => {
        const box = image.getBoundingClientRect();
        return box.width && box.height && box.bottom > 0 && box.top < innerHeight;
      });
      await Promise.all(visible.map(image => image.decode()));
      return Array.from(document.fonts).filter(f => f.status === 'loaded').map(f => f.family);
    });
    for (const family of ['Michroma', 'Archivo', 'Martian Mono']) {
      assert(fonts.includes(family), view.file + ' missing ' + family);
    }
    if (view.selector) await target.scrollIntoViewIfNeeded();
    const png = await target.screenshot({ animations: 'disabled' });
    const sha256 = digest(png, view);
    console.log(view.file, sha256);
    return { png, record: { ...view, title, sha256 } };
  } finally {
    await page.close();
  }
}

async function refresh() {
  const require = createRequire(import.meta.url);
  const { chromium } = require('playwright');
  const browser = await chromium.launch({
    executablePath: process.env.CHROMIUM,
    args: [
      '--run-all-compositor-stages-before-draw', '--disable-partial-raster',
      '--disable-threaded-scrolling', '--disable-threaded-animation', '--num-raster-threads=1',
    ],
  });
  try {
    const captures = [];
    for (const view of views) captures.push(await capture(browser, view));
    const sources = {
      origin, capturedOn: new Date().toISOString().slice(0, 10), revision: null,
      provenance: 'Public production pages rendered directly in Chromium with reduced motion. The two signals views show the expanded pulse-width modulation plot. The phone view scrolls to its equation. The Malay homepage shows the open language menu. Story details show the 3D encoder bench and the CyberDSA 2026 booth card.',
      limits: 'The live site can change. Its deployed Git revision is unknown. Counts and event listings reflect the capture date. Browser builds and installed math fonts can affect recaptures. Keep the original page photos in context.',
      browser: 'Chromium ' + browser.version(), playwright: require('playwright/package.json').version,
      stills: captures.map(item => item.record),
    };
    await mkdir(folder, { recursive: true });
    for (const { png, record } of captures) await writeFile(new URL(record.file, folder), png);
    await writeFile(manifest, JSON.stringify(sources, null, 2) + '\n');
  } finally {
    await browser.close();
  }
}

const args = process.argv.slice(2);
if (args.length === 1 && args[0] === '--write') await refresh();
else if (args.length) throw Error('Usage: node posts/capture.mjs [--write]');

const sources = JSON.parse(await readFile(manifest, 'utf8'));
assert.equal(sources.origin, origin);
assert.equal(sources.stills.length, views.length);
assert.deepEqual((await readdir(folder)).sort(), ['sources.json', ...views.map(v => v.file)].sort());
for (const [index, view] of views.entries()) {
  const { title, sha256, ...recipe } = sources.stills[index];
  assert.deepEqual(recipe, view);
  assert.match(title, /MHHC|Malaysia Hardware Hacking Community/);
  assert.equal(digest(await readFile(new URL(view.file, folder)), view), sha256, view.file);
}
console.log('Verified', views.length, 'MHHC website stills.');
