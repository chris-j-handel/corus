const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const out={};
  for(const [W,H,name] of [[1100,800,'less_w'],[720,900,'less_m'],[400,800,'less_p']]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    await pg.selectOption('#view','lessons');await pg.waitForTimeout(200);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:88});
    const info=await pg.evaluate(()=>{const g=id=>document.getElementById(id),l=g('less');return{hidden:l.hidden,stage:g('stgn').textContent,cap:g('cap').textContent,playing:__web.st.playing,n:l.querySelectorAll('li').length,btn:[...l.querySelectorAll('button')].map(b=>[b.textContent,b.dataset.t,b.dataset.play||'',Math.round(b.getBoundingClientRect().height)]),overflowX:l.scrollWidth>l.clientWidth+1,docW:[document.documentElement.scrollWidth,innerWidth],text:W=>0}});
    out[name]=info;
    if(W===1100){
      const res=[];const n=info.n;
      for(let i=0;i<n;i++){await pg.selectOption('#view','lessons');await pg.waitForTimeout(80);
        await pg.evaluate(i=>{const b=document.querySelectorAll('#less button')[i];b.scrollIntoView();b.click()},i);await pg.waitForTimeout(150);
        res.push(await pg.evaluate(()=>{const g=id=>document.getElementById(id);return[__web.st.view,+__web.st.t.toFixed(1),__web.st.playing,g('less').hidden,g('nb').hidden,g('stgn').textContent,g('nbh2').textContent]}))}
      out.clicks=res;
      // play from lessons returns to the film; storyboard and sources still switch
      await pg.selectOption('#view','lessons');await pg.click('#play');await pg.waitForTimeout(100);out.playFrom=await pg.evaluate(()=>[__web.st.view,__web.st.playing,document.getElementById('less').hidden]);
      await pg.selectOption('#view','board');await pg.waitForTimeout(200);out.board=await pg.evaluate(()=>[document.getElementById('board').hidden,document.getElementById('less').hidden,document.getElementById('srcs').hidden]);
      await pg.selectOption('#view','sources');await pg.waitForTimeout(100);out.srcs=await pg.evaluate(()=>[document.getElementById('board').hidden,document.getElementById('less').hidden,document.getElementById('srcs').hidden]);
      await pg.selectOption('#view','lessons');await pg.waitForTimeout(100);out.less=await pg.evaluate(()=>[document.getElementById('board').hidden,document.getElementById('less').hidden,document.getElementById('srcs').hidden]);
      out.text=await pg.evaluate(()=>document.getElementById('less').innerText);
    }
    if(errs.length)out[name+'_errs']=errs;
    await pg.close()}
  console.log(JSON.stringify(out,null,1));
  await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
