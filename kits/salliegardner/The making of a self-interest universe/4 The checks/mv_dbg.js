// Her track by move: with Track on any of its three earlier choices every picture is as in v15 and the footer keeps its shape; By move sorts
// each named move into along, between and around as measured from the page's own path, draws the lap of line being laid, and keeps the key by her.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const NEW = process.env.ORB_URL || 'http://127.0.0.1:8765/index.html', OLD = process.env.ORB_OLD || 'http://127.0.0.1:8766/index.html';
let fails = 0; const ok = (name, cond, info) => { if (!cond) fails++; console.log((cond ? 'ok  ' : 'FAIL') + ' ' + name + (info !== undefined ? '  ' + JSON.stringify(info) : '')) };
const open = async (b, url, vp) => { const p = await b.newPage({ viewport: vp || { width: 1280, height: 800 } }); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto(url, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
  await p.evaluate(() => { __web.st.playing = false }); return p };
const shot = (p, t, view, trk) => p.evaluate(([t, view, trk]) => { const W = __web; W.st.playing = false; if (view && W.st.view !== view) W.setView(view); W.st.track = trk; document.getElementById('trk').value = trk; W.seek(t); W.draw();
  const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width - 1, c.height - 1).data; let h = 2166136261; for (let i = 0; i < d.length; i++) { h ^= d[i]; h = Math.imul(h, 16777619) }
  return [c.width, c.height, (h >>> 0).toString(16)] }, [t, view, trk]);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const pn = await open(b, NEW), po = await open(b, OLD);
  // ---- the choice
  const sel = p => p.evaluate(() => { const e = document.getElementById('trk'), r = e.getBoundingClientRect(); return { opts: [...e.options].map(o => o.value + ':' + o.textContent), value: e.value, w: Math.round(r.width * 10) / 10, track: __web.st.track } });
  const sn = await sel(pn), so = await sel(po);
  ok('Track has its three choices as they were, and By move after them; Recent path is the one chosen', sn.opts.slice(0, 4).join() === 'recent:Recent path,stage:Whole stage,off:Hidden,move:By move' && so.opts.join() === 'recent:Recent path,stage:Whole stage,off:Hidden' && sn.value === 'recent' && sn.track === 'recent', sn.opts);
  ok('the select is as wide as it was', sn.w === so.w, [sn.w, so.w]);
  // ---- the three earlier choices: as v15
  const T = await pn.evaluate(() => { const s = __web.sim, c = n => s.cross[n].t + .05; return { n20: c(20), n100: c(100), n205: c(205), n300: c(300), st: s.stages.find(g => g.id === 'sticky').t, T: s.T } });
  const times = [5, 30, 120, 260, T.st + 1, T.n20, T.n100, T.n205, T.n300, 640, 658, 670.2, 688, 700];
  await pn.evaluate(() => { if (__web.pri && __web.pri.off) __web.pri.off(true) });   // her marks left out: the pictures are held against a version that has none
  let same = 0, n = 0; const diff = [];
  for (const trk of ['recent', 'stage', 'off']) for (const view of ['web', 'follow', 'tog']) for (const t of times) { if (trk !== 'recent' && view === 'tog' && t !== T.n205) continue; const a = await shot(pn, t, view, trk), c = await shot(po, t, view, trk); n++; if (a.join() === c.join()) same++; else diff.push([trk, view, +t.toFixed(1)]) }
  ok('Recent path, Whole stage and Hidden: every picture is as in v15, pixel for pixel (the blended edge row aside)', same === n, [same, n, diff.slice(0, 4)]);
  await pn.evaluate(() => { if (__web.pri && __web.pri.off) __web.pri.off(false) });
  // ---- the families, from the page's own path
  const fam = await pn.evaluate(() => { const s = __web.sim, H = s.H, F = s.famOf, by = {}, pcs = {}, names = { 1: [], 2: [], 3: [] }; for (const [m, f] of F) names[f].push(m);
    let agree = 0, all = 0; const RHO = s.hubR * 1.5, whole = [0, 0, 0, 0];
    for (const q of s.segs) { const dx = q.b[0] - q.a[0], dy = q.b[1] - q.a[1], L = Math.hypot(dx, dy); if (L < 1e-6) continue; const st = s.stageAt((q.t0 + q.t1) / 2).name, f = F.get(q.m);
      (by[st] = by[st] || [0, 0, 0, 0])[f] += L; (pcs[st] = pcs[st] || [0, 0, 0, 0])[f]++; whole[f] += L; all += L;
      const mx = (q.a[0] + q.b[0]) / 2 - H[0], my = (q.a[1] + q.b[1]) / 2 - H[1], D = Math.hypot(mx, my), c = D > 1e-6 ? Math.abs(dx * mx + dy * my) / (L * D) : 0, g = c >= Math.SQRT1_2 ? 1 : D <= RHO ? 3 : 2; if (g === f) agree += L }
    const pc = e => { const S = e[1] + e[2] + e[3]; return [1, 2, 3].map(k => Math.round(1000 * e[k] / S) / 10) }; const out = {}; for (const k in by) out[k] = pc(by[k]);
    return { names, counts: [names[1].length, names[2].length, names[3].length], shares: out, whole: pc(whole), agree: Math.round(1000 * agree / all) / 10, pcs, hubR: Math.round(s.hubR * 100) / 100, hues: __web.mv.hues, words: __web.mv.words } });
  ok('19 named moves are along, 8 between and one around', fam.counts.join() === '19,8,1' && fam.names[3][0] === 'around the hub' && fam.names[2].includes('across the first spiral') && fam.names[2].includes('across the gap') && fam.names[2].includes('along the rim') && fam.names[1].includes('in along the radius') && fam.names[1].includes('dash along the radius'), fam.names);
  const want = { 'First line': [0, 100, 0], 'Hub': [63.5, 36.5, 0], 'Rim and radii': [81.6, 15.3, 3.1], 'First spiral': [46.5, 51.7, 1.8], 'Sticky spiral': [44.1, 55.9, 0], 'Completing the hub': [100, 0, 0], 'The web at work': [100, 0, 0] };
  const near = (a, c) => a && a.every((v, i) => Math.abs(v - c[i]) <= .051);
  ok('parts in 100 of her path by stage: as measured', Object.keys(want).every(k => near(fam.shares[k], want[k])) && Object.keys(fam.shares).length === 7, fam.shares);
  ok('the whole film: 57.7 along, 41.1 between, 1.2 around; 97.3 in 100 of her path point their move\'s own way', near(fam.whole, [57.7, 41.1, 1.2]) && Math.abs(fam.agree - 97.3) <= .051, [fam.whole, fam.agree]);
  ok('a stitch of either spiral has one step between: 440 in the sticky spiral, 145 in the first', fam.pcs['Sticky spiral'][2] === 440 && fam.pcs['First spiral'][2] === 145 && fam.pcs['Sticky spiral'][3] === 0, [fam.pcs['Sticky spiral'], fam.pcs['First spiral']]);
  ok('the hues and the words', fam.hues.join() === '#ff6f4f,#ff6f4f,#b07afe,#d8838c' && fam.words.join() === 'along,across,around', [fam.hues, fam.hubR]);
  // ---- famAt at named moments, and the sample families that the track is drawn with
  const at = await pn.evaluate(() => { const s = __web.sim, pick = (name, id) => { const q = s.segs.find(q => q.m === name && q.t1 > q.t0 && (q.a[0] !== q.b[0] || q.a[1] !== q.b[1]) && (!id || s.stageAt(q.t0).id === id)); return q ? s.famAt((q.t0 + q.t1) / 2) : null }, wait = s.segs.find(q => q.m === 'stitch' && s.stageAt(q.t0).id === 'sticky');
    const seen = new Set(); let bad = 0, cnt = [0, 0, 0, 0]; s.track(0, s.T, 1, (x, y, t, k) => { if (k !== 0 && k !== 1 && k !== 2 && k !== 3) bad++; else cnt[k]++; seen.add(k) });
    return { along: pick('in along the radius', 'sticky'), between: pick('across the first spiral', 'sticky'), around: pick('around the hub', 'radii'), gap: pick('across the gap'), dash: pick('dash along the radius'), wait: s.famAt((wait.t0 + wait.t1) / 2), bad, cnt } });
  ok('in along the radius is along, across the first spiral and across the gap between, around the hub around, a dash along, a stitch none', at.along === 1 && at.between === 2 && at.around === 3 && at.gap === 2 && at.dash === 1 && at.wait === 0 && at.bad === 0 && at.cnt[1] > 0 && at.cnt[2] > 0 && at.cnt[3] > 0, at);
  // ---- the laps
  const laps = await pn.evaluate(() => { const W = __web, s = W.sim, sk = s.byKind.sticky, L = W.mv.laps('sticky'), LA = W.mv.laps('aux'), cnt = A => { const o = []; let p = -1; for (const v of A) { if (v !== p) { o.push([v, 0]); p = v } o[o.length - 1][1]++ } return o };
    const lapAt = t => { const r = W.mv.lap(t); return r && [r.i0, r.i1, r.list[r.i1].no ?? null, r.list[r.i0].no ?? null] };
    return { sticky: cnt(L), aux: cnt(LA), opens: cnt(L).map(q => sk[q[0]].no ?? 'fold'), n60: lapAt(s.cross[60].t + .01), n79: lapAt(s.cross[79].t + .01), n80: lapAt(s.cross[80].t + .01), n205: lapAt(s.cross[205].t + .01), n440: lapAt(s.cross[440].t + .01), before: lapAt(s.stages.find(g => g.id === 'sticky').t + .5), radii: lapAt(120), work: lapAt(690), aux: cnt(LA), auxAt: lapAt(260) } });
  ok('sticky spiral: six part-laps, 14 whole laps of 26 stitches, and 23 stitches more', laps.sticky.map(q => q[1]).join() === '5,6,9,10,11,17,27,26,26,26,26,26,26,26,26,26,26,26,26,26,23' && laps.opens.join() === '1,fold,fold,fold,fold,fold,fold,80,106,132,158,184,210,236,262,288,314,340,366,392,418', [laps.sticky.map(q => q[1]), laps.opens]);
  ok('first spiral: five whole laps of 26 and 16 pieces more', laps.aux.map(q => q[1]).join() === '26,26,26,26,26,16', laps.aux);
  ok('the lap at a now: 60 and 79 in the first whole lap, 80 opens the next, 205 is in the lap from 184, 440 in the last from 418', laps.n60[0] === 58 && laps.n60[2] === 60 && laps.n79[0] === 58 && laps.n79[2] === 79 && laps.n80[0] === 85 && laps.n80[2] === 80 && laps.n205[3] === 184 && laps.n205[2] === 205 && laps.n440[3] === 418 && laps.n440[2] === 440, laps);
  ok('no lap before the first sticky piece, laying the radii, or with the web at work; a lap in the first spiral', laps.before === null && laps.radii === null && laps.work === null && laps.auxAt && laps.auxAt[0] === 78, [laps.before, laps.radii, laps.work, laps.auxAt]);
  // ---- the picture: what By move strokes, and that its hues are on the picture and not there without it
  const drawn = (t, view, trk, spd) => pn.evaluate(([t, view, trk, spd]) => { const W = __web; W.st.playing = false; if (W.st.view !== view) W.setView(view); W.st.track = trk; document.getElementById('trk').value = trk; W.st.speed = spd || 'auto'; W.seek(t); W.draw();
    // a pixel has a hue when it lies on the line from the ground's colour to the hue, past halfway
    const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, G = [12, 20, 17], T = [[0xb0, 0x7a, 0xfe], [0xd8, 0x83, 0x8c]], n = [0, 0];
    for (let i = 0; i < d.length; i += 4) for (let k = 0; k < 2; k++) { const vx = T[k][0] - G[0], vy = T[k][1] - G[1], vz = T[k][2] - G[2], px = d[i] - G[0], py = d[i + 1] - G[1], pz = d[i + 2] - G[2], u = (px * vx + py * vy + pz * vz) / (vx * vx + vy * vy + vz * vz);
      if (u > .55 && u < 1.08 && Math.hypot(px - u * vx, py - u * vy, pz - u * vz) < 14) n[k]++ }
    return { px: n, seen: W.mv.seen() } }, [t, view, trk, spd]);
  const dm = await drawn(T.n205, 'web', 'move'), dr = await drawn(T.n205, 'web', 'recent'), df = await drawn(T.n205 + 1.6, 'follow', 'move', '1'), dx = await drawn(120, 'web', 'move'), dh = await drawn(60, 'follow', 'move');
  ok('By move at now 205: along and between are stroked and the lap from 184 is drawn; laying a radius, along and no lap', dm.seen && dm.seen.runs[1] > 10 && dm.seen.runs[2] > 10 && dm.seen.runs[3] === 0 && dm.seen.lap.join() === '189,210' && dx.seen.runs[1] > 0 && dx.seen.lap === null && dr.seen === null, [dm.seen, dx.seen, dh.seen, dr.seen]);
  ok('the violet of between and the rose of around are on the picture with By move; with Recent path there is no violet and a twentieth of the rose-like pixels or fewer', dm.px[0] > 120 && dm.px[1] > 300 && dr.px[0] < 12 && dr.px[1] < 60 && dm.px[1] > 10 * dr.px[1] && df.px[0] > 100 && df.px[1] > 100, [dm.px, dr.px, df.px]);
  // ---- the key by her
  const key = (t, spd, view) => pn.evaluate(([t, spd, view]) => { const W = __web; W.st.playing = false; if (W.st.view !== (view || 'web')) W.setView(view || 'web'); W.st.track = 'move'; W.st.speed = spd; W.seek(t); W.draw(); const k = W.mv.key(), c = document.getElementById('cv'); return k && { f: k.f, inside: k.x >= 6 && k.x + k.w <= c.clientWidth - 5 && k.y >= 12 && k.y <= c.clientHeight - 12, w: Math.round(k.w) } }, [t, spd, view]);
  const mom = await pn.evaluate(() => { const s = __web.sim, mid = (name, id, k) => { const L = s.segs.filter(q => q.m === name && q.t1 > q.t0 && (q.a[0] !== q.b[0] || q.a[1] !== q.b[1]) && s.stageAt(q.t0).id === id), q = L[Math.min(L.length - 1, k || 0)]; return (q.t0 + q.t1) / 2 }, w = s.segs.find(q => q.m === 'stitch' && s.stageAt(q.t0).id === 'sticky' && q.t0 > 500);
    return { along: mid('in along the radius', 'sticky', 200), between: mid('across the first spiral', 'sticky', 200), around: mid('around the hub', 'radii', 40), wait: (w.t0 + w.t1) / 2, radii: mid('out along the radius', 'radii', 20) } });
  const k1 = await key(mom.along, '1'), k2 = await key(mom.between, '1'), k3 = await key(mom.around, '1'), k0 = await key(mom.wait, '1'), ka = await key(mom.between, 'auto'), kr = await key(mom.radii, 'auto'), kf = await key(mom.between, '1', 'follow');
  ok('the key by her: along, between and around bright at their moves, none in a stitch; at Auto pace in the spiral around is the bright one', k1 && k1.f === 1 && k2.f === 2 && k3.f === 3 && k0.f === 0 && ka.f === 3 && kr.f === 1 && kf.f === 2 && [k1, k2, k3, k0, ka, kr, kf].every(q => q.inside), [k1, k2, k3, k0, ka, kr, kf]);
  const koff = await pn.evaluate(() => { const W = __web; W.setView('web'); document.getElementById('lab').click(); W.draw(); const a = W.mv.key(); document.getElementById('lab').click(); W.st.track = 'recent'; W.draw(); const c = W.mv.key(); W.st.track = 'move'; W.draw(); return [a, c, !!W.mv.key()] });
  ok('no key with Move names off, or with another choice under Track', koff[0] === null && koff[1] === null && koff[2] === true, koff);
  // ---- every view, every moment, with By move and the two other switches on
  const scan = await pn.evaluate(() => { const W = __web, s = W.sim, bad = []; let n = 0; W.st.playing = false; W.st.track = 'move'; W.st.speed = 'auto'; W.six.on(true); W.sg.on(true);
    for (const v of ['web', 'follow', 'tog', 'scr']) { W.setView(v); for (let t = 0; t <= s.T; t += s.T / 300) { try { W.seek(t); W.draw(); n++ } catch (e) { bad.push([v, t.toFixed(1), String(e)]) } } }
    W.setView('web'); W.sg.on(false); W.six.on(false); return { n, bad: bad.slice(0, 4) } });
  ok('By move: every view draws at every moment', scan.bad.length === 0 && scan.n > 1200, scan);
  // ---- the storyboard, and the cost of a drawing
  { const faces = async () => { await pn.evaluate(() => __web.setView('board')); await pn.waitForTimeout(400); return pn.evaluate(() => [...document.querySelectorAll('#board canvas')].map(c => c.toDataURL().slice(-80)).join()) };
    await pn.evaluate(() => { __web.st.track = 'move' }); const f1 = await faces(); const keep = await pn.evaluate(() => __web.st.track); await pn.evaluate(() => { __web.st.track = 'recent' }); const f0 = await faces();
    ok('the storyboard faces are the same with By move chosen, and the choice is kept', f1 === f0 && f1.length > 800 && keep === 'move');
    const cost = await pn.evaluate(() => { const W = __web, s = W.sim; W.setView('web'); W.st.playing = false; const run = trk => { W.st.track = trk; const t0 = performance.now(); for (let i = 0; i < 240; i++) { W.seek(s.cross[20 + i].t + .03); W.draw() } return (performance.now() - t0) / 240 }; run('recent'); const a = run('recent'), c = run('move'), e = run('recent'); W.st.track = 'recent'; return [+a.toFixed(2), +c.toFixed(2), +e.toFixed(2)] });
    { const x = await pn.evaluate(() => { const W = __web, s = W.sim, run = (trk, n0) => { W.st.track = trk; const t0 = performance.now(); for (let i = 0; i < 240; i++) { W.seek(s.cross[(n0||20) + i].t + .03); W.draw() } return +((performance.now() - t0) / 240).toFixed(1) };
        const o = { size: [innerWidth, innerHeight], nowbox: W.st.nowbox, labels: W.st.labels, six: W.st.six, strings: W.st.strings, view: W.st.view, story: W.st.story };
        o.a = ['recent', 'move', 'recent', 'move'].map(k => k[0] + run(k)).join(' ');
        if (W.pri) { W.pri.off(true); o.marksOut = ['recent', 'move', 'recent', 'move'].map(k => k[0] + run(k)).join(' '); W.pri.off(false) }
        const lab = document.getElementById('lab'); o.labPressed = lab && lab.getAttribute('aria-pressed');
        W.st.labels = !W.st.labels; o.labelsFlipped = ['recent', 'move', 'recent', 'move'].map(k => k[0] + run(k)).join(' '); W.st.labels = !W.st.labels;
        o.later = ['recent', 'move', 'recent', 'move'].map(k => k[0] + run(k, 150)).join(' ');
        W.st.track = 'recent'; return o }); console.log('DBG', JSON.stringify(x)) }
    ok('a drawing by move costs within 1.5 ms of one with Recent path (ms: recent, by move, recent)', cost[1] < Math.max(cost[0], cost[2]) + 1.5, cost) }
  // ---- lesson fifteen
  await pn.evaluate(() => { __web.st.track = 'recent'; document.getElementById('trk').value = 'recent'; __web.setView('lessons') }); await pn.waitForTimeout(200);
  const l15 = await pn.evaluate(() => { const lis = document.querySelectorAll('#less ol>li'), li = lis[14]; return { n: lis.length, h3: li && li.querySelector('h3').textContent, btn: li && li.querySelector('button').textContent, last: document.querySelector('#less>div>p:last-child').textContent.slice(-520) } });
  await pn.click('#less ol>li:nth-child(15) button'); await pn.waitForTimeout(350);
  let s = await pn.evaluate(() => ({ track: __web.st.track, sel: document.getElementById('trk').value, view: __web.st.view, playing: __web.st.playing, t: __web.st.t, nb: __web.st.nowbox }));
  ok('lesson fifteen: By move chosen, the web, playing from just after crossing 53', l15.n === +(process.env.ORB_LESSONS||17) && l15.h3 === 'Along, across, around' && /first whole lap/.test(l15.btn) && /of her track by move and of the two cues/.test(l15.last) && s.track === 'move' && s.sel === 'move' && s.view === 'web' && s.playing && s.t >= 374.7 && s.t < 380 && s.nb, [l15, s]);
  await pn.evaluate(() => { __web.st.playing = false });
  // ---- a change of the select is taken up, both ways
  await pn.selectOption('#trk', 'recent'); s = await pn.evaluate(() => __web.st.track); await pn.selectOption('#trk', 'move'); const s2 = await pn.evaluate(() => __web.st.track); await pn.selectOption('#trk', 'recent');
  ok('choosing under Track sets it', s === 'recent' && s2 === 'move');
  // ---- lessons and sources: the new lines, no overflow; the script has its line
  for (const [vw, vh] of [[1100, 800], [720, 900], [400, 800]]) { await pn.setViewportSize({ width: vw, height: vh }); await pn.waitForTimeout(150);
    for (const v of ['lessons', 'sources']) { await pn.evaluate(v => __web.setView(v), v); await pn.waitForTimeout(120);
      const r = await pn.evaluate(v => { const e = document.getElementById(v === 'lessons' ? 'less' : 'srcs'); return { ovf: e.scrollWidth > e.clientWidth + 1, doc: document.documentElement.scrollWidth, w: innerWidth, dt: [...document.querySelectorAll('#srcs dt')].some(d => d.textContent === 'Her track by move'), links: document.querySelectorAll('#srcs a[href]').length, marks: document.querySelectorAll('#srcs .nr').length, small: [...e.querySelectorAll('*')].filter(x => x.children.length === 0 && x.textContent.trim() && parseFloat(getComputedStyle(x).fontSize) < 13).length } }, v);
      ok(vw + ' ' + v + ': no overflow, nothing under 13 px', !r.ovf && r.doc <= r.w && r.dt && r.small === 0 && r.links === +(process.env.ORB_LINKS||50) && r.marks === +(process.env.ORB_MARKS||8), r) } }
  await pn.setViewportSize({ width: 1280, height: 800 }); await pn.evaluate(() => __web.setView('scr')); await pn.waitForTimeout(300);
  const scr = await pn.evaluate(() => { const rows = [...document.querySelectorAll('#scl li')]; return { n: rows.length, l15: rows.filter(r => /Lesson 15/.test(r.textContent)).map(r => r.textContent.slice(0, 60)) } });
  ok('the script has lesson fifteen at its moment', scr.n === +(process.env.ORB_ROWS||527) && scr.l15.length === 1, scr);
  // ---- nothing moves: at each size the footer and each thing in it, the film area and the now box are as in v15, with Recent path and with By move
  const sizes = [[1440, 900], [1280, 800], [1200, 657], [1100, 800], [1024, 768], [1000, 700], [900, 600], [820, 800], [768, 1024], [720, 900], [699, 800], [640, 800], [600, 800], [480, 800], [414, 896], [400, 800], [390, 664], [375, 700], [360, 740], [360, 640], [340, 700], [320, 640], [740, 380]];
  const lay = p => p.evaluate(() => { __web.draw(); const R = e => { if (!e || e.hidden || !e.offsetParent) return null; const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] }, f = document.querySelector('footer');
    return { foot: R(f), kids: [...f.querySelectorAll('button,select,label,#stat')].map(e => R(e)).join('|'), cv: R(document.getElementById('cv')), nb: R(document.getElementById('nb')), trk: R(document.getElementById('trk')), doc: document.documentElement.scrollWidth } });
  const probs = []; let cases = 0, sameV = 0, moveSame = 0;
  for (const [w, hh] of sizes) { await pn.setViewportSize({ width: w, height: hh }); await po.setViewportSize({ width: w, height: hh });
    for (const view of ['web', 'tog']) { const set = ([view, trk]) => { const W = __web; W.setView(view); W.st.track = trk; document.getElementById('trk').value = trk; W.seek(444); W.st.playing = false; W.draw() };
      await pn.evaluate(set, [view, 'recent']); await po.evaluate(set, [view, 'recent']); await pn.waitForTimeout(30); const a = await lay(pn), c = await lay(po); cases++; const tag = w + 'x' + hh + ' ' + view;
      if (String(a.foot) === String(c.foot) && a.kids === c.kids && String(a.cv) === String(c.cv) && String(a.nb) === String(c.nb) && String(a.trk) === String(c.trk)) sameV++; else probs.push(tag + ': differs from v15 ' + JSON.stringify([c.foot, a.foot, c.trk, a.trk, c.cv, a.cv]));
      if (a.doc > w) probs.push(tag + ': overflow');
      await pn.evaluate(set, [view, 'move']); await pn.waitForTimeout(30); const m = await lay(pn); if (String(m.foot) === String(a.foot) && m.kids === a.kids && String(m.cv) === String(a.cv) && String(m.trk) === String(a.trk)) moveSame++; else probs.push(tag + ': By move moves the footer ' + JSON.stringify([a.foot, m.foot, a.trk, m.trk])) } }
  await pn.evaluate(() => { __web.st.track = 'recent'; document.getElementById('trk').value = 'recent' });
  ok('the footer and each thing in it, the film area and the now box are as in v15 in all ' + cases + ' cases', sameV === cases, sameV);
  ok('and choosing By move moves none of them', moveSame === cases && probs.length === 0, [moveSame, probs.slice(0, 6)]);
  console.log('page errors:', JSON.stringify(pn.errs.slice(0, 3))); ok('no page errors', pn.errs.length === 0);
  console.log(fails ? fails + ' FAILED' : 'all passed'); await b.close();
})();
