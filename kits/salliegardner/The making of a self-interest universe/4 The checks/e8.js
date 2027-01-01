// the eight selves in the film: the resolver in the page, her legs' two sets, rest and the fly at the hub, the small picture and the lesson's figure
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const URL=process.env.ORB_URL||'http://127.0.0.1:8770/index.html';let bad=0;const ok=(c,s)=>{console.log((c?'ok   ':'FAIL ')+s);if(!c)bad++};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});const p=await b.newPage({viewport:{width:1280,height:860}});
  const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error'&&!/fonts\.|Failed to load resource/.test(m.text()))errs.push(m.text())});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto(URL+'?plain=1',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__web&&window.__web.e8&&window.__web.hld.init(),null,{timeout:20000});
  const r=await p.evaluate(()=>{const W=__web,E=W.e8,s=W.sim,M=E.mom.length,o={};
    o.M=M;o.steps=E.mom.filter(m=>m.k==='s').length;o.beats=E.mom.filter(m=>m.k==='b').length;o.phi=E.phi.map(q=>({t:q.t,p:q.p}));o.wins=E.wins.map(w=>[+w[0].toFixed(2),+w[1].toFixed(2)]);
    o.got=E.got.map(g=>({t:+g.t.toFixed(2),i:g.i}));o.tremor=E.tremor.map(q=>[+q.t0.toFixed(2),+q.t1.toFixed(2)]);
    const st=m=>E.ST[m],sh=m=>[...E.SH.slice(m*8,m*8+8)],pr=m=>[...E.PR.slice(m*8,m*8+8)];
    // building: each moment before the first window is two sets
    const m1=E.mom.findIndex(m=>m.k==='b');o.buildAllTwo=[...Array(m1).keys()].every(m=>st(m)===1);o.m1=m1;
    // each window: rest from its opening; the moment the first parity lands; the moment two sets stand from then to the window's end
    o.win=E.wins.map((w,wi)=>{const ms=[];E.mom.forEach((mo,m)=>{if(mo.k==='b'&&mo.w===wi)ms.push(m)});
      const g=E.got.find(q=>E.mom[q.m].w===wi),g0=g?g.m:null;let two=null;for(const m of ms){if(st(m)===1){if(two==null)two=m}else two=null}
      const restUntil=ms.find(m=>st(m)!==2);
      return{n:ms.length,first:sh(ms[0]),rest4:ms.slice(0,8).map(m=>sh(m)[0]),restAll:ms.slice(0,g0==null?ms.length:g0-ms[0]).every(m=>st(m)===2),gotAt:g0==null?null:+E.mom[g0].t.toFixed(2),
        twoAt:two==null?null:+E.mom[two].t.toFixed(2),momentsToTwo:two==null||g0==null?null:two-g0,end:+w[1].toFixed(2),lastState:st(ms[ms.length-1]),sets:two==null?null:pr(ms[ms.length-1]).map(v=>v===pr(ms[ms.length-1])[0]?0:.5)}});
    o.afterAllTwo=(()=>{const e1=E.wins[0][1],s2=E.wins[1][0];let all=true;E.mom.forEach((mo,m)=>{if(mo.t>=e1&&mo.t<s2&&st(m)!==1)all=false});return all})();
    // the page's own functions, as Exhibit ONE's table of a torus of selves has them
    const R=W.res,torus=(P,Q)=>{const C=new Map(),id=(a,c)=>a+'_'+c;let S=new Map();for(let c=0;c<Q;c++)for(let a=0;a<P;a++){C.set(id(a,c)+'|9',id((a+1)%P,c));C.set(id(a,c)+'|10',id(a,(c+1)%Q));S.set(id(a,c),[[[1,(a+c)%2?1:-1]],[]])}
      const H=[];for(let m=0;m<400;m++){S=R._17_next_existing(S,C);H.push([...S.values()].map(v=>v[0][0][1]).join(''))}const T=H.slice(200);for(let k=1;k<90;k++)if(T.every((v,i)=>i+k>=T.length||v===T[i+k]))return k;return null};
    o.torus=[[3,5],[5,7],[3,13],[2,3],[4,2]].map(([P,Q])=>torus(P,Q));
    o.say=[document.getElementById('e8s').textContent,document.querySelectorAll('#e8l circle').length,document.querySelectorAll('#less ol>li').length];
    o.lessonT=+document.querySelector('#less ol>li:last-child>button').dataset.t;o.work=s.stages.find(g=>g.id==='work').t;
    return o});
  console.log(JSON.stringify({M:r.M,steps:r.steps,beats:r.beats,wins:r.wins,tremor:r.tremor,got:r.got.slice(0,12),win:r.win,work:r.work}));
  ok(errs.length===0,'the page opens with no error'+(errs.length?': '+errs.slice(0,2).join(' | '):''));
  ok(r.phi.length===1&&JSON.stringify(r.phi[0].p)==='[0,0.5,0.5,0,0,0.5,0.5,0]','her drawn legs read one same two sets from the executing all through, the two written in by hand before: '+JSON.stringify(r.phi[0].p));
  ok(r.buildAllTwo&&r.m1>1000,'each of the '+r.m1+' moments of her building is two sets');
  ok(r.wins.length===3,'three waits head down at the hub: '+JSON.stringify(r.wins));
  r.win.forEach((w,i)=>{ok(w.restAll&&JSON.stringify(w.first)===JSON.stringify(Array(8).fill(w.first[0]))&&w.first[0]!==0,'wait '+(i+1)+': opened alike, the eight go together until a parity lands ('+w.rest4.join(' ')+')');
    ok(Math.abs(w.rest4[0])===1&&w.rest4[1]===0&&w.rest4[2]===-w.rest4[0]&&w.rest4[3]===0,'wait '+(i+1)+': a turn, a rest, the other turn, a rest');
    if(i<2){ok(w.gotAt!=null&&w.twoAt!=null&&w.twoAt<w.end-1e-9,'wait '+(i+1)+': a parity lands with '+w.gotAt+', two sets stand from '+w.twoAt+', before she leaves the hub with '+w.end+' ('+w.momentsToTwo+' moments)');
      ok(JSON.stringify(w.sets)==='[0,0.5,0.5,0,0,0.5,0.5,0]','wait '+(i+1)+': the two sets it comes to are the same two')}
    else ok(w.gotAt==null&&w.lastState===2,'wait 3: no fly, and the eight are together to the film\u2019s end')});
  ok(r.afterAllTwo,'from her dash to her next settling each moment is two sets');
  ok(JSON.stringify(r.torus)==='[12,20,13,2,2]','the page\u2019s functions give Exhibit ONE\u2019s torus table again: '+JSON.stringify(r.torus));
  ok(r.say[1]===8&&r.say[2]===+(process.env.ORB_LESSONS||18)&&r.say[0].length>10,'the small picture has eight marks and a line; the lessons are as many as said: '+JSON.stringify(r.say));
  // the small picture through the hub: rest, parting, two sets
  const seen=[];for(const t of [r.wins[0][0]+1,r.win[0].gotAt+.2,r.win[0].twoAt+.05,300]){await p.evaluate(x=>{__web.seek(x);__web.st.playing=false;__web.draw()},t);await p.waitForTimeout(60);
    seen.push(await p.evaluate(()=>[document.getElementById('e8s').textContent,[...document.querySelectorAll('#e8l circle')].map(c=>c.getAttribute('class')).join('')]))}
  console.log(JSON.stringify(seen));
  ok(/All eight together/.test(seen[0][0])&&/^(p{8}|m{8}|z{8})$/.test(seen[0][1]),'at rest the picture says so and its eight marks are alike');
  ok(/parted/.test(seen[1][0]),'with the parity the picture says a leg has parted');ok(/Two sets/.test(seen[2][0])&&/^(pmmppmmp|mppmmppm)$/.test(seen[2][1]),'then two sets, four bright and four dark');ok(/Two sets/.test(seen[3][0]),'and two sets as she builds');
  // the lesson's figure: opened alike; a touch at each of four moments; half change nothing, half come to two sets
  await p.evaluate(()=>{__web.setView('lessons')});await p.waitForTimeout(100);
  const fig=await p.evaluate(()=>{const F=__web.e8.fig,res=[];for(let k=0;k<4;k++){F.open(()=>1);document.getElementById('e8fh').getAttribute('aria-pressed')==='false'&&document.getElementById('e8fh').click();
      for(let m=0;m<4+k;m++)F.step();document.querySelectorAll('#e8g button')[2].click();const q=document.getElementById('e8fs').textContent;for(let m=0;m<14;m++)F.step();
      res.push([document.getElementById('e8fs').textContent.slice(0,32),[...document.querySelectorAll('#e8g button')].map(b=>b.className[0]).join(''),/reaches the right second leg/.test(q)])}
    const b=document.querySelectorAll('#e8g button')[0].getBoundingClientRect();return{res,size:[b.width,b.height],log:document.getElementById('e8fl').textContent.split('\n').length}});
  console.log(JSON.stringify(fig));
  ok(fig.res.filter(x=>/Two sets/.test(x[0])).length===2&&fig.res.filter(x=>/All eight together/.test(x[0])).length===2,'in the lesson\u2019s figure a touch at four moments one after another: two change nothing and two come to two sets');
  ok(fig.res.every(x=>x[2])&&fig.size[0]>=44&&fig.size[1]>=44&&fig.log===6,'each leg is a button of 44 px or more, the touch is said, and six moments are listed');
  console.log(bad?bad+' FAILED':'all passed');await b.close();process.exit(bad?1:0)})();
