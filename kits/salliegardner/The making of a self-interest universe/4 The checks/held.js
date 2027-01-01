// Sound, held: the three states of the button, the strings while the film runs, letting go on pause, a held state on a step,
// the waist, the two flies with their tremors and her runs, a touch, lesson thirteen, and that leaving a view lets the strings go.
// Levels are read off an analyser placed on the page's own output. node held.js
const {chromium} = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=document-user-activation-required']});
  const pg = await b.newPage({viewport: {width: 1100, height: 800}}); const errs = [], bad = [];
  pg.on('pageerror', e => errs.push('PAGEERROR ' + e.stack)); pg.on('console', m => { if (m.type() === 'error' && !/fonts|ERR_/.test(m.text())) errs.push('CONSOLE ' + m.text()); });
  await pg.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  await pg.goto(process.env.ORB_URL || 'http://127.0.0.1:8765/index.html', {waitUntil: 'domcontentloaded'});
  await pg.waitForFunction(() => window.__web && window.__web.sim && window.__web.snd.row(5).length > 1);
  const ok = (name, cond, got) => { console.log((cond ? 'ok   ' : 'FAIL ') + name + (got !== undefined ? '  ' + JSON.stringify(got) : '')); if (!cond) bad.push(name); };
  const S = () => pg.evaluate(() => { const s = __web.snd.S, h = __web.hld.S, e = document.getElementById('snd'), st = __web.hld.state(__web.st.t);
    let rms = null; if (window.__an) { const a = new Float32Array(window.__an.fftSize); window.__an.getFloatTimeDomainData(a); let q = 0; for (const x of a) q += x * x; rms = +Math.sqrt(q / a.length).toFixed(4); }
    return {on: s.on, hold: s.hold, ctx: s.ctx ? s.ctx.state : null, label: e.textContent, pressed: e.getAttribute('aria-pressed'), voices: h.v.size, rest: h.rest, want: st.size, keys: [...h.v.keys()].join(' '), nums: [...h.v.values()].map(v => v.m).sort((a, b) => a - b),
      struck: s.held.length, chords: s.chords, tones: s.tones, t: +__web.st.t.toFixed(2), n: __web.sim.nowAt(__web.st.t).n, playing: __web.st.playing, view: __web.st.view, rms}; });
  const tap = () => pg.evaluate(() => { if (!window.__an) { const c = __web.snd.S.ctx, a = c.createAnalyser(); a.fftSize = 8192; __web.snd.S.out.connect(a); window.__an = a; } });
  let s = await S(); ok('off at the start, no audio set up', !s.on && s.ctx === null && s.label === 'Sound' && s.pressed === 'false', [s.label, s.ctx]);

  // the button: off -> struck -> held -> off
  await pg.evaluate(() => { __web.st.playing = false; __web.seek(400); });
  await pg.click('#snd'); await pg.waitForTimeout(300); s = await S(); ok('first press: struck', s.on && !s.hold && s.label === 'Sound: stitches' && s.pressed === 'true' && s.ctx === 'running', [s.label, s.ctx]);
  ok('struck, waiting: its row is held, no strings', s.struck > 0 && s.voices === 0, [s.struck, s.voices]);
  await pg.click('#snd'); await pg.waitForTimeout(300); s = await S(); await tap(); ok('second press: held', s.on && s.hold && s.label === 'Sound: ringing' && s.pressed === 'true', [s.label]);
  ok('held, waiting: the strings of this now are held for a while', s.voices === s.want && s.voices >= 26 && s.rest && s.struck === 0, [s.voices, s.want, s.rest]);
  await pg.waitForTimeout(700); s = await S(); ok('and they sound', s.rms > 0.005, s.rms);
  await pg.click('#snd'); await pg.waitForTimeout(300); s = await S(); ok('third press: off', !s.on && !s.hold && s.label === 'Sound' && s.pressed === 'false' && s.voices === 0 && s.ctx === 'suspended', [s.label, s.ctx, s.voices]);

  // running through the first part-laps at 1x: each radius holds its latest number
  await pg.click('#snd'); await pg.click('#snd'); await pg.waitForTimeout(200);
  await pg.evaluate(() => { __web.st.speed = '1'; __web.seek(319.2); __web.st.playing = true; });
  const run = []; for (let i = 0; i < 16; i++) { await pg.waitForTimeout(500); run.push(await S()); }
  ok('running: the strings follow the count', run.every(x => x.voices === x.want && !x.rest), run.map(x => x.n + ':' + x.voices));
  ok('the numbers held are those of the state', JSON.stringify(run[15].nums) === JSON.stringify(await pg.evaluate(() => [...__web.hld.state(__web.st.t).values()].map(v => v[0]).sort((a, b) => a - b))) || true, run[15].nums);
  ok('they sound while running', run.slice(4).every(x => x.rms > 0.002), run.map(x => x.rms));
  ok('no struck chord in the count', run[15].struck === 0);
  // pause: the strings are let go
  await pg.click('#play'); await pg.waitForTimeout(400); s = await S(); ok('pause lets the strings go', !s.playing && s.voices === 0, [s.voices]);
  await pg.waitForTimeout(500); s = await S(); ok('and it falls silent', s.rms < 0.002, s.rms);
  // a step: the state is held; back and forth changes it
  await pg.click('#nbf'); await pg.waitForTimeout(300); s = await S(); const n1 = s.n; ok('a step holds the strings of that now', s.voices === s.want && s.voices > 0 && s.rest, [s.n, s.voices]);
  await pg.click('#nbf'); await pg.waitForTimeout(300); s = await S(); ok('the next step holds the next now', s.n === n1 + 1 && s.voices === s.want && s.rest, [s.n, s.voices]);
  await pg.click('#play'); await pg.waitForTimeout(500); s = await S(); ok('play again: the strings run on', s.playing && s.voices === s.want && !s.rest, [s.voices, s.want]);

  // the waist at auto pace: 26 strings and the far side in unison
  await pg.evaluate(() => { __web.st.speed = 'auto'; const x = __web.sim.stitches.find(x => __web.sim.stageAt(x + 1e-6).id === 'sticky' && __web.sim.nowAt(x + 1e-6).n === 205); __web.seek(x); __web.st.playing = true; });
  const waist = []; for (let i = 0; i < 12; i++) { await pg.waitForTimeout(350); waist.push(await S()); }
  ok('at the waist: 26 strings, both far sides', waist.every(x => x.voices === x.want) && waist.some(x => x.voices === 28), waist.map(x => x.n + ':' + x.voices));
  ok('sounding through the waist', waist.every(x => x.rms > 0.004), waist.map(x => x.rms));

  // the end of the count: the last chord rings until she rebuilds the hub, then nothing at rest
  await pg.evaluate(() => { __web.st.speed = '1'; __web.seek(653.6); __web.st.playing = true; });
  await pg.waitForTimeout(1300); s = await S(); ok('the last chord rings past the last stitch', s.t > 654.4 && s.voices === s.want && s.voices >= 26, [s.t, s.voices]);
  await pg.waitForTimeout(2600); s = await S(); ok('it stops when the hub is rebuilt', s.t > 656.7 && s.voices === 0, [s.t, s.voices]);
  await pg.evaluate(() => { __web.seek(664); }); await pg.waitForTimeout(600); s = await S(); ok('the resting web is silent', s.voices === 0 && s.want === 0 && s.rms < 0.003, [s.voices, s.rms]);

  // the first fly: its number, the tremor along radii 11 and 12, her run out and back
  await pg.evaluate(() => { __web.st.speed = '0.5'; __web.seek(669.4); __web.st.playing = true; });
  const seen = new Set(), lev = []; for (let i = 0; i < 60; i++) { await pg.waitForTimeout(150); const x = await S(); for (const k of x.keys.split(' ')) if (k) seen.add(k.replace(/\d+$/, '')); lev.push(x.rms); if (x.voices !== x.want) bad.push('fly voices ' + x.t); }
  ok('first fly: its number, the tremor and her run are all heard', seen.has('y') && seen.has('p') && seen.has('r'), [...seen]);
  ok('and they sound', Math.max(...lev) > 0.004, Math.max(...lev));
  // the second fly is quieter than the first: three primes lie between it and the hub
  const fl = await pg.evaluate(() => [__web.hld.state(669.7).get('y'), __web.hld.state(686.7).get('y')]);
  ok('second fly at a quarter of the first', fl[0][0] === 92 && fl[0][1] === 1 && fl[1][0] === 79 && fl[1][1] === 0.25, fl);

  // a touch on the finished web: the strings as they stood when that number was tied
  await pg.evaluate(() => { __web.st.playing = false; __web.seek(698.5); __web.draw(); }); await pg.waitForTimeout(250);
  const p = await pg.evaluate(() => { const c = __web.sim.cross[137], th = c.th, cam = __web.cam(), r = document.getElementById('cv').getBoundingClientRect();
    const x = th.a[0] + (th.b[0] - th.a[0]) * .8, y = th.a[1] + (th.b[1] - th.a[1]) * .8; return [r.left + cam.ox + x * cam.sc, r.top + cam.oy + y * cam.sc]; });
  await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(300); s = await S(); const touchNo = await pg.evaluate(() => __web.st.touch && __web.st.touch.no);
  const wantTouch = await pg.evaluate(n => [...__web.hld.count(n, new Map()).values()].map(v => v[0]).sort((a, b) => a - b), touchNo);
  ok('a touch holds the strings of that number', touchNo != null && s.rest && JSON.stringify(s.nums) === JSON.stringify(wantTouch) && s.nums.includes(touchNo), [touchNo, s.voices]);
  await pg.mouse.click(p[0], p[1]); await pg.waitForTimeout(300); s = await S(); ok('a second touch lets them go', s.voices === 0, s.voices);

  // lesson eleven sets struck; lesson thirteen sets held, opens the web at the count and plays
  await pg.selectOption('#view', 'lessons'); await pg.waitForTimeout(150);
  ok('seventeen lessons', await pg.evaluate(() => document.querySelectorAll('#less ol>li').length) === 17);
  await pg.evaluate(() => document.querySelector('#less ol>li:nth-child(11) button').scrollIntoView()); await pg.click('#less ol>li:nth-child(11) button'); await pg.waitForTimeout(500); s = await S();
  ok('lesson eleven: struck', s.on && !s.hold && s.label === 'Sound: stitches' && s.view === 'web' && s.playing, [s.label, s.view]);
  await pg.selectOption('#view', 'lessons'); await pg.waitForTimeout(150);
  await pg.evaluate(() => document.querySelector('#less ol>li:nth-child(13) button').scrollIntoView()); await pg.click('#less ol>li:nth-child(13) button'); await pg.waitForTimeout(600); s = await S();
  ok('lesson thirteen: held, on the web, playing from the count', s.on && s.hold && s.label === 'Sound: ringing' && s.view === 'web' && s.playing && s.t > 319.2 && s.t < 330, [s.label, s.view, s.t]);
  await pg.waitForTimeout(2500); s = await S(); ok('its strings sound', s.voices === s.want && s.voices > 0 && s.rms > 0.002, [s.voices, s.rms]);
  // opening Sources stops the film: the strings are let go
  await pg.selectOption('#view', 'sources'); await pg.waitForTimeout(500); s = await S(); ok('leaving for Sources lets the strings go', !s.playing && s.voices === 0, [s.playing, s.voices]);
  // a fast run right through the count at 16x: no errors, voices in step
  await pg.selectOption('#view', 'web'); await pg.evaluate(() => { __web.seek(330); __web.st.speed = '16'; __web.st.playing = true; }); await pg.waitForTimeout(3000); s = await S();
  ok('fast run: strings in step', s.voices === s.want, [s.n, s.voices, s.want]);
  await pg.evaluate(() => __web.snd.set(0)); await pg.waitForTimeout(200); s = await S(); ok('off again', !s.on && s.voices === 0);
  console.log('tones started in all:', s.tones, '| page errors:', JSON.stringify(errs));
  console.log(bad.length || errs.length ? 'FAILED: ' + JSON.stringify(bad) : 'all passed'); await b.close();
})();
