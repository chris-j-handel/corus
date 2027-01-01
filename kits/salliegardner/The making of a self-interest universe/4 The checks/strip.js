// node strip.js name view t0 t1 n [crop=whole|c]  -> tiles n frames between t0 and t1
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const [name,view,t0,t1,n]=[process.argv[2],process.argv[3],+process.argv[4],+process.argv[5],+process.argv[6]];
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:640,height:640}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(300);
  await pg.addStyleTag({content:'header,footer{display:none!important}body{grid-template-rows:minmax(0,1fr)!important}'});
  await pg.waitForTimeout(200);
  for(let i=0;i<n;i++){const t=t0+(t1-t0)*i/(n-1);
    await pg.evaluate(([t,view])=>{__web.st.playing=false;__web.st.view=view;__web.seek(t);__web.draw()},[t,view]);
    await pg.screenshot({path:`/home/claude/orbweb_test/s_${name}_${i}.jpg`,type:'jpeg',quality:86});}
  if(errs.length)console.log(errs.join('\n'));
  await b.close();
})();
