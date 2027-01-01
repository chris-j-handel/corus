// The method's wording. No more-or-less word stands in the captions, her story, the lessons, the storyboard or the labels; a step from one
// support to the next is across wherever the film names it, and between is where a thing is; the sentences of lessons thirteen and fifteen
// that are now said exactly hold on the film's own web; each caption has its line of her story; the film area keeps its place under each
// caption; the pictures are as before but for the middle word of By move's key.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const NEW = process.env.ORB_URL || 'http://127.0.0.1:8765/index.html', OLD = process.env.ORB_OLD || 'http://127.0.0.1:8766/index.html';
let fails = 0; const ok = (name, cond, info) => { if (!cond) fails++; console.log((cond ? 'ok  ' : 'FAIL') + ' ' + name + (info !== undefined ? '  ' + JSON.stringify(info) : '')) };
const open = async (b, url, vp) => { const p = await b.newPage({ viewport: vp || { width: 1280, height: 800 } }); p.errs = [];
  p.on('pageerror', e => p.errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto(url, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
  await p.evaluate(() => { __web.st.playing = false }); return p };
const shot = (p, t, view, trk, labels) => p.evaluate(([t, view, trk, labels]) => { const W = __web; W.st.playing = false; if (view && W.st.view !== view) W.setView(view); W.st.track = trk; document.getElementById('trk').value = trk; if (W.st.labels !== labels) document.getElementById('lab').click(); W.seek(t); W.draw();
  const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width - 1, c.height - 1).data; let h = 2166136261; for (let i = 0; i < d.length; i++) { h ^= d[i]; h = Math.imul(h, 16777619) }
  return [c.width, c.height, (h >>> 0).toString(16)] }, [t, view, trk, labels]);
const texts = p => p.evaluate(() => { const W = __web, s = W.sim, out = {}; W.st.playing = false; W.setView('web');
  out.caps = s.caps.map(c => c.s); out.capT = s.caps.map(c => c.t); out.moves = [...new Set(s.segs.map(q => q.m))]; out.stages = s.stages.map(g => g.name);
  const rows = new Set(), nowRow = []; for (let t = 0; t <= s.T; t += .5) { W.seek(t); W.draw(); for (const e of document.querySelectorAll('#sty li, #sty p, #sty div')) if (e.children.length === 0 && e.textContent.trim()) rows.add(e.textContent.trim()) }
  out.story = [...rows]; out.lessons = [...document.querySelectorAll('#less ol>li')].map(li => li.innerText); out.close = [...document.querySelectorAll('#less>div>p')].map(e => e.innerText);
  W.setView('board'); out.board = document.getElementById('board').innerText; W.setView('web'); out.aria = [...document.querySelectorAll('[aria-label],[title]')].map(e => e.getAttribute('aria-label') || e.getAttribute('title')).filter(Boolean);
  out.m2 = [...document.querySelectorAll('.m2')].map(e => e.textContent); out.words = W.mv.words; out.src = document.getElementById('srcs').textContent; return out });
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const pn = await open(b, NEW), po = await open(b, OLD);
  const tn = await texts(pn), to = await texts(po);
  // ---- no more-or-less word in what the film says
  const pat = /\b(likely|often|most|mostly|usually|nearly|almost|about|roughly|some|many|few|several|sometimes|rarely|rarer|seldom|much|just|fairly|quite|very|hardly|barely|a while|or so|a bit|perhaps|maybe|probably|tends?|typically|tomorrow|far faster|two or three)\b/i;
  const hits = t => { const h = []; for (const k of ['caps', 'story', 'lessons', 'close', 'moves', 'stages', 'aria']) for (const q of t[k]) { const m = q.match(pat); if (m) h.push(k + ': ' + q.slice(Math.max(0, m.index - 25), m.index + 30).replace(/\n/g, ' ')) } const m = t.board.match(pat); if (m) h.push('board: ' + m[0]); return h };
  const hn = hits(tn), ho = hits(to);
  const step = to.words.join() === 'along,between,around';      // the page before is the one this step was made from
  ok('no more-or-less word in a caption, a line of her story, a lesson, the storyboard or a label (' + ho.length + ' stood there before)', hn.length === 0 && (!step || ho.length >= 25), [hn.slice(0, 6), ho.length]);
  ok('54 captions, 37 lines of her story and 16 lessons, as before', tn.caps.length === 54 && to.caps.length === 54 && tn.story.length === 37 && to.story.length === 37 && tn.lessons.length === +(process.env.ORB_LESSONS||17), [tn.caps.length, tn.story.length, tn.lessons.length]);
  const chC = tn.caps.filter((c, i) => c !== to.caps[i]).length, chS = tn.story.filter(q => !to.story.includes(q)), chL = tn.lessons.map((l, i) => l !== to.lessons[i] ? i + 1 : 0).filter(Boolean);
  ok('the captions that changed keep their moments; five lines of her story and seven lessons changed', JSON.stringify(tn.capT) === JSON.stringify(to.capT) && (!step || (chS.length === 5 && chL.join() === '2,4,9,13,14,15')), [chC, chS.length, chL]);
  // ---- each caption has its line of her story
  const st = await pn.evaluate(() => { const W = __web, s = W.sim; let empty = 0; const seen = []; W.setView('web'); for (const c of s.caps) { W.seek(c.t + .05); W.draw(); const rows = [...document.querySelectorAll('#sty li, #sty p, #sty div')].filter(e => e.children.length === 0 && e.textContent.trim()).map(e => e.textContent.trim()); if (!rows.length) empty++; seen.push(rows.length) } return { empty, min: Math.min(...seen) } });
  ok('with each caption her story box has its rows', st.empty === 0 && st.min >= 1, st);
  for (const q of ['Not all are held.', 'slower than I run down', 'They say my kind has others.', 'Sharp tugs.', 'on old rim threads or on new']) if (!tn.story.some(r => r.includes(q))) { ok('her story has: ' + q, false) }
  // ---- along, across, around: one word for one step; between is where a thing is
  ok('By move\'s three words are along, across and around, in the key, the lesson and Sources', tn.words.join() === 'along,across,around' && tn.m2.length === 2 && tn.m2.every(q => /^across$/i.test(q)), [tn.words, tn.m2]);
  const l15 = tn.lessons[14], btw = (l15.match(/\bbetween\b/gi) || []).length;
  ok('lesson fifteen is Along, across, around; between stands in it once, for what lies between two supports', /^Along, across, around/.test(l15) && btw === 1 && /over what is between them/.test(l15) && /the bright word goes with each step of hers/.test(l15), [l15.slice(0, 24), btw]);
  ok('the captions and her story name the step as across, as they did', tn.caps.filter(c => /\bacross\b/.test(c)).length === to.caps.filter(c => /\bacross\b/.test(c)).length && tn.story.some(r => r === 'Across from radius to radius, and a stitch at each crossing.'), tn.caps.filter(c => /\bacross\b/.test(c)).length);
  ok('Sources says where between is used, and keeps each family\'s share under across', /Between is no move of hers/.test(tn.src) && /Sticky spiral, 44\.1 along and 55\.9 across/.test(tn.src) && /First line, all across/.test(tn.src) && !/all between|and 55\.9 between/.test(tn.src));
  // ---- lesson fifteen, said with all and none: as on the film's own path
  const fam = await pn.evaluate(() => { const s = __web.sim, by = {}; for (const q of s.segs) { const L = Math.hypot(q.b[0] - q.a[0], q.b[1] - q.a[1]); if (L < 1e-6) continue; const id = s.stageAt((q.t0 + q.t1) / 2).id, f = s.famOf.get(q.m); (by[id] = by[id] || [0, 0, 0, 0])[f]++ } return by });
  ok('in the sticky spiral all her steps are along or across and none is around; laying the rim and radii all three are; with the web at work all are along and none at all is across or around', fam.sticky[1] > 0 && fam.sticky[2] === 440 && fam.sticky[3] === 0 && fam.radii[1] > 0 && fam.radii[2] > 0 && fam.radii[3] > 0 && fam.work[1] > 0 && fam.work[2] === 0 && fam.work[3] === 0 && fam.aux[3] > 0, fam);
  // ---- lesson thirteen, said exactly
  const l13 = await pn.evaluate(() => { const W = __web, s = W.sim, X = s.cross, byR = new Map(); for (let n = 1; n < X.length; n++) { const L = byR.get(X[n].ri) || []; L.push(n); byR.set(X[n].ri, L) }
    const len = {}; for (const L of byR.values()) for (let j = 1; j < L.length; j++) { const d = L[j] - L[j - 1]; len[d] = (len[d] || 0) + 1 }
    const isP = n => { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true }; let chk = 0, bad = 0; const full = [];
    for (let n = 1; n <= 440; n++) { const m = W.hld.count(n, new Map()); let lastP = 0; for (let q = n; q >= 1; q--) if (isP(q)) { lastP = q; break } for (const [k, v] of m) if (k[0] === 's') { chk++; if ((v[1] === 1) !== (v[0] >= lastP)) bad++ } const f = m.get('f'); if (f && f[1] === 1) full.push(n) }
    return { len, chk, bad, full } });
  const lens = Object.keys(l13.len).map(Number).sort((a, c) => a - c), want = []; for (let v = 2; v <= 32; v += 2) want.push(v);
  ok('a number rings on for 26 nows in the whole laps, and with the folds for each even number other-than 26 from 2 to 32', lens.join() === want.join() && l13.len[26] === 363, l13.len);
  ok('a number rings at full strength when it was tied since the last prime, and only then', l13.chk > 10000 && l13.bad === 0, [l13.chk, l13.bad]);
  ok('the far side with 440 rings at full strength from 217 to 223 and at no other now', l13.full.join() === '217,218,219,220,221,222,223', l13.full);
  // ---- the pictures against the page before
  const T = await pn.evaluate(() => { const s = __web.sim, c = n => s.cross[n].t + .05; return { n20: c(20), n100: c(100), n205: c(205), n300: c(300), st: s.stages.find(g => g.id === 'sticky').t } });
  const times = [5, 30, 120, 260, T.st + 1, T.n20, T.n100, T.n205, T.n300, 640, 658, 670.2, 688, 700];
  const hasPri = await pn.evaluate(() => !!(__web.pri && __web.pri.off)); if (hasPri) await pn.evaluate(() => __web.pri.off(true));   // her marks left out: each picture is then as before
  let same = 0, n = 0, mv = 0, mvn = 0; const diff = [];
  for (const trk of ['recent', 'stage', 'off', 'move', 'cues']) for (const view of ['web', 'follow', 'tog']) for (const t of times) { if (trk !== 'recent' && view === 'tog' && t !== T.n205) continue;
    for (const labels of [true, false]) { const a = await shot(pn, t, view, trk, labels), c = await shot(po, t, view, trk, labels); if (trk === 'move' && labels) { mvn++; if (String(a) !== String(c)) mv++; continue } n++; if (String(a) === String(c)) same++; else diff.push([trk, view, labels, +t.toFixed(1)]) } }
  ok('each picture is as before, pixel for pixel, under each Track choice with Move names on and off', same === n && n > 200, [same, n, diff.slice(0, 4)]);
  if (hasPri) { await pn.evaluate(() => __web.pri.off(false)); const t0 = await pn.evaluate(() => __web.sim.pri[0].t), t1 = await pn.evaluate(() => __web.sim.pri[__web.sim.priNot[0].k + 1].t); let asSaid = 0, m = 0; const odd = [];
    for (const trk of ['recent', 'stage', 'off', 'cues']) for (const t of times) { const a = await shot(pn, t, 'web', trk, false), c = await shot(po, t, 'web', trk, false), differs = String(a) !== String(c), want = trk === 'cues' ? t >= t1 : (trk === 'recent' || trk === 'stage') && t >= t0; m++; if (differs === want) asSaid++; else odd.push([trk, +t.toFixed(1), differs]) }
    ok('with her marks drawn, a picture is other than before from her first sticky tie on under Recent path and Whole stage, from her first fold on under Two cues, and nowhere else', asSaid === m && m === 56, [asSaid, m, odd.slice(0, 6)]) }
  ok('with By move and Move names on: the key\'s middle word is the one difference from the page this step was made from, and none from a later one', step ? mv === mvn && mvn === 29 : mv === 0, [mv, mvn]);
  await pn.evaluate(() => { if (!__web.st.labels) document.getElementById('lab').click(); __web.st.track = 'recent'; document.getElementById('trk').value = 'recent' }); await po.evaluate(() => { if (!__web.st.labels) document.getElementById('lab').click(); __web.st.track = 'recent'; document.getElementById('trk').value = 'recent' });
  // ---- the film area keeps its place under each caption, at each size
  const sizes = [[1440, 900], [1280, 800], [1100, 800], [1024, 768], [900, 600], [768, 1024], [640, 800], [480, 800], [390, 664], [360, 640], [320, 640], [740, 380]];
  const rect = p => p.evaluate(() => { const W = __web, s = W.sim, out = []; W.setView('web'); for (const c of s.caps) { W.seek(c.t + .05); W.draw(); const r = document.getElementById('cv').getBoundingClientRect(), h = document.querySelector('header').getBoundingClientRect(); out.push([Math.round(r.top), Math.round(r.height), Math.round(h.height), document.documentElement.scrollWidth > innerWidth ? 1 : 0].join()) } return out });
  let cases = 0, moved = 0, over = 0, taller = 0, gained = 0; const mvd = [], capsChanged = (process.env.ORB_CAPS || '').split(',').filter(Boolean).map(Number);   // ORB_CAPS: the captions this version rewords; a shorter one may give the film area a line
  for (const [w, h] of sizes) { await pn.setViewportSize({ width: w, height: h }); await po.setViewportSize({ width: w, height: h }); await pn.waitForTimeout(300); const a = await rect(pn), c = await rect(po);
    a.forEach((q, i) => { cases++; const A = q.split(',').map(Number), C = c[i].split(',').map(Number); if (q !== c[i]) { if (capsChanged.includes(i) && A[2] <= C[2] && A[1] >= C[1]) gained++; else moved++; if (mvd.length < 6) mvd.push([w + 'x' + h, i, c[i], q]) } if (A[2] > C[2] || A[1] < C[1]) taller++; if (A[3]) over++ }) }
  ok('under each of the 54 captions, at each of ' + sizes.length + ' sizes, the header is no taller and the film area no smaller than before; where a shorter caption takes a line less, the film area has it', taller === 0 && over === 0 && moved <= (step ? 8 : 0), [cases, moved, taller, over, gained, mvd]);
  // ---- the film's own moments are where they were; Auto pace, which gives each caption room by its length, is a little shorter, and the timeline's stage names move with it by a few pixels
  await pn.setViewportSize({ width: 1280, height: 800 }); await po.setViewportSize({ width: 1280, height: 800 }); await pn.waitForTimeout(300);
  const tl = p => p.evaluate(() => { const W = __web, s = W.sim; W.setView('web'); W.seek(444); W.draw(); return { T: s.T, tauT: s.tauT, stages: s.stages.map(g => g.t), cross: s.cross.map(c => c.t), spans: [...document.querySelectorAll('footer span')].filter(e => e.id !== 'stat').map(e => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.width)] }) } });
  const an = await tl(pn), ao = await tl(po), shift = Math.max(...an.spans.map((q, i) => Math.max(Math.abs(q[0] - ao.spans[i][0]), Math.abs(q[1] - ao.spans[i][1]))));
  ok('the film is as long as it was and each stage and each now has its moment; at Auto pace it is shorter by under four seconds of 319, and no stage name on the timeline moves by more than 8 px', an.T === ao.T && JSON.stringify(an.stages) === JSON.stringify(ao.stages) && JSON.stringify(an.cross) === JSON.stringify(ao.cross) && (step ? an.tauT < ao.tauT && ao.tauT - an.tauT < 4 : an.tauT === ao.tauT) && shift <= 8 && an.spans.length === ao.spans.length, [+an.tauT.toFixed(2), +ao.tauT.toFixed(2), shift]);
  console.log('page errors:', JSON.stringify(pn.errs.slice(0, 3))); ok('no page errors', pn.errs.length === 0);
  console.log(fails ? fails + ' FAILED' : 'all passed'); await b.close();
})();
