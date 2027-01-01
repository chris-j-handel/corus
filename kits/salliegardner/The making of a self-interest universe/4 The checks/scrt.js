// pictures of the script panel at chosen moments: node scrt.js <w> <h> <nb 1|0> t1 t2 ...
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const [w,h,nb,...ts]=process.argv.slice(2);const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const c=await b.newContext({viewport:{width:+w,height:+h},deviceScaleFactor:1});const p=await c.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(String(e)));
 await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
 await p.goto('http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(350);
 await p.evaluate(nb=>{const W=window.__web;if(W.st.nowbox!==nb)document.getElementById('nbx').click();W.st.playing=false},nb==='1');await p.waitForTimeout(200);
 await p.selectOption('#view','scr');
 for(const t of ts){await p.evaluate(t=>{window.__web.seek(t);window.__web.st.playing=false},+t);await p.waitForTimeout(500);
   await (await p.$('#scp')).screenshot({path:'/home/claude/orbweb_test/shots_scr/panel_'+w+'_'+t+'.png'})}
 console.log(errs.length?'ERRORS '+JSON.stringify(errs.slice(0,3)):'no errors');await b.close()})();
