// Beside the film, nothing of it changed: read from its page, for each of her ties, its radius, its lap, and whether it is a fold's tie.
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox']});
  const page = await (await browser.newContext({viewport: {width: 1728, height: 972}})).newPage();
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.goto('http://127.0.0.1:8797/index.html', {waitUntil: 'load'});
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.sim.T > 0, null, {timeout: 20000});
  const out = await page.evaluate(() => { const s = window.__web.sim; return {keys: Object.keys(s.pri[0]), n: s.pri.length, N: (s.R || []).length, pri: s.pri.map(p => ({i: p.i, L: p.L, hp: p.hp ? 1 : 0, k: p.k, n: p.n, num: p.num, t: p.t}))}; });
  fs.writeFileSync('/tmp/alive/pri.json', JSON.stringify(out));
  console.log('ties', out.n, 'keys', out.keys.join(','), JSON.stringify(out.pri.slice(4, 9)));
  await browser.close();
})();
