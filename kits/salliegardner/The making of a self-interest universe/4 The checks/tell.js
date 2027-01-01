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
  const part = process.env.PART || 'a';
  if (part === 'a') {
    const pn = await open(b, NEW, GB), po = await open(b, OLD);
    const c0 = await pn.evaluate(() => { const e = document.getElementById('vox'); return { text: e.textContent, pressed: e.getAttribute('aria-pressed'), title: e.title, on: __web.vox.S.on, rec: __web.vox.S.rec, hidden: e.hidden } });
    ok('Voice is a chip on the film, off until asked for; her voice is the recorded one unless another is chosen', c0.text === 'Voice' && c0.pressed === 'false' && !c0.on && c0.rec && !c0.hidden && c0.title === 'Her story, told aloud in passages. Voice: recorded', c0);
    const pick = await pn.evaluate(MAC => { const W = __web, V = __speech.voices, keep = V.slice(), set = L => { V.length = 0; V.push(...L); const v = W.vox.pick(); return v && v.name }, out = {};
      out.all = set(keep); out.maleGB = set([{ name: 'Daniel', lang: 'en-GB' }, { name: 'Samantha', lang: 'en-US' }]); out.unknownGB = set([{ name: 'English United Kingdom', lang: 'en_GB' }, { name: 'English United States', lang: 'en_US' }]);
      out.natural = set([{ name: 'Microsoft Hazel - English (United Kingdom)', lang: 'en-GB' }, { name: 'Microsoft Sonia Online (Natural) - English (United Kingdom)', lang: 'en-GB' }, { name: 'Microsoft Ryan Online (Natural) - English (United Kingdom)', lang: 'en-GB' }]);
      out.apple = set([{ name: 'Daniel', lang: 'en-GB' }, { name: 'Kate', lang: 'en-GB' }, { name: 'Alex', lang: 'en-US' }, { name: 'Samantha', lang: 'en-US' }]); out.mac = set(MAC); out.macOrder = W.vox.voices().map(v => v.name.split(' ')[0]);
      out.none = set([{ name: 'Thomas', lang: 'fr-FR' }]); out.recNone = W.vox.S.rec; out.unsaved = set(keep); out.recUnsaved = W.vox.S.rec;
      localStorage.setItem('aiming-voice', 'Daniel'); out.saved = set(keep); out.recSaved = W.vox.S.rec; localStorage.setItem('aiming-voice', W.vox.rec); out.savedRec = set(keep); out.recSavedRec = W.vox.S.rec; localStorage.removeItem('aiming-voice'); set(keep); return out }, MAC);
    ok('the device\'s own voices stand by in their order: a British English woman\'s first, a voice of better make before a plain one, a voice made as a novelty last; her recorded voice is in use unless a voice of the device was chosen here',
      pick.all === 'Google UK English Female' && pick.maleGB === 'Samantha' && pick.unknownGB === 'English United Kingdom' && /Sonia/.test(pick.natural) && pick.apple === 'Kate' && pick.mac === 'Samantha' && pick.macOrder.join() === 'Samantha,Daniel,Flo,Sandy,Shelley,Grandma,Albert,Bells' && pick.none === null && pick.recNone && pick.recUnsaved && pick.saved === 'Daniel' && !pick.recSaved && pick.recSavedRec, pick);
    const T = await pn.evaluate(() => { const s = __web.sim; return { n300: s.cross[300].t + .05 } });
    let same = 0, n = 0; for (const view of ['web', 'follow', 'tog']) for (const t of [5, 30, 120, 260, 400, T.n300, 658, 670.2, 700]) { n++; if (await shot(pn, t, view) === await shot(po, t, view)) same++ }
    ok('with Voice off each picture is as in the version before, pixel for pixel', same === n, [same, n]);
    // a recording for each sentence she can say
    const F = await pn.evaluate(async () => { const W = __web, U = W.vox.tu, keys = [...new Set(U.map(u => u.k))], ids = [], cnt = {}; U.forEach(u => { cnt[u.k] = (cnt[u.k] || 0) + 1 });
      keys.forEach((k, q) => { for (const kind of ['s0', 's', 'n0', 'n', 'a1', 'a2']) ids.push(q + '_' + kind); if (cnt[k] > 1) ids.push(q + '_n2'); if (U.some(u => u.k === k && u.tail)) ids.push(q + '_t') }); ids.push('hush', 'i0', 'i1', 'c0', 'c1', 'c2');
      const miss = [], small = []; let bytes = 0; for (const id of ids) { const r = await fetch('voice/' + id + '.mp3'); if (!r.ok) { miss.push(id); continue } const b = await r.blob(); bytes += b.size; if (b.size < 600 || !/audio|mpeg|octet/.test(b.type)) small.push([id, b.size, b.type]) }
      return { n: ids.length, miss, small, bytes, q: U.every(u => u.q === keys.indexOf(u.k)), keys: keys.length } });
    ok('a recording is there for each sentence she can say: ' + F.n + ' files, with a silent one that lets her speak after a lesson\'s button', F.keys === 25 && F.q && F.n === 163 && F.miss.length === 0 && F.small.length === 0, [F.n, F.miss.slice(0, 4), F.small.slice(0, 3), Math.round(F.bytes / 1024) + ' KB']);
    const CL = JSON.parse(require('fs').readFileSync('/home/claude/voice/clips.json', 'utf8'));
    const TX = await pn.evaluate(() => { const W = __web, U = W.vox.tu, keys = [...new Set(U.map(u => u.k))], out = {}, cnt = {}; U.forEach((u, i) => { cnt[u.k] = (cnt[u.k] || 0) + 1; W.vox.S.tl.add(i) });
      keys.forEach((key, q) => { const k = U.findIndex(u => u.k === key); for (const kind of ['s0', 's', 'n0', 'n', 'a1', 'a2'].concat(cnt[key] > 1 ? ['n2'] : [])) out[q + '_' + kind] = W.vox.line(kind, k); const t = U.filter(u => u.k === key).map(u => u.tail.trim()).find(Boolean); if (t) out[q + '_t'] = t });
      W.vox.S.tl.clear(); const c = document.body.cloneNode(true); c.querySelectorAll('script,style').forEach(e => e.remove()); return { out, since: (c.textContent.match(/\bsince\b/gi) || []).length } });
    const diff = Object.keys(TX.out).filter(id => TX.out[id] !== CL[id]), opens = Object.keys(TX.out).filter(id => /_s0$/.test(id));
    ok('each recording was said from the very words the film\'s telling makes; each catching-up sentence opens on Then; the word since stands nowhere in what a viewer reads', diff.length === 0 && Object.keys(CL).length === Object.keys(TX.out).length && opens.length === 25 && opens.every(id => /^Then, /.test(TX.out[id])) && TX.since === 0, [diff.slice(0, 3), TX.since]);
    const SY = await pn.evaluate(() => __web.vox.say);
    ok('her introduction and her closing are the partner\'s words', SY.i.map(x => x[1]).join(' ') === 'I am a garden cross spider with natural intelligence. Today, the Natural Intelligence Living Expedition is sharing my method of webbing an intelligent food aiming surface.' && SY.c.map(x => x[1]).join(' ') === 'I hope explaining my journey today has been helpful. I am an ordinary garden spider and all of us know how to do what I showed you today. I wonder why this amazes humans?', SY);
    // the chip at once: the recording of what she does now, then her two next thens
    await pn.evaluate(() => { __web.setView('web'); __web.seek(20.7); __speech.log.length = 0; __web.vox.S.log.length = 0; window.__clipMs = () => 900 }); await pn.click('#vox'); await pn.waitForTimeout(120);
    let s = await pn.evaluate(() => ({ log: __speech.log.slice(), on: __web.vox.S.on, pressed: document.getElementById('vox').getAttribute('aria-pressed') }));
    ok('pressing Voice plays the recording of what she does now at once', s.on && s.pressed === 'true' && s.log.length === 1 && s.log[0][0] === 'speak' && s.log[0][1] === '3_n0' && s.log[0][3] === 'recorded', s.log[0]);
    await pn.waitForTimeout(6000); s = await pn.evaluate(() => ({ kinds: __web.vox.S.log.map(x => x[0]), ids: __web.vox.S.log.map(x => x[6]), said: __speech.log.filter(e => e[0] === 'speak').map(e => e[1]), playing: __web.st.playing, P: !!__web.vox.S.P }));
    ok('with the film held she says her passage, the now and her two next thens, each from its own recording, and holds', !s.playing && s.kinds.join() === 'n0,a1,a2' && s.ids.join() === '3_n0,4_a1,5_a2' && s.said.join() === '3_n0,4_a1,5_a2' && !s.P, s);
    await pn.evaluate(() => { __speech.log.length = 0 }); await pn.waitForTimeout(9000); s = await pn.evaluate(() => ({ n: __speech.log.length, on: __web.vox.S.on })); ok('and opens no passage while the film is held', s.on && s.n === 0, s);
    await pn.evaluate(() => { __web.seek(60); __speech.log.length = 0 }); await pn.waitForTimeout(100); await pn.click('#vox'); await pn.waitForTimeout(100); s = await pn.evaluate(() => ({ on: __web.vox.S.on, busy: __web.vox.S.busy, pressed: document.getElementById('vox').getAttribute('aria-pressed') }));
    ok('pressing it again stops her', !s.on && !s.busy && s.pressed === 'false', s);
    // an aside is a recording of its own, after the move it follows, where that move is told as done
    s = await pn.evaluate(async () => { const W = __web, S = W.vox.S; __speech.log.length = 0; S.log.length = 0; W.seek(31); W.vox.on(true); await new Promise(r => setTimeout(r, 200)); S.P = null; S.pend = null; S.q.length = 0; S.busy = false; S.ptr = 3; S.key.add(W.vox.tu[3].k); S.n = 1;
      S.P = { ph: 0, ns: 0, na: 0 }; W.vox.next(4, false); const q = [S.pend.it].concat(S.q); return { ids: q.map(x => x.id), txt: q.map(x => x.txt), line: S.log[S.log.length - 1][2] } });
    ok('her prior ending told as done brings its aside after it, as a recording of its own', s.ids.join() === '3_s0,3_t' && /^Then, at its middle it hung under me as a V\./.test(s.txt[0]) && !/One route/.test(s.txt[0]) && /^One route to a first hub/.test(s.txt[1]) && /my hub\. One route/.test(s.line), s);
    await pn.evaluate(() => { __web.vox.on(false) });
    // where a recording does not come, the device's own voice says that sentence
    await pn.evaluate(() => { window.__audioFail = id => id !== 'hush'; __web.seek(20.7); __speech.log.length = 0; __web.vox.S.log.length = 0; window.__speechMs = () => 600 }); await pn.click('#vox'); await pn.waitForTimeout(4500);
    s = await pn.evaluate(() => ({ fail: __speech.log.filter(e => e[0] === 'fail').map(e => e[1]), said: __speech.log.filter(e => e[0] === 'speak').map(e => [e[1], e[3]]) })); await pn.evaluate(() => { __web.vox.on(false); window.__audioFail = null });
    ok('where a recording does not come, the device\'s own voice says that sentence, a long one in parts', s.fail[0] === '3_n0' && s.said.length >= 3 && s.said[0][0] === 'At its middle it hangs under me as a V.' && s.said.every(x => x[1] === 'Google UK English Female'), [s.fail.slice(0, 3), s.said.slice(0, 2)]);
    // a device with no English voice, and a device with no speech: her recorded voice speaks there too
    { const p = await open(b, NEW, [{ name: 'Thomas', lang: 'fr-FR' }]); await p.evaluate(() => { __web.seek(5) }); await p.click('#vox'); await p.waitForTimeout(150); const a = await p.evaluate(() => ({ text: document.getElementById('vox').textContent, on: __web.vox.S.on, first: (__speech.log.find(e => e[0] === 'speak') || [])[1], opts: [...document.getElementById('voxsel').options].map(o => o.textContent) }));
      ok('on a device with no English voice her recorded voice speaks, and the lesson lists it alone', a.text === 'Voice' && a.on && a.first === '0_n0' && a.opts.join() === 'Her recorded voice', a); await p.close();
      const q = await open(b, NEW, null); await q.evaluate(() => { __web.seek(5) }); await q.click('#vox'); await q.waitForTimeout(150); const h = await q.evaluate(() => ({ hidden: document.getElementById('vox').hidden, sp: __web.vox.S.sp, on: __web.vox.S.on, first: (__speech.log.find(e => e[0] === 'speak') || [])[1] }));
      ok('on a device with no speech of its own there is a Voice chip, and her recorded voice speaks', !h.hidden && !h.sp && h.on && h.first === '0_n0' && q.errs.length === 0, h); await q.close() }
    // lesson seventeen
    await pn.evaluate(() => { __web.setView('lessons'); __speech.log.length = 0; __web.vox.S.log.length = 0 }); await pn.evaluate(() => document.querySelector('#less ol>li:nth-child(17) button').scrollIntoView());
    const L = await pn.evaluate(() => { const li = document.querySelector('#less ol>li:nth-child(17)'), sel = document.getElementById('voxsel'), R = e => { const r = e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)] };
      return { h3: li.querySelector('h3').textContent, text: li.textContent, opts: [...sel.options].map(o => o.textContent), val: sel.value, sel: R(sel), tryb: R(document.getElementById('voxtry')), small: [...li.querySelectorAll('*')].filter(e => e.children.length === 0 && e.textContent.trim() && parseFloat(getComputedStyle(e).fontSize) < 13).length, wide: li.scrollWidth > li.clientWidth + 1 } });
    ok('lesson seventeen says her voice is a recorded one, and lists it first, chosen, with each English voice of the device', L.h3 === 'Her telling, heard' && /Her voice is a recorded one, made for this film\./.test(L.text) && /It opens on Then:/.test(L.text) && /Her voice moves with her story:/.test(L.text) && /she first says who she is, and after its end she says her closing/.test(L.text) && /her lines stand in her story box/.test(L.text) && !PAT.test(L.text.replace(/Hear her from.*$/, '')) && L.opts.length === 5 && L.opts[0] === 'Her recorded voice' && /^Google UK English Female/.test(L.opts[1]) && L.val === '*rec' && L.sel[1] >= 44 && L.tryb[1] >= 44 && L.small === 0 && !L.wide, [L.opts, L.val]);
    await pn.selectOption('#voxsel', 'Samantha'); await pn.click('#voxtry'); await pn.waitForTimeout(150);
    s = await pn.evaluate(() => ({ first: __speech.log.find(e => e[0] === 'speak'), saved: localStorage.getItem('aiming-voice'), title: document.getElementById('vox').title, rec: __web.vox.S.rec }));
    ok('choosing a voice of the device and pressing Hear this voice says a passage in it, and the device keeps the choice', s.first && s.first[3] === 'Samantha' && s.first[4] === .92 && s.first[5] === 1 && s.saved === 'Samantha' && !s.rec && /Voice: Samantha$/.test(s.title), s);
    await pn.evaluate(() => { __speech.log.length = 0 }); await pn.selectOption('#voxsel', '*rec'); await pn.click('#voxtry'); await pn.waitForTimeout(150);
    s = await pn.evaluate(() => ({ first: __speech.log.find(e => e[0] === 'speak'), saved: localStorage.getItem('aiming-voice'), title: document.getElementById('vox').title, rec: __web.vox.S.rec }));
    ok('choosing her recorded voice again plays her recording, and the device keeps that choice', s.first && s.first[3] === 'recorded' && s.saved === '*rec' && s.rec && /Voice: recorded$/.test(s.title), s);
    await pn.evaluate(() => { __web.vox.on(false); localStorage.removeItem('aiming-voice'); __speech.log.length = 0; __web.vox.S.log.length = 0 });
    await pn.click('#less ol>li:nth-child(17) button'); await pn.waitForTimeout(2500);
    s = await pn.evaluate(() => ({ view: __web.st.view, playing: __web.st.playing, on: __web.vox.S.on, quiet: __speech.log.filter(e => e[0] === 'quiet').map(e => e[1]), first: (__speech.log.find(e => e[0] === 'speak') || [])[1], kinds: __web.vox.S.log.map(x => x[0]), warm: __web.vox.S.got.size }));
    ok('the lesson\'s button opens the film at its first line, playing, Voice on: the press plays a silent recording, she first says who she is a beat on, and the recordings near the journey are fetched ahead', s.view === 'web' && s.playing && s.on && s.quiet.join() === 'hush' && s.first === 'i0' && s.kinds[0] === 'i' && s.warm >= 10, s);
    await pn.waitForTimeout(1500); s = await pn.evaluate(() => ({ blobs: __web.vox.S.blob.size, got: __web.vox.S.got.size })); ok('fetched recordings are kept to play from', s.blobs >= 10 && s.blobs <= s.got, s); await pn.evaluate(() => __web.vox.on(false));
    for (const vp of [[1280, 800], [800, 1000], [360, 720]]) { const p = await open(b, NEW, GB, { width: vp[0], height: vp[1] }); await p.evaluate(() => __web.setView('lessons'));
      const o = await p.evaluate(() => { const l = document.getElementById('less'), li = document.querySelector('#less ol>li:nth-child(17)'), row = document.getElementById('voxrow'), r = row.getBoundingClientRect(), lr = li.getBoundingClientRect();
        return { over: l.scrollWidth > l.clientWidth + 1, in: r.left >= lr.left - 1 && r.right <= lr.right + 1, small: [...l.querySelectorAll('*')].filter(e => e.children.length === 0 && e.textContent.trim() && e.offsetParent && parseFloat(getComputedStyle(e).fontSize) < 13).length, h: [...row.querySelectorAll('select,button')].map(e => Math.round(e.getBoundingClientRect().height)) } });
      ok('the lesson and its list of voices fit at ' + vp.join('x'), !o.over && o.in && o.small === 0 && o.h.every(h => h >= 44) && p.errs.length === 0, o); await p.close() }
    ok('no page error', pn.errs.length === 0, pn.errs.slice(0, 2));
  }
  if (part === 'b' || part === 'c') {
    const fast = part === 'c', SMALL = { width: 520, height: 420 }, p = await open(b, NEW, GB, SMALL, true), q = await open(b, NEW, GB, SMALL, true);      // a small window: the telling is the same, and the run is quicker
    const opt = fast ? { pace: '4', wms: 400, t0: 0, secs: 240, track: true } : { pace: 'auto', wms: 400, t0: 0, secs: 365, track: true };
    await q.evaluate(o => { const W = __web; W.setView('web'); W.st.speed = o.pace; W.seek(o.t0); W.st.playing = true }, opt); const trq = []; for (let k = 0; k < opt.secs; k++) { await q.clock.runFor(1000); trq.push(await q.evaluate(() => +__web.st.t.toFixed(3))) }
    const r = await telling(p, opt), P = r.P, name = fast ? 'at four times the film\'s pace' : 'at Auto pace';
    const drift = Math.max(...r.tr.map((t, i) => Math.abs(t - trq[i])));
    ok(name + ': the film is at the same moment, second by second, with Voice on and with Voice off, to within one drawn frame: it does not wait for her', drift < .5 && r.t >= r.T - 1e-6, [drift, r.t]);
    const shape = P.map(S => S.map(s => s.kind).join(' ')), okShape = shape.every((x, i) => i === 0 ? /^(n0|s( s)*( n2?)?)( a1( a2)?)?$/.test(x) : /^s0( s)*( n2?)?( a1( a2)?)?$/.test(x));
    const X = r.X, i0 = X[0], cN = X[X.length - 1], firstStory = S0 => S0[0], lastStory = r.S[r.S.length - 1];
    ok(name + ': with the film at its first line she first says who she is, then opens her story after a short pause, from her first line and without Then', X.length === 2 && i0.kind === 'i' && i0.ids === 'i0 i1' && i0.t < 3 && i0.at < r.S[0].at && r.S[0].at - i0.end >= 1400 && r.S[0].at - i0.end < 4000 && /^(s|n0)$/.test(r.S[0].kind), [X.map(x => x.kind + ':' + x.ids), r.S[0].kind, Math.round(r.S[0].at - i0.end)]);
    ok(name + ': after the film\'s end, her telling done, she says her closing, once', cN.kind === 'c' && cN.ids === 'c0 c1 c2' && cN.t >= r.T - 1e-3 && cN.at - lastStory.end >= 2400 && cN.end != null, [cN.ids, cN.t, Math.round(cN.at - lastStory.end)]);
    ok(name + ': each passage is, in order, her prior ending and the things since as done, then the now, then her next thens: ' + P.length + ' passages', okShape && P.length >= (fast ? 3 : 6), shape);
    const chain = P.slice(1).every((S, i) => S[0].k === Math.max(...P[i].map(s => s.k)) && /^Then, /.test(S[0].txt));
    ok(name + ': each passage after the first opens on her prior ending, the last thing her passage before named, told as done', chain, P.slice(1).map(S => S[0].k));
    const passed = P.slice(1).every((S, i) => S[0].j > Math.max(...P[i].map(s => s.k))), betw = P.slice(1).map((S, i) => Math.round(S[0].at - P[i][P[i].length - 1].end));
    ok(name + ': some journey lies between her passages: the film has passed her prior ending, and the empty between is at least ' + r.gap / 1000 + ' seconds by the page\'s clock', passed && betw.every(x => x >= r.gap), betw);
    const S = r.S, behind = S.filter(s => s.kind[0] === 's').every(s => s.k < s.j), nowAt = S.filter(s => s.kind[0] === 'n').every(s => s.k === s.j), ahead = S.filter(s => s.kind[0] === 'a').every(s => s.k >= s.j), aheadStrict = S.filter(s => s.kind[0] === 'a' && s.k > s.j).length, aims = S.filter(s => s.kind[0] === 'a').length;
    ok(name + ': each sentence is made from the journey as it stands then: a thing told as done is behind it, the now is where it is, and a next then is the thing it is at or one ahead (' + aheadStrict + ' of ' + aims + ' ahead)', behind && nowAt && ahead, [behind, nowAt, ahead]);
    const told = new Map(); for (const s of S) { const k = r.tu[s.k]; if (!told.has(k)) told.set(k, []); told.get(k).push(s.kind) }
    const once = [...told.values()].every(a => { const b = a.filter(x => x !== 'n2'); return b.length === 1 || b.length === 2 && b[1] === 's0' }), again = S.filter(s => s.kind === 'n2').every(s => /^And now, again, /.test(s.txt));
    ok(name + ': a thing is told once in a telling; beyond that it is her prior ending told as done, or a move made again told as again', once && again, [...told.values()].filter(a => a.length > 1).length);
    const sinceMax = Math.max(...P.map(S => S.filter(s => s.kind[0] === 's').length)), order = P.every(S => S.every((s, i) => i === 0 || s.k > S[i - 1].k));
    ok(name + ': within a passage the things come in the journey\'s order, and what she did since then is at the most ' + r.cap + ' sentences', order && sinceMax <= r.cap, sinceMax);
    const whole = r.all_.every(s => s.at != null && s.end != null), breaths = []; let c = 0; for (const s of r.all_) { c += s.parts }
    ok(name + ': each sentence is said whole, in her recorded voice', whole && r.all_.every(s => s.voice === 'recorded') && c === r.chunks.length, [S.length, c]);
    if (!fast) { ok('at Auto pace she tells each of the 25 things, and her last sentence is the web taken down, as her now or as her next', r.keys === r.all && r.all === 25 && /take this web down/.test(S[S.length - 1].txt) && /^(n|a1|a2)$/.test(S[S.length - 1].kind), [r.keys, S[S.length - 1].kind]);
      const asides = S.filter(s => s.parts === 2).map(s => s.txt.slice(-40)); console.log('     asides told: ' + JSON.stringify(asides));
      const speak = S.reduce((a, s) => a + (s.end - s.at), 0) / 1000; console.log('     passages ' + P.length + '; sentences ' + S.length + '; speaking ' + speak.toFixed(0) + ' s; betweens (s) ' + betw.map(x => (x / 1000).toFixed(0)).join(' ') + '; passage lengths (s) ' + P.map(S => ((S[S.length - 1].end - S[0].at) / 1000).toFixed(0)).join(' ')) }
    else { const LP = P[P.length - 1]; ok('with the film at its end she tells what is left, with no nexts, and stops: her last sentence is the web taken down, as her now', LP[LP.length - 1].t >= r.T - 1e-3 && !LP.some(s => s.kind[0] === 'a') && /^And now, I take this web down/.test(LP[LP.length - 1].txt) && !r.busy && !(await p.evaluate(() => !!__web.vox.S.P)), [LP.map(s => s.kind).join(' '), LP[0].t, r.busy]);
      ok('at four times the pace things go by untold: she tells fewer than the 25, keeps her betweens, and each passage still ends on her next thens or on the film\'s end', r.keys < r.all && r.keys >= 8, [r.keys, r.all]); console.log('     passages ' + P.length + '; told ' + r.keys + ' of ' + r.all + '; betweens (s) ' + betw.map(x => (x / 1000).toFixed(0)).join(' ')) }
    ok('no page error', p.errs.length === 0 && q.errs.length === 0, p.errs.slice(0, 2));
  }
  if (part === 'd') {
    const p = await open(b, NEW, GB, null, true);
    let r = await telling(p, { pace: 'auto', wms: 400, t0: 47.91, secs: 40, holdAt: 12 });
    const at12 = r.S.filter(s => s.at != null).length; await p.clock.runFor(30000); const after = await p.evaluate(() => ({ n: __web.vox.S.log.length, P: !!__web.vox.S.P, playing: __web.st.playing }));
    ok('with the film held mid-passage she ends her passage and opens no other', !after.playing && !after.P && after.n === r.S.length && r.P.length === 1, [r.P.length, r.S.map(s => s.kind).join(' ')]);
    await p.evaluate(() => { __web.st.playing = true }); await p.clock.runFor(30000); const quiet = await p.evaluate(() => [__web.vox.S.log.length, +__web.st.t.toFixed(1)]); await p.clock.runFor(60000); const more = await p.evaluate(() => __web.vox.S.log.map(x => [x[0], x[2]]));
    ok('with the film playing again she opens no passage while the journey brings no new thing (radii laid as before), and her next passage opens on her prior ending', quiet[0] === r.S.length && more.length > r.S.length && more[r.S.length][0] === 's0' && /^Then, a rim thread: I tied on/.test(more[r.S.length][1]), [quiet, more.slice(r.S.length).map(x => x[0]).join(' ')]);
    await p.evaluate(() => { __web.seek(403.5) }); await p.clock.runFor(6000); const j = await p.evaluate(() => { const L = __web.vox.S.log; return [L[L.length - 1][0], L[L.length - 1][2], __speech.log.filter(e => e[0] === 'cancel').length] });
    ok('a jump in the film opens the telling anew: she stops, and her first sentence there is what she does now', (j[0] === 'n0' || j[0] === 'a1') && /same three moves|lap after lap/i.test(j[1]), j);
    ok('no page error', p.errs.length === 0, p.errs.slice(0, 2));
  }
  console.log(fails ? fails + ' FAILED' : 'all passed (' + part + ')'); await b.close(); process.exit(fails ? 1 : 0);
})();
