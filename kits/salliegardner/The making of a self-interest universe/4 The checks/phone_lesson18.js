// the mended sentence of lesson 18 on a phone and in a wide window: is it there, does anything overflow, is anything under 13 px
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const U=process.env.ORB_URL,O='/home/claude/orbweb_test/shots_v28/';
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [w,h,name] of [[390,760,'9c_phone_lesson_watch.png'],[1280,860,'5c_lesson18_watch_1280.png']]){
    const p=await b.newPage({viewport:{width:w,height:h}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,160)));
    await p.goto(U,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.e8);
    const m=await p.evaluate(()=>{__web.setView('lessons');const li=document.querySelector('#less ol>li:last-child');const ps=[...li.querySelectorAll('p')];const wp=ps.find(x=>/^Watch/.test(x.textContent.trim()));wp.scrollIntoView({block:'center'});
      const small=[...li.querySelectorAll('*')].filter(e=>e.children.length===0&&e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<13).length;
      const e8=document.getElementById('e8');return{watch:wp.textContent.trim().slice(0,150),doc:document.documentElement.scrollWidth,w:innerWidth,small,stripShown:getComputedStyle(e8).display!=='none'}});
    await p.waitForTimeout(500);await p.screenshot({path:O+name});console.log(w+'x'+h,JSON.stringify(m),'errors',errs.length);await p.close()}
  await b.close()})();
