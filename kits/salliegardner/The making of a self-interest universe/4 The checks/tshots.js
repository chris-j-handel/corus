const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const go=async(name,W,H,t,opt={})=>{
    const pg=await b.newPage({viewport:{width:W,height:H}});
    pg.on('pageerror',e=>console.log('PAGEERROR '+e.stack));
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    if(opt.on)await pg.evaluate(()=>{if(document.getElementById('nb').hidden)document.getElementById('nbx').click()});
    await pg.waitForTimeout(200);
    await pg.evaluate(([t,view])=>{__web.st.playing=false;if(view)__web.setView(view);__web.seek(t);__web.draw()},[t,opt.view||null]);
    if(opt.touch!=null){const p=await pg.evaluate(([no,u])=>{const c=__web.sim.cross[no],th=c.th,cam=__web.cam(),r=document.getElementById('cv').getBoundingClientRect();
      const x=th.a[0]+(th.b[0]-th.a[0])*u,y=th.a[1]+(th.b[1]-th.a[1])*u;return[r.left+cam.ox+x*cam.sc,r.top+cam.oy+y*cam.sc]},[opt.touch,opt.u==null?.8:opt.u]);
      await pg.mouse.click(p[0],p[1])}
    await pg.waitForTimeout(150);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:88});
    const info=await pg.evaluate(()=>{const g=id=>document.getElementById(id);return{docW:document.documentElement.scrollWidth,vw:innerWidth,touch:__web.st.touch?__web.st.touch.no:null,nbt:g('nbt').hidden,
      clip:[...document.querySelectorAll('#nb .r:not([hidden]) small, #nb .r:not([hidden]) .f, #nb .r:not([hidden]) .l')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1).length,
      chainW:g('nbchn').scrollWidth>g('nbchn').clientWidth+1}});
    console.log(name,JSON.stringify(info));await pg.close()};
  await go('ts_2col_strike',1200,657,674.5);
  await go('ts_2col_touch',1200,657,700,{touch:137});
  await go('ts_720_touch',720,900,700,{touch:163});
  await go('ts_400_touch',400,800,700,{on:true,touch:137});
  await go('ts_1100_touch',1100,800,700,{touch:137});
  await go('ts_1100_strike2',1100,800,690.3);
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
