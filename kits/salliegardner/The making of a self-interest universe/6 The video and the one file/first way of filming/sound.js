// The film's sound for the video, made by the page's own voices: the same rule the page follows while it plays with Sound on
// (a chord at a stitch, a held chord when a fly lands, a pair of tones at each crossing she passes on a run), walked frame by frame
// at Auto pace and rendered offline.   node sound.js <out.s16le> <events.json> [seconds of silence kept after the last frame]
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
const FPS = 30, RATE = 48000, URL = 'http://127.0.0.1:8765/index.html';
(async () => {
  const [out, evOut, tailArg] = process.argv.slice(2), tail = +(tailArg || 2);
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox']});
  const page = await (await browser.newContext({viewport: {width: 1536, height: 864}})).newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e)));
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.addInitScript(() => { window.requestAnimationFrame = () => 1; });
  await page.goto(URL);
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.snd.row(5).length > 1);   // the sheet's rows are in: they are the chords
  fs.writeFileSync(out, '');
  await page.exposeFunction('__pcm', b64 => { fs.appendFileSync(out, Buffer.from(b64, 'base64')); });
  const res = await page.evaluate(async ([fps, rate, tail]) => {
    const W = window.__web, sim = W.sim, N = Math.ceil(sim.tauT * fps), dur = N / fps + tail, clamp = (x, a, b) => x < a ? a : x > b ? b : x;
    const c = new OfflineAudioContext(2, Math.ceil(dur * rate), rate), o = c.createGain(), cp = c.createDynamicsCompressor();
    o.gain.value = .85; cp.threshold.value = -18; cp.ratio.value = 6; o.connect(cp); cp.connect(c.destination);                      // the page's own chain
    let held = [], at = -1e9, sk = null, kk = -1, voices = 0; const ev = [];
    const hush = t => { for (const v of held) try { v.a.gain.cancelAndHoldAtTime(t); v.a.gain.linearRampToValueAtTime(0, t + .12); v.o.stop(t + .15); } catch (e) {} held = []; };
    const chord = (kind, n, d, hold, cols, T) => { const t0 = T + .015; let nv = 0;
      for (const [m, g, p, col] of W.snd.row(n)) { if (cols && cols.indexOf(col) < 0) continue; const v = W.snd.voice(c, o, m, g, p, t0, d, hold); nv++; if (hold) held.push(v); }
      voices += nv; ev.push([+T.toFixed(4), kind, n, +d.toFixed(3), nv]); };
    let a = sim.fromTau(0);
    for (let k = 1; k <= N; k++) {                                                                                                         // frame k is on screen at k/fps seconds
      const T = k / fps, b = Math.min(sim.T, sim.fromTau(T)), r = sim.autoRate(a), now = T * 1000;
      if (b > a && b - a <= 4) {
        const k0 = sim.count(sim.stitches, a), k1 = sim.count(sim.stitches, b);
        if (k1 > k0 && now - at >= 90) { const ts = sim.stitches[k1 - 1], w = sim.nowAt(ts + 1e-6), nx = sim.stitches[k1], gap = (nx != null ? nx - ts : 2) / r;
          if (!w.turn) { at = now; hush(T); chord(gap >= .5 ? 'row' : gap >= .2 ? 'five' : 'pair', w.n, clamp(gap * 1.8, .16, 1.8), false, gap >= .5 ? null : gap >= .2 ? [0, 5, 6, 8, 9] : [0, 8], T); } }
        for (const P of sim.prey) if (P.no != null && a < P.tHit && P.tHit <= b) { hush(T); chord('fly', P.no, 2.4, true, null, T); }
        const S = sim.strikeAt(b);
        if (S && S.ri != null) { const q = sim.pos(b), dH = Math.hypot(q[0] - sim.H[0], q[1] - sim.H[1]), list = sim.crossBy[S.ri]; let n2 = 0; for (const x of list) if (x.d <= dH - 2) n2++;
          if (sk === S && n2 !== kk && now - at >= 70) { const x = list[Math.max(n2, kk) - 1]; if (x) { at = now; chord('run', x.no, .55, false, [0, 8], T); } }
          sk = S; kk = n2; } else sk = null;
      }
      a = b;
    }
    const t0 = performance.now(), buf = await c.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1), took = performance.now() - t0;
    let peak = 0, sq = 0; for (let i = 0; i < L.length; i++) { const x = Math.abs(L[i]), y = Math.abs(R[i]); if (x > peak) peak = x; if (y > peak) peak = y; sq += L[i] * L[i] + R[i] * R[i]; }
    const CH = rate * 4;                                                                                                                  // four seconds at a time, as 16-bit samples
    for (let s = 0; s < L.length; s += CH) { const n = Math.min(CH, L.length - s), pcm = new Int16Array(n * 2);
      for (let i = 0; i < n; i++) { pcm[2 * i] = Math.round(clamp(L[s + i], -1, 1) * 32767); pcm[2 * i + 1] = Math.round(clamp(R[s + i], -1, 1) * 32767); }
      const u8 = new Uint8Array(pcm.buffer); let str = ''; for (let i = 0; i < u8.length; i += 32768) str += String.fromCharCode.apply(null, u8.subarray(i, i + 32768));
      await window.__pcm(btoa(str)); }
    return {frames: N, seconds: dur, samples: L.length, renderMs: Math.round(took), chords: ev.length, voices, peak: +peak.toFixed(4), rms: +Math.sqrt(sq / (2 * L.length)).toFixed(4), ev};
  }, [FPS, RATE, tail]);
  fs.writeFileSync(evOut, JSON.stringify(res.ev)); const kinds = {}; for (const e of res.ev) kinds[e[1]] = (kinds[e[1]] || 0) + 1;
  delete res.ev; console.log(JSON.stringify(res), 'kinds', JSON.stringify(kinds), 'bytes', fs.statSync(out).size);
  if (errs.length) { console.log('PAGE ERRORS', JSON.stringify(errs.slice(0, 3))); process.exitCode = 1; }
  await browser.close();
})();
