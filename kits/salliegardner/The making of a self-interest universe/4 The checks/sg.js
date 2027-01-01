// Strings seen: off, the picture is as in v13 (pixel for pixel); on, each radius as bright as its string, the now box says how many are at full,
// the storyboard's faces stay as they were, lesson thirteen turns it on with the ringing sound, and every view draws at every moment.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const crypto = require('crypto');
const NEW = process.env.ORB_URL || 'http://127.0.0.1:8765/index.html', OLD = process.env.ORB_OLD || 'http://127.0.0.1:8766/index.html';
let fails = 0; const ok = (name, cond, info) => { if (!cond) fails++; console.log((cond ? 'ok  ' : 'FAIL') + ' ' + name + (info !== undefined ? '  ' + JSON.stringify(info) : '')) };
const open = async (b, url, vp) => { const p = await b.newPage({ viewport: vp || { width: 1280, height: 800 } }); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto(url, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
  await p.evaluate(() => { __web.st.playing = false }); return p };
// a picture's size and a hash of its pixels, the last row and column left out (see offOn below)
const shot = (p, t, view) => p.evaluate(([t, view]) => { const W = __web; W.st.playing = false; if (view && W.st.view !== view) W.setView(view); W.seek(t); W.draw();
  const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width - 1, c.height - 1).data; let h = 2166136261; for (let i = 0; i < d.length; i++) { h ^= d[i]; h = Math.imul(h, 16777619) }
  return [c.width, c.height, (h >>> 0).toString(16)] }, [t, view]);
const h = s => crypto.createHash('sha1').update(s).digest('hex').slice(0, 12);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const pn = await open(b, NEW), po = await open(b, OLD);
  // ---- the switch
  const btn = await pn.evaluate(() => { const e = document.getElementById('sgx'), r = e.getBoundingClientRect(); return { pressed: e.getAttribute('aria-pressed'), text: e.textContent, title: e.title, h: Math.round(r.height), strings: __web.st.strings } });
  ok('the switch is there, off, 44 px tall, with its hint', btn.pressed === 'false' && btn.text === 'Strings' && btn.h >= 44 && /bright/.test(btn.title) && btn.strings === false, btn);
  // ---- off: pixel for pixel as v13
  const T = await pn.evaluate(() => { const s = __web.sim; return { c126: s.cross[126].t, c127: s.cross[127].t, c220: s.cross[220].t, c180: s.cross[180].t, st: s.stages.find(g => g.id === 'sticky').t, fin: __web.hld.S.fin, hit: s.prey[0].tHit, p0: s.pulses[0].t0, p1: s.pulses[0].t1, T: s.T, ghost: s.tGhost } });
  const times = [5, 100, 250, T.st + 1, T.c126 + .05, 500, T.c220 + .05, 640, T.fin - .3, T.fin + 1, (T.p0 + T.p1) / 2, 688, 700, T.T - .5];
  let same = 0, n = 0, diff = [];
  for (const view of ['web', 'follow', 'tog']) for (const t of times) { const a = await shot(pn, t, view), c = await shot(po, t, view); n++; if (a[0] === c[0] && a[1] === c[1] && a[2] === c[2]) same++; else diff.push([view, +t.toFixed(1), a[0] + 'x' + a[1], c[0] + 'x' + c[1]]) }
  ok('off: every picture is as in v13, pixel for pixel (the blended edge row aside)', same === n, [same, n, diff.slice(0, 4)]);
  // ---- on
  await pn.click('#sgx'); let s = await pn.evaluate(() => [__web.st.strings, document.getElementById('sgx').getAttribute('aria-pressed')]); ok('a press turns it on', s[0] === true && s[1] === 'true', s);
  // how many pixels differ, by more than two levels, between the switch off and on (the last row and column are left out: where the film area's
  // height is no whole number of pixels the edge row is blended, and settles over a few drawings whatever the switch says)
  const offOn = (t, view) => pn.evaluate(([t, view]) => { const W = __web, c = document.getElementById('cv'), x = c.getContext('2d'); W.st.playing = false; if (W.st.view !== view) W.setView(view);
    const one = on => { W.sg.on(on); W.seek(t); W.draw(); W.draw(); return x.getImageData(0, 0, c.width - 1, c.height - 1).data }; const a = one(false).slice(), d = one(true); let n = 0;
    for (let i = 0; i < d.length; i += 4) if (Math.abs(a[i] - d[i]) > 2 || Math.abs(a[i + 1] - d[i + 1]) > 2 || Math.abs(a[i + 2] - d[i + 2]) > 2) n++; return n }, [t, view]);
  { const d = [await offOn(100, 'web'), await offOn(250, 'web'), await offOn(100, 'follow')]; ok('before the sticky spiral nothing changes', d.every(x => x === 0), d) }
  { const d = [await offOn(T.c126 + .05, 'web'), await offOn(T.c126 + .05, 'follow'), await offOn(T.c126 + .05, 'tog')]; ok('with the nows the picture changes', d.every(x => x > 300), d) }
  const full = await pn.evaluate(([a, c]) => [__web.sg.full(a + .05), __web.sg.full(c + .05), __web.sg.veil(a), __web.sg.veil(0)], [T.c126, T.c127]);
  ok('now 126: 14 strings at full; now 127: 1', full[0] === '14 strings at full' && full[1] === '1 string at full' && full[2] === 1 && full[3] === 0, full);
  await pn.evaluate(() => { __web.setView('web'); document.getElementById('nbx').getAttribute('aria-pressed') === 'true' || document.getElementById('nbx').click() });
  await shot(pn, T.c126 + .05, 'web'); let nb = await pn.evaluate(() => document.getElementById('nbst').textContent); ok('the now box says so', /Sticky spiral · 14 strings at full/.test(nb), nb);
  await pn.evaluate(() => __web.sg.on(false)); await shot(pn, T.c126 + .05, 'web'); nb = await pn.evaluate(() => document.getElementById('nbst').textContent); ok('and not with the switch off', nb === 'Sticky spiral', nb);
  await pn.evaluate(() => __web.sg.on(true));
  // what is drawn is the ringing state: radii lit = radii in the state
  const st = await pn.evaluate(t => { const S = __web.hld.state(t), o = {}; for (const [k, v] of S) o[k] = [v[0], +v[1].toFixed(3)]; return o }, T.c220 + .05);
  ok('at the waist the far side with 440 is the now itself, at full', st.f && st.f[0] === 220 && st.f[1] === 1, st.f);
  const w = await pn.evaluate(t => { const S = __web.hld.state(t), o = []; for (const [k, v] of S) o.push(k[0]); return o.sort().join('') }, (T.p0 + T.p1) / 2);
  ok('with the web at work: the fly and its tremor are in the state, and the picture changes', /p/.test(w) && /y/.test(w) && (await offOn((T.p0 + T.p1) / 2, 'web')) > 300, w);
  ok('the resting web: nothing lit, radii dim', (await pn.evaluate(t => __web.hld.state(t).size, T.hit - 2)) === 0 && (await offOn(T.hit - 2, 'web')) > 300);
  // ---- every view, every moment
  const scan = await pn.evaluate(() => { const W = __web, s = W.sim, bad = []; let n = 0; W.st.playing = false;
    for (const v of ['web', 'follow', 'tog', 'scr']) { W.setView(v); for (let t = 0; t <= s.T; t += s.T / 260) { try { W.seek(t); W.draw(); n++ } catch (e) { bad.push([v, t.toFixed(1), String(e)]) } } }
    W.setView('web'); for (let t = s.stages[6].t; t <= s.T; t += .05) { try { W.seek(t); W.draw(); n++ } catch (e) { bad.push(['work', t.toFixed(2), String(e)]) } } return { n, bad: bad.slice(0, 4) } });
  ok('on: every view draws at every moment', scan.bad.length === 0 && scan.n > 1900, scan);
  // ---- a frame's cost
  const cost = await pn.evaluate(t => { const W = __web; W.setView('web'); W.seek(t); const time = on => { W.sg.on(on); const a = performance.now(); for (let i = 0; i < 60; i++)W.draw(); return (performance.now() - a) / 60 }; return [time(false), time(true)].map(x => +x.toFixed(2)) }, T.c220);
  ok('a frame with strings costs little more', cost[1] < cost[0] + 3, cost);
  // ---- the storyboard's faces are the same with the switch on
  const faces = async p => { await p.evaluate(() => __web.setView('board')); await p.waitForTimeout(400); return p.evaluate(() => [...document.querySelectorAll('#board canvas')].map(c => c.toDataURL().length + ':' + c.toDataURL().slice(-64))) };
  await pn.evaluate(() => __web.sg.on(true)); const fa = await faces(pn), fo = await faces(po);
  ok('the storyboard faces are as in v13 with Strings on', fa.length === 20 && fa.join() === fo.join(), [fa.length, fa.filter((x, i) => x !== fo[i]).length]);
  ok('and the switch is still on after the faces are drawn', await pn.evaluate(() => __web.st.strings) === true);
  // ---- lesson thirteen
  await pn.evaluate(() => { __web.sg.on(false); __web.setView('lessons') }); await pn.waitForTimeout(200);
  const l13 = await pn.evaluate(() => { const li = document.querySelector('#less ol>li:nth-child(13)'); return { see: /Press Strings/.test(li.textContent), btn: li.querySelector('button').textContent } });
  await pn.click('#less ol>li:nth-child(13) button'); await pn.waitForTimeout(500);
  s = await pn.evaluate(() => ({ strings: __web.st.strings, pressed: document.getElementById('sgx').getAttribute('aria-pressed'), snd: document.getElementById('snd').textContent, view: __web.st.view, playing: __web.st.playing, t: __web.st.t }));
  ok('lesson thirteen: strings on, ringing sound, the web, playing from the first stitch', l13.see && /Hear and see/.test(l13.btn) && s.strings && s.pressed === 'true' && s.snd === 'Sound: ringing' && s.view === 'web' && s.playing && s.t > 319.2 && s.t < 330, [l13, s]);
  await pn.evaluate(() => { __web.st.playing = false; __web.snd.set(0) });
  // ---- lessons and sources: no overflow, the new lines are there
  for (const [vw, vh] of [[1100, 800], [720, 900], [400, 800]]) { await pn.setViewportSize({ width: vw, height: vh }); await pn.waitForTimeout(150);
    for (const v of ['lessons', 'sources']) { await pn.evaluate(v => __web.setView(v), v); await pn.waitForTimeout(120);
      const r = await pn.evaluate(v => { const e = document.getElementById(v === 'lessons' ? 'less' : 'srcs'); return { ovf: e.scrollWidth > e.clientWidth + 1, doc: document.documentElement.scrollWidth, w: innerWidth, dt: [...document.querySelectorAll('#srcs dt')].some(d => d.textContent === 'Strings seen') } }, v);
      ok(vw + ' ' + v + ': no overflow', !r.ovf && r.doc <= r.w && r.dt, r) } }
  // ---- the chip's place: on the film, clear of the Sound chip, the story box, the Story button, Next and the script, at every size, and the footer as in v13
  const sizes = [[1440, 900], [1280, 800], [1200, 657], [1100, 800], [1024, 768], [900, 600], [820, 800], [768, 1024], [720, 900], [640, 800], [600, 800], [480, 800], [414, 896], [400, 800], [390, 664], [375, 700], [360, 740], [360, 640], [340, 700], [740, 380]];
  const lay = (p, sg) => p.evaluate(sg => { const R = id => { const e = document.getElementById(id); if (!e || e.hidden || !e.offsetParent) return null; const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] };
      const f = document.querySelector('footer').getBoundingClientRect(), c = document.getElementById('cv').getBoundingClientRect(); __web.draw();
      return { foot: Math.round(f.height), cv: [Math.round(c.left), Math.round(c.top), Math.round(c.width), Math.round(c.height)], sgx: sg ? R('sgx') : null, snd: R('snd'), sty: R('sty'), styo: R('styo'), tgn: R('tgn'), scp: R('scp'), doc: document.documentElement.scrollWidth } }, sg);
  const hit = (a, c) => a && c && a[0] < c[0] + c[2] && c[0] < a[0] + a[2] && a[1] < c[1] + c[3] && c[1] < a[1] + a[3];
  const probs = []; let seen = 0, hidden = 0, cases = 0, footSame = 0, sndSame = 0;
  for (const [w, hh] of sizes) { await pn.setViewportSize({ width: w, height: hh }); await po.setViewportSize({ width: w, height: hh });
    for (const view of ['web', 'follow', 'tog', 'scr']) for (const story of [true, false]) for (const snd of [0, 1]) {
      const set = ([view, story, snd]) => { const W = __web; W.setView(view); const so = document.getElementById('styo'), sc = document.getElementById('styc'); if (story && !W.st.story && so) so.click(); if (!story && W.st.story && sc) sc.click(); W.seek(400); W.st.playing = false; W.draw() };
      await pn.evaluate(set, [view, story, snd]); await po.evaluate(set, [view, story, snd]); await pn.evaluate(snd => { document.getElementById('snd').textContent = snd ? 'Sound: stitches' : 'Sound' }, snd);
      await pn.waitForTimeout(60); const a = await lay(pn, true), c = await lay(po, false); cases++; const tag = w + 'x' + hh + ' ' + view + (story ? ' story' : '') + (snd ? ' long' : '');
      if (a.foot === c.foot && a.cv.join() === c.cv.join()) footSame++; else probs.push(tag + ': footer or film area differs from v13 ' + [c.foot, a.foot, c.cv, a.cv]);
      if (!snd) { if (String(a.snd) === String(c.snd)) sndSame++; else probs.push(tag + ': the Sound chip moved ' + [c.snd, a.snd]) }
      if (a.doc > w) probs.push(tag + ': page wider than the window');
      if (!a.sgx) { hidden++; if (a.cv[3] >= 124 && view !== 'tog' && view !== 'scr') probs.push(tag + ': chip hidden on a film area ' + a.cv[3] + ' px tall'); continue } seen++;
      const g = a.sgx; if (g[3] < 44) probs.push(tag + ': chip under 44 px');
      if (g[0] < a.cv[0] || g[1] < a.cv[1] || g[0] + g[2] > a.cv[0] + a.cv[2] + .5 || g[1] + g[3] > a.cv[1] + a.cv[3] + .5) probs.push(tag + ': chip outside the film ' + g + ' in ' + a.cv);
      for (const k of ['snd', 'sty', 'styo', 'tgn', 'scp']) if (hit(g, a[k])) probs.push(tag + ': chip on ' + k + ' ' + g + ' / ' + a[k]);
    } }
  await pn.evaluate(() => { document.getElementById('snd').textContent = 'Sound' });
  await pn.evaluate(() => { const W = __web; W.setView('web'); if (!W.st.story) document.getElementById('styo').click() });
  ok('the footer and the film area are as in v13 in all ' + cases + ' cases', footSame === cases, footSame);
  ok('the Sound chip is where it was', sndSame === cases / 2, [sndSame, cases / 2]);
  ok('the Strings chip is on the film and clear of the other chips and boxes (seen in ' + seen + ' cases, hidden in ' + hidden + ')', probs.length === 0, probs.slice(0, 8));
  console.log('page errors:', JSON.stringify(pn.errs.slice(0, 3)));
  ok('no page errors', pn.errs.length === 0);
  console.log(fails ? fails + ' FAILED' : 'all passed'); await b.close();
})();
