const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:900,height:900}});
  pg.on('pageerror',e=>console.log('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(300);
  const r=await pg.evaluate(new Function('return ('+process.argv[2]+')'));
  console.log(JSON.stringify(r));
  await b.close();
})();
