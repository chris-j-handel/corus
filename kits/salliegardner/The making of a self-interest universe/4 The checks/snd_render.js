// Renders the same stretch of the film's sound with the old and the new page, off-line, through each page's own chain, and saves both as WAV.
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const fs = require('fs');
const render = async (p, isNew, mode) => p.evaluate(async ([isNew, mode]) => {
  const W = __web, sr = 44100, secs = mode === 'held' ? 14 : 13, c = new OfflineAudioContext(2, sr * secs, sr), out = c.createGain(), cp = c.createDynamicsCompressor();
  if (isNew) { out.gain.value = .7; cp.threshold.value = -16; cp.knee.value = 20; cp.ratio.value = 3; cp.attack.value = .02; cp.release.value = .4; out.connect(cp);
    const cv = c.createConvolver(), sd = c.createGain(), pd = c.createDelay(.1); cv.buffer = W.snd.hall(c); sd.gain.value = +(window.__send || .34); pd.delayTime.value = .02; out.connect(sd); sd.connect(pd); pd.connect(cv); cv.connect(cp) }
  else { out.gain.value = .85; cp.threshold.value = -18; cp.ratio.value = 6; out.connect(cp) }
  cp.connect(c.destination);
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x)); let t = .3; const marks = [];
  if (mode === 'held') { W.hld.init(); let prev = new Map(); const voices = new Map();     // the ringing setting: the strings of nows 100 to 116, a new now each 0.7 s
    for (let n = 100; n <= 116; n++) { const want = W.hld.count(n, new Map());
      for (const [k, v] of voices) { const w = want.get(k); if (!w || w[0] !== v.m) { W.hld.end(v, t); voices.delete(k) } }
      for (const [k, w] of want) { const v = voices.get(k); if (!v) voices.set(k, W.hld.voice(c, out, w[0], w[1], w[2], t, W.hld.S.A)); else if (v.g !== w[1]) W.hld.to(v, w[1], t, W.hld.S.A) }
      marks.push([n, +t.toFixed(3)]); t += .7 }
    for (const v of voices.values()) W.hld.end(v, t) }
  else { const seq = mode === 'low' ? [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17] : [209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223], gap = .62;       // the stitches setting: one row at each stitch
    for (const n of seq) { for (const [m, g, pan] of W.snd.row(n)) W.snd.voice(c, out, m, g, pan, t, clamp(gap * 1.8, .16, 1.8), false); marks.push([n, +t.toFixed(3)]); t += gap }
    t += .6; for (const [m, g, pan] of W.snd.row(seq[seq.length - 1] + 1)) W.snd.voice(c, out, m, g, pan, t, 2.6, true); marks.push([seq[seq.length - 1] + 1, +t.toFixed(3), 'held']) }
  const buf = await c.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1), n = L.length, pcm = new Int16Array(n * 2); let pk = 0;
  for (let i = 0; i < n; i++) { pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i])); pcm[2 * i] = Math.max(-1, Math.min(1, L[i])) * 32767; pcm[2 * i + 1] = Math.max(-1, Math.min(1, R[i])) * 32767 }
  let bin = ''; const u8 = new Uint8Array(pcm.buffer); for (let i = 0; i < u8.length; i += 32768) bin += String.fromCharCode.apply(null, u8.subarray(i, i + 32768));
  return { sr, n, pk, marks, b64: btoa(bin) } }, [isNew, mode]);
const wav = (file, r) => { const data = Buffer.from(r.b64, 'base64'), h = Buffer.alloc(44); h.write('RIFF', 0); h.writeUInt32LE(36 + data.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(2, 22);
  h.writeUInt32LE(r.sr, 24); h.writeUInt32LE(r.sr * 4, 28); h.writeUInt16LE(4, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(data.length, 40); fs.writeFileSync(file, Buffer.concat([h, data])) };
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); const meta = {};
  for (const [name, url, isNew] of [['old', 'http://127.0.0.1:8766/index.html', false], ['new', 'http://127.0.0.1:8765/index.html', true]]) {
    const p = await b.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    await p.goto(url, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
    await p.evaluate(v => { window.__send = v }, +(process.env.SEND || .34)); const tag = process.env.TAG || '';
    for (const mode of ['mid', 'low', 'held']) { if (tag && !isNew) continue; const r = await render(p, isNew, mode); wav(`/home/claude/snd_cmp/${name}${tag}_${mode}.wav`, r); meta[name + tag + '_' + mode] = { peak: +r.pk.toFixed(3), marks: r.marks, secs: r.n / r.sr } }
    meta[name + '_errors'] = errs; await p.close() }
  fs.writeFileSync('/home/claude/snd_cmp/marks' + (process.env.TAG || '') + '.json', JSON.stringify(meta)); console.log(Object.entries(meta).map(([k, v]) => k + ': ' + (v.peak !== undefined ? 'peak ' + v.peak + ', ' + v.secs + ' s' : JSON.stringify(v))).join('\n')); await b.close() })();
