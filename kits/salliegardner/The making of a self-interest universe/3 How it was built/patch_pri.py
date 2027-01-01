#!/usr/bin/env python3
"""The film's 29th version, from its 28th: her next, from here and her two priors.

In the sticky spiral the film's script reads her own ties and nothing kept beside them. On the web, with the now box showing,
three marks follow her (two prior, one prior, here) and one mark lies ahead (a place is, or is not). The now box says her next in words,
a nineteenth lesson opens at her first fold, and Sources say what is given and what is not yet her own priors.

usage: patch_pri.py <28th version> <out> [seconds of the lesson's opening]
"""
import sys, re

src, out = sys.argv[1], sys.argv[2]
lesson_t = sys.argv[3] if len(sys.argv) > 3 else '320'
s = open(src, encoding='utf-8').read()


def once(old, new, what):
    global s
    n = s.count(old)
    assert n == 1, f'{what}: found {n} times'
    s = s.replace(old, new)


# ---------------------------------------------------------------- 1. the script of the sticky spiral, from her own ties
NEXT_FROM = r'''  /* ---- her next tie, from here and how she came here: two prior to one prior to here. No heading is kept and no tally: each is read from her own ties.
     Two is-or-is-nots. One: is here on the radius of her one prior? Then she folded here, and goes other than the way two prior to one prior went; else she goes on the way one prior to here went.
     Two: is a place ahead, on the next radius at her lap: the radius has one there, and her tie before on that radius is further out? Then she ties there; else she folds: this radius, one lap in.
     Given, and not read from her ties: her first way, each radius's places, and the top radius, where a lap comes round one spacing in. ---- */
  const nextFrom=(T,room,first,kk)=>{
    const here=T[T.length-1],one=T[T.length-2],two=T[T.length-3],way=(a,b)=>(((b.i-a.i)%N+N)%N===1?1:-1);
    const folded=!!one&&one.i===here.i;                                              // is or is not, the first
    const d=!one?first:folded?(two?-way(two,one):-first):way(one,here);
    const nx=(here.i+d+N)%N;let Ln=here.L;
    if(d===first&&kk(nx)===0)Ln--;else if(d!==first&&kk(here.i)===0)Ln++;
    if(Ln<0)return null;
    let mine=null;for(let k=T.length-1;k>=0;k--)if(T[k].i===nx){mine=T[k];break}
    const is=mine?Ln<mine.L:Ln<=room[nx];                                            // is or is not, the second
    if(is)return{i:nx,L:Ln,d,folded,is:1,ask:{i:nx,L:Ln}};
    if(here.L<1)return null;
    return{i:here.i,L:here.L-1,d:-d,hp:1,folded,is:0,ask:{i:nx,L:Ln}}};
'''
once("  /* ---- plan the sticky spiral: part-laps where there is room, then lap after lap ---- */",
     NEXT_FROM + "  /* ---- plan the sticky spiral: part-laps where there is room, then lap after lap ---- */", 'plan heading')

a = s.index("    const seq=[{i:cur,L,d,w:L+phi(cur)}];lev[cur]=L-1;\n    for(let g=0;g<6000;g++){")
b = s.index("    return{seq,bad,run,lev0}};", a)
old_loop = s[a:b]
assert 'if(lev[nx]>=Ln)' in old_loop and old_loop.count('\n') == 7, 'plan loop is not as expected'
s = s[:a] + ("    const seq=[{i:cur,L,d,w:L+phi(cur)}];\n"
             "    for(let g=0;g<6000;g++){const e=nextFrom(seq,lev0,dF,kk);if(!e)break;e.w=e.L+phi(e.i);e.ask.w=e.ask.L+phi(e.ask.i);if(e.hp&&e.L<minLev)bad=1;seq.push(e)}\n") + s[b:]

once("  sim.lev0=pl.lev0;const seq=pl.seq,",
     "  sim.lev0=pl.lev0;sim.priRule=T=>nextFrom(T,pl.lev0,dF,i=>(((i*dF)%N)+N)%N);const seq=pl.seq,", 'after plan')

# ---------------------------------------------------------------- 2. each tie's place and moment, as she makes it
once("let prev=seq[0],prevD=spos[0],prevP=pt(R[prev.i],prevD),capHp=0,capCut=0,capIn=0,kHp=1e9;",
     "let prev=seq[0],prevD=spos[0],prevP=pt(R[prev.i],prevD),capHp=0,capCut=0,capIn=0,kHp=1e9;const tieT=[],tieP=[prevP];", 'stage 5 opening')
once("{const P=prevP;attach(P,lean(R[prev.i],prev.d),100,()=>{flash(P,'stk');stitch();live(P,'sticky',.035)})}",
     "{const P=prevP;attach(P,lean(R[prev.i],prev.d),100,()=>{tieT[0]=t;flash(P,'stk');stitch();live(P,'sticky',.035)})}", 'first sticky tie')
once("flash(P,'stk');stitch();uturns.push(t);live(P,'sticky',.035)},.3);",
     "flash(P,'stk');stitch();uturns.push(t);tieT[k]=t;live(P,'sticky',.035)},.3);", 'fold tie')
once("attach(P,lean(r,e.d),vK,()=>{tm=t;thread('sticky',from,P,{ri:[pi,e.i],rd:[pD,d],no:++nCross});",
     "attach(P,lean(r,e.d),vK,()=>{tm=t;tieT[k]=t;thread('sticky',from,P,{ri:[pi,e.i],rd:[pD,d],no:++nCross});", 'across tie')
once("    lastOn[e.i]=P;prev=e;prevD=d;prevP=P}\n  liveEnd();\n  if(sect[iS][0])kill(auxLink,sect[iS][0].th.t1);",
     "    tieP[k]=P;lastOn[e.i]=P;prev=e;prevD=d;prevP=P}\n  liveEnd();\n"
     "  /* her ties of the sticky spiral in order, each with its place and its moment, and with what the script answered there for her next */\n"
     "  sim.pri=seq.map((e,k)=>{const n=seq[k+1],o={k,i:e.i,L:e.L,hp:!!e.hp,p:tieP[k],t:tieT[k]};\n"
     "    if(n)o.next={folded:!!n.folded,is:!!n.is,i:n.ask.i,ask:n.is?tieP[k+1]:pt(R[n.ask.i],rho(R[n.ask.i],n.ask.w))};return o});\n"
     "  sim.priNot=sim.pri.filter(e=>e.next&&!e.next.is);\n"
     "  if(sect[iS][0])kill(auxLink,sect[iS][0].th.t1);", 'end of stage 5')

# ---------------------------------------------------------------- 3. the marks on the web, and the words in the now box
PRI_JS = r'''/* Her next, from her two priors. In the sticky spiral the film's script reads her own ties and nothing kept beside them: here, one prior, two prior, and her tie before on the radius ahead.
   With the now box showing, three marks follow her: two prior and one prior as rings, here as a dot, joined in the order she came. One mark lies ahead of her, on the next radius at her lap:
   a dot in a ring where a place is, a cross where none is, and each cross stays, small, where she asked. The now box has the two is-or-is-nots in words. */
let priSeen=null,priKey=null,priOff=false;      // the marks as last drawn and the words as last written, and a switch to leave the marks out: each for the page's tests
const priNow=t=>{const P=sim.pri;return P&&sim.stageAt(t).id==='sticky'?lowerBound(P,t+1e-9,q=>q.t)-1:-1};      // her tie last made, or -1 before her first
function priDraw(t,cam,only){const P=sim.pri;if(!P||t<P[0].t)return;const k=only?-1:priNow(t);
  const H=sim.H,X=p=>cam.ox+p[0]*cam.sc,Y=p=>cam.oy+p[1]*cam.sc,z=clamp(.6+.5*cam.sc,.85,1.6),DK='rgba(12,20,17,.92)';let nots=0;
  ctx.save();ctx.setTransform(dpr,0,0,dpr,0,0);ctx.lineCap='round';ctx.lineJoin='round';ctx.setLineDash([]);
  // each place that was not, where she asked: a small cross, from then on
  ctx.globalAlpha=.85*ghost(t);ctx.beginPath();for(const q of sim.priNot){if(q.t>t)break;if(q.k===k||only&&q.k===priNow(t))continue;const x=X(q.next.ask),y=Y(q.next.ask),r=3*z;ctx.moveTo(x-r,y-r);ctx.lineTo(x+r,y+r);ctx.moveTo(x+r,y-r);ctx.lineTo(x-r,y+r);nots++}
  if(nots){ctx.lineWidth=1.4*z+1.8;ctx.strokeStyle=DK;ctx.stroke();ctx.lineWidth=1.4*z;ctx.strokeStyle=SILK;ctx.stroke()}ctx.globalAlpha=1;
  if(k<0){ctx.restore();priSeen={k:-1,nots,only:!!only};return}
  const h=P[k],o=P[k-1],w=P[k-2],n=h.next;
  if(o){ctx.beginPath();if(w){ctx.moveTo(X(w.p),Y(w.p));ctx.lineTo(X(o.p),Y(o.p))}else ctx.moveTo(X(o.p),Y(o.p));ctx.lineTo(X(h.p),Y(h.p));
    ctx.lineWidth=2.4*z+2.4;ctx.strokeStyle=DK;ctx.stroke();ctx.lineWidth=2.4*z;ctx.strokeStyle=SILK;ctx.stroke()}
  if(n){ctx.beginPath();ctx.moveTo(X(h.p),Y(h.p));ctx.lineTo(X(n.ask),Y(n.ask));ctx.setLineDash([1.5*z,5*z]);ctx.lineWidth=1.5*z;ctx.strokeStyle=SILK;ctx.stroke();ctx.setLineDash([])}
  const ring=(q,r,lw)=>{ctx.beginPath();ctx.arc(X(q.p),Y(q.p),r,0,TAU);ctx.lineWidth=lw+2;ctx.strokeStyle=DK;ctx.stroke();ctx.lineWidth=lw;ctx.strokeStyle=SILK;ctx.stroke()};
  if(w)ring(w,3.4*z,1.2*z);if(o)ring(o,4.8*z,1.9*z);
  ctx.beginPath();ctx.arc(X(h.p),Y(h.p),3.2*z,0,TAU);ctx.fillStyle=SILK;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle=DK;ctx.stroke();
  if(n){const ax=X(n.ask),ay=Y(n.ask),r=5*z;
    if(n.is){ctx.beginPath();ctx.arc(ax,ay,r,0,TAU);ctx.lineWidth=1.5*z+2;ctx.strokeStyle=DK;ctx.stroke();ctx.lineWidth=1.5*z;ctx.strokeStyle=SILK;ctx.stroke();
      ctx.beginPath();ctx.arc(ax,ay,r*.42,0,TAU);ctx.fillStyle=SILK;ctx.fill()}
    else{ctx.beginPath();ctx.moveTo(ax-r,ay-r);ctx.lineTo(ax+r,ay+r);ctx.moveTo(ax+r,ay-r);ctx.lineTo(ax-r,ay+r);ctx.lineWidth=2.2*z+2.4;ctx.strokeStyle=DK;ctx.stroke();ctx.lineWidth=2.2*z;ctx.strokeStyle=SILK;ctx.stroke()}
    const rx=n.ask[0]-H[0],ry=n.ask[1]-H[1],L=Math.hypot(rx,ry)||1,txt=n.is?'is':'is not';ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';ctx.textAlign='center';
    const tw=ctx.measureText(txt).width,lx=clamp(ax+rx/L*(r+12+tw/2),tw/2+4,cw-tw/2-4),ly=clamp(ay+ry/L*(r+14),10,ch-10);
    ctx.lineWidth=4;ctx.strokeStyle=DK;ctx.strokeText(txt,lx,ly);ctx.fillStyle=SILK;ctx.fillText(txt,lx,ly)}
  ctx.restore();
  priSeen={k,nots,here:[X(h.p),Y(h.p)],one:o?[X(o.p),Y(o.p)]:null,two:w?[X(w.p),Y(w.p)]:null,ask:n?[X(n.ask),Y(n.ask)]:null,is:n?n.is:null,folded:n?n.folded:h.hp}}
function priUpdate(t){const P=sim.pri;if(!P||!$('npri'))return;const id=sim.stageAt(t).id,k=priNow(t),key=id==='sticky'&&k>=0?'s'+k:t<P[0].t?'b':'a';if(key===priKey)return;priKey=key;
  let a='\u2014',b='\u2014',o;
  if(key==='b')o='In the sticky spiral. Before it the script has lists written ahead: the film\u2019s own.';
  else if(key==='a')o='The sticky spiral is laid. Each next of it followed from here and her two priors.';
  else{const h=P[k],n=h.next;
    if(!n){a=h.hp?'is':'is not';b='is not';o='No lap is further in: the sticky spiral ends here.'}
    else{a=k?(n.folded?'is':'is not'):'\u2014';b=n.is?'is':'is not';
      o=(k?'':'Her first tie and first way: given. ')+(n.is?(n.folded?'The other way round: she ties there.':k?'On, the same way: she ties there.':'She ties there.'):'She folds: this radius, one lap in.')}}
  [['npq1',a],['npq2',b],['npo',o]].forEach(([id,v])=>{const e=$(id);if(e.textContent!==v)e.textContent=v})}      // written only where the words change: a now box that is laid out anew with each tie slows each drawing
'''
once("/* By move: her track in the hues of along, across and around.", PRI_JS + "/* By move: her track in the hues of along, across and around.", 'before By move')
once("mvSeen=null;cueSeen=null;cueKey=null;collect(t);", "mvSeen=null;cueSeen=null;cueKey=null;priSeen=null;collect(t);", 'draw opening')
once("ctx.globalAlpha=ghost(t);ctx.fillStyle=PRIME;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke();ctx.globalAlpha=1}\n    // a touch:",
     "ctx.globalAlpha=ghost(t);ctx.fillStyle=PRIME;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke();ctx.globalAlpha=1}\n"
     "    // her next, from her two priors: three marks behind her and one ahead, in the sticky spiral\n"
     "    if(!PLAIN&&!priOff&&st.track!=='off')priDraw(t,main,st.track==='cues');\n    // a touch:", 'now-box overlay')
once("nbUpdate(t,G.P);e8Update(t)}", "nbUpdate(t,G.P);e8Update(t);priUpdate(t)}", 'now-box update')
once("window.__web={e8:E8,", "window.__web={pri:{now:priNow,seen:()=>priSeen,key:()=>priKey,off:v=>{priOff=!!v}},e8:E8,", 'test hook')

# ---------------------------------------------------------------- 4. the now box: her next in words, above the rows; her eight legs below them
m = re.search(r'<div id="e8"><svg id="e8v".*?<p id="e8s"></p></div></div>\n', s, flags=re.S)
assert m, 'the strip of her eight legs'
e8_block = m.group(0)
s = s[:m.start()] + ('<div id="npri"><h3>Her next, from here and her two priors</h3>'
                     '<p class="q"><span>On her one prior&rsquo;s radius</span><b id="npq1">&mdash;</b></p>'
                     '<p class="q"><span>A place ahead, at this lap</span><b id="npq2">&mdash;</b></p>'
                     '<p id="npo" aria-live="off"></p></div>\n') + s[m.end():]
once('<div id="nbw"><h3>How and why it is here and no other place</h3>', e8_block.rstrip('\n') + '\n  <div id="nbw"><h3>How and why it is here and no other place</h3>', 'before How and why')
once("#e8{display:grid;grid-template-columns:96px minmax(0,1fr);gap:10px;align-items:center;border-top:1px solid var(--line);padding-top:6px}",
     "#npri{border-top:1px solid var(--line);padding-top:6px}#npri h3{font:500 13px/1.3 Inter,system-ui,sans-serif;color:var(--dim);margin:0 0 3px}\n"
     "#npri .q{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:0;color:var(--dim)}#npri .q b{font-weight:600;color:var(--ink);white-space:nowrap}#npo{margin:2px 0 0;min-height:1.4em;color:var(--ink)}\n"
     "#e8{display:grid;grid-template-columns:96px minmax(0,1fr);gap:10px;align-items:center;border-top:1px solid var(--line);padding-top:6px}", 'style of the strip')
once("#nbd,#nb .nbk,#nbw,#nbch,#e8{display:none}", "#nbd,#nb .nbk,#nbw,#nbch,#e8,#npri{display:none}", 'narrow window')
once("Her eight legs: Exhibit ONE&rsquo;s resolver, executing here, and how the film takes her legs is under Sources.</p>",
     "Her next: the film&rsquo;s script of the sticky spiral, reading her own ties, and what is given there is under Sources. Her eight legs: Exhibit ONE&rsquo;s resolver, executing here, and how the film takes her legs is under Sources.</p>", 'now-box note')

# ---------------------------------------------------------------- 5. the nineteenth lesson
LESSON = ('<li><h3>Her next, from her two priors</h3>'
          '<p><b>Watch</b> In the sticky spiral three marks follow her: two prior and one prior as rings, here as a dot, joined in the order she came. One mark lies ahead of her, on the next radius at her lap: a dot in a ring where a place is, a cross where none is. At a dot she ties. At a cross she folds: this same radius, one lap in, and then the other way round. Each cross stays, small, where she asked: six by the end. In a wide window the now box has the two answers in words.</p>'
          '<p><b>What executes</b> The film&rsquo;s script of the sticky spiral reads her own ties and nothing kept beside them: here, one prior, two prior, and her tie before on the radius ahead. Two is-or-is-nots. Is here on the radius of her one prior? Then she folded here, and she goes other than the way two prior to one prior went; else she goes on the way she came. Is a place ahead, at her lap? Then she ties there; else she folds. Each next of her 441 nows follows, and each of her six folds.</p>'
          '<p><b>The film&rsquo;s own</b> Her first tie and her first way. Where each radius has its last place. A lap coming one spacing in with each time round. Each is given by the film. Before the sticky spiral the film&rsquo;s script has lists and totals written ahead: the first line, the rim and radii, the first spiral. There her next is not yet from her own priors.</p>'
          '<p><b>With Exhibit ONE</b> Its first function keeps a prior while a parity it receives agrees with it, and inverts the prior when none does. Taking her way round as her one prior, a place ahead that is as her own way shared back to her, and a place that is not as nothing shared, it returns her next way at each arrival: none at all shared while she goes on, and a parity at each fold. The taking is this film&rsquo;s own.</p>'
          f'<button type="button" data-t="{lesson_t}" data-trk="recent">Show the first place that is not</button></li>\n')
once("Front legs are at the top.</figcaption></figure></li>\n</ol>", "Front legs are at the top.</figcaption></figure></li>\n" + LESSON + "</ol>", 'end of the lessons')
once("The eighteenth is the method executing on her eight legs, with what is the film&rsquo;s own said beside it.</p>",
     "The eighteenth is the method executing on her eight legs, with what is the film&rsquo;s own said beside it. The nineteenth is her next from her two priors, executing in the sticky spiral, with what is given by the film said beside it.</p>", 'closing note')
once("Her path is no executing. Each step of it was worked out from observings before the film plays.</p>",
     "Her path is no executing of the resolver. How each next of hers follows from her two priors is the nineteenth lesson.</p>", 'lesson 18, her path')

# ---------------------------------------------------------------- 6. Sources
once("<dt>Which film this is</dt><dd>Aiming a self-interest universe, its 28th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it. This version has the method executing: Exhibit ONE&rsquo;s resolver is written into the page and executes on her eight legs, with a small picture of the eight in the now box and an eighteenth lesson. What the film is and is not stands next below. Her drawn legs are the same, picture for picture.",
     "<dt>Which film this is</dt><dd>Aiming a self-interest universe, its 29th version, of 30 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it. This version shows her next from her two priors: in the sticky spiral the film&rsquo;s script reads her own ties and nothing kept beside them, with three marks behind her and one ahead on the web, the two answers in words in the now box, and a nineteenth lesson. What the film is and is not stands next below. Her ties are the same, tie for tie, and with ?plain in the address her drawn pictures are the same.", 'Which film this is')
once("<dt>What this film is, and is not</dt><dd>Three things are in this film, and each is said for what it is. Her spinning, step by step, is what observers of garden cross spiders report, laid as a field lays an animation: each step was worked out before the film plays, by rules and lengths this film chose. The living file Natural Illustrating, 8.3, has that as a field&rsquo;s animation, exact with its own subject. It is no executing of the method. The rows",
     "<dt>What this film is, and is not</dt><dd>Four things are in this film, and each is said for what it is. In the sticky spiral, her 441 nows, each next of hers follows from here and how she came here, two prior to one prior to here, by two is-or-is-nots: the script reads her own ties and nothing kept beside them, as the nineteenth lesson and the last group here have it. Given there by the film: her first tie and first way, where each radius has its last place, and the spacing of a lap. Before the sticky spiral the script is lists and totals this film wrote ahead, after what observers of garden cross spiders report: the living file Natural Illustrating, 8.3, has that as a field&rsquo;s animation, exact with its own subject. The rows", 'What this film is, opening')
once("The method, executing, is with her eight legs: Exhibit ONE&rsquo;s resolver, 1 to 17, as the eighteenth lesson and the last group here have it. Not claimed: that the method lays her path,",
     "Exhibit ONE&rsquo;s resolver, 1 to 17, executes with her eight legs, as the eighteenth lesson and the group before the last here have it; and its first function has the form of her going on or folding, under a taking that is this film&rsquo;s own. Not claimed: that Exhibit ONE&rsquo;s resolver lays her path,", 'What this film is, the method')

GROUP = ('<h3>Her next, from her two priors</h3>\n<dl>\n'
         '<dt>Two is-or-is-nots</dt><dd>In the sticky spiral the film&rsquo;s script reads her own ties, and nothing kept beside them: here, one prior, two prior, and her tie before on the radius ahead. One: is here on the radius of her one prior? Then she folded here, and she goes other than the way two prior to one prior went. Else she goes on the way one prior to here went. Two: is a place ahead, on the next radius at her lap? A place is where the radius has one at that lap and her tie before on that radius is further out. Then she ties there. Else she folds: this same radius, one lap in.</dd>\n'
         '<dt>Held against the film&rsquo;s own ties</dt><dd>Executed again from her ties alone, with no heading kept and no tally: 447 ties and 446 nexts, each next the same as in the 28th version, tie for tie. A place ahead is at 440 arrivals and is not at 6, and those 6 are her folds: at each, the next radius has no place at that lap. She folds at no two arrivals in a row, and two priors are enough at each.</dd>\n'
         '<dt>Given, and not from her priors</dt><dd>Her first tie, and her first way: the other way round from the first spiral. Where each radius has its last place: from its length as the film drew it, with the last place of one radius left off, and with that her first lap opens on six radii. The spacing of a lap, and a lap coming one spacing in with each time round. A small chance in where each tie is drawn. Each is this film&rsquo;s own.</dd>\n'
         '<dt>Her walk from tie to tie</dt><dd>Where a stretch of the first spiral still lies in the gap to the next radius, she walks in along her radius to it, across it, and out along the next radius. Where none does, she goes straight across. The stretch is her own earlier thread. The lengths it is held against are this film&rsquo;s numbers.</dd>\n'
         '<dt>Before the sticky spiral</dt><dd>There the script is not yet her own priors. The rim threads and the radii come from two lists of directions written before she moves, left and right in turn. Her laps at the hub stop at a number written ahead. Each stitch of the first spiral has its place from how far along the whole spiral it is, and the whole is set ahead; her way round there is the same going on. The two flies touch where this film put them.</dd>\n'
         '<dt>With Exhibit ONE&rsquo;s first function</dt><dd>1-now-existing, as written, keeps a prior while a parity it receives agrees with it, and inverts the prior and shares it when none does. Taking her way round as her one prior, a place ahead that is as her own way shared back to her, and a place that is not as nothing shared, it returns her next way at each of the 446 arrivals: none at all shared while she goes on, and a parity shared at each of her six folds. Her first way, received with an empty prior, is her prior from then on. With is as + and is not as &minus;, whatever her way: 33 of 446. The taking is this film&rsquo;s own, and no living file has it. Which radius is next, and her lap, are the script&rsquo;s and not that function&rsquo;s.</dd>\n'
         '</dl>\n')
once("In this film one leg is given one parity and no strength: a parity has no size.</dd>\n</dl>\n<p><b>Coverage:</b>",
     "In this film one leg is given one parity and no strength: a parity has no size.</dd>\n</dl>\n" + GROUP + "<p><b>Coverage:</b>", 'end of Sources')

open(out, 'w', encoding='utf-8').write(s)
print('written', out, len(s), 'chars')
