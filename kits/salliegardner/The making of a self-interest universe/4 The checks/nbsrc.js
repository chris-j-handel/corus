const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [W,H,name] of [[1100,800,'nsrc_w'],[400,800,'nsrc_p']]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    await pg.selectOption('#view','sources');await pg.waitForTimeout(200);
    const txt=await pg.evaluate(()=>{const h=[...document.querySelectorAll('#srcs h3')].find(e=>e.textContent==='The now box');h.scrollIntoView({block:'start'});
      let out=[],e=h;while(e){out.push(e.innerText);e=e.nextElementSibling}return out.join('\n---\n')});
    await pg.waitForTimeout(150);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:88});
    if(W===1100)console.log(txt);
    await pg.close()}
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
