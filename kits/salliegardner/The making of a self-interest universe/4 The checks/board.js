const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [W,H,name] of [[1100,900,'bd_wide'],[400,760,'bd_phone']]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(400);
    await pg.evaluate(()=>{__web.seek(330);});
    await pg.selectOption('#view','board');await pg.waitForTimeout(300);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:86});
    const info=await pg.evaluate(()=>({n:document.querySelectorAll('#board button').length,on:[...document.querySelectorAll('#board button')].findIndex(b=>b.className==='on'),playing:__web.st.playing,cap:document.getElementById('cap').textContent}));
    await pg.click('#board button:nth-child(14)');await pg.waitForTimeout(250);
    const after=await pg.evaluate(()=>({view:__web.st.view,t:+__web.st.t.toFixed(1),playing:__web.st.playing,hidden:document.getElementById('board').hidden}));
    console.log(name,JSON.stringify(info),JSON.stringify(after),errs.join('\n'));
    await pg.close();
  }
  await b.close();
})();
