// Writes what the scene table needs from the film's own page (my page) as JSON: every stitch with its time, stage and now; the moves; the captions and
// her story lines; the sticky crossings and pieces; the radii; how far she runs out at each fly; where each lesson opens.
// usage: node dump_scenes.js <page.html or url> <out.json>
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const fs=require('fs');
(async()=>{
  const src=process.argv[2],out=process.argv[3];
  const url=/^https?:/.test(src)?src:'file://'+src;
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:1100,height:800}});
  const errs=[];pg.on('pageerror',e=>errs.push(String(e.stack||e)));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(url,{waitUntil:'domcontentloaded'});
  await pg.waitForFunction(()=>window.__web&&window.__web.sim);await pg.waitForTimeout(300);
  const d=await pg.evaluate(()=>{const s=__web.sim,H=s.H;
    const st=s.stitches.map(t=>{const g=s.stageAt(t+1e-6),w=s.nowAt(t+1e-6);return{t,tau:s.tau(t),stage:g.id,n:w.n,turn:!!w.turn}});
    const runs=s.prey.map(P=>{let best=0,tb=null;const t1=P.tBack||s.T;for(let t=P.tHit;t<=t1;t+=0.02){const p=s.pos(t),dd=Math.hypot(p[0]-H[0],p[1]-H[1]);if(dd>best){best=dd;tb=t}}
      return{no:P.no,ri:P.ri,tHit:P.tHit,tBack:P.tBack||null,tCut:P.tCut||null,tGone:P.tGone||null,dMax:best,tMax:tb}});
    return{T:s.T,tauT:s.tauT,N:s.N,H,stitches:st,uturns:s.uturns,
      segs:s.segs.map(q=>({t0:q.t0,t1:q.t1,m:q.m})),
      stages:s.stages.map(g=>({id:g.id,name:g.name,t:g.t,t1:g.t1,tau0:s.tau(g.t),tau1:s.tau(Math.min(g.t1,s.T))})),
      caps:s.caps.map(c=>({t:c.t,s:c.s,tau:s.tau(c.t)})),
      story:[...document.querySelectorAll('#styl li')].map(li=>li.textContent),
      cross:s.cross.map(c=>({no:c.no,ri:c.ri,d:c.d,p:c.p,t:c.t})),
      pieces:(s.byKind.sticky||[]).map(th=>({no:th.no,ri:th.ri,rd:th.rd,t0:th.t0,t1:th.t1===Infinity?null:th.t1})),
      R:s.R.map(r=>({i:r.i,ang:r.ang,len:r.len})),runs,
      lessons:[...document.querySelectorAll('#less ol>li')].map((li,i)=>{const bt=li.querySelector('button');return{no:i+1,title:li.querySelector('h3').textContent,t:+bt.dataset.t,view:bt.dataset.v||'web',button:bt.textContent}})}});
  d.pageErrors=errs;
  fs.writeFileSync(out,JSON.stringify(d));
  console.log(JSON.stringify({wrote:out,stitches:d.stitches.length,segs:d.segs.length,caps:d.caps.length,story:d.story.length,cross:d.cross.length,pieces:d.pieces.length,lessons:d.lessons.length,runs:d.runs.map(r=>[r.no,r.ri,+r.dMax.toFixed(1)]),errs:errs.length}));
  await b.close();
})();
