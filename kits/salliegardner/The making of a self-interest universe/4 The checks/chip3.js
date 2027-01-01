// the Sound button with its longer labels: inside the canvas, clear of the story box, the Story and Next buttons and the script panel, in each view and size
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required']}); let bad = 0;
  for (const [w, h] of [[360, 740], [360, 640], [390, 664], [400, 800], [640, 800], [720, 900], [860, 800], [900, 600], [1000, 700], [1100, 800], [1200, 657], [1440, 900], [740, 380]]) {
    const pg = await b.newPage({viewport: {width: w, height: h}}); await pg.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    await pg.goto('http://127.0.0.1:8765/index.html'); await pg.waitForFunction(() => window.__web && window.__web.sim && window.__web.snd.row(5).length > 1);
    await pg.evaluate(() => { __web.st.playing = false; __web.seek(420); });
    const out = [];
    for (const mode of [1, 2]) { await pg.evaluate(m => __web.snd.set(m), mode); await pg.waitForTimeout(120);
      for (const view of ['web', 'follow', 'tog', 'scr']) for (const story of [true, false]) {
        await pg.evaluate(([v, s]) => { __web.setView(v); const o = document.getElementById('styo'), c = document.getElementById('styc'); if (s && !o.hidden) o.click(); if (!s && o.hidden) c.click(); __web.draw(); }, [view, story]); await pg.waitForTimeout(60);
        const r = await pg.evaluate(() => { const R = id => { const e = document.getElementById(id); if (!e || e.hidden || getComputedStyle(e).display === 'none') return null; const q = e.getBoundingClientRect(); return [q.left, q.top, q.right, q.bottom].map(Math.round); };
          const s = R('snd'), cv = R('cv'), hit = (a, b) => a && b && a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3];
          const top = document.elementFromPoint((s[0] + s[2]) / 2, (s[1] + s[3]) / 2);
          return {label: document.getElementById('snd').textContent, snd: s, w: s[2] - s[0], inCv: s[0] >= cv[0] && s[2] <= cv[2] && s[1] >= cv[1] && s[3] <= cv[3], sty: hit(s, R('sty')), styo: hit(s, R('styo')), tgn: hit(s, R('tgn')), scp: hit(s, R('scp')), top: top && top.id, oneLine: s[3] - s[1] <= 46}; });
        const okk = r.inCv && !r.sty && !r.styo && !r.tgn && !r.scp && r.top === 'snd' && r.oneLine; if (!okk) { bad++; out.push(view + (story ? '+story' : '') + ' ' + JSON.stringify(r)); } }
      if (mode === 2 && (w === 360 && h === 740 || w === 1100 || w === 740)) for (const v of ['web', 'tog']) { await pg.evaluate(v => { __web.setView(v); const o = document.getElementById('styo'); if (!o.hidden) o.click(); __web.draw(); }, v); await pg.waitForTimeout(80); await pg.screenshot({path: `chip3_${w}_${v}.jpg`, type: 'jpeg', quality: 80}); } }
    console.log(w + 'x' + h, out.length ? out.join('\n   ') : 'ok (' + await pg.evaluate(() => document.getElementById('snd').getBoundingClientRect().width | 0) + ' px wide when held)'); await pg.close(); }
  console.log(bad ? 'PROBLEMS ' + bad : 'all clear'); await b.close();
})();
