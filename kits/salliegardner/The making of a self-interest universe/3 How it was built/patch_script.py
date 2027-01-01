#!/usr/bin/env python3
"""v11: Script. The whole film set out as a script beside the web: stage headings, her lines, the 441 scenes of the count, the lessons,
turn-backs and flies, worked out in the page from the film's own timeline. It follows the film, and a line that is touched takes the film there.
Built on the v10 page; every earlier view is left as it was."""
import re

SRC = '/home/claude/orbweb_test/index_v10_backup.html'
DST = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- styles and markup
rep('#tgn{position:absolute;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86)}#tgn[hidden]{display:none}',
    '#tgn{position:absolute;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86)}#tgn[hidden]{display:none}\n'
    '#scp{position:absolute;display:flex;flex-direction:column;background:#0d1612;border:1px solid rgba(233,239,233,.18);border-radius:10px;overflow:hidden}#scp[hidden]{display:none}\n'
    '#scp h2{font:600 13px/1.2 Inter,system-ui,sans-serif;color:var(--dim);margin:0;padding:9px 12px 7px;display:flex;justify-content:space-between;gap:10px}#scp h2 span{font-weight:400}\n'
    '#scl{list-style:none;margin:0;padding:0 4px 8px;overflow-y:auto;flex:1;min-height:0;position:relative;scrollbar-width:thin;outline-offset:-3px}\n'
    '#scl li{font-size:14px;line-height:1.3;padding:5px 8px;border-radius:7px;cursor:pointer;opacity:.86;display:grid;grid-template-columns:36px minmax(0,1fr) auto;column-gap:10px;align-items:baseline}\n'
    '#scl li.p{opacity:.72}#scl li.on{opacity:1;color:#fff;background:rgba(255,111,79,.22)}#scl li:hover{background:rgba(233,239,233,.08)}#scl li.on:hover{background:rgba(255,111,79,.28)}\n'
    '#scl li b{font-weight:600;text-align:right;font-variant-numeric:tabular-nums}#scl li.pr b{color:var(--prime)}\n'
    '#scl li .q{color:var(--dim);font-size:13px;white-space:nowrap}#scl li small{grid-column:2/-1;font-size:13px;color:var(--dim)}\n'
    '#scl li.k0{display:block;margin-top:10px;font:600 13px/1.3 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--stk)}\n'
    '#scl li.k0 small{display:block;letter-spacing:0;text-transform:none;font-weight:400}\n'
    '#scl li.k1{display:block;font:500 15px/1.3 Spectral,Georgia,serif;padding-left:54px;text-wrap:pretty}\n'
    '#scl li.k2{display:block;font-size:13px;color:var(--stk);padding-left:54px}#scl li.k3{display:block;font-size:13px;font-style:italic;color:var(--dim);padding-left:54px}\n'
    '#scp.noq li .q{display:none}#scp.nar h2 span{display:none}#scp.nar li{grid-template-columns:30px minmax(0,1fr);column-gap:8px}#scp.nar li.k1,#scp.nar li.k2,#scp.nar li.k3{padding-left:12px}\n'
    '@media (pointer:coarse){#scl li{padding-top:13px;padding-bottom:13px}}')
rep('<option value="tog">Side by side</option>', '<option value="tog">Side by side</option><option value="scr">Script</option>')
rep('<button id="tgn" type="button" aria-label="Next picture" title="Show the next picture" hidden>Next</button></div>',
    '<button id="tgn" type="button" aria-label="Next picture" title="Show the next picture" hidden>Next</button>\n'
    '  <section id="scp" aria-label="The script" hidden><h2>The script<span>touch a line to go there</span></h2>'
    '<ol id="scl" tabindex="0" role="listbox" aria-label="The film as a script. The up and down arrow keys move line by line."></ol></section></div>')

# ---------------------------------------------------------------- the split between the web's pane and the room beside it, shared by both views
rep("""function tgLay(){const tiny=TG.rh<158,key=cw+'|'+ch+'|'+tiny;if(TG.key===key)return TG.L;TG.key=key;
  const m=8,wide=cw/ch>=1.25,small=cw*ch<200000,panes=[];let web,r;      // on a small canvas the web and the other picture share the room more evenly
""", """function tgSplit(tiny){const m=8,wide=cw/ch>=1.25,small=cw*ch<200000;let web,r;      // the web's pane and the room beside or under it; on a small canvas the two share the room more evenly
""")
rep("""  if(tiny){web=[0,0,cw,ch];r=[0,0,0,0]}      // a film area too short for a second picture keeps the web alone
  const[x,y,w,h]=r;
""", """  if(tiny){web=[0,0,cw,ch];r=[0,0,0,0]}      // a film area too short for a second picture keeps the web alone
  let cam=fit(web[0],web[1],web[2],web[3]);
  if(wide&&small&&!tiny){const low=fit(web[0],web[1]+50,web[2],web[3]-50);if(low.sc>=cam.sc*.8)cam=low}      // there the web sits below the Sound button, unless that would cost it a fifth of its size
  return{web,r,cam}}
function tgLay(){const tiny=TG.rh<158,key=cw+'|'+ch+'|'+tiny;if(TG.key===key)return TG.L;TG.key=key;
  const m=8,panes=[],{web,r,cam}=tgSplit(tiny),[x,y,w,h]=r;
""")
rep("""  let cam=fit(web[0],web[1],web[2],web[3]);
  if(wide&&small&&!tiny){const low=fit(web[0],web[1]+50,web[2],web[3]-50);if(low.sc>=cam.sc*.8)cam=low}      // there the web sits below the Sound button, unless that would cost it a fifth of its size
  return TG.L={web,panes,one,cam}}""", """  return TG.L={web,panes,one,cam}}""")

# ---------------------------------------------------------------- draw(), frame(), the sheet's arrival
rep("const tg=st.view==='tog'?tgLay():null,base=whole,", "const tg=st.view==='tog'?tgLay():st.view==='scr'?scLay():null,base=whole,")
rep("  if(st.story&&!tg)stUpdate(t);", "  if(st.story&&!tg)stUpdate(t);if(st.view==='scr')scSync(t);")
rep("  if(dirty){dirty=false;draw()}\n  requestAnimationFrame(frame)}", "  if(dirty){dirty=false;draw()}\n  if(st.view==='scr')scRoll();\n  requestAnimationFrame(frame)}")
rep("nbPC=sim.cross.filter(c=>nbPrime(c.no));dirty=true})", "nbPC=sim.cross.filter(c=>nbPrime(c.no));scPrimes();dirty=true})")

# ---------------------------------------------------------------- the view itself
BLOCK = r'''/* The script: the whole film set out as a script beside the web. Each stage is a heading; her lines stand where she speaks; the scenes of the
   count, the stitches of the sticky spiral, take one line each, with what else happens at that crossing; the lessons, the six turn-backs and
   the two flies stand at their moments. All of it is worked out here from the film's own timeline, so it cannot disagree with the film.
   The line that is playing sits in the middle, and a line that is touched takes the film there. */
const SC={rows:[],els:[],cls:[],i:-1,key:'',L:null,goal:null,jump:true,nar:null,pin:null,pinT:0};
{const rows=SC.rows,H=sim.H,tn=[],turns=[],lap=[],marks=[],mark=(n,str)=>{(marks[n]=marks[n]||[]).push(str)},stk=sim.stages.find(g=>g.id==='sticky');
 for(const t of sim.stitches){if(sim.stageAt(t+1e-6).id!=='sticky')continue;const w=sim.nowAt(t+1e-6);if(w.turn)turns.push(t);else tn[w.n]=t}      // a scene is a stitch of the sticky spiral that is not a turn-back
 for(const ri in sim.crossBy)sim.crossBy[ri].forEach((c,k)=>{lap[c.no]=k+1});      // a crossing's place on its radius, counted out from the hub
 // her moves between one scene and the next, in the film's own move names, said in few words and in fewer for a narrow column
 const SH={'in along the radius':['in','in'],'across the first spiral':['across first spiral','across'],'out along the radius':['out','out'],'across':['straight across','straight across'],'turns back':['turns back','turns back'],'turns around':['turns around at the rim','turns around at the rim']};
 let q=0;const segs=sim.segs,between=(a,b)=>{const out=[];while(q<segs.length&&segs[q].t1<=a+1e-9)q++;for(let k=q;k<segs.length&&segs[k].t0<b-1e-9;k++){const m=segs[k].m;if(m&&m!=='stitch'&&out[out.length-1]!==m)out.push(m)}return out};
 const say=(ms,j,n)=>{const p=ms.map(m=>SH[m]?SH[m][j]:m);if(!n&&!j&&p[p.length-1]==='out')p[p.length-1]='out along the radius';if(!n&&j)p.length=Math.min(p.length,1);
   const lead=p[0]&&p[0].startsWith('turns')?p.shift()+(p.length?'; ':''):'',str=lead+p.join(', ');return str?str[0].toUpperCase()+str.slice(1):''};
 // what else belongs to a crossing: the coil's near return, the meeting at the waist, the flies and her runs toward them
 mark(220,'The now meets its far side with 440.');mark(296,'On the coil, 414 stands in line with this, 118 steps on.');mark(414,'On the coil, this stands in line with 296, 118 steps back.');
 const flies=new Set(sim.prey.map(P=>P.no));
 sim.prey.forEach((P,i)=>{const nth=i?'second':'first';let far=0;for(let t=P.tHit;t<=(P.tBack||sim.T);t+=.02){const p=sim.pos(t);far=Math.max(far,Math.hypot(p[0]-H[0],p[1]-H[1]))}
   for(const c of sim.crossBy[P.ri]||[])if(c.d<=far-2)mark(c.no,'Later she passes this on her run toward the '+nth+' fly.');      // the same rule the now box uses for a crossing she has passed
   mark(P.no,P.tCut?'Later the '+nth+' fly lands here, and she cuts it out.':'Later the '+nth+' fly lands here, and tears free before she reaches it.')});
 for(const th of sim.byKind.sticky||[])if(th.no!=null&&th.t1<sim.T&&!flies.has(th.no))mark(th.no,'Later the thread that ends here is cut away with a fly.');
 const add=(t,k,o)=>rows.push(Object.assign({t,k},o));
 for(const g of sim.stages)add(g.t,0,{txt:g.name,sub:g.id==='sticky'?'The count: '+tn.length+' scenes, 0 to '+(tn.length-1):''});
 for(const c of sim.caps)add(c.t,1,{txt:VOICE.get(c.s)||c.s});
 [...$('less').querySelectorAll('ol>li')].forEach((li,i)=>add(+li.querySelector('button').dataset.t,2,{txt:'Lesson '+(i+1)+' \u00b7 '+li.querySelector('h3').textContent}));
 for(const t of turns)add(t,3,{txt:'She turns back. This stitch is not counted.'});
 sim.prey.forEach((P,i)=>add(P.tHit,3,{txt:(i?'A second fly':'A fly')+' lands by crossing '+P.no+'.'}));
 for(let n=0;n<tn.length;n++){if(tn[n]==null)continue;const ms=between(n?tn[n-1]:stk.t,tn[n]);add(tn[n],4,{n,mv:[say(ms,0,n),say(ms,1,n)],ri:sim.cross[n].ri,lap:lap[n],marks:marks[n]||[]})}
 rows.sort((a,b)=>a.t-b.t||a.k-b.k);
 const ol=$('scl');rows.forEach((r,k)=>{const li=document.createElement('li'),el=(tag,cls,txt)=>{const e=document.createElement(tag);if(cls)e.className=cls;e.textContent=txt;li.appendChild(e)};
   li.id='scr'+k;li.setAttribute('role','option');
   if(r.k===4){el('b','',r.n);el('span','m',r.mv[0]);el('span','q','radius '+r.ri+' \u00b7 lap '+r.lap);if(r.marks.length)el('small','',r.marks.join(' '))}
   else{li.textContent=r.txt;if(r.sub)el('small','',r.sub)}
   SC.cls[k]='k'+r.k;li.className=SC.cls[k];ol.appendChild(li);SC.els[k]=li})}
function scPrimes(){SC.rows.forEach((r,k)=>{if(r.k===4&&nbPrime(r.n)){SC.cls[k]='k4 pr';SC.els[k].className=SC.cls[k]+(k<SC.i?' p':k===SC.i?' on':'')}})}      // once the sheet is in: its primes in yellow, as on the web
function scLay(){const tiny=TG.rh<158,key=cw+'|'+ch+'|'+tiny;if(SC.key===key)return SC.L;SC.key=key;
  const sp=tgSplit(tiny),[x,y,w,h]=sp.r,p=$('scp'),show=w>=150&&h>=110;p.hidden=!show;
  if(show){p.style.left=x+'px';p.style.top=y+'px';p.style.width=w+'px';p.style.height=h+'px';p.classList.toggle('noq',w<410);const nar=w<300;p.classList.toggle('nar',nar);
    if(nar!==SC.nar){SC.nar=nar;SC.rows.forEach((r,k)=>{if(r.k===4)SC.els[k].children[1].textContent=r.mv[nar?1:0]})}}
  SC.goal=-1;return SC.L=show?{web:sp.web,panes:[],one:false,cam:sp.cam}:{web:[0,0,cw,ch],panes:[],one:false,cam:fit(0,0,cw,ch)}}
// the line that is playing: the last one whose moment has come. Lines before it are a little less clear, lines after it a little less bright
function scSync(t){if($('scp').hidden)return;const R=SC.rows,E=SC.els,cl=SC.cls;let lo=0,hi=R.length-1;while(lo<hi){const mid=(lo+hi+1)>>1;if(R[mid].t<=t+1e-6)lo=mid;else hi=mid-1}
  if(SC.pin!=null){if(Math.abs(t-SC.pinT)<1e-9)lo=SC.pin;else SC.pin=null}      // a line that was touched stays the one lit until the film moves on
  const i=lo,a=SC.i;if(i===a&&SC.goal!==-1)return;
  if(a<0)for(let k=0;k<E.length;k++)E[k].className=cl[k]+(k<i?' p':k===i?' on':'');
  else if(i>a){for(let k=a;k<i;k++)E[k].className=cl[k]+' p';E[i].className=cl[i]+' on'}
  else if(i<a){for(let k=i+1;k<=a;k++)E[k].className=cl[k];E[i].className=cl[i]+' on'}
  if(a>=0&&a!==i)E[a].removeAttribute('aria-selected');E[i].setAttribute('aria-selected','true');const ol=$('scl');ol.setAttribute('aria-activedescendant',E[i].id);
  SC.i=i;SC.goal=Math.max(0,Math.min(ol.scrollHeight-ol.clientHeight,E[i].offsetTop-(ol.clientHeight-E[i].offsetHeight)/2))}
function scRoll(){if(SC.goal==null||SC.goal<0)return;const ol=$('scl'),d=SC.goal-ol.scrollTop;      // the list glides to keep that line in the middle, then lets go
  if(SC.jump||nbCalm||Math.abs(d)<1.5){ol.scrollTop=SC.goal;SC.goal=null;SC.jump=false}else ol.scrollTop+=Math.sign(d)*Math.max(1,Math.abs(d)*.3)}
const scGo=k=>{const r=SC.rows[k];seek(r.t+(r.k===2?0:.02));SC.pin=k;SC.pinT=st.t};
$('scl').addEventListener('click',e=>{const li=e.target.closest('li'),k=li?SC.els.indexOf(li):-1;if(k>=0)scGo(k)});
$('scl').addEventListener('keydown',e=>{const d={ArrowDown:1,ArrowUp:-1,PageDown:10,PageUp:-10}[e.key],n=SC.rows.length;let k=SC.pin!=null&&st.t===SC.pinT?SC.pin:SC.i<0?0:SC.i;      // from the line last touched, so that quick presses add up
  if(d)k+=d;else if(e.key==='Home')k=0;else if(e.key==='End')k=n-1;else return;e.preventDefault();scGo(clamp(k,0,n-1))});
'''
rep('/* lessons: each button opens the film at its moment, with the now box showing */\n',
    BLOCK + '/* lessons: each button opens the film at its moment, with the now box showing */\n')

# ---------------------------------------------------------------- controls
rep("function setView(v){st.view=v;$('view').value=v;$('cvw').classList.toggle('tg',v==='tog');if(v==='tog')TG.key='';else $('tgn').hidden=true;"
    "cv.setAttribute('aria-label',v==='tog'?'The same moment of the film in four pictures: the spider on her web, the count\\u2019s coil, the web as a tube, and the rows as a score':TG.lab);",
    "function setView(v){st.view=v;$('view').value=v;$('cvw').classList.toggle('tg',v==='tog'||v==='scr');if(v==='tog')TG.key='';else $('tgn').hidden=true;"
    "if(v==='scr'){SC.key='';SC.jump=true}else $('scp').hidden=true;"
    "cv.setAttribute('aria-label',v==='tog'?'The same moment of the film in four pictures: the spider on her web, the count\\u2019s coil, the web as a tube, and the rows as a score':v==='scr'?'The spider on her web, with the film\\u2019s script beside it':TG.lab);")
rep("  if(st.view==='tog'){if(tgOut(x,y)){tgClick(x,y);return}}else if(x>=12&&x<=12+s&&y>=ch-s-12&&y<=ch-12){setView(st.view==='web'?'follow':'web');return}",
    "  if(st.view==='tog'){if(tgOut(x,y)){tgClick(x,y);return}}else if(st.view==='scr'){if(scOut(x,y))return}else if(x>=12&&x<=12+s&&y>=ch-s-12&&y<=ch-12){setView(st.view==='web'?'follow':'web');return}")
rep("c=(st.view==='tog'&&tgOut(px,py)?tgCan(tgAt(px,py)):nbHit(px,py))?'pointer':'';",
    "c=(st.view==='tog'&&tgOut(px,py)?tgCan(tgAt(px,py)):st.view==='scr'&&scOut(px,py)?null:nbHit(px,py))?'pointer':'';")
rep("const tgOut=(x,y)=>{const L=TG.L;return!!L&&!(x>=L.web[0]&&x<L.web[0]+L.web[2]&&y>=L.web[1]&&y<L.web[1]+L.web[3])};",
    "const tgOut=(x,y)=>{const L=TG.L;return!!L&&!(x>=L.web[0]&&x<L.web[0]+L.web[2]&&y>=L.web[1]&&y<L.web[1]+L.web[3])};\n"
    "const scOut=(x,y)=>{const L=SC.L;return!!L&&!(x>=L.web[0]&&x<L.web[0]+L.web[2]&&y>=L.web[1]&&y<L.web[1]+L.web[3])};")
rep("window.__web={tg:{S:TG,info:tgInfo,at:tgAt,can:tgCan,co:CO,tu:TU},", "window.__web={sc:SC,tg:{S:TG,info:tgInfo,at:tgAt,can:tgCan,co:CO,tu:TU},")

# ---------------------------------------------------------------- Sources
rep("for the comb that starts at 14.</dd>\n</dl>\n<p><b>Coverage:</b>",
    "for the comb that starts at 14.</dd>\n"
    "<dt>The script</dt><dd>The Script view sets the whole film out as a script beside the web: each stage as a heading, her lines where she speaks, the 441 scenes of the count one to a line, "
    "and at their moments the lessons, the six turn-backs and the two flies. It follows the film, and a line that is touched takes the film to that moment. "
    "It is worked out from the film&rsquo;s own timeline each time the page opens, so it cannot disagree with the film. "
    "A scene is one stitch of the sticky spiral; the lap is the crossing&rsquo;s place on its radius counted out from the hub; the moves are the film&rsquo;s own move names in fewer words. "
    "The sheet The movie script: 441 scenes holds the same scenes with more columns. It is a separate copy of fixed values and does not follow the film.</dd>\n"
    "</dl>\n<p><b>Coverage:</b>")

# ---------------------------------------------------------------- the page's description, kept true
m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert m
new = ('Webbing a universe is aiming: an animated simulation of a garden spider building an orb web and catching prey in it. '
       'Play, pause, scrub, change speed, follow the spider in close-up, or set the web beside a coil of its count, a tube, a score or a scrolling script of its 441 scenes. '
       'Sound plays each stitch as a chord. A box tells the story in the spider&rsquo;s voice, and a side panel counts each stitch as a now box, 0 to 440, with prime crossings marked. '
       'With storyboard, lessons and sources. A dark night-garden scene; also called a spider web construction animation or orb-weaver explainer.')
assert len(new) < 600, len(new)
s = s.replace(m.group(0), '<meta name="claude:search" content="' + new + '">')

open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s.encode('utf-8')), 'bytes; description', len(new), 'chars')
