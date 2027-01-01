// the frames around each join, taken twice: (a) as a stage file now starts (run-in of one second, then its first frames), (b) in one unbroken run from two seconds before the join.
// (b) is kept as the frames to put at the start of each stage file; (a) must equal it, and (b)'s frame before the join must equal the stage file's own last frame
const {open} = require('./film.js'); const fs = require('fs'), dir = '/home/claude/film_render/rejoin';
(async () => {
  const S = await open(); fs.mkdirSync(dir, {recursive: true});
  for (const k0 of process.argv.slice(2).map(Number)) {
    await S.warm(k0); for (let k = k0; k < k0 + 30; k++) { await S.page.evaluate(k => window.__step(k), k); fs.writeFileSync(dir + '/a' + k + '.jpg', await S.shot()); }
    await S.warm(k0 - 60); for (let k = k0 - 60; k < k0 + 30; k++) { await S.page.evaluate(k => window.__step(k), k); const b = await S.shot(); if (k >= k0 - 1) fs.writeFileSync(dir + '/b' + k + '.jpg', b); }
    console.log('join', k0, 'taken');
  }
  if (S.errs.length) console.log('PAGE ERRORS', S.errs.slice(0, 3)); await S.browser.close();
})();
