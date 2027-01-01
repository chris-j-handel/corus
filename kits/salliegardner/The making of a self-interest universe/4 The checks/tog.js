// the side-by-side view: layout at many window sizes, frames at chosen moments, no errors
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const sizes=[[1100,800],[1440,900],[1200,657],[1000,700],[900,600],[820,900],[720,900],[640,800],[600,860],[520,760],[400,800],[390,664],[360,740],[360,640]];
const shots=process.argv.includes('--shots');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});let bad=0;
 for(const[w,h]of sizes){for(const nb of[true,false]){
  const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await c.newPage();const errs=[];
  p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_FAILED|Failed to load resource/.test(m.text()))errs.push(m.text())});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto('http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(350);
  await p.evaluate(nb=>{const W=window.__web;if(W.st.nowbox!==nb)document.getElementById('nbx').click();W.st.playing=false},nb);await p.waitForTimeout(200);
  await p.selectOption('#view','tog');await p.evaluate(()=>{window.__web.seek(452);window.__web.st.playing=false});await p.waitForTimeout(350);
  const r=await p.evaluate(()=>{const W=window.__web,L=W.tg.S.L,cv=document.getElementById('cv').getBoundingClientRect(),q=id=>{const e=document.getElementById(id),r=e.getBoundingClientRect();return e.hidden||getComputedStyle(e).display==='none'?null:[Math.round(r.left-cv.left),Math.round(r.top-cv.top),Math.round(r.width),Math.round(r.height)]};
    return{cv:[Math.round(cv.width),Math.round(cv.height)],L:L&&{web:L.web,panes:L.panes.map(p=>[p.kind,p.r.map(Math.round),p.cut||'']),one:L.one},tgn:q('tgn'),snd:q('snd'),sty:q('sty'),styo:q('styo'),view:W.st.view,hit:Object.keys(W.tg.S.hit)}});
  // checks: panes inside the canvas, clear of the web's pane and of each other; the Next button inside its pane; the Sound chip clear of the panes
  const inter=(a,b)=>a[0]<b[0]+b[2]&&b[0]<a[0]+a[2]&&a[1]<b[1]+b[3]&&b[1]<a[1]+a[3];const probs=[];
  const tiny=r.cv[1]<158;if(!r.L)probs.push('no layout');else if(tiny){if(r.L.panes.length||r.tgn)probs.push('pictures on a film area too short for them')}else{const P=r.L.panes.map(x=>x[1]);
    P.forEach((a,i)=>{if(a[0]<0||a[1]<0||a[0]+a[2]>r.cv[0]+.5||a[1]+a[3]>r.cv[1]+.5)probs.push('pane '+i+' outside');if(inter(a,r.L.web))probs.push('pane '+i+' on web');P.forEach((b2,j)=>{if(j>i&&inter(a,b2))probs.push('panes '+i+','+j+' overlap')});if(r.snd&&inter(a,r.snd))probs.push('sound chip on pane '+i)});
    if((r.L.panes.length===1)!==(r.tgn!=null))probs.push('next button visibility');
    if(r.tgn&&P[0]){const a=P[0],t=r.tgn;if(t[0]<a[0]||t[1]<a[1]||t[0]+t[2]>a[0]+a[2]+.5||t[1]+t[3]>a[1]+a[3]+.5)probs.push('next button outside its pane');if(t[3]<44)probs.push('next button under 44 high')}
    if(r.sty||r.styo)probs.push('story box showing')}
  if(errs.length)probs.push('errors '+JSON.stringify(errs.slice(0,3)));
  if(probs.length)bad++;
  console.log(w+'x'+h+(nb?' nb':'   '),'cv',r.cv.join('x'),'web',r.L?r.L.web.join(','):'-','panes',r.L?r.L.panes.map(x=>(x[0]==null?'*':x[0])+':'+x[1].join(',')+(x[2]?'/'+x[2]:'')).join(' | '):'-',probs.length?'PROBLEMS '+probs.join('; '):'ok');
  if(shots)await p.screenshot({path:'/home/claude/orbweb_test/shots_tog/tog_'+w+'x'+h+(nb?'_nb':'')+'.png'});
  await c.close()}}
 console.log(bad?bad+' sizes with problems':'all sizes ok');await b.close()})();
