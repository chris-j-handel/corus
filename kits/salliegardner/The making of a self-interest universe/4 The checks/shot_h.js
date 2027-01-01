const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  for (const [w, h, hide, t] of [[1280, 800, 0, 0], [1280, 800, 1, 330], [860, 760, 0, 330], [640, 760, 0, 330]]) { const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
    await p.evaluate(([hide, t]) => { const $ = id => document.getElementById(id); if (hide) $('styc').click(); if (t) { $('begin').hidden = true; __web.seek(t) } }, [hide, t]); await p.waitForTimeout(800);
    await p.screenshot({ path: `/tmp/h_${w}_${hide}.png`, clip: { x: 0, y: 0, width: w, height: Math.min(h, 420) } }); await p.close() }
  await b.close() })();
