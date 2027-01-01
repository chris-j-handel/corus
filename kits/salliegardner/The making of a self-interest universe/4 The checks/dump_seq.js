// the film's own script of the sticky spiral, as the page has it: each tie's radius, lap, heading, fold mark, and each radius's room
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:860}});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(process.env.ORB_URL,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.sim);
  const out=await p.evaluate(()=>{const S=__web.sim;return{N:S.N,seq:S.seq.map(e=>({i:e.i,L:e.L,d:e.d,w:e.w,hp:e.hp?1:0})),lev0:S.lev0,spos:S.spos,R:(S.R||[]).map(r=>({i:r.i,ang:r.ang,len:r.len,s:r.s,cap:r.cap,rin:r.rin,low:r.low})),nStitches:(S.stitches||[]).length,nCross:(S.cross||[]).length}});
  fs.writeFileSync('/home/claude/orbweb_test/seq_v28.json',JSON.stringify(out));
  console.log('N',out.N,'ties',out.seq.length,'folds',out.seq.filter(e=>e.hp).length,'lev0',JSON.stringify(out.lev0),'R',out.R.length,'cross',out.nCross);
  console.log('first ties',JSON.stringify(out.seq.slice(0,12)));await b.close()})();
