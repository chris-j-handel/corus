// node nbshots.js : panel states at several sizes
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const shot=async(name,W,H,t,opt={})=>{
    const pg=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:opt.dsf||1});
    pg.on('pageerror',e=>console.log('PAGEERROR '+e.stack));
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    if(opt.fail)await pg.route(/now-boxes\.json/,r=>r.fulfill({status:404,body:'no'}));
    if(opt.slow)await pg.route(/now-boxes\.json/,async r=>{await new Promise(z=>setTimeout(z,4000));r.continue()});
    await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    if(opt.on)await pg.evaluate(()=>{if(document.getElementById('nb').hidden)document.getElementById('nbx').click()});
    await pg.evaluate(([t,view])=>{__web.st.playing=false;if(view)__web.setView(view);__web.seek(t);__web.draw()},[t,opt.view||null]);
    if(opt.scroll)await pg.evaluate(()=>{const n=document.getElementById('nb');n.scrollTop=n.scrollHeight});
    await pg.waitForTimeout(120);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:88,clip:opt.clip});
    const info=await pg.evaluate(()=>({docW:document.documentElement.scrollWidth,vw:innerWidth,nb:(r=>[r.x,r.y,r.width,r.height].map(Math.round))(document.getElementById('nb').getBoundingClientRect()),cv:(r=>[r.width,r.height].map(Math.round))(document.getElementById('cv').getBoundingClientRect())}));
    console.log(name,JSON.stringify(info));await pg.close()};
  await shot('ns_fly',1100,800,671.5);
  await shot('ns_fly2',1100,800,687.2);
  await shot('ns_bottom',1100,800,500,{scroll:true});
  await shot('ns_fail',1100,800,330,{fail:true});
  await shot('ns_load',1100,800,330,{slow:true});
  await shot('ns_720',720,900,420.3);
  await shot('ns_720f',720,900,420.3,{view:'follow'});
  await shot('ns_400',400,800,420.3,{on:true});
  await shot('ns_1440',1440,900,560);
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
