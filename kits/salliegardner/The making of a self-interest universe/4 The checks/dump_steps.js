// each of the 440 steps from one sticky tie to the next, as the film's own record names her moves (exact times, no rounding)
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1280,height:800}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto('http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await pg.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:15000});
  const v=await pg.evaluate(()=>{const s=__web.sim,out=[];for(let n=1;n<s.cross.length;n++){const t0=s.cross[n-1].t,t1=s.cross[n].t,m=[],all=[];for(const g of s.segs){if(g.t0>=t0&&g.t0<t1){all.push(g.m);if(g.m!=='stitch'&&m[m.length-1]!==g.m)m.push(g.m)}}out.push({n,ri0:s.cross[n-1].ri,ri1:s.cross[n].ri,d0:s.cross[n-1].d,d1:s.cross[n].d,t0,t1,m,all})}
    const pre=s.segs.filter(g=>g.t0>=s.stages.find(x=>x.id==='sticky').t&&g.t0<s.cross[0].t).map(g=>g.m),post=s.segs.filter(g=>g.t0>=s.cross[440].t&&g.t0<s.cross[440].t+12).map(g=>g.m);
    return{steps:out,pre,post,stages:s.stages.map(x=>[x.id,x.t,x.t1]),cross0:s.cross[0],cross440:s.cross[440]}});
  fs.writeFileSync('/home/claude/orbweb_test/film_steps.json',JSON.stringify(v));console.log('steps',v.steps.length,'| before now 0 in the sticky stage:',JSON.stringify(v.pre),'| after now 440:',JSON.stringify(v.post.slice(0,8)));console.log(JSON.stringify(v.steps.slice(0,3)).slice(0,700));await b.close()})();
