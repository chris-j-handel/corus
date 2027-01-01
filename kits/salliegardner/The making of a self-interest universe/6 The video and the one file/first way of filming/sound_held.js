// The film's sound for the video, in either setting, rendered offline in stretches so that each offline render holds few voices.
// It walks the film frame by frame at Auto pace exactly as the page does while it plays, and uses the page's own functions throughout:
// for the held setting its state of what rings at each moment, its held voices, their steps of strength and their endings; and for
// struck chords (all of the struck setting; in the held setting those before the count and after the hub is rebuilt) its struck voices.
// First the walk writes down every voice with its times. Then each stretch is rendered with a run-in long enough that every voice
// still sounding at the start of the stretch began inside the run-in, so voices keep their phase and the compressor has settled.
//   node sound_held.js <held|struck> <out.s16le> <log.json> [seconds kept after the last frame]
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
const FPS = 30, RATE = 48000, URL = 'http://127.0.0.1:8765/index.html', STRETCH = 30, RUNIN = 45;
// Every time the walk writes down falls exactly on a sample (frames are 1600 samples apart). A stretch subtracts its own origin, and the
// rounding of that subtraction could put a voice's start one sample early in one stretch and not in the next. A millionth of a second
// (a twentieth of a sample) added to every time keeps each start inside the same sample in every stretch.
const EPS = 1e-6;
(async () => {
  const [mode, out, logOut, tailArg] = process.argv.slice(2), tail = +(tailArg || 2);
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox']});
  const page = await (await browser.newContext({viewport: {width: 1536, height: 864}})).newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e)));
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.addInitScript(() => { window.requestAnimationFrame = () => 1; });
  await page.goto(URL);
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.snd.row(5).length > 1 && window.__web.hld);
  fs.writeFileSync(out, '');
  await page.exposeFunction('__pcm', b64 => { fs.appendFileSync(out, Buffer.from(b64, 'base64')); });
  await page.exposeFunction('__say', s => { console.log(s); });
  // ---- the walk: every voice the page would start, with its times (video seconds)
  const walk = await page.evaluate(([fps, tail, mode]) => {
    const W = window.__web, sim = W.sim, H = W.hld, N = Math.ceil(sim.tauT * fps), dur = N / fps + tail, clamp = (x, a, b) => x < a ? a : x > b ? b : x, heldMode = mode === 'held';
    if (!H.init()) throw new Error('the sheet of now boxes is not loaded');
    const fin = H.S.fin, V = new Map(), voices = [], ev = [], load = [], kinds = {}; let at = -1e9, most = 0, steps = 0, ringing = [], sk = null, kk = -1;
    const chord = (kind, n, d, hold, cols, T) => { const t0 = T + .015; let nv = 0;                                                         // a struck chord: the page's row, voice by voice
      for (const [m, g, p, col] of W.snd.row(n)) { if (cols && cols.indexOf(col) < 0) continue; const v = {s: 1, t0, m, g, p, d, hold, cut: null}; voices.push(v); if (hold) ringing.push(v); nv++; }
      ev.push([+T.toFixed(4), kind, n, +d.toFixed(3), nv]); };
    const hush = T => { for (const v of ringing) v.cut = T; ringing = []; };
    let a = sim.fromTau(0);
    for (let k = 1; k <= N; k++) {                                                                                                         // frame k is on screen at k/fps seconds
      const T = k / fps, b = Math.min(sim.T, sim.fromTau(T)), r = sim.autoRate(a), now = T * 1000;
      if (b > a && b - a <= 4) {
        const id = sim.stageAt(b).id, own = heldMode && (id === 'sticky' || id === 'work' || (id === 'finish' && b < fin)), k0 = sim.count(sim.stitches, a), k1 = sim.count(sim.stitches, b);
        if (heldMode) { const want = H.state(b), t = T + .01;                                                                               // the page's hldSync, at the video's own time
          for (const [key, v] of V) { const w = want.get(key); if (!w || w[0] !== v.m) { v.end = t; V.delete(key); } }
          for (const [key, w] of want) { const v = V.get(key); if (!v) { const nv = {s: 0, t0: t, m: w[0], g: w[1], p: w[2], g0: w[1], to: [], end: null}; V.set(key, nv); voices.push(nv); const kd = key.replace(/\d+$/, ''); kinds[kd] = (kinds[kd] || 0) + 1; ev.push([+T.toFixed(4), 'held ' + kd, w[0], +w[1].toFixed(3), 1]); }
            else if (v.g !== w[1]) { v.to.push([t, w[1]]); v.g = w[1]; steps++; } }
          if (V.size > most) most = V.size; }
        if (!own && k1 > k0 && now - at >= 90) { const ts = sim.stitches[k1 - 1], w = sim.nowAt(ts + 1e-6), nx = sim.stitches[k1], gap = (nx != null ? nx - ts : 2) / r;
          if (!w.turn) { at = now; hush(T); chord(gap >= .5 ? 'row' : gap >= .2 ? 'five' : 'pair', w.n, clamp(gap * 1.8, .16, 1.8), false, gap >= .5 ? null : gap >= .2 ? [0, 5, 6, 8, 9] : [0, 8], T); } }
        if (!heldMode) {                                                                                                                   // the struck setting's fly and run, as in the page's sndTick
          for (const P of sim.prey) if (P.no != null && a < P.tHit && P.tHit <= b) { hush(T); chord('fly', P.no, 2.4, true, null, T); }
          const S = sim.strikeAt(b);
          if (S && S.ri != null) { const q = sim.pos(b), dH = Math.hypot(q[0] - sim.H[0], q[1] - sim.H[1]), list = sim.crossBy[S.ri]; let n2 = 0; for (const x of list) if (x.d <= dH - 2) n2++;
            if (sk === S && n2 !== kk && now - at >= 70) { const x = list[Math.max(n2, kk) - 1]; if (x) { at = now; chord('run', x.no, .55, false, [0, 8], T); } }
            sk = S; kk = n2; } else sk = null; }
      }
      if (k % 30 === 0) { let s = 0; for (const v of V.values()) s += v.g; load.push([k / 30, V.size, +s.toFixed(2)]); }
      a = b;
    }
    for (const v of V.values()) v.end = dur;
    let life = 0; for (const v of voices) { v.t1 = v.s ? (v.cut != null ? v.cut + .15 : v.t0 + v.d + .06) : (v.end != null ? v.end + .11 : dur); if (v.t1 - v.t0 > life) life = v.t1 - v.t0; }
    window.__voices = voices;
    return {frames: N, dur, voices: voices.length, held: voices.filter(v => !v.s).length, struck: voices.filter(v => v.s).length, kinds, steps, most, longest: +life.toFixed(2), ev, load};
  }, [FPS, tail, mode]);
  console.log('walk:', JSON.stringify({frames: walk.frames, seconds: walk.dur, voices: walk.voices, held: walk.held, struck: walk.struck, kinds: walk.kinds, stepsOfStrength: walk.steps, mostAtOnce: walk.most, longestVoice: walk.longest}));
  if (walk.longest > RUNIN - 10) throw new Error('a voice lasts ' + walk.longest + ' s: the run-in is too short');
  // ---- the render, stretch by stretch
  const res = await page.evaluate(async ([rate, dur, STRETCH, RUNIN, EPS]) => {
    const W = window.__web, H = W.hld, A = H.S.A, voices = window.__voices, clamp = (x, a, b) => x < a ? a : x > b ? b : x; let peak = 0, sq = 0, n = 0, took = 0;
    for (let s0 = 0; s0 < dur; s0 += STRETCH) { const s1 = Math.min(dur, s0 + STRETCH), O = Math.max(0, s0 - RUNIN) - EPS, len = Math.ceil((s1 - O - EPS) * rate), t0 = performance.now();
      const c = new OfflineAudioContext(2, len, rate), o = c.createGain(), cp = c.createDynamicsCompressor(); o.gain.value = .85; cp.threshold.value = -18; cp.ratio.value = 6; o.connect(cp); cp.connect(c.destination);   // the page's own chain
      let used = 0;
      for (const v of voices) { if (v.t0 < O + EPS || v.t0 >= s1) continue; used++;
        if (v.s) { const x = W.snd.voice(c, o, v.m, v.g, v.p, v.t0 - O, v.d, v.hold); if (v.cut != null) try { x.a.gain.cancelAndHoldAtTime(v.cut - O); x.a.gain.linearRampToValueAtTime(0, v.cut - O + .12); x.o.stop(v.cut - O + .15); } catch (e) {} }
        else { const x = H.voice(c, o, v.m, v.g0, v.p, v.t0 - O, A); for (const [t, g] of v.to) if (t < s1) H.to(x, g, t - O, A); if (v.end != null && v.end < s1 + 1) H.end(x, v.end - O); } }
      const buf = await c.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1), i0 = Math.round((s0 - O - EPS) * rate), cnt = L.length - i0, pcm = new Int16Array(cnt * 2);
      for (let i = 0; i < cnt; i++) { const x = L[i0 + i], y = R[i0 + i], ax = Math.abs(x), ay = Math.abs(y); if (ax > peak) peak = ax; if (ay > peak) peak = ay; sq += x * x + y * y; pcm[2 * i] = Math.round(clamp(x, -1, 1) * 32767); pcm[2 * i + 1] = Math.round(clamp(y, -1, 1) * 32767); }
      n += cnt; const u8 = new Uint8Array(pcm.buffer); let str = '';
      for (let i = 0; i < u8.length; i += 32768) str += String.fromCharCode.apply(null, u8.subarray(i, i + 32768));
      await window.__pcm(btoa(str)); const ms = performance.now() - t0; took += ms; await window.__say('stretch ' + s0 + ' to ' + s1.toFixed(2) + ' s: ' + used + ' voices, ' + (ms / 1000).toFixed(1) + ' s'); }
    return {samples: n, seconds: +(n / rate).toFixed(3), renderS: Math.round(took / 1000), peak: +peak.toFixed(4), rms: +Math.sqrt(sq / (2 * n)).toFixed(4)};
  }, [RATE, walk.dur, STRETCH, RUNIN, EPS]);
  fs.writeFileSync(logOut, JSON.stringify({ev: walk.ev, load: walk.load}));
  console.log('render:', JSON.stringify(res), 'bytes', fs.statSync(out).size);
  if (errs.length) { console.log('PAGE ERRORS', JSON.stringify(errs.slice(0, 3))); process.exitCode = 1; }
  await browser.close();
})();
