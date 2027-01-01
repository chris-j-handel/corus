const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  for (const [w, h, on] of [[640, 760, 1], [640, 760, 0], [760, 760, 1]]) { const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
    await p.evaluate(on => { const $ = id => document.getElementById(id); if (on) { if ($('styo') && !$('styo').hidden) $('styo').click(); if ($('nbx').getAttribute('aria-pressed') !== 'true') $('nbx').click() } $('begin').hidden = true; __web.seek(430) }, on); await p.waitForTimeout(900);
    await p.screenshot({ path: `/tmp/mid_${w}_${on}.png` }); await p.close() }
  await b.close() })();
