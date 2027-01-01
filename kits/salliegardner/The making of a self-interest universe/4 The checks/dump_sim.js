const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const pg=await b.newPage({viewport:{width:1280,height:800}});await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto('http://127.0.0.1:8765/index.html?plain=1',{waitUntil:'domcontentloaded'});await pg.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:15000});
  const v=await pg.evaluate(()=>{const s=__web.sim,o={};for(const k of Object.keys(s)){const x=s[k];o[k]=Array.isArray(x)?('array['+x.length+'] '+(x.length?JSON.stringify(x[0]).slice(0,260):'')):typeof x==='function'?'fn':typeof x==='object'&&x?('object '+Object.keys(x).slice(0,14).join(',')):x}return o});
  for(const k of Object.keys(v))console.log(k,'=',String(v[k]).slice(0,330));
  const w=await pg.evaluate(()=>Object.keys(__web).join(' '));console.log('web:',w);
  const m=await pg.evaluate(()=>{const M=__web.mv;return typeof M==='object'?Object.keys(M).join(' '):typeof M});console.log('mv:',m);await b.close()})();
