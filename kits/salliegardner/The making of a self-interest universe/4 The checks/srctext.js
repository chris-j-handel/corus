const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:900,height:1500}});
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(300);
  await pg.evaluate(()=>{__web.st.playing=false});
  await pg.selectOption('#view','sources');await pg.waitForTimeout(200);
  const t=await pg.evaluate(()=>document.getElementById('srcs').innerText);
  console.log(t);
  const links=await pg.evaluate(()=>[...new Set([...document.querySelectorAll('#srcs a')].map(a=>a.textContent+' -> '+a.href))]);
  console.log('\nLINKS\n'+links.join('\n'));
  await pg.screenshot({path:'/home/claude/orbweb_test/src_tall.jpg',type:'jpeg',quality:85});
  await b.close();
})();
