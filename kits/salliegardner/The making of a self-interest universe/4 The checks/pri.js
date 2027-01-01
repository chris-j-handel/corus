// her next, from here and her two priors: the script, the marks, the words, the lesson
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const U=process.env.ORB_URL;
let fails=0;const ok=(c,m,x)=>{console.log((c?'ok   ':'FAIL ')+m+(x!==undefined?'  '+JSON.stringify(x).slice(0,300):''));if(!c)fails++};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
  const open=async(w,h,q)=>{const p=await b.newPage({viewport:{width:w,height:h}});p.errs=[];p.on('pageerror',e=>p.errs.push(String(e).slice(0,200)));await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());await p.goto(U+(q||''),{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.pri&&window.__web.sim.pri);await p.waitForTimeout(500);return p};
  const at=async(p,t,v)=>{await p.evaluate(([t,v])=>{const W=__web;W.setView(v||'web');W.seek(t);W.st.playing=false;W.draw()},[t,v||'web']);await p.waitForTimeout(200)};
  const words=p=>p.evaluate(()=>[document.getElementById('npq1').textContent,document.getElementById('npq2').textContent,document.getElementById('npo').textContent]);
  let p=await open(1280,860);ok(p.errs.length===0,'the page opens with no error',p.errs);
  const old=JSON.parse(fs.readFileSync('/home/claude/orbweb_test/seq_v28.json','utf8'));
  // 1. the script
  const S=await p.evaluate(old=>{const W=__web,S=W.sim,q=S.seq,P=S.pri;let same=0;for(let k=0;k<old.seq.length;k++){const a=q[k],o=old.seq[k];if(a&&a.i===o.i&&a.L===o.L&&a.d===o.d&&(a.hp?1:0)===o.hp&&a.w===o.w)same++}
    let sp=0;for(let k=0;k<old.spos.length;k++)if(S.spos[k]===old.spos[k])sp++;
    // each next again, by itself, from the film's own ties so far: only i and L of each tie are handed over
    let nx=0;for(let k=0;k<q.length-1;k++){const T=q.slice(0,k+1).map(e=>({i:e.i,L:e.L})),e=S.priRule(T),n=q[k+1];if(e&&e.i===n.i&&e.L===n.L&&e.d===n.d&&!!e.hp===!!n.hp)nx++}
    const end=S.priRule(q.map(e=>({i:e.i,L:e.L})));
    // with only her last three ties and her tie before on the radius ahead handed over
    let three=0;for(let k=0;k<q.length-1;k++){const all=q.slice(0,k+1).map(e=>({i:e.i,L:e.L})),h=all[k],o=all[k-1],w=all[k-2];const d=!o?q[0].d:o.i===h.i?(w?-(((o.i-w.i)%S.N+S.N)%S.N===1?1:-1):-q[0].d):(((h.i-o.i)%S.N+S.N)%S.N===1?1:-1),ax=(h.i+d+S.N)%S.N;let m=null;for(let j=k-3;j>=0;j--)if(all[j].i===ax){m=all[j];break}
      const T=[];if(m)T.push(m);if(w)T.push(w);if(o)T.push(o);T.push(h);const e=S.priRule(T),n=q[k+1];if(e&&e.i===n.i&&e.L===n.L&&!!e.hp===!!n.hp)three++}
    return{n:q.length,same,sp,nx,end,three,pri:P.length,isnot:P.filter(e=>e.next&&!e.next.is).map(e=>e.k),folded:P.filter(e=>e.next&&e.next.folded).map(e=>e.k),hp:q.map((e,k)=>e.hp?k:-1).filter(k=>k>=0),mono:P.every((e,k)=>!k||e.t>P[k-1].t),T:S.T,cross:S.cross.length,
      t:{is:P[4].t+.25,not:P[5].t+.2,fold:P[6].t+.5,late:P[300].t+.02,end:P[446].t+.05,first:P[0].t+.05}}},old);
  ok(S.n===447&&S.same===447,'447 ties, each the same as in the version before: radius, lap, way, fold, place',[S.n,S.same]);
  ok(S.sp===447,'each tie drawn at the same distance out',S.sp);ok(Math.abs(S.T-710.2130154653668)<1e-9&&S.cross===441,'the film is as long as before, with 441 nows',[S.T,S.cross]);
  ok(S.nx===446,'each of 446 nexts comes again from her ties alone, radius and lap of each and nothing else',S.nx);ok(S.end===null,'after her last tie the script gives no next',S.end);
  ok(S.three===446,'each of 446 nexts comes from four ties at most: here, one prior, two prior, and her tie before on the radius ahead',S.three);
  ok(S.isnot.length===6&&S.folded.length===6&&S.isnot.every((k,i)=>S.folded[i]===k+1)&&JSON.stringify(S.folded)===JSON.stringify(S.hp),'a place ahead is not at 6 arrivals, each her arrival before a fold',[S.isnot,S.folded]);
  ok(S.mono,'her ties are in the order of their moments');
  // 2. the marks and the words
  await at(p,S.t.is);let m=await p.evaluate(()=>__web.pri.seen()),w=await words(p);
  ok(m&&m.k===4&&m.is===true&&m.folded===false&&m.two&&m.one&&m.ask,'a place that is: three marks behind her and one ahead',m&&[m.k,m.is,m.folded]);ok(w[0]==='is not'&&w[1]==='is'&&/same way: she ties there/.test(w[2]),'its words',w);
  await at(p,S.t.not);m=await p.evaluate(()=>__web.pri.seen());w=await words(p);
  ok(m&&m.k===5&&m.is===false,'a place that is not: the mark ahead is a cross',m&&[m.k,m.is]);ok(w[0]==='is not'&&w[1]==='is not'&&/She folds: this radius, one lap in/.test(w[2]),'its words',w);
  await at(p,S.t.fold);m=await p.evaluate(()=>__web.pri.seen());w=await words(p);
  ok(m&&m.k===6&&m.folded===true&&m.is===true,'after her fold: here is on the radius of her one prior',m&&[m.k,m.folded,m.is]);ok(m&&m.nots===1,'the place that was not stays marked',m&&m.nots);ok(w[0]==='is'&&w[1]==='is'&&/other way round: she ties there/.test(w[2]),'its words',w);
  const geo=await p.evaluate(()=>{const P=__web.sim.pri,H=__web.sim.H,a=q=>Math.atan2(q[0]-H[0],-(q[1]-H[1]));return{sameRad:Math.abs(a(P[6].p)-a(P[5].p))<1e-6,inward:Math.hypot(P[6].p[0]-H[0],P[6].p[1]-H[1])<Math.hypot(P[5].p[0]-H[0],P[5].p[1]-H[1]),askOut:Math.hypot(P[5].next.ask[0]-H[0],P[5].next.ask[1]-H[1])}});
  ok(geo.sameRad&&geo.inward,'her fold tie is on the same radius, further in',geo);
  await at(p,S.t.first);w=await words(p);ok(w[0]==='\u2014'&&w[1]==='is'&&/^Her first tie and first way: given\. She ties there\.$/.test(w[2]),'her first tie: given',w);
  await at(p,S.t.end);m=await p.evaluate(()=>__web.pri.seen());w=await words(p);ok(m&&m.k===446&&m.ask===null,'her last tie: no mark ahead',m&&[m.k,m.ask]);ok(/sticky spiral ends here/.test(w[2]),'its words',w);
  await at(p,300);m=await p.evaluate(()=>__web.pri.seen());w=await words(p);ok(m===null&&/Before it the script has lists written ahead/.test(w[2])&&w[0]==='\u2014','before the sticky spiral: no marks, and the film says so',w);
  await at(p,665);m=await p.evaluate(()=>__web.pri.seen());w=await words(p);ok(m&&m.k===-1&&m.nots===6&&/sticky spiral is laid/.test(w[2]),'after it: no marks follow her, and the six places that were not stay marked',[m,w]);
  // 3. other settings
  await p.evaluate(()=>{__web.st.track='cues';document.getElementById('trk').value='cues'});await at(p,S.t.is);{const q=await p.evaluate(()=>__web.pri.seen());ok(q===null||(q.k===-1&&q.only),'with Two cues her three marks and the mark ahead are not drawn',q)}
  await at(p,S.t.fold);{const q=await p.evaluate(()=>__web.pri.seen());ok(q&&q.k===-1&&q.only&&q.nots===1,'with Two cues a place that was not stays marked',q)}
  await p.evaluate(()=>{__web.st.track='off';document.getElementById('trk').value='off'});await at(p,S.t.is);ok(await p.evaluate(()=>__web.pri.seen())===null,'with her track hidden the marks are not drawn');
  await p.evaluate(()=>{__web.st.track='recent';document.getElementById('trk').value='recent'});await at(p,S.t.is,'follow');m=await p.evaluate(()=>__web.pri.seen());ok(m&&m.k===4,'close up, the marks are drawn',m&&m.k);
  // 4. the lesson
  const L=await p.evaluate(()=>{const li=[...document.querySelectorAll('#less ol>li')];const l=li[li.length-1],bt=l.querySelector('button');return{n:li.length,h:l.querySelector('h3').textContent,t:+bt.dataset.t,play:bt.dataset.play||null,trk:bt.dataset.trk,label:bt.textContent,first:l.querySelector('button')===bt}});
  ok(L.n===19&&L.h==='Her next, from her two priors','nineteen lessons, the last on her two priors',L);
  await p.evaluate(()=>{__web.st.track='off';__web.setView('lessons')});await p.evaluate(()=>{const li=[...document.querySelectorAll('#less ol>li')];li[li.length-1].querySelector('button').click()});await p.waitForTimeout(500);
  const A=await p.evaluate(()=>({t:__web.st.t,playing:__web.st.playing,view:__web.st.view,track:__web.st.track,seen:__web.pri.seen()&&[__web.pri.seen().k,__web.pri.seen().is]}));
  ok(Math.abs(A.t-L.t)<.05&&A.playing===false&&A.view==='web'&&A.track==='recent'&&A.seen&&A.seen[0]===5&&A.seen[1]===false,'its button opens the film, waiting, at the place that is not',A);
  await p.close();
  // 5. plain, and a narrow window
  p=await open(1280,860,'?plain');await at(p,S.t.not);ok(await p.evaluate(()=>__web.pri.seen())===null,'with ?plain the marks are not drawn');await p.close();
  p=await open(390,760);await at(p,S.t.not);const ph=await p.evaluate(()=>({hid:getComputedStyle(document.getElementById('npri')).display==='none',doc:document.documentElement.scrollWidth,w:innerWidth,seen:!!__web.pri.seen()}));
  ok(ph.hid&&ph.doc<=ph.w,'narrow window: the words are not shown, and nothing overflows',ph);ok(p.errs.length===0,'no error there',p.errs);await p.close();
  console.log(fails?fails+' FAILED':'all passed');await b.close()})();
