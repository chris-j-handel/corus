// Beside the film, nothing of it changed: the film's own page, as filmed, sent to 301 moments spread evenly over its own pace.
// At each moment: a picture of the screen, and the words each zone shows. Then four presses, to see what answers a viewer's hand.
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
const FONTS = '/home/claude/film_render/node_modules/@fontsource/spectral/files/';
const CSS = `#begin{display:none!important}*{cursor:none!important}*,*::before,*::after{transition:none!important;animation:none!important}`;
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--force-color-profile=srgb']});
  const face = w => `@font-face{font-family:Spectral;font-style:normal;font-weight:${w};font-display:block;src:url(data:font/woff2;base64,${fs.readFileSync(FONTS + 'spectral-latin-' + w + '-normal.woff2').toString('base64')}) format('woff2')}`;
  const VW = 1728, VH = 972;
  const ctx = await browser.newContext({viewport: {width: VW, height: VH}, deviceScaleFactor: 1920 / VW});
  const page = await ctx.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await page.route(/fonts\.googleapis\.com/, r => r.fulfill({status: 200, contentType: 'text/css', body: face(500) + '\n' + face(600)}));
  await page.route(/fonts\.gstatic\.com/, r => r.abort());
  await page.goto('http://127.0.0.1:8797/index.html', {waitUntil: 'load'});
  await page.waitForFunction(() => window.__web && window.__web.sim && window.__web.sim.T > 0, null, {timeout: 20000});
  await page.addStyleTag({content: CSS});
  await page.waitForTimeout(1800);
  const N = 300, rows = [];
  const read = () => page.evaluate(() => {
    const tx = id => { const el = document.getElementById(id); return el ? (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ') : null; };
    const prov = [...document.querySelectorAll('#prov b')].filter(b => b.classList.contains('on')).map(b => b.className.replace(' on', '').trim()).join(',');
    const sty = [...document.querySelectorAll('#styl li')].filter(li => /(^| )now( |$)/.test(li.className)).map(li => li.textContent.trim()).join(' | ');
    const legs = [...document.querySelectorAll('#e8l > *')].map(el => el.getAttribute('class') || el.tagName).join(',');
    return {title: tx('tbox'), stage: tx('stgn'), source: prov, story: sty, nowHead: tx('nbh2'), nowMid: tx('nbc'), nowSix: [0, 1, 2, 3, 4, 5].map(i => tx('nb' + i)).join(','), nowOf: tx('nbnow'),
            next: tx('npri'), text: tx('nbr'), legs: legs + ' / ' + tx('e8s'), why: tx('nbw'), switches: ['vox', 'sgx', 'snd'].map(i => tx(i) + ':' + document.getElementById(i).getAttribute('aria-pressed')).join(','),
            buttons: ['play', 'rst', 'spd', 'view', 'trk', 'lab', 'nbx'].map(i => { const el = document.getElementById(i); return el.tagName === 'SELECT' ? el.value : tx(i) + ':' + el.getAttribute('aria-pressed'); }).join(','), view: document.getElementById('view').value};
  });
  const meta = await page.evaluate(() => ({tauT: window.__web.sim.tauT, T: window.__web.sim.T}));
  for (let i = 0; i <= N; i++) {
    const t = await page.evaluate(v => { const w = window.__web, s = w.sim; const t = Math.min(s.T, s.fromTau(v)); w.seek(t); w.draw && w.draw(); return t; }, meta.tauT * i / N);
    await page.waitForTimeout(110);
    await page.screenshot({path: `/tmp/alive/f_${String(i).padStart(3, '0')}.png`});
    const r = await read(); r.i = i; r.t = t; rows.push(r);
  }
  fs.writeFileSync('/tmp/alive/rows.json', JSON.stringify({meta, rows, errs}));
  // four presses, at a moment late in her sticky spiral
  const press = {};
  const tLate = await page.evaluate(() => window.__web.sim.pri[406].t + 0.05);
  await page.evaluate(t => { const w = window.__web; w.seek(t); w.draw && w.draw(); }, tLate); await page.waitForTimeout(300);
  const geo = await page.evaluate(() => { const c = document.getElementById('cv').getBoundingClientRect(); const s = Math.max(100, Math.min(230, Math.min(c.width, c.height) * .28)); return {l: c.left, t: c.top, w: c.width, h: c.height, s}; });
  // 1 her close view: a press there
  press.viewBefore = await page.evaluate(() => document.getElementById('view').value);
  await page.mouse.click(geo.l + 12 + geo.s / 2, geo.t + geo.h - 12 - geo.s / 2); await page.waitForTimeout(300);
  press.viewAfterCloseViewPress = await page.evaluate(() => document.getElementById('view').value);
  await page.mouse.click(geo.l + 12 + geo.s / 2, geo.t + geo.h - 12 - geo.s / 2); await page.waitForTimeout(300);
  press.viewAfterSecondPress = await page.evaluate(() => document.getElementById('view').value);
  // 2 her web: presses across it until a sticky thread answers
  const touchState = () => page.evaluate(() => ({mark: document.getElementById('nbtch').getAttribute('display'), head: document.getElementById('nbh2').textContent.trim(), rows: (document.getElementById('nbr').innerText || '').trim().replace(/\s+/g, ' ').slice(0, 160), msg: (document.getElementById('nbt').innerText || '').trim().replace(/\s+/g, ' ').slice(0, 200)}));
  press.touchBefore = await touchState(); press.touchTried = 0;
  outer: for (let dy = -0.30; dy <= 0.30; dy += 0.03) for (let dx = -0.20; dx <= 0.20; dx += 0.02) {
    const x = geo.l + geo.w * (0.5 + dx), y = geo.t + geo.h * (0.5 + dy);
    const can = await page.evaluate(([x, y]) => { const el = document.getElementById('cv'); el.dispatchEvent(new PointerEvent('pointermove', {clientX: x, clientY: y, pointerType: 'mouse', bubbles: true})); return el.style.cursor; }, [x, y]);
    press.touchTried++;
    if (can === 'pointer') { await page.mouse.click(x, y); await page.waitForTimeout(250); press.touchAt = [Math.round(x), Math.round(y)]; press.touchAfter = await touchState(); break outer; }
  }
  // 3 her now: one now on, one now back
  press.nowBefore = await page.evaluate(() => document.getElementById('nbh2').textContent.trim());
  await page.click('#nbf'); await page.waitForTimeout(200); press.nowAfterOn = await page.evaluate(() => document.getElementById('nbh2').textContent.trim());
  await page.click('#nbb'); await page.waitForTimeout(200); press.nowAfterBack = await page.evaluate(() => document.getElementById('nbh2').textContent.trim());
  // 4 her eight legs: its four buttons, and whether each is shown
  press.legButtons = await page.evaluate(() => ['e8fa', 'e8fb', 'e8fn', 'e8fh'].map(id => { const el = document.getElementById(id); if (!el) return [id, null]; const b = el.getBoundingClientRect(); return [id, el.textContent.trim(), Math.round(b.width), Math.round(b.height), getComputedStyle(el).display]; }));
  // each control and where it stands
  press.controls = await page.evaluate(() => [...document.querySelectorAll('button,select,[role=slider],[tabindex]')].map(el => { const b = el.getBoundingClientRect(); const cs = getComputedStyle(el); return {id: el.id || '', tag: el.tagName, text: String((el.tagName === 'SELECT' ? el.getAttribute('aria-label') : el.textContent.trim()) || el.getAttribute('aria-label') || '').slice(0, 40), box: [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)], shown: cs.display !== 'none' && cs.visibility !== 'hidden' && b.width > 0 && b.height > 0}; }).filter(c => c.shown));
  fs.writeFileSync('/tmp/alive/rows.json', JSON.stringify({meta, rows, press, errs}));
  await browser.close();
  console.log('moments', rows.length, 'errors', errs.length, JSON.stringify(press).slice(0, 1800));
})();
