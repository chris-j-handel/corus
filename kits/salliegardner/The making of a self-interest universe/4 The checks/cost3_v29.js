// where the cost of a drawing by move comes from in the new version, over crossings 20 to 259 as the older check times it
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--autoplay-policy=no-user-gesture-required']});
  const one=async(name,U,pre)=>{const p=await b.newPage({viewport:{width:1280,height:800}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(U,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.hld.init(),null,{timeout:15000});await p.waitForTimeout(600);
    const c=await p.evaluate(pre=>{const W=__web,s=W.sim;if(pre==='off'&&W.pri)W.pri.off(true);if(pre==='hide'){const e=document.getElementById('npri');if(e)e.style.display='none'}W.setView('web');W.st.playing=false;
      const run=trk=>{W.st.track=trk;const t0=performance.now();for(let i=0;i<240;i++){W.seek(s.cross[20+i].t+.03);W.draw()}return +((performance.now()-t0)/240).toFixed(1)};run('recent');const o=[];for(const k of ['recent','move','recent','move','recent','cues','recent'])o.push(k[0]+' '+run(k));W.st.track='recent';return o.join('  ')},pre);
    console.log(name.padEnd(26),c);await p.close()};
  await one('new',process.env.ORB_URL);await one('before',process.env.ORB_OLD);await one('new, marks left out',process.env.ORB_URL,'off');await one('new, words not shown',process.env.ORB_URL,'hide');await one('new',process.env.ORB_URL);await one('before',process.env.ORB_OLD);
  await b.close()})();
