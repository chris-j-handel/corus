// what a drawing costs in each version, under each Track choice and with Six on the web on and off, over the same 240 nows
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  for(const [name,U] of [['new',process.env.ORB_URL],['before',process.env.ORB_OLD],['new',process.env.ORB_URL],['before',process.env.ORB_OLD]]){const p=await b.newPage({viewport:{width:1280,height:800}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(U,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(800);
    const c=await p.evaluate(()=>{const W=__web,s=W.sim;W.setView('web');W.st.playing=false;const run=trk=>{W.st.track=trk;const t0=performance.now();for(let i=0;i<240;i++){W.seek(s.cross[150+i].t+.03);W.draw()}return +((performance.now()-t0)/240).toFixed(2)};run('recent');const o={};for(const k of ['recent','cues','move','recent','off','stage','recent'])o[k+(o[k]!==undefined?'2':'')]=run(k);W.st.track='recent';return o});
    console.log(name,JSON.stringify(c));await p.close()}
  await b.close()})();
