// node zoom.js t W H x y w h out [view]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const [t,W,H,x,y,w,h]=process.argv.slice(2,9).map(Number),out=process.argv[9]||'zoom',view=process.argv[10]||'web';
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(500);
  await pg.evaluate(([t,view])=>{__web.st.playing=false;__web.st.view=view;__web.seek(t);__web.draw()},[t,view]);
  await pg.waitForTimeout(80);
  await pg.screenshot({path:`/home/claude/orbweb_test/${out}.jpg`,type:'jpeg',quality:90,clip:{x,y,width:w,height:h}});
  if(errs.length)console.log(errs.join('\n'));console.log('ok');
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
