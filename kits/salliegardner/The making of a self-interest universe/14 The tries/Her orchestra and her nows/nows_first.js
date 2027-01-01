// Beside the film: its page sent to each of her 441 nows in turn, reading the words of the zones in the now box and her story. No picture taken.
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox']});
  const ctx = await browser.newContext({viewport: {width: 1728, height: 972}});
  const page = await ctx.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await page.goto('http://127.0.0.1:8797/index.html', {waitUntil: 'load'});
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.sim.T > 0, null, {timeout: 20000});
  await page.addStyleTag({content: `*,*::before,*::after{transition:none!important;animation:none!important}`});
  await page.waitForTimeout(1800);
  const n = await page.evaluate(() => window.__web.sim.pri.length);
  const rows = [];
  for (let k = 0; k < 6; k++) {
    rows.push(await page.evaluate(k => {
      const w = window.__web; w.seek(w.sim.pri[k].t + 0.02); w.draw && w.draw();
      const tx = id => { const el = document.getElementById(id); return el ? (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ') : null; };
      return {k, head: tx('nbh2'), q1: tx('npq1'), q2: tx('npq2'), out: tx('npo'), text: tx('nbr'), why: tx('nbw'), legs: [...document.querySelectorAll('#e8l > *')].map(el => el.getAttribute('class') || '').join(',') + ' / ' + tx('e8s'),
              story: [...document.querySelectorAll('#styl li')].filter(li => /(^| )now( |$)/.test(li.className)).map(li => li.textContent.trim()).join(' | '),
              source: [...document.querySelectorAll('#prov b')].filter(b => b.classList.contains('on')).map(b => b.className.replace(' on', '').trim()).join(','), stage: tx('stgn')};
    }, k));
  }
  fs.writeFileSync('/tmp/alive/nows_first.json', JSON.stringify({n, rows, errs}));
  await browser.close();
  console.log('priors', n, 'rows', rows.length, 'errors', errs.length, '| first', rows[0].head, '| last', rows[rows.length - 1].head);
  console.log(JSON.stringify(rows[220]).slice(0, 700));
})();
