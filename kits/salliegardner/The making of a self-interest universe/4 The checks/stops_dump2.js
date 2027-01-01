const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:860}});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(process.env.ORB_URL,{waitUntil:'domcontentloaded'});
  await p.waitForFunction(()=>window.__web&&window.__web.sim&&window.__web.pri,{timeout:20000});
  const out=await p.evaluate(()=>{const S=__web.sim;const f=x=>typeof x==='number'?+x.toFixed(3):x;
    const slim=o=>{const r={};for(const k in o){const v=o[k];if(typeof v==='number')r[k]=f(v);else if(typeof v==='string'||typeof v==='boolean')r[k]=v;else if(Array.isArray(v)&&v.length<=4&&v.every(x=>typeof x==='number'))r[k]=v.map(f)}return r};
    const ts=[0,13.25,22.79,25.92,47.91,53.06,203.39,211.16,312.49,318.215,324.456,324.62,324.886,330.26,654.31,659.68,662.66,668.66,673.46,674.78,679.67,685.67,689.44,693.21,699.71,710.213];
    return{T:S.T,tauT:S.tauT,tau:ts.map(t=>[t,f(S.tau(t))]),cross:S.cross.map(c=>({no:c.no,ri:c.ri,t:f(c.t)})),prey:S.prey.map(slim),uturns:S.uturns.map(u=>typeof u==='object'?slim(u):u),notes:S.notes.map(slim),radT:S.radT.map(x=>typeof x==='object'?slim(x):f(x)),
      nowAt:[300,318.3,324.5,500,654,660,663,675,690,705].map(t=>[t,S.nowAt(t)]),stageAt:[0,30,100,250,400,660,700].map(t=>[t,S.stageAt(t)&&S.stageAt(t).name||S.stageAt(t)])}});
  fs.writeFileSync('/home/claude/orbweb_test/stops_dump2.json',JSON.stringify(out));
  console.log('T',out.T,'tauT',out.tauT);console.log('tau',JSON.stringify(out.tau));console.log('prey',JSON.stringify(out.prey));console.log('uturns',JSON.stringify(out.uturns));console.log('notes',JSON.stringify(out.notes));console.log('radT',JSON.stringify(out.radT).slice(0,700));console.log('nowAt',JSON.stringify(out.nowAt));console.log('stageAt',JSON.stringify(out.stageAt));
  const c=out.cross;console.log('cross at 0,1,59,60,61,79,92,219,220,221,439,440:',[0,1,59,60,61,79,92,219,220,221,439,440].map(n=>JSON.stringify(c[n])).join(' '));await b.close()})();
