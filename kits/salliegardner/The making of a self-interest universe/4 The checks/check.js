const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:900,height:900}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(400);
  const r=await pg.evaluate(()=>{const s=__web.sim,o={};
    const spin=t=>{const p=s.pose(t);return[p.x-13*Math.cos(p.a),p.y-13*Math.sin(p.a)]};
    const dev=k=>{let m=0,sum=0,n=0;for(const th of s.byKind[k]){const q=spin(th.t0),d=Math.hypot(q[0]-th.b[0],q[1]-th.b[1]);m=Math.max(m,d);sum+=d;n++}return{max:+m.toFixed(2),mean:+(sum/n).toFixed(2),n}};
    o.spinDevSticky=dev('sticky');o.spinDevAux=dev('aux');o.spinDevHub=dev('hub');
    o.auxUncut=s.byKind.aux.filter(t=>t.t1===Infinity).length;
    o.auxCutBeforeEnd=s.byKind.aux.filter(t=>t.t1<s.stages[5].t).length;
    o.noBridgeMaxChord=s.dbgNoBridge;
    // monotone sticky positions per radius
    const last={};let bad=0,minGap=1e9,maxGap=0;s.seq.forEach((e,k)=>{const d=s.spos[k];if(last[e.i]!=null){const g=last[e.i]-d;if(g<=0)bad++;minGap=Math.min(minGap,g);maxGap=Math.max(maxGap,g)}last[e.i]=d});
    o.nonMonotone=bad;o.gap=[+minGap.toFixed(1),+maxGap.toFixed(1)];
    o.innermost=Object.values(last).map(v=>Math.round(v)).join(' ');
    o.rin=s.R.map(r=>Math.round(r.rin)).join(' ');
    const ang=s.R.map(r=>r.ang*180/Math.PI),gaps=ang.map((a,i)=>((ang[(i+1)%ang.length]-a)+360)%360);
    o.radGap=[Math.min(...gaps).toFixed(1),Math.max(...gaps).toFixed(1)];
    o.hubR=Math.max(...s.byKind.hub.map(t=>Math.hypot(t.b[0]-s.H[0],t.b[1]-s.H[1]))).toFixed(1);
    // longest sticky segment and steepest
    o.stickyLen=[Math.min(...s.byKind.sticky.map(t=>Math.hypot(t.b[0]-t.a[0],t.b[1]-t.a[1]))).toFixed(1),Math.max(...s.byKind.sticky.map(t=>Math.hypot(t.b[0]-t.a[0],t.b[1]-t.a[1]))).toFixed(1)];
    // speed sanity: max body speed
    let vm=0;for(let t=0;t<s.T-0.05;t+=0.05){const a=s.pos(t),b2=s.pos(t+0.05);vm=Math.max(vm,Math.hypot(b2[0]-a[0],b2[1]-a[1])/0.05)}o.vmax=vm.toFixed(0);
    o.probes=s.probes.length;o.lives=s.lives.length;
    return o});
  console.log(JSON.stringify(r,null,1),errs.join('\n'));
  await b.close();
})();
