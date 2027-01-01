// her drawn legs, and each thing on the canvas, in the new version beside the one before: the same picture at each moment looked at, close up and whole
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const crypto=require('crypto');
const A=process.env.ORB_URL,B=process.env.ORB_OLD;let bad=0;
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const open=async u=>{const p=await b.newPage({viewport:{width:1100,height:820}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
    await p.goto(u,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:20000});await p.waitForTimeout(400);return p};
  const pa=await open(A),pb=await open(B);
  const T=await pa.evaluate(()=>__web.sim.T),times=[];for(let i=0;i<70;i++)times.push(+(1+i*(T-3)/69).toFixed(3));
  for(let x=658;x<=700;x+=1.37)times.push(+x.toFixed(2));for(let x=669.4;x<=674;x+=.21)times.push(+x.toFixed(2));for(let x=686.3;x<=690;x+=.23)times.push(+x.toFixed(2));
  const shot=(p,t,v)=>p.evaluate(([t,v])=>{const W=__web;W.st.playing=false;W.setView(v);W.seek(t);W.draw();return document.getElementById('cv').toDataURL()},[t,v]);
  let n=0,diff=[];for(const v of['follow','web'])for(const t of times){const[x,y]=await Promise.all([shot(pa,t,v),shot(pb,t,v)]);n++;if(x!==y)diff.push([v,t])}
  console.log((diff.length?'FAIL ':'ok   ')+n+' pictures, close up and whole, '+times.length+' moments each: '+diff.length+' differ'+(diff.length?' '+JSON.stringify(diff.slice(0,8)):''));
  await b.close();process.exit(diff.length?1:0)})();
