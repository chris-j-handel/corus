// every piece of her path as the page holds it: when, from where to where, the move's name, and the stage it is in
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.hld.init());
const d=await p.evaluate(()=>{const s=__web.sim;return{H:s.H,T:s.T,stages:s.stages.map(q=>({id:q.id,name:q.name,t:q.t})),R:s.R.map(r=>({ang:r.ang,len:r.len,tip:r.tip})),
  segs:s.segs.map(q=>[+q.t0.toFixed(4),+q.t1.toFixed(4),+q.a[0].toFixed(3),+q.a[1].toFixed(3),+q.b[0].toFixed(3),+q.b[1].toFixed(3),q.m,q.h?1:0]),
  cross:s.cross.map(c=>[c.no,c.ri,+c.t.toFixed(3),+c.p[0].toFixed(2),+c.p[1].toFixed(2)]),keys:Object.keys(s)}});
fs.writeFileSync(process.argv[2],JSON.stringify(d));console.log('segs',d.segs.length,'stages',d.stages.map(q=>q.id).join(),'keys',d.keys.join(' '));await b.close()})();
