// the held setting: does the page load, and what does its state say at some moments
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required']});
  const p = await (await b.newContext({viewport: {width: 1280, height: 800}})).newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error' && !/fonts\.g|ERR_FAILED|ERR_TUNNEL/.test(m.text())) errs.push('console: ' + m.text().slice(0, 200)); });
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto('http://127.0.0.1:8765/index.html'); await p.waitForFunction(() => window.__web && window.__web.sim && window.__web.snd.row(5).length > 1);
  const r = await p.evaluate(() => { const W = window.__web, s = W.sim, H = W.hld; const show = t => { const m = H.state(t); return [...m].map(([k, v]) => k + '=' + v[0] + '@' + v[1].toFixed(2) + (v[2] ? '/' + v[2] : '')).join(' '); };
    const tOf = n => s.stitches.find(x => { const w = s.nowAt(x + 1e-6); return s.stageAt(x + 1e-6).id === 'sticky' && w.n === n && !w.turn; }) + .01;
    return {init: H.init(), fin: H.S.fin, pan: H.S.pan.slice(0, 6), pulses: H.S.pul.map(q => [q.ri, q.list.map(c => c.no).join(',')]).slice(0, 2).concat(H.S.pul.slice(12, 14).map(q => [q.ri, q.list.map(c => c.no).join(',')])),
      label: document.getElementById('snd').textContent, title: document.getElementById('snd').title,
      early: show(100), n0: show(tOf(0)), n1: show(tOf(1)), n4: show(tOf(4)), n20: show(tOf(20)), n220: show(tOf(220)).slice(0, 900), n440: show(tOf(440)).slice(-260), fin1: show(655).slice(-90), fin2: show(657), rest: show(665),
      fly1: show(669.7), pulse1: show(670.2), pulse1b: show(670.3), run1: show(673.75), wrap: show(675), back: show(677.2), fly2: show(686.7), pulse2: show(687.1), pulse2b: show(687.2), run2: show(689.3), end: show(705)}; });
  for (const [k, v] of Object.entries(r)) console.log(k.padEnd(8), typeof v === 'string' ? v : JSON.stringify(v));
  console.log('errors', JSON.stringify(errs)); await b.close();
})();
