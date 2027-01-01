// Her voice. With Voice off the film is as before. With it on, each line of her story is said after it becomes the line now, once in a telling,
// in the device's British English woman's voice where it has one. The film does not wait for her: each phrase is said whole, after a beat, with an
// empty between before the next; behind the film she keeps the between and is with it again in a long stretch. The device's speech is stood in
// for here by a recorder that ends each line after a set while, and the page's clock is stepped by the test.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const NEW = process.env.ORB_URL || 'http://127.0.0.1:8765/index.html', OLD = process.env.ORB_OLD || 'http://127.0.0.1:8766/index.html';
let fails = 0; const ok = (name, cond, info) => { if (!cond) fails++; console.log((cond ? 'ok  ' : 'FAIL') + ' ' + name + (info !== undefined ? '  ' + JSON.stringify(info) : '')) };
const fake = voices => { const log = []; let cur = null, timer = null; window.__speech = { log, voices };
  if (voices === null) { window.SpeechSynthesisUtterance = undefined; return }
  class U { constructor(t) { this.text = t; this.rate = 1; this.pitch = 1; this.volume = 1 } }
  const T = () => window.__web ? +window.__web.st.t.toFixed(3) : -1;
  const S = { speaking: false, pending: false, getVoices: () => window.__speech.voices, cancel() { if (cur) { clearTimeout(timer); const u = cur; cur = null; S.speaking = false; log.push(['cancel', u.text, T(), performance.now()]); u.onerror && u.onerror({ error: 'canceled' }) } },
    speak(u) { if (cur) S.cancel(); if (u.volume === 0) { log.push(['quiet', u.text, T()]); return } cur = u; S.speaking = true; log.push(['speak', u.text, T(), u.voice ? u.voice.name : null, u.rate, u.pitch, performance.now()]); const ms = (window.__speechMs || (w => w * 300 + 400))(u.text.split(/\s+/).length);
      timer = setTimeout(() => { if (cur === u) { cur = null; S.speaking = false; log.push(['end', u.text, T(), performance.now()]); u.onend && u.onend({}) } }, ms) }, onvoiceschanged: null };
  Object.defineProperty(window, 'speechSynthesis', { value: S, configurable: true }); window.SpeechSynthesisUtterance = U };
const DUR = (() => { try { return JSON.parse(require('fs').readFileSync('/home/claude/voice/dur.json', 'utf8')) } catch (e) { return {} } })();
const fakeAudio = dur => { const sp = window.__speech || (window.__speech = { log: [], voices: [] }), log = sp.log, T = () => window.__web ? +window.__web.st.t.toFixed(3) : -1;
  window.Audio = class { constructor() { this.src = ''; this.ended = false; this.error = null; this.onended = null; this.onerror = null; this._t = null }
    play() { clearTimeout(this._t); this.ended = false; const me = this; let id = (this.src.match(/([^\/]+)\.mp3$/) || [])[1];
      if (!id && window.__web) { const f = [...window.__web.vox.S.blob].find(x => x[1] === this.src); id = f ? f[0] : this.src; if (f) sp.fromBlob = (sp.fromBlob || 0) + 1 }
      if (window.__audioFail && window.__audioFail(id)) { log.push(['fail', id, T(), performance.now()]); return Promise.reject(new Error('no file')) }
      if (id === 'hush') { log.push(['quiet', id, T()]); return Promise.resolve() }
      log.push(['speak', id, T(), 'recorded', 1, 1, performance.now()]); const ms = (window.__clipMs || (i => dur[i] || 2500))(id);
      this._t = setTimeout(() => { me._t = null; me.ended = true; log.push(['end', id, T(), performance.now()]); me.onended && me.onended({}) }, ms); return Promise.resolve() }
    pause() { if (this._t) { clearTimeout(this._t); this._t = null; log.push(['cancel', '', T(), performance.now()]) } } } };
const GB = [{ name: 'Google US English', lang: 'en-US' }, { name: 'Daniel', lang: 'en-GB' }, { name: 'Google UK English Female', lang: 'en-GB' }, { name: 'Samantha', lang: 'en-US' }, { name: 'Thomas', lang: 'fr-FR' }];
const open = async (b, url, voices, vp, clock) => { const p = await b.newPage({ viewport: vp || { width: 1280, height: 800 } }); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort()); if (voices !== undefined) await p.addInitScript(fake, voices); await p.addInitScript(fakeAudio, DUR); if (clock) await p.clock.install();
  await p.goto(url, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
  await p.evaluate(() => { __web.st.playing = false }); if (clock) await p.clock.pauseAt(new Date(Date.now() + 2000)); return p };
const shot = (p, t, view) => p.evaluate(([t, view]) => { const W = __web; W.st.playing = false; if (W.st.view !== view) W.setView(view); W.seek(t); W.draw();
  const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width - 1, c.height - 1).data; let h = 2166136261; for (let i = 0; i < d.length; i++) { h ^= d[i]; h = Math.imul(h, 16777619) } return (h >>> 0).toString(16) }, [t, view]);
// Her telling in passages. A passage opens behind the journey: her prior ending as done, the things since, the now, and her two next thens; each sentence made from
// the journey as it stands when she comes to it. The device's speech is stood in for by a recorder; the page's clock is stepped here.
const PAT = /\b(likely|often|most|mostly|usually|nearly|almost|about|roughly|some|many|few|several|sometimes|rarely|rarer|seldom|much|just|fairly|quite|very|hardly|barely|a while|or so|a bit|perhaps|maybe|probably|tends?|typically|tomorrow|far faster|two or three)\b/i;
const MAC = [{ name: 'Daniel', lang: 'en-GB' }, { name: 'Flo (English (United Kingdom))', lang: 'en-GB' }, { name: 'Sandy (English (United Kingdom))', lang: 'en-GB' }, { name: 'Shelley (English (United Kingdom))', lang: 'en-GB' }, { name: 'Grandma (English (United Kingdom))', lang: 'en-GB' }, { name: 'Samantha', lang: 'en-US' }, { name: 'Albert', lang: 'en-US' }, { name: 'Bells', lang: 'en-US' }];
const telling = async (p, opt) => { await p.evaluate(o => { const W = __web; window.__speechMs = w => w * o.wms + 250; __speech.log.length = 0; W.vox.S.log.length = 0; W.setView('web'); W.st.speed = o.pace; W.seek(o.t0); W.vox.on(true, 1); W.seek(o.t0); W.st.playing = true }, opt);
  const tr = []; for (let k = 0; k < opt.secs; k++) { if (opt.holdAt === k) await p.evaluate(() => { __web.st.playing = false }); if (opt.playAt === k) await p.evaluate(() => { __web.st.playing = true }); await p.clock.runFor(1000); if (opt.track) tr.push(await p.evaluate(() => +__web.st.t.toFixed(3))) }
  const r = await p.evaluate(() => { const W = __web, L = __speech.log, sp = L.filter(e => e[0] === 'speak'), en = L.filter(e => e[0] === 'end'); let c = 0;
    const S = W.vox.S.log.map(x => { const first = sp[c], last = en[c + x[3] - 1]; c += x[3]; return { kind: x[0], k: x[1], txt: x[2], parts: x[3], j: x[4], at: first ? first[6] : null, end: last ? last[3] : null, t: first ? first[2] : null, voice: first ? first[3] : null, rate: first ? first[4] : null, pitch: first ? first[5] : null } });
    return { S: S.map((s, i) => Object.assign(s, { ids: W.vox.S.log[i][6] })), chunks: sp.map(e => e[1]), t: W.st.t, T: W.sim.T, keys: W.vox.S.key.size, all: new Set(W.vox.tu.map(u => u.k)).size, tu: W.vox.tu.map(u => u.k), gap: W.vox.S.GAP, cap: W.vox.S.CAP, busy: W.vox.S.busy, P: !!W.vox.S.P } });
  r.all_ = r.S; r.X = r.S.filter(s => s.kind === 'i' || s.kind === 'c'); r.S = r.S.filter(s => s.kind !== 'i' && s.kind !== 'c'); let prev = null; const P = []; for (const s of r.S) { if (s.kind === 's0' && prev !== 's0' && prev !== 's' || s.kind === 'n0' || !P.length) P.push([]); P[P.length - 1].push(s); prev = s.kind } r.P = P; r.tr = tr; return r };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const p = await open(b, NEW, GB, { width: 520, height: 420 }, true);
  const opt = { pace: 'auto', wms: 400, t0: 0, secs: 430, track: true };
  const r = await telling(p, opt);
  const info = await p.evaluate(() => { const W = __web, s = W.sim; return { T: s.T, caps: s.caps.map((c, i) => ({ i, t: +c.t.toFixed(2), s: c.s, stage: s.stageAt(c.t + .01).name })), stages: s.stages.map(g => ({ id: g.id, name: g.name, t: +g.t.toFixed(2), t1: +g.t1.toFixed(2) })),
    tu: W.vox.tu.map(u => ({ i: u.i, t: +u.t.toFixed(2), k: u.k, q: u.q, w: u.w, n: u.n, a: u.a, tail: u.tail })), gap: W.vox.S.GAP, cap: W.vox.S.CAP, beat: W.vox.S.BEAT } });
  const t0 = r.all_[0].at;
  require('fs').writeFileSync('/home/claude/orbweb_test/voice_run.json', JSON.stringify({ all: r.all_.map(s => ({ kind: s.kind, k: s.k, j: s.j, txt: s.txt, ids: s.ids, at: s.at == null ? null : +((s.at - t0) / 1000).toFixed(2), end: s.end == null ? null : +((s.end - t0) / 1000).toFixed(2), t: s.t })), tr: r.tr, info, dur: DUR }));
  console.log('sentences', r.all_.length, 'film ended at page second', r.tr.findIndex(t => t >= info.T - 1e-6), 'units', info.tu.length, 'captions', info.caps.length, 'last sentence', JSON.stringify(r.all_[r.all_.length - 1]).slice(0, 200));
  await b.close(); process.exit(0) })();
