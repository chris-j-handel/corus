// the reworded caption, her story's row and lesson five, as the page draws them
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const out=[];
  for(const [w,h,tag] of [[1280,800,'wide'],[390,740,'phone']]){const pg=await b.newPage({viewport:{width:w,height:h}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await pg.goto('http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await pg.waitForFunction(()=>window.__web&&window.__web.sim,null,{timeout:15000});
    const info=await pg.evaluate(()=>{const W=__web,s=W.sim,i=s.caps.findIndex(c=>/Lap after lap/.test(c.s||c.text||c[1]||''));const c=s.caps[i];W.setView('web');W.seek(c.t+.6);W.draw();
      return{i,cap:document.getElementById('cap').textContent,capShown:getComputedStyle(document.getElementById('cap')).display,story:[...document.querySelectorAll('#story li, #st li, .srow')].map(e=>e.textContent).slice(0,8),keys:Object.keys(c)}});
    await pg.waitForTimeout(400);await pg.screenshot({path:`/tmp/v27_${tag}_cap.png`});out.push([tag,info]);
    await pg.evaluate(()=>{__web.setView('lessons')});await pg.waitForTimeout(300);
    await pg.evaluate(()=>{const h=[...document.querySelectorAll('#less h3')].find(e=>/A now with each stitch/.test(e.textContent));h&&h.scrollIntoView({block:'start'})});await pg.waitForTimeout(300);
    await pg.screenshot({path:`/tmp/v27_${tag}_less5.png`});await pg.close()}
  console.log(JSON.stringify(out,null,1).slice(0,1800));await b.close()})();
