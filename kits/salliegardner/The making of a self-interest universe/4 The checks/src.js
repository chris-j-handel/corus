const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [name,w,h] of [['wide',1100,900],['mid',720,800],['phone',400,760]]){
    const pg=await b.newPage({viewport:{width:w,height:h}});
    const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(400);
    await pg.evaluate(()=>{__web.st.playing=false;__web.seek(330)});
    await pg.selectOption('#view','sources');await pg.waitForTimeout(250);
    const a=await pg.evaluate(()=>{const e=document.getElementById('srcs');return {hidden:e.hidden,stage:document.getElementById('stgn').textContent,cap:document.getElementById('cap').textContent.slice(0,40),links:e.querySelectorAll('a').length,marks:e.querySelectorAll('.nr').length,overflowX:e.scrollWidth>e.clientWidth,docScroll:[document.documentElement.scrollWidth,innerWidth],playing:__web.st.playing,scrollH:e.scrollHeight,clientH:e.clientHeight,badLinks:[...e.querySelectorAll('a')].filter(x=>!/^https:\/\//.test(x.href)).length}});
    await pg.screenshot({path:`/home/claude/orbweb_test/src_${name}.jpg`,type:'jpeg',quality:88});
    await pg.evaluate(()=>{const e=document.getElementById('srcs');e.scrollTop=e.scrollHeight});await pg.waitForTimeout(150);
    await pg.screenshot({path:`/home/claude/orbweb_test/src_${name}_end.jpg`,type:'jpeg',quality:88});
    await pg.click('#play');await pg.waitForTimeout(300);
    const c=await pg.evaluate(()=>({view:__web.st.view,playing:__web.st.playing,hidden:document.getElementById('srcs').hidden,sel:document.getElementById('view').value}));
    // storyboard still works, and switching between the two panels
    await pg.selectOption('#view','board');await pg.waitForTimeout(500);
    const d=await pg.evaluate(()=>({board:!document.getElementById('board').hidden,srcs:document.getElementById('srcs').hidden,n:document.getElementById('board').children.length}));
    await pg.selectOption('#view','sources');await pg.waitForTimeout(200);
    const e2=await pg.evaluate(()=>({board:document.getElementById('board').hidden,srcs:!document.getElementById('srcs').hidden}));
    await pg.selectOption('#view','follow');await pg.waitForTimeout(200);
    const f=await pg.evaluate(()=>({board:document.getElementById('board').hidden,srcs:document.getElementById('srcs').hidden,view:__web.st.view}));
    console.log(name,JSON.stringify(a),JSON.stringify(c),JSON.stringify(d),JSON.stringify(e2),JSON.stringify(f),errs.join('\n'));
    await pg.close();}
  await b.close();
})();
