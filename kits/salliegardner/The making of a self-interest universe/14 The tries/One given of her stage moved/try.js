// One given of her stage is changed before she starts, and her web is worked out again by the page's own rules. What comes out is read, and a still is taken with her web complete.
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--force-color-profile=srgb']});
  const out = {};
  for (const name of process.argv.slice(2)) {
    const ctx = await browser.newContext({viewport: {width: 1728, height: 972}, deviceScaleFactor: 1});
    const page = await ctx.newPage(); const errs = [];
    page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
    await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    await page.goto(`http://127.0.0.1:8791/${name}/index.html`, {waitUntil: 'load'});
    await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.sim.T > 0, null, {timeout: 20000});
    const s = await page.evaluate(() => { const w = window.__web, s = w.sim, st = s.stages, by = id => st.find(x => x.id === id);
      const tips = s.R.map(r => r.tip), xs = tips.map(p => p[0]), ys = tips.map(p => p[1]);
      const sticky = by('sticky'), fin = st[st.findIndex(x => x.id === 'sticky') + 1];
      return {radii: s.N, ties: s.seq.length, folds: s.uturns.length, crossings: s.cross.length, lastNow: s.nowEnd(sticky.t + 1), laps: Math.max(...s.seq.map(e => e.L)) + 1,
        wide: Math.round(Math.max(...xs) - Math.min(...xs)), tall: Math.round(Math.max(...ys) - Math.min(...ys)), hub: s.H.map(Math.round),
        above: Math.round(s.H[1] - Math.min(...ys)), below: Math.round(Math.max(...ys) - s.H[1]),
        filmSeconds: Math.round(s.T), ownPace: Math.round(s.tauT), stages: st.map(x => x.id), tDone: fin ? fin.t : s.T}; });
    await page.evaluate(t => { const w = window.__web; w.seek(t + 0.5); w.draw && w.draw(); }, s.tDone);
    await page.waitForTimeout(400);
    await page.screenshot({path: `/tmp/breeze/${name}.png`});
    out[name] = Object.assign(s, {errors: errs.length, firstError: errs[0] || ''});
    await ctx.close();
  }
  await browser.close();
  console.log(JSON.stringify(out, null, 1));
})();
