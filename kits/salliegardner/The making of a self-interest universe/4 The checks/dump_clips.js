// The sentences she can say, as the film's own telling makes them: one for each thing and each way of telling it.
const { chromium } = require('/opt/npm-tools/node_modules/playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); const p = await b.newPage();
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort()); await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' }); await p.waitForFunction(() => window.__web && window.__web.hld.init(), null, { timeout: 15000 });
  const out = await p.evaluate(() => { const W = __web, U = W.vox.tu, keys = [...new Set(U.map(u => u.k))], clips = {}, count = {};
    U.forEach((u, i) => { count[u.k] = (count[u.k] || 0) + 1; W.vox.S.tl.add(i) });      // no aside joined to a sentence here: an aside is a clip of its own
    keys.forEach((key, q) => { const k = U.findIndex(u => u.k === key), kinds = ['s0', 's', 'n0', 'n', 'a1', 'a2']; if (count[key] > 1) kinds.push('n2');
      for (const kind of kinds) clips[q + '_' + kind] = W.vox.line(kind, k); const t = U.filter(u => u.k === key).map(u => u.tail.trim()).find(Boolean); if (t) clips[q + '_t'] = t });
    W.vox.S.tl.clear(); return { clips, keys: keys.length } });
  fs.writeFileSync('/home/claude/voice/clips.json', JSON.stringify(out.clips, null, 0)); const ids = Object.keys(out.clips), words = Object.values(out.clips).reduce((a, t) => a + t.split(/\s+/).length, 0);
  console.log(out.keys, 'things;', ids.length, 'sentences;', words, 'words'); for (const id of ['0_n0', '3_s0', '4_n2', '7_a1', '20_a2', '3_t', '22_t', '24_n']) console.log(' ', id, '|', out.clips[id]); await b.close() })();
