#!/usr/bin/env python3
"""v12: Sound, held. A second setting of the film's sound. In the count each radius is a string that sounds the latest number tied to
it until the next number is tied to the same radius: 2, 4, 6 and more nows across the six turn-backs, 26 in the whole laps. A sounding
number steps back each time the count passes a prime. The far sides sound by how few primes lie between them and now. On the finished
web a fly's number, its tremor along the two radii beside it, and the crossings of her run are heard. Built on the v11 page; the struck
setting and every view are left as they were, and the sound stays off until asked for."""

SRC = '/home/claude/orbweb_test/index_v11_backup.html'
DST = '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- the page's description
rep('Sound plays each stitch as a chord. A box tells the story in the spider&rsquo;s voice, and a side panel counts each stitch as a now box, 0 to 440, with prime crossings marked. With storyboard, lessons and sources. A dark night-garden scene; also called a spider web construction animation or orb-weaver explainer.',
    'Sound strikes each stitch as a chord, or holds each number until its radius is tied again. A box tells the story in the spider&rsquo;s voice, and a side panel counts each stitch as a now box, 0 to 440, with primes marked. With storyboard, lessons and sources. Also called a spider web construction animation or orb-weaver explainer.')

rep('Play, pause, scrub, change speed, follow the spider in close-up, or set the web beside a coil of its count, a tube, a score or a scrolling script of its 441 scenes.',
    'Play, scrub, change speed, follow the spider in close-up, or set the web beside a coil of its count, a tube, a score or a script of its 441 scenes.')

# ---------------------------------------------------------------- the sound: comment, state, hush, the waiting film, the running film
rep("""   ring. While the film runs a stitch is a short note; a now that is stepped to or touched is held, so its row's slow beat is heard. */
const SND={on:false,ctx:null,out:null,held:[],at:0,k:-1,sk:null,n:null,chords:0,tones:0};""",
    """   ring. While the film runs a stitch is a short note; a now that is stepped to or touched is held, so its row's slow beat is heard.
   That is the struck setting. Pressing Sound again gives the held setting, further down; a third press turns sound off. */
const SND={on:false,hold:false,ctx:null,out:null,held:[],at:0,k:-1,sk:null,n:null,chords:0,tones:0};
const HLD={v:new Map(),rest:false,pc:null,by:null,pan:null,pul:null,fin:0,A:.036};""")

rep("""function sndHush(){const c=SND.ctx;if(!c||!SND.held.length)return;const t=c.currentTime;""",
    """function sndHush(){hldHush();const c=SND.ctx;if(!c||!SND.held.length)return;const t=c.currentTime;""")

rep("""function sndNow(){if(!SND.on)return;const w=sim.nowAt(st.t),f=sim.flyAt(st.t);sndHush();""",
    """function sndNow(){if(!SND.on)return;
  if(SND.hold&&hldInit()){const id=sim.stageAt(st.t).id;if(id==='sticky'||id==='work'||(id==='finish'&&st.t<HLD.fin)){sndHush();hldSync(hldState(st.t),true);return}}
  const w=sim.nowAt(st.t),f=sim.flyAt(st.t);sndHush();""")

rep("""function sndTick(a,b,r){if(!SND.on||b<=a||b-a>4)return;const now=performance.now(),k0=sim.count(sim.stitches,a),k1=sim.count(sim.stitches,b);
  if(k1>k0&&now-SND.at>=90){""",
    """function sndTick(a,b,r){if(!SND.on||b<=a||b-a>4)return;const now=performance.now(),k0=sim.count(sim.stitches,a),k1=sim.count(sim.stitches,b);
  let own=false;      // held: the count, the last chord until the hub is rebuilt, and the web at work belong to the strings
  if(SND.hold&&hldInit()){const id=sim.stageAt(b).id;own=id==='sticky'||id==='work'||(id==='finish'&&b<HLD.fin);hldSync(hldState(b),false)}
  if(!own&&k1>k0&&now-SND.at>=90){""")
rep("""  for(const P of sim.prey)if(P.no!=null&&a<P.tHit&&P.tHit<=b){sndHush();sndChord(P.no,2.4,true)}
  const S=sim.strikeAt(b);""",
    """  if(SND.hold)return;
  for(const P of sim.prey)if(P.no!=null&&a<P.tHit&&P.tHit<=b){sndHush();sndChord(P.no,2.4,true)}
  const S=sim.strikeAt(b);""")

# the button: off, struck, held
rep("""$('snd').onclick=()=>{
  if(SND.on){SND.on=false;sndHush();try{SND.ctx.suspend()}catch(_){}}
  else try{
    if(!SND.ctx){const c=new(window.AudioContext||window.webkitAudioContext)(),cp=c.createDynamicsCompressor();SND.out=c.createGain();SND.out.gain.value=.85;cp.threshold.value=-18;cp.ratio.value=6;SND.out.connect(cp);cp.connect(c.destination);SND.ctx=c}
    const go=()=>{SND.on=true;$('snd').setAttribute('aria-pressed',true);if(!st.playing&&!over())sndNow()},p=SND.ctx.resume();
    if(p&&p.then)p.then(go,()=>{});else go()}catch(_){SND.on=false}
  $('snd').setAttribute('aria-pressed',SND.on)};
""",
    """/* Sound, held: the second setting. In the count each radius is a string. It sounds the latest number tied to it until she ties the
   next number to the same radius: after 2, 4, 6 and more nows across the six turn-backs, after 26 in the whole laps. A sounding number's
   strength is one over one more than the primes the count has passed since it was tied. A far side sounds at one over one more than the
   primes between it and now, the far side with 120 on its own ring. On the finished web a fly's number sounds while the fly is there,
   its tremor sounds the crossings it passes on the two radii beside it, stepping back at each prime crossing, and on her run the
   crossing she has just passed sounds. The strings stop when she rebuilds the hub. Elsewhere the held setting sounds as the struck one. */
function hldInit(){if(HLD.pc)return true;if(!NB)return false;
  const pc=new Uint16Array(442);for(let i=1;i<=440;i++)pc[i]=pc[i-1]+(nbPrime(i)?1:0);
  HLD.by=sim.crossBy.map(a=>a.slice().sort((x,y)=>x.no-y.no));HLD.pan=sim.R.map(r=>+Math.sin(r.ang).toFixed(3));      // a radius to the right sounds to the right
  const F=sim.stages.find(g=>g.id==='finish');HLD.fin=F?(sim.stitches.find(x=>x>F.t)||F.t1):0;                    // the first stitch of the rebuilt hub
  const H=sim.H,dir=p=>Math.atan2(p[0]-H[0],-(p[1]-H[1]));
  HLD.pul=sim.pulses.map(q=>{const a=dir(q.a);let ri=0,bd=9;sim.R.forEach((r,i)=>{let d=Math.abs(dir(r.tip)-a);d=Math.min(d,TAU-d);if(d<bd){bd=d;ri=i}});
    const d0=Math.hypot(q.a[0]-H[0],q.a[1]-H[1]),d1=Math.hypot(q.b[0]-H[0],q.b[1]-H[1]);
    return{t0:q.t0,t1:q.t1,d0,d1,ri,list:sim.crossBy[ri].filter(c=>c.d<d0-1e-6&&c.d>d1).sort((x,y)=>y.d-x.d)}});      // the crossings a tremor passes, the outermost first
  HLD.pc=pc;return true}
const hldP=(a,b)=>b>a?HLD.pc[b]-HLD.pc[a]:0;                                                                   // the primes above a, up to and with b
const hldBtw=(a,b)=>{const lo=Math.min(a,b),hi=Math.max(a,b);return hi-lo>1?HLD.pc[hi-1]-HLD.pc[lo]:0};        // the primes strictly between two numbers
// what rings when the count stands at now n: each radius's latest number, and the two far sides. name -> [number, strength, left or right]
function hldCount(n,out){
  HLD.by.forEach((L,r)=>{let m=0;for(const c of L){if(c.no>n)break;m=c.no}if(m>0)out.set('s'+r,[m,1/(1+hldP(m,n)),HLD.pan[r]])});
  const d=NB[n];if(d){const f=d[8]===''?0:+d[8],h=d[10]===''?0:+d[10];
    if(f>0)out.set('f',[f,1/(1+hldBtw(n,f)),-.7]);if(h>0)out.set('h',[h,1/(1+hldBtw(n%120,h)),.7])}
  return out}
// what rings at a moment of the film
function hldState(t){const out=new Map();if(!hldInit())return out;const id=sim.stageAt(t).id;
  if(id==='sticky')return hldCount(sim.nowAt(t).n,out);
  if(id==='finish'){if(t<HLD.fin)hldCount(440,out);return out}
  if(id!=='work'||t>=sim.tGhost)return out;
  const f=sim.flyAt(t);      // the fly's own number, heard down its radius: one step back for each prime crossing between it and the hub
  if(f&&f.no>0){let k=0;for(const c of sim.crossBy[f.ri])if(c.no>f.no&&nbPrime(c.no))k++;out.set('y',[f.no,1/(1+k),HLD.pan[f.ri]])}
  HLD.pul.forEach((q,i)=>{if(t<q.t0||t>=q.t1)return;const d=q.d0+(q.d1-q.d0)*(t-q.t0)/(q.t1-q.t0);let c=null,k=0;
    for(const x of q.list){if(x.d<d)break;c=x;if(nbPrime(x.no))k++}if(c)out.set('p'+i,[c.no,1/(1+k),HLD.pan[q.ri]])});
  const R=sim.strikeAt(t);
  if(R&&R.ri!=null){const p=sim.pos(t),dH=Math.hypot(p[0]-sim.H[0],p[1]-sim.H[1]),L=sim.crossBy[R.ri];let k=0;for(const c of L)if(c.d<=dH-2)k++;
    if(k)out.set('r',[L[k-1].no,1,HLD.pan[R.ri]])}
  return out}
// a change of loudness starts from where the tone is: before, inside or after the last ramp laid down for it. (A ramp runs from the event
// before it, so without this anchor a later ramp would start back at the end of the last one.)
const hldAt=(v,t)=>{const p=v.a.gain;
  if(t>v.r0&&t<v.rt){if(p.cancelAndHoldAtTime)p.cancelAndHoldAtTime(t);else{const x=p.value;p.cancelScheduledValues(t);p.setValueAtTime(x,t)}}
  else{p.cancelScheduledValues(t);p.setValueAtTime(t<=v.r0?v.from:v.pk,t)}};
// one number as one held tone: it comes in over fifteen thousandths of a second and stays until it is let go
function hldVoice(c,dest,m,g,pan,t0,A){const f=sndLift(m),o=c.createOscillator(),a=c.createGain(),pk=g*A;let end=a;
  o.setPeriodicWave(sndWaves(c)[m%2]);o.frequency.value=f;a.gain.setValueAtTime(0,t0);a.gain.linearRampToValueAtTime(pk,t0+.015);
  if(c.createStereoPanner){end=c.createStereoPanner();end.pan.value=pan;a.connect(end)}
  o.connect(a);end.connect(dest);o.start(t0);
  if(nbPrime(m)){const o2=c.createOscillator(),a2=c.createGain();o2.frequency.value=f*4;a2.gain.setValueAtTime(pk*.45,t0);a2.gain.exponentialRampToValueAtTime(pk*.001,t0+.4);o2.connect(a2);a2.connect(end===a?dest:end);o2.start(t0);o2.stop(t0+.45)}
  return{o,a,m,g,from:0,pk,r0:t0,rt:t0+.015}}
const hldTo=(v,g,t,A)=>{hldAt(v,t);v.pk=g*A;v.a.gain.linearRampToValueAtTime(v.pk,t+.04);v.r0=t;v.rt=t+.04;v.g=g};
const hldEnd=(v,t)=>{try{hldAt(v,t);v.a.gain.linearRampToValueAtTime(0,t+.08);v.o.stop(t+.1)}catch(_){}};
function hldHush(){const c=SND.ctx;if(c&&HLD.v.size){const t=c.currentTime;for(const v of HLD.v.values())hldEnd(v,t)}HLD.v.clear();HLD.rest=false}
// bring what sounds into line with a state. rest: the film is waiting, so the state is held for seven seconds and let go
function hldSync(want,rest){const c=SND.ctx;if(!SND.on||!c||c.state!=='running')return;const t=c.currentTime+.01;
  if(HLD.rest||rest)hldHush();
  for(const[k,v]of HLD.v){const w=want.get(k);if(!w||w[0]!==v.m){hldEnd(v,t);HLD.v.delete(k)}}
  for(const[k,w]of want){const v=HLD.v.get(k);if(!v){HLD.v.set(k,hldVoice(c,SND.out,w[0],w[1],w[2],t,HLD.A));SND.tones++}else if(v.g!==w[1])hldTo(v,w[1],t,HLD.A)}
  if(rest&&HLD.v.size){for(const v of HLD.v.values()){v.a.gain.setValueAtTime(v.pk,t+5.5);v.a.gain.linearRampToValueAtTime(0,t+7);v.o.stop(t+7.05);v.from=v.pk;v.pk=0;v.r0=t+5.5;v.rt=t+7}HLD.rest=true}}
// a touched thread: its row in the struck setting; in the held one, the strings as they stood when its number was tied
const sndTouch=no=>{if(SND.hold&&hldInit())hldSync(hldCount(no,new Map()),true);else sndChord(no,7,true)};
const sndLab=()=>{const b=$('snd');b.setAttribute('aria-pressed',SND.on);b.textContent=SND.on?(SND.hold?'Sound: held':'Sound: struck'):'Sound';
  b.title=SND.on?(SND.hold?'Each number is held until its radius is tied again. Press to turn sound off':'Each stitch strikes its row. Press for the held setting'):'Sound is off. Press for struck rows, and again for held strings'};
function sndSet(m){      // 0 off, 1 struck, 2 held
  if(!m){sndHush();SND.on=false;SND.hold=false;try{SND.ctx.suspend()}catch(_){}sndLab();return}
  try{
    if(!SND.ctx){const c=new(window.AudioContext||window.webkitAudioContext)(),cp=c.createDynamicsCompressor();SND.out=c.createGain();SND.out.gain.value=.85;cp.threshold.value=-18;cp.ratio.value=6;SND.out.connect(cp);cp.connect(c.destination);SND.ctx=c}
    const go=()=>{sndHush();SND.on=true;SND.hold=m===2;sndLab();if(!st.playing&&!over())sndNow()},p=SND.ctx.resume();
    if(p&&p.then)p.then(go,()=>{});else go()}catch(_){SND.on=false;SND.hold=false}
  sndLab()}
$('snd').onclick=()=>sndSet(SND.on?(SND.hold?0:2):1);sndLab();
""")

# a touched thread, on the web and on the coil or score
rep("sndHush();if(st.touch)sndChord(st.touch.no,7,true)", "sndHush();if(st.touch)sndTouch(st.touch.no)", 2)

# a lesson can ask for either setting
rep("if(b.dataset.snd&&!SND.on)$('snd').onclick();", "if(b.dataset.snd){const m=+b.dataset.snd;if(!SND.on||SND.hold!==(m===2))sndSet(m)}")

# held tones have no end of their own: when the film stops running they are let go
rep("""dirty=true;sndTick(t0,st.t,r)}
""", """dirty=true;sndTick(t0,st.t,r)}
  if(!st.playing&&HLD.v.size&&!HLD.rest)hldHush();      // held tones have no end of their own: when the film stops they are let go
""")

# ---------------------------------------------------------------- lesson thirteen
rep("""<button type="button" data-t="319.2" data-play="1" data-v="tog">Show the four side by side</button></li>
</ol>""",
    """<button type="button" data-t="319.2" data-play="1" data-v="tog">Show the four side by side</button></li>
<li><h3>Held until tied again</h3><p><b>Hear</b> Press Sound a second time for the held setting. Each radius is now a string. When she ties a number to it, that number sounds, and it goes on sounding until she ties the next number to the same radius. Six times she turns back before a lap is whole, and there a number is held for only 2, 4, 6 or a few more nows. In the whole laps it is held for 26. Each time the count passes a prime, every number still sounding steps back: to a half, a third, a quarter of its strength.</p><p><b>On the surface</b> Up to 26 neighbours ring together, each one cycle a second from the next, and what they make together repeats once a second. After a long run with no prime many ring at full strength and the beating is thick; the next prime thins it. The far side with 440 is heard only near the waist, where few primes lie between it and now. On the finished web a fly&rsquo;s tremor runs in along the two radii beside it and steps back at each prime crossing it passes. The first fly&rsquo;s meets none. The second&rsquo;s meets 131, 157 and 313 on one radius and none on the other.</p><button type="button" data-t="319.2" data-play="1" data-snd="2">Hear the strings from the first stitch</button></li>
</ol>""")
rep("The tenth, the eleventh and the twelfth are readings, of the drawing, of the rows and of the count, not reports.",
    "The last four are readings, of the drawing, of the rows, of the count and of the strings, not reports.")

# ---------------------------------------------------------------- Sources
rep("""It is a separate copy of fixed values and does not follow the film.</dd>
</dl>
""",
    """It is a separate copy of fixed values and does not follow the film.</dd>
</dl>
<h3>Held until tied again</h3>
<dl>
<dt>Whose reading this is</dt><dd>That a number is held until its radius is tied again, and fades as primes are passed, is a reading offered for this film: the six part-laps make some notes 2 or 4 nows long beside others of 26, and the primes are taken as what dulls a travelling wave. The held setting is a first draft of it and stays off until Sound is pressed twice. No study of spiders reports it, and nothing the spider does here depends on it.</dd>
<dt>The rule</dt><dd>Each radius sounds the latest number tied to it, at the pitch the struck setting gives that number. Its strength is one over one more than the primes the count has passed since it was tied. The far side with 440 sounds at one over one more than the primes that lie between it and now, and the far side with 120 the same on its own ring of 120. On the finished web a fly&rsquo;s number sounds for as long as the fly is on the web. Its tremor sounds each crossing it passes on the two radii beside it, and steps back at each prime crossing passed. On her run the crossing she has just passed sounds. The strings stop when she rebuilds the hub.</dd>
<dt>What follows from the rule</dt><dd>Across the six turn-backs a number is tied over after 2 to 32 nows, always an even count, six numbers at each of 2, 4, 6, 8 and 10. In the whole laps it is tied over after 26, which holds for 363 of the 441 numbers, and the last 26 are never tied over. While it is held for 26 nows the count passes 2 to 7 primes, so such a number ends at a third to an eighth of its strength. From 113 to 126 no prime is passed, and by 126 fourteen numbers ring at full strength. Every tone is a whole number of cycles a second, so whatever rings together repeats once a second, and faster while every number ringing has been doubled. Each radius holds numbers of one parity. Twelve of the thirteen even radii carry no prime, and the thirteenth carries only 2. This is arithmetic on the film&rsquo;s own web.</dd>
<dt>What studies say of waves in a web</dt><dd>Real webs are reported the other way about: lengthwise vibration is the kind that loses least along a radius (Landolfa &amp; Barth 1996, under The web at work). A fading at prime crossings is this reading&rsquo;s own.</dd>
<dt>A pulse, not a heart</dt><dd>Resting heart rates measured in 18 species of spiders ranged from 9 to 125 beats a minute: <a href="https://doi.org/10.1126/science.935864">Carrel &amp; Heathcote 1976</a> <span class="nr">(not read in full)</span>. The once-a-second pulse of the held web is the arithmetic of whole numbers. No heart is modelled.</dd>
<dt>What is this film&rsquo;s choice</dt><dd>That the latest number on a radius is the one that sounds; that strength falls as one over a count of primes; that the nexts of the now box stay silent until they are tied; that the tremor and her run sound one crossing at a time; that a tone comes in over fifteen thousandths of a second and goes out over eighty, so that nothing clicks; and how loud the whole is. Before the count, and once the hub is rebuilt, the held setting sounds as the struck one does. A now that is stepped to or touched is held for seven seconds, as the strings stood when that number was tied.</dd>
</dl>
""")

rep("The twelfth sets four pictures side by side; see Four pictures, one clock.",
    "The twelfth sets four pictures side by side; see Four pictures, one clock. The thirteenth is heard with the held setting; see Held until tied again.")

# ---------------------------------------------------------------- a handle for the tests and for filming
rep("snd:{S:SND,row:sndRow,lift:sndLift,voice:sndVoice}};", "snd:{S:SND,row:sndRow,lift:sndLift,voice:sndVoice,set:sndSet},hld:{S:HLD,init:hldInit,state:hldState,count:hldCount,voice:hldVoice,to:hldTo,end:hldEnd}};")

import re
m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert m and len(m.group(1)) < 600, len(m.group(1))
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s.encode('utf-8')), 'bytes; description', len(m.group(1)), 'characters')
