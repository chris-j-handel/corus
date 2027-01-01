// A now's six on the web: off, every picture is as in v14; on, the marks are the sheet's six at the film's crossings, hollow until laid,
// with what the lesson counts recounted from the page itself; a touch shows a thread's six; the now box keeps its shape at every size.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const NEW = process.env.ORB_URL || 'http://127.0.0.1:8765/index.html', OLD = process.env.ORB_OLD || 'http://127.0.0.1:8766/index.html';
let fails = 0; const ok = (name, cond, info) => { if (!cond) fails++; console.log((cond ? 'ok  ' : 'FAIL') + ' ' + name + (info !== undefined ? '  ' + JSON.stringify(info) : '')) };
const open = async (b, url, vp) => { const p = await b.newPage({ viewport: vp || { width: 1280, height: 800 } }); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto(url, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
  await p.evaluate(() => { __web.st.playing = false }); return p };
// a picture's size and a hash of its pixels, the last row and column left out (the film area's blended edge row)
const shot = (p, t, view) => p.evaluate(([t, view]) => { const W = __web; W.st.playing = false; if (view && W.st.view !== view) W.setView(view); W.seek(t); W.draw();
  const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width - 1, c.height - 1).data; let h = 2166136261; for (let i = 0; i < d.length; i++) { h ^= d[i]; h = Math.imul(h, 16777619) }
  return [c.width, c.height, (h >>> 0).toString(16)] }, [t, view]);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const pn = await open(b, NEW), po = await open(b, OLD);
  const T = await pn.evaluate(() => { const s = __web.sim, c = n => s.cross[n].t + .05; return { n13: c(13), n100: c(100), n205: c(205), n220: c(220), n300: c(300), st: s.stages.find(g => g.id === 'sticky').t, hit: s.prey[0].tHit, T: s.T } });
  // ---- the switch
  const btn = await pn.evaluate(() => { __web.draw(); const e = document.getElementById('sxx'), y = document.getElementById('sxy'), r = e.getBoundingClientRect(), h = document.getElementById('nbh2'), hr = h.getBoundingClientRect(), nb = document.getElementById('nb').getBoundingClientRect();
    const rg = document.createRange(); rg.selectNodeContents(h); const tr = rg.getBoundingClientRect(), cx = r.left + r.width / 2, at = (x, yy) => { const q = document.elementFromPoint(x, yy); return q && q.id };
    return { pressed: e.getAttribute('aria-pressed'), text: e.innerText.trim(), title: e.title, h: Math.round(r.height), inRow: r.top >= hr.top - 1 && r.bottom <= hr.bottom + 1, rightIn: Math.round(nb.right - r.right), clearOfHeading: Math.round(r.left - tr.right), hitTop: at(cx, r.top - 8), hitBottom: at(cx, r.bottom + 14), hitLeft: at(r.left - 5, r.top + 10), tall: Math.round(Math.min(r.top - nb.top, 9) + r.height + 15), narrowOne: getComputedStyle(y).display, six: __web.st.six } });
  ok('the switch is in the now box beside its heading, off, with a touch area 44 px tall', btn.pressed === 'false' && btn.text === 'Six on the web' && btn.h === 20 && btn.inRow && btn.rightIn >= 8 && btn.clearOfHeading >= 8 && btn.hitTop === 'sxx' && btn.hitBottom === 'sxx' && btn.hitLeft === 'sxx' && btn.tall >= 44 && btn.narrowOne === 'none' && btn.six === false && /six numbers/.test(btn.title), btn);
  { const r = await pn.evaluate(() => { const W = __web; W.seek(W.sim.cross[440].t + .05); W.draw(); const h = document.getElementById('nbh2'), rg = document.createRange(); rg.selectNodeContents(h); const a = rg.getBoundingClientRect(), b = document.getElementById('sxx').getBoundingClientRect(); return [h.textContent, Math.round(b.left - a.right)] }); ok('its widest heading stays clear of it', r[1] >= 8, r) }
  // ---- off: as v14
  const times = [5, 100, T.st + 1, T.n100, T.n205, T.n220, T.n300, 640, 670.2, 688, 700];
  await pn.evaluate(() => { if (__web.pri && __web.pri.off) __web.pri.off(true) });   // her marks left out: the pictures are held against a version that has none
  let same = 0, n = 0, diff = [];
  for (const view of ['web', 'follow', 'tog']) for (const t of times) { const a = await shot(pn, t, view), c = await shot(po, t, view); n++; if (a.join() === c.join()) same++; else diff.push([view, +t.toFixed(1), a, c]) }
  ok('off: every picture is as in v14, pixel for pixel (the blended edge row aside)', same === n, [same, n, diff.slice(0, 3)]);
  await pn.evaluate(() => { if (__web.pri && __web.pri.off) __web.pri.off(false) });
  // ---- on: the six are the sheet's, at the film's crossings
  await pn.evaluate(() => __web.setView('web')); await pn.click('#sxx');
  let s = await pn.evaluate(() => [__web.st.six, document.getElementById('sxx').getAttribute('aria-pressed')]); ok('a press turns it on', s[0] === true && s[1] === 'true', s);
  const at = t => pn.evaluate(t => { const r = __web.six.at(t); return r && { no: r.no, six: r.six.map(q => [q.k, q.c.no, q.laid ? 1 : 0, q.same ? 1 : 0]) } }, t);
  let a = await at(T.n300); ok('now 300: 298 and 299 laid, 301 and 302 to come, far sides 140 and 60 laid', a && a.no === 300 && JSON.stringify(a.six) === JSON.stringify([[0, 298, 1, 0], [1, 299, 1, 0], [2, 301, 0, 0], [3, 302, 0, 0], [4, 140, 1, 0], [5, 60, 1, 0]]), a);
  a = await at(T.n100); ok('now 100: the far side with 440 is 340, to come; the far side with 120 is 20, laid', a && a.six.some(q => q[0] === 4 && q[1] === 340 && !q[2]) && a.six.some(q => q[0] === 5 && q[1] === 20 && q[2]), a && a.six);
  a = await at(T.n13); ok('now 13: the far side with 440, 427, is on her own radius', a && a.six.some(q => q[0] === 4 && q[1] === 427 && q[3] === 1), a && a.six);
  a = await at(T.n220); ok('now 220: the far side with 440 is the now itself', a && a.six.some(q => q[0] === 4 && q[1] === 220 && q[3] === 0), a && a.six);
  ok('before the sticky spiral, and with the web at rest, there are none', (await at(100)) === null && (await at(T.hit - 2)) === null);
  // ---- what the lesson counts, recounted from the page
  const cnt = await pn.evaluate(() => { const W = __web, s = W.sim, laid = [], sameAt = [], own = {}; for (let n = 0; n <= 440; n++) { const r = W.six.at(n === 0 ? s.cross[1].t - .01 : s.cross[n].t + (n < 440 ? Math.min(.05, (s.cross[n + 1].t - s.cross[n].t) / 2) : .05));   // now 0 lasts until the first stitch is tied if (!r || r.no !== n) return { bad: n, got: r && r.no };
      laid.push(r.six.filter(q => q.laid && q.c.no !== n).length); if (r.six.some(q => q.k === 4 && q.same)) sameAt.push(n); const k = r.six.length + ':' + r.six.filter(q => q.c.no % 2 === n % 2).length; own[k] = (own[k] || 0) + 1 }
    const runs = []; let a = 0; for (let n = 1; n <= 441; n++)if (n === 441 || laid[n] !== laid[a]) { runs.push([a, n - 1, laid[a]]); a = n } return { runs, same: sameAt.length, sameAt, own } });
  ok('laid: two from 2 to 60, three from 61 to 220, four from 221', JSON.stringify(cnt.runs) === JSON.stringify([[0, 0, 0], [1, 1, 1], [2, 60, 2], [61, 220, 3], [221, 440, 4]]), cnt.runs || cnt);
  ok('the far side with 440 on her own radius at 28 nows: each 13th from 64 to 376 but 220, with 13, 35, 405 and 427', cnt.same === 28 && cnt.sameAt.join() === [13, 35].concat([...Array(25)].map((_, i) => 64 + 13 * i).filter(x => x !== 220), [405, 427]).join(), cnt.sameAt);
  ok('four of the six are of the now\'s own kind at each now that has all six', cnt.own['6:4'] === 437 && Object.keys(cnt.own).length === 3, cnt.own);
  // ---- the picture
  const offOn = (t, view) => pn.evaluate(([t, view]) => { const W = __web, c = document.getElementById('cv'), x = c.getContext('2d'); W.st.playing = false; if (W.st.view !== view) W.setView(view);
    const one = on => { W.six.on(on); W.seek(t); W.draw(); W.draw(); return x.getImageData(0, 0, c.width - 1, c.height - 1).data }; const a = one(false).slice(), d = one(true); let n = 0;
    for (let i = 0; i < d.length; i += 4) if (Math.abs(a[i] - d[i]) > 2 || Math.abs(a[i + 1] - d[i + 1]) > 2 || Math.abs(a[i + 2] - d[i + 2]) > 2) n++; return n }, [t, view]);
  { const d = [await offOn(T.n300, 'web'), await offOn(T.n300, 'follow'), await offOn(T.n300, 'tog'), await offOn(T.n300, 'scr')]; ok('with the nows the marks are drawn, in each view of the web', d.every(x => x > 60), d) }
  { const d = [await offOn(100, 'web'), await offOn(T.hit - 2, 'web'), await offOn(T.T - .5, 'web')]; ok('before the nows, at rest and at the end nothing is drawn', d.every(x => x === 0), d) }
  await pn.evaluate(() => { __web.setView('web'); document.getElementById('nbx').click() }); { const d = await offOn(T.n300, 'web'); ok('with the now box off nothing is drawn', d === 0, d) } await pn.evaluate(() => document.getElementById('nbx').click());
  // ---- what is drawn where: at each now, in the whole web, each mark is on the picture and each far side's number is by its ring; in the close-up a far side off the picture has its number on its line, at the edge
  const seenAll = await pn.evaluate(() => { const W = __web, s = W.sim, c = document.getElementById('cv'), cw = c.clientWidth, ch = c.clientHeight, out = { web: { n: 0, off: 0, far: 0, lab: 0 }, follow: { n: 0, outs: 0, bad: [], labOff: 0, under: 0 } }, cr = c.getBoundingClientRect(), sb = document.getElementById('sty'), s0 = Math.max(100, Math.min(230, Math.min(cw, ch) * .28));
    const under = (x, y) => { if (x > 12 && x < 12 + s0 && y > ch - s0 - 12 && y < ch - 12) return true; if (sb && !sb.hidden && sb.offsetParent) { const r = sb.getBoundingClientRect(); if (x > r.left - cr.left && x < r.right - cr.left && y > r.top - cr.top && y < r.bottom - cr.top) return true } return false }; W.st.playing = false; W.six.on(true);
    for (const v of ['web', 'follow']) { W.setView(v); for (let n = 0; n <= 440; n++) { W.seek(n === 0 ? s.cross[1].t - .01 : s.cross[n].t + (n < 440 ? Math.min(.05, (s.cross[n + 1].t - s.cross[n].t) / 2) : .05)); W.draw(); const S = W.six.seen(); if (!S || S.no !== n) { out[v].bad = (out[v].bad || []).concat([[n, 'none']]); continue } out[v].n++;
        for (const m of S.marks) { const on = m.x >= 0 && m.x <= cw && m.y >= 0 && m.y <= ch;
          if (v === 'web') { if (!on) out.web.off++; if (m.lx != null) { out.web.far++; if (Math.hypot(m.lx - m.x, m.ly - m.y) > m.r + 30 || m.out) out.web.lab++ } }
          else if (m.lx != null) { if (m.lx < 0 || m.lx > cw || m.ly < 0 || m.ly > ch) out.follow.labOff++; if (under(m.lx, m.ly)) out.follow.under++;
            if (m.out) { out.follow.outs++; const ex = m.x - S.x0, ey = m.y - S.y0, L = Math.hypot(ex, ey) || 1, d = Math.abs((m.lx - S.x0) * ey - (m.ly - S.y0) * ex) / L; if (d > 1 && out.follow.bad.length < 5) out.follow.bad.push([n, m.no, +d.toFixed(1)]) } } } } }
    W.setView('web'); return out });
  ok('whole web: at each now each mark is on the picture and each far side\'s number is by its ring', seenAll.web.n === 441 && seenAll.web.off === 0 && seenAll.web.lab === 0 && seenAll.web.far > 800, seenAll.web);
  ok('close-up: a far side off the picture has its number on its line, inside the picture and clear of her story and the small whole web', seenAll.follow.n === 441 && seenAll.follow.outs > 100 && seenAll.follow.bad.length === 0 && seenAll.follow.labOff === 0 && seenAll.follow.under === 0, seenAll.follow);
  // ---- a touch on the whole web shows that thread's six, all laid
  await pn.evaluate(() => { const W = __web; W.six.on(true); W.setView('web'); W.seek(700); W.draw() });
  const pt = await pn.evaluate(() => { const c = __web.sim.cross[137], th = c.th, cam = __web.cam(), r = document.getElementById('cv').getBoundingClientRect(), x = th.a[0] + (th.b[0] - th.a[0]) * .8, y = th.a[1] + (th.b[1] - th.a[1]) * .8; return [r.left + cam.ox + x * cam.sc, r.top + cam.oy + y * cam.sc] });
  await pn.mouse.click(pt[0], pt[1]); await pn.waitForTimeout(150); a = await at(700);
  ok('a touch at 137: its six, each laid', a && a.no === 137 && a.six.length === 6 && a.six.every(q => q[2] === 1) && a.six.map(q => q[1]).join() === '135,136,138,139,303,103', a);
  await pn.mouse.click(pt[0], pt[1]); await pn.waitForTimeout(100); ok('touching again lets it go', (await at(700)) === null);
  // ---- every view, every moment, with both new switches on
  const scan = await pn.evaluate(() => { const W = __web, s = W.sim, bad = []; let n = 0; W.st.playing = false; W.six.on(true); W.sg.on(true);
    for (const v of ['web', 'follow', 'tog', 'scr']) { W.setView(v); for (let t = 0; t <= s.T; t += s.T / 260) { try { W.seek(t); W.draw(); n++ } catch (e) { bad.push([v, t.toFixed(1), String(e)]) } } }
    W.setView('web'); W.sg.on(false); return { n, bad: bad.slice(0, 4) } });
  ok('on: every view draws at every moment', scan.bad.length === 0 && scan.n > 1000, scan);
  // ---- the storyboard's faces are as they are with the switch off, and a drawing costs about what it did
  { const faces = async () => { await pn.evaluate(() => __web.setView('board')); await pn.waitForTimeout(400); return pn.evaluate(() => [...document.querySelectorAll('#board canvas')].map(c => c.toDataURL().slice(-80)).join()) };
    await pn.evaluate(() => __web.six.on(true)); const f1 = await faces(); await pn.evaluate(() => __web.six.on(false)); const f0 = await faces(); ok('the storyboard faces are the same with Six on', f1 === f0 && f1.length > 800);
    const cost = await pn.evaluate(() => { const W = __web, s = W.sim; W.setView('web'); W.st.playing = false; const one = on => { W.six.on(on); const t0 = performance.now(); for (let i = 0; i < 240; i++) { W.seek(s.cross[20 + i].t + .03); W.draw() } return (performance.now() - t0) / 240 }, run = v => Math.min(one(v), one(v), one(v)); run(false); const a = run(false), b = run(true), c = run(false); W.six.on(false); return [+a.toFixed(2), +b.toFixed(2), +c.toFixed(2)] });
    ok('a drawing with Six on costs within 1 ms of one without (ms: off, on, off)', cost[1] < Math.max(cost[0], cost[2]) + 1, cost) }
  // ---- lesson fourteen
  await pn.evaluate(() => { __web.six.on(false); document.getElementById('nbx').getAttribute('aria-pressed') === 'true' && document.getElementById('nbx').click(); __web.setView('lessons') }); await pn.waitForTimeout(200);
  const l14 = await pn.evaluate(() => { const lis = document.querySelectorAll('#less ol>li'), li = lis[13]; return { n: lis.length, h3: li && li.querySelector('h3').textContent, btn: li && li.querySelector('button').textContent, last: document.querySelector('#less>div>p:last-child').textContent.slice(-520) } });
  await pn.click('#less ol>li:nth-child(14) button'); await pn.waitForTimeout(400);
  s = await pn.evaluate(() => ({ six: __web.st.six, pressed: document.getElementById('sxx').getAttribute('aria-pressed'), nb: __web.st.nowbox, view: __web.st.view, playing: __web.st.playing, now: __web.sim.nowAt(__web.st.t).n, strings: __web.st.strings }));
  ok('lesson fourteen: the six on, the now box open, the web, waiting at now 205', l14.n === +(process.env.ORB_LESSONS||17) && /six, on the web/.test(l14.h3) && /by the waist/.test(l14.btn) && /of the six, of her track by move and of the two cues/.test(l14.last) && s.six && s.pressed === 'true' && s.nb && s.view === 'web' && !s.playing && s.now === 205 && !s.strings, [l14, s]);
  await pn.click('#nbf'); await pn.waitForTimeout(150); ok('the now box\'s arrow steps to 206 with its six', (await at(await pn.evaluate(() => __web.st.t))).no === 206);
  // ---- lessons and sources: the new lines, no overflow; the script has its line
  for (const [vw, vh] of [[1100, 800], [720, 900], [400, 800]]) { await pn.setViewportSize({ width: vw, height: vh }); await pn.waitForTimeout(150);
    for (const v of ['lessons', 'sources']) { await pn.evaluate(v => __web.setView(v), v); await pn.waitForTimeout(120);
      const r = await pn.evaluate(v => { const e = document.getElementById(v === 'lessons' ? 'less' : 'srcs'); return { ovf: e.scrollWidth > e.clientWidth + 1, doc: document.documentElement.scrollWidth, w: innerWidth, dt: [...document.querySelectorAll('#srcs dt')].some(d => d.textContent === 'The six on the web'), small: [...e.querySelectorAll('*')].filter(x => x.children.length === 0 && x.textContent.trim() && parseFloat(getComputedStyle(x).fontSize) < 13).length } }, v);
      ok(vw + ' ' + v + ': no overflow, nothing under 13 px', !r.ovf && r.doc <= r.w && r.dt && r.small === 0, r) } }
  await pn.setViewportSize({ width: 1280, height: 800 }); await pn.evaluate(() => __web.setView('scr')); await pn.waitForTimeout(300);
  const scr = await pn.evaluate(() => { const rows = [...document.querySelectorAll('#scl li')]; return { n: rows.length, l14: rows.filter(r => /Lesson 14/.test(r.textContent)).map(r => r.textContent.slice(0, 60)) } });
  ok('the script has lesson fourteen at its moment', scr.n === +(process.env.ORB_ROWS||527) && scr.l14.length === 1, scr);
  // ---- nothing moves: at each size the footer, the film area, the now box (its place, size and inner height), Strings, Sound and her story are as in v14; the switch is in the now box
  const sizes = [[1440, 900], [1280, 800], [1200, 657], [1100, 800], [1024, 768], [1000, 700], [900, 600], [820, 800], [768, 1024], [720, 900], [699, 800], [640, 800], [600, 800], [480, 800], [414, 896], [400, 800], [390, 664], [375, 700], [360, 740], [360, 640], [340, 700], [320, 640], [740, 380]];
  const lay = p => p.evaluate(() => { __web.draw(); const R = id => { const e = document.getElementById(id); if (!e || e.hidden || !e.offsetParent) return null; const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] };
    const f = document.querySelector('footer').getBoundingClientRect(), nb = document.getElementById('nb'), rows = [...nb.querySelectorAll('#nbr .r,#nbt .r')].filter(e => !e.hidden && e.offsetParent).map(e => Math.round(e.getBoundingClientRect().top));
    const hit = id => { const e = document.getElementById(id); if (!e || !e.offsetParent) return null; const r = e.getBoundingClientRect(), nr = nb.getBoundingClientRect(); let top = r.top, bot = r.bottom; const cx = r.left + r.width / 2;
      while (top > nr.top && document.elementFromPoint(cx, top - 1) === e) top--; while (bot < nr.bottom && document.elementFromPoint(cx, bot) === e) bot++; return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height), Math.round(bot - top)] };
    const room = side => ['npri', 'e8'].reduce((sum, id) => { const e = document.getElementById(id); if (!e || !e.offsetParent || !rows.length) return sum; const r = e.getBoundingClientRect(); return sum + ((r.top < rows[0]) === (side === 'above') ? Math.round(r.height) + 6 : 0) }, 0);   // her next in words and her eight legs: the room each takes above the rows, and below them
    return { above: room('above'), below: room('below'), foot: Math.round(f.height), cv: R('cv'), nb: R('nb'), nbScroll: nb.scrollHeight, rows, sgx: R('sgx'), snd: R('snd'), sty: R('sty'), sxx: hit('sxx'), sxy: hit('sxy'), arrows: [R('nbb'), R('nbf')], st: document.getElementById('nbst').textContent, doc: document.documentElement.scrollWidth } });
  const hits = (a, c) => a && c && a[0] < c[0] + c[2] && c[0] < a[0] + a[2] && a[1] < c[1] + c[3] && c[1] < a[1] + a[3];
  const probs = []; let cases = 0, sameV = 0, wide = 0, narrow = 0;
  for (const [w, hh] of sizes) { await pn.setViewportSize({ width: w, height: hh }); await po.setViewportSize({ width: w, height: hh });
    for (const view of ['web', 'tog']) for (const strings of [false, true]) for (const now of [126, 440]) {
      const set = ([view, strings, now]) => { const W = __web; W.setView(view); if (document.getElementById('nbx').getAttribute('aria-pressed') !== 'true') document.getElementById('nbx').click(); W.sg.on(strings); W.seek(W.sim.cross[now].t + .05); W.st.playing = false; W.draw(); document.getElementById('nb').scrollTop = 0 };
      await pn.evaluate(set, [view, strings, now]); await po.evaluate(set, [view, strings, now]); await pn.waitForTimeout(30);
      const a = await lay(pn), c = await lay(po); cases++; const tag = w + 'x' + hh + ' ' + view + (strings ? ' strings' : '') + ' now ' + now;
      if (a.foot === c.foot && String(a.cv) === String(c.cv) && String(a.nb) === String(c.nb) && (a.nbScroll - a.above - a.below >= c.nbScroll - c.above - c.below && a.nbScroll - a.above - a.below <= c.nbScroll - c.above - c.below + 110) && a.rows.length === c.rows.length && a.rows.every((y, i) => Math.abs((y - a.rows[0]) - (c.rows[i] - c.rows[0])) <= 1) && (!a.rows.length || Math.abs((a.rows[0] - a.above) - (c.rows[0] - c.above)) <= 2) && String(a.sgx) === String(c.sgx) && String(a.snd) === String(c.snd) && String(a.sty) === String(c.sty) && String(a.arrows) === String(c.arrows)) sameV++;
      else probs.push(tag + ': differs from v14 ' + JSON.stringify([c.foot, a.foot, c.cv, a.cv, c.nb, a.nb, c.nbScroll, a.nbScroll, c.arrows, a.arrows, c.st, a.st]));
      if (a.doc > w) probs.push(tag + ': overflow');
      const sw = w >= 700 ? a.sxx : a.sxy, other = w >= 700 ? a.sxy : a.sxx; if (w >= 700) wide++; else narrow++;
      if (other) probs.push(tag + ': both switches show');
      if (!sw) { probs.push(tag + ': no switch'); continue }
      if (sw[0] < a.nb[0] || sw[0] + sw[2] > a.nb[0] + a.nb[2]) probs.push(tag + ': switch outside the now box ' + sw + ' | ' + a.nb);
      if (sw[4] < 44 || (w < 700 && sw[2] < 44)) probs.push(tag + ': touch area under 44 px ' + sw);
      for (const k of a.arrows) if (hits(sw, k)) probs.push(tag + ': switch over an arrow') }
  }
  await pn.evaluate(() => __web.sg.on(false));
  ok('the footer, the film area, the now box and its rows, the arrows, Strings, Sound and her story are as in v14 in all ' + cases + ' cases', sameV === cases, sameV);
  ok('the switch is in the now box with a 44 px touch area (beside the heading in ' + wide + ' cases, by the arrows in ' + narrow + ')', probs.length === 0, [probs.length, probs.filter(x => /differs/.test(x)).slice(0, 6), probs.filter(x => !/differs/.test(x)).slice(0, 6)]);
  console.log('page errors:', JSON.stringify(pn.errs.slice(0, 3))); ok('no page errors', pn.errs.length === 0);
  console.log(fails ? fails + ' FAILED' : 'all passed'); await b.close();
})();
