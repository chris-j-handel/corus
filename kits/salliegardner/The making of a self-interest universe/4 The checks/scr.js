// the Script view: layout at many window sizes, the lit line in the middle, no errors.  --shots saves pictures; --dump <file> writes the rows
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');
const sizes=[[1100,800],[1440,900],[1200,657],[1000,700],[900,600],[820,900],[720,900],[640,800],[600,860],[520,760],[400,800],[390,664],[360,740],[360,640]];
const shots=process.argv.includes('--shots'),di=process.argv.indexOf('--dump');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});let bad=0,dumped=false;
 for(const[w,h]of sizes){for(const nb of[true,false]){
  const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await c.newPage();const errs=[];
  p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts|ERR_FAILED|Failed to load resource/.test(m.text()))errs.push(m.text())});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto('http://127.0.0.1:8765/index.html');await p.waitForFunction(()=>window.__web&&window.__web.sim);await p.waitForTimeout(350);
  await p.evaluate(nb=>{const W=window.__web;if(W.st.nowbox!==nb)document.getElementById('nbx').click();W.st.playing=false},nb);await p.waitForTimeout(200);
  await p.selectOption('#view','scr');await p.evaluate(()=>{window.__web.seek(452);window.__web.st.playing=false});await p.waitForTimeout(450);
  if(di>0&&!dumped){dumped=true;fs.writeFileSync(process.argv[di+1],JSON.stringify(await p.evaluate(()=>window.__web.sc.rows.map((r,k)=>Object.assign({},r,{cls:window.__web.sc.els[k].className,text:window.__web.sc.els[k].textContent})))))}
  const r=await p.evaluate(()=>{const W=window.__web,S=W.sc,L=S.L,cv=document.getElementById('cv').getBoundingClientRect(),q=id=>{const e=document.getElementById(id),r=e.getBoundingClientRect();return e.hidden||getComputedStyle(e).display==='none'?null:[Math.round(r.left-cv.left),Math.round(r.top-cv.top),Math.round(r.width),Math.round(r.height)]};
    const ol=document.getElementById('scl'),on=ol.querySelector('li.on'),o=ol.getBoundingClientRect(),small=[];for(const e of document.querySelectorAll('#scp *')){if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;const f=parseFloat(getComputedStyle(e).fontSize);if(f<13)small.push(e.tagName+':'+f)}
    let mid=null,wraps=0;if(on&&q('scp')){const a=on.getBoundingClientRect();mid=Math.round((a.top+a.height/2)-(o.top+o.height/2));for(const li of ol.querySelectorAll('li.k4'))if(!li.querySelector('small')&&!/^Folds/.test(li.children[1].textContent)&&li.getBoundingClientRect().height>34)wraps++}
    return{cv:[Math.round(cv.width),Math.round(cv.height)],web:L&&L.web,scp:q('scp'),snd:q('snd'),sty:q('sty'),styo:q('styo'),tgn:q('tgn'),rows:S.rows.length,on:on?on.textContent.slice(0,44):null,now:W.sim.nowAt(W.st.t).n,mid,cls:document.getElementById('scp').className,small:small.slice(0,4),wraps,ovf:ol.scrollWidth>ol.clientWidth+1,nP:ol.querySelectorAll('li.p').length,i:S.i}});
  const inter=(a,b)=>a[0]<b[0]+b[2]&&b[0]<a[0]+a[2]&&a[1]<b[1]+b[3]&&b[1]<a[1]+a[3];const probs=[];const tiny=r.cv[1]<158;
  if(tiny){if(r.scp)probs.push('script on a film area too short for it')}
  else if(!r.scp){if(r.web[2]!==Math.max(160,r.cv[0]))probs.push('no script panel, yet the web does not take the whole film area')}
  else{const a=r.scp;if(a[0]<0||a[1]<0||a[0]+a[2]>r.cv[0]+.5||a[1]+a[3]>r.cv[1]+.5)probs.push('panel outside');if(inter(a,r.web))probs.push('panel on the web');if(r.snd&&inter(a,r.snd))probs.push('Sound button on the panel');
    if(!r.on||!r.on.startsWith(String(r.now)))probs.push('lit line is not the now: '+r.on+' vs '+r.now);if(r.mid==null||Math.abs(r.mid)>3)probs.push('lit line not in the middle: '+r.mid);
    if(r.small.length)probs.push('small text '+r.small);if(r.wraps)probs.push(r.wraps+' plain scenes (not a fold) take more than one line');if(r.ovf)probs.push('list wider than its panel');if(r.nP!==r.i)probs.push('lines before the lit one not marked: '+r.nP+' of '+r.i)}
  if(r.sty||r.styo||r.tgn)probs.push('story box or Next showing');if(r.rows!==527)probs.push('rows '+r.rows);
  if(errs.length)probs.push('errors '+JSON.stringify(errs.slice(0,3)));if(probs.length)bad++;
  console.log(w+'x'+h+(nb?' nb':'   '),'cv',r.cv.join('x'),'web',r.web?r.web.join(','):'-','script',r.scp?r.scp.join(','):'-',r.cls||'',probs.length?'PROBLEMS '+probs.join('; '):'ok');
  if(shots)await p.screenshot({path:'/home/claude/orbweb_test/shots_scr/scr_'+w+'x'+h+(nb?'_nb':'')+'.png'});
  await c.close()}}
 console.log(bad?bad+' sizes with problems':'all sizes ok');await b.close()})();
