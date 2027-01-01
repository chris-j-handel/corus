const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const u of ['http://127.0.0.1:8770/index.html','http://127.0.0.1:8765/index.html']){const p=await b.newPage({viewport:{width:1280,height:800}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto(u,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.hld.init());
  const r=await p.evaluate(()=>{const R=__web.sc.rows;return{n:R.length,tail:R.slice(-7).map(r=>[+r.t.toFixed(2),r.k,(r.txt||r.n||'')+''].join(' ').slice(0,60)),les:R.filter(r=>r.k===2).map(r=>[+r.t.toFixed(1),r.txt.slice(0,34)]).slice(-4),sorted:R.every((r,i)=>!i||R[i-1].t<=r.t)}});
  console.log(u.slice(17,21),JSON.stringify(r));await p.close()}
await b.close()})();
