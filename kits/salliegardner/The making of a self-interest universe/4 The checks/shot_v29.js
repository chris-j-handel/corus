// look at the new version as a viewer would: her two priors and the place ahead, on the whole web and close up, and the now box's words
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const U=process.env.ORB_URL,O='/home/claude/orbweb_test/shots_v29/';require('fs').mkdirSync(O,{recursive:true});
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const open=async(w,h)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(U,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.pri);await p.waitForTimeout(600);return p};
  const at=async(p,t,v)=>{await p.evaluate(([t,v])=>{const W=__web;W.setView(v||'web');W.seek(t);W.st.playing=false;W.draw()},[t,v||'web']);await p.waitForTimeout(300)};
  let p=await open(1280,860);
  const T=await p.evaluate(()=>{const P=__web.sim.pri;return{is:P[4].t+.25,not:P[5].t+.2,fold:P[6].t+.5,late:P[300].t+.02,end:P[446].t+.05,before:300,after:660}});
  const say=async tag=>console.log(tag,JSON.stringify(await p.evaluate(()=>({q1:document.getElementById('npq1').textContent,q2:document.getElementById('npq2').textContent,o:document.getElementById('npo').textContent,seen:__web.pri.seen()&&{k:__web.pri.seen().k,is:__web.pri.seen().is,folded:__web.pri.seen().folded}}))));
  await at(p,T.is);await p.screenshot({path:O+'1_is_whole.png'});await say('is');
  await at(p,T.not);await p.screenshot({path:O+'2_isnot_whole.png'});await say('is not');await p.locator('#nb').screenshot({path:O+'2b_nowbox.png'});
  await at(p,T.fold);await p.screenshot({path:O+'3_folded_whole.png'});await say('folded');
  await at(p,T.not,'follow');await p.screenshot({path:O+'4_isnot_follow.png'});
  await at(p,T.fold,'follow');await p.screenshot({path:O+'5_folded_follow.png'});
  await at(p,T.late);await p.screenshot({path:O+'6_late_whole.png'});await say('late');
  await at(p,T.late,'follow');await p.screenshot({path:O+'6b_late_follow.png'});
  await at(p,T.end);await say('end');await at(p,T.before);await say('before');await at(p,T.after);await say('after');
  const m=await p.evaluate(()=>{const nb=document.getElementById('nb').getBoundingClientRect(),n=document.getElementById('npri').getBoundingClientRect(),e=document.getElementById('e8').getBoundingClientRect(),r=document.getElementById('nbr').getBoundingClientRect();return{nb:[nb.top|0,nb.bottom|0],npri:[n.top|0,n.bottom|0],rows:[r.top|0,r.bottom|0],e8:[e.top|0,e.bottom|0],small:[...document.querySelectorAll('#npri *')].filter(x=>x.children.length===0&&x.textContent.trim()&&parseFloat(getComputedStyle(x).fontSize)<13).length}});console.log('layout',JSON.stringify(m));
  await p.close();await b.close()})();
