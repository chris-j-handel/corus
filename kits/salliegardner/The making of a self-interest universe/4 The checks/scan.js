const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:820,height:800}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));pg.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_/.test(m.text()))errs.push(m.text())});
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(300);
  const r=await pg.evaluate(()=>{const s=__web.sim;__web.st.playing=false;let n=0,bad=[];const modes={};
    for(const v of ['web','follow'])for(const tr of ['recent','stage','off']){__web.setView(v);__web.st.track=tr;for(let t=0;t<=s.T;t+=s.T/140){try{__web.seek(t);__web.draw();n++}catch(e){bad.push([v,tr,t.toFixed(1),String(e)])}}}
    for(const q of s.segs)modes[q.m]=(modes[q.m]||0)+1;
    // fine scan of the last stage
    __web.setView('web');for(let t=s.stages[6].t;t<=s.T;t+=.05){try{__web.seek(t);__web.draw();n++}catch(e){bad.push(['work',t.toFixed(2),String(e)])}}
    return {n,bad:bad.slice(0,5),modes,nanPose:[...Array(200)].map((_,i)=>s.pose(i*s.T/200)).filter(p=>!isFinite(p.x+p.y+p.a)).length}});
  console.log(JSON.stringify(r),errs.slice(0,3).join('\n'));
  await pg.click('#lab');const lab=await pg.evaluate(()=>[__web.st.labels,document.getElementById('lab').getAttribute('aria-pressed')]);console.log('labels',JSON.stringify(lab));
  await b.close();
})();
