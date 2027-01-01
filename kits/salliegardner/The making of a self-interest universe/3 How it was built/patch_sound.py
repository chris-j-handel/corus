# The rows as chords: a first draft of sound, off until asked for. Each stitch sounds its row of the now box, a number at that many
# cycles a second. An eleventh lesson says what is heard, and Sources says the rule, what follows from it and what is the film's choice.
# Applied on top of the live v8 page. Additive: with Sound off nothing in the film changes and no audio is set up.
SRC = '/home/claude/orbweb_test/index_v8_backup.html'
OUT = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, ('count', c, a[:120])
    s = s.replace(a, b)


# ------------------------------------------------------------------ the switch: a chip in a corner of the film, so the film keeps its size.
# It sits bottom right; when her story takes the right-hand column it moves to the top left, which is free then.
rep('''  <button id="styo" type="button" hidden>Story</button></div>''',
    '''  <button id="styo" type="button" hidden>Story</button>
  <button id="snd" type="button" aria-pressed="false">Sound</button></div>''')
rep("#styo{position:absolute;left:12px;top:12px;height:36px;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86);color:var(--dim)}",
    "#styo{position:absolute;left:12px;top:12px;height:36px;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86);color:var(--dim)}\n#snd{position:absolute;right:12px;bottom:12px;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86)}#snd.tl{right:auto;bottom:auto;left:12px;top:12px}\n#snd[aria-pressed=false]{color:var(--dim);text-decoration:line-through}#snd[hidden]{display:none}")
rep("const e=$('sty'),b=stS.L.box;e.style.left=b[0]+'px';", "const e=$('sty'),b=stS.L.box;$('snd').classList.toggle('tl',side&&!left);e.style.left=b[0]+'px';")
rep("const stOn=v=>{st.story=v;$('sty').hidden=!v;$('styo').hidden=v;stS.key='';dirty=true};", "const stOn=v=>{st.story=v;$('sty').hidden=!v;$('styo').hidden=v;if(!v)$('snd').classList.remove('tl');stS.key='';dirty=true};")
# ------------------------------------------------------------------ lessons: an eleventh
rep("<h2>Ten things to watch</h2>", "<h2>Eleven things to watch</h2>")
rep("ls?'Ten things to watch, in order. Each one opens the film at that moment.'", "ls?'Eleven things to watch, in order. Each one opens the film at that moment.'")
rep('''<button type="button" data-t="312.6" data-play="1">Show the turn at the rim</button></li>
</ol>''', '''<button type="button" data-t="312.6" data-play="1">Show the turn at the rim</button></li>
<li><h3>The rows as chords</h3><p><b>Hear</b> With Sound on, each stitch sounds its row of the now box. A number sounds at that many cycles a second, raised by octaves until it can be heard, so the count ends on 440, the standard A that orchestras tune by. Nought is silent.</p><p><b>On the surface</b> In the low rows the five neighbours are a chord: 4, 5, 6 and 7 are the tones of the natural seventh. As the count climbs they close up, and from 110 on they are one note beating once a second. Now and its far side with 440 move against each other and meet at 220, the waist. Even numbers sound round, odd ones hollow, and a prime rings. Step one now at a time, or touch a thread, and its row is held.</p><button type="button" data-t="319.2" data-play="1" data-snd="1">Hear the count begin</button></li>
</ol>''')
rep("The tenth is a reading of the drawing, not a report.</p>", "The tenth and the eleventh are readings, of the drawing and of the rows, not reports.</p>")

# ------------------------------------------------------------------ sources
rep("The tenth is a reading of the drawing; see The web read as a tunnel, below.</dd>",
    "The tenth is a reading of the drawing; see The web read as a tunnel, below. The eleventh is heard; see The rows as chords.</dd>")
rep('''</dl>
<p><b>Coverage:</b>''', '''</dl>
<h3>The rows as chords</h3>
<dl>
<dt>Whose reading this is</dt><dd>That the rows are chords, and the pacing of nows a composing, is a reading offered for this film. The sound is a first draft of it and stays off until Sound is turned on. No study of spiders reports it, and nothing the spider does here depends on it.</dd>
<dt>The rule</dt><dd>Each number in a row sounds at that many cycles a second, as the living files take 440 for a pitch. A number below 110 is doubled, an octave at a time, until it reaches 110, and nought is silent. The standard tuning pitch is the A at 440 cycles a second (<a href="https://www.iso.org/standard/3601.html">ISO 16:1975</a>).</dd>
<dt>What follows from the rule</dt><dd>Two tones beat as many times a second as their frequencies differ, and past roughly twenty or thirty a second they are no longer heard as beats (<a href="https://www.animations.physics.unsw.edu.au/jw/beats.htm">Physclips, University of New South Wales</a>). So from 110 up a now beats once a second against its neighbour one apart, while in the low rows the same five neighbours are a chord: 4, 5, 6 and 7 are the tones of the natural seventh chord, 4:5:6:7. In every row but nought, now and its far side with 440 differ by twice the radius from the waist. In lowest terms the two are a simple ratio only where the now shares factors with 440, such as 1:1 at 220, 2:3 at 176 and 1:3 at 110; at 82 of the 85 primes the pair does not reduce at all. This is arithmetic on the sheet&rsquo;s rows.</dd>
<dt>What is this film&rsquo;s choice</dt><dd>The floor of 110; how loud each column is; the far side with 440 on the left and the far side with 120 on the right, as in the diamond; even overtones for even numbers, odd overtones for odd numbers and a short ring for a prime, after a note on music in the living files; and how much of a row sounds at speed: the whole row when stitches are half a second apart or more, now and its far side alone in a fast run. Faster than about eleven stitches a second, some pass unsounded. A row that is stepped to or touched is held for seven seconds. On her run to a fly, each crossing she passes sounds with its far side.</dd>
</dl>
<p><b>Coverage:</b>''')

# ------------------------------------------------------------------ the sound itself
rep("""const seek=t=>{st.t=clamp(t,0,sim.T);dirty=true};""", """const seek=t=>{st.t=clamp(t,0,sim.T);dirty=true;sndHush()};""")
rep("""$('play').onclick=()=>{if(over())setView('web');if(!st.playing&&st.t>=sim.T-.01)st.t=0;st.playing=!st.playing;dirty=true};""",
    """$('play').onclick=()=>{if(over())setView('web');if(!st.playing&&st.t>=sim.T-.01)st.t=0;st.playing=!st.playing;dirty=true;sndHush()};""")
rep("""$('nbb').onclick=()=>nbStep(-1);$('nbf').onclick=()=>nbStep(1);""", """$('nbb').onclick=()=>{nbStep(-1);sndNow()};$('nbf').onclick=()=>{nbStep(1);sndNow()};""")
rep("""for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{nbOn(true);setView('web');seek(+b.dataset.t);st.playing=!!b.dataset.play;dirty=true};""",
    """for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{if(b.dataset.snd&&!SND.on)$('snd').onclick();nbOn(true);setView('web');seek(+b.dataset.t);st.playing=!!b.dataset.play;dirty=true};""")
rep("""  st.touch=hit&&!(was&&was.th===hit.th&&was.no===hit.no)?hit:null;if(st.touch||was)dirty=true});""",
    """  st.touch=hit&&!(was&&was.th===hit.th&&was.no===hit.no)?hit:null;if(st.touch||was){dirty=true;sndHush();if(st.touch)sndChord(st.touch.no,7,true)}});""")
rep("""  if(st.playing){const r=st.speed==='auto'?sim.autoRate(st.t):+st.speed;st.t+=dtw*r;if(st.t>=sim.T){st.t=sim.T;st.playing=false}dirty=true}""",
    """  if(st.playing){const r=st.speed==='auto'?sim.autoRate(st.t):+st.speed,t0=st.t;st.t+=dtw*r;if(st.t>=sim.T){st.t=sim.T;st.playing=false}dirty=true;sndTick(t0,st.t,r)}""")
rep("""window.__web={sim,st,seek,setView,draw:()=>{dirty=false;draw()},cam:()=>nbCam,voiceMiss:()=>sim.caps.filter(c=>!VOICE.has(c.s)).length};""",
    """window.__web={sim,st,seek,setView,draw:()=>{dirty=false;draw()},cam:()=>nbCam,voiceMiss:()=>sim.caps.filter(c=>!VOICE.has(c.s)).length,snd:{S:SND,row:sndRow,lift:sndLift,voice:sndVoice}};""")
rep("""/* lessons: each button opens the film at its moment, with the now box showing */""",
    """/* Sound, off until asked for. Each stitch sounds its row of the now box. A number sounds at that many cycles a second, doubled an
   octave at a time until it reaches 110; nought is silent. Even numbers get even overtones, odd numbers odd ones, and a prime a short
   ring. While the film runs a stitch is a short note; a now that is stepped to or touched is held, so its row's slow beat is heard. */
const SND={on:false,ctx:null,out:null,held:[],at:0,k:-1,sk:null,n:null,chords:0,tones:0};
const sndLift=m=>{let f=m;while(f>0&&f<110)f*=2;return f};
// the tones of a row: [number, loudness, left or right, column of the sheet]; the far sides sit left and right as in the diamond
const sndRow=n=>{const d=NB?NB[n]:null,v=[[n,1,0,0]];
  if(d)for(const[c,g,p]of[[5,.34,-.12],[6,.34,.12],[4,.2,-.24],[7,.2,.24],[8,.6,-.7],[9,.42,0],[10,.34,.7]])if(d[c]!=='')v.push([+d[c],g,p,c]);
  return v.filter(x=>x[0]>0)};
const sndWaves=c=>c._w||(c._w=[[1,.5,0,.22,0,.1],[1,0,.4,0,.18,0,.08]].map(h=>{const im=new Float32Array(h.length+1);h.forEach((x,i)=>{im[i+1]=x});return c.createPeriodicWave(new Float32Array(h.length+1),im)}));
// one number as one tone: plucked, or held and then let go
function sndVoice(c,dest,m,g,pan,t0,dur,hold){
  const f=sndLift(m),o=c.createOscillator(),a=c.createGain(),pk=g*.13;let end=a;
  o.setPeriodicWave(sndWaves(c)[m%2]);o.frequency.value=f;
  a.gain.setValueAtTime(0,t0);a.gain.linearRampToValueAtTime(pk,t0+(hold?.09:.012));
  if(hold){a.gain.setValueAtTime(pk,t0+Math.max(.1,dur-1.5));a.gain.linearRampToValueAtTime(0,t0+dur)}else a.gain.exponentialRampToValueAtTime(pk*.002,t0+dur);
  if(c.createStereoPanner){end=c.createStereoPanner();end.pan.value=pan;a.connect(end)}
  o.connect(a);end.connect(dest);o.start(t0);o.stop(t0+dur+.05);
  if(nbPrime(m)){const o2=c.createOscillator(),a2=c.createGain();o2.frequency.value=f*4;a2.gain.setValueAtTime(pk*.45,t0);a2.gain.exponentialRampToValueAtTime(pk*.001,t0+.4);o2.connect(a2);a2.connect(end===a?dest:end);o2.start(t0);o2.stop(t0+.45)}
  return{o,a}}
function sndChord(n,dur,hold,cols){const c=SND.ctx;if(!SND.on||!c||c.state!=='running')return;const t0=c.currentTime+.015;SND.n=n;SND.chords++;
  for(const[m,g,p,col]of sndRow(n)){if(cols&&cols.indexOf(col)<0)continue;const v=sndVoice(c,SND.out,m,g,p,t0,dur,hold);SND.tones++;if(hold)SND.held.push(v)}}
function sndHush(){const c=SND.ctx;if(!c||!SND.held.length)return;const t=c.currentTime;
  for(const v of SND.held)try{v.a.gain.cancelScheduledValues(t);v.a.gain.setValueAtTime(v.a.gain.value,t);v.a.gain.linearRampToValueAtTime(0,t+.12);v.o.stop(t+.15)}catch(_){}
  SND.held=[]}
// the row of the now the film is waiting at; a fly on the web is heard by its own row
function sndNow(){if(!SND.on)return;const w=sim.nowAt(st.t),f=sim.flyAt(st.t);sndHush();if(f&&f.no!=null&&sim.stageAt(st.t).id==='work')sndChord(f.no,7,true);else if(!w.turn)sndChord(w.n,7,true)}
// while the film runs: the stitch just made, a fly landing, and the crossings she passes on a run out and back
function sndTick(a,b,r){if(!SND.on||b<=a||b-a>4)return;const now=performance.now(),k0=sim.count(sim.stitches,a),k1=sim.count(sim.stitches,b);
  if(k1>k0&&now-SND.at>=90){const ts=sim.stitches[k1-1],w=sim.nowAt(ts+1e-6),nx=sim.stitches[k1],gap=(nx!=null?nx-ts:2)/r;
    if(!w.turn){SND.at=now;sndHush();sndChord(w.n,clamp(gap*1.8,.16,1.8),false,gap>=.5?null:gap>=.2?[0,5,6,8,9]:[0,8])}}
  for(const P of sim.prey)if(P.no!=null&&a<P.tHit&&P.tHit<=b){sndHush();sndChord(P.no,2.4,true)}
  const S=sim.strikeAt(b);
  if(S&&S.ri!=null){const q=sim.pos(b),dH=Math.hypot(q[0]-sim.H[0],q[1]-sim.H[1]),list=sim.crossBy[S.ri];let k=0;for(const c of list)if(c.d<=dH-2)k++;
    if(SND.sk===S&&k!==SND.k&&now-SND.at>=70){const c=list[Math.max(k,SND.k)-1];if(c){SND.at=now;sndChord(c.no,.55,false,[0,8])}}
    SND.sk=S;SND.k=k}else SND.sk=null}
if(!(window.AudioContext||window.webkitAudioContext))$('snd').hidden=true;
$('snd').onclick=()=>{
  if(SND.on){SND.on=false;sndHush();try{SND.ctx.suspend()}catch(_){}}
  else try{
    if(!SND.ctx){const c=new(window.AudioContext||window.webkitAudioContext)(),cp=c.createDynamicsCompressor();SND.out=c.createGain();SND.out.gain.value=.85;cp.threshold.value=-18;cp.ratio.value=6;SND.out.connect(cp);cp.connect(c.destination);SND.ctx=c}
    const go=()=>{SND.on=true;$('snd').setAttribute('aria-pressed',true);if(!st.playing&&!over())sndNow()},p=SND.ctx.resume();
    if(p&&p.then)p.then(go,()=>{});else go()}catch(_){SND.on=false}
  $('snd').setAttribute('aria-pressed',SND.on)};
document.addEventListener('visibilitychange',()=>{if(SND.ctx&&SND.on)try{if(document.hidden)SND.ctx.suspend();else SND.ctx.resume()}catch(_){}});
/* lessons: each button opens the film at its moment, with the now box showing */""")

# ------------------------------------------------------------------ sources: the two readings of 27 December, tested on the film and on the spiral
rep("""This is arithmetic on the film&rsquo;s own web. No study reports it of spiders.</dd>""",
    """This is arithmetic on the film&rsquo;s own web. No study reports it of spiders.</dd>
<dt>In, across, out</dt><dd>In this film 84 of the 145 steps of the first spiral, and 390 of the 440 pieces of the sticky spiral, are laid by going in along one radius, across, and out along the next. The two radii of each such move carry crossings of opposite kind, one odd and one even. Of the 23 pairs of twin primes up to 440, 22 lie two radii apart with their even number on the radius between, where she goes out and comes back in; the pair 17 and 19 shares a radius across a U-turn. Between two neighbouring laps of the first spiral lie one to four sticky crossings, mostly three. These are counts of the film&rsquo;s own web.</dd>""")
rep("""A flat drawing cannot tell a flat web from a tube, so nothing here shows that a web is one.</dd>""",
    """A flat drawing cannot tell a flat web from a tube, so nothing here shows that a web is one.</dd>
<dt>Nothing lines up there, and here it does</dt><dd>In the square-root spiral no two points ever stand in line with the centre, however far it is carried on: <a href="https://arxiv.org/abs/2403.20207">Stouten 2024</a> <span class="nr">(not read in full)</span>, proving again a result of 1958. Carried on to 440 points, the two that come nearest are points 296 and 414, which are 118 steps and one full turn apart and 0.0001&deg; from standing in line. Its turns are not equal spans either: the first takes 16.6 steps and each later one about 19.7 more. In the web it is the other way round: a full lap is 26 stitches every time, and crossings on one radius stand exactly in line, because she fastens the spiral to the radii.</dd>""")

# ------------------------------------------------------------------ the description, kept true
import re
m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
new = ("Webbing a universe is aiming: an animated simulation of a garden spider building an orb web and catching prey in it. "
       "You can play, pause, scrub, change speed, follow the spider in close-up, turn on a sound that plays each stitch as a chord, "
       "and open a storyboard, lessons and the sources. A scrolling box tells the story in the spider&rsquo;s voice, and a side "
       "panel counts every stitch as a now box from 0 to 440, with prime crossings marked and a readout for any thread you touch. "
       "A dark night-garden scene with pale silk; also called a spider web construction animation or orb-weaver explainer.")
import html as _h
assert len(_h.unescape(new)) < 600, len(_h.unescape(new))
s = s.replace(m.group(0), '<meta name="claude:search" content="' + new + '">')

open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s.encode('utf-8')), 'bytes; description', len(_h.unescape(new)), 'chars')
