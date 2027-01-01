const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  for (const [w, h] of [[640, 760], [560, 760], [390, 760]]) { const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
    await p.evaluate(() => { const $ = id => document.getElementById(id); if ($('styo') && !$('styo').hidden) $('styo').click(); if ($('nbx').getAttribute('aria-pressed') !== 'true') $('nbx').click() }); await p.waitForTimeout(700);
    const o = await p.evaluate(() => { const R = e => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] }, $ = id => document.getElementById(id); return { cv: R($('cvw')), nb: R($('nb')), sty: R($('sty')), story: __web.st.story, nowbox: __web.st.nowbox } });
    console.log(w + 'x' + h, JSON.stringify(o)); await p.screenshot({ path: `/tmp/allon_${w}.png` }); await p.close() }
  await b.close() })();
