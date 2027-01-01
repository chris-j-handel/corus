// the cost of a drawing over the same 240 nows, as the older checks time it: Recent path, Two cues, By move, in turn and twice, in each version; and in the new one with her marks left out
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const one=async(name,U,pre)=>{const p=await b.newPage({viewport:{width:960,height:566}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(U,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(800);
    const c=await p.evaluate(pre=>{const W=__web,s=W.sim;if(pre==='off'&&W.pri)W.pri.off(true);W.setView('web');W.st.playing=false;const run=trk=>{W.st.track=trk;const t0=performance.now();for(let i=0;i<240;i++){W.seek(s.cross[150+i].t+.03);W.draw()}return +((performance.now()-t0)/240).toFixed(1)};run('recent');const o=[];for(const k of ['recent','cues','recent','move','recent','cues','recent','move','recent'])o.push(k[0]+' '+run(k));W.st.track='recent';return o.join('  ')},pre);
    console.log(name.padEnd(22),c);await p.close()};
  await one('new',process.env.ORB_URL);await one('before',process.env.ORB_OLD);await one('new, marks left out',process.env.ORB_URL,'off');await one('before',process.env.ORB_OLD);await one('new',process.env.ORB_URL);
  await b.close()})();
