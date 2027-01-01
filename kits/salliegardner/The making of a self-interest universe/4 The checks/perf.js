const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:1100,height:900},deviceScaleFactor:2});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(400);
  const r=await pg.evaluate(()=>{const o={};__web.st.playing=false;
    for(const [t,v,tr] of [[100,'web','recent'],[330,'web','recent'],[600,'web','recent'],[600,'follow','recent'],[600,'web','stage']]){__web.st.view=v;__web.st.track=tr;__web.seek(t);const t0=performance.now();for(let i=0;i<40;i++){__web.seek(t+i*.02);__web.draw()}o[t+v+tr]=((performance.now()-t0)/40).toFixed(2)+' ms'}
    const t0=performance.now();return o});
  console.log(JSON.stringify(r),errs.join('\n'));
  await b.close();
})();
