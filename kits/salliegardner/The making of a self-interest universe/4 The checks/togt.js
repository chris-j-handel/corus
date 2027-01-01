// frames of the side-by-side view through the film: node togt.js <w> <h> <nb 1|0> <name> t1 t2 ...   (crops to the film area)
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const [w,h,nb,name,...ts]=process.argv.slice(2);const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const c=await b.newContext({viewport:{width:+w,height:+h},deviceScaleFactor:1});const p=await c.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_FAILED|Failed to load resource/.test(m.text()))errs.push(m.text())});
 await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
 await p.goto('http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(350);
 await p.evaluate(nb=>{const W=window.__web;if(W.st.nowbox!==nb)document.getElementById('nbx').click();W.st.playing=false},nb==='1');await p.waitForTimeout(200);
 await p.selectOption('#view','tog');
 for(const t of ts){await p.evaluate(t=>{window.__web.seek(t);window.__web.st.playing=false},+t);await p.waitForTimeout(260);
   const info=await p.evaluate(()=>{const W=window.__web,G=W.sim.pose(W.st.t);const I=W.tg.info(W.st.t,G);return{n:I.n,laid:I.laid,far:I.far,fly:I.fly,run:I.run,touch:I.touch,chain:I.chain?I.chain.length:null,stage:W.sim.stageAt(W.st.t).id}});
   console.log(t,JSON.stringify(info));
   await (await p.$('#cvw')).screenshot({path:'/home/claude/orbweb_test/shots_tog/'+name+'_'+t+'.png'})}
 if(errs.length)console.log('ERRORS',JSON.stringify(errs.slice(0,4)));else console.log('no errors');await b.close()})();
