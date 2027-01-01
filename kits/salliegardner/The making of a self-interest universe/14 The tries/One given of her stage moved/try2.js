// Clean stills of each web complete, and one look at the now box past 440 in the wider web.
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const CSS = `#begin,#styc,#styo,#snd,#sgx,#vox,#tgn{display:none!important}*{cursor:none!important}`;
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--force-color-profile=srgb']});
  for (const name of ['calm', 'wider', 'higher', 'lower']) {
    const ctx = await browser.newContext({viewport: {width: 1728, height: 972}, deviceScaleFactor: 1});
    const page = await ctx.newPage(); const errs = [];
    page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
    await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    await page.goto(`http://127.0.0.1:8791/${name}/index.html`, {waitUntil: 'load'});
    await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.sim.T > 0, null, {timeout: 20000});
    await page.addStyleTag({content: CSS});
    const info = await page.evaluate(() => { const w = window.__web, s = w.sim, st = s.stages, fin = st[st.findIndex(x => x.id === 'sticky') + 1];
      const late = s.pri[s.pri.length - 12]; return {tDone: fin.t, tLate: late.t}; });
    await page.evaluate(t => { const w = window.__web; w.seek(t - 0.4); w.draw && w.draw(); }, info.tDone);
    await page.waitForTimeout(500);
    await page.screenshot({path: `/tmp/breeze/${name}_done.png`});
    if (name === 'wider') { await page.evaluate(t => { const w = window.__web; w.seek(t + 0.05); w.draw && w.draw(); }, info.tLate); await page.waitForTimeout(500); await page.screenshot({path: `/tmp/breeze/wider_late.png`}); }
    console.log(name, JSON.stringify(info), 'errors', errs.length, errs[0] || '');
    await ctx.close();
  }
  await browser.close();
})();
