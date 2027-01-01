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
const GB = [{ name: 'Google US English', lang: 'en-US' }, { name: 'Daniel', lang: 'en-GB' }, { name: 'Google UK English Female', lang: 'en-GB' }, { name: 'Samantha', lang: 'en-US' }, { name: 'Thomas', lang: 'fr-FR' }];
const open = async (b, url, voices, vp, clock) => { const p = await b.newPage({ viewport: vp || { width: 1280, height: 800 } }); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort()); if (voices !== undefined) await p.addInitScript(fake, voices); if (clock) await p.clock.install();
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
    return { S, chunks: sp.map(e => e[1]), t: W.st.t, T: W.sim.T, keys: W.vox.S.key.size, all: new Set(W.vox.tu.map(u => u.k)).size, tu: W.vox.tu.map(u => u.k), gap: W.vox.S.GAP, cap: W.vox.S.CAP, busy: W.vox.S.busy, P: !!W.vox.S.P } });
  const P = []; for (const s of r.S) { if (s.kind === 's0' || s.kind === 'n0' || !P.length) P.push([]); P[P.length - 1].push(s) } r.P = P; r.tr = tr; return r };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const part = process.env.PART || 'a';
  if (part === 'a') {
    const pn = await open(b, NEW, GB), po = await open(b, OLD);
    const c0 = await pn.evaluate(() => { const e = document.getElementById('vox'); return { text: e.textContent, pressed: e.getAttribute('aria-pressed'), title: e.title, on: __web.vox.S.on } });
    ok('Voice is a chip on the film, off until asked for; its note names the voice', c0.text === 'Voice' && c0.pressed === 'false' && !c0.on && c0.title === 'Her story, told aloud in passages. Voice: Google UK English Female', c0);
    const pick = await pn.evaluate(MAC => { const W = __web, V = __speech.voices, keep = V.slice(), set = L => { V.length = 0; V.push(...L); const v = W.vox.pick(); return v && v.name }, out = {};
      out.all = set(keep); out.maleGB = set([{ name: 'Daniel', lang: 'en-GB' }, { name: 'Samantha', lang: 'en-US' }]); out.unknownGB = set([{ name: 'English United Kingdom', lang: 'en_GB' }, { name: 'English United States', lang: 'en_US' }]);
      out.natural = set([{ name: 'Microsoft Hazel - English (United Kingdom)', lang: 'en-GB' }, { name: 'Microsoft Sonia Online (Natural) - English (United Kingdom)', lang: 'en-GB' }, { name: 'Microsoft Ryan Online (Natural) - English (United Kingdom)', lang: 'en-GB' }]);
      out.apple = set([{ name: 'Daniel', lang: 'en-GB' }, { name: 'Kate', lang: 'en-GB' }, { name: 'Alex', lang: 'en-US' }, { name: 'Samantha', lang: 'en-US' }]); out.mac = set(MAC); out.macOrder = W.vox.voices().map(v => v.name.split(' ')[0]);
      out.onlyNovel = set([{ name: 'Flo (English (United Kingdom))', lang: 'en-GB' }]); out.none = set([{ name: 'Thomas', lang: 'fr-FR' }]); set(keep);
      localStorage.setItem('aiming-voice', 'Daniel'); out.saved = set(keep); localStorage.removeItem('aiming-voice'); out.unsaved = set(keep); return out }, MAC);
    ok('which voice: a British English woman\'s where the device has one; a voice of better make before a plain one; a voice made as a novelty last, behind an American woman\'s and a British man\'s; the one chosen on this device before all',
      pick.all === 'Google UK English Female' && pick.maleGB === 'Samantha' && pick.unknownGB === 'English United Kingdom' && /Sonia/.test(pick.natural) && pick.apple === 'Kate' && pick.mac === 'Samantha' && pick.macOrder.join() === 'Samantha,Daniel,Flo,Sandy,Shelley,Grandma,Albert,Bells' && pick.onlyNovel === 'Flo (English (United Kingdom))' && pick.none === null && pick.saved === 'Daniel' && pick.unsaved === 'Google UK English Female', pick);
    const T = await pn.evaluate(() => { const s = __web.sim; return { n300: s.cross[300].t + .05 } });
    let same = 0, n = 0; for (const view of ['web', 'follow', 'tog']) for (const t of [5, 30, 120, 260, 400, T.n300, 658, 670.2, 700]) { n++; if (await shot(pn, t, view) === await shot(po, t, view)) same++ }
    ok('with Voice off each picture is as in the version before, pixel for pixel', same === n, [same, n]);
    // the things she tells, and their words
    const F = await pn.evaluate(() => { const W = __web, U = W.vox.tu; return { n: U.length, keys: new Set(U.map(u => u.k)).size, rows: W.sim.caps.length, at: W.vox.at.length, forms: [...new Set(U.flatMap(u => [u.w, u.n, u.a, u.tail]))].filter(Boolean), tails: U.filter(u => u.tail).map(u => u.tail.trim()),
      story: [...document.querySelectorAll('#styl li')].map(e => e.textContent), cut: U.map(u => W.vox.cut(u.w)), cutJoin: U.every(u => W.vox.cut(u.w).join(' ') === u.w && W.vox.cut(u.n).join(' ') === u.n) } });
    const bad = F.forms.filter(t => PAT.test(t) || /\d/.test(t)), longest = Math.max(...F.cut.flat().map(c => c.split(/\s+/).length));
    ok('she tells 25 things in 33 comings, each row of the film belonging to one; three lines that tell no move of hers follow the move before', F.keys === 25 && F.n === 33 && F.rows === 54 && F.at === 54 && F.tails.length === 3 && /One route/.test(F.tails[0]) && /Cyclosa/.test(F.tails[1]) && /larger below/.test(F.tails[2]), [F.keys, F.n, F.tails]);
    ok('no more-or-less word and no figure in a thing she tells, as done, as now or as aimed at', bad.length === 0, bad.slice(0, 3));
    ok('a long sentence is said in parts of at most 18 words (one sentence alone may be longer: none is past 22), and the parts are the sentence', F.cutJoin && longest <= 22, longest);
    // the chip at once: what she does now, then her two next thens, in that voice, a little slower than the device's own setting and at its own pitch
    await pn.evaluate(() => { __web.setView('web'); __web.seek(20.7); __speech.log.length = 0; __web.vox.S.log.length = 0 }); await pn.click('#vox'); await pn.waitForTimeout(120);
    let s = await pn.evaluate(() => ({ log: __speech.log.slice(), on: __web.vox.S.on, pressed: document.getElementById('vox').getAttribute('aria-pressed') }));
    ok('pressing Voice says what she does now at once', s.on && s.pressed === 'true' && s.log.length === 1 && s.log[0][0] === 'speak' && s.log[0][1] === 'At its middle it hangs under me as a V.' && s.log[0][3] === 'Google UK English Female' && s.log[0][4] === .92 && s.log[0][5] === 1, s.log[0]);
    await pn.waitForTimeout(24000); s = await pn.evaluate(() => ({ kinds: __web.vox.S.log.map(x => x[0]), txt: __web.vox.S.log.map(x => x[2]), playing: __web.st.playing, P: !!__web.vox.S.P }));
    ok('with the film held she says her passage, the now and her two next thens, and holds', !s.playing && s.kinds.join() === 'n0,a1,a2' && /^Next, two more lines go out the long way/.test(s.txt[1]) && /^And then, I feel for the widest gap/.test(s.txt[2]) && !s.P, s);
    await pn.evaluate(() => { __speech.log.length = 0 }); await pn.waitForTimeout(9000); s = await pn.evaluate(() => ({ n: __speech.log.length, on: __web.vox.S.on })); ok('and opens no passage while the film is held', s.on && s.n === 0, s);
    await pn.evaluate(() => { __web.seek(60); __speech.log.length = 0 }); await pn.waitForTimeout(100); await pn.click('#vox'); await pn.waitForTimeout(100); s = await pn.evaluate(() => ({ on: __web.vox.S.on, busy: __web.vox.S.busy, pressed: document.getElementById('vox').getAttribute('aria-pressed') }));
    ok('pressing it again stops her', !s.on && !s.busy && s.pressed === 'false', s);
    { const p = await open(b, NEW, [{ name: 'Thomas', lang: 'fr-FR' }]); await p.click('#vox'); await p.waitForTimeout(100); const a = await p.evaluate(() => ({ text: document.getElementById('vox').textContent, on: __web.vox.S.on, log: __speech.log.length, row: document.getElementById('voxrow').hidden })); await p.waitForTimeout(2800); const c = await p.evaluate(() => document.getElementById('vox').textContent);
      ok('with no English voice the chip says none here, stays off, and is Voice again; the lesson lists no voice', a.text === 'Voice: none here' && !a.on && a.log === 0 && c === 'Voice' && a.row, [a, c]); await p.close();
      const q = await open(b, NEW, null); const h = await q.evaluate(() => ({ hidden: document.getElementById('vox').hidden, can: __web.vox.S.can, row: document.getElementById('voxrow').hidden })); ok('with no speech on the device there is no Voice chip and no list of voices, and the film runs', h.hidden && !h.can && h.row && q.errs.length === 0, h); await q.close() }
    // lesson seventeen: the telling opens a beat after the film opens; her voice is chosen by ear
    await pn.evaluate(() => { __web.setView('lessons'); __speech.log.length = 0; __web.vox.S.log.length = 0 }); await pn.evaluate(() => document.querySelector('#less ol>li:nth-child(17) button').scrollIntoView());
    const L = await pn.evaluate(() => { const li = document.querySelector('#less ol>li:nth-child(17)'), sel = document.getElementById('voxsel'), R = e => { const r = e.getBoundingClientRect(); return [Math.round(r.width), Math.round(r.height)] };
      return { h3: li.querySelector('h3').textContent, btn: li.querySelector('button').textContent, text: li.textContent, opts: [...sel.options].map(o => o.textContent), val: sel.value, sel: R(sel), tryb: R(document.getElementById('voxtry')), small: [...li.querySelectorAll('*')].filter(e => e.children.length === 0 && e.textContent.trim() && parseFloat(getComputedStyle(e).fontSize) < 13).length, wide: li.scrollWidth > li.clientWidth + 1 } });
    ok('lesson seventeen tells of passages, and lists each English voice of the device, the one in use chosen', L.h3 === 'Her telling, heard' && /passages/.test(L.text) && /since then/.test(L.text) && /two next thens/.test(L.text) && !PAT.test(L.text.replace(/Hear.*$/, '')) && L.opts.length === 4 && /^Google UK English Female/.test(L.opts[0]) && L.val === 'Google UK English Female' && L.sel[1] >= 44 && L.tryb[1] >= 44 && L.small === 0 && !L.wide, L);
    await pn.selectOption('#voxsel', 'Samantha'); await pn.click('#voxtry'); await pn.waitForTimeout(150);
    s = await pn.evaluate(() => ({ first: __speech.log.find(e => e[0] === 'speak'), saved: localStorage.getItem('aiming-voice'), title: document.getElementById('vox').title, on: __web.vox.S.on }));
    ok('choosing a voice and pressing Hear this voice says a passage in it, and the device keeps the choice', s.on && s.first && s.first[3] === 'Samantha' && s.saved === 'Samantha' && /Voice: Samantha$/.test(s.title), s);
    await pn.evaluate(() => { __web.vox.on(false); localStorage.removeItem('aiming-voice'); __web.vox.choose('Google UK English Female'); localStorage.removeItem('aiming-voice'); __speech.log.length = 0; __web.vox.S.log.length = 0 });
    await pn.click('#less ol>li:nth-child(17) button'); await pn.waitForTimeout(2500);
    s = await pn.evaluate(() => ({ view: __web.st.view, playing: __web.st.playing, on: __web.vox.S.on, quiet: __speech.log.filter(e => e[0] === 'quiet').length, first: (__speech.log.find(e => e[0] === 'speak') || [])[1], kinds: __web.vox.S.log.map(x => x[0]) }));
    ok('the lesson\'s button opens the film at its first line, playing, Voice on; her first passage opens with what she does now', s.view === 'web' && s.playing && s.on && s.quiet === 1 && s.first === 'I let a fine line drift until it snags.' && s.kinds[0] === 'n0', s);
    // layout of the lesson at three sizes
    for (const vp of [[1280, 800], [800, 1000], [360, 720]]) { const p = await open(b, NEW, GB, { width: vp[0], height: vp[1] }); await p.evaluate(() => __web.setView('lessons'));
      const o = await p.evaluate(() => { const l = document.getElementById('less'), li = document.querySelector('#less ol>li:nth-child(17)'), row = document.getElementById('voxrow'), r = row.getBoundingClientRect(), lr = li.getBoundingClientRect();
        return { over: l.scrollWidth > l.clientWidth + 1, in: r.left >= lr.left - 1 && r.right <= lr.right + 1, small: [...l.querySelectorAll('*')].filter(e => e.children.length === 0 && e.textContent.trim() && e.offsetParent && parseFloat(getComputedStyle(e).fontSize) < 13).length, h: [...row.querySelectorAll('select,button')].map(e => Math.round(e.getBoundingClientRect().height)) } });
      ok('the lesson and its list of voices fit at ' + vp.join('x'), !o.over && o.in && o.small === 0 && o.h.every(h => h >= 44) && p.errs.length === 0, o); await p.close() }
    ok('no page error', pn.errs.length === 0, pn.errs.slice(0, 2));
  }
  if (part === 'b' || part === 'c') {
    const fast = part === 'c', p = await open(b, NEW, GB, null, true), q = await open(b, NEW, GB, null, true);
    const opt = fast ? { pace: '4', wms: 400, t0: 0, secs: 240, track: true } : { pace: 'auto', wms: 400, t0: 0, secs: 345, track: true };
    await q.evaluate(o => { const W = __web; W.setView('web'); W.st.speed = o.pace; W.seek(o.t0); W.st.playing = true }, opt); const trq = []; for (let k = 0; k < opt.secs; k++) { await q.clock.runFor(1000); trq.push(await q.evaluate(() => +__web.st.t.toFixed(3))) }
    const r = await telling(p, opt), P = r.P, name = fast ? 'at four times the film\'s pace' : 'at Auto pace';
    const drift = Math.max(...r.tr.map((t, i) => Math.abs(t - trq[i])));
    ok(name + ': the film is at the same moment, second by second, with Voice on and with Voice off, to within one drawn frame: it does not wait for her', drift < .5 && r.t >= r.T - 1e-6, [drift, r.t]);
    const shape = P.map(S => S.map(s => s.kind).join(' ')), okShape = shape.every((x, i) => i === 0 ? /^n0( a1( a2)?)?$/.test(x) : /^s0( s)*( n2?)?( a1( a2)?)?$/.test(x));
    ok(name + ': each passage is, in order, her prior ending and the things since as done, then the now, then her next thens: ' + P.length + ' passages', okShape && P.length >= (fast ? 3 : 6), shape);
    const chain = P.slice(1).every((S, i) => S[0].k === Math.max(...P[i].map(s => s.k)) && /^Since then, /.test(S[0].txt));
    ok(name + ': each passage after the first opens on her prior ending, the last thing her passage before named, told as done', chain, P.slice(1).map(S => S[0].k));
    const passed = P.slice(1).every((S, i) => S[0].j > Math.max(...P[i].map(s => s.k))), betw = P.slice(1).map((S, i) => Math.round(S[0].at - P[i][P[i].length - 1].end));
    ok(name + ': some journey lies between her passages: the film has passed her prior ending, and the empty between is at least ' + r.gap / 1000 + ' seconds by the page\'s clock', passed && betw.every(x => x >= r.gap), betw);
    const S = r.S, behind = S.filter(s => s.kind[0] === 's').every(s => s.k < s.j), nowAt = S.filter(s => s.kind[0] === 'n').every(s => s.k === s.j), ahead = S.filter(s => s.kind[0] === 'a').every(s => s.k >= s.j), aheadStrict = S.filter(s => s.kind[0] === 'a' && s.k > s.j).length, aims = S.filter(s => s.kind[0] === 'a').length;
    ok(name + ': each sentence is made from the journey as it stands then: a thing told as done is behind it, the now is where it is, and a next then is the thing it is at or one ahead (' + aheadStrict + ' of ' + aims + ' ahead)', behind && nowAt && ahead, [behind, nowAt, ahead]);
    const told = new Map(); for (const s of S) { const k = r.tu[s.k]; if (!told.has(k)) told.set(k, []); told.get(k).push(s.kind) }
    const once = [...told.values()].every(a => a.filter(x => x !== 's0' && x !== 'n2').length === 1), again = S.filter(s => s.kind === 'n2').every(s => /^And now, again, /.test(s.txt));
    ok(name + ': a thing is told once in a telling; beyond that it is her prior ending told as done, or a move made again told as again', once && again, [...told.values()].filter(a => a.length > 1).length);
    const sinceMax = Math.max(...P.map(S => S.filter(s => s.kind[0] === 's').length)), order = P.every(S => S.every((s, i) => i === 0 || s.k > S[i - 1].k));
    ok(name + ': within a passage the things come in the journey\'s order, and what she did since then is at the most ' + r.cap + ' sentences', order && sinceMax <= r.cap, sinceMax);
    const whole = S.every(s => s.at != null && s.end != null), breaths = []; let c = 0; for (const s of S) { c += s.parts }
    ok(name + ': each sentence is said whole, in that voice, at 0.92 of the device\'s pace and at its own pitch', whole && S.every(s => s.voice === 'Google UK English Female' && s.rate === .92 && s.pitch === 1) && c === r.chunks.length, [S.length, c]);
    if (!fast) { ok('at Auto pace she tells each of the 25 things; the last passage has no next and tells the web taken down as her now', r.keys === r.all && r.all === 25 && /take this web down/.test(S[S.length - 1].txt) && S[S.length - 1].kind === 'n', [r.keys, S[S.length - 1].kind]);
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
    ok('with the film playing again she opens no passage while the journey brings no new thing (radii laid as before), and her next passage opens on her prior ending', quiet[0] === r.S.length && more.length > r.S.length && more[r.S.length][0] === 's0' && /^Since then, a rim thread: I tied on/.test(more[r.S.length][1]), [quiet, more.slice(r.S.length).map(x => x[0]).join(' ')]);
    await p.evaluate(() => { __web.seek(403.5) }); await p.clock.runFor(6000); const j = await p.evaluate(() => { const L = __web.vox.S.log; return [L[L.length - 1][0], L[L.length - 1][2], __speech.log.filter(e => e[0] === 'cancel').length] });
    ok('a jump in the film opens the telling anew: she stops, and her first sentence there is what she does now', (j[0] === 'n0' || j[0] === 'a1') && /same three moves|lap after lap/i.test(j[1]), j);
    ok('no page error', p.errs.length === 0, p.errs.slice(0, 2));
  }
  console.log(fails ? fails + ' FAILED' : 'all passed (' + part + ')'); await b.close(); process.exit(fails ? 1 : 0);
})();
