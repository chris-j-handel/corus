const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const go=async(label,url,W,pre)=>{
    const pg=await b.newPage({viewport:{width:W,height:900},deviceScaleFactor:2});
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto(url,{waitUntil:'domcontentloaded'});await pg.waitForTimeout(600);
    if(pre){await pg.evaluate(pre);await pg.waitForTimeout(400)}
    const r=await pg.evaluate(()=>{const o={};__web.st.playing=false;
      for(const [t,v,tr] of [[100,'web','recent'],[330,'web','recent'],[600,'web','recent'],[600,'follow','recent'],[600,'web','stage'],[600,'web','stage'],[640,'web','stage'],[600,'web','recent']]){__web.st.view=v;__web.st.track=tr;__web.seek(t);const t0=performance.now();for(let i=0;i<40;i++){__web.seek(t+i*.02);__web.draw()}o[t+v+tr+(o[t+v+tr]?'#2':'')]=((performance.now()-t0)/40).toFixed(2)}
      const c=document.getElementById('cv');o.canvas=c.width+'x'+c.height;return o});
    console.log(label,JSON.stringify(r));await pg.close()};
  const N='http://127.0.0.1:8765/index.html',B='file:///home/claude/orbweb_test/index_v3_backup.html';
  await go('new, panel on ',N,1100,null);
  await go('new, panel off',N,1100,()=>document.getElementById('nbx').click());
  await go('base 1100     ',B,1100,null);
  await go('base 780      ',B,780,null);
  await b.close();
})();
