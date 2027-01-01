#!/usr/bin/env python3
"""v15: a now's six, on the web. A switch in the now box, off until asked for, marks where the six numbers of the box's diamond lie on
the web: the numbers are the sheet's rows and the places the film's crossings, for the now of the sticky spiral or for a thread that is
touched. A mark is hollow until its crossing is laid; a line goes to each far side, heavier where the far side is on the now's own radius.
Lesson fourteen and a Sources entry say what is drawn and what was counted. Built on the v14 page: with the switch off every picture is
as before, and the now box, the film area and the footer keep their size (the switch sits beside the box's heading, taking no room of its
own; on a narrow screen it is a third button by the arrows)."""
import re, html

SRC = '/home/claude/orbweb_test/index_v14_backup.html'
DST = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


TITLE = 'The six numbers of the diamond, marked where they lie on the web. A mark is hollow until its crossing is laid.'
# ---------------------------------------------------------------- the switch, in the now box
rep('#nbst{min-height:2.7em;color:var(--dim)}',
    '#nbst{min-height:2.7em;color:var(--dim)}\n'
    '/* Six on the web: beside the heading, out of the flow, so no row of the box moves; its touch area reaches 44px */\n'
    '#nb{position:relative}#nbsx{position:absolute;top:9px;left:10px;right:10px;display:flex;justify-content:flex-end;pointer-events:none}\n'
    '#sxx{position:relative;pointer-events:auto;height:20px;padding:0 7px;border-radius:7px;font:500 13px/18px Inter,system-ui,sans-serif;white-space:nowrap}\n'
    '#sxx::after{content:"";position:absolute;left:-6px;right:-6px;top:-10px;bottom:-16px}\n'
    '#sxx[aria-pressed=false],#sxy[aria-pressed=false]{color:var(--dim);text-decoration:line-through}#sxy{display:none}')
rep('  #nb>*{grid-column:1}#nbr{grid-column:2;grid-row:1/span 6;align-self:start}}',
    '  #nb>*{grid-column:1}#nbr{grid-column:2;grid-row:1/span 6;align-self:start}#nbsx{grid-column:auto;right:auto;width:300px}}')
rep('  #nbst{min-height:0}\n',
    '  #nbst{min-height:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#nbnow{min-width:0}\n'
    '  #nbsx{display:none}.nbs{flex:none}.nbs #sxy{display:block;font-size:14px}\n')
rep('<h2 id="nbh2">The now box of 0</h2>\n',
    '<h2 id="nbh2">The now box of 0</h2>\n'
    '  <div id="nbsx"><button id="sxx" type="button" aria-pressed="false" title="' + TITLE + '">Six on the web</button></div>\n')
rep('<div class="nbs"><button id="nbb"',
    '<div class="nbs"><button id="sxy" type="button" aria-pressed="false" aria-label="Six on the web" title="' + TITLE + '">Six</button><button id="nbb"')
rep("story:true,strings:false};", "story:true,strings:false,six:false};")
rep("$('nbb').onclick=()=>{nbStep(-1);sndNow()};$('nbf').onclick=()=>{nbStep(1);sndNow()};",
    "$('nbb').onclick=()=>{nbStep(-1);sndNow()};$('nbf').onclick=()=>{nbStep(1);sndNow()};\n"
    "const sixOn=v=>{st.six=!!v;for(const id of['sxx','sxy'])$(id).setAttribute('aria-pressed',st.six);dirty=true};$('sxx').onclick=$('sxy').onclick=()=>sixOn(!st.six);")

# on a phone the strings' line of the now box shares its row with three buttons: there it says '14 at full'
rep("(sg?' \\u00b7 '+sg:'')", "(sg?' \\u00b7 '+(innerWidth<400?sg.replace(/ strings?/,''):sg):'')")

# ---------------------------------------------------------------- where the six lie
rep("const nbTouch=t=>{const T=st.touch;return T&&T.th.t0<=t&&t<T.th.t1?T:null};",
    "const nbTouch=t=>{const T=st.touch;return T&&T.th.t0<=t&&t<T.th.t1?T:null};\n"
    "/* the six numbers of the diamond, where they lie on the web: the numbers are the sheet's rows and the places the film's crossings, for the now of the sticky\n"
    "   spiral or for a thread that is touched. Each: its crossing, which of the six it is (0 two before, 1 one before, 2 one after, 3 two after, 4 far side\n"
    "   with 440, 5 far side with 120), whether that crossing is laid yet, and whether it is on the now's own radius. */\n"
    "function sixAt(t){if(!NB)return null;const T=nbTouch(t),no=T?T.no:sim.stageAt(t).id==='sticky'?sim.nowAt(t).n:null,d=no==null?null:NB[no],C=no==null?null:sim.cross[no];if(!d||!C)return null;\n"
    "  const six=[];[4,5,6,7,8,10].forEach((col,k)=>{const v=d[col];if(v===''||v==null)return;const c=sim.cross[+v];if(c)six.push({c,k,laid:c.t<=t,same:c.ri===C.ri&&c!==C})});\n"
    "  return{no,C,six}}\n"
    "let sixSeen=null;      // what the last drawing marked, for the page's tests")
# With Six off the order of drawing is as it was. With Six on, the name of her move and the now's number keep their dark edge under the marks and their letters over them.
rep("  if(st.labels){const id=sim.stageAt(t).id;let lab=sim.moveAt(t);\n",
    "  const S6=st.nowbox&&st.six?sixAt(t):null;      // the now's six, asked for with Six on the web: drawn further down, over the diamond by her\n"
    "  const moveLab=ph=>{if(st.labels){const id=sim.stageAt(t).id;let lab=sim.moveAt(t);\n")
rep("ctx.strokeText(lab,x,y);ctx.fillStyle=SILK;ctx.fillText(lab,x,y)}}\n  nbCam=main;",
    "if(ph!==2)ctx.strokeText(lab,x,y);ctx.fillStyle=SILK;if(ph!==1)ctx.fillText(lab,x,y)}}};\n  if(!S6)moveLab(0);sixSeen=null;\n  nbCam=main;")
rep("ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';ctx.strokeText(lab,x,sy);ctx.fillStyle=SILK;ctx.fillText(lab,x,sy);nbUpdate(t,G.P)}",
    "ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';ctx.strokeText(lab,x,sy);\n"
    "    // the now's six on the web: a mark is hollow until its crossing is laid, and a line goes to each far side, heavier where the two are on one radius\n"
    "    if(S6){moveLab(1);const X=q=>main.ox+q[0]*main.sc,Y=q=>main.oy+q[1]*main.sc,H=sim.H,x0=X(S6.C.p),y0=Y(S6.C.p),DK='rgba(12,20,17,.9)',z=st.view==='follow'?1.6:1,zz=z>1?1.3:1,\n"
    "        L0=(tg?tg.web[0]:0)+14,T0=tg?tg.web[1]+10:50,R0=mr-14,B0=mb-10,seen=[],OB=[];ctx.setTransform(dpr,0,0,dpr,0,0);ctx.lineCap='round';ctx.setLineDash([]);\n"
    "      if(st.view==='follow'){OB.push([6,ch-s-18,s+12,s+12]);if(SL)OB.push([SL.box[0]-6,SL.box[1]-6,SL.box[2]+12,SL.box[3]+12]);OB.push($('snd').classList.contains('tl')?[0,0,150,116]:[cw-150,ch-116,150,116])}      // in the close-up: the small whole web, her story and the chips lie over the picture\n"
    "      const hid=(px,py)=>OB.some(o=>px>o[0]-14&&px<o[0]+o[2]+14&&py>o[1]-9&&py<o[1]+o[3]+9);\n"
    "      for(const q of S6.six)if(q.k>3&&q.c!==S6.C){ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(X(q.c.p),Y(q.c.p));ctx.strokeStyle=SILK;ctx.globalAlpha=q.same?.95:.5;ctx.lineWidth=(q.same?2.2:1)*zz;ctx.stroke()}\n"
    "      ctx.globalAlpha=1;ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';ctx.textAlign='center';\n"
    "      for(const q of S6.six){const mx=X(q.c.p),my=Y(q.c.p),far=q.k>3,r=(q.k===4?7.5:q.k===5?5:3.2)*z,wl=(far?1.8:1.5)*zz,m={no:q.c.no,k:q.k,x:mx,y:my,r,laid:q.laid};seen.push(m);ctx.beginPath();ctx.arc(mx,my,r,0,TAU);\n"
    "        if(far||!q.laid){ctx.lineWidth=wl+2.2;ctx.strokeStyle=DK;ctx.stroke();ctx.lineWidth=wl;ctx.strokeStyle=SILK;ctx.stroke()}\n"
    "        if(q.laid){if(far){ctx.beginPath();ctx.arc(mx,my,2.4*z,0,TAU)}ctx.fillStyle=SILK;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle=DK;ctx.stroke()}\n"
    "        if(far&&q.c!==S6.C){const txt=String(q.c.no);let lx,ly;\n"
    "          if(mx>=L0&&mx<=R0&&my>=T0&&my<=B0&&!hid(mx,my)){const rx=q.c.p[0]-H[0],ry=q.c.p[1]-H[1],L=Math.hypot(rx,ry)||1;lx=clamp(mx+rx/L*(r+11),L0,R0);ly=clamp(my+ry/L*(r+11),T0,B0);if(hid(lx,ly)){lx=clamp(mx-rx/L*(r+11),L0,R0);ly=clamp(my-ry/L*(r+11),T0,B0)}}\n"
    "          else{let u=1;const ex=mx-x0,ey=my-y0;if(ex>0)u=Math.min(u,(R0-6-x0)/ex);if(ex<0)u=Math.min(u,(L0+6-x0)/ex);if(ey>0)u=Math.min(u,(B0-4-y0)/ey);if(ey<0)u=Math.min(u,(T0+4-y0)/ey);\n"
    "            u=Math.max(u,0);while(u>.12&&hid(x0+ex*u,y0+ey*u))u-=.02;lx=x0+ex*u;ly=y0+ey*u;m.out=1}      // off the picture, or under a box that lies over it: its number goes where its line leaves\n"
    "          m.lx=lx;m.ly=ly;ctx.lineWidth=4;ctx.strokeStyle='rgba(12,20,17,.92)';ctx.strokeText(txt,lx,ly);ctx.fillStyle=nbPrime(q.c.no)?PRIME:SILK;ctx.fillText(txt,lx,ly)}}\n"
    "      sixSeen={no:S6.no,x0,y0,marks:seen};ctx.font='600 13px Inter,system-ui,sans-serif';ctx.textBaseline='middle';ctx.textAlign='start'}\n"
    "    ctx.fillStyle=SILK;ctx.fillText(lab,x,sy);if(S6)moveLab(2);nbUpdate(t,G.P)}")

# ---------------------------------------------------------------- lesson fourteen
rep('data-snd="2" data-sg="1">Hear and see the strings from the first stitch</button></li>\n</ol>',
    'data-snd="2" data-sg="1">Hear and see the strings from the first stitch</button></li>\n'
    '<li><h3>A now&rsquo;s six, on the web</h3><p><b>See</b> In the now box, press Six on the web, by its heading (on a narrow screen: Six, by the arrows). The six numbers round the diamond are marked where they lie on the web. The two before are filled dots just behind her on the thread she is laying, and the two after are small rings on the next two radii, yet to come. A larger ring is her far side with 440 and a smaller one her far side with 120, each with its number and a line from her. A mark is hollow until its crossing is laid.</p>'
    '<p><b>On the surface</b> From now 2 to 60 two of the six are laid, the two before. At 60 her far side with 120 is the now itself; from 61 it is laid, a third. At the waist, 220, her far side with 440 is the now itself; from 221 it is laid, a fourth. Four of the six are on radii of her own kind, odd or even, and the two next to her are on the other kind. At 28 nows, among them each 13th from 64 to 376 but the waist, she and her far side with 440 are on one radius, in one line with the hub, and the line is drawn heavier. Step with the arrows of the now box, or touch a thread of the whole web: its six show the same way.</p>'
    '<button type="button" data-t="509.8" data-six="1">Show the six by the waist</button></li>\n</ol>')
rep('The last four are observings, of the drawing, of the rows, of the nows and of the strings, and no reports.',
    'The last five are observings, of the drawing, of the rows, of the nows, of the strings and of the six, and no reports.')
rep("b.onclick=()=>{if(b.dataset.sg)sgOn(true);", "b.onclick=()=>{if(b.dataset.sg)sgOn(true);if(b.dataset.six)sixOn(true);")

# ---------------------------------------------------------------- sources
rep("and seen with Strings; see Ringing on until tied again.",
    "and seen with Strings; see Ringing on until tied again. The fourteenth marks a now&rsquo;s six on the web; see The six on the web.")
rep("a touch of yours shows there as a ring.</dd>\n</dl>",
    "a touch of yours shows there as a ring.</dd>\n"
    "<dt>The six on the web</dt><dd>With Six on the web pressed in the now box, the film marks where the six numbers of the diamond lie. The numbers are the sheet&rsquo;s rows and the places are the film&rsquo;s crossings: for the now of the sticky spiral, or for a thread that is touched. A filled mark is a crossing already laid and a hollow one a crossing to come. The larger ring is the far side with 440 and the smaller the far side with 120, each with its number and a line from the now, drawn heavier where the two are on one radius. In the close-up a far side can lie off the picture, or under her story: its number then stands where its line leaves. The radius from the waist, the seventh row of the now box, is not among the diamond&rsquo;s six and is not marked. On the film&rsquo;s web two of the six are laid from now 2 to 60, three from 61 to 220, and four from 221; four of the six are on radii of the now&rsquo;s own kind, odd or even; and the far side with 440 shares the now&rsquo;s radius at 28 nows, each 13th from 64 to 376 but 220, with 13, 35, 405 and 427. At 220 the far side with 440 is the now itself, as the far side with 120 is at 60. This is arithmetic on the film&rsquo;s own web. No study of spiders reports it.</dd>\n"
    "</dl>")

# ---------------------------------------------------------------- a reload keeps the switch, and the test hook
rep("strings:st.strings,pick:TG.pick}))}catch(_){}", "strings:st.strings,six:st.six,pick:TG.pick}))}catch(_){}")
rep("if(typeof d.strings==='boolean')sgOn(d.strings);", "if(typeof d.strings==='boolean')sgOn(d.strings);if(typeof d.six==='boolean')sixOn(d.six);")
rep("sg:{on:sgOn,veil:sgVeil,full:sgFull}};", "sg:{on:sgOn,veil:sgVeil,full:sgFull},six:{on:sixOn,at:sixAt,seen:()=>sixSeen}};")

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters')
