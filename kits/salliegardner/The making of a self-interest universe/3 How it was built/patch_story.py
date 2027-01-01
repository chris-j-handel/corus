# Title, subtitle, and her story: a box in the empty space beside the web that rolls through the captions in her voice,
# two priors above the now and two nexts below it. Applied on top of the live v5 page. Additive: the film's timeline is untouched.
import json
SRC = '/home/claude/orbweb_test/index_v5_backup.html'
OUT = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, ('count', c, a[:120])
    s = s.replace(a, b)


# ------------------------------------------------------------------ the first spiral
# The papers call it the auxiliary or temporary spiral. "Scaffold" was this film's metaphor; it goes, and the thread is named for what it is:
# the first spiral, which the sticky spiral then travels in along and replaces.
caps = json.load(open('/home/claude/orbweb_build/caps_unique.json', encoding='utf-8'))


def ren(a, b, n=1, in_caps=0):
    """Rename in the page, and in the list of captions where the text is a caption's."""
    global caps
    rep(a, b, n)
    hit = sum(a in c for c in caps)
    assert hit == in_caps, ('captions', hit, a[:60])
    caps = [c.replace(a, b) for c in caps]


ren("stage('aux','Scaffold spiral')", "stage('aux','First spiral')")
ren("/* ================= 4. hub laps and the scaffold spiral ================= */", "/* ================= 4. hub laps and the first spiral ================= */")
ren("Then a wide temporary spiral, from the hub out to the rim, one stitch on every radius. It is scaffolding, a walkway for the next job, and it will not stay.",
    "Then a wide first spiral, from the hub out to the rim, one stitch on every radius. It is a walkway for the next job, and it will not stay.", in_caps=1)
ren("face('Scaffold spiral: in, across, out')", "face('First spiral: in, across, out')")
ren("so the sticky spiral coils the same way as the scaffold it follows.", "so the sticky spiral coils the same way as the first spiral it follows.", in_caps=1)
ren("In along the radius, across the scaffold, out along the next radius: a front leg", "In along the radius, across the first spiral, out along the next radius: a front leg", in_caps=1)
ren("along a radius, across the scaffold, along the next radius, with a stitch at every crossing, and so around the web.",
    "along a radius, across the first spiral, along the next radius, with a stitch at every crossing, and so around the web.", in_caps=1)
ren("mode='across the scaffold';", "mode='across the first spiral';")
ren("Inside the last scaffold lap the radii are close enough to step straight across.", "Inside the last lap of the first spiral the radii are close enough to step straight across.", in_caps=1)
ren("face('Scaffold cut away behind her',", "face('First spiral cut away behind her',")
ren("Where the sticky line catches up with the scaffold she bites that stretch away behind her, and uses the next lap in.",
    "Where the sticky line catches up with the first spiral she bites that stretch away behind her, and uses the next lap in.", in_caps=1)
ren("// curled-up scraps of cut scaffold", "// curled-up scraps of the cut first spiral")
# lessons
ren("she lays a wide temporary spiral, one stitch on every radius.</p><p><b>On the surface</b> It is scaffolding. It ties each radius to the next and gives her a walkway, and she bites it away as the sticky spiral takes its place.</p>",
    "she lays a wide first spiral, one stitch on every radius.</p><p><b>On the surface</b> It ties each radius to the next and gives her a way across. For a while both spirals are on the web together: the sticky one travels in along the first and takes its place, stretch by stretch.</p>")
ren(">Show the scaffold</button>", ">Show the first spiral</button>")
ren("along a radius, across the scaffold, along the next radius, with a stitch at every crossing.</p>", "along a radius, across the first spiral, along the next radius, with a stitch at every crossing.</p>")
# sources
ren("<dt>Scaffold spiral</dt><dd>Built from the centre outward,", "<dt>First spiral</dt><dd>The papers call it the auxiliary or temporary spiral. Built from the centre outward,")
ren("the sticky spiral then kept the coiling of the scaffold (", "the sticky spiral then kept the coiling of the first spiral (")
ren("<dd>The scaffold is her bridge between radii. Each scaffold lap serves several sticky laps and is then bitten away piece by piece,",
    "<dd>The first spiral is her bridge between radii. Each of its laps serves several sticky laps and is then bitten away piece by piece,")
ren("and the distance to the scaffold is a second cue (", "and the distance to the first spiral is a second cue (")
ren("/radius|scaffold|lap|stitch|across|turns back/", "/radius|lap|stitch|across|turns back/")
assert 'scaffold' not in s.lower(), 'the word is still on the page'

# ------------------------------------------------------------------ her voice: one line for each of the film's captions, in order
voice = [
    "I let a fine line drift until it snags.",
    "I pull it tight and cross, laying a bridge.",
    "Back across with a second line, left slack.",
    "At its middle my weight draws it into a V.",
    "From the fork I drop to the twig below\u2026",
    "\u2026and pull tight: a Y. Its fork is my hub.",
    "One route to a first hub. They say my kind has many.",
    "Two more lines out the long way, provisional\u2026",
    "\u2026reeled up as I walk back, the lasting line behind me.",
    "I feel for the widest gap and take a line out beside it.",
    "Walking back, I lay the lasting radius behind me.",
    "Left, right, each below the last: my hub stays balanced.",
    "A frame thread: I fasten far out on one radius\u2026",
    "\u2026through my hub, out the next radius, pulled tight.",
    "Coming home along it, I carry in one more radius.",
    "The last radius is in. Tight laps bind my hub.",
    "A wide first spiral out to the rim: my way back in for the next job.",
    "Too far to step across here: in, across, and out again.",
    "At the rim I turn around. Outward becomes inward.",
    "My leg finds the last sticky lap. I fasten one reach inside.",
    "More room below my hub, so I double back with part-laps.",
    "Where the sticky line meets the first spiral, I bite the first away.",
    "Along, across, along, and a stitch at every crossing.",
    "In here I can step straight across.",
    "I stop short of the hub and rebuild its tangled centre\u2026",
    "\u2026and settle head down, feet on the radii, waiting.",
    "The web is my sense of touch now. Eight feet on the lines.",
    "Something flies in. Radii take the blow, the spiral holds.",
    "It struggles. The tremor runs in and I turn to face it.",
    "Two or three sharp tugs. I feel for what comes back.",
    "I dash out along the radius beside it and touch it.",
    "A bite, a wrapping. I cut it out and carry it home.",
    "My cousin Cyclosa, they say, pulls harder where food came before.",
    "Another, above me. I turn right round and climb, half as fast.",
    "It tears free before I get there. They often do.",
    "Perhaps that is why my web is larger below, and I face down.",
    "Tomorrow I will likely take this web down, eat the silk, and build again, often on the old frame.",
]
assert len(caps) == len(voice) == 37
pairs = json.dumps([[c, v] for c, v in zip(caps, voice)], ensure_ascii=False, separators=(',', ':'))
assert '</script' not in pairs.lower()

# ------------------------------------------------------------------ title and subtitle
rep("<title>Orb web weaving</title>", "<title>Webbing a universe is aiming</title>")
rep('''    <h1>Orb web weaving</h1>
    <div id="stg"><i id="dot"></i><span id="stgn">Bridge line</span></div>
    <div id="src">''', '''    <h1>Webbing a universe is aiming</h1>
    <div id="stg"><i id="dot"></i><span id="stgn">Bridge line</span></div>
  </div>
  <div class="top">
    <p id="sub">Observing the inception of a living interest network</p>
    <div id="src">''')
rep("header{padding:14px max(16px,3vw) 8px;display:grid;gap:6px}", "header{padding:12px max(16px,3vw) 6px;display:grid;gap:4px}\n#sub{margin:0;font:500 15px/1.3 Inter,system-ui,sans-serif;color:var(--ink)}")

# ------------------------------------------------------------------ the story box, in the film's own space
rep('''aria-label="Animation of a spider building an orb web between two plant stems, then catching prey in it"></canvas></div>''',
    '''aria-label="Animation of a spider building an orb web between two plant stems, then catching prey in it"></canvas>
  <section id="sty" aria-label="Her story: the two lines before, the line now, and the two lines after" hidden><div class="vp"><ol id="styl"></ol></div><button id="styc" type="button" aria-label="Hide her story" title="Hide her story">&times;</button></section>
  <button id="styo" type="button" hidden>Story</button></div>''')
rep("#cvw{position:relative;min-height:0}",
    """#cvw{position:relative;min-height:0}
/* her story: five rows, the now brilliant in the middle, two priors above it and two nexts below */
#sty{position:absolute;background:rgba(13,22,18,.9);border:1px solid var(--line);border-radius:12px;overflow:hidden}
#sty[hidden],#styo[hidden]{display:none}
#sty .vp{position:absolute;inset:0;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 13%,#000 87%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 13%,#000 87%,transparent 100%)}
#styl{position:relative;list-style:none;margin:0;padding:0 8px;display:grid;gap:5px;transition:transform .7s cubic-bezier(.34,1.45,.64,1)}
#styl li{font:500 15px/1.3 Spectral,Georgia,serif;color:var(--ink);opacity:0;transition:opacity .7s,color .7s;padding:3px 8px;border-radius:8px;text-wrap:pretty}
#styl.jump,#styl.jump li{transition:none}
#styl li.p2{opacity:.42}#styl li.p1{opacity:.62}#styl li.n1{opacity:.8}#styl li.n2{opacity:.56}
#styl li.now{opacity:1;color:#fff;text-shadow:0 0 14px rgba(255,255,255,.3);background:linear-gradient(90deg,rgba(255,111,79,.27) calc(var(--p,0)*100%),rgba(255,111,79,.13) 0)}
#styc{position:absolute;top:0;right:0;width:36px;height:36px;padding:0;border:0;background:none;color:var(--dim);font-size:20px;line-height:1}
#styo{position:absolute;left:12px;top:12px;height:36px;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86);color:var(--dim)}""")

# ------------------------------------------------------------------ sources: say what the story box is
rep("<dt>The clock is not hers</dt>",
    "<dt>Her story</dt><dd>The box beside the web retells each caption in her voice, with the two lines before it above and the two after it below. It is a way of telling the same sequence. It adds nothing the captions do not say, and it is not a report of what a spider thinks.</dd>\n<dt>The clock is not hers</dt>")

# ------------------------------------------------------------------ state
rep("labels:true,nowbox:true,touch:null};", "labels:true,nowbox:true,touch:null,story:true};")

# ------------------------------------------------------------------ drawing: the web moves aside for the story box
rep("""let whole=fit(0,0,cw,ch);if(alt.sc>=whole.sc*.9)whole=alt;
  const fp=smoothPos(t,.6),follow=centred(Math.max(whole.sc*3.4,1.9),cw/2,ch/2,fp[0],fp[1]);""",
    """let whole=fit(0,0,cw,ch);if(alt.sc>=whole.sc*.9)whole=alt;
  const base=whole,SL=st.story?stLay(s,base):null;if(SL)whole=SL.cam;      // with her story showing, the web keeps clear of its box
  const fp=smoothPos(t,.6),follow=centred(Math.max(base.sc*3.4,1.9),SL?SL.cx:cw/2,SL?SL.cy:ch/2,fp[0],fp[1]);""")
rep("scene(centred(clamp(whole.sc*3.3,1.9,3.4),ix+s/2,iy+s/2,lp[0],lp[1]),t,G,rateNow,false)", "scene(centred(clamp(base.sc*3.3,1.9,3.4),ix+s/2,iy+s/2,lp[0],lp[1]),t,G,rateNow,false)")
rep("  hud(t,rateNow)}\n", "  if(st.story)stUpdate(t);\n  hud(t,rateNow)}\n")
rep("  sim.capAt=x=>{", "  sim.capIx=x=>Math.max(0,lowerBound(caps,x+1e-9,c=>c.t)-1);\n  sim.capAt=x=>{")

# ------------------------------------------------------------------ the story module
rep("/* lessons: each button opens the film at its moment, with the now box showing */",
    """/* Her story. One row for each caption of the film, retold in her voice. Five show at a time: the two before above the now, the two
   after below it. The box takes the empty space beside the web when there is room at its side, else a band above it. */
const VOICE=new Map(""" + pairs + """);
const stRows=sim.caps.map(c=>{const li=document.createElement('li');li.textContent=VOICE.get(c.s)||c.s;$('styl').appendChild(li);return li});
const stS={i:-1,key:'',lit:[],p:-1,L:null};
const stLay=(s,base)=>{const key=cw+'|'+ch;
  if(stS.key!==key){stS.key=key;
    const free=cw-VIEW.w*base.sc,wc=clamp(free-28,200,300),col=Math.max(wc,s),hs=ch-s-36,A=fit(col+28,0,cw-col-28,ch);             // a column at the left, above the close-up
    const R0=fit(0,0,cw-wc-28,ch),R1=fit(s+22,0,cw-wc-28-s-22,ch),Ar=R1.sc>=R0.sc*.9?R1:R0;                                         // or a column at the right, the film's full height
    const bw=Math.min(cw-24,520),hb=bw>=360?190:224,W=fit(0,hb+8,cw,ch-hb-8),Wa=fit(s+22,hb+8,cw-s-22,ch-hb-8),B=Wa.sc>=W.sc*.9?Wa:W;  // or a band across the top
    const left=hs>=250||A.sc>Ar.sc*1.02,S=left?A:Ar,side=S.sc>=base.sc*.9||S.sc>=B.sc;
    stS.L=!side?{cam:B,cx:cw/2,cy:(hb+8+ch)/2,box:[12,12,bw,hb-4]}:left?{cam:A,cx:(col+28+cw)/2,cy:ch/2,box:[12,12,wc,Math.max(120,Math.min(hs,280))]}
      :{cam:Ar,cx:(cw-wc-28)/2,cy:ch/2,box:[cw-wc-12,12,wc,Math.max(120,Math.min(ch-24,280))]};
    const e=$('sty'),b=stS.L.box;e.style.left=b[0]+'px';e.style.top=b[1]+'px';e.style.width=b[2]+'px';e.style.height=b[3]+'px';stS.i=-1}
  return stS.L};
function stUpdate(t){const i=sim.capIx(t),C=sim.caps;
  if(i!==stS.i){const jump=stS.i<0||Math.abs(i-stS.i)>2,ol=$('styl');
    for(const j of stS.lit){stRows[j].className='';stRows[j].removeAttribute('aria-current')}stS.lit=[];
    for(let d=-2;d<=2;d++){const r=stRows[i+d];if(r){r.className=d?(d<0?'p':'n')+Math.abs(d):'now';stS.lit.push(i+d)}}
    stRows[i].setAttribute('aria-current','true');stS.i=i;stS.p=-1;
    const li=stRows[i],y=$('sty').clientHeight/2-(li.offsetTop+li.offsetHeight/2);
    if(jump)ol.classList.add('jump');ol.style.transform='translateY('+y.toFixed(1)+'px)';if(jump){void ol.offsetHeight;ol.classList.remove('jump')}}      // a far move lands at once; a step of one or two rolls
  const t0=C[i].t,t1=i+1<C.length?C[i+1].t:sim.T,p=Math.round(clamp((t-t0)/(t1-t0),0,1)*200)/200;      // how far through this line of the story
  if(stS.p!==p){stS.p=p;stRows[i].style.setProperty('--p',p)}}
const stOn=v=>{st.story=v;$('sty').hidden=!v;$('styo').hidden=v;stS.key='';dirty=true};
$('styc').onclick=()=>stOn(false);$('styo').onclick=()=>stOn(true);stOn(innerWidth>=700);
/* lessons: each button opens the film at its moment, with the now box showing */""")
rep("if(typeof d.nowbox==='boolean')nbOn(d.nowbox);", "if(typeof d.nowbox==='boolean')nbOn(d.nowbox);if(typeof d.story==='boolean')stOn(d.story);")
rep("playing:st.playing,nowbox:st.nowbox}))", "playing:st.playing,nowbox:st.nowbox,story:st.story}))")
rep("draw:()=>{dirty=false;draw()},cam:()=>nbCam};", "draw:()=>{dirty=false;draw()},cam:()=>nbCam,voiceMiss:()=>sim.caps.filter(c=>!VOICE.has(c.s)).length};")

# ------------------------------------------------------------------ the search description, last
old_meta = s[s.index('<meta name="claude:search"'):]
old_meta = old_meta[:old_meta.index('>') + 1]
new_meta = ('<meta name="claude:search" content="Webbing a universe is aiming: an animated simulation of a garden spider building an orb web '
            'and then catching prey in it. You can play, pause, scrub, change speed, follow the spider in close-up, and open a storyboard, a set of lessons '
            'and the scientific sources. A scrolling box tells the story in the spider&rsquo;s voice, and a side panel counts every stitch as a now box from 0 to 440, '
            'with prime crossings marked on the web and a readout for any thread you touch. A dark night-garden scene with pale silk threads; also called a spider web '
            'construction animation or orb-weaver explainer.">')
rep(old_meta, new_meta)
content = new_meta.split('content="')[1][:-2]
assert len(content) < 600, len(content)
open(OUT, 'w', encoding='utf-8').write(s)
print('written', len(s.encode()), 'bytes; meta', len(content), 'chars')
