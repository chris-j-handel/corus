// story box checks and screenshots: node sty.js
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const go=async(name,W,H,t,opt={})=>{
    const pg=await b.newPage({viewport:{width:W,height:H}});
    const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    if(opt.nbOff)await pg.evaluate(()=>{if(!document.getElementById('nb').hidden)document.getElementById('nbx').click()});
    if(opt.on)await pg.evaluate(()=>{if(document.getElementById('sty').hidden)document.getElementById('styo').click()});
    await pg.waitForTimeout(250);
    await pg.evaluate(([t,view])=>{__web.st.playing=false;if(view)__web.setView(view);__web.seek(t);__web.draw()},[t,opt.view||null]);
    await pg.waitForTimeout(900);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:88});
    const info=await pg.evaluate(()=>{const g=id=>document.getElementById(id),R=e=>{const r=e.getBoundingClientRect();return[r.left,r.top,r.width,r.height].map(Math.round)},cam=__web.cam(),cv=g('cv').getBoundingClientRect();
      const V={x:36,y:30,w:928,h:972},web=[cam.ox+V.x*cam.sc,cam.oy+V.y*cam.sc,V.w*cam.sc,V.h*cam.sc].map(Math.round),box=R(g('sty'));
      const rows=[...document.querySelectorAll('#styl li')].filter(li=>li.className).map(li=>{const r=li.getBoundingClientRect(),bx=g('sty').getBoundingClientRect();return[li.className,Math.round(r.top-bx.top),Math.round(r.height),r.top>=bx.top-1&&r.bottom<=bx.bottom+1?'in':'cut']});
      return{story:!g('sty').hidden,box,canvas:[Math.round(cv.width),Math.round(cv.height)],web,sc:+cam.sc.toFixed(3),rows,now:(document.querySelector('#styl li.now')||{}).textContent,docW:document.documentElement.scrollWidth,head:Math.round(document.querySelector('header').getBoundingClientRect().height)}});
    console.log(name,JSON.stringify(info));if(errs.length)console.log(errs.join('\n'));await pg.close()};
  await go('st_1100',1100,800,500);
  await go('st_1100b',1100,800,26.5);
  await go('st_1200',1200,657,674.5);
  await go('st_1440',1440,900,330);
  await go('st_720',720,900,420.3);
  await go('st_720off',720,900,420.3,{nbOff:true});
  await go('st_400',400,800,420.3,{on:true});
  await go('st_follow',1100,800,500,{view:'follow'});
  await go('st_end',1100,800,704);
  await go('st_start',1100,800,0.5);
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
