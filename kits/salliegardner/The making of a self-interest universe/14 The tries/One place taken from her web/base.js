
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const p=await(await b.newContext()).newPage();const er=[];p.on('pageerror',e=>er.push(String(e)));
await p.route(/fonts\./,r=>r.abort());await p.goto('http://127.0.0.1:8798/index.html');
await p.waitForFunction(()=>window.__web&&window.__web.sim&&window.__web.sim.T>0);
const o=await p.evaluate(()=>{const s=window.__web.sim;return{lev0:s.lev0,N:s.N,pri:s.pri.map(e=>({i:e.i,L:e.L,hp:e.hp?1:0}))}});
o.errors=er.length;fs.writeFileSync('/tmp/hole/base.json',JSON.stringify(o));await b.close()})();
