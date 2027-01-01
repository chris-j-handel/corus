// lesson twelve and its Sources section: text fits at three widths, nothing under 13 px; sound answers a touch on the coil
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--autoplay-policy=no-user-gesture-required']});const errs=[];
 for(const[name,w,h]of[['w',1100,800],['m',720,900],['p',400,800]]){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await c.newPage();
  p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_FAILED|Failed to load resource/.test(m.text()))errs.push(m.text())});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto('http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(300);
  const scan=id=>p.evaluate(id=>{const s=document.getElementById(id),small=[];for(const e of s.querySelectorAll('*')){if(!e.childNodes.length||![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;const f=parseFloat(getComputedStyle(e).fontSize);if(f<13)small.push(e.tagName+':'+f)}
    return{overflowX:s.scrollWidth>s.clientWidth,docW:[document.documentElement.scrollWidth,innerWidth],small:small.slice(0,5)}},id);
  await p.selectOption('#view','lessons');await p.waitForTimeout(200);await p.evaluate(()=>document.querySelector('#less ol>li:nth-child(12)').scrollIntoView({block:'start'}));await p.waitForTimeout(150);
  const L=await scan('less'),li=await p.evaluate(()=>{const e=document.querySelector('#less ol>li:nth-child(12)'),b=e.querySelector('button').getBoundingClientRect();return{h3:e.querySelector('h3').textContent,words:e.innerText.split(/\s+/).length,btn:[e.querySelector('button').textContent,Math.round(b.height)]}});
  await p.screenshot({path:'/home/claude/orbweb_test/shots_tog/l12_'+name+'.png'});
  await p.selectOption('#view','sources');await p.waitForTimeout(200);await p.evaluate(()=>{const h=[...document.querySelectorAll('#srcs h3')].find(x=>x.textContent==='Four pictures, one now');h.scrollIntoView({block:'start'})});await p.waitForTimeout(150);
  const S=await scan('srcs'),sec=await p.evaluate(()=>{const h=[...document.querySelectorAll('#srcs h3')].find(x=>x.textContent==='Four pictures, one now'),dl=h.nextElementSibling;return{dts:[...dl.querySelectorAll('dt')].map(x=>x.textContent),next:dl.nextElementSibling.textContent.slice(0,9),links:document.querySelectorAll('#srcs a[href^="https://"]').length,marks:document.querySelectorAll('#srcs .nr').length,lessonsLine:[...document.querySelectorAll('#srcs dd')].some(d=>d.textContent.includes('The twelfth sets four pictures side by side'))}});
  await p.screenshot({path:'/home/claude/orbweb_test/shots_tog/s12_'+name+'.png'});
  console.log(name,JSON.stringify({L,li,S,sec}));
  if(name==='w'){await p.selectOption('#view','tog');await p.evaluate(()=>{window.__web.seek(452);window.__web.st.playing=false});await p.waitForTimeout(250);await p.click('#snd');await p.waitForTimeout(300);
    const q=await p.evaluate(()=>{const W=window.__web,c=W.tg.S.hit.coil,r=document.getElementById('cv').getBoundingClientRect();return[r.left+c.cx+c.k*W.tg.co.x[100],r.top+c.cy-c.k*W.tg.co.y[100]]});
    const c0=await p.evaluate(()=>window.__web.snd.S.chords);await p.mouse.click(q[0],q[1]);await p.waitForTimeout(250);
    console.log('sound on in the view:',JSON.stringify(await p.evaluate(c0=>({on:__web.snd.S.on,ctx:__web.snd.S.ctx&&__web.snd.S.ctx.state,touch:__web.st.touch&&__web.st.touch.no,chordsAdded:__web.snd.S.chords-c0,held:__web.snd.S.held.length}),c0)))}
  await c.close()}
 console.log(errs.length?'ERRORS '+JSON.stringify(errs.slice(0,4)):'no errors');await b.close()})();
