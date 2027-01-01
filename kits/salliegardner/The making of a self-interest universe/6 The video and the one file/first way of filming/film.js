// Films my own page, Webbing a universe is aiming, at Auto pace: the page's loop is held still and its clock is stepped one video frame at a time.
//   node film.js info                      -> the frame number at which each stage starts, and the last frame
//   node film.js stills <dir> k1 k2 ...    -> those frames as JPEG files, taken exactly as the video takes them
//   node film.js capture <k0> <k1> <out.mjpeg>   -> frames k0..k1-1, one JPEG after another in one file, for ffmpeg to encode
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
const FPS = 30, URL = 'http://127.0.0.1:8765/index.html', FONTS = '/home/claude/film_render/node_modules/@fontsource/spectral/files/';
// what a viewer of a recording cannot use is left out: the buttons and menus, the story box's close button, the Sound button, the now box's step buttons
const CSS = `footer .row>button,footer .row>label{display:none!important}footer .row{justify-content:flex-end}
#styc,#styo,#snd,#tgn{display:none!important}#nbb,#nbf{visibility:hidden}*{cursor:none!important}
#nb{overflow:hidden!important;-webkit-mask-image:linear-gradient(to bottom,#000 calc(100% - 44px),transparent);mask-image:linear-gradient(to bottom,#000 calc(100% - 44px),transparent)}`;   // the now box, which scrolls on the page, fades out at its foot

let S_size = null;
async function open(opts = {}) {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--force-color-profile=srgb']});
  const ctx = await browser.newContext({viewport: {width: 1536, height: 864}, deviceScaleFactor: 1.25});
  const page = await ctx.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e)));
  const face = w => `@font-face{font-family:Spectral;font-style:normal;font-weight:${w};font-display:block;src:url(data:font/woff2;base64,${fs.readFileSync(FONTS + 'spectral-latin-' + w + '-normal.woff2').toString('base64')}) format('woff2')}`;
  await page.route(/fonts\.googleapis\.com/, r => r.fulfill({status: 200, contentType: 'text/css', body: face(500) + '\n' + face(600)}));   // the page's own request for its serif face, answered from a local copy
  await page.route(/fonts\.gstatic\.com/, r => r.abort());
  await page.addInitScript(() => { window.__raf = []; window.requestAnimationFrame = cb => { window.__raf.push(cb); return window.__raf.length; };   // the page's own loop never runs
    window.__sizes = []; addEventListener('DOMContentLoaded', () => { const el = document.getElementById('cv').parentElement; new ResizeObserver(e => { const r = e[0].contentRect; window.__sizes.push([Math.round(performance.now()), devicePixelRatio, +r.width.toFixed(1), +r.height.toFixed(1)]); }).observe(el); }); });   // a note of each time the canvas's box is measured, and the pixel ratio then
  await page.goto(URL);
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.snd.row(5).length > 1);   // the film is built and the sheet's rows are in
  await page.addStyleTag({content: CSS});
  await page.evaluate(() => Promise.all([document.fonts.load('500 16px Spectral'), document.fonts.load('600 16px Spectral')]).then(() => document.fonts.ready));
  await page.evaluate(fps => {
    const W = window.__web, seen = new WeakSet();
    window.__step = k => {                                                                  // frame k shows the film at k/fps seconds of the Auto pace clock
      const tau = k / fps; W.st.t = Math.min(W.sim.T, W.sim.fromTau(tau)); W.st.playing = tau < W.sim.tauT; W.draw();
      for (const a of document.getAnimations()) {                                           // the page's eased moves advance one frame's worth, not by the wall clock
        if (!seen.has(a)) { seen.add(a); a.pause(); a.currentTime = 0; }
        else { const t = (a.currentTime || 0) + 1000 / fps, e = a.effect && a.effect.getComputedTiming().endTime; if (e != null && t >= e) a.finish(); else a.currentTime = t; }
      }
      return W.st.t;
    };
    window.__settle = () => { for (const a of document.getAnimations()) try { a.finish(); } catch (e) {} };
  }, FPS);
  const info = await page.evaluate(fps => { const W = window.__web, s = W.sim, N = Math.ceil(s.tauT * fps);
    return {N, tauT: s.tauT, T: s.T, starts: s.stages.map(g => [g.id, Math.ceil(s.tau(g.t) * fps - 1e-9)]), spectral: [document.fonts.check('500 16px Spectral'), document.fonts.check('600 16px Spectral')],
      h1: getComputedStyle(document.querySelector('h1')).fontFamily, view: W.st.view, nb: W.st.nowbox, story: W.st.story, labels: W.st.labels, speed: W.st.speed}; }, FPS);
  const cdp = await ctx.newCDPSession(page);
  const shot = async () => Buffer.from((await cdp.send('Page.captureScreenshot', {format: 'jpeg', quality: 92, optimizeForSpeed: true, clip: {x: 0, y: 0, width: 1536, height: 864, scale: 1.25}})).data, 'base64');   // 1920 by 1080
  // a stretch starts as the unbroken film would reach it: settle one second before, then step through that second exactly as frames are taken (a picture after every step, which the browser
  // needs before it will start the next eased move), so that an eased move that begins at the first frame, or is under way there, is where the unbroken film has it
  const warm = async (k0, n = 30) => { if (k0 <= 0) return; const a = Math.max(0, k0 - n);
    await page.evaluate(k => { window.__step(k); window.__settle(); }, a); await shot();
    for (let j = a + 1; j < k0; j++) { await page.evaluate(k => window.__step(k), j); await shot(); } };
  // Before any picture is taken the page must have settled its size. Its first drawing fills the caption, which changes the room left for the canvas, and the page then resizes (and clears)
  // the canvas at the next frame. That has to happen now, by itself, and not inside the first picture: taking a picture leaves the page seeing a pixel ratio of 1, and a canvas sized then is coarse.
  if (opts.prime !== false) { await page.evaluate(() => window.__step(0)); await page.waitForTimeout(300); await page.evaluate(() => window.__step(0)); await page.waitForTimeout(150); }
  S_size = await page.evaluate(() => { const c = document.getElementById('cv'); return {canvas: [c.width, c.height], ratio: devicePixelRatio, measured: window.__sizes.slice()}; });
  if (opts.prime !== false && (S_size.canvas[0] !== 1520 || S_size.ratio !== 1.25)) throw new Error('the canvas is not at full size before filming: ' + JSON.stringify(S_size));
  return {browser, page, errs, info, shot, warm, size: S_size};
}

module.exports = {open, FPS};
if (require.main === module) (async () => {
  const [mode, ...a] = process.argv.slice(2), S = await open();
  if (mode === 'info') console.log(JSON.stringify(S.info));
  else if (mode === 'stills') {
    const dir = a[0]; fs.mkdirSync(dir, {recursive: true});
    for (const ks of a.slice(1)) { const k = +ks; await S.warm(k); const t = await S.page.evaluate(k => window.__step(k), k); fs.writeFileSync(dir + '/k' + k + '.jpg', await S.shot()); console.log('frame', k, 'film t', t.toFixed(2)); }
  } else if (mode === 'capture') {                                                           // the frames themselves, one JPEG after another in one file, for the encoder to read afterwards
    const k0 = +a[0], k1 = +a[1], out = a[2], tmp = out + '.part', t0 = Date.now(), fd = fs.openSync(tmp, 'w'); let bytes = 0;
    await S.warm(k0);
    for (let k = k0; k < k1; k++) { await S.page.evaluate(k => window.__step(k), k); const b = await S.shot(); fs.writeSync(fd, b); bytes += b.length;
      if ((k - k0) % 600 === 599) console.log(out.split('/').pop(), k - k0 + 1, 'of', k1 - k0, 'frames,', ((k - k0 + 1) / ((Date.now() - t0) / 1000)).toFixed(1), 'a second'); }
    fs.closeSync(fd); fs.renameSync(tmp, out); console.log('wrote', out, k1 - k0, 'frames,', (bytes / 1e6).toFixed(0), 'MB, in', ((Date.now() - t0) / 1000).toFixed(0), 's');
  }
  if (S.errs.length) { console.log('PAGE ERRORS', JSON.stringify(S.errs.slice(0, 3))); process.exitCode = 1; }
  await S.browser.close();
})();
