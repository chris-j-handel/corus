const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{
  const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const pg=await b.newPage({viewport:{width:900,height:860}});
  const errs=[];pg.on('pageerror',e=>errs.push('PAGEERROR '+e.stack));
  await pg.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await pg.goto((process.env.ORB_URL||'http://127.0.0.1:8765/index.html'),{waitUntil:'domcontentloaded'});
  await pg.waitForTimeout(300);
  const r=await pg.evaluate(()=>{const s=__web.sim,c=s.caps,out=[];
    for(let i=0;i<c.length;i++){const t1=i+1<c.length?c[i+1].t:s.T,wall=s.tau(t1)-s.tau(c[i].t),w=c[i].s.split(/\s+/).length;out.push([i,+c[i].t.toFixed(1),c[i].k,+wall.toFixed(1),w,+(w/wall).toFixed(1),c[i].s.slice(0,46)])}
    return {T:+s.T.toFixed(1),auto:+s.tauT.toFixed(1),n:c.length,rows:out}});
  console.log('T',r.T,'auto',r.auto,'caps',r.n);
  for(const x of r.rows)console.log((x[5]>4.2?'FAST ':'     ')+x.join(' | '));
  if(errs.length)console.log(errs.join('\n'));
  await b.close();
})();
