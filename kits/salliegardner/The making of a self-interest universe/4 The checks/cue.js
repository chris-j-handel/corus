// Two cues: with Track on any of its four earlier choices every picture is as before and the footer keeps its shape. Two cues draws stronger the
// innermost sticky line and the outermost lap of the first spiral still on the web, a stub each way at her last tie, and the key by her, which names
// each of the two while it is. The film says what is and what is not; each measure is under Sources and nowhere else in the film.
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
  ok('Track has its four choices as they were, and Two cues after them; Recent path is the one chosen', sn.opts.join() === 'recent:Recent path,stage:Whole stage,off:Hidden,move:By move,cues:Two cues' && so.opts.slice(0, 4).join() === 'recent:Recent path,stage:Whole stage,off:Hidden,move:By move' && sn.value === 'recent' && sn.track === 'recent', sn);
  ok('the select is as wide as it was', sn.w === so.w, [sn.w, so.w]);
  // ---- the four earlier choices: as v16
  const T = await pn.evaluate(() => { const s = __web.sim, c = n => s.cross[n].t + .05; return { n20: c(20), n60: c(60), n100: c(100), n205: c(205), n300: c(300), n430: c(430), st: s.stages.find(g => g.id === 'sticky').t, T: s.T } });
  const times = [5, 30, 120, 260, T.st + 1, T.n20, T.n100, T.n205, T.n300, 640, 658, 670.2, 688, 700];
  await pn.evaluate(() => { if (__web.pri && __web.pri.off) __web.pri.off(true) });   // her marks left out: the pictures are held against a version that has none
  let same = 0, n = 0; const diff = [];
  const labs = async (p, v) => p.evaluate(v => { if (__web.st.labels !== v) document.getElementById('lab').click() }, v);
  for (const trk of ['recent', 'stage', 'off', 'move']) { if (trk === 'move') { await labs(pn, false); await labs(po, false) }      // By move's key has its own test: here its pictures are compared without the key
    for (const view of ['web', 'follow', 'tog']) for (const t of times) { if (trk !== 'recent' && view === 'tog' && t !== T.n205) continue; const a = await shot(pn, t, view, trk), c = await shot(po, t, view, trk); n++; if (String(a) === String(c)) same++; else diff.push([trk, view, +t.toFixed(1)]) } }
  await labs(pn, true); await labs(po, true);
  ok('Recent path, Whole stage, Hidden and By move: every picture is as in v16, pixel for pixel (the blended edge row aside)', same === n, [same, n, diff.slice(0, 4)]);
  { let sm = 0, nn = 0; const df = []; const off = async p => p.evaluate(() => { if (__web.st.labels) document.getElementById('lab').click() }), on = async p => p.evaluate(() => { if (!__web.st.labels) document.getElementById('lab').click() });
    if (so.opts.length === 5) { await off(pn); await off(po); for (const view of ['web', 'follow', 'tog']) for (const t of times) { const a = await shot(pn, t, view, 'cues'), c = await shot(po, t, view, 'cues'); nn++; if (String(a) === String(c)) sm++; else df.push([view, +t.toFixed(1)]) } await on(pn); await on(po);
      ok('Two cues with Move names off: every picture is as it was before the key lost its figures', sm === nn && nn === 42, [sm, nn, df.slice(0, 4)]) } }
  await pn.evaluate(() => { if (__web.pri && __web.pri.off) __web.pri.off(false) });
  // ---- the measures, from the page's own web
  const m = await pn.evaluate(() => { const W = __web, s = W.sim, X = s.cross, H = s.H, C = W.cue.all(), rho = p => Math.hypot(p[0] - H[0], p[1] - H[1]), ang = p => Math.atan2(p[0] - H[0], -(p[1] - H[1]));
    const q = (a, f) => { const i = (a.length - 1) * f, lo = Math.floor(i), hi = Math.ceil(i); return a[lo] + (a[hi] - a[lo]) * (i - lo) }, sum = a => { a = a.slice().sort((x, y) => x - y); return { n: a.length, med: +q(a, .5).toFixed(1), q1: +q(a, .25).toFixed(1), q3: +q(a, .75).toFixed(1), min: +a[0].toFixed(1), max: +a[a.length - 1].toFixed(1) } };
    const out = [], inn = [], first = [], none = []; let badO = 0, badI = 0, lastIn = 0, ratio = [];
    for (let n = 1; n < X.length; n++) { const c = C[n], r = rho(X[n].p);
      if (c.o) { out.push(c.dout); const k = X.findIndex(x => x.p === c.o); let prev = -1; for (let j = n - 1; j >= 0; j--) if (X[j].ri === X[n].ri) { prev = j; break }
        if (k !== prev || Math.abs(rho(c.o) - r - c.dout) > 1e-9 || c.dout <= 0) badO++ } else { first.push(n); for (let j = n - 1; j >= 0; j--) if (X[j].ri === X[n].ri) badO++ }
      if (c.i) { inn.push(c.din); lastIn = n; let d = Math.abs(ang(c.i) - ang(X[n].p)) % (2 * Math.PI); if (d > Math.PI) d = 2 * Math.PI - d; if (d > .02 || c.din <= 0 || Math.abs(r - rho(c.i) - c.din) > 1e-9) badI++;
        const e = C.pts[X[n].ri].find(e => e.p === c.i); if (!e || !(e.t0 <= X[n].t && X[n].t < e.t1)) badI++;
        if (C.pts[X[n].ri].some(e => e.r < r - .5 && e.t0 <= X[n].t && X[n].t < e.t1 && e.r > rho(c.i) + 1e-9)) badI++ } else none.push(n);
      if (c.o && c.i) ratio.push(c.din / c.dout) }
    return { out: sum(out), inn: sum(inn), first: first.length, none: none.length, lastIn, badO, badI, ratio: sum(ratio), over25: out.filter(v => v > 25).length, ties: X.length - 1, auxAll: (s.byKind.aux || []).length, pts: C.pts.reduce((a, L) => a + L.length, 0) } });
  ok('outward, tie to the last sticky lap on its radius: 415 ties, median 15.6, half between 14.7 and 16.7, from 12.4 to 37.2', m.out.n === 415 && m.out.med === 15.6 && m.out.q1 === 14.7 && m.out.q3 === 16.7 && m.out.min === 12.4 && m.out.max === 37.2 && m.over25 === 6, m.out);
  ok('inward, tie to the first spiral: 393 ties, median 25.8, half between 14.1 and 37.1, from 2.1 to 78.9', m.inn.n === 393 && m.inn.med === 25.8 && m.inn.q1 === 14.1 && m.inn.q3 === 37.1 && m.inn.min === 2.1 && m.inn.max === 78.9, m.inn);
  ok('of the 440 ties 25 are the first on their radius and 47 have no first spiral left inward; the last with one is 413', m.ties === 440 && m.first === 25 && m.none === 47 && m.lastIn === 413, [m.first, m.none, m.lastIn]);
  ok('inward against outward as 1: median 1.6, half between 0.9 and 2.3, from 0.2 to 3.9', m.ratio.n === 368 && m.ratio.med === 1.6 && m.ratio.q1 === .9 && m.ratio.q3 === 2.3 && m.ratio.min === .2 && m.ratio.max === 3.9, m.ratio);
  ok('each outward cue is the crossing tied before on the same radius, farther from the hub; each inward one lies on the tie\'s radius, nearer the hub, on the web as she ties, and is the nearest such', m.badO === 0 && m.badI === 0, [m.badO, m.badI, m.auxAll, m.pts]);
  const laps = await pn.evaluate(() => { const W = __web, X = W.sim.cross, C = W.cue.all(); let pairs = 0, same = 0, longer = 0, other = 0; const runs = []; const byR = new Map();
    for (let n = 1; n < X.length; n++) { const L = byR.get(X[n].ri) || []; L.push(n); byR.set(X[n].ri, L) }
    for (const L of byR.values()) { let k = 0, prev = null; for (let j = 0; j < L.length; j++) { const c = C[L[j]]; if (c.din == null) { if (k) runs.push(k); k = 0; prev = null; continue }
        if (prev != null && c.dout != null) { pairs++; if (Math.abs(prev - c.dout - c.din) < 1e-6) same++; else if (c.din > prev - c.dout) longer++; else other++ }
        if (prev != null && c.din < prev) k++; else { if (k) runs.push(k); k = 1 } prev = c.din } if (k) runs.push(k) }
    runs.sort((a, c) => a - c); return { pairs, same, longer, other, runMed: runs[Math.floor(runs.length / 2)], runMax: runs[runs.length - 1], runs: runs.length } });
  ok('on one radius, from a tie to the next one there, the inward length is shorter by her step in 250 of 367 pairs and long again in the other 117; three ties in a row at the median, five at most', laps.pairs === 367 && laps.same === 250 && laps.longer === 117 && laps.other === 0 && laps.runMed === 3 && laps.runMax === 5, laps);
  const isnot = await pn.evaluate(() => { const W = __web, s = W.sim, X = s.cross, H = s.H, C = W.cue.all(), rho = p => Math.hypot(p[0] - H[0], p[1] - H[1]), byR = new Map();
    for (let n = 0; n < X.length; n++) { const L = byR.get(X[n].ri) || []; L.push(n); byR.set(X[n].ri, L) }
    let firstNo = 0, laterNo = 0, flips = 0, back = 0, between = 0, both = 0; const outward = [], at = [];
    for (const L of byR.values()) { if (!C[L[0]].o) firstNo++; for (let j = 1; j < L.length; j++) { if (!C[L[j]].o) laterNo++; const a = !!C[L[j - 1]].i, c = !!C[L[j]].i; if (a !== c) flips++; if (!a && c) back++ } }
    for (let n = 1; n < X.length; n++) { const c = C[n], r = rho(X[n].p); if (c.o && c.i) { both++; if (rho(c.o) > r && rho(c.i) < r) between++ }
      if (C.pts[X[n].ri].some(e => e.r > r + .5 && e.t0 <= X[n].t && X[n].t < e.t1)) outward.push(n); if (C.pts[X[n].ri].some(e => Math.abs(e.r - r) <= .5 && e.t0 <= X[n].t && X[n].t < e.t1)) at.push(n) }
    return { radii: byR.size, firstNo, laterNo, flips, back, both, between, outward, at } });
  ok('the last lap is not at the first now on each of the 26 radii, and is at each now after it there', isnot.radii === 26 && isnot.firstNo === 26 && isnot.laterNo === 0, [isnot.firstNo, isnot.laterNo]);
  ok('on each radius the first spiral inward goes from is to is not once, and is never again after it is not', isnot.flips === 26 && isnot.back === 0, [isnot.flips, isnot.back]);
  ok('with both, her tie is between the two on its radius, at each of the 368 such ties; at four ties a piece of the first spiral still stands outward, and at one, tie 36, a point of it is at the tie', isnot.both === 368 && isnot.between === 368 && isnot.outward.join() === '73,74,75,79' && isnot.at.join() === '36', [isnot.both, isnot.between, isnot.outward, isnot.at]);
  // ---- no measure and no figure with a decimal point in the illustrating; each of them under Sources
  const words = await pn.evaluate(() => { const W = __web, s = W.sim, pat = /\d+\.\d+|°|parts in 100|\bmedian\b|per cent|%|\bunits?\b|\bhalf of\b|\bdegrees?\b|√|\bcorrelation\b/, hits = [];
    const less = document.getElementById('less'), src = document.getElementById('srcs'); for (const li of less.querySelectorAll('ol>li,div>p')) if (pat.test(li.textContent)) hits.push('lesson: ' + li.textContent.slice(0, 50));
    for (const c of s.caps) if (pat.test(c.s)) hits.push('caption: ' + c.s.slice(0, 50));
    W.st.playing = false; W.st.track = 'cues'; const seenText = new Set();
    for (const v of ['web', 'follow', 'tog', 'scr', 'board']) { W.setView(v); for (let t = 2; t < s.T; t += s.T / 60) { W.seek(t); W.draw(); for (const e of document.querySelectorAll('header, #sty, #nb, #scl, #board, #cap')) if (e && e.offsetParent) { const tx = e.innerText; if (!seenText.has(tx)) { seenText.add(tx); const m = tx.match(pat); if (m) hits.push(v + ' ' + t.toFixed(0) + ': ' + tx.slice(Math.max(0, m.index - 30), m.index + 30).replace(/\n/g, ' ')) } }
        const k = W.cue.key(); if (k && /\d/.test(k.txt)) hits.push('key: ' + k.txt) } }
    W.setView('web'); const S = src.textContent, need = ['median 15.6', 'between 14.7 and 16.7', 'median 25.8', 'from 2.1 to 78.9', 'median 1.6', 'between 0.9 and 2.3', '250 of 367 pairs', 'in the other 117', 'at 4 a piece of the first spiral', 'there is one such, at tie 36', '0.69 of her length', '9 parts in 100', '\u22120.01', '0.0001\u00b0', '\u221an steps from the middle', 'each step one unit long', '44.1 along and 55.9 across', '81.6 along, 15.3 across and 3.1 around', 'ach measure taken on the film\u2019s own web is kept here'];
    return { hits: hits.slice(0, 8), texts: seenText.size, missing: need.filter(q => !S.includes(q)), caps: s.caps.length } });
  ok('no measure and no figure with a decimal point in a lesson, a caption, her story, the now box, the script, the storyboard or the key', words.hits.length === 0 && words.texts > 100 && words.caps === 54, [words.hits, words.texts]);
  ok('each measure that stood in a lesson or in the key is under Sources', words.missing.length === 0, words.missing);
  // ---- the two lines drawn stronger: at each tie as recounted here
  const rings = await pn.evaluate(() => { const W = __web, s = W.sim, X = s.cross, C = W.cue.all(), sk = s.byKind.sticky, aux = s.byKind.aux || []; W.st.playing = false; W.setView('web'); W.st.track = 'cues'; document.getElementById('trk').value = 'cues';
    let badIn = 0, badOut = 0, noSeen = 0; const inner = [], outer = [];
    for (let k = 1; k < X.length; k++) { const t = X[k].t + .01; W.seek(t); W.draw(); const seen = W.cue.seen(); if (!seen || seen.no !== k) { noSeen++; continue }
      const last = new Map(); for (let j = 0; j <= k; j++) last.set(X[j].ri, j); const isLast = j => last.get(X[j].ri) === j;
      let n1 = 0; for (const th of sk) if (th.no != null && th.no >= 1 && th.no <= k && th.t0 <= t && !(t >= th.t1) && isLast(th.no) && isLast(th.no - 1)) n1++;
      const top = C.pts.map(L => { let best = null; for (const e of L) if (e.t0 <= t && t < e.t1 && (!best || e.r > best.r)) best = e; return best }); let n2 = 0;
      for (const th of aux) { if (th.t0 > t || t >= th.t1) continue; const E = C.ends.get(th); if (E && E[0] && E[1] && top[E[0].k] === E[0] && top[E[1].k] === E[1]) n2++ }
      if (n1 !== seen.inner) badIn++; if (n2 !== seen.outer) badOut++; inner[k] = seen.inner; outer[k] = seen.outer;
      if (seen.o !== !!C[k].o || seen.i !== !!C[k].i) badIn++ }
    const whole = []; for (let k = 80; k <= 417; k++) whole.push(inner[k]); const lastOuter = outer.reduce((a, v, k) => v > 0 ? k : a, 0);
    return { noSeen, badIn, badOut, wholeMin: Math.min(...whole), wholeMax: Math.max(...whole), i60: inner[60], i300: inner[300], i440: inner[440], o60: outer[60], o300: outer[300], o430: outer[430], lastOuter, maxOuter: Math.max(...outer.slice(1)) } });
  ok('at each of the 440 ties the stronger sticky pieces and first-spiral pieces are those recounted here', rings.noSeen === 0 && rings.badIn === 0 && rings.badOut === 0, rings);
  ok('through the whole laps the innermost sticky line is 25 pieces, one lap less the step she is on; the first spiral has a lap standing until its last piece goes', rings.wholeMin === 25 && rings.wholeMax === 25 && rings.i300 === 25 && rings.o300 > 0 && rings.o430 === 0 && rings.lastOuter >= 380 && rings.lastOuter <= 413, [rings.wholeMin, rings.wholeMax, rings.lastOuter, rings.maxOuter]);
  // ---- the picture: more of the sticky line's yellow and of the first spiral's blue with Two cues than with Recent path; nothing of it outside the sticky spiral's ties
  const drawn = (t, view, trk, labels) => pn.evaluate(([t, view, trk, labels]) => { const W = __web; W.st.playing = false; if (W.st.view !== view) W.setView(view); W.st.track = trk; document.getElementById('trk').value = trk; if (W.st.labels !== labels) document.getElementById('lab').click(); W.st.speed = 'auto'; W.seek(t); W.draw();
    const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width - 1, c.height - 1).data, Tg = [[0xf6, 0xe7, 0xad], [0x8f, 0xd0, 0xe6]], n = [0, 0]; let h = 2166136261;
    for (let i = 0; i < d.length; i += 4) { h ^= d[i]; h = Math.imul(h, 16777619); h ^= d[i + 1]; h = Math.imul(h, 16777619); h ^= d[i + 2]; h = Math.imul(h, 16777619); for (let k = 0; k < 2; k++) if (Math.abs(d[i] - Tg[k][0]) + Math.abs(d[i + 1] - Tg[k][1]) + Math.abs(d[i + 2] - Tg[k][2]) < 40) n[k]++ }
    return { px: n, hash: (h >>> 0).toString(16), seen: W.cue.seen(), key: W.cue.key() } }, [t, view, trk, labels]);
  const dc = await drawn(T.n300, 'web', 'cues', false), dr = await drawn(T.n300, 'web', 'recent', false), fc = await drawn(T.n300, 'follow', 'cues', false), fr = await drawn(T.n300, 'follow', 'recent', false);
  ok('at now 300 the whole web has more yellow and more blue with Two cues, and the close-up too', dc.px[0] > dr.px[0] + 150 && dc.px[1] > dr.px[1] + 150 && fc.px[0] > fr.px[0] + 300 && fc.px[1] > fr.px[1] + 300 && dc.seen.no === 300 && dc.seen.o && dc.seen.i && dr.seen === null, [dc.px, dr.px, fc.px, fr.px, dc.seen]);
  let eq = 0, en = 0; const ed = [];
  for (const view of ['web', 'follow', 'tog']) for (const t of [5, 30, 120, 260, T.st + 1, 656, 658, 670.2, 688, 700]) { const a = await drawn(t, view, 'cues', false), c = await drawn(t, view, 'recent', false); en++; if (a.hash === c.hash && a.seen === null) eq++; else ed.push([view, t]) }
  ok('with Move names off, Two cues is Recent path outside the sticky spiral\'s ties: before the first tie and from the hub\'s completing on', eq === en, [eq, en, ed.slice(0, 4)]);
  eq = 0; en = 0; for (const view of ['web', 'follow']) for (const t of [5, 30, 120, 260]) { const a = await drawn(t, view, 'cues', true), c = await drawn(t, view, 'recent', true); en++; if (a.hash === c.hash && a.key === null) eq++ }
  ok('and with Move names on, up to the sticky spiral', eq === en, [eq, en]);
  // ---- the key by her
  const key = (n, view, dt) => pn.evaluate(([n, view, dt]) => { const W = __web, s = W.sim; W.st.playing = false; if (W.st.view !== view) W.setView(view); W.st.track = 'cues'; W.seek(s.cross[n].t + (dt || .05)); W.draw(); const k = W.cue.key(), c = document.getElementById('cv'), q = W.cue.all()[n];
    return k && { no: k.no, txt: k.txt, want: q.o && q.i ? 'last lap | first spiral' : q.o ? 'last lap' : 'first spiral', inside: k.x >= 6 && k.x + k.w <= c.clientWidth - 5 && k.y >= 12 && k.y <= c.clientHeight - 12 } }, [n, view, dt]);
  const firsts = await pn.evaluate(() => { const C = __web.cue.all(); const a = []; for (let n = 1; n < C.length; n++) if (!C[n].o && C[n].i) a.push(n); return a });
  const k300 = await key(300, 'web'), k430 = await key(430, 'web'), kf = await key(firsts[firsts.length - 1], 'web'), k60 = await key(60, 'follow'), k300b = await key(300, 'web', .6);
  ok('the key by her names each of the two while it is, with no figure: both at now 300; the last lap alone with the first spiral gone; the first spiral alone at a first tie on a radius', k300 && k300.txt === 'last lap | first spiral' && ![k300, k430, kf, k60].some(q => /\d/.test(q.txt)) && k300.txt === k300.want && k430.txt === 'last lap' && kf.txt === 'first spiral' && k60.txt === k60.want && k300b.no === 300 && [k300, k430, kf, k60, k300b].every(q => q.inside), [k300, k430, kf, k60, firsts.length]);
  let kall = 0, kbad = 0; for (let n = 1; n <= 440; n += 3) for (const view of ['web', 'follow']) { const k = await key(n, view); kall++; if (!k || k.txt !== k.want || !k.inside || k.no !== n) kbad++ }
  ok('at each third tie, whole web and close-up, the key is that tie\'s and lies inside the picture', kbad === 0, [kall, kbad]);
  const koff = await pn.evaluate(() => { const W = __web, s = W.sim; W.setView('web'); W.seek(s.cross[300].t + .05); document.getElementById('lab').click(); W.draw(); const a = W.cue.key(), sa = !!W.cue.seen(); document.getElementById('lab').click(); W.st.track = 'recent'; W.draw(); const c = W.cue.key(); W.st.track = 'cues';
    document.getElementById('nbx').click(); W.draw(); const d = W.cue.key(), sd = W.cue.seen(); document.getElementById('nbx').click(); W.draw(); return [a, sa, c, d && d.txt, sd && sd.inner, !!W.cue.key()] });
  ok('no key with Move names off (the lines stay), or with another choice under Track; with the now box off the key and the lines stay', koff[0] === null && koff[1] === true && koff[2] === null && koff[3] === 'last lap | first spiral' && koff[4] === 25 && koff[5] === true, koff);
  // ---- every view, every moment, with Two cues and the two other switches on, and with the now box off
  const scan = await pn.evaluate(() => { const W = __web, s = W.sim, bad = []; let n = 0; W.st.playing = false; W.st.track = 'cues'; W.st.speed = 'auto'; W.six.on(true); W.sg.on(true);
    for (const v of ['web', 'follow', 'tog', 'scr']) { W.setView(v); for (let t = 0; t <= s.T; t += s.T / 300) { try { W.seek(t); W.draw(); n++ } catch (e) { bad.push([v, t.toFixed(1), String(e)]) } } }
    W.six.on(false); W.sg.on(false); document.getElementById('nbx').click();
    for (const v of ['web', 'follow']) { W.setView(v); for (let t = 300; t <= 660; t += 1.3) { try { W.seek(t); W.draw(); n++ } catch (e) { bad.push([v, t.toFixed(1), String(e)]) } } }
    document.getElementById('nbx').click(); W.setView('web'); return { n, bad: bad.slice(0, 4) } });
  ok('Two cues: every view draws at every moment', scan.bad.length === 0 && scan.n > 1700, scan);
  // ---- the storyboard, and the cost of a drawing
  { const faces = async () => { await pn.evaluate(() => __web.setView('board')); await pn.waitForTimeout(400); return pn.evaluate(() => [...document.querySelectorAll('#board canvas')].map(c => c.toDataURL().slice(-80)).join()) };
    await pn.evaluate(() => { __web.st.track = 'cues' }); const f1 = await faces(); const keep = await pn.evaluate(() => __web.st.track); await pn.evaluate(() => { __web.st.track = 'recent' }); const f0 = await faces();
    ok('the storyboard faces are the same with Two cues chosen, and the choice is kept', f1 === f0 && f1.length > 800 && keep === 'cues');
    const cost = await pn.evaluate(() => { const W = __web, s = W.sim; W.setView('web'); W.st.playing = false; const one = trk => { W.st.track = trk; const t0 = performance.now(); for (let i = 0; i < 240; i++) { W.seek(s.cross[150 + i].t + .03); W.draw() } return (performance.now() - t0) / 240 }, run = v => Math.min(one(v), one(v), one(v)); run('recent'); const a = run('recent'), c = run('cues'), e = run('recent'); W.st.track = 'recent'; return [+a.toFixed(2), +c.toFixed(2), +e.toFixed(2)] });
    ok('a drawing with Two cues costs within 1.5 ms of one with Recent path (ms: recent, two cues, recent)', cost[1] < Math.max(cost[0], cost[2]) + 1.5, cost) }
  // ---- lesson sixteen
  await pn.evaluate(() => { __web.st.track = 'recent'; document.getElementById('trk').value = 'recent'; __web.setView('lessons') }); await pn.waitForTimeout(200);
  const l16 = await pn.evaluate(() => { const lis = document.querySelectorAll('#less ol>li'), li = lis[15]; return { n: lis.length, h3: li && li.querySelector('h3').textContent, btn: li && li.querySelector('button').textContent, last: document.querySelector('#less>div>p:last-child').textContent.slice(-520), l15: lis[14].querySelector('h3').textContent } });
  await pn.click('#less ol>li:nth-child(16) button'); await pn.waitForTimeout(350);
  let s = await pn.evaluate(() => ({ track: __web.st.track, sel: document.getElementById('trk').value, view: __web.st.view, playing: __web.st.playing, t: __web.st.t, nb: __web.st.nowbox, no: __web.cue.now(__web.st.t), lapFrom: __web.sim.cross[288].t, lapRi: [__web.sim.cross[288].ri, __web.sim.cross[314].ri] }));
  ok('lesson sixteen: Two cues chosen, the web, playing from the tie that opens a whole lap', l16.n === +(process.env.ORB_LESSONS||17) && l16.h3 === 'Two cues of a tie' && l16.l15 === 'Along, across, around' && /two cues through one lap/.test(l16.btn) && /her track by move and of the two cues, and no reports\. The (last|seventeenth) is a way of telling, and no report\./.test(l16.last) && s.track === 'cues' && s.sel === 'cues' && s.view === 'web' && s.playing && s.t >= s.lapFrom && s.t < s.lapFrom + 8 && s.nb && s.lapRi[0] === s.lapRi[1], [l16, s]);
  await pn.evaluate(() => { __web.st.playing = false });
  // ---- a change of the select is taken up, both ways
  await pn.selectOption('#trk', 'recent'); s = await pn.evaluate(() => __web.st.track); await pn.selectOption('#trk', 'cues'); const s2 = await pn.evaluate(() => __web.st.track); await pn.selectOption('#trk', 'move'); const s3 = await pn.evaluate(() => __web.st.track); await pn.selectOption('#trk', 'recent');
  ok('choosing under Track sets it', s === 'recent' && s2 === 'cues' && s3 === 'move');
  // ---- lessons and sources: the new lines, no overflow; the script has its line
  for (const [vw, vh] of [[1100, 800], [720, 900], [400, 800]]) { await pn.setViewportSize({ width: vw, height: vh }); await pn.waitForTimeout(150);
    for (const v of ['lessons', 'sources']) { await pn.evaluate(v => __web.setView(v), v); await pn.waitForTimeout(120);
      const r = await pn.evaluate(v => { const e = document.getElementById(v === 'lessons' ? 'less' : 'srcs'); return { ovf: e.scrollWidth > e.clientWidth + 1, doc: document.documentElement.scrollWidth, w: innerWidth, dt: [...document.querySelectorAll('#srcs dt')].some(d => d.textContent === 'Two cues at each tie'), links: document.querySelectorAll('#srcs a[href]').length, marks: document.querySelectorAll('#srcs .nr').length, small: [...e.querySelectorAll('*')].filter(x => x.children.length === 0 && x.textContent.trim() && parseFloat(getComputedStyle(x).fontSize) < 13).length } }, v);
      ok(vw + ' ' + v + ': no overflow, nothing under 13 px', !r.ovf && r.doc <= r.w && r.dt && r.small === 0 && r.links === +(process.env.ORB_LINKS||50) && r.marks === +(process.env.ORB_MARKS||8), r) } }
  const dois = await pn.evaluate(() => { const dd = [...document.querySelectorAll('#srcs dt')].find(d => d.textContent === 'Two cues at each tie').nextElementSibling; return { links: [...dd.querySelectorAll('a')].map(a => a.getAttribute('href').replace('https://doi.org/', '')), marks: dd.querySelectorAll('.nr').length, plain: [...dd.querySelectorAll('a')].every(a => !a.target && !a.onclick) } });
  ok('the Sources entry links its five papers, two of them marked as not read in full', dois.links.join() === '10.1111/j.1439-0310.2012.02048.x,10.1016/bs.asb.2024.02.001,10.13156/ARAC.2012.15.7.235,10.1163/156853965X00129,10.1636/CB10-61.1,10.1636/CB10-61.1' && dois.marks === 2 && dois.plain, dois);
  await pn.setViewportSize({ width: 1280, height: 800 }); await pn.evaluate(() => __web.setView('scr')); await pn.waitForTimeout(300);
  const scr = await pn.evaluate(() => { const rows = [...document.querySelectorAll('#scl li')]; return { n: rows.length, l16: rows.filter(r => /Lesson 16/.test(r.textContent)).map(r => r.textContent.slice(0, 60)) } });
  ok('the script has lesson sixteen at its moment', scr.n === +(process.env.ORB_ROWS||527) && scr.l16.length === 1, scr);
  // ---- nothing moves: at each size the footer and each thing in it, the film area and the now box are as in v16, with Recent path and with Two cues
  const sizes = [[1440, 900], [1280, 800], [1200, 657], [1100, 800], [1024, 768], [1000, 700], [900, 600], [820, 800], [768, 1024], [720, 900], [699, 800], [640, 800], [600, 800], [480, 800], [414, 896], [400, 800], [390, 664], [375, 700], [360, 740], [360, 640], [340, 700], [320, 640], [740, 380]];
  const lay = p => p.evaluate(() => { __web.draw(); const R = e => { if (!e || e.hidden || !e.offsetParent) return null; const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] }, f = document.querySelector('footer');
    return { foot: R(f), kids: [...f.querySelectorAll('button,select,label,#stat')].map(e => R(e)).join('|'), cv: R(document.getElementById('cv')), nb: R(document.getElementById('nb')), trk: R(document.getElementById('trk')), doc: document.documentElement.scrollWidth, key: __web.cue ? __web.cue.key() : null } });
  const probs = []; let cases = 0, sameV = 0, cueSame = 0, keyIn = 0;
  for (const [w, hh] of sizes) { await pn.setViewportSize({ width: w, height: hh }); await po.setViewportSize({ width: w, height: hh });
    for (const view of ['web', 'tog']) { const set = ([view, trk]) => { const W = __web; W.setView(view); W.st.track = trk; document.getElementById('trk').value = trk; W.seek(444); W.st.playing = false; W.draw() };
      await pn.evaluate(set, [view, 'recent']); await po.evaluate(set, [view, 'recent']); await pn.waitForTimeout(30); const a = await lay(pn), c = await lay(po); cases++; const tag = w + 'x' + hh + ' ' + view;
      if (String(a.foot) === String(c.foot) && a.kids === c.kids && String(a.cv) === String(c.cv) && String(a.nb) === String(c.nb) && String(a.trk) === String(c.trk)) sameV++; else probs.push(tag + ': differs from v16 ' + JSON.stringify([c.foot, a.foot, c.trk, a.trk, c.cv, a.cv]));
      if (a.doc > w) probs.push(tag + ': overflow');
      await pn.evaluate(set, [view, 'cues']); await pn.waitForTimeout(30); const q = await lay(pn); if (String(q.foot) === String(a.foot) && q.kids === a.kids && String(q.cv) === String(a.cv) && String(q.trk) === String(a.trk)) cueSame++; else probs.push(tag + ': Two cues moves the footer ' + JSON.stringify([a.foot, q.foot, a.trk, q.trk]));
      if (q.key && q.key.x >= 0 && q.key.x + q.key.w <= w + 1) keyIn++; else probs.push(tag + ': key ' + JSON.stringify(q.key)) } }
  await pn.evaluate(() => { __web.st.track = 'recent'; document.getElementById('trk').value = 'recent' });
  ok('the footer and each thing in it, the film area and the now box are as in v16 in all ' + cases + ' cases', sameV === cases, sameV);
  ok('and choosing Two cues moves none of them; its key is on the page at each size', cueSame === cases && keyIn === cases && probs.length === 0, [cueSame, keyIn, probs.slice(0, 6)]);
  console.log('page errors:', JSON.stringify(pn.errs.slice(0, 3))); ok('no page errors', pn.errs.length === 0);
  console.log(fails ? fails + ' FAILED' : 'all passed'); await b.close();
})();
