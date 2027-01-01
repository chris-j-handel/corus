#!/usr/bin/env python3
"""v14: Strings seen. A switch, off until asked for, that draws what the ringing setting sounds, with sound or with none:
each radius as bright as the number ringing on it, the other radii dimmer meanwhile; a dot at each ringing number, a larger
ring at the far side with 440 and a smaller one at the far side with 120 (from 1/5 of full strength up, open where that
crossing is not yet laid); with the web at work, the radii of a fly's tremor and of her run. It is the state function the
sound already has, so nothing is added to the numbers. Storyboard faces stay as they were. Built on the v13 page."""
import re, html

SRC = '/home/claude/orbweb_test/index_v13_backup.html'
DST = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- the page's description (kept under 600 characters)
rep('Play, scrub, change pace, follow the spider in close-up,', 'Play, scrub, follow the spider in close-up,')
rep('or each number rings on until its radius is tied again.', 'or each number rings on until its radius is tied again; Strings shows it as light.')
rep('With storyboard, lessons and sources. Also called a spider web construction animation or orb-weaver explainer.',
    'With storyboard, lessons, sources. Also: spider web construction animation, orb-weaver explainer.')

# ---------------------------------------------------------------- the switch: a chip on the film, beside the Sound chip (the footer keeps its size)
rep('#snd[aria-pressed=false]{color:var(--dim);text-decoration:line-through}#snd[hidden]{display:none}',
    '#snd[aria-pressed=false]{color:var(--dim);text-decoration:line-through}#snd[hidden]{display:none}\n'
    '#sgx{position:absolute;right:12px;bottom:64px;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86)}'
    '#sgx[aria-pressed=false]{color:var(--dim);text-decoration:line-through}#sgx[hidden]{display:none}')
rep('  <button id="snd" type="button" aria-pressed="false">Sound</button>',
    '  <button id="snd" type="button" aria-pressed="false">Sound</button>\n'
    '  <button id="sgx" type="button" aria-pressed="false" title="Each radius as bright as its number rings, from the first sticky stitch. A prime dims them all.">Strings</button>')
rep("nowbox:true,touch:null,story:true};", "nowbox:true,touch:null,story:true,strings:false};")
rep("$('lab').onclick=()=>{st.labels=!st.labels;$('lab').setAttribute('aria-pressed',st.labels);dirty=true};",
    "$('lab').onclick=()=>{st.labels=!st.labels;$('lab').setAttribute('aria-pressed',st.labels);dirty=true};\n"
    "const sgOn=v=>{st.strings=!!v;$('sgx').setAttribute('aria-pressed',st.strings);nbL.key='';dirty=true};$('sgx').onclick=()=>sgOn(!st.strings);\n"
    "// the Strings chip keeps by the Sound chip: above it at the bottom right, below it at the top left, and in the side-by-side views at the foot of the web's own pane\n"
    "let sgP='';function sgPlace(tg){const e=$('sgx'),k=TG.rh<124||(tg&&tg.web[3]<120)?'h':tg?'p'+tg.web.join():$('snd').classList.contains('tl')?'t':'b';if(sgP===k)return;sgP=k;\n"
    "  e.hidden=k==='h';e.style.cssText=k[0]==='p'?'right:auto;bottom:auto;left:'+(tg.web[0]+12)+'px;top:'+(tg.web[1]+tg.web[3]-56)+'px':k==='t'?'right:auto;bottom:auto;left:12px;top:64px':''}")
rep("base=whole,SL=st.story&&!tg?stLay(s,base):null;if(SL)whole=SL.cam;",
    "base=whole,SL=st.story&&!tg?stLay(s,base):null;if(SL)whole=SL.cam;sgPlace(tg);")

# ---------------------------------------------------------------- the drawing
rep("function strokeKind(kind,t,sc){const list=sim.byKind[kind];if(!list)return;const s=STY[kind],g=KEPT[kind]?1:ghost(t);",
    "function strokeKind(kind,t,sc,f){const list=sim.byKind[kind];if(!list)return;const s=STY[kind],g=(KEPT[kind]?1:ghost(t))*(f==null?1:f);")
rep("function scene(cam,t,G,rateNow,main){",
    "/* Strings seen: what the ringing setting sounds, drawn as light, with sound or with none. A radius is as bright as the number ringing on it,\n"
    "   and the other radii are drawn dimmer meanwhile. A dot marks each ringing number, a larger ring the far side with 440 and a smaller one the\n"
    "   far side with 120, open where that crossing is not yet laid. Like the rest of the picture it is a function of the film's moment alone. */\n"
    "function sgVeil(t){if(!hldInit())return 0;const g=sim.stages.find(q=>q.id==='sticky');return!g||t<=g.t?0:ease(clamp((t-g.t)/2.5,0,1))}\n"
    "function sgDraw(t,sc){const S=hldState(t);if(!S.size)return;const H=sim.H,rad=new Map(),marks=[];\n"
    "  for(const[k,v]of S){const c=sim.cross[v[0]],g=v[1];if(!c)continue;\n"
    "    if(k==='f'||k==='h'){if(g>=.2)marks.push([c,g,k==='f'?2:1]);continue}\n"
    "    if(g>(rad.get(c.ri)||0))rad.set(c.ri,g);marks.push([c,g,0])}\n"
    "  ctx.lineCap='round';ctx.strokeStyle='#fff';ctx.fillStyle='#fff';ctx.setLineDash([]);\n"
    "  for(const[ri,g]of rad){const R=sim.R[ri],dx=R.tip[0]-H[0],dy=R.tip[1]-H[1],L=Math.hypot(dx,dy)||1,a=.25+.75*g,w=Math.max(Math.min(.9+2.3*g,3.4/sc),1.3/sc);\n"
    "    ctx.beginPath();ctx.moveTo(H[0]+dx/L*13,H[1]+dy/L*13);ctx.lineTo(R.tip[0],R.tip[1]);\n"
    "    ctx.globalAlpha=a*.16;ctx.lineWidth=w*3.2;ctx.stroke();ctx.globalAlpha=a;ctx.lineWidth=w;ctx.stroke()}\n"
    "  for(const[c,g,kind]of marks){const x=c.p[0],y=c.p[1];ctx.globalAlpha=.25+.75*g;\n"
    "    if(!kind){ctx.beginPath();ctx.arc(x,y,Math.max(1.1+1.7*g,1.7/sc),0,TAU);ctx.fill();continue}\n"
    "    ctx.lineWidth=Math.max(1.2,1.6/sc);ctx.beginPath();ctx.arc(x,y,kind===2?Math.max(5.5,8/sc):Math.max(3.6,5/sc),0,TAU);ctx.stroke();\n"
    "    if(c.t<=t){ctx.beginPath();ctx.arc(x,y,Math.max(1.4,2/sc),0,TAU);ctx.fill()}}\n"
    "  ctx.globalAlpha=1}\n"
    "// how many radii ring at full strength: a line for the now box\n"
    "function sgFull(t){if(!st.strings)return'';let n=0,k=0;for(const[key,v]of hldState(t))if(key[0]==='s'){k++;if(v[1]===1)n++}\n"
    "  return k?n+(n===1?' string':' strings')+' at full':''}\n"
    "function scene(cam,t,G,rateNow,main){")
rep("  for(const k of ORDER)strokeKind(k,t,sc);",
    "  const sv=st.strings?sgVeil(t):0;for(const k of ORDER)strokeKind(k,t,sc,k==='radius'?1-.6*sv:1);")
rep("  // lines set trembling by a strike, a struggle or a tug\n",
    "  if(sv)sgDraw(t,sc);\n  // lines set trembling by a strike, a struggle or a tug\n")

# storyboard faces are stills of the film as it is with the switch off
rep("const keep=[ctx,dpr,st.track];ctx=c.getContext('2d');dpr=k;st.track='recent';",
    "const keep=[ctx,dpr,st.track,st.strings];ctx=c.getContext('2d');dpr=k;st.track='recent';st.strings=false;")
rep("ctx=keep[0];dpr=keep[1];st.track=keep[2];", "ctx=keep[0];dpr=keep[1];st.track=keep[2];st.strings=keep[3];")

# ---------------------------------------------------------------- the now box says how many strings are at full
rep("T=nbTouch(t),key=[n,w.turn,S.id,fno,T?T.no:'',NB?1:nbErr?2:0].join('|');",
    "T=nbTouch(t),sg=sgFull(t),key=[n,w.turn,S.id,fno,T?T.no:'',NB?1:nbErr?2:0,sg].join('|');")
rep("$('nbst').textContent=w.turn?'fold-back, no number':S.name;", "$('nbst').textContent=(w.turn?'fold-back, no number':S.name)+(sg?' \\u00b7 '+sg:'');")

# ---------------------------------------------------------------- lesson thirteen, and the lessons' buttons
rep("</p><p><b>On the surface</b> Up to 26 numbers in a row ring together,",
    "</p><p><b>See</b> Press Strings, with sound or with none: each radius is as bright as its number rings. The radii she tied last are the brightest, and with each prime all of them dim at once.</p><p><b>On the surface</b> Up to 26 numbers in a row ring together,")
rep('data-snd="2">Hear the strings from the first stitch</button>', 'data-snd="2" data-sg="1">Hear and see the strings from the first stitch</button>')
rep("b.onclick=()=>{if(b.dataset.snd){", "b.onclick=()=>{if(b.dataset.sg)sgOn(true);if(b.dataset.snd){")

# ---------------------------------------------------------------- sources
rep("The thirteenth is heard with the ringing setting; see Ringing on until tied again.",
    "The thirteenth is heard with the ringing setting and seen with Strings; see Ringing on until tied again.")
rep("<dt>What studies say of waves in a web</dt>",
    "<dt>Strings seen</dt><dd>The Strings switch draws what the ringing setting sounds, with sound or with none. Each radius is as bright as the number ringing on it, with a dot at that number; the other radii are drawn dimmer meanwhile. A larger ring is the far side with 440 and a smaller one the far side with 120, each drawn from 1/5 of full strength up, and open where its crossing is not yet laid. With the web at work the radii of a fly&rsquo;s tremor and of her run light the same way. The now box tells how many strings are at full. These are the numbers of the sound, with nothing added. No study of spiders reports them.</dd>\n"
    "<dt>What studies say of waves in a web</dt>")

# ---------------------------------------------------------------- a reload keeps the switch, and the test hook
rep("nowbox:st.nowbox,story:st.story,pick:TG.pick}))}catch(_){}", "nowbox:st.nowbox,story:st.story,strings:st.strings,pick:TG.pick}))}catch(_){}")
rep("if(typeof d.story==='boolean')stOn(d.story);", "if(typeof d.story==='boolean')stOn(d.story);if(typeof d.strings==='boolean')sgOn(d.strings);")
rep("hld:{S:HLD,init:hldInit,state:hldState,count:hldCount,voice:hldVoice,to:hldTo,end:hldEnd}};",
    "hld:{S:HLD,init:hldInit,state:hldState,count:hldCount,voice:hldVoice,to:hldTo,end:hldEnd},sg:{on:sgOn,veil:sgVeil,full:sgFull}};")

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
dl = len(html.unescape(m.group(1)))
assert dl < 600, dl
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters; description', dl, 'characters')
print(html.unescape(m.group(1)))
