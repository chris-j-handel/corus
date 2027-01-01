# What goes and what stays. The film's last seconds fade the threads that are eaten and leave the frame, and a ninth lesson
# says what is reused and what is spun afresh. Applied on top of the live v6 page. Additive: the film's moves are untouched.
SRC = '/home/claude/orbweb_test/index_v6_backup.html'
OUT = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, ('count', c, a[:120])
    s = s.replace(a, b)


# ------------------------------------------------------------------ the timeline: a few seconds more under the last caption, for the fade
rep("""  cap('Tomorrow she will likely take the web down, eat the silk, and build again, often keeping the old frame.');
  wait(6,DOWN);
  const T=t;""", """  cap('Tomorrow she will likely take the web down, eat the silk, and build again, often keeping the old frame.');
  wait(3.5,DOWN);const tGhost=t;wait(7,DOWN);      // the last seconds fade what is eaten and leave the frame
  const T=t;""")
rep("faces,prey,pulses,twangs,notes,uturns,cross,crossBy});", "faces,prey,pulses,twangs,notes,uturns,cross,crossBy,tGhost});")

# ------------------------------------------------------------------ drawing: after tGhost everything but the frame fades
rep("function strokeKind(kind,t,sc){const list=sim.byKind[kind];if(!list)return;const s=STY[kind];let n=0;ctx.beginPath();",
    """// tomorrow: the threads that are eaten fade, and the frame, which is usually kept, stays
const KEPT={anchor:1,frame:1,bridge:1},ghost=t=>t>sim.tGhost?1-.84*ease(clamp((t-sim.tGhost)/3.5,0,1)):1;
function strokeKind(kind,t,sc){const list=sim.byKind[kind];if(!list)return;const s=STY[kind],g=KEPT[kind]?1:ghost(t);let n=0;ctx.beginPath();""")
rep("  ctx.globalAlpha=s[2]*.1;ctx.lineWidth=Math.max(s[1]*3.4,2.4/sc);ctx.stroke();\n  ctx.globalAlpha=s[2];ctx.lineWidth=Math.max(s[1],.8/sc);ctx.stroke()}",
    "  ctx.globalAlpha=s[2]*.1*g;ctx.lineWidth=Math.max(s[1]*3.4,2.4/sc);ctx.stroke();\n  ctx.globalAlpha=s[2]*g;ctx.lineWidth=Math.max(s[1],.8/sc);ctx.stroke()}")
rep("ctx.moveTo(th.a[0],th.a[1]);ctx.lineTo(th.b[0],th.b[1])}if(n)beads(sc,1)}", "ctx.moveTo(th.a[0],th.a[1]);ctx.lineTo(th.b[0],th.b[1])}if(n)beads(sc,ghost(t))}")
rep("    if(n){ctx.globalAlpha=.95;ctx.fillStyle=col;ctx.fill()}}", "    if(n){ctx.globalAlpha=.95*ghost(t);ctx.fillStyle=col;ctx.fill()}}")
rep("if(n){ctx.globalAlpha=.5;ctx.fillStyle=SILK;ctx.fill()}}", "if(n){ctx.globalAlpha=.5*ghost(t);ctx.fillStyle=SILK;ctx.fill()}}")
rep("      ctx.fillStyle=PRIME;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke()}",
    "      ctx.globalAlpha=ghost(t);ctx.fillStyle=PRIME;ctx.fill();ctx.lineWidth=1;ctx.strokeStyle='rgba(12,20,17,.9)';ctx.stroke();ctx.globalAlpha=1}")

# ------------------------------------------------------------------ lessons: a ninth, and the eighth opens before the fade
rep("<h2>Eight things to watch</h2>", "<h2>Nine things to watch</h2>")
rep("ls?'Eight things to watch, in order. Each one opens the film at that moment.'", "ls?'Nine things to watch, in order. Each one opens the film at that moment.'")
rep('<button type="button" data-t="704">Show the finished web</button></li>',
    '''<button type="button" data-t="698.5">Show the finished web</button></li>
<li><h3>Taken down, built again</h3><p><b>Watch</b> Tomorrow she will likely take the web down, eat the silk and build again, often on the old frame. The film&rsquo;s last seconds fade what is eaten and leave the frame.</p><p><b>On the surface</b> The spiral and its count last a day. The frame is used again, and some of the silk comes back as silk. Each new web is spun afresh, so its crossings, and the primes among them, fall where that web&rsquo;s own radii and spacing put them.</p><button type="button" data-t="701.5" data-play="1">Show what goes and what stays</button></li>''')

# ------------------------------------------------------------------ sources
rep("That count follows from the spacing the film uses on its 26 radii, not from a spider.",
    "That count follows from the spacing the film uses on its 26 radii, not from a spider. Run again with other chance values, the film&rsquo;s rules give 440 or 442 pieces on the same 26 radii.")
rep("The frame is usually kept (<a href=\"https://conservation.unibas.ch/team/zschokke/pdf/zschokke1996rsz.pdf\">Zschokke 1996</a>).</dd>\n</dl>",
    "The frame is usually kept (<a href=\"https://conservation.unibas.ch/team/zschokke/pdf/zschokke1996rsz.pdf\">Zschokke 1996</a>). The film&rsquo;s last seconds fade the threads that are eaten and leave the frame; which threads stay is simplified to the frame alone.</dd>\n</dl>")

# ------------------------------------------------------------------ a viewer who asked for less motion starts on the finished web, before the fade
rep("else if(matchMedia('(prefers-reduced-motion:reduce)').matches){st.t=sim.T;st.playing=false}",
    "else if(matchMedia('(prefers-reduced-motion:reduce)').matches){st.t=sim.tGhost;st.playing=false}")

open(OUT, 'w', encoding='utf-8').write(s)
print('written', len(s.encode()), 'bytes')
