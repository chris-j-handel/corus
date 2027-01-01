// at the hub: when the fly's parity reaches a leg of the eight, which leg, where that leg points, and when and where the film turns and sends her
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:860}});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(process.env.ORB_URL,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.e8);
  const out=await p.evaluate(()=>{const W=__web,E=W.e8,S=W.sim;const o={keys:Object.keys(W).slice(0,60),simKeys:Object.keys(S).slice(0,80),wins:E.wins,got:E.got.map(g=>({m:g.m,t:E.mom[g.m]&&+E.mom[g.m].t.toFixed(2),leg:g.i!==undefined?g.i:g.leg,raw:JSON.stringify(g).slice(0,160)}))};
    // any list of timed, named things in the sim between 655 and 692
    for(const k of Object.keys(S)){const v=S[k];if(Array.isArray(v)&&v.length&&v.length<4000&&typeof v[0]==='object'&&v[0]!==null){const f=v.filter(x=>{const t=x.t!==undefined?x.t:(x.t0!==undefined?x.t0:x[0]);return typeof t==='number'&&t>655&&t<692});
        if(f.length&&f.length<60&&(f[0].label||f[0].name||f[0].k||f[0].kind||f[0].what||f[0].text))o['sim.'+k]=f.map(x=>JSON.stringify(x).slice(0,200))}}
    return o});
  console.log(JSON.stringify(out,null,1).slice(0,9000));await b.close()})();
