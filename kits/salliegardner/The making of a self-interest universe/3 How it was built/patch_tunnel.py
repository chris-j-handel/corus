# The same web as a tunnel. A tenth lesson reads the flat web as the view straight down a tube of one width, with a side view drawn
# from the film's own threads, and Sources says what is computed, what follows and what does not. Applied on top of the live v7 page.
# Additive: the film, its timeline, the now box and the story are untouched.
SRC = '/home/claude/orbweb_test/index_v7_backup.html'
OUT = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, ('count', c, a[:120])
    s = s.replace(a, b)


# ------------------------------------------------------------------ style of the side view in lesson ten
rep("#less>div>p:last-child{margin-top:18px;padding-top:12px;border-top:1px solid var(--line);color:var(--dim)}",
    """#less>div>p:last-child{margin-top:18px;padding-top:12px;border-top:1px solid var(--line);color:var(--dim)}
#tun{margin:6px 0 4px;max-width:640px;display:grid;gap:2px}
#tunv{display:block;width:100%;height:auto}
#tunv path,#tunv ellipse,#tunv circle,#tunv line{fill:none;vector-effect:non-scaling-stroke}
#tunv .ra{stroke:var(--ink);stroke-width:.8;opacity:.24}#tunv .rb{stroke:var(--ink);stroke-width:.8;opacity:.1}
#tunv .sn{stroke:var(--stk);stroke-width:1.2;opacity:.95}#tunv .sf{stroke:var(--stk);stroke-width:.9;opacity:.3}
#tunv .an{stroke:var(--aux);stroke-width:1.6;opacity:.95}#tunv .af{stroke:var(--aux);stroke-width:1;opacity:.34}
#tunv .w{stroke:var(--dim);stroke-width:1.1;opacity:.8}#tunv .ax{stroke:var(--dim);stroke-width:1;stroke-dasharray:2 5;opacity:.75}
#tunv .eye{stroke:var(--ink);stroke-width:1.8}
#tunv .cr{stroke:var(--stk);stroke-width:5.5;stroke-linecap:round}#tunv .cf{stroke:var(--acc);stroke-width:8;stroke-linecap:round}
.tunl{position:relative;height:20px;font-size:13px;line-height:20px;color:var(--dim)}
.tunl span{position:absolute;top:0;white-space:nowrap}
#tune,#tunr{transform:translateX(-50%)}#tunf{right:0}
#tun figcaption{font-size:14px;line-height:1.45;color:var(--dim)}
#tun figcaption i{display:inline-block;width:16px;height:3px;border-radius:2px;vertical-align:middle;margin:0 5px 0 2px}
#tun figcaption i.s{background:var(--stk)}#tun figcaption i.a{background:var(--aux)}#tun figcaption i.f{width:8px;height:8px;border-radius:50%;background:var(--acc)}""")

# ------------------------------------------------------------------ lessons: a tenth
rep("<h2>Nine things to watch</h2>", "<h2>Ten things to watch</h2>")
rep("ls?'Nine things to watch, in order. Each one opens the film at that moment.'", "ls?'Ten things to watch, in order. Each one opens the film at that moment.'")
rep('''<button type="button" data-t="701.5" data-play="1">Show what goes and what stays</button></li>
</ol>''', '''<button type="button" data-t="701.5" data-play="1">Show what goes and what stays</button></li>
<li><h3>The same web as a tunnel</h3><p><b>Read</b> The flat web can be read a second way: as a look straight down a tube of one width. What lies further from the hub is then nearer the eye, and the open middle, where she waits, is the far end of the tube.</p>
<figure id="tun"><svg id="tunv" viewBox="0 0 640 166" role="img" aria-label="Side view of a tube. The eye is a ring at the left. The first spiral and the sticky spiral of this film&rsquo;s web wind round the tube, their laps closing up toward the eye, and the crossings of one radius stand in a straight line along the wall."></svg>
<div class="tunl" aria-hidden="true"><span id="tune">eye</span><span id="tunr">rim</span><span id="tunf">open middle, the hub far beyond</span></div>
<figcaption>This film&rsquo;s web as that tube, seen from the side. <i class="s"></i>sticky spiral, <i class="a"></i>first spiral as it was laid; heavy on the near side, light on the far side. The dots are the crossings on the radius of her run to the first fly, one behind another, and <i class="f"></i>is where the fly hung.</figcaption></figure>
<p><b>On the surface</b> Each radius becomes a straight line along the wall, so the crossings on it stand one behind another, 26 apart in the count for lap after lap. The first spiral runs up the tube toward the eye; at the rim she turns, and the sticky spiral runs back down, coiling the same way. Laps evenly spaced on the web close up toward the eye. Both readings fit the same drawing.</p><button type="button" data-t="312.6" data-play="1">Show the turn at the rim</button></li>
</ol>''')
rep("<p>What spiders are reported to do is under Sources. The count is this film&rsquo;s own, and the rows beside it are the sheet&rsquo;s.</p>",
    "<p>What spiders are reported to do is under Sources. The count is this film&rsquo;s own, and the rows beside it are the sheet&rsquo;s. The tenth is a reading of the drawing, not a report.</p>")

# ------------------------------------------------------------------ sources: whose reading, what is computed, what follows, what does not
rep("Its lines on what she does repeat the captions, which rest on the papers above.</dd>",
    "Its lines on what she does repeat the captions, which rest on the papers above. The tenth is a reading of the drawing; see The web read as a tunnel, below.</dd>")
rep('''</dl>
<p><b>Coverage:</b>''', '''</dl>
<h3>The web read as a tunnel</h3>
<dl>
<dt>Whose reading this is</dt><dd>Lesson ten follows a reading offered for this film: a flat spiral drawing taken as the view straight down a tube of constant width. It was made first of the square-root spiral named after Theodorus, where the seventeenth point stops 8.85&deg; short of standing in front of the first, and is laid here on the film&rsquo;s web. No study of spiders reports the web as a tube.</dd>
<dt>What is computed</dt><dd>A point at distance r from the hub is given the depth, in inverse proportion to r, at which a tube of one radius looks r wide to an eye on its axis. Nothing else is assumed, and nothing in the film is changed. The side view in lesson ten is drawn from the film&rsquo;s own threads.</dd>
<dt>What follows</dt><dd>The radii become straight lines along the wall. On a radius, neighbouring crossings stand in line; 363 of the 415 neighbouring pairs are exactly 26 apart in the count, and the rest lie among the part-laps. The two spirals become one coil laid out and back, which agrees with the report that the sticky spiral keeps the coiling of the first (<a href="https://conservation.unibas.ch/team/zschokke/pdf/zschokke1993bas.pdf">Zschokke 1993</a>).</dd>
<dt>What does not follow</dt><dd>The coil is not evenly wound: laps evenly spaced on the web close up toward the eye. In this film it is left-handed, by the way the film happened to be drawn, and 30 of the 440 sticky pieces, the part-laps, run the other way. A flat drawing cannot tell a flat web from a tube, so nothing here shows that a web is one.</dd>
</dl>
<p><b>Coverage:</b>''')

# ------------------------------------------------------------------ the side view, drawn once from the film's own threads
rep("""for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{nbOn(true);setView('web');seek(+b.dataset.t);st.playing=!!b.dataset.play;dirty=true};""",
    """for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{nbOn(true);setView('web');seek(+b.dataset.t);st.playing=!!b.dataset.play;dirty=true};
/* lesson ten: this film's own web lifted onto a tube of one radius and seen from the side. A point at distance r from the hub gets the
   depth rim/r, the depth at which a tube of one radius looks r wide to an eye on its axis; nothing else is assumed. The eye is at the
   left, and the half of the tube that faces the reader is the right-hand half of the web as the film shows it. */
{const H=sim.H,xe=30,xf=612,yc=83,Rp=62,K=13,stk=sim.byKind.sticky||[],aux=sim.byKind.aux||[];
 const pol=p=>{const dx=p[0]-H[0],dy=p[1]-H[1];return[Math.hypot(dx,dy),Math.atan2(-dy,dx)]};      // distance from the hub, and the angle as seen on the film
 let rim=0,inn=1e9;for(const th of stk)for(const p of[th.a,th.b]){const r=pol(p)[0];rim=Math.max(rim,r);inn=Math.min(inn,r)}
 const kd=(xf-xe)/(rim/inn*1.04),X=(r,a)=>xe+kd*rim/r-K*Math.cos(a),Y=a=>yc-Rp*Math.sin(a),f=v=>v.toFixed(1),d={sn:'',sf:'',an:'',af:'',ra:'',rb:''};
 const seg=(th,n,fr)=>{const[r0,a0]=pol(th.a),[r1,a1]=pol(th.b);if(r0<40||r1<40)return;
   let am=(a0+a1)/2;if(Math.abs(a0-a1)>Math.PI)am+=Math.PI;
   d[Math.cos(am)>0?n:fr]+='M'+f(X(r0,a0))+' '+f(Y(a0))+'L'+f(X(r1,a1))+' '+f(Y(a1))};
 for(const th of stk)seg(th,'sn','sf');for(const th of aux)seg(th,'an','af');
 for(const r of sim.R){const[len,a]=pol(r.tip);d[Math.cos(a)>0?'ra':'rb']+='M'+f(X(len,a))+' '+f(Y(a))+'H'+f(xf-K*Math.cos(a))}
 const P0=sim.prey[0],ri=P0?P0.ri:0,ar=pol(sim.R[ri].tip)[1];let cr='',cf='';
 for(const c of sim.crossBy[ri]){const m='M'+f(X(c.d,ar))+' '+f(Y(ar))+'h.01';if(P0&&c.no===P0.no)cf+=m;else cr+=m}
 $('tunv').innerHTML='<path class="rb" d="'+d.rb+'"/><path class="af" d="'+d.af+'"/><path class="sf" d="'+d.sf+'"/>'
   +'<line class="ax" x1="'+(xe+9)+'" y1="'+yc+'" x2="640" y2="'+yc+'"/><path class="ra" d="'+d.ra+'"/><path class="an" d="'+d.an+'"/><path class="sn" d="'+d.sn+'"/>'
   +'<ellipse class="w" cx="'+xf+'" cy="'+yc+'" rx="'+K+'" ry="'+Rp+'"/><path class="cr" d="'+cr+'"/><path class="cf" d="'+cf+'"/><circle class="eye" cx="'+xe+'" cy="'+yc+'" r="6.5"/>';
 $('tune').style.left=f(xe/6.4)+'%';$('tunr').style.left=f((xe+kd)/6.4)+'%'}""")

open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s.encode('utf-8')), 'bytes')
