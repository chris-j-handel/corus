// does the story box's eased roll advance one video frame at a time, and does a stretch that starts mid-roll match the unbroken film?
const {open} = require('./film.js');
(async () => {
  const S = await open();
  const read = () => S.page.evaluate(() => { const ol = document.getElementById('styl'), m = new DOMMatrix(getComputedStyle(ol).transform), on = ol.querySelector('li.on') || ol.querySelector('[aria-current]');
    const lis = [...ol.children], lit = lis.findIndex(li => li.classList.contains('on') || li.classList.contains('now') || li.getAttribute('aria-current'));
    return {ty: +m.m42.toFixed(2), n: document.getAnimations().length, cls: lis.map(li => li.className).filter(Boolean).slice(0, 6).join('|'), ops: lis.filter(li => +getComputedStyle(li).opacity > 0.01).map(li => (+getComputedStyle(li).opacity).toFixed(2)).join(' ')}; });
  await S.warm(205); const run = [];
  for (let k = 205; k <= 245; k++) { await S.page.evaluate(k => window.__step(k), k); run.push([k, await read()]); }
  for (const [k, r] of run) console.log(k, 'ty', r.ty, 'anims', r.n, 'opacities', r.ops);
  console.log('classes', run[0][1].cls);
  // a stretch started inside the roll: compare with the unbroken run
  for (const k0 of [222, 228]) { await S.warm(k0); await S.page.evaluate(k => window.__step(k), k0); const r = await read(), u = run.find(x => x[0] === k0)[1]; console.log('start at', k0, 'ty', r.ty, 'unbroken', u.ty, 'opacities', r.ops, '|', u.ops); }
  if (S.errs.length) console.log('PAGE ERRORS', S.errs.slice(0, 3));
  await S.browser.close();
})();
