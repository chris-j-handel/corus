// Lesson ten, the web as a tunnel: the side view is drawn, fits its column, its labels do not collide, and its button opens the film.
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const out={};
  for(const [W,H,name] of [[1100,800,'tun_w'],[720,900,'tun_m'],[400,800,'tun_p'],[1200,657,'tun_s']]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));pg.on('console',m=>{if(m.type()==='error'&&!/fonts\.g|ERR_FAILED|net::/.test(m.text()))errs.push('CONSOLE '+m.text())});
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto(process.env.ORB_URL||'http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    await pg.selectOption('#view','lessons');await pg.waitForTimeout(150);
    await pg.evaluate(()=>document.getElementById('tun').scrollIntoView({block:'center'}));await pg.waitForTimeout(150);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:90});
    const fig=await pg.$('#tun');await fig.screenshot({path:`/home/claude/orbweb_test/${name}_fig.png`});
    out[name]=await pg.evaluate(()=>{const g=id=>document.getElementById(id),l=g('less'),R=e=>{const r=e.getBoundingClientRect();return[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]};
      const hit=(a,b)=>!(a[2]<=b[0]||b[2]<=a[0]||a[3]<=b[1]||b[3]<=a[1]);
      const sv=g('tunv'),ps=[...sv.querySelectorAll('path')].map(p=>[p.getAttribute('class'),p.getAttribute('d').length,(p.getAttribute('d').match(/M/g)||[]).length]);
      const lb=['tune','tunr','tunf'].map(i=>R(g(i))),fr=R(g('tun'));
      const small=[...g('less').querySelectorAll('*')].filter(e=>e.children.length===0&&e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<13).map(e=>e.tagName+':'+e.textContent.slice(0,20));
      return{n:l.querySelectorAll('ol>li').length,h2:l.querySelector('h2').textContent,svg:R(sv),fig:fr,paths:ps,nan:/NaN|undefined|Infinity/.test(sv.innerHTML),labels:lb,
        labelHits:[hit(lb[0],lb[1]),hit(lb[1],lb[2]),hit(lb[0],lb[2])],labelsInside:lb.every(r=>r[0]>=fr[0]-1&&r[2]<=fr[2]+1),
        overflowX:l.scrollWidth>l.clientWidth+1,docW:[document.documentElement.scrollWidth,innerWidth],small,btnH:[...l.querySelectorAll('button')].map(b=>Math.round(b.getBoundingClientRect().height)),
        cap:g('cap').textContent,eye:sv.querySelector('.eye')?R(sv.querySelector('.eye')):null}});
    if(W===1100){
      await pg.evaluate(()=>{document.querySelector('#less ol>li:nth-child(10) button').click()});await pg.waitForTimeout(250);
      out.click=await pg.evaluate(()=>{const g=id=>document.getElementById(id);return{view:__web.st.view,t:+__web.st.t.toFixed(1),playing:__web.st.playing,lessHidden:g('less').hidden,nb:!g('nb').hidden,stage:g('stgn').textContent,cap:g('cap').textContent.slice(0,60)}});
      await pg.evaluate(()=>{__web.st.playing=false});await pg.screenshot({path:'/home/claude/orbweb_test/tun_turn.jpg',type:'jpeg',quality:88});
      await pg.selectOption('#view','sources');await pg.waitForTimeout(150);
      out.src=await pg.evaluate(()=>{const s=document.getElementById('srcs');const h=[...s.querySelectorAll('h3')].map(e=>e.textContent);const i=[...s.querySelectorAll('h3')].find(e=>/tunnel/.test(e.textContent));
        return{h3:h,links:s.querySelectorAll('a[href^="https://"]').length,marks:s.querySelectorAll('.nr').length,dts:i?[...i.nextElementSibling.querySelectorAll('dt')].map(e=>e.textContent):null,last:s.querySelector(':scope>div>p:last-child').textContent.slice(0,30),overflowX:s.scrollWidth>s.clientWidth+1}});
      await pg.evaluate(()=>{const i=[...document.querySelectorAll('#srcs h3')].find(e=>/tunnel/.test(e.textContent));i.scrollIntoView({block:'start'})});await pg.waitForTimeout(100);
      await pg.screenshot({path:'/home/claude/orbweb_test/tun_src.jpg',type:'jpeg',quality:88});
    }
    if(errs.length)out[name+'_errs']=errs;
    await pg.close()}
  console.log(JSON.stringify(out,null,1));
  await b.close();
})();
