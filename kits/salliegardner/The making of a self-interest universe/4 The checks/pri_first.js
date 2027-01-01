// first look at the new version: does the page open, is her script the same tie for tie as the version before, and when are her first ties
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:860}});
  const errs=[];p.on('pageerror',e=>errs.push(String(e).slice(0,300)));p.on('console',m=>{if(m.type()==='error'&&!/fonts\.g|ERR_FAILED|net::/.test(m.text()))errs.push('console: '+m.text().slice(0,200))});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(process.env.ORB_URL,{waitUntil:'domcontentloaded'});
  try{await p.waitForFunction(()=>window.__web&&window.__web.sim&&window.__web.pri,{timeout:20000})}catch(e){console.log('page did not come up',errs);await b.close();return}
  const old=JSON.parse(fs.readFileSync('/home/claude/orbweb_test/seq_v28.json','utf8'));
  const out=await p.evaluate(old=>{const S=__web.sim,q=S.seq;let same=0,dif=[];for(let k=0;k<Math.max(q.length,old.seq.length);k++){const a=q[k],o=old.seq[k];const ok=a&&o&&a.i===o.i&&a.L===o.L&&a.d===o.d&&(a.hp?1:0)===o.hp&&a.w===o.w;if(ok)same++;else if(dif.length<5)dif.push([k,a,o])}
    let sp=0;for(let k=0;k<old.spos.length;k++)if(S.spos[k]===old.spos[k])sp++;
    const P=S.pri;return{ties:q.length,same,dif,spos:sp+' of '+old.spos.length,T:S.T,pri:P.length,t0:P[0].t,t3:P[3].t,t5:P[5].t,t6:P[6].t,t7:P[7].t,last:P[P.length-1].t,mono:P.every((e,k)=>!k||e.t>P[k-1].t),noT:P.filter(e=>typeof e.t!=='number'||!e.p).length,
      nexts:P.filter(e=>e.next).length,isnot:P.filter(e=>e.next&&!e.next.is).map(e=>e.k),folded:P.filter(e=>e.next&&e.next.folded).map(e=>e.k)}},old);
  console.log(JSON.stringify(out));console.log('errors',errs.length,errs.slice(0,4));await b.close()})();
