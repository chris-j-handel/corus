// how many pieces the sticky spiral has in an early version of the film, read from that version's own page
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const v of process.argv.slice(2)){const p=await b.newPage();await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto('http://127.0.0.1:8766/index_v'+v+'_backup.html',{waitUntil:'domcontentloaded'});await p.waitForTimeout(2500);
  const r=await p.evaluate(()=>{try{const s=(typeof sim!=='undefined')?sim:(window.__web&&window.__web.sim);if(!s)return'no sim';
    const th=s.threads||[];const k={};for(const x of th)k[x.kind||x.k||'?']=(k[x.kind||x.k||'?']||0)+1;
    return{keys:Object.keys(s).slice(0,40).join(','),threads:th.length,kinds:k,N:(s.R||[]).length||s.N,seq:(s.seq||[]).length,uturns:(s.uturns||[]).length,T:s.T}}catch(e){return String(e)}});
  console.log('v'+v,JSON.stringify(r));await p.close()}
await b.close()})();
