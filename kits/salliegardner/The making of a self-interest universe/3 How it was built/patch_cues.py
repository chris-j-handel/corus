#!/usr/bin/env python3
"""v17: two cues at each tie. A fifth choice under Track, Two cues, keeps her recent path as it is and, in the sticky spiral, draws
stronger the two lines she ties between: the innermost sticky line all around (the papers' inner loop), in the sticky line's own yellow,
and the outermost lap of the first spiral still on the web (the papers' temporary spiral), in its blue. At her last tie a stub runs out
to the sticky lap before and a stub runs in to the first spiral, and by her the two are named with the inward length set against the
outward one. Lesson sixteen and a Sources entry say what is drawn, what the papers report of these cues, what was measured on the film's
own web, and where the film does not do what the papers report. Built on the v16 page: with the other four choices under Track every
picture is as before."""
import re, html, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/orbweb_test/index_v16_backup.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- the two cues of each tie, and their drawing
rep("/* By move: her track in the hues of its three moves.",
    "/* Two cues: for each sticky tie, the last sticky lap outward on its radius (the crossing tied there before) and the first spiral inward (its nearest point toward\n"
    "   the hub that still has a piece on the web as she ties), with the two distances along the radius. The papers' inner loop and temporary spiral. */\n"
    "let CUES=null,cueSeen=null,cueKey=null;\n"
    "function cuesInit(){if(CUES)return CUES;const H=sim.H,R=sim.R,X=sim.cross,rho=p=>Math.hypot(p[0]-H[0],p[1]-H[1]),pts=R.map(()=>[]),seen=new Map(),ends=new Map(),last=new Map(),C=[],nx=new Int32Array(X.length).fill(-1);\n"
    "  const rad=p=>{const a=Math.atan2(p[0]-H[0],-(p[1]-H[1]));let k=0,b=9;R.forEach((r,i)=>{let d=Math.abs(r.ang-a)%TAU;if(d>Math.PI)d=TAU-d;if(d<b){b=d;k=i}});return k};\n"
    "  for(const th of sim.byKind.aux||[])ends.set(th,[th.a,th.b].map(p=>{const r=rho(p);if(r<1.5*sim.hubR)return null;const k=rad(p),key=k+'|'+r.toFixed(1);let e=seen.get(key);\n"
    "    if(!e){e={p,r,k,t0:th.t0,t1:th.t1};seen.set(key,e);pts[k].push(e)}else{e.t0=Math.min(e.t0,th.t0);e.t1=Math.max(e.t1,th.t1)}return e}));\n"
    "  for(const c of X){const r=rho(c.p),o=last.get(c.ri)||null;let i=null;for(const e of pts[c.ri])if(e.r<r-.5&&e.t0<=c.t&&c.t<e.t1&&(!i||e.r>i.r))i=e;\n"
    "    C[c.no]={o:o?o.p:null,i:i?i.p:null,dout:o?o.r-r:null,din:i?r-i.r:null};if(o)nx[o.no]=c.no;last.set(c.ri,{p:c.p,r,no:c.no})}\n"
    "  C.nx=nx;C.pts=pts;C.ends=ends;return CUES=C}\n"
    "const cueNow=t=>sim.stageAt(t).id==='sticky'?lowerBound(sim.cross,t+1e-9,q=>q.t)-1:-1;      // the tie last made, or -1 before the first\n"
    "/* the two lines she ties between, drawn stronger: the innermost sticky line all around, and the outermost lap of the first spiral still on the web */\n"
    "function cuesRings(t,sc){const k=cueNow(t);if(k<1)return;const C=cuesInit(),X=sim.cross,sk=sim.byKind.sticky,isLast=n=>X[n].t<=t&&(C.nx[n]<0||X[C.nx[n]].t>t);let n1=0,n2=0;\n"
    "  ctx.lineCap='round';ctx.setLineDash([]);ctx.beginPath();\n"
    "  for(let i=lowerBound(sk,t+1e-9,q=>q.t0)-1,g=0;i>=0&&g<70;i--,g++){const th=sk[i];if(th.no==null||th.no<1||t>=th.t1)continue;if(isLast(th.no)&&isLast(th.no-1)){ctx.moveTo(th.a[0],th.a[1]);ctx.lineTo(th.b[0],th.b[1]);n1++}}\n"
    "  if(n1){ctx.strokeStyle=STK;ctx.globalAlpha=.95;ctx.lineWidth=Math.max(1.5,1.9/sc);ctx.stroke()}\n"
    "  const out=C.pts.map(L=>{let b=null;for(const e of L)if(e.t0<=t&&t<e.t1&&(!b||e.r>b.r))b=e;return b});ctx.beginPath();\n"
    "  for(const th of sim.byKind.aux||[]){if(th.t0>t)break;if(t>=th.t1)continue;const E=C.ends.get(th);if(E&&E[0]&&E[1]&&out[E[0].k]===E[0]&&out[E[1].k]===E[1]){ctx.moveTo(th.a[0],th.a[1]);ctx.lineTo(th.b[0],th.b[1]);n2++}}\n"
    "  if(n2){ctx.strokeStyle=AUX;ctx.globalAlpha=1;ctx.lineWidth=Math.max(1.6,2/sc);ctx.stroke()}\n"
    "  ctx.globalAlpha=1;cueSeen={no:k,inner:n1,outer:n2,o:false,i:false}}\n"
    "/* her last tie: a stub out to the sticky lap before on its radius and a stub in to the first spiral, with a dot at each, over her */\n"
    "function cuesTie(t,sc){const k=cueNow(t);if(k<1)return;const q=cuesInit()[k],p=sim.cross[k].p;ctx.lineCap='round';ctx.setLineDash([]);ctx.globalAlpha=1;\n"
    "  [q.o,q.i].forEach((e,j)=>{if(!e)return;ctx.beginPath();ctx.moveTo(p[0],p[1]);ctx.lineTo(e[0],e[1]);ctx.strokeStyle='rgba(12,20,17,.85)';ctx.lineWidth=Math.max(2.8,5.2/sc);ctx.stroke();ctx.strokeStyle=j?AUX:STK;ctx.lineWidth=Math.max(1.6,3/sc);ctx.stroke()});\n"
    "  [q.o,q.i].forEach((e,j)=>{if(!e)return;ctx.beginPath();ctx.arc(e[0],e[1],Math.max(2.2,3.4/sc),0,TAU);ctx.fillStyle=j?AUX:STK;ctx.fill();ctx.lineWidth=Math.max(.6,.9/sc);ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke()});\n"
    "  ctx.beginPath();ctx.arc(p[0],p[1],Math.max(1.5,2.3/sc),0,TAU);ctx.fillStyle=SILK;ctx.fill();ctx.lineWidth=Math.max(.6,.9/sc);ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke();\n"
    "  if(cueSeen){cueSeen.o=!!q.o;cueSeen.i=!!q.i}}\n"
    "/* By move: her track in the hues of its three moves.")
rep("  if(sv)sgDraw(t,sc);", "  if(main&&st.track==='cues')cuesRings(t,sc);\n  if(sv)sgDraw(t,sc);")
rep("  drawSpider(G,sc);\n", "  drawSpider(G,sc);\n  if(main&&st.track==='cues')cuesTie(t,sc);\n")
rep("  mvSeen=null;collect(t);const G=spiderGeom(t);", "  mvSeen=null;cueSeen=null;cueKey=null;collect(t);const G=spiderGeom(t);")

# ---------------------------------------------------------------- by her: the two cues named, the inward length set against the outward one
rep("    if(lab&&st.track==='move'){",
    "    const ck=lab&&st.track==='cues'?cueNow(t):-1,cq=ck>=1?cuesInit()[ck]:null;\n"
    "    if(cq&&(cq.o||cq.i)){const parts=[];if(cq.o)parts.push(['last lap',STK]);if(cq.o&&cq.i)parts.push(['1 : '+(cq.din/cq.dout).toFixed(1),SILK]);if(cq.i)parts.push(['first spiral',AUX]);\n"
    "      ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';ctx.lineJoin='round';\n"
    "      let w=7*(parts.length-1);for(const q of parts)w+=(q[2]=ctx.measureText(q[0]).width);\n"
    "      let x=clamp(main.ox+G.P.x*main.sc+16,6,Math.max(6,(SL&&SL.box[0]>cw*.4?Math.min(mr,SL.box[0]):mr)-w-6));const y=clamp(main.oy+G.P.y*main.sc-20,12,mb-12);cueKey={no:ck,txt:parts.map(q=>q[0]).join(' | '),x,y,w};\n"
    "      for(const q of parts){ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';if(ph!==2)ctx.strokeText(q[0],x,y);ctx.fillStyle=q[1];if(ph!==1)ctx.fillText(q[0],x,y);x+=q[2]+7}}\n"
    "    else if(lab&&st.track==='move'){")

# with Two cues the label is drawn after the now box's marks on the web, so that no prime mark lies over the key's figures
rep("  if(!S6)moveLab(0);sixSeen=null;", "  const CK=st.track==='cues'&&st.nowbox&&!S6;if(!S6&&!CK)moveLab(0);sixSeen=null;")
rep("if(S6)moveLab(2);nbUpdate(t,G.P)}", "if(S6)moveLab(2);else if(CK)moveLab(0);nbUpdate(t,G.P)}")

# ---------------------------------------------------------------- the choice under Track, and the test hook
rep('<option value="move">By move</option></select>', '<option value="move">By move</option><option value="cues">Two cues</option></select>')
rep("mv:{hues:MVC,words:MVW,", "cue:{all:cuesInit,now:cueNow,seen:()=>cueSeen,key:()=>cueKey},mv:{hues:MVC,words:MVW,")

# ---------------------------------------------------------------- lesson sixteen
rep('data-trk="move">Watch the first whole lap by move</button></li>\n</ol>',
    'data-trk="move">Watch the first whole lap by move</button></li>\n'
    '<li><h3>Two cues of a tie</h3><p><b>See</b> Under Track, choose Two cues. In the sticky spiral two lines are drawn stronger: the innermost sticky line all around, in its yellow, and the outermost lap of the first spiral still on the web, in its blue. She ties in the gap between them. At her last tie a stub runs out along the radius to the sticky lap before, and a stub runs in to the first spiral. By her the two are named, with the inward length set against the outward one as 1.</p>'
    '<p><b>On the surface</b> The outward stub is the steady one: on the film&rsquo;s web half of the ties have it between 14.7 and 16.7, and its median is 15.6. The inward one runs from 2 to 79, with a median of 25.8: on any one radius it is shorter by her step with each lap, for three laps or so, and long again with that lap of the first spiral bitten away. The yellow line stays on the web and the blue one goes. In the papers these are two of at least seven cues for where a tie goes, and her step is wider where the first spiral is farther. In the film her step does not answer to the first spiral; see Sources.</p>'
    '<button type="button" data-t="__LAPT__" data-play="1" data-trk="cues">Watch the two cues through one lap</button></li>\n</ol>')
rep('The last six are observings, of the drawing, of the rows, of the nows, of the strings, of the six and of her three moves, and no reports.',
    'The last seven are observings, of the drawing, of the rows, of the nows, of the strings, of the six, of her three moves and of the two cues. Six are no reports; the sixteenth sets the film beside the reports.')

# ---------------------------------------------------------------- sources
rep("<dt>A leg&rsquo;s reach</dt>",
    "<dt>Two cues at each tie</dt><dd>Under Track, Two cues draws stronger the two lines she ties between in the sticky spiral: the innermost sticky line all around, and the outermost lap of the first spiral still on the web. At her last tie a stub runs out to the sticky lap before on its radius and a stub runs in to the first spiral, as the two stood with that tie. "
    "The papers call them the inner loop and the temporary spiral. In two other orb weavers a leg taps along the radius until it touches the inner loop, a hind leg in one species and a front leg in the other, "
    "and the spacing goes with the distance from the temporary spiral to the inner loop: wider where that distance is larger, and wider where pieces of the temporary spiral had been taken out. "
    "That paper names at least seven cues for the spacing, among them leg length, the silk left in the glands, gravity and the distance from the hub (<a href=\"https://doi.org/10.1111/j.1439-0310.2012.02048.x\">Eberhard &amp; Hesselberg 2012</a>); "
    "a later chapter says at least ten (<a href=\"https://doi.org/10.1016/bs.asb.2024.02.001\">Eberhard 2024</a> <span class=\"nr\">(not read in full)</span>). "
    "In one of those species the sticky line is tied between the grips of two legs on the radius, and where the hind leg grips goes with the spacing, in part (<a href=\"https://doi.org/10.13156/ARAC.2012.15.7.235\">Eberhard 2012</a>). "
    "In the garden cross spider the first legs have a measuring function (<a href=\"https://doi.org/10.1163/156853965X00129\">Reed, Witt &amp; Jones 1965</a> <span class=\"nr\">(not read in full)</span>), "
    "and the first spiral is a guide for the sticky spiral (<a href=\"https://doi.org/10.1636/CB10-61.1\">Zschokke 2011</a>). "
    "Measured on the film&rsquo;s own web, in its own units: outward, median 15.6, with half of the ties between 14.7 and 16.7; inward, median 25.8, from 2.1 to 78.9. Of the 440 ties, 25 are the first on their radius and 47 have no first spiral left inward. "
    "Where the film does not do what is reported: its step does not answer to the first spiral. With the distance from the hub taken out of both, the outward step and the inward distance do not go together (rank correlation &minus;0.01). "
    "And the film&rsquo;s step is 9 parts in 100 wider below the hub&rsquo;s level than above it, a setting of the film&rsquo;s own: in this species the spacing below did not differ significantly from that above (<a href=\"https://doi.org/10.1636/CB10-61.1\">Zschokke 2011</a>). "
    "The film has 14 to 21 sticky crossings on a radius where webs of this species had 26 to 32 (see The sticky spiral, 0 to 440), so its step is wide against her drawn body, 0.69 of her length at the median, and these lengths are not set against her legs.</dd>\n"
    "<dt>A leg&rsquo;s reach</dt>")
rep("The fifteenth sorts her moves in three hues; see Her track by move.",
    "The fifteenth sorts her moves in three hues; see Her track by move. The sixteenth draws two cues of each tie; see Two cues at each tie.")

# the lesson's button opens just before the tie that opens a whole lap (set from the page's own times by the caller: argv[3])
LAPT = sys.argv[3] if len(sys.argv) > 3 else '571.5'
rep('data-t="__LAPT__"', 'data-t="%s"' % LAPT)

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters')
