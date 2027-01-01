// is the first frame of each stage file the frame an unbroken run would have there? step through the 45 frames before each join without a break and keep the two frames at the join
const {open} = require('./film.js'); const fs = require('fs');
(async () => {
  const S = await open(); fs.mkdirSync('/home/claude/film_render/chk/join', {recursive: true});
  for (const k of process.argv.slice(2).map(Number)) { await S.warm(k - 45);
    for (let j = k - 45; j <= k; j++) { await S.page.evaluate(j => window.__step(j), j); if (j >= k - 1) fs.writeFileSync('/home/claude/film_render/chk/join/u' + j + '.jpg', await S.shot()); } }
  if (S.errs.length) console.log('PAGE ERRORS', S.errs.slice(0, 3)); await S.browser.close();
})();
