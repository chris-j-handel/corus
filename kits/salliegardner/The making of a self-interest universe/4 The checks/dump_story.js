const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 800 } });
  await p.goto(process.env.ORB_URL || 'http://127.0.0.1:8765/index.html'); await p.waitForFunction(() => window.__web && window.__web.sim);
  const out = await p.evaluate(() => {
    const w = window.__web, sim = w.sim, rows = [...document.querySelectorAll('#sty li')].map(li => li.textContent);
    const caps = sim.caps.map((c, i) => ({ i, t: +c.t.toFixed(2), tau: +sim.tau(c.t).toFixed(1), s: c.s, k: c.k, row: rows[i] }));
    const stages = sim.stages.map(g => ({ id: g.id, t: +g.t.toFixed(2), t1: +g.t1.toFixed(2), tau: +sim.tau(g.t).toFixed(1), tau1: +sim.tau(g.t1).toFixed(1) }));
    return { caps, stages, T: sim.T, tauT: sim.tauT, tGhost: sim.tGhost, prey: sim.prey.map(P => ({ no: P.no, tHit: +P.tHit.toFixed(1), tau: +sim.tau(P.tHit).toFixed(1) })), nrows: rows.length };
  });
  console.log(JSON.stringify(out));
  await b.close();
})();
