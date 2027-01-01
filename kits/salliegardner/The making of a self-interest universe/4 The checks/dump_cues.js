// what each sticky tie has outward and inward of it: the radii, the sticky pieces and the first spiral's pieces with the moments they are laid and bitten away
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage();await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
await p.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.hld.init());
const d=await p.evaluate(()=>{const s=__web.sim,f=v=>+v.toFixed(3),T=th=>({a:th.a.map(f),b:th.b.map(f),t0:f(th.t0),t1:Number.isFinite(th.t1)?f(th.t1):null,no:th.no??null,ri:th.ri||null});
  return{H:s.H,T:s.T,tGhost:s.tGhost,stages:s.stages.map(q=>({id:q.id,name:q.name,t:q.t})),R:s.R.map(r=>({i:r.i,ang:r.ang,len:r.len,tip:r.tip,s:r.s,low:r.low,rin:r.rin,cap:r.cap})),
  cross:s.cross.map(c=>({no:c.no,ri:c.ri,t:f(c.t),p:c.p.map(f)})),aux:s.byKind.aux.map(T),sticky:s.byKind.sticky.map(T),probes:s.probes.map(q=>({t0:f(q.t0),t1:f(q.t1),x:f(q.x),y:f(q.y)})),
  kinds:Object.fromEntries(Object.entries(s.byKind).map(([k,v])=>[k,v.length])),hubR:s.hubR}});
fs.writeFileSync(process.argv[2],JSON.stringify(d));console.log('kinds',JSON.stringify(d.kinds),'aux',d.aux.length,'sticky',d.sticky.length,'probes',d.probes.length,'R0',JSON.stringify(d.R[0]));await b.close()})();
