const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:1100,height:800}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(600);
  const S=()=>pg.evaluate(()=>{const g=id=>document.getElementById(id),cam=__web.cam();return{story:__web.st.story,boxHidden:g('sty').hidden,chipHidden:g('styo').hidden,webX:Math.round(cam.ox+36*cam.sc),sc:+cam.sc.toFixed(3),
    rows:[...document.querySelectorAll('#styl li')].filter(l=>l.className).map(l=>l.className+': '+l.textContent.slice(0,34)),cur:[...document.querySelectorAll('#styl li[aria-current]')].length,tf:g('styl').style.transform,p:(document.querySelector('#styl li.now')||{style:{getPropertyValue:()=>''}}).style.getPropertyValue('--p')}});
  const out={};
  await pg.evaluate(()=>{__web.st.playing=false;__web.seek(215);__web.draw()});await pg.waitForTimeout(900);out.at215=await S();
  await pg.evaluate(()=>{__web.seek(345);__web.draw()});await pg.waitForTimeout(900);out.at345=await S();
  // play across a caption change: rows roll by one
  await pg.evaluate(()=>{__web.seek(22.6);__web.st.speed='1';__web.st.playing=true});await pg.waitForTimeout(250);const a=await S();await pg.waitForTimeout(1600);const c=await S();await pg.evaluate(()=>{__web.st.playing=false});
  out.roll=[a.rows.find(r=>r.startsWith('now')),c.rows.find(r=>r.startsWith('now')),a.tf!==c.tf,a.p,c.p];
  // hide and show
  await pg.click('#styc');await pg.waitForTimeout(300);out.hidden=await S();
  await pg.click('#styo');await pg.waitForTimeout(300);out.shown=await S();
  // the inset still switches the view with the story box above it
  const r=await pg.evaluate(()=>{const c=document.getElementById('cv').getBoundingClientRect();return[c.left+60,c.bottom-60]});
  await pg.mouse.click(r[0],r[1]);await pg.waitForTimeout(200);out.insetClick=await pg.evaluate(()=>__web.st.view);
  await pg.mouse.click(r[0],r[1]);await pg.waitForTimeout(200);out.insetBack=await pg.evaluate(()=>__web.st.view);
  // overlays cover the story box
  await pg.selectOption('#view','lessons');await pg.waitForTimeout(150);
  out.covered=await pg.evaluate(()=>{const b=document.getElementById('sty').getBoundingClientRect(),e=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);return e&&!!e.closest('#less')});
  await pg.selectOption('#view','web');
  // reduced motion: no transitions, the box still shows the last line at the end
  const pg2=await b.newPage({viewport:{width:1100,height:800},reducedMotion:'reduce'});
  await pg2.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg2.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});await pg2.waitForTimeout(700);
  out.calm=await pg2.evaluate(()=>({t:+__web.st.t.toFixed(1),playing:__web.st.playing,now:(document.querySelector('#styl li.now')||{}).textContent,trans:getComputedStyle(document.getElementById('styl')).transitionDuration}));
  console.log(JSON.stringify(out,null,1));console.log(errs.length?errs.join('\n'):'no errors');
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
