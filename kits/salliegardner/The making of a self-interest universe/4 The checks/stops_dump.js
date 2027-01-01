// where each turnaround of her journey falls: her ties with their nows and times, the stages, the flies
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:860}});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(process.env.ORB_URL,{waitUntil:'domcontentloaded'});
  await p.waitForFunction(()=>window.__web&&window.__web.sim&&window.__web.pri,{timeout:20000});
  const out=await p.evaluate(()=>{const W=__web,S=W.sim;const keys=o=>Object.keys(o).map(k=>k+':'+(Array.isArray(o[k])?'['+o[k].length+']':typeof o[k]));
    const r={webKeys:keys(W),simKeys:keys(S),T:S.T,stages:S.stages,pri:S.pri.map(e=>({k:e.k,i:e.i,L:e.L,hp:e.hp?1:0,t:+e.t.toFixed(3),is:e.next?e.next.is:null,folded:e.next?(e.next.folded?1:0):null}))};
    for(const k of ['cross','nows','stitch','st','sk','evs','events','fly','flies','work','moves','marks'])if(S[k]!==undefined)r['has_'+k]=Array.isArray(S[k])?S[k].length:typeof S[k];
    if(Array.isArray(S.cross))r.cross0=S.cross.slice(0,3);
    return r});
  fs.writeFileSync('/home/claude/orbweb_test/stops_dump.json',JSON.stringify(out));
  console.log('web keys',out.webKeys.join(' '));console.log('sim keys',out.simKeys.join(' '));console.log('has',Object.keys(out).filter(k=>k.startsWith('has_')).map(k=>k+'='+out[k]).join(' '));console.log('cross0',JSON.stringify(out.cross0).slice(0,500));console.log('pri',out.pri.length,JSON.stringify(out.pri.slice(0,8)));await b.close()})();
