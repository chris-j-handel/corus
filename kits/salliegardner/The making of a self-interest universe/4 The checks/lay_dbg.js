const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [name,U] of [['new',process.env.ORB_URL],['before',process.env.ORB_OLD]]){const p=await b.newPage({viewport:{width:1440,height:900}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(U,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(700);
    const o=await p.evaluate(()=>{const W=__web;W.setView('web');W.seek(W.sim.cross[126].t+.05);W.st.playing=false;W.draw();const nb=document.getElementById('nb');nb.scrollTop=0;const R=id=>{const e=document.getElementById(id);if(!e||!e.offsetParent)return null;const r=e.getBoundingClientRect();return[Math.round(r.top*10)/10,Math.round(r.height*10)/10]};
      const rows=[...nb.querySelectorAll('#nbr .r,#nbt .r')].filter(e=>!e.hidden&&e.offsetParent).map(e=>Math.round(e.getBoundingClientRect().top*10)/10);
      return{npri:R('npri'),e8:R('e8'),nbr:R('nbr'),nbt:R('nbt'),nbmsg:R('nbmsg'),rows:rows.slice(0,4),gap:getComputedStyle(nb).gap,scroll:nb.scrollHeight,kids:[...nb.children].map(c=>(c.id||c.className||c.tagName)+':'+Math.round(c.getBoundingClientRect().top)+'+'+Math.round(c.getBoundingClientRect().height))}});
    console.log(name,JSON.stringify(o));await p.close()}
  await b.close()})();
