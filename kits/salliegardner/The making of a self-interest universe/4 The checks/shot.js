// usage: node shot.js stats | node shot.js shots "t1,t2,..." [view] [W] [H] [prefix]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const mode=process.argv[2]||'stats';
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const W=+(process.argv[5]||900),Hh=+(process.argv[6]||900);
  const pg=await b.newPage({viewport:{width:W,height:Hh},deviceScaleFactor:1});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));pg.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_/.test(m.text()))errs.push('CONSOLE '+m.text())});
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(400);await pg.evaluate(v=>{window.__trk=v},process.env.TRK||'recent');
  if(errs.length){console.log(errs.join('\n'));}
  if(mode==='stats'){
    const s=await pg.evaluate(()=>{const s=__web.sim;const kinds={};for(const th of s.threads)kinds[th.kind]=(kinds[th.kind]||0)+1;
      return{T:s.T,auto:s.tauT,N:s.N,stages:s.stages.map(x=>[x.id,+x.t.toFixed(1),+(s.tau(x.t1)-s.tau(x.t)).toFixed(1)]),kinds,seq:s.seq.length,hp:s.seq.filter(e=>e.hp).length,
        hpAt:s.seq.map((e,k)=>e.hp?k+':'+e.i+'/'+e.L:null).filter(Boolean),
        radii:s.R.map(r=>[(r.ang*180/Math.PI).toFixed(1),r.len.toFixed(0),r.cap.toFixed(0),r.a1.toFixed(0)].join('/')),
        stitches:s.stitches.length,lev0:s.lev0.join(' '),caps:s.caps.map(c=>c.t.toFixed(1)+' '+c.s)}});
    console.log(JSON.stringify(s,null,1));
  }else{
    const ts=(process.argv[3]||'10').split(',').map(Number),view=process.argv[4]||'web',prefix=process.argv[7]||'f';
    for(const t of ts){
      await pg.evaluate(([t,view])=>{__web.st.playing=false;__web.st.view=view;__web.st.track=(window.__trk||'recent');__web.seek(t<0?__web.sim.T+t:t);__web.draw()},[t,view]);
      await pg.waitForTimeout(60);
      await pg.screenshot({path:`/home/claude/orbweb_test/${prefix}_${String(t).replace('-','m')}.jpg`,type:'jpeg',quality:88});
    }
    console.log('ok',ts.length);
  }
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
