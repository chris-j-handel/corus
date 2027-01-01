// Beside the film, nothing of it changed: read from its page the places of her radii, her frame, her sticky threads and each numbered tie.
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox']});
  const page = await (await browser.newContext({viewport: {width: 1728, height: 972}})).newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.goto('http://127.0.0.1:8797/index.html', {waitUntil: 'load'});
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.sim.T > 0, null, {timeout: 20000});
  const out = await page.evaluate(() => {
    const s = window.__web.sim, r2 = v => Array.isArray(v) ? v.map(x => +(+x).toFixed(2)) : v;
    const kinds = {};
    for (const th of s.threads) kinds[th.kind] = (kinds[th.kind] || 0) + 1;
    return {
      T: s.T, H: r2(s.H), N: s.N,
      Rkeys: Object.keys(s.R[0]),
      R: s.R.map(r => ({ang: r.ang, u: r.u, tip: r2(r.tip), rin: r.rin, s: r.s})),
      kinds,
      threadKeys: Object.keys(s.threads[0]),
      lines: s.threads.filter(th => th.kind !== 'sticky' && Array.isArray(th.a) && Array.isArray(th.b)).map(th => ({k: th.kind, a: r2(th.a), b: r2(th.b), t0: th.t0, t1: th.t1 == null ? null : th.t1})),
      sticky: s.threads.filter(th => th.kind === 'sticky').map(th => ({no: th.no == null ? null : th.no, a: Array.isArray(th.a) ? r2(th.a) : null, b: Array.isArray(th.b) ? r2(th.b) : null, ri: th.ri, t0: th.t0})),
      cross: s.cross.map(c => ({no: c.no, ri: c.ri, d: +c.d.toFixed(2), p: r2(c.p), t: c.t})),
      stages: s.stages.map(g => ({t: g.t, t1: g.t1, id: g.id, name: g.name})),
      priKeys: Object.keys(s.pri[0]),
      pri: s.pri.map(p => ({k: p.k, i: p.i, L: p.L, hp: p.hp ? 1 : 0, p: Array.isArray(p.p) ? r2(p.p) : p.p, t: p.t})),
    };
  });
  fs.writeFileSync('/tmp/orch/web.json', JSON.stringify(out));
  console.log('errors', errs.length, 'radii', out.R.length, 'Rkeys', out.Rkeys.join(','), 'kinds', JSON.stringify(out.kinds), 'lines', out.lines.length, 'sticky', out.sticky.length, 'cross', out.cross.length, 'pri', out.pri.length);
  console.log('threadKeys', out.threadKeys.join(','), '| priKeys', out.priKeys.join(','));
  console.log('H', JSON.stringify(out.H), 'cross0', JSON.stringify(out.cross[0]), 'cross440', JSON.stringify(out.cross[440]), 'stages', JSON.stringify(out.stages.map(g => [g.id, +g.t.toFixed(1)])));
  await browser.close();
})();
