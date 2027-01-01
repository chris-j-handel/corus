const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  for (const [w, h] of [[1280, 800], [390, 800]]) { const p = await b.newPage({ viewport: { width: w, height: h } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 }); await p.waitForTimeout(900);
    await p.screenshot({ path: `/tmp/open_${w}.png` });
    const o = await p.evaluate(() => { const W = __web, R = e => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] }, hd = document.querySelector('header');
      return { playing: W.st.playing, t: W.st.t, strings: W.st.strings, six: W.st.six, labels: W.st.labels, nowbox: W.st.nowbox, story: W.st.story, snd: [document.getElementById('snd').textContent, W.snd.S.on], vox: [document.getElementById('vox').getAttribute('aria-pressed'), W.vox.S.on], begin: !document.getElementById('begin').hidden, play: document.getElementById('play').textContent,
        header: R(hd), tbox: R(document.getElementById('tbox')), cap: getComputedStyle(document.getElementById('cap')).display, over: document.documentElement.scrollWidth > innerWidth, cv: R(document.getElementById('cvw')) } });
    console.log(w + 'x' + h, JSON.stringify(o), errs.slice(0, 2)); await p.close() }
  await b.close() })();
