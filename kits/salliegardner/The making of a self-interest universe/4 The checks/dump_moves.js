const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1280,height:800}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto('http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await pg.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:15000});
  const v=await pg.evaluate(()=>{const s=__web.sim,M=__web.mv,r3=x=>Math.round(x*1000)/1000;
    return{T:s.T,N:s.N,stages:s.stages.map(x=>({id:x.id,name:x.name,t:r3(x.t),t1:r3(x.t1)})),uturns:s.uturns.map(r3),
      cross:s.cross.map(c=>({no:c.no,ri:c.ri,d:r3(c.d),t:r3(c.t)})),seq:s.seq.map(q=>({i:q.i,L:q.L,d:q.d,w:r3(q.w),keys:Object.keys(q).join(',')})),spos:s.spos.map(r3),
      segs:s.segs.map(g=>({t0:r3(g.t0),t1:r3(g.t1),m:g.m,k:Object.keys(g).join(',')})),caps:s.caps.map(c=>({t:r3(c.t),s:c.s})),
      mvKeys:Object.keys(M),words:M.words,laps:typeof M.laps==='function'?null:M.laps,moveAt:[...Array(20)].map((_,i)=>{try{return s.moveAt(320+i*3)}catch(e){return String(e)}})}});
  fs.writeFileSync('/tmp/film_moves.json',JSON.stringify(v));console.log('cross',v.cross.length,'seq',v.seq.length,'segs',v.segs.length,'uturns',v.uturns.length,JSON.stringify(v.uturns));
  console.log('seq0',JSON.stringify(v.seq.slice(0,4)));console.log('segs sample',JSON.stringify(v.segs.filter(g=>g.t0>320).slice(0,8)));console.log('moves',JSON.stringify([...new Set(v.segs.map(g=>g.m))]));console.log('moveAt',JSON.stringify(v.moveAt.slice(0,6)));console.log('mv',v.mvKeys,JSON.stringify(v.laps).slice(0,300));await b.close()})();
