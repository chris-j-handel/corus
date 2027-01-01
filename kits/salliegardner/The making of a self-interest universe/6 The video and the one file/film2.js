// Films my own page, Aiming a self-interest universe, as a viewer has it after Begin: the page's own loop runs on a stepped clock, one video frame at a time.
// Its sound is made by the page's own code into an offline context that is stepped with the frames, and each of her clips is noted at the moment the page starts it.
//   node film2.js stills <dir> t1 t2 ...     -> the page at those moments of the film, as pictures, to look at before filming
//   node film2.js run <dir> [frames]          -> the unbroken run: frames into one file for each stage, the sound as raw samples, and a log
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
const VW = +(process.env.VW || 1728), VH = +(process.env.VH || 972), DSF = 1920 / VW;
const FPS = 30, RATE = 48000, SECS = 356, URL = process.env.ORB_URL || 'http://127.0.0.1:8774/index.html';
const FONTS = '/home/claude/film_render/node_modules/@fontsource/spectral/files/';
const DUR = JSON.parse(fs.readFileSync('/home/claude/voice/dur.json', 'utf8'));
// what a viewer of a recording cannot use is left out: Begin, the three chips, the story box's buttons, the bar's buttons and menus, the now box's step buttons
const CSS = `footer .row>button,footer .row>label{display:none!important}footer .row{justify-content:flex-end}
#begin,#styc,#styo,#snd,#sgx,#vox,#tgn{display:none!important}#nbb,#nbf{visibility:hidden}*{cursor:none!important}
#nb{overflow:hidden!important;-webkit-mask-image:linear-gradient(to bottom,#000 calc(100% - 44px),transparent);mask-image:linear-gradient(to bottom,#000 calc(100% - 44px),transparent)}`;

async function open(stepped) {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--force-color-profile=srgb', '--autoplay-policy=no-user-gesture-required']});
  const ctx = await browser.newContext({viewport: {width: VW, height: VH}, deviceScaleFactor: DSF});
  const page = await ctx.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e).slice(0, 300)));
  const face = w => `@font-face{font-family:Spectral;font-style:normal;font-weight:${w};font-display:block;src:url(data:font/woff2;base64,${fs.readFileSync(FONTS + 'spectral-latin-' + w + '-normal.woff2').toString('base64')}) format('woff2')}`;
  await page.route(/fonts\.googleapis\.com/, r => r.fulfill({status: 200, contentType: 'text/css', body: face(500) + '\n' + face(600)}));
  await page.route(/fonts\.gstatic\.com/, r => r.abort());
  await page.addInitScript(([dur, secs, rate]) => {
    // the page's sound: an offline context behind the page's own calls, stepped with the frames
    const OFF = new OfflineAudioContext(2, Math.ceil(secs * rate), rate), A = window.__A = {off: OFF, made: 0, started: false, done: null};
    const face = new Proxy(OFF, {get(t, p) { if (p === 'resume' || p === 'suspend') return () => Promise.resolve(); if (p === 'state') return 'running'; const v = t[p]; return typeof v === 'function' ? v.bind(t) : v; }});
    window.AudioContext = window.webkitAudioContext = function () { A.made++; return face; };
    window.__audioTo = async t => { const p = OFF.suspend(t); if (!A.started) { A.started = true; A.done = OFF.startRendering(); } else OFF.resume(); await p; return OFF.currentTime; };
    window.__audioEnd = async () => { if (!A.started) { A.started = true; A.done = OFF.startRendering(); } else OFF.resume(); A.buf = await A.done; return [A.buf.length, A.buf.numberOfChannels, A.buf.sampleRate]; };
    // her clips: a stand-in that notes each clip's start on the page's clock, and ends it after the clip's own length
    const log = window.__clips = [];
    window.Audio = class { constructor() { this.src = ''; this.ended = false; this.error = null; this.onended = null; this.onerror = null; this._t = null; this.paused = true; this.currentTime = 0; }
      play() { clearTimeout(this._t); this.ended = false; this.paused = false; const me = this; let id = (String(this.src).match(/([^\/]+)\.mp3$/) || [])[1];
        if (!id && window.__web) { const f = [...window.__web.vox.S.blob].find(x => x[1] === this.src); id = f ? f[0] : String(this.src); }
        if (id === 'hush') return Promise.resolve();
        const ms = dur[id]; if (ms == null) { log.push(['nofile', id, performance.now()]); return Promise.reject(new Error('no file')); }
        log.push(['play', id, performance.now(), OFF.currentTime, window.__web ? window.__web.st.t : -1]);
        this._t = setTimeout(() => { me._t = null; me.ended = true; me.paused = true; log.push(['end', id, performance.now()]); me.onended && me.onended({}); }, ms); return Promise.resolve(); }
      pause() { if (this._t) { clearTimeout(this._t); this._t = null; this.paused = true; log.push(['cut', '', performance.now()]); } } };
  }, [DUR, SECS, RATE]);
  if (stepped) await page.clock.install();
  await page.goto(URL, {waitUntil: 'domcontentloaded'});
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.hld.init() && window.__web.snd.row(5).length > 1, null, {timeout: 20000});
  await page.addStyleTag({content: CSS});
  await page.evaluate(() => Promise.all([document.fonts.load('500 16px Spectral'), document.fonts.load('600 16px Spectral')]).then(() => document.fonts.ready));
  await page.evaluate(fps => { const seen = new WeakSet();
    window.__anim = () => { for (const a of document.getAnimations()) {                      // the page's eased moves advance one frame's worth, not by the wall clock
        if (!seen.has(a)) { seen.add(a); a.pause(); a.currentTime = 0; }
        else { const t = (a.currentTime || 0) + 1000 / fps, e = a.effect && a.effect.getComputedTiming().endTime; if (e != null && t >= e) a.finish(); else a.currentTime = t; } } };
    window.__settle = () => { for (const a of document.getAnimations()) try { a.finish(); } catch (e) {} }; }, FPS);
  const cdp = await ctx.newCDPSession(page);
  const shot = async () => Buffer.from((await cdp.send('Page.captureScreenshot', {format: 'jpeg', quality: 92, optimizeForSpeed: true, clip: {x: 0, y: 0, width: VW, height: VH, scale: DSF}})).data, 'base64');   // 1920 by 1080
  const size = () => page.evaluate(() => { const c = document.getElementById('cv'); return [c.width, c.height, devicePixelRatio]; });
  return {browser, page, errs, shot, size};
}

(async () => {
  const [mode, dir, ...a] = process.argv.slice(2); fs.mkdirSync(dir, {recursive: true});
  if (mode === 'stills') {
    const S = await open(false); await S.page.click('#begin', {force: true}).catch(() => S.page.evaluate(() => document.getElementById('begin').onclick()));
    await S.page.evaluate(() => { __web.st.playing = false; }); await S.page.waitForTimeout(400);
    for (const ts of a) { const t = +ts; await S.page.evaluate(t => { const W = __web; W.seek(t); W.draw(); }, t); await S.page.waitForTimeout(900); await S.page.evaluate(() => window.__settle());
      fs.writeFileSync(dir + '/t' + ts + '.jpg', await S.shot()); console.log('still at film', t, 'canvas', JSON.stringify(await S.size())); }
    if (S.errs.length) console.log('PAGE ERRORS', JSON.stringify(S.errs.slice(0, 3))); await S.browser.close(); return;
  }
  // ---- the unbroken run
  const maxFrames = a[0] ? +a[0] : Infinity, S = await open(true), P = S.page, t00 = Date.now();
  await P.exposeFunction('__pcm', b64 => { fs.appendFileSync(dir + '/sound.s16le.part', Buffer.from(b64, 'base64')); }); fs.writeFileSync(dir + '/sound.s16le.part', '');
  const info = await P.evaluate(fps => { const s = __web.sim; return {T: s.T, tauT: s.tauT, stages: s.stages.map(g => [g.id, g.t, g.t1])}; }, FPS);
  await P.clock.pauseAt(new Date(Date.now() + 2000));
  // the canvas settles its size before the first picture, as the page does by itself
  await P.clock.runFor(100); await S.shot(); await P.clock.runFor(100); await P.waitForTimeout(200);
  const size0 = await S.size();
  // Begin: her voice and the film's sound start, and the film moves
  const begin = await P.evaluate(() => { const b = document.getElementById('begin'); const t = performance.now(); b.onclick(); return {t, playing: __web.st.playing, snd: __web.snd.S.on, vox: __web.vox.S.on, ctx: window.__A.made}; });
  const frames = [], files = {}; let cur = null, fd = null, bytes = 0, k = 0, endAt = Infinity, closedAt = null, ms = 0;
  const openStage = id => { if (fd != null) fs.closeSync(fd); cur = id; const f = dir + '/' + id + '.mjpeg'; files[id] = f; fd = fs.openSync(f, 'w'); };
  const stageOf = t => { let id = info.stages[0][0], n = 1; for (let i = 0; i < info.stages.length; i++) if (t >= info.stages[i][1] - 1e-9) { id = info.stages[i][0]; n = i + 1; } return n + '_' + id; };
  for (; k < Math.min(maxFrames, endAt); k++) {
    if (k > 0) { await P.evaluate(t => window.__audioTo(t), k / FPS); const to = Math.round(k * 1000 / FPS); await P.clock.runFor(to - ms); ms = to; }
    const st = await P.evaluate(() => { window.__anim(); const W = __web, V = W.vox.S; return [W.st.t, W.st.playing ? 1 : 0, V.closed ? 1 : 0, V.busy ? 1 : 0, V.q.length + (V.pend ? 1 : 0), window.__clips.length]; });
    const id = st[0] >= info.T - 1e-9 && k > 30 && !st[1] ? '8_after' : stageOf(st[0]); if (id !== cur) openStage(id);
    const b = await S.shot(); fs.writeSync(fd, b); bytes += b.length; frames.push([k, +st[0].toFixed(3), id]);
    if (closedAt == null && st[2] && !st[3] && !st[4] && !st[1]) { closedAt = k; endAt = k + Math.round(3.5 * FPS); }      // her closing is said: three and a half seconds more, and the run ends
    if (k % 600 === 599) console.log('frame', k + 1, 'film t', st[0].toFixed(1), id, ((k + 1) / ((Date.now() - t00) / 1000)).toFixed(1), 'frames a second', 'clips', st[5]);
  }
  if (fd != null) fs.closeSync(fd);
  const size1 = await S.size(), clips = await P.evaluate(() => window.__clips), vlog = await P.evaluate(() => __web.vox.S.log.map(x => [x[0], x[1], x[2], x[3], x[4], x[5], x[6]]));
  // the sound, rendered to the end and brought out as 16-bit samples
  const [len, ch, rate] = await P.evaluate(() => window.__audioEnd()); const used = Math.min(len, Math.ceil(k / FPS * rate));
  const peak = await P.evaluate(async used => { const b = window.__A.buf, L = b.getChannelData(0), R = b.numberOfChannels > 1 ? b.getChannelData(1) : L, N = 96000; let pk = 0;
    for (let o = 0; o < used; o += N) { const n = Math.min(N, used - o), i16 = new Int16Array(n * 2); for (let i = 0; i < n; i++) { const l = L[o + i], r = R[o + i]; if (Math.abs(l) > pk) pk = Math.abs(l); if (Math.abs(r) > pk) pk = Math.abs(r);
        i16[2 * i] = Math.max(-32768, Math.min(32767, Math.round(l * 32767))); i16[2 * i + 1] = Math.max(-32768, Math.min(32767, Math.round(r * 32767))); }
      const u = new Uint8Array(i16.buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); await window.__pcm(btoa(s)); }
    return pk; }, used);
  fs.renameSync(dir + '/sound.s16le.part', dir + '/sound.s16le');
  fs.writeFileSync(dir + '/run.json', JSON.stringify({fps: FPS, rate, frames: k, closedAt, begin, info, size0, size1, files, clips, vlog, peak, frameStage: frames.filter((f, i) => i === 0 || f[2] !== frames[i - 1][2]), lastT: frames[frames.length - 1][1], tAt: frames.filter((f, i) => i % 30 === 0).map(f => f[1])}));
  console.log('frames', k, 'her closing was said by frame', closedAt, '| picture bytes', (bytes / 1e6).toFixed(0), 'MB | sound samples', used, 'peak', peak.toFixed(3), '| clips', clips.filter(c => c[0] === 'play').length, '| canvas', JSON.stringify(size0), JSON.stringify(size1), '| took', ((Date.now() - t00) / 1000).toFixed(0), 's');
  if (S.errs.length) { console.log('PAGE ERRORS', JSON.stringify(S.errs.slice(0, 3))); process.exitCode = 1; }
  await S.browser.close();
})();
