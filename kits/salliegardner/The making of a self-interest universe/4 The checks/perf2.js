const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:1100,height:900},deviceScaleFactor:2});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(600);
  const r=await pg.evaluate(()=>{const o={};__web.st.playing=false;
    const run=(label,t,v,tr,step)=>{__web.st.view=v;__web.st.track=tr;__web.seek(t);__web.draw();const t0=performance.now();for(let i=0;i<40;i++){__web.seek(t+i*step);__web.draw()}o[label]=((performance.now()-t0)/40).toFixed(2)+' ms'};
    run('stage on, moving',600,'web','stage',.02);
    run('stage on, still',600,'web','stage',0);
    run('recent on, moving',600,'web','recent',.02);
    if(document.getElementById('nbx')){document.getElementById('nbx').click();
      run('stage off, moving',600,'web','stage',.02);run('stage off, still',600,'web','stage',0);document.getElementById('nbx').click()}
    run('stage on again',600,'web','stage',.02);
    return o});
  console.log(JSON.stringify(r),errs.join('\n'));
  await b.close();
})();
