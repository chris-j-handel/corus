// measure: the widest stage label, and the widest caption, in the fonts at hand
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1000,height:800}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto('http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await pg.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:15000});
  const v=await pg.evaluate(async()=>{const W=__web,$=id=>document.getElementById(id),names=new Map();W.st.playing=false;for(let t=0;t<=W.sim.T;t+=2){W.seek(t);await new Promise(r=>requestAnimationFrame(r));const n=$('stgn').textContent;if(!names.has(n)){$('stg').style.minWidth='0';names.set(n,Math.ceil($('stg').getBoundingClientRect().width));$('stg').style.minWidth=''}}
    const c=document.createElement('span');c.style.cssText='font:500 17px/1.32 Spectral,Georgia,serif;white-space:nowrap;position:absolute;visibility:hidden';document.body.appendChild(c);let mx=0,mt='';for(const k of W.sim.caps){c.textContent=k.s;const w=c.getBoundingClientRect().width;if(w>mx){mx=w;mt=k.s}}
    return{names:[...names],capMax:Math.ceil(mx),capText:mt,capLen:mt.length}});
  console.log(JSON.stringify(v));await b.close()})();
