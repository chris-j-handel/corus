const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [W,H] of [[360,740],[360,640],[400,800],[390,664],[1200,657],[900,600],[1100,800],[720,900]]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto('http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    await pg.evaluate(()=>{const s=document.getElementById('sty');if(s.hidden)document.getElementById('styo').click()});await pg.waitForTimeout(150);
    console.log(W+'x'+H,JSON.stringify(await pg.evaluate(()=>{const g=id=>document.getElementById(id),r=e=>{const q=e.getBoundingClientRect();return[Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)]};return{cv:r(g('cv')),sty:r(g('sty')),snd:r(g('snd'))}})));
    if(W===360&&H===740)await pg.screenshot({path:'/home/claude/orbweb_test/chip_360.jpg',type:'jpeg',quality:88});
    await pg.close()}
  await b.close();
})();
