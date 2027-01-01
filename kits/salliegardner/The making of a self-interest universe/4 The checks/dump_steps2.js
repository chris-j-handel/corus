// her moves through the sticky spiral, in order, as the film's own record names them (no cut by tie times)
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1280,height:800}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto('http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await pg.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:15000});
  const v=await pg.evaluate(()=>{const s=__web.sim,S=s.stages.find(x=>x.id==='sticky'),F=s.stages.find(x=>x.id==='finish')||{t:S.t1};
    return{sticky:[S.t,S.t1],segs:s.segs.filter(g=>g.t0>=S.t-1e-9&&g.t0<S.t1+1e-9).map(g=>({t0:g.t0,t1:g.t1,m:g.m})),crossT:s.cross.map(c=>c.t),nowAt:[S.t+.01,319.0,319.38,319.39,320.7].map(t=>[t,s.nowAt(t)]),stages:s.stages.map(x=>[x.id,x.name,x.t,x.t1])}});
  fs.writeFileSync('/home/claude/orbweb_test/film_sticky_segs.json',JSON.stringify(v));console.log('segs in the sticky stage',v.segs.length,JSON.stringify(v.sticky),JSON.stringify(v.nowAt),JSON.stringify(v.stages).slice(0,500));await b.close()})();
