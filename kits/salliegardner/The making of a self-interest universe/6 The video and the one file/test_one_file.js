// The one-file copy, opened from the file itself with every outside request refused: does it start, are the sheet's rows in, does her voice play, does the film's sound run?
const {chromium} = require('/opt/npm-tools/node_modules/playwright'); const path = require('path');
(async () => {
  const file = 'file://' + encodeURI(path.resolve(process.argv[2]));
  const b = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required']});
  const p = await b.newPage({viewport: {width: 1280, height: 800}}); const errs = [], refused = [], bad = [];
  p.on('pageerror', e => errs.push(String(e).slice(0, 200))); p.on('console', m => { if (m.type() === 'error') bad.push(m.text().slice(0, 160)); });
  await p.route('**/*', r => { const u = r.request().url(); if (/^(file|blob|data):/.test(u)) r.continue(); else { refused.push(u.slice(0, 60)); r.abort(); } });
  await p.goto(file, {waitUntil: 'domcontentloaded'});
  await p.waitForFunction(() => window.__web && window.__web.sim && window.__web.hld.init() && window.__web.snd.row(5).length > 1, null, {timeout: 20000});
  const before = await p.evaluate(() => ({title: document.title, held: !__web.st.playing, begin: !document.getElementById('begin').hidden, rows5: __web.snd.row(5).length, lessons: document.querySelectorAll('#less ol>li').length, nb: document.getElementById('nbh2').textContent}));
  await p.click('#begin'); await p.waitForTimeout(6000);
  const after = await p.evaluate(() => { const W = __web, V = W.vox.S, a = V.au; return {playing: W.st.playing, t: +W.st.t.toFixed(2), sound: W.snd.S.on, ctx: W.snd.S.ctx && W.snd.S.ctx.state, voiceOn: V.on, rec: V.rec,
    clip: a ? {src: a.src.slice(0, 12), paused: a.paused, at: +a.currentTime.toFixed(2), err: a.error ? a.error.code : null} : null, told: V.told, kept: V.blob.size, said: V.log.map(x => x[0] + ':' + x[6]).slice(0, 3)}; });
  await p.waitForTimeout(9000);
  const later = await p.evaluate(() => { const W = __web, V = W.vox.S, a = V.au; return {t: +W.st.t.toFixed(2), clipAt: a ? +a.currentTime.toFixed(2) : null, told: V.told, log: V.log.length, story: [...document.querySelectorAll('#styl li.now')].map(e => e.textContent)[0]}; });
  console.log('opened from the file:', JSON.stringify(before)); console.log('six seconds after Begin:', JSON.stringify(after)); console.log('nine seconds on:', JSON.stringify(later));
  console.log('page errors:', errs.length, errs.slice(0, 3), '| console errors:', bad.filter(x => !/fonts|ERR_FAILED|net::/.test(x)).slice(0, 3), '| outside requests refused:', [...new Set(refused)]);
  await b.close();
})();
