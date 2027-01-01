# Applies the now box (directional diamond + the sheet's rows) to the film, starting from the live v3 page.
# Everything here is additive: the film's timeline and its drawing are untouched.
SRC = '/home/claude/orbweb_test/index_v3_backup.html'
OUT = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, ('count', c, a[:120])
    s = s.replace(a, b)


# ---------------------------------------------------------------- builder: number the pieces, remember U-turn stitches
rep("twangs=[],notes=[];", "twangs=[],notes=[],uturns=[];")
rep("let t=0,p=[0,0],liveCur=null,reelCur=null,mode='';", "let t=0,p=[0,0],liveCur=null,reelCur=null,mode='',nCross=0;")
rep("thread('sticky',from,P,{ri:[e.i,e.i]});flash(P,'stk');stitch();",
    "thread('sticky',from,P,{ri:[e.i,e.i]});flash(P,'stk');stitch();uturns.push(t);")
rep("thread('sticky',from,P,{ri:[pi,e.i],rd:[pD,d]});", "thread('sticky',from,P,{ri:[pi,e.i],rd:[pD,d],no:++nCross});")
rep("const P={t0:t,tHit:t+.9,Q,from:add(Q,from),bursts:[]};prey.push(P);",
    "const P={t0:t,tHit:t+.9,Q,from:add(Q,from),bursts:[],no:th.no};prey.push(P);")
rep("  sim.count=(arr,x)=>lowerBound(arr,x+1e-9,v=>v);",
    """  sim.count=(arr,x)=>lowerBound(arr,x+1e-9,v=>v);
  // a now: within a stage the first stitch is 0 and each further stitch the next number; a U-turn stitch is not counted
  sim.nowAt=x=>{const s0=sim.stageAt(x).t-1e-6,k=sim.count(stitches,x),c=k-sim.count(stitches,s0),u=sim.count(uturns,x)-sim.count(uturns,s0);
    return{n:Math.max(0,c-u-1),turn:c>0&&uturns.indexOf(stitches[k-1])>=0}};
  sim.nowEnd=x=>sim.nowAt(sim.stageAt(x).t1-1e-4).n;
  sim.flyAt=x=>{for(const P of prey)if(x>=P.tHit&&!(P.tCut!=null&&x>=P.tCut)&&!(P.tGone!=null&&x>=P.tGone))return P;return null};""")
rep("faces,prey,pulses,twangs,notes});", "faces,prey,pulses,twangs,notes,uturns});")

# ---------------------------------------------------------------- markup
rep('<main><canvas id="cv" role="img" aria-label="Animation of a spider building an orb web between two plant stems, then catching prey in it"></canvas><div id="board" hidden></div>',
    '''<main><div id="cvw"><canvas id="cv" role="img" aria-label="Animation of a spider building an orb web between two plant stems, then catching prey in it"></canvas></div>
<aside id="nb" aria-label="Now box" tabindex="0">
  <h2 id="nbh2">The now box of 0</h2>
  <div class="nbtop">
    <svg id="nbd" viewBox="-86 -86 172 172" role="img" aria-label="A diamond whose marked tip points the way the spider is heading. The now is at its middle, with six other-than numbers around it.">
      <g id="nbg"><path d="M0,-30 L24,0 L0,30 L-24,0 Z"/><path class="tip" d="M0,-30 L6.8,-21.5 L-6.8,-21.5 Z"/></g>
      <circle id="nbfly" r="3.5" display="none"/>
      <text id="nbc" class="c">0</text><text id="nb0"></text><text id="nb1"></text><text id="nb2"></text><text id="nb3"></text><text id="nb4"></text><text id="nb5"></text>
    </svg>
    <div class="nbside">
      <p id="nbnow"><span id="nbof"></span><span id="nbst"></span></p>
      <div class="nbs"><button id="nbb" type="button" aria-label="One now back" title="One now back">&larr;</button><button id="nbf" type="button" aria-label="One now on" title="One now on">&rarr;</button></div>
      <p class="nbk"><i class="dot c"></i> closed<br><i class="dot o"></i> open<br><b class="pk">yellow</b> prime</p>
    </div>
  </div>
  <p id="nbmsg">Reading the sheet&rsquo;s rows&hellip;</p>
  <div id="nbr"></div>
  <div id="nbw"><h3>How and why it is here and no other place</h3><p id="nbwhy"></p><h3>Its naming cascaded with the primes, a guess</h3><p id="nbcas"></p></div>
  <p class="nbk">Closed: the sheet lists that number as naming this one back. Open: one way. These are rows of the sheet The 441 now boxes, laid beside the film; no study of spiders reports them. How a now is counted is under Sources.</p>
</aside><div id="board" hidden></div>''')

rep("main{position:relative}\ncanvas{position:absolute;inset:0;width:100%;height:100%;display:block}",
    """main{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:minmax(0,1fr)}
#cvw{position:relative;min-height:0}
canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
/* the now box: a side panel at 700px and wider, a strip under the film below that */
#nb{width:320px;overflow:auto;border-left:1px solid var(--line);background:var(--panel);padding:8px 10px 14px;display:grid;grid-template-columns:minmax(0,1fr);gap:6px;align-content:start}
#nb[hidden]{display:none}
#nb h2{font:600 18px/1.2 Spectral,Georgia,serif;margin:0;font-variant-numeric:tabular-nums}
#nb p{margin:0;font-size:13px;line-height:1.35}
.nbtop{display:grid;grid-template-columns:172px minmax(0,1fr);gap:8px;align-items:start}
.nbside{display:grid;gap:6px;align-content:start}
#nbnow span{display:block}
#nbst{min-height:2.7em;color:var(--dim)}
#nbof{font-variant-numeric:tabular-nums}
.nbs{display:flex;gap:6px}
.nbs button{width:44px;padding:0}
.nbs button:disabled{opacity:.4}
#nbd{width:172px;height:172px;display:block}
#nbd path{fill:none;stroke:var(--ink);stroke-width:1.5;stroke-linejoin:round}
#nbd path.tip{fill:var(--acc);stroke:none}
#nbd text{font:500 13px Inter,system-ui,sans-serif;fill:var(--ink);text-anchor:middle;dominant-baseline:central;font-variant-numeric:tabular-nums}
#nbd text.c{font:600 17px Inter,system-ui,sans-serif}
#nbd text.p{fill:var(--stk);font-weight:700}
#nbfly{fill:var(--stk)}
#nbmsg{color:var(--dim)}#nbmsg[hidden]{display:none}
#nbr{display:grid;gap:1px}
#nbr .r{display:grid;grid-template-columns:10px auto minmax(0,1fr) auto;column-gap:6px;align-items:baseline;padding:2px 5px;border-radius:6px}
#nbr .r.far{margin-top:6px}
#nbr .r.now{background:rgba(255,111,79,.14)}
#nbr .r.fly{background:rgba(246,231,173,.12);margin-bottom:6px}
#nbr .r[hidden]{display:none}
#nbr .l{font-size:13px;line-height:1.2;color:var(--dim);white-space:nowrap}
#nbr .r.now .l{color:var(--ink)}
#nbr .sh{display:none}
#nbr .f{font-size:13px;line-height:1.2;color:var(--dim);text-align:right;white-space:nowrap;overflow:hidden}
#nbr .f.p{color:var(--stk);font-weight:600}
#nbr .v{font:600 15px/1.05 Inter,system-ui,sans-serif;font-variant-numeric:tabular-nums;min-width:3ch;text-align:right}
#nbr small{grid-column:2/5;font-size:13px;line-height:1.2;min-height:1.2em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dot{width:8px;height:8px;border-radius:50%;display:inline-block;border:1.5px solid var(--ink);align-self:center}
.dot.c{background:var(--ink)}.dot.n{visibility:hidden}
.nbk{color:var(--dim)}.nbk .pk{color:var(--stk)}
#nbw h3{font:500 13px/1.3 Inter,system-ui,sans-serif;color:var(--dim);margin:6px 0 1px}
#nbw h3:first-child{margin-top:2px}
/* a short, wide window: the rows stand beside the diamond, so all of them show at once */
@media(min-width:1000px) and (max-height:780px){#nb{width:632px;grid-template-columns:300px minmax(0,1fr);column-gap:12px}
  #nb>*{grid-column:1}#nbr{grid-column:2;grid-row:1/span 6;align-self:start}}
@media(max-width:699px){main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1fr) auto}
  #nb{width:auto;border-left:0;border-top:1px solid var(--line);max-height:40vh;padding:6px max(16px,3vw) 8px;gap:4px}
  #nbd,#nb .nbk,#nbw{display:none}
  .nbtop{grid-template-columns:minmax(0,1fr)}
  .nbside{display:flex;align-items:center;justify-content:space-between;gap:10px}
  #nbst{min-height:0}
  #nbr{display:flex;flex-wrap:wrap;gap:2px 14px}
  #nbr .r,#nbr .r.far,#nbr .r.fly,#nbr .r.now{display:flex;gap:5px;padding:0 4px;margin:0}#nbr .r[hidden]{display:none}
  #nbr .f,#nbr small,#nbr .lg{display:none}#nbr .sh{display:inline}}""")
rep('#lab[aria-pressed=false]{color:var(--dim);text-decoration:line-through}',
    '#lab[aria-pressed=false],#nbx[aria-pressed=false]{color:var(--dim);text-decoration:line-through}')
rep('<button id="lab" type="button" aria-pressed="true">Move names</button>',
    '<button id="lab" type="button" aria-pressed="true">Move names</button>\n    <button id="nbx" type="button" aria-pressed="true">Now box</button>')

# ---------------------------------------------------------------- sources: say whose rows these are and how a now is counted
rep('</dl>\n<p><b>Coverage:</b>',
    '''</dl>
<h3>The now box</h3>
<dl>
<dt>Whose rows these are</dt><dd>The diamond and the columns beside the film are rows of the sheet The 441 now boxes, in the living files of Natural Intelligence (<a href="https://github.com/chris-j-handel/corus">corus on GitHub</a>, managing-table-v456-next, as it stood on 27 December 2026). They are that sheet&rsquo;s reading, laid beside the film. No study of spiders reports them, and nothing in the spider&rsquo;s movement here depends on them.</dd>
<dt>How a now is counted</dt><dd>By this film&rsquo;s own rule. Within each stage the first stitch is now 0 and every later stitch is one more. The six U-turn stitches of the sticky spiral are not counted. With the web at work she rests at 0, and a fly is numbered by the piece of sticky thread it lands on.</dd>
<dt>Why the sticky spiral runs 0 to 440</dt><dd>In this film the sticky spiral is laid in 440 pieces between neighbouring radii, with six U-turns. That count follows from the spacing the film uses on its 26 radii, not from a spider. In webs measured in this species the four quarters averaged 6.8 to 10.7 radii each, about 33 in all, crossed by 26 to 32 sticky threads (<a href="https://doi.org/10.1093/beheco/5.3.280">ap Rhisiart &amp; Vollrath 1994</a>). Multiplied out here, that is more than nine hundred crossings; the paper gives no total.</dd>
<dt>The seven directions</dt><dd>They are the sheet&rsquo;s columns, shown as it gives them. Two before, one before, one after and two after are the neighbours in the count. The far side with 440 is 440 less the number (for nought the sheet gives nought itself), the radius from the waist is its distance from 220, and the far side with 120 is what it lacks to the next 120.</dd>
<dt>The diamond</dt><dd>Its marked tip points the way she is heading. Ahead of it stand one after and two after, behind it one before and two before, on her left the far side with 440 and on her right the far side with 120. That placing is the film&rsquo;s choice. These six are the other-thans the living files name around a now box; the seventh direction, the radius from the waist, is in the rows only. In the rows, a filled dot means the sheet lists that number as closed, naming this one back, and a ring means open, one way. A yellow number is a prime. While a fly is on the web, a yellow dot on the rim shows which way it lies from her.</dd>
</dl>
<p><b>Coverage:</b>''')

# ---------------------------------------------------------------- state
rep("const st={t:0,playing:true,speed:'auto',view:'web',track:'recent',labels:true};",
    "const st={t:0,playing:true,speed:'auto',view:'web',track:'recent',labels:true,nowbox:true};")

# ---------------------------------------------------------------- drawing: the small diamond beside the spider
rep("  // inset: close-up when the whole web is shown, the whole web when following\n",
    """  // the directional diamond: to her right, always pointing the way she is heading
  if(st.nowbox){const sx=main.ox+G.P.x*main.sc,sy=main.oy+G.P.y*main.sc,off=Math.max(30,30*main.sc+12);let dx=sx+off,side=1;if(dx>cw-46){dx=sx-off;side=-1}
    ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;ctx.translate(dx,sy);ctx.rotate(G.P.a+Math.PI/2);ctx.lineJoin='round';
    ctx.beginPath();ctx.moveTo(0,-12);ctx.lineTo(7.5,0);ctx.lineTo(0,12);ctx.lineTo(-7.5,0);ctx.closePath();ctx.fillStyle='rgba(12,20,17,.92)';ctx.fill();ctx.lineWidth=1.5;ctx.strokeStyle=SILK;ctx.stroke();
    ctx.beginPath();ctx.moveTo(0,-12);ctx.lineTo(4.4,-4.9);ctx.lineTo(-4.4,-4.9);ctx.closePath();ctx.fillStyle=ACC;ctx.fill();
    ctx.setTransform(dpr,0,0,dpr,0,0);const lab=String(sim.nowAt(t).n);ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';const w=ctx.measureText(lab).width,x=side>0?dx+15:dx-15-w;
    ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';ctx.strokeText(lab,x,sy);ctx.fillStyle=SILK;ctx.fillText(lab,x,sy);nbUpdate(t,G.P)}
  // inset: close-up when the whole web is shown, the whole web when following
""")
rep("ctx.strokeText('fly',x,y);ctx.fillStyle=SILK;ctx.fillText('fly',x,y);", "ctx.strokeText(tag,x,y);ctx.fillStyle=SILK;ctx.fillText(tag,x,y);")
rep("const w=ctx.measureText('fly').width,x=clamp(main.ox+P.Q[0]*main.sc+12,6,cw-w-6)",
    "const tag=st.nowbox&&P.no?'fly · '+P.no:'fly',w=ctx.measureText(tag).width,x=clamp(main.ox+P.Q[0]*main.sc+12,6,cw-w-6)")

# ---------------------------------------------------------------- the panel
rep("/* the storyboard: the film as still faces in order, each drawn once from the same timeline */",
    """/* The now box. Its rows are the sheet The 441 now boxes, kept beside the page in now-boxes.json: the first record holds
   the sheet's column headings, then one record a number, nought to 440. Columns: 0 number, 1 odd or even and span, 2 form,
   3 name, 4 to 10 the seven other-than directions, 11 closed with, 12 open with, 13 outside, 14 how and why, 15 cascaded naming.
   Everything read from that file is put on the page as text. */
let NB=null,nbErr=false;const nbL={};
const NBL=[['Two before','Two before',4],['One before','One before',5],['Now','Now',0],['One after','One after',6],['Two after','Two after',7],['Far side with 440','Far side, 440',8],['Radius from the waist','From the waist',9],['Far side with 120','Far side, 120',10]];
const nbRow=(lg,sh,cls)=>{const r=document.createElement('div');r.className='r'+(cls?' '+cls:'');
  r.innerHTML='<i class="dot n" role="img"></i><span class="l"><span class="lg"></span><span class="sh"></span></span><span class="f"></span><b class="v"></b><small></small>';
  r.querySelector('.lg').textContent=lg;r.querySelector('.sh').textContent=sh;$('nbr').appendChild(r);return r};
const nbFly=nbRow('A fly touches','A fly touches','fly');nbFly.hidden=true;
const nbRows=NBL.map(([lg,sh],i)=>nbRow(lg,sh,i===2?'now':i===5?'far':''));
const nbSet=x=>new Set((x.replace(/\\(.*?\\)/g,'').match(/-?\\d+/g)||[]).map(Number));
const nbPrime=m=>!!(NB&&NB[m]&&NB[m][2]==='prime');
const nbFill=(r,m,mark)=>{const d=m!=null&&NB?NB[m]:null,c=r.children;      // m: a number of the sheet, or null where the sheet's cell is empty
  c[3].textContent=m==null?(NB?'\\u2014':''):m;c[2].textContent=d?d[2]:'';c[2].className='f'+(d&&d[2]==='prime'?' p':'');
  c[4].textContent=m==null?(NB?'outside nought to four hundred forty':''):d?(d[3]||d[15]):'';c[0].className='dot '+mark;c[0].setAttribute('aria-label',mark==='c'?'closed':mark==='o'?'open':'');c[0].setAttribute('aria-hidden',mark==='n')};
// along her heading: two after, one after, one before, two before; across it: the far side with 440, the far side with 120
const nbT=[0,1,2,3,4,5].map(i=>$('nb'+i)),nbP=[[0,-73],[0,-45],[0,45],[0,73],[-48,0],[48,0]];
const nbMarks=sim.stitches.concat(sim.prey.map(P=>P.tHit)).sort((a,b)=>a-b);
function nbUpdate(t,P){
  const w=sim.nowAt(t),n=w.n,S=sim.stageAt(t),f=sim.flyAt(t),fno=f&&f.no!=null?f.no:null,key=[n,w.turn,S.id,fno,NB?1:nbErr?2:0].join('|');
  if(nbL.key!==key){nbL.key=key;const d=NB?NB[n]:null;
    $('nbh2').textContent='The now box of '+n;$('nbst').textContent=w.turn?'U-turn, not counted':S.name;{const e=sim.nowEnd(t);$('nbof').textContent='now '+n+(e?' of '+e:'')}
    $('nbc').textContent=n;$('nbc').setAttribute('class','c'+(nbPrime(n)?' p':''));
    $('nbmsg').hidden=!!NB;if(nbErr)$('nbmsg').textContent='The sheet\\u2019s rows did not load. The film runs as before.';
    const closed=d?nbSet(d[11]):new Set(),open=d?nbSet(d[12]):new Set();
    NBL.forEach((L,i)=>{const r=nbRows[i];if(!L[2]){nbFill(r,n,'n');const sp=d&&d[1]?'Now \\u00b7 '+d[1]:'Now';r.querySelector('.lg').textContent=sp;r.querySelector('.sh').textContent='Now';return}
      const v=d?d[L[2]]:'',m=v===''?null:+v;nbFill(r,m,m==null?'n':open.has(m)?'o':closed.has(m)?'c':'n')});
    [7,6,5,4,8,10].forEach((ci,i)=>{const v=d?d[ci]:'';nbT[i].textContent=v;nbT[i].setAttribute('class',v!==''&&nbPrime(+v)?'p':'')});
    $('nbwhy').textContent=d?d[14]:'';$('nbcas').textContent=d?d[15]:'';
    nbFly.hidden=fno==null;if(fno!=null)nbFill(nbFly,fno,'n');
    $('nbf').disabled=sim.count(nbMarks,t)>=nbMarks.length}
  const q=((Math.round(P.a*90/Math.PI)*2+90)%360+360)%360;
  if(nbL.q!==q){nbL.q=q;const th=q*Math.PI/180,c=Math.cos(th),sn=Math.sin(th);$('nbg').setAttribute('transform','rotate('+q+')');
    nbP.forEach(([x,y],i)=>{nbT[i].setAttribute('x',(x*c-y*sn).toFixed(1));nbT[i].setAttribute('y',(x*sn+y*c).toFixed(1))})}
  // a fly on the web: a dot on the rim, the way it lies from her
  const fd=f?Math.hypot(f.Q[0]-P.x,f.Q[1]-P.y):0,fq=f&&fd>14?Math.round(Math.atan2(f.Q[1]-P.y,f.Q[0]-P.x)*60/Math.PI):null;
  if(nbL.fq!==fq){nbL.fq=fq;const e=$('nbfly');if(fq==null)e.setAttribute('display','none');else{const b=fq*Math.PI/60;e.removeAttribute('display');e.setAttribute('cx',(82*Math.cos(b)).toFixed(1));e.setAttribute('cy',(82*Math.sin(b)).toFixed(1))}}}
// one now back or on: to the stitch before or after, and the film waits there
const nbStep=dir=>{if(st.view==='board'||st.view==='sources')setView('web');const k=sim.count(nbMarks,st.t),i=dir>0?k:k-2;
  if(i<0)seek(0);else if(i<nbMarks.length){const nx=nbMarks[i+1];seek(nbMarks[i]+(nx!=null?Math.min(.03,(nx-nbMarks[i])/2):.03))}
  st.playing=false;dirty=true};
$('nbb').onclick=()=>nbStep(-1);$('nbf').onclick=()=>nbStep(1);
const nbOn=v=>{st.nowbox=v;$('nb').hidden=!v;$('nbx').setAttribute('aria-pressed',v);dirty=true};
$('nbx').onclick=()=>nbOn(!st.nowbox);nbOn(innerWidth>=700);
fetch('now-boxes.json').then(r=>{if(!r.ok)throw new Error('status '+r.status);return r.json()})
  .then(a=>{if(!Array.isArray(a)||a.length!==442||a[441][0]!=='440')throw new Error('rows');NB=a.slice(1);dirty=true})
  .catch(()=>{nbErr=true;dirty=true});
/* the storyboard: the film as still faces in order, each drawn once from the same timeline */""")
rep("if(d.view)setView(d.view)}", "if(typeof d.nowbox==='boolean')nbOn(d.nowbox);if(d.view)setView(d.view)}")
rep("hot.snapshot(()=>({t:st.t,speed:st.speed,view:st.view,track:st.track,playing:st.playing}))",
    "hot.snapshot(()=>({t:st.t,speed:st.speed,view:st.view,track:st.track,playing:st.playing,nowbox:st.nowbox}))")

# ---------------------------------------------------------------- the search description, last
old_meta = s[s.index('<meta name="claude:search"'):]
old_meta = old_meta[:old_meta.index('>') + 1]
new_meta = ('<meta name="claude:search" content="An animated simulation of a garden spider building an orb web step by step, from the bridge line '
            'to the sticky spiral, and then catching prey in it. You can play, pause, scrub the timeline, change speed, follow the spider in close-up, '
            'open a storyboard of still faces, and read the scientific papers each part rests on. A side panel counts every stitch as a now box from 0 to 440, '
            'with a diamond that turns with the spider and rows of related numbers. A dark night-garden scene with pale silk threads; also called a spider web '
            'construction animation or orb-weaver web-building explainer.">')
rep(old_meta, new_meta)
content = new_meta.split('content="')[1][:-2]
assert len(content) < 600, len(content)
open(OUT, 'w', encoding='utf-8').write(s)
print('written', len(s.encode()), 'bytes; meta', len(content), 'chars')
