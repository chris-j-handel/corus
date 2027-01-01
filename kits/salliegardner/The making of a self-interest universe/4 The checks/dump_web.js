// the film's own web as numbers: stages, the stitches of the last stages, each radius with its crossings, the flies and their tremors
const {chromium} = require('/opt/npm-tools/node_modules/playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox']});
  const p = await (await b.newContext({viewport: {width: 1280, height: 800}})).newPage();
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto('http://127.0.0.1:8765/index.html'); await p.waitForFunction(() => window.__web && window.__web.sim && window.__web.snd.row(5).length > 1);
  const d = await p.evaluate(() => { const s = window.__web.sim, r3 = x => +x.toFixed(3);
    return {T: s.T, tGhost: s.tGhost, H: s.H.map(r3), stages: s.stages.map(g => ({id: g.id, name: g.name, t: r3(g.t), t1: r3(g.t1)})),
      R: s.R.map(r => ({i: r.i, ang: +r.ang.toFixed(5), len: r3(r.len)})),
      crossBy: s.crossBy.map(a => a.map(c => [c.no, r3(c.d), r3(c.t)])),
      stitches: s.stitches.map(r3), uturns: s.uturns.map(r3),
      nowAtStitch: s.stitches.map(x => { const w = s.nowAt(x + 1e-6); return [w.n, w.turn ? 1 : 0, s.stageAt(x + 1e-6).id]; }),
      prey: s.prey.map(P => ({t0: r3(P.t0), tHit: r3(P.tHit), tCut: P.tCut == null ? null : r3(P.tCut), tGone: P.tGone == null ? null : r3(P.tGone), tBack: P.tBack == null ? null : r3(P.tBack), no: P.no, ri: P.ri, bursts: P.bursts.map(x => x.map(r3)), dQ: r3(Math.hypot(P.Q[0] - s.H[0], P.Q[1] - s.H[1]))})),
      pulses: s.pulses.map(q => ({t0: r3(q.t0), t1: r3(q.t1), da: r3(Math.hypot(q.a[0] - s.H[0], q.a[1] - s.H[1])), db: r3(Math.hypot(q.b[0] - s.H[0], q.b[1] - s.H[1])), ang: +Math.atan2(q.a[0] - s.H[0], -(q.a[1] - s.H[1])).toFixed(4)})),
      twangs: s.twangs.length, rates: (s.rates || []).slice(0, 80)}; });
  fs.writeFileSync(process.argv[2], JSON.stringify(d)); console.log('stages', JSON.stringify(d.stages)); console.log('prey', JSON.stringify(d.prey)); console.log('pulses', d.pulses.length, JSON.stringify(d.pulses.slice(0, 4))); console.log('radii', d.R.length, 'crossings', d.crossBy.reduce((a, x) => a + x.length, 0));
  await b.close();
})();
