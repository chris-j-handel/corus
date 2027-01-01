// node ev.js <width> <height> <file-with-function-body>   -> prints the JSON the body returns (body runs in the page; W = window.__web)
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const c=await b.newContext({viewport:{width:+process.argv[2],height:+process.argv[3]}});const p=await c.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_FAILED|Failed to load resource/.test(m.text()))errs.push(m.text())});
 await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
 await p.goto(process.env.URL||'http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(400);
 const body=fs.readFileSync(process.argv[4],'utf8');
 const out=await p.evaluate(new Function('return (async()=>{const W=window.__web,sim=W.sim,st=W.st;'+body+'})()'));
 console.log(JSON.stringify(out));if(errs.length)console.log('ERRORS',JSON.stringify(errs.slice(0,5)));await b.close()})();
