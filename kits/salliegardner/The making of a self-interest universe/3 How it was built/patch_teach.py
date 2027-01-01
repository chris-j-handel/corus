# Teaching additions on top of the live v4 page (now box). Additive: the film's timeline and its drawing are untouched.
#  1. prime crossings marked on the web, as the sheet marks them
#  2. a touch on any sticky thread reads its nearest crossing and shows the two radii that carry it to the hub
#  3. the crossings along the radius of a strike or a touch, hub first, with her place on it during a strike
#  4. a Lessons view: eight things to watch, each opening the film at that moment
SRC = '/home/claude/orbweb_test/index_v4_backup.html'
OUT = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, ('count', c, a[:120])
    s = s.replace(a, b)


# ------------------------------------------------------------------ builder
# each strike remembers its radius and the crossing on that radius; the whole out-and-back gets an end time
rep("const P={t0:t,tHit:t+.9,Q,from:add(Q,from),bursts:[],no:th.no};prey.push(P);",
    "const P={t0:t,tHit:t+.9,Q,from:add(Q,from),bursts:[],no:th.ri[1]===q?th.no:th.no-1,ri:q};prey.push(P);")
rep("mode='carry home';go(pt(X1.r,34),185);go(rest,110,DOWN);X1.P.tHome=t;",
    "mode='carry home';go(pt(X1.r,34),185);go(rest,110,DOWN);X1.P.tHome=t;X1.P.tBack=t;")
rep("mode='back to the hub';go(pt(X2.r,34),170);go(rest,110,DOWN);mode='waiting, head down';",
    "mode='back to the hub';go(pt(X2.r,34),170);go(rest,110,DOWN);X2.P.tBack=t;mode='waiting, head down';")
rep("  sim.flyAt=x=>{", r"""  // the crossings of the sticky spiral: crossing k is the stitch that ends piece k, on radius ri at distance d from the hub
  const cross=[],crossBy=R.map(()=>[]);{const ps=threads.filter(th=>th.kind==='sticky'&&th.no).sort((a,b)=>a.no-b.no);
    if(ps.length)cross.push({no:0,ri:ps[0].ri[0],d:ps[0].rd[0],p:ps[0].a,t:ps[0].t0});
    for(const th of ps)cross.push({no:th.no,ri:th.ri[1],d:th.rd[1],p:th.b,t:th.t0,th});
    for(const c of cross)crossBy[c.ri].push(c);crossBy.forEach(a=>a.sort((x,y)=>x.d-y.d))}
  sim.strikeAt=x=>{for(const P of prey)if(x>=P.tHit&&x<P.tBack)return P;return null};   // from the fly's landing until she is back at the hub
  sim.flyAt=x=>{""")
rep("faces,prey,pulses,twangs,notes,uturns});", "faces,prey,pulses,twangs,notes,uturns,cross,crossBy});")

# ------------------------------------------------------------------ colour for primes
rep("--acc:#ff6f4f;--aux:#8fd0e6;--stk:#f6e7ad}", "--acc:#ff6f4f;--aux:#8fd0e6;--stk:#f6e7ad;--prime:#ffd257}")
rep("#nbd text.p{fill:var(--stk);font-weight:700}", "#nbd text.p{fill:var(--prime);font-weight:700}")
rep("#nbfly{fill:var(--stk)}", "#nbfly{fill:var(--stk)}\n#nbtch{fill:none;stroke:var(--ink);stroke-width:1.6}")
rep("#nbr .f.p{color:var(--stk);font-weight:600}", "#nbr .f.p{color:var(--prime);font-weight:600}")
rep(".nbk{color:var(--dim)}.nbk .pk{color:var(--stk)}", ".nbk{color:var(--dim)}.nbk .pk{color:var(--prime)}")
rep("const SILK='#e9efe9',AUX='#8fd0e6',STK='#f6e7ad',ACC='#ff6f4f';", "const SILK='#e9efe9',AUX='#8fd0e6',STK='#f6e7ad',ACC='#ff6f4f',PRIME='#ffd257';")

# ------------------------------------------------------------------ panel markup: a touch on the rim, the row of a touch, the crossings along a radius
rep('<circle id="nbfly" r="3.5" display="none"/>', '<circle id="nbfly" r="3.5" display="none"/><circle id="nbtch" r="4" display="none"/>')
rep('''  <div id="nbr"></div>
  <div id="nbw">''', '''  <div id="nbt" hidden><div id="nbch" hidden><h3 id="nbcht"></h3><p id="nbchn"></p><p class="nbk" id="nbchk">Out runs down the count and back runs up it.</p></div></div>
  <div id="nbr"></div>
  <div id="nbw">''')
rep("How a now is counted is under Sources.</p>\n</aside>",
    "How a now is counted is under Sources.</p>\n  <p class=\"nbk\">Touch a sticky thread on the web to read its nearest crossing.</p>\n</aside>")
rep("#nbw h3{font:500 13px/1.3 Inter,system-ui,sans-serif;color:var(--dim);margin:6px 0 1px}",
    """#nbw h3,#nbch h3{font:500 13px/1.3 Inter,system-ui,sans-serif;color:var(--dim);margin:6px 0 1px}
#nbch[hidden],#nbchk[hidden]{display:none}
#nbchn{display:flex;flex-wrap:wrap;gap:1px 7px;align-items:center;font-variant-numeric:tabular-nums}
#nbchn span{color:var(--dim)}
#nbchn span.p{color:var(--prime);font-weight:600}
#nbchn span.t{color:var(--ink);font-weight:600;outline:1.5px solid var(--ink);outline-offset:1px;border-radius:3px;padding:0 3px}
#nbchn span.t.p{color:var(--prime)}
#nbchn i{width:9px;height:9px;background:var(--acc);transform:rotate(45deg);flex:none;margin:0 1px}
#nbt{display:grid;gap:1px;background:rgba(246,231,173,.1);border-radius:8px;padding:3px 0 6px}
#nbt[hidden]{display:none}
#nbt .r.fly{background:none;margin:0}
#nbch{padding:0 5px 0 21px}""")
s = s.replace("#nbr .", ":is(#nbr,#nbt) .").replace("#nbr small", ":is(#nbr,#nbt) small")
rep("  #nbd,#nb .nbk,#nbw{display:none}", "  #nbd,#nb .nbk,#nbw,#nbch{display:none}#nbt{background:none;padding:0}")

# ------------------------------------------------------------------ the Lessons view
rep('<option value="board">Storyboard</option><option value="sources">Sources</option>',
    '<option value="board">Storyboard</option><option value="lessons">Lessons</option><option value="sources">Sources</option>')
rep('<div id="srcs" hidden tabindex="0" role="region" aria-label="Sources"><div>',
    '''<div id="less" hidden tabindex="0" role="region" aria-label="Lessons"><div>
<h2>Eight things to watch</h2>
<p>An orb web is a surface that catches what touches it and carries word of the touch to one place, the hub. Each step below names what to watch her do, and what the count on the surface shows. The button opens the film there.</p>
<ol>
<li><h3>One line across a gap</h3><p><b>Watch</b> She lets a thread drift until it snags, pulls it tight and walks across, laying a stronger line behind her.</p><p><b>On the surface</b> A surface starts as one line between two holds. Nothing is counted yet.</p><button type="button" data-t="1" data-play="1">Show the first line</button></li>
<li><h3>A centre</h3><p><b>Watch</b> In the textbook path shown here, a second, slack line is drawn down into a Y. The fork of the Y becomes the hub.</p><p><b>On the surface</b> Every line laid from here on runs to this point or around it, and this is where she will wait.</p><button type="button" data-t="13.4" data-play="1">Show the hub</button></li>
<li><h3>Straight lines from the centre</h3><p><b>Watch</b> Each radius goes from the hub out to the frame, into the widest gap she can feel.</p><p><b>On the surface</b> This film&rsquo;s web gets 26 radii. They are the straight ways between hub and rim: her runs follow them, and so do the tremors that reach her.</p><button type="button" data-t="48" data-play="1">Show the radii</button></li>
<li><h3>A spiral to walk on</h3><p><b>Watch</b> From the hub out to the rim she lays a wide temporary spiral, one stitch on every radius.</p><p><b>On the surface</b> It is scaffolding. It ties each radius to the next and gives her a walkway, and she bites it away as the sticky spiral takes its place.</p><button type="button" data-t="211" data-play="1">Show the scaffold</button></li>
<li><h3>The count</h3><p><b>Watch</b> From the rim inward she lays the sticky spiral with the same three moves: along a radius, across the scaffold, along the next radius, with a stitch at every crossing.</p><p><b>On the surface</b> Each stitch is one now, 0 to 440 in this film. Odd and even crossings alternate from one radius to the next, so every prime but 2 sits on every other radius: the yellow diamonds.</p><button type="button" data-t="403" data-play="1">Show the count</button></li>
<li><h3>Resting at nought</h3><p><b>Watch</b> She settles head down at the hub with her feet on the radii, and waits for one of them to tremble.</p><p><b>On the surface</b> The count is at 0. Whatever touches the sticky spiral hangs between two radii, one carrying odd crossings and one even, and its tremor comes in along those two.</p><button type="button" data-t="664.5">Show her waiting</button></li>
<li><h3>Out and back</h3><p><b>Watch</b> A fly lands. She turns to face it, tugs the radii, runs out along the radius beside it and comes back along the same one.</p><p><b>On the surface</b> The first fly hangs at crossing 92, an other-than prime, and the second at 79, a prime. Out runs down the count on one radius, and back runs up it.</p><button type="button" data-t="668.2" data-play="1">Show the first fly</button></li>
<li><h3>Your own touch</h3><p><b>Try</b> Touch any sticky thread of the finished web.</p><p><b>On the surface</b> The now box reads the nearest crossing, the two radii that carry the touch to the hub light up, and the crossings along the nearer radius are listed from the hub outward.</p><button type="button" data-t="704">Show the finished web</button></li>
</ol>
<p>What spiders are reported to do is under Sources. The count is this film&rsquo;s own, and the rows beside it are the sheet&rsquo;s.</p>
</div></div><div id="srcs" hidden tabindex="0" role="region" aria-label="Sources"><div>''')
rep("#srcs{position:absolute;inset:0;overflow:auto;background:var(--bg);padding:14px max(16px,3vw) 28px}\n#srcs[hidden]{display:none}\n#srcs>div{max-width:74ch}",
    """#srcs,#less{position:absolute;inset:0;overflow:auto;background:var(--bg);padding:14px max(16px,3vw) 28px}
#srcs[hidden],#less[hidden]{display:none}
#srcs>div,#less>div{max-width:74ch}
#less h2{font:600 22px/1.2 Spectral,Georgia,serif;margin:0 0 6px;text-wrap:balance}
#less p{font-size:15px;line-height:1.5;margin:0;color:var(--ink)}
#less ol{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:12px;counter-reset:l}
#less li{counter-increment:l;border-top:1px solid var(--line);padding-top:12px;display:grid;gap:4px}
#less h3{font:500 18px/1.25 Spectral,Georgia,serif;color:var(--stk);margin:0}
#less h3::before{content:counter(l) "  ";color:var(--dim)}
#less li p b{font-weight:500;color:var(--dim);margin-right:6px}
#less li button{justify-self:start;margin-top:4px}
#less>div>p:last-child{margin-top:18px;padding-top:12px;border-top:1px solid var(--line);color:var(--dim)}""")

# ------------------------------------------------------------------ sources: the new parts
rep("<dt>The diamond</dt><dd>Its marked tip",
    """<dt>Prime crossings</dt><dd>A small yellow diamond on the web marks each crossing whose number the sheet lists as prime. In this film every piece of sticky thread joins two neighbouring radii, so odd and even crossings alternate from one radius to the next, and because the web has 26 radii, an even number, they never change sides. Every prime but 2 therefore falls on 13 of the 26 radii. With an odd number of radii the two kinds would swap at every lap. This is arithmetic on the film&rsquo;s own web. No study reports it of spiders.</dd>
<dt>Where the flies land</dt><dd>The film puts the first fly below the hub and the second above it, to show the fast run down and the slower climb. Their crossings, 92 and 79, follow from where those two spots fall in the count. That one is an other-than prime and the other a prime comes from the film&rsquo;s geometry, not from a spider.</dd>
<dt>Your touch</dt><dd>Touching a sticky thread reads the nearest crossing from the film&rsquo;s count, and lists the crossings along its radius from the hub outward. The spider in the film does not answer it. The dots moving in along the two radii show the path a tremor is reported to take, far slower than the real thing.</dd>
<dt>Lessons</dt><dd>The Lessons view is this film&rsquo;s own order of things to watch. Its lines on what she does repeat the captions, which rest on the papers above.</dd>
<dt>The diamond</dt><dd>Its marked tip""")

# ------------------------------------------------------------------ sources: two lines of the earlier text brought up to date
rep("With the web at work she rests at 0, and a fly is numbered by the piece of sticky thread it lands on.",
    "With the web at work she rests at 0, and a fly is numbered by the crossing beside it on the radius she runs along.")
rep("While a fly is on the web, a yellow dot on the rim shows which way it lies from her.",
    "While a fly is on the web, a yellow dot on the rim shows which way it lies from her; a touch of yours shows there as a ring.")

# ------------------------------------------------------------------ views: Lessons beside Storyboard and Sources
rep("const sg=sim.stageAt(t),si=sim.stages.indexOf(sg),bd=st.view==='board',sv=st.view==='sources';",
    "const sg=sim.stageAt(t),si=sim.stages.indexOf(sg),bd=st.view==='board',sv=st.view==='sources',ls=st.view==='lessons';")
rep("setText('stgn',bd?'Storyboard':sv?'Sources':sg.name);", "setText('stgn',bd?'Storyboard':sv?'Sources':ls?'Lessons':sg.name);")
rep(":sv?'What each part of the film rests on, paper by paper, and how far each paper was read.':cp.s);",
    ":sv?'What each part of the film rests on, paper by paper, and how far each paper was read.':ls?'Eight things to watch, in order. Each one opens the film at that moment.':cp.s);")
rep("const pk=bd||sv?'':cp.k;", "const pk=bd||sv||ls?'':cp.k;")
rep("$('play').onclick=()=>{if(st.view==='board'||st.view==='sources')setView('web');", "$('play').onclick=()=>{if(over())setView('web');")
rep("$('rst').onclick=()=>{if(st.view==='board'||st.view==='sources')setView('web');", "$('rst').onclick=()=>{if(over())setView('web');")
rep("const seek=t=>{st.t=clamp(t,0,sim.T);dirty=true};", "const seek=t=>{st.t=clamp(t,0,sim.T);dirty=true};\nconst over=()=>st.view==='board'||st.view==='sources'||st.view==='lessons';   // a view that covers the film")
rep("const nbStep=dir=>{if(st.view==='board'||st.view==='sources')setView('web');", "const nbStep=dir=>{if(over())setView('web');")
rep("function setView(v){st.view=v;$('view').value=v;const bd=v==='board',sv=v==='sources';$('srcs').hidden=!sv;if(sv){st.playing=false;$('srcs').scrollTop=0}",
    "function setView(v){st.view=v;$('view').value=v;const bd=v==='board',sv=v==='sources',ls=v==='lessons';$('srcs').hidden=!sv;if(sv){st.playing=false;$('srcs').scrollTop=0}\n  $('less').hidden=!ls;if(ls){st.playing=false;$('less').scrollTop=0}")

# ------------------------------------------------------------------ drawing: prime crossings and a touch, under the small diamond
rep("  // the directional diamond: to her right, always pointing the way she is heading\n  if(st.nowbox){",
    r"""  nbCam=main;
  if(st.nowbox){ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;ctx.lineJoin='round';
    // prime crossings, as the sheet marks them: a small diamond on each one laid so far
    if(nbPC){const h=clamp(1.2+4.4*main.sc,2.2,6);ctx.beginPath();
      for(const c of nbPC){if(c.t>t)break;const x=main.ox+c.p[0]*main.sc,y=main.oy+c.p[1]*main.sc;
        if(x<-6||x>cw+6||y<-6||y>ch+6||Math.hypot(c.p[0]-G.P.x,c.p[1]-G.P.y)<15)continue;
        ctx.moveTo(x,y-h);ctx.lineTo(x+h*.78,y);ctx.lineTo(x,y+h);ctx.lineTo(x-h*.78,y);ctx.closePath()}
      ctx.fillStyle=PRIME;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke()}
    // a touch: the piece, the two radii that carry it to the hub, and the crossings at its two ends
    const T=nbTouch(t);
    if(T){const th=T.th,X=q=>main.ox+q[0]*main.sc,Y=q=>main.oy+q[1]*main.sc,H=sim.H,ends=[th.a,th.b].map(e=>{const L=Math.hypot(e[0]-H[0],e[1]-H[1])||1,u=[(e[0]-H[0])/L,(e[1]-H[1])/L];return{e,u,h:[H[0]+u[0]*13,H[1]+u[1]*13]}});
      ctx.lineCap='round';ctx.strokeStyle='rgba(233,239,233,.8)';ctx.lineWidth=1.6;ctx.setLineDash([1,6]);ctx.beginPath();
      for(const q of ends){ctx.moveTo(X(q.e),Y(q.e));ctx.lineTo(X(q.h),Y(q.h))}ctx.stroke();ctx.setLineDash([]);
      ctx.strokeStyle=SILK;ctx.lineWidth=2.6;ctx.beginPath();ctx.moveTo(X(th.a),Y(th.a));ctx.lineTo(X(th.b),Y(th.b));ctx.stroke();
      if(!nbCalm){const ph=performance.now()/1100;ctx.fillStyle=SILK;
        for(const q of ends)for(let k=0;k<3;k++){const v=(ph+k/3)%1;ctx.globalAlpha=Math.sin(Math.PI*v);ctx.beginPath();ctx.arc(X(q.e)+(X(q.h)-X(q.e))*v,Y(q.e)+(Y(q.h)-Y(q.e))*v,2.4,0,TAU);ctx.fill()}ctx.globalAlpha=1}
      ctx.lineWidth=2;ctx.strokeStyle=SILK;ctx.beginPath();ctx.arc(X(T.Q),Y(T.Q),6.5,0,TAU);ctx.stroke();
      ctx.textBaseline='middle';ctx.textAlign='center';
      ends.forEach((q,i)=>{const no=th.no-1+i,near=no===T.no,lab=String(no);ctx.font=(near?'700':'500')+' 13px Inter,system-ui,sans-serif';
        const x=clamp(X(q.e)+q.u[0]*13,12,cw-12),y=clamp(Y(q.e)+q.u[1]*13,10,ch-10);
        ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';ctx.strokeText(lab,x,y);ctx.fillStyle=nbPrime(no)?PRIME:SILK;ctx.fillText(lab,x,y)});
      ctx.textAlign='start'}}
  // the directional diamond: to her right, always pointing the way she is heading
  if(st.nowbox){""")

# ------------------------------------------------------------------ panel logic
rep("let NB=null,nbErr=false;const nbL={};", "let NB=null,nbErr=false,nbPC=null,nbCam=null;const nbL={},nbCalm=matchMedia('(prefers-reduced-motion:reduce)').matches;")
rep("const nbFly=nbRow('A fly touches','A fly touches','fly');nbFly.hidden=true;",
    "const nbFly=nbRow('A fly touches','A fly touches','fly');nbFly.hidden=true;\nconst nbTch=nbRow('You touch','You touch','fly');nbTch.hidden=true;\nfor(const r of[nbFly,nbTch])$('nbt').insertBefore(r,$('nbch'));      // the fly and the touch stand above the seven directions, with the crossings of their radius")
rep("const nbMarks=sim.stitches.concat(sim.prey.map(P=>P.tHit)).sort((a,b)=>a-b);",
    r"""const nbMarks=sim.stitches.concat(sim.prey.map(P=>P.tHit)).sort((a,b)=>a-b);
// a touch holds while its piece of thread is on the web
const nbTouch=t=>{const T=st.touch;return T&&T.th.t0<=t&&t<T.th.t1?T:null};
// the sticky piece under a point of the film, and the crossing at its nearer end
const nbHit=(x,y)=>{if(!nbCam)return null;const wx=(x-nbCam.ox)/nbCam.sc,wy=(y-nbCam.oy)/nbCam.sc;let best=null,bd=14/nbCam.sc;
  for(const c of sim.cross){const th=c.th;if(!th||th.t0>st.t||st.t>=th.t1)continue;
    const ex=th.b[0]-th.a[0],ey=th.b[1]-th.a[1],u=clamp(((wx-th.a[0])*ex+(wy-th.a[1])*ey)/(ex*ex+ey*ey||1),0,1),px=th.a[0]+ex*u,py=th.a[1]+ey*u,d=Math.hypot(wx-px,wy-py);
    if(d<bd){bd=d;best={th,no:u<.5?th.no-1:th.no,Q:[px,py]}}}
  return best};
// the crossings along one radius, hub first, among those laid so far; during a strike a marker shows how far out she is
const nbChain=(t,S,T,P)=>{const tg=S||T,box=$('nbch');
  if(!tg){if(!box.hidden){box.hidden=true;nbL.ch=null}return}
  const ri=S?S.ri:sim.cross[T.no].ri,list=sim.crossBy[ri].filter(c=>c.t<=t),key=[S?'s':'t',tg.no,list.length,NB?1:0].join('|');
  if(nbL.ch!==key){nbL.ch=key;nbL.chk=-1;box.hidden=false;$('nbcht').textContent='Along the radius of '+tg.no+', hub first, every crossing is '+(tg.no%2?'odd':'even')+'.';$('nbchk').hidden=!S;
    const p=$('nbchn');p.textContent='';for(const c of list){const e=document.createElement('span');e.textContent=c.no;e.className=(nbPrime(c.no)?'p':'')+(c.no===tg.no?' t':'');p.appendChild(e)}
    if(S){p.insertBefore(document.createElement('i'),p.firstChild)}}
  if(S){const dH=Math.hypot(P.x-sim.H[0],P.y-sim.H[1]);let k=0;for(const c of list)if(c.d<=dH-2)k++;
    if(nbL.chk!==k){nbL.chk=k;const p=$('nbchn'),m=p.querySelector('i'),sp=p.querySelectorAll('span');if(m)p.insertBefore(m,sp[k]||null)}}};""")
rep("f=sim.flyAt(t),fno=f&&f.no!=null?f.no:null,key=[n,w.turn,S.id,fno,NB?1:nbErr?2:0].join('|');",
    "f=sim.flyAt(t),fno=f&&f.no!=null?f.no:null,T=nbTouch(t),key=[n,w.turn,S.id,fno,T?T.no:'',NB?1:nbErr?2:0].join('|');")
rep("nbFly.hidden=fno==null;if(fno!=null)nbFill(nbFly,fno,'n');",
    "nbFly.hidden=fno==null;if(fno!=null)nbFill(nbFly,fno,'n');nbTch.hidden=!T;if(T)nbFill(nbTch,T.no,'n');")
rep("  // a fly on the web: a dot on the rim, the way it lies from her\n",
    """  {const S2=sim.strikeAt(t),on=!!(fno!=null||T||S2);if(nbL.ton!==on){nbL.ton=on;$('nbt').hidden=!on}nbChain(t,S2,T,P)}
  // a touch: a ring on the rim, the way it lies from her
  const tq=T&&Math.hypot(T.Q[0]-P.x,T.Q[1]-P.y)>14?Math.round(Math.atan2(T.Q[1]-P.y,T.Q[0]-P.x)*60/Math.PI):null;
  if(nbL.tq!==tq){nbL.tq=tq;const e=$('nbtch');if(tq==null)e.setAttribute('display','none');else{const b=tq*Math.PI/60;e.removeAttribute('display');e.setAttribute('cx',(81.5*Math.cos(b)).toFixed(1));e.setAttribute('cy',(81.5*Math.sin(b)).toFixed(1))}}
  // a fly on the web: a dot on the rim, the way it lies from her
""")
rep(".then(a=>{if(!Array.isArray(a)||a.length!==442||a[441][0]!=='440')throw new Error('rows');NB=a.slice(1);dirty=true})",
    ".then(a=>{if(!Array.isArray(a)||a.length!==442||a[441][0]!=='440')throw new Error('rows');NB=a.slice(1);nbPC=sim.cross.filter(c=>nbPrime(c.no));dirty=true})")
rep("const nbOn=v=>{st.nowbox=v;", "const nbOn=v=>{if(!v)st.touch=null;st.nowbox=v;")
rep("labels:true,nowbox:true};", "labels:true,nowbox:true,touch:null};")

# lessons: each button opens the film at its moment, with the now box showing
rep("/* the storyboard: the film as still faces in order, each drawn once from the same timeline */",
    """/* lessons: each button opens the film at its moment, with the now box showing */
for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{nbOn(true);setView('web');seek(+b.dataset.t);st.playing=!!b.dataset.play;dirty=true};
/* the storyboard: the film as still faces in order, each drawn once from the same timeline */""")

# ------------------------------------------------------------------ pointer: the inset still switches the view; elsewhere a touch reads a thread
rep("""  if(x>=12&&x<=12+s&&y>=ch-s-12&&y<=ch-12)setView(st.view==='web'?'follow':'web')});""",
    """  if(x>=12&&x<=12+s&&y>=ch-s-12&&y<=ch-12){setView(st.view==='web'?'follow':'web');return}
  if(!st.nowbox)return;const hit=nbHit(x,y),was=st.touch;
  st.touch=hit&&!(was&&was.th===hit.th&&was.no===hit.no)?hit:null;if(st.touch||was)dirty=true});
cv.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse'||!st.nowbox)return;const r=cv.getBoundingClientRect(),c=nbHit(e.clientX-r.left,e.clientY-r.top)?'pointer':'';if(cv.style.cursor!==c)cv.style.cursor=c});""")
rep("  if(dirty){dirty=false;draw()}\n  requestAnimationFrame(frame)}",
    "  if(st.touch&&st.nowbox&&!nbCalm&&!over())dirty=true;      // the dots of a touch keep moving while the film waits\n  if(dirty){dirty=false;draw()}\n  requestAnimationFrame(frame)}")
rep("window.__web={sim,st,seek,setView,draw:()=>{dirty=false;draw()}};", "window.__web={sim,st,seek,setView,draw:()=>{dirty=false;draw()},cam:()=>nbCam};")

# ------------------------------------------------------------------ the search description, last
old_meta = s[s.index('<meta name="claude:search"'):]
old_meta = old_meta[:old_meta.index('>') + 1]
new_meta = ('<meta name="claude:search" content="An animated simulation of a garden spider building an orb web step by step and then catching prey in it. '
            'You can play, pause, scrub, change speed, follow the spider in close-up, and open a storyboard, a set of lessons and the scientific sources. '
            'A side panel counts every stitch as a now box from 0 to 440, with a diamond that turns with the spider, prime crossings marked on the web, '
            'and a readout for any thread you touch. A dark night-garden scene with pale silk threads; also called a spider web construction animation '
            'or orb-weaver web-building explainer.">')
rep(old_meta, new_meta)
content = new_meta.split('content="')[1][:-2]
assert len(content) < 600, len(content)
open(OUT, 'w', encoding='utf-8').write(s)
print('written', len(s.encode()), 'bytes; meta', len(content), 'chars')
