// The title and the line beside the subtitle, as the user gave them: what the header says, that the changing label still changes, and what the longer
// text costs in height at each window size, against the same page with the earlier words (ORB_OLD).
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const NEW = process.env.ORB_URL || 'http://127.0.0.1:8765/index.html', OLD = process.env.ORB_OLD || 'http://127.0.0.1:8766/a.html';
let fails = 0; const ok = (name, cond, info) => { if (!cond) fails++; console.log((cond ? 'ok  ' : 'FAIL') + ' ' + name + (info !== undefined ? '  ' + JSON.stringify(info) : '')) };
const open = async (b, url) => { const p = await b.newPage({ viewport: { width: 1280, height: 800 } }); p.errs = []; p.on('pageerror', e => p.errs.push(String(e))); await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await p.goto(url, { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 }); await p.evaluate(() => { __web.st.playing = false }); return p };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const pn = await open(b, NEW), po = await open(b, OLD);
  const txt = await pn.evaluate(() => ({ title: document.title, h1: document.querySelector('h1').textContent, sub: document.getElementById('sub').textContent, src: document.getElementById('src').childNodes[0].textContent + document.querySelector('#src i').textContent, meta: document.querySelector('meta[name="claude:search"]').content.slice(0, 48), old: document.documentElement.innerHTML.includes('Webbing a universe is aiming') || document.documentElement.innerHTML.includes('After the garden cross spider') }));
  ok('the title, in the tab and on the page; the subtitle as it was; the line as given', txt.title === 'Aiming a self-interest universe' && txt.h1 === 'Aiming a self-interest universe' && txt.sub === 'Observing the inception of a living interest network' && txt.src === 'Cohering with all observings of garden cross spider, Araneus diadematus' && /^Aiming a self-interest universe: an animated/.test(txt.meta) && !txt.old, txt);
  // the changing label still tells how far each caption goes
  const labs = await pn.evaluate(() => { const W = __web, s = W.sim, seen = {}; W.setView('web'); for (let t = 0; t <= s.T; t += .5) { W.seek(t); W.draw(); const e = document.querySelector('#prov b.on'); if (e) seen[e.textContent] = (seen[e.textContent] || 0) + 1 } return seen });
  ok('the label after the line still changes with the captions', Object.keys(labs).length === 3 && labs['· reported behaviour'] > 0 && labs['· reported, simplified here'] > 0 && labs['· this film’s own assumption'] > 0, labs);
  const dd = await pn.evaluate(() => { const d = [...document.querySelectorAll('#srcs dt')].find(e => e.textContent === 'The label beside the title'); return d.nextElementSibling.textContent });
  ok('Sources says what the line is', /is this film’s aiming/.test(dd) && /paper by paper/.test(dd), dd.slice(0, 260));
  // the header at each size
  const sizes = [[1920, 1080], [1440, 900], [1280, 800], [1200, 657], [1100, 800], [1024, 768], [1000, 700], [900, 600], [820, 800], [768, 1024], [720, 900], [699, 800], [640, 800], [600, 800], [480, 800], [414, 896], [400, 800], [390, 664], [375, 700], [360, 740], [360, 640], [340, 700], [320, 640], [740, 380]];
  const lay = p => p.evaluate(() => { __web.draw(); const R = e => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)] }, lines = e => { const rg = document.createRange(); rg.selectNodeContents(e); const ys = new Set([...rg.getClientRects()].filter(r => r.width > 1).map(r => Math.round(r.top / 4))); return ys.size };
    const h1 = document.querySelector('h1'), src = document.getElementById('src'), hd = document.querySelector('header');
    return { head: R(hd)[3], cv: R(document.getElementById('cv')), foot: R(document.querySelector('footer'))[3], h1Lines: lines(h1), srcLines: lines(src), doc: document.documentElement.scrollWidth, h1r: R(h1), srcr: R(src), stg: R(document.getElementById('stg')), nwBroken: (() => { const e = document.querySelector('h1 .nw'); return e ? e.getClientRects().length > 1 : null })() } });
  const rows = [], probs = []; let taller = 0, same = 0;
  for (const [w, hh] of sizes) { await pn.setViewportSize({ width: w, height: hh }); await po.setViewportSize({ width: w, height: hh }); await pn.waitForTimeout(60);
    const set = () => { const W = __web; W.setView('web'); W.seek(444); W.st.playing = false; W.draw() }; await pn.evaluate(set); await po.evaluate(set); const a = await lay(pn), c = await lay(po), dh = a.head - c.head;
    rows.push([w + 'x' + hh, 'header', c.head, '->', a.head, 'film', c.cv[2] + 'x' + c.cv[3], '->', a.cv[2] + 'x' + a.cv[3], 'title lines', c.h1Lines, '->', a.h1Lines, 'line lines', c.srcLines, '->', a.srcLines].join(' '));
    if (dh > 0) taller++; else if (dh === 0) same++; else probs.push(w + 'x' + hh + ': header shorter?');
    if (a.doc > w) probs.push(w + 'x' + hh + ': overflow ' + a.doc); if (a.nwBroken) probs.push(w + 'x' + hh + ': self-interest is broken across lines');
    if (a.foot !== c.foot) probs.push(w + 'x' + hh + ': footer height ' + c.foot + ' -> ' + a.foot);
    if (Math.abs(a.cv[3] - (c.cv[3] - dh)) > 1 && a.cv[3] !== c.cv[3]) probs.push(w + 'x' + hh + ': film height ' + c.cv[3] + ' -> ' + a.cv[3] + ' with header +' + dh);
    if (a.h1r[0] + a.h1r[2] > w || a.srcr[0] + a.srcr[2] > w + 1) probs.push(w + 'x' + hh + ': text past the edge') }
  for (const r of rows) console.log('   ' + r);
  ok('no overflow, no break inside self-interest, the footer as it was; the header is taller at ' + taller + ' of ' + sizes.length + ' sizes and the same at ' + same, probs.length === 0, probs.slice(0, 8));
  // where the film area has the same size, the film's pictures are the same
  await pn.setViewportSize({ width: 1280, height: 800 }); await po.setViewportSize({ width: 1280, height: 800 }); await pn.waitForTimeout(300); await po.waitForTimeout(300);
  const shot = (p, t) => p.evaluate(t => { const W = __web; W.setView('web'); W.seek(t); W.draw(); const c = document.getElementById('cv'), d = c.getContext('2d').getImageData(0, 0, c.width - 1, c.height - 1).data; let h = 2166136261; for (let i = 0; i < d.length; i++) { h ^= d[i]; h = Math.imul(h, 16777619) } return [c.width, c.height, (h >>> 0).toString(16)].join() }, t);
  let eq = 0, n = 0; for (const t of [5, 120, 260, 400, 510, 640, 670.2, 700]) { n++; if (await shot(pn, t) === await shot(po, t)) eq++ }
  ok('at 1280 by 800 the film area and its pictures are as before', eq === n, [eq, n]);
  console.log('page errors:', JSON.stringify(pn.errs.slice(0, 3))); ok('no page errors', pn.errs.length === 0);
  console.log(fails ? fails + ' FAILED' : 'all passed'); await b.close();
})();
