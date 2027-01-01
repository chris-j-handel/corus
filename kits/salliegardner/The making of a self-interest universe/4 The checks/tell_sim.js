// A telling, written out: Voice on from the film's first moment, the device's speech stood in for by a recorder (words -> ms), the page's clock stepped here.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const NEW = process.env.ORB_URL || 'http://127.0.0.1:8765/index.html';
const fake = voices => { const log = []; let cur = null, timer = null; window.__speech = { log, voices };
  class U { constructor(t) { this.text = t; this.rate = 1; this.pitch = 1; this.volume = 1 } }
  const T = () => window.__web ? +window.__web.st.t.toFixed(3) : -1;
  const S = { speaking: false, pending: false, getVoices: () => window.__speech.voices, cancel() { if (cur) { clearTimeout(timer); const u = cur; cur = null; S.speaking = false; log.push(['cancel', u.text, T(), performance.now()]); u.onerror && u.onerror({ error: 'canceled' }) } },
    speak(u) { if (cur) S.cancel(); if (u.volume === 0) { log.push(['quiet', u.text, T()]); return } cur = u; S.speaking = true; log.push(['speak', u.text, T(), u.voice ? u.voice.name : null, u.rate, u.pitch, performance.now()]); const ms = (window.__speechMs || (w => w * 400 + 250))(u.text.split(/\s+/).length);
      timer = setTimeout(() => { if (cur === u) { cur = null; S.speaking = false; log.push(['end', u.text, T(), performance.now()]); u.onend && u.onend({}) } }, ms) }, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: S, configurable: true }); window.SpeechSynthesisUtterance = U };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 800 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort()); await p.addInitScript(fake, [{ name: 'Google UK English Female', lang: 'en-GB' }]); await p.clock.install();
  await p.goto(NEW, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
  await p.evaluate(() => { __web.st.playing = false }); await p.clock.pauseAt(new Date(Date.now() + 2000));
  const pace = process.env.PACE || 'auto', wms = +(process.env.WMS || 400), secs = +(process.env.SECS || 345), t0 = +(process.env.T0 || 0);
  await p.evaluate(([pace, wms, t0]) => { const W = __web; window.__speechMs = w => w * wms + 250; W.setView('web'); W.st.speed = pace; W.seek(t0); W.vox.on(true, 1); W.seek(t0); W.st.playing = true }, [pace, wms, t0]);
  for (let k = 0; k < secs * 2; k++) await p.clock.runFor(500);
  const out = await p.evaluate(() => { const W = __web, L = __speech.log, sp = L.filter(e => e[0] === 'speak'), en = L.filter(e => e[0] === 'end');
    return { tEnd: W.st.t, T: W.sim.T, said: sp.map((e, i) => ({ txt: e[1], t: e[2], tau: +W.sim.tau(Math.min(e[2], W.sim.T)).toFixed(1), at: Math.round(e[6]), end: en[i] ? Math.round(en[i][3]) : null })), log: W.vox.S.log.map(x => [x[0], x[1], x[3]]), units: W.vox.tu.length, keys: W.vox.S.key.size, allKeys: new Set(W.vox.tu.map(u => u.k)).size } });
  let base = null, last = null, n = 0, words = 0, speak = 0; const pass = [];
  const kinds = []; out.log.forEach(l => { for (let q = 0; q < (l[2] || 1); q++) kinds.push([q ? '+' : l[0], l[1]]) });
  out.said.forEach((x, i) => { const kind = kinds[i] ? kinds[i][0] : '?'; if (base == null) base = x.at; const gap = last == null ? 0 : x.at - last;
    if (kind === 's0' || kind === 'n0' || i === 0) { n++; pass.push({ n, at: x.at - base, tau: x.tau, k: 0, w: 0, end: 0 }); console.log(`\n--- passage ${n}, at ${((x.at - base) / 1000).toFixed(1)} s (film at ${x.t.toFixed(1)}; Auto ${x.tau}), ${(gap / 1000).toFixed(1)} s after her last sentence`) }
    const P = pass[pass.length - 1]; P.k++; P.w += x.txt.split(/\s+/).length; P.end = (x.end || x.at) - base; words += x.txt.split(/\s+/).length; speak += (x.end || x.at) - x.at;
    console.log(`  [${kind.padEnd(2)} ${String(kinds[i] ? kinds[i][1] : '').padStart(2)}] ${((x.at - base) / 1000).toFixed(1).padStart(6)}  film ${x.t.toFixed(1).padStart(6)}  ${x.txt}`); last = x.end || x.at });
  console.log('\npassages:', n, '| sentences:', out.said.length, '| words:', words, '| speaking s:', (speak / 1000).toFixed(0), '| film at end:', out.tEnd.toFixed(1), 'of', out.T.toFixed(1), '| keys told:', out.keys, 'of', out.allKeys, '| page errors:', errs.length, errs.slice(0, 2));
  console.log('passage lengths (s):', pass.map(P => ((P.end - P.at) / 1000).toFixed(0)).join(' '), '| sentences:', pass.map(P => P.k).join(' '), '| betweens (s):', pass.slice(1).map((P, i) => ((P.at - pass[i].end) / 1000).toFixed(0)).join(' '));
  await b.close();
})();
