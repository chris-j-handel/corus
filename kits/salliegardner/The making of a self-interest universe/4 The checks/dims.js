const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
 const sizes=[[1100,800],[1200,657],[1440,900],[1000,700],[900,600],[820,900],[720,900],[640,800],[600,860],[520,760],[400,800],[390,664],[360,740],[360,640]];
 for(const[w,h]of sizes){const c=await b.newContext({viewport:{width:w,height:h}});const p=await c.newPage();
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto('http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(300);
  const r=await p.evaluate(()=>{const c=document.getElementById('cv').getBoundingClientRect(),W=window.__web;const o={nb:W.st.nowbox,story:W.st.story,cv:[Math.round(c.width),Math.round(c.height)]};
    document.getElementById('nbx').click();return o});
  await p.waitForTimeout(250);
  const r2=await p.evaluate(()=>{const c=document.getElementById('cv').getBoundingClientRect();return[Math.round(c.width),Math.round(c.height)]});
  console.log(w+'x'+h,JSON.stringify(r),'toggled now box ->',JSON.stringify(r2));await c.close()}
 await b.close()})();
