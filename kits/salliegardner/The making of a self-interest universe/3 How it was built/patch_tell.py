#!/usr/bin/env python3
# v23: her telling in passages (since then, now, two next thens), a voice chosen by ear, and the sound bowed and blown in a hall.
# usage: patch_tell.py <v22 file> <out file> [was/now json]
import sys, re, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tell_forms import TELL
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
pairs = []
def rep(old, new, where=None, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:90])
    s = s.replace(old, new)
    if where: pairs.append([where, old, new])
def span(a, b, new, incl_b=True):
    global s
    i = s.index(a); assert s.count(a) == 1, a[:60]
    j = s.index(b, i); 
    if incl_b: j += len(b)
    s = s[:i] + new + s[j:]

# ---------------------------------------------------------------- her telling
eng = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tell_engine.js'), encoding='utf-8').read()
eng = eng.replace('__TELL__', json.dumps([[r[0], [r[1], r[2], r[3], r[4]]] for r in TELL], ensure_ascii=False, separators=(',', ':')))
eng = eng.replace('__GAP__', os.environ.get('VOX_GAP', '7000')).replace('__CAP__', os.environ.get('VOX_CAP', '4'))
span("/* Her voice, off until asked for.", "else $('vox').hidden=true;voxLab();\n", eng)
rep("vox:{S:VOX,on:voxOn,pick:voxPick,rank:voxRank,text:voxText}", "vox:{S:VOX,on:voxOn,pick:voxPick,rank:voxRank,line:voxLine,tu:VU,at:VUat,choose:voxChoose,voices:voxVoices,fill:voxFill,next:voxNext,cut:voxCut}")
assert 'voxText' not in s
rep("for(const b of $('less').querySelectorAll('button'))b.onclick=", "for(const b of $('less').querySelectorAll('ol>li>button'))b.onclick=")
rep('title="Her story, said aloud as each line comes">Voice<', 'title="Her story, told aloud in passages">Voice<', 'The Voice chip, its note')

L17_old = s[s.index('<li><h3>Her telling, heard</h3>'):s.index('</li>', s.index('<li><h3>Her telling, heard</h3>')) + 5]
L17_new = ('<li><h3>Her telling, heard</h3><p><b>Hear</b> Press Voice, on the film. She tells her story in passages, and the journey goes on between them. '
  'A passage opens behind the journey. It tells what she did since then, from the ending of her passage before; then what she does now; then her two next thens. '
  'The journey passes what she aimed at, and her next passage passes the journey. The film does not wait for her and she does not hurry.</p>'
  '<p><b>On the surface</b> A passage is a now box said aloud: what is before, the now, and the two after. Each sentence is made as she comes to it, from the journey as it stands then: '
  'the prior is read and the next is said. A move she makes again is told once, and then as again. The script is seen and her message is heard: the caption above the web tells what she does, '
  'and her voice tells it as I. The voice is the device&rsquo;s own. Each English voice the device has is listed below: choose her by ear.</p>'
  '<button type="button" data-t="0.5" data-play="1" data-vox="1">Hear her from the first line</button>'
  '<p class="vx" id="voxrow"><label for="voxsel">Her voice on this device</label><select id="voxsel"></select><button type="button" id="voxtry">Hear this voice</button></p></li>')
rep(L17_old, L17_new, 'Lesson 17, Her telling, heard')

HV_old = s[s.index('<dt>Her voice</dt><dd>'):s.index('</dd>', s.index('<dt>Her voice</dt><dd>')) + 5]
HV_new = ('<dt>Her voice</dt><dd>With Voice on, she tells her story in passages, and the journey goes on between them. A passage opens with the journey past the ending of her passage before, '
  'and with a new thing to tell. It says, in this order: her prior ending, as done (Since then); each thing the journey has passed since, as done; what she does now (And now), or does again; '
  'and her two next thens (Next; And then), each a thing not yet told. Each sentence is made as she comes to it, from the journey as it stands then, so the two pass each other: '
  'the journey passes what she aimed at, and her next passage passes the journey. A thing is told once in a telling, and a jump in the film opens the telling anew. '
  'Her sentences are the lines of her story, as done, as now and as aimed at; the joining words, and again, are the telling&rsquo;s. Three lines of her story tell no move of hers '
  '(one route to a first hub; her cousin Cyclosa; her web larger below): each follows the move before it, where that move is told as done. '
  'The film does not wait for her, and her words are not set to its pace. By the page&rsquo;s clock an empty between of at least 7 seconds stands before a passage, a beat of 0.6 of a second '
  'after a new line comes, and a breath of 0.4 of a second between her sentences. What she did since then is at the most four sentences: where the journey has passed more, the earliest are let go. A sentence of more than 18 words is said in parts, a short breath between. '
  'With the film held she ends her passage and holds; with the film at its end she tells what is left, with no nexts. '
  'The voice is the device&rsquo;s own: the one chosen in the seventeenth lesson, which this device keeps, else British English and a woman&rsquo;s where the device has one; '
  'a voice made as a novelty comes last. The chip&rsquo;s note names the voice in use. With no voice on the device, the chip says none here. '
  'Her telling is not a report of what a spider thinks.</dd>')
rep(HV_old, HV_new, 'Sources, Her voice')
rep('Aiming a self-interest universe, its 22nd version, of 28 December 2026. Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons and her voice are this version&rsquo;s.',
    'Aiming a self-interest universe, its 23rd version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons, its sound and her voice are this version&rsquo;s.',
    'Sources, Which film this is')
rep('#vox[hidden]{display:none}', '#vox[hidden]{display:none}\n#less .vx{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;margin-top:8px}\n#less .vx[hidden]{display:none}\n#less .vx label{color:var(--dim)}\n#voxsel{flex:1 1 220px;min-width:0;max-width:100%}\n#less li #voxtry{margin-top:0}')

# ---------------------------------------------------------------- the sound: bowed and blown, in a hall
rep("Sound strikes each stitch as a chord, or each number rings on", "Sound plays each stitch as a chord, or each number rings on", 'The page description')
rep("Even numbers sound round, odd ones hollow, and a prime chimes.",
    "Even numbers sound round, odd ones hollow, and a prime adds its own tone two octaves up. Each tone swells in and dies away in a hall, as a bowed or a blown tone: none is struck.",
    'Lesson 11, The rows as chords')
rep("even overtones for even numbers, odd overtones for odd numbers and a short chime for a prime, after a note on music in the living files;",
    "even overtones for even numbers, odd overtones for odd numbers and, for a prime, its own tone two octaves up, after a note on music in the living files; that each tone swells in and dies away "
    "as a bowed or a blown tone does, with none struck, in a hall the page makes itself, an echo dying away over two and a half seconds;",
    'Sources, The rows as chords, What is this film\u2019s choice')
rep("at that number&rsquo;s pitch in the striking setting.", "at that number&rsquo;s pitch in the stitches setting.", 'Sources, How a number rings on')
rep("the ringing setting sounds as the striking one does.", "the ringing setting sounds as the stitches one does.", 'Sources, Ringing on, What is this film\u2019s choice')
rep("""/* Sound, off until asked for. Each stitch sounds its row of the now box. A number sounds at that many cycles a second, doubled an
   octave at a time until it reaches 110; nought is silent. Even numbers get even overtones, odd numbers odd ones, and a prime a short
   ring. While the film runs a stitch is a short note; a now that is stepped to or touched is held, so its row's slow beat is heard.
   That is the struck setting. Pressing Sound again gives the held setting, further down; a third press turns sound off. */""",
"""/* Sound, off until asked for. Each stitch sounds its row of the now box. A number sounds at that many cycles a second, doubled an
   octave at a time until it reaches 110; nought is silent. Even numbers get even overtones, odd numbers odd ones, and a prime its own
   tone two octaves up. Each tone swells in and dies away, as a bowed or a blown tone does: none is struck, and all sound in one hall.
   While the film runs a stitch is a short note; a now that is stepped to or touched is held, so its row's slow beat is heard.
   That is the stitches setting. Pressing Sound again gives the held setting, further down; a third press turns sound off. */""")
rep("const SND={on:false,hold:false,ctx:null,out:null,held:[],at:0,k:-1,sk:null,n:null,chords:0,tones:0};", "const SND={on:false,hold:false,ctx:null,out:null,hall:null,held:[],at:0,k:-1,sk:null,n:null,chords:0,tones:0};")
rep("const HLD={v:new Map(),rest:false,pc:null,by:null,pan:null,pul:null,fin:0,A:.036};", "const HLD={v:new Map(),rest:false,pc:null,by:null,pan:null,pul:null,fin:0,A:.036,UP:.12};")
span("// one number as one tone: plucked, or held and then let go\nfunction sndVoice(", "  return{o,a}}\n", """// the hall, made here by the page: an echo of noise that dies away over two and a half seconds, darker as it dies, and the same each time
function sndHall(c){const sr=c.sampleRate,n=Math.floor(sr*2.6),b=c.createBuffer(2,n,sr);let s=20261228;const rnd=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/2147483648-1};
  for(let ch=0;ch<2;ch++){const d=b.getChannelData(ch);let lp=0;for(let i=0;i<n;i++){const t=i/sr,k=.1+.55*Math.exp(-t*2.5);lp+=k*(rnd()-lp);d[i]=lp*Math.pow(10,-3*t/2.4)*Math.min(1,t/.015)}}
  return b}
// a prime's own tone, two octaves up: it comes in over a twentieth of a second and dies away
function sndGlint(c,dest,f,pk,t0){const o=c.createOscillator(),a=c.createGain();o.frequency.value=f*4;
  a.gain.setValueAtTime(pk*.003,t0);a.gain.exponentialRampToValueAtTime(pk*.3,t0+.05);a.gain.exponentialRampToValueAtTime(pk*.0003,t0+1.2);a.gain.linearRampToValueAtTime(0,t0+1.25);
  o.connect(a);a.connect(dest);o.start(t0);o.stop(t0+1.3)}
// one number as one tone: it swells in as a bowed or a blown tone does, sounds, and dies away. A stitch is a short tone; a held one stays and is then let go
function sndVoice(c,dest,m,g,pan,t0,dur,hold){
  const f=sndLift(m),o=c.createOscillator(),a=c.createGain(),pk=g*(hold?.13:.095),up=hold?.32:clamp(dur*.4,.06,.16);let end=a,off=dur;
  o.setPeriodicWave(sndWaves(c)[m%2]);o.frequency.value=f;
  a.gain.setValueAtTime(pk*.01,t0);a.gain.exponentialRampToValueAtTime(pk*.6,t0+up*.6);a.gain.linearRampToValueAtTime(pk,t0+up);
  if(hold){a.gain.setValueAtTime(pk,t0+Math.max(up+.05,dur-1.5));a.gain.linearRampToValueAtTime(0,t0+dur)}
  else{const s=Math.max(up+.01,dur*.6),rel=clamp(.1+dur*.3,.15,.5);a.gain.linearRampToValueAtTime(pk*.8,t0+s);a.gain.exponentialRampToValueAtTime(pk*.008,t0+s+rel);a.gain.linearRampToValueAtTime(0,t0+s+rel+.03);off=s+rel+.03}
  if(c.createStereoPanner){end=c.createStereoPanner();end.pan.value=pan;a.connect(end)}
  o.connect(a);end.connect(dest);o.start(t0);o.stop(t0+off+.05);
  if(nbPrime(m))sndGlint(c,end===a?dest:end,f,pk,t0);
  return{o,a}}
""")
rep("v.a.gain.linearRampToValueAtTime(0,t+.12);v.o.stop(t+.15)}catch(_){}\n  SND.held=[]}", "v.a.gain.linearRampToValueAtTime(0,t+.3);v.o.stop(t+.33)}catch(_){}\n  SND.held=[]}")
span("// one number as one held tone: it comes in over fifteen thousandths of a second and stays until it is let go\nfunction hldVoice(", "const hldEnd=(v,t)=>{try{hldAt(v,t);v.a.gain.linearRampToValueAtTime(0,t+.08);v.o.stop(t+.1)}catch(_){}};\n",
"""// one number as one held tone: it swells in over an eighth of a second and stays until it is let go
function hldVoice(c,dest,m,g,pan,t0,A){const f=sndLift(m),o=c.createOscillator(),a=c.createGain(),pk=g*A;let end=a;
  o.setPeriodicWave(sndWaves(c)[m%2]);o.frequency.value=f;a.gain.setValueAtTime(pk*.02,t0);a.gain.exponentialRampToValueAtTime(pk*.6,t0+HLD.UP*.6);a.gain.linearRampToValueAtTime(pk,t0+HLD.UP);
  if(c.createStereoPanner){end=c.createStereoPanner();end.pan.value=pan;a.connect(end)}
  o.connect(a);end.connect(dest);o.start(t0);
  if(nbPrime(m))sndGlint(c,end===a?dest:end,f,pk,t0);
  return{o,a,m,g,from:pk*.02,pk,r0:t0,rt:t0+HLD.UP}}
const hldTo=(v,g,t,A)=>{hldAt(v,t);v.pk=g*A;v.a.gain.linearRampToValueAtTime(v.pk,t+.12);v.r0=t;v.rt=t+.12;v.g=g};
const hldEnd=(v,t)=>{try{hldAt(v,t);v.a.gain.linearRampToValueAtTime(0,t+.3);v.o.stop(t+.33)}catch(_){}};
""")
rep("Elsewhere the held setting sounds as the struck one. */", "Elsewhere the held setting sounds as the stitches one. */")
rep("// a touched thread: its row in the struck setting;", "// a touched thread: its row in the stitches setting;")
rep("b.textContent=SND.on?(SND.hold?'Sound: ringing':'Sound: striking'):'Sound';", "b.textContent=SND.on?(SND.hold?'Sound: ringing':'Sound: stitches'):'Sound';", 'The Sound chip, first setting')
rep("'Each number rings on until its radius is tied again. Press again for no sound':'Each stitch strikes its row. Press for the ringing setting'):'Sound is off. Press for striking rows, and again for ringing strings'",
    "'Each number rings on until its radius is tied again. Press again for no sound':'Each stitch sounds its row. Press for the ringing setting'):'Sound is off. Press for a row at each stitch, and again for ringing strings'", 'The Sound chip, its notes')
rep("function sndSet(m){      // 0 off, 1 struck, 2 held", "function sndSet(m){      // 0 off, 1 stitches, 2 held")
rep("if(!SND.ctx){const c=new(window.AudioContext||window.webkitAudioContext)(),cp=c.createDynamicsCompressor();SND.out=c.createGain();SND.out.gain.value=.85;cp.threshold.value=-18;cp.ratio.value=6;SND.out.connect(cp);cp.connect(c.destination);SND.ctx=c}",
    "if(!SND.ctx){const c=new(window.AudioContext||window.webkitAudioContext)(),cp=c.createDynamicsCompressor();SND.out=c.createGain();SND.out.gain.value=__OUT__;cp.threshold.value=-16;cp.knee.value=20;cp.ratio.value=3;cp.attack.value=.02;cp.release.value=.4;SND.out.connect(cp);\n"
    "      try{const cv=c.createConvolver(),sd=c.createGain(),pd=c.createDelay(.1);cv.buffer=sndHall(c);sd.gain.value=__SEND__;pd.delayTime.value=.02;SND.out.connect(sd);sd.connect(pd);pd.connect(cv);cv.connect(cp);SND.hall=cv}catch(_){}      // the hall: a part of each tone goes through it\n"
    "      cp.connect(c.destination);SND.ctx=c}")
s = s.replace('__OUT__', os.environ.get('SND_OUT', '.7')).replace('__SEND__', os.environ.get('SND_SEND', '1'))
rep("snd:{S:SND,row:sndRow,lift:sndLift,voice:sndVoice,set:sndSet}", "snd:{S:SND,row:sndRow,lift:sndLift,voice:sndVoice,set:sndSet,hall:sndHall,glint:sndGlint}")
for w in ('pluck', 'struck', 'chime'):
    left = [m.start() for m in re.finditer(w, s)]
    print(w, 'left:', len(left), [s[max(0, i - 50):i + 40].replace('\n', ' ') for i in left][:4])
m = re.search(r'<meta name="claude:search" content="([^"]*)"', s); print('search description chars:', len(m.group(1)))
open(dst, 'w', encoding='utf-8').write(s)
if len(sys.argv) > 3: json.dump(pairs, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', dst, len(s), 'chars;', len(pairs), 'was/now pairs')
