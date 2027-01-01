// why does a stretch that starts at a line change show the story list already rolled? read the list's place frame by frame after each kind of start
const {open} = require('./film.js');
(async () => {
  const S = await open(), k0 = +process.argv[2];
  const read = () => S.page.evaluate(() => { const ol = document.getElementById('styl'), m = new DOMMatrix(getComputedStyle(ol).transform); return {ty: +m.m42.toFixed(1), n: document.getAnimations().length, cls: ol.className, i: [...ol.children].findIndex(li => li.className === 'now')}; });
  const show = async (label, from, to) => { const out = []; for (let k = from; k <= to; k++) { await S.page.evaluate(k => window.__step(k), k); const r = await read(); out.push(k + ':' + r.ty + (r.n ? '*' : '') + '/' + r.i); } console.log(label, out.join('  ')); };
  await S.warm(k0); console.log('after warm', JSON.stringify(await read()));
  await show('start at the change  ', k0, k0 + 6);
  await S.warm(k0 - 45); await show('unbroken from 45 back', k0 - 45, k0 + 6);
  // the same warm, but with the browser given a moment between the run-in and the first frame
  await S.warm(k0); await S.page.waitForTimeout(300); await show('warm, wait, start     ', k0, k0 + 6);
  await S.browser.close();
})();
