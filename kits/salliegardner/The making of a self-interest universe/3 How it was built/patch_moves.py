#!/usr/bin/env python3
"""v16: her track by move. A fourth choice under Track, By move, draws her recent path in three hues: along (within 45 degrees of
the hub's direction), between (from one support to the next, out on the web) and around (her circling inside the hub). In the two
spirals the lap of line being laid is drawn in the hue of around, and by her the three words stand as the key, the present one
bright. Each named move of the film belongs to one family, by where most of its length points. Lesson fifteen and a Sources entry
say what is drawn and what was measured. Built on the v15 page: with the other three choices under Track every picture is as before."""
import re, html, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/orbweb_test/index_v15_backup.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- the families, built with the pose table
rep("sim.track=(t0,t1,step,fn)=>{const i0=Math.max(0,Math.floor(t0/DT)),i1=Math.min(n-1,Math.floor(t1/DT));for(let i=i0;i<=i1;i+=step)fn(PX[i],PY[i],i*DT)};",
    "sim.track=(t0,t1,step,fn)=>{const i0=Math.max(0,Math.floor(t0/DT)),i1=Math.min(n-1,Math.floor(t1/DT));for(let i=i0;i<=i1;i+=step)fn(PX[i],PY[i],i*DT,FAM[i])};\n"
    "  /* her moves in three families. A piece of her path is along where it points within 45 degrees of the hub's direction; otherwise it is around inside one and a half\n"
    "     times the hub's own spiral, and between out on the web. A named move has the family of most of its length, and FAM has the family of each sample of her path:\n"
    "     1 along, 2 between, 3 around; a pause keeps the family of the move before it. */\n"
    "  const famOf=new Map(),famLen=new Map(),FAM=new Uint8Array(n);\n"
    "  {const RHO=hub.r*1.5;\n"
    "   for(const s of segs){const dx=s.b[0]-s.a[0],dy=s.b[1]-s.a[1],L=Math.hypot(dx,dy);if(L<1e-6)continue;\n"
    "     const mx=(s.a[0]+s.b[0])/2-H[0],my=(s.a[1]+s.b[1])/2-H[1],D=Math.hypot(mx,my),c=D>1e-6?Math.abs(dx*mx+dy*my)/(L*D):0;\n"
    "     let e=famLen.get(s.m);if(!e)famLen.set(s.m,e=[0,0,0,0]);e[c>=Math.SQRT1_2?1:D<=RHO?3:2]+=L}\n"
    "   for(const[m,e]of famLen)famOf.set(m,e[1]>=e[2]&&e[1]>=e[3]?1:e[2]>=e[3]?2:3);\n"
    "   let si=0,last=0;for(let i=0;i<n;i++){const x=i*DT;while(si<segs.length-1&&segs[si].t1<=x)si++;const s=segs[si];if(s.a[0]!==s.b[0]||s.a[1]!==s.b[1])last=famOf.get(s.m)||0;FAM[i]=last}}\n"
    "  sim.famOf=famOf;sim.famLen=famLen;sim.hubR=hub.r;\n"
    "  sim.famAt=x=>{const k=lowerBound(segs,x+1e-9,q=>q.t0)-1;if(k<0)return 0;const s=segs[k];return s.a[0]!==s.b[0]||s.a[1]!==s.b[1]?famOf.get(s.m)||0:0};      // 0 in a pause")

# ---------------------------------------------------------------- the hues, and the lap of line being laid
rep("/* Strings seen: what the ringing setting sounds, drawn as light,",
    "/* By move: her track in the hues of its three moves. The lap of line being laid, in either spiral, is drawn in the hue of around: a lap opens anew with a fold-back,\n"
    "   a change of way, or a whole turn about the hub. The hues were chosen to stay apart, from each other and from each thread colour, for usual and colour-blind sight. */\n"
    "const MVC=[ACC,ACC,'#b07afe','#d8838c'],MVW=['along','between','around'],LAPS={};let mvKey=null,mvSeen=null;      // the key and the track as last drawn, for the page's tests\n"
    "function lapsOf(list){const H=sim.H,s0=new Int32Array(list.length);let start=0,acc=0,dir=0;\n"
    "  for(let i=0;i<list.length;i++){const th=list[i];let d=Math.atan2(th.b[1]-H[1],th.b[0]-H[0])-Math.atan2(th.a[1]-H[1],th.a[0]-H[0]);d-=TAU*Math.round(d/TAU);const sg=Math.abs(d)<1e-3?0:Math.sign(d);\n"
    "    if(!sg){start=i;acc=0;dir=0}else{if((dir&&sg!==dir)||Math.abs(acc)>=TAU-1e-6){start=i;acc=0}dir=sg;acc+=d}s0[i]=start}\n"
    "  return s0}\n"
    "function lapNow(t){const id=sim.stageAt(t).id,kind=id==='aux'?'aux':id==='sticky'?'sticky':null,list=kind&&sim.byKind[kind];if(!list||!list.length)return null;\n"
    "  const L=LAPS[kind]||(LAPS[kind]=lapsOf(list)),k=lowerBound(list,t+1e-9,q=>q.t0)-1;return k<0?null:{list,i0:L[k],i1:k}}\n"
    "/* Strings seen: what the ringing setting sounds, drawn as light,")
rep("    else{const span=Math.max(7,7*Math.pow(rateNow,.7)),t0=Math.max(0,t-span),CH=10;ctx.lineWidth=Math.max(1.2,1.5/sc);",
    "    else if(st.track==='move'){const span=Math.max(7,7*Math.pow(rateNow,.7)),t0=Math.max(0,t-span),CH=10;\n"
    "      const lp=lapNow(t),runs=[0,0,0,0];if(lp){ctx.beginPath();for(let i=lp.i0;i<=lp.i1;i++){const th=lp.list[i];if(t>=th.t1)continue;ctx.moveTo(th.a[0],th.a[1]);ctx.lineTo(th.b[0],th.b[1])}\n"
    "        ctx.strokeStyle=MVC[3];ctx.globalAlpha=.9;ctx.lineWidth=Math.max(1.5,1.9/sc);ctx.stroke()}\n"
    "      ctx.lineWidth=Math.max(1.4,1.7/sc);      // each tenth of the window is one stroke for each family, the newest at full strength\n"
    "      for(let c=0;c<CH;c++){const a=t0+(t-t0)*c/CH,b=t0+(t-t0)*(c+1)/CH+.04,P=[null,new Path2D,new Path2D,new Path2D],has=[0,0,0,0];let f=-1;\n"
    "        sim.track(a,b,2,(x,y,_,k)=>{if(k!==f){if(f>0)P[f].lineTo(x,y);if(k>0){P[k].moveTo(x,y);has[k]=1;runs[k]++}f=k}else if(k>0)P[k].lineTo(x,y)});\n"
    "        ctx.globalAlpha=.18+.82*Math.pow((c+1)/CH,1.6);for(let k=1;k<4;k++)if(has[k]){ctx.strokeStyle=MVC[k];ctx.stroke(P[k])}}\n"
    "      mvSeen={runs,lap:lp?[lp.i0,lp.i1]:null}}\n"
    "    else{const span=Math.max(7,7*Math.pow(rateNow,.7)),t0=Math.max(0,t-span),CH=10;ctx.lineWidth=Math.max(1.2,1.5/sc);")

# ---------------------------------------------------------------- by her: the three words as the key, the present one bright
rep("    if(lab){ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';\n",
    "    if(lab&&st.track==='move'){const f=lab==='around'?3:sim.famAt(t),ws=MVW.map(q=>0);ctx.setTransform(dpr,0,0,dpr,0,0);ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';ctx.lineJoin='round';\n"
    "      let w=14;MVW.forEach((q,i)=>{ws[i]=ctx.measureText(q).width;w+=ws[i]});let x=clamp(main.ox+G.P.x*main.sc+16,6,Math.max(6,(SL&&SL.box[0]>cw*.4?Math.min(mr,SL.box[0]):mr)-w-6));const y=clamp(main.oy+G.P.y*main.sc-20,12,mb-12);mvKey={f,x,y,w};\n"
    "      MVW.forEach((q,i)=>{ctx.globalAlpha=f===i+1?1:.5;ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';if(ph!==2)ctx.strokeText(q,x,y);ctx.fillStyle=MVC[i+1];if(ph!==1)ctx.fillText(q,x,y);x+=ws[i]+7});ctx.globalAlpha=1}\n"
    "    else if(lab){ctx.setTransform(dpr,0,0,dpr,0,0);ctx.globalAlpha=1;ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';\n")

rep('#srcs .nr{color:var(--dim);white-space:nowrap}', '#srcs .nr{color:var(--dim);white-space:nowrap}\n.m1,.m2,.m3{font-weight:600}.m1{color:#ff6f4f}.m2{color:#b07afe}.m3{color:#d8838c}')

# ---------------------------------------------------------------- the choice under Track
rep('<option value="off">Hidden</option></select>', '<option value="off">Hidden</option><option value="move">By move</option></select>')
rep("  const S6=st.nowbox&&st.six?sixAt(t):null;", "  mvKey=null;const S6=st.nowbox&&st.six?sixAt(t):null;")
rep("  collect(t);const G=spiderGeom(t);", "  mvSeen=null;collect(t);const G=spiderGeom(t);")
rep("b.onclick=()=>{if(b.dataset.sg)sgOn(true);", "b.onclick=()=>{if(b.dataset.trk){st.track=b.dataset.trk;$('trk').value=st.track}if(b.dataset.sg)sgOn(true);")
rep("six:{on:sixOn,at:sixAt,seen:()=>sixSeen}};", "six:{on:sixOn,at:sixAt,seen:()=>sixSeen},mv:{hues:MVC,words:MVW,key:()=>mvKey,seen:()=>mvSeen,lap:lapNow,laps:k=>LAPS[k]||(LAPS[k]=lapsOf(sim.byKind[k]))}};")

# ---------------------------------------------------------------- lesson fifteen
rep('data-six="1">Show the six by the waist</button></li>\n</ol>',
    'data-six="1">Show the six by the waist</button></li>\n'
    '<li><h3>Along, between, around</h3><p><b>See</b> Under Track, choose By move. Her recent path takes three hues. <span class="m1">Along</span> is each step on a line toward the hub or away from it, a radius above all. <span class="m2">Between</span> is each step from one support to the next: stem to stem on the first line, radius to radius on the rim and in the two spirals. <span class="m3">Around</span> is her circling of the hub, laying its own spiral. In the two spirals the lap of line being laid is drawn in the hue of around, opening anew with each fold-back and each whole turn. By her the three words stand as the key, the present one bright. At Auto pace the single steps blur and around is the bright one; at 1&times; the bright word goes along, between, along with each stitch.</p>'
    '<p><b>On the surface</b> A stitch of either spiral has one step between, and 26 stitches go once around. Out on the web no single step is around: there around is what along and between add up to, lap after lap. Of her path in the sticky spiral 44 parts in 100 are along and 56 between. Laying the rim and radii it is 82 along, 15 between and 3 around. With the web at work each step is along: a dash out on one radius and home on it.</p>'
    '<button type="button" data-t="374.7" data-play="1" data-trk="move">Watch the first whole lap by move</button></li>\n</ol>')
rep('The last five are observings, of the drawing, of the rows, of the nows, of the strings and of the six, and no reports.',
    'The last six are observings, of the drawing, of the rows, of the nows, of the strings, of the six and of her three moves, and no reports.')

# ---------------------------------------------------------------- sources
rep("the papers&rsquo; frame (<a href=\"https://conservation.unibas.ch/team/zschokke/pdf/zschokke1996rsz.pdf\">Zschokke 1996</a>).</dd>\n</dl>",
    "the papers&rsquo; frame (<a href=\"https://conservation.unibas.ch/team/zschokke/pdf/zschokke1996rsz.pdf\">Zschokke 1996</a>).</dd>\n"
    "<dt>Her track by move</dt><dd>Under Track, By move draws her recent path in three hues, with the three words by her as their key, the present one bright. Each piece of her path is sorted by direction and place: within 45&deg; of the hub&rsquo;s direction it is <span class=\"m1\">along</span>; otherwise it is <span class=\"m3\">around</span> inside one and a half times the hub&rsquo;s own spiral, and <span class=\"m2\">between</span> out on the web. Each named move has the family of most of its length: 19 are along, among them out and in along the radius; 8 are between, among them across the gap, along the rim and across the first spiral; one is around, around the hub. By length, 97 parts in 100 of her path point the way of their move&rsquo;s family. In the two spirals the lap of line being laid is drawn in the hue of around, and a lap opens anew with a fold-back or with a whole turn about the hub, 26 stitches in this web. Measured on the film&rsquo;s own path, in parts in 100 of each stage: First line, all between; Hub, 63.5 along and 36.5 between; Rim and radii, 81.6 along, 15.3 between and 3.1 around; First spiral, 46.5, 51.7 and 1.8; Sticky spiral, 44.1 along and 55.9 between; Completing the hub and The web at work, all along; the whole film, 57.7, 41.1 and 1.2. The three hues stay apart from each other and from each thread colour: by usual sight and by protan, deutan and tritan sight as simulated (<a href=\"https://doi.org/10.1109/TVCG.2009.113\">Machado, Oliveira &amp; Fernandes 2009</a> <span class=\"nr\">(not read in full)</span>) the least difference, at full strength, is 27.5 CIELAB units among the three, and 28.1 from between or around to a thread colour. Her path fades with age, and its newest tenth and the lap are at or near full strength. The sorting, the laps&rsquo; openings and the hues are this film&rsquo;s own. No study of spiders reports them.</dd>\n"
    "</dl>")
rep("The fourteenth marks a now&rsquo;s six on the web; see The six on the web.",
    "The fourteenth marks a now&rsquo;s six on the web; see The six on the web. The fifteenth sorts her moves in three hues; see Her track by move.")

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters')
