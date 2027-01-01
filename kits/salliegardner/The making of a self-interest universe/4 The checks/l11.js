// lesson eleven and the Sources section on the sound: text, fit, links, screenshots
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const out={};
  for(const [W,H,name] of [[1100,800,'l11_w'],[400,800,'l11_p'],[720,900,'l11_m']]){
    const pg=await b.newPage({viewport:{width:W,height:H}});
    const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
    await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto('http://127.0.0.1:8765/index.html',{waitUntil:'domcontentloaded'});
    await pg.waitForTimeout(500);
    await pg.selectOption('#view','lessons');await pg.waitForTimeout(150);
    await pg.evaluate(()=>document.querySelector('#less ol>li:nth-child(11)').scrollIntoView({block:'start'}));await pg.waitForTimeout(120);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}.jpg`,type:'jpeg',quality:88});
    out[name]=await pg.evaluate(()=>{const g=id=>document.getElementById(id),l=g('less');
      const small=[...document.querySelectorAll('#less *, #srcs *, #snd')].filter(e=>e.children.length===0&&e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<13).map(e=>e.tagName+':'+e.textContent.slice(0,20));
      return{n:l.querySelectorAll('ol>li').length,h2:l.querySelector('h2').textContent,cap:g('cap').textContent,last:l.querySelector('ol>li:nth-child(11)').innerText.slice(0,900),overflowX:l.scrollWidth>l.clientWidth+1,docW:document.documentElement.scrollWidth,small,btnH:[...l.querySelectorAll('button')].map(b=>Math.round(b.getBoundingClientRect().height)).join(),tail:l.querySelector(':scope>div>p:last-child').textContent}});
    await pg.selectOption('#view','sources');await pg.waitForTimeout(150);
    await pg.evaluate(()=>{const i=[...document.querySelectorAll('#srcs h3')].find(e=>/chords/.test(e.textContent));i.scrollIntoView({block:'start'})});await pg.waitForTimeout(120);
    await pg.screenshot({path:`/home/claude/orbweb_test/${name}_src.jpg`,type:'jpeg',quality:88});
    out[name+'_src']=await pg.evaluate(()=>{const s=document.getElementById('srcs');const i=[...s.querySelectorAll('h3')].find(e=>/chords/.test(e.textContent));
      return{h3:[...s.querySelectorAll('h3')].map(e=>e.textContent),links:s.querySelectorAll('a[href^="https://"]').length,marks:s.querySelectorAll('.nr').length,dts:[...i.nextElementSibling.querySelectorAll('dt')].map(e=>e.textContent),newLinks:[...i.nextElementSibling.querySelectorAll('a')].map(a=>a.href),last:s.querySelector(':scope>div>p:last-child').textContent.slice(0,30),overflowX:s.scrollWidth>s.clientWidth+1,lessonsDd:[...s.querySelectorAll('dt')].find(e=>e.textContent==='Lessons').nextElementSibling.textContent}});
    if(errs.length)out[name+'_errs']=errs;
    await pg.close()}
  console.log(JSON.stringify(out,null,1));
  await b.close();
})();
