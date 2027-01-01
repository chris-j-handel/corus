#!/usr/bin/env python3
"""v20: her voice. A third chip on the film, Voice, off until asked for. With it on, each line of her story is said aloud as it becomes
the line now, once in a telling; the script is seen (the captions) and her message is heard. The voice is the device's own, British
English and a woman's where the device has one. At Auto pace the film waits for her to end a line before the next new one comes.
Lesson seventeen and a Sources entry say so. Two lines of the Script view said "is in line" where the lesson says "not in line": put right.
Built on the v19 page: with Voice off the film is as before."""
import re, html, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/orbweb_test/index_v19_backup.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- the chip, third of the stack on the film
rep('from the first sticky stitch. A prime dims them all.">Strings</button>',
    'from the first sticky stitch. A prime dims them all.">Strings</button>\n  <button id="vox" type="button" aria-pressed="false" title="Her story, said aloud as each line comes">Voice</button>')
rep("#sgx[hidden]{display:none}",
    "#sgx[hidden]{display:none}\n#vox{position:absolute;right:12px;bottom:116px;padding:0 12px;font-size:14px;background:rgba(13,22,18,.86)}#vox[aria-pressed=false]{color:var(--dim);text-decoration:line-through}#vox[hidden]{display:none}")
rep("let sgP='';function sgPlace(tg){const e=$('sgx'),k=TG.rh<124||(tg&&tg.web[3]<120)?'h':tg?'p'+tg.web.join():$('snd').classList.contains('tl')?'t':'b';if(sgP===k)return;sgP=k;\n"
    "  e.hidden=k==='h';e.style.cssText=k[0]==='p'?'right:auto;bottom:auto;left:'+(tg.web[0]+12)+'px;top:'+(tg.web[1]+tg.web[3]-56)+'px':k==='t'?'right:auto;bottom:auto;left:12px;top:64px':''}",
    "let sgP='';function sgPlace(tg){const e=$('sgx'),x=$('vox'),sd=$('snd'),low=TG.rh<176,k=(TG.rh<124||(tg&&tg.web[3]<120)?'h':tg?'p'+tg.web.join():sd.classList.contains('tl')?'t':'b')+(low||tg?'s'+sd.offsetWidth:'');if(sgP===k)return;sgP=k;const c=k[0];\n"
    "  e.hidden=c==='h';e.style.cssText=c==='p'?'right:auto;bottom:auto;left:'+(tg.web[0]+12)+'px;top:'+(tg.web[1]+tg.web[3]-56)+'px':c==='t'?'right:auto;bottom:auto;left:12px;top:64px':'';\n"
    "  // Voice: beside Strings where the pictures stand side by side; else third of the stack where the film is high enough for three; else beside Sound. Not shown where the device has no speech.\n"
    "  x.hidden=!(VOX&&VOX.can);const at=sd.classList.contains('tl')||!!tg,sw=sd.offsetWidth+20;\n"
    "  x.style.cssText=c==='p'&&tg.web[2]>=190?'right:auto;bottom:auto;left:'+(tg.web[0]+20+e.offsetWidth)+'px;top:'+(tg.web[1]+tg.web[3]-56)+'px':tg||low?(at?'right:auto;bottom:auto;left:'+sw+'px;top:12px':'right:'+sw+'px;bottom:12px'):c==='t'?'right:auto;bottom:auto;left:12px;top:116px':''}")
rep("OB.push($('snd').classList.contains('tl')?[0,0,150,116]:[cw-150,ch-116,150,116])",
    "{OB.push($('snd').classList.contains('tl')?[0,0,150,116]:[cw-150,ch-116,150,116]);const x=$('vox');if(!x.hidden){const r=x.getBoundingClientRect(),q=cv.getBoundingClientRect();OB.push([r.left-q.left-6,r.top-q.top-6,r.width+12,r.height+12])}}")

# ---------------------------------------------------------------- her voice
rep("$('styc').onclick=()=>stOn(false);$('styo').onclick=()=>stOn(true);stOn(innerWidth>=700);",
    "$('styc').onclick=()=>stOn(false);$('styo').onclick=()=>stOn(true);stOn(innerWidth>=700);\n"
    "/* Her voice, off until asked for. With Voice on, each line of her story is said aloud as it becomes the line now, once in a telling: a line that comes again is\n"
    "   not said again, and a jump in the film opens the telling anew. The voice is the device's own (the Web Speech API): British English and a woman's where the\n"
    "   device has one. At Auto pace the film waits for her to end a line before the next new line comes. */\n"
    "var VOX={can:'speechSynthesis'in window&&typeof SpeechSynthesisUtterance==='function',on:false,v:null,said:new Set(),u:null,busy:false,t0:0,until:0,row:-1};\n"
    "function voxRank(v){const n=v.name+' '+(v.voiceURI||''),gb=/^en[-_]GB/i.test(v.lang);      // British English first, then a woman's name, then a voice of better make\n"
    "  return(gb?100:/^en[-_](IE|AU|NZ|ZA|IN)/i.test(v.lang)?30:0)+(/female|woman|sonia|libby|maisie|hazel|susan|kate\\b|serena|martha|stephanie|\\bflo\\b|sandy|shelley|emma|amy\\b|alice|lily|isabella|bella|olivia|abbi|hollie|\\bmia\\b|samantha|karen|moira|tessa|fiona|zira|aria\\b|jenny|\\bava\\b|allison|victoria|joanna|salli|kendra|kimberly|\\bivy\\b|nicole/i.test(n)?50\n"
    "    :/\\bmale\\b|\\bman\\b|daniel|george|ryan|thomas|oliver|arthur|alfie|elliot|ethan|noah|malcolm|gordon|rishi|eddy|\\breed\\b|rocko|grandpa|ralph|\\bfred\\b|albert|bruce|junior|aaron|david|\\bmark\\b|james|\\bguy\\b|christopher|\\beric\\b|roger|steffan|brian|andrew|\\balex\\b|\\btom\\b|\\blee\\b|matthew|joey|justin|russell/i.test(n)?-60:10)+(/natural|neural|premium|enhanced|online/i.test(n)?8:0)}\n"
    "function voxPick(){if(!VOX.can)return null;const L=[...speechSynthesis.getVoices()].filter(v=>/^en([-_]|$)/i.test(v.lang));return L.length?L.sort((a,b)=>voxRank(b)-voxRank(a))[0]:null}\n"
    "function voxLab(){const b=$('vox');b.setAttribute('aria-pressed',VOX.on);b.title='Her story, said aloud as each line comes'+(VOX.v?'. Voice: '+VOX.v.name:'')}\n"
    "function voxText(i){return stRows[i].textContent.replace(/^…\\s*/,'').replace(/…$/,',')}      // a line that runs on from the last, or on into the next, is said without its dots\n"
    "function voxSay(i,atOnce){if(!VOX.on||!VOX.v)return;const S=speechSynthesis,txt=voxText(i),u=new SpeechSynthesisUtterance(txt);u.voice=VOX.v;u.lang=VOX.v.lang;u.rate=.96;u.pitch=1.06;\n"
    "  VOX.busy=true;VOX.u=u;VOX.t0=performance.now();VOX.until=VOX.t0+(txt.split(/\\s+/).length*.9+4)*1000;u.onend=u.onerror=()=>{if(VOX.u===u){VOX.busy=false;VOX.u=null}};\n"
    "  if(S.speaking||S.pending){S.cancel();if(atOnce)S.speak(u);else setTimeout(()=>{if(VOX.u===u)S.speak(u)},60)}else S.speak(u)}\n"
    "function voxNext(t){const C=sim.caps;for(let j=sim.capIx(t)+1;j<C.length;j++)if(!VOX.said.has(stRows[j].textContent))return C[j].t;return Infinity}      // the moment of the next line she has yet to say\n"
    "function voxTick(){if(!VOX.on)return;\n"
    "  if(VOX.busy){const n=performance.now(),S=speechSynthesis;if(n>VOX.until||(n>VOX.t0+700&&!S.speaking&&!S.pending)){VOX.busy=false;VOX.u=null}}      // a device that does not say when a line has ended\n"
    "  const i=sim.capIx(st.t);if(i===VOX.row)return;VOX.row=i;const txt=stRows[i].textContent;if(st.playing&&!VOX.said.has(txt)){VOX.said.add(txt);voxSay(i)}}\n"
    "function voxSeek(){if(!VOX||!VOX.on)return;VOX.said.clear();VOX.row=-1;if(VOX.busy){speechSynthesis.cancel();VOX.busy=false;VOX.u=null}}\n"
    "function voxOn(v,quiet){if(!VOX.can)return;if(v&&!VOX.v)VOX.v=voxPick();\n"
    "  if(v&&!VOX.v){const b=$('vox');b.textContent='Voice: none here';setTimeout(()=>{b.textContent='Voice'},2600);return}\n"
    "  VOX.on=!!v;voxLab();if(!VOX.on){speechSynthesis.cancel();VOX.busy=false;VOX.u=null;return}\n"
    "  VOX.said.clear();VOX.row=-1;\n"
    "  if(quiet){const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}      // from a lesson's button: her line comes with the film's next moment\n"
    "  else{const i=sim.capIx(st.t);VOX.row=i;VOX.said.add(stRows[i].textContent);voxSay(i,1)}}      // from the chip: the line now, at once\n"
    "$('vox').onclick=()=>voxOn(!VOX.on);if(VOX.can){VOX.v=voxPick();speechSynthesis.onvoiceschanged=()=>{if(!VOX.on||!VOX.v)VOX.v=voxPick();voxLab()}}else $('vox').hidden=true;voxLab();")
rep("const seek=t=>{st.t=clamp(t,0,sim.T);dirty=true;sndHush()};", "const seek=t=>{st.t=clamp(t,0,sim.T);dirty=true;sndHush();voxSeek()};")
rep("  if(st.playing){const r=st.speed==='auto'?sim.autoRate(st.t):+st.speed,t0=st.t;st.t+=dtw*r;",
    "  if(st.playing){let r=st.speed==='auto'?sim.autoRate(st.t):+st.speed;const t0=st.t;\n"
    "    if(VOX.on&&VOX.busy&&st.speed==='auto'){const tn=voxNext(st.t);if(tn<1e9)r=Math.min(r,Math.max(0,(tn-st.t-.004)/.9))}      // Auto pace waits for her: the next new line does not come while she is saying this one\n"
    "    st.t+=dtw*r;")
rep("  if(!st.playing&&HLD.v.size&&!HLD.rest)hldHush();", "  voxTick();\n  if(!st.playing&&HLD.v.size&&!HLD.rest)hldHush();")
rep("for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{if(b.dataset.trk){", "for(const b of $('less').querySelectorAll('button'))b.onclick=()=>{if(b.dataset.vox)voxOn(true,1);if(b.dataset.trk){")
rep("window.__web={sc:SC,", "window.__web={vox:{S:VOX,on:voxOn,pick:voxPick,rank:voxRank,next:voxNext,text:voxText},sc:SC,")

# ---------------------------------------------------------------- lesson seventeen, and the closing line
rep('data-trk="cues">Watch the two cues through one lap</button></li>\n</ol>',
    'data-trk="cues">Watch the two cues through one lap</button></li>\n'
    '<li><h3>Her telling, heard</h3><p><b>Hear</b> Press Voice, on the film. Each line of her story is said aloud as it becomes the line now. A line that comes again is not said again. At Auto pace the film waits for her to end a line before the next new line comes.</p>'
    '<p><b>On the surface</b> The script is seen and her message is heard. The caption above the web tells what she does; her voice tells it as I. Both tell the one sequence, and her voice adds nothing to it. The voice is the device&rsquo;s own: British English and a woman&rsquo;s where the device has one, and other-than that where it has none.</p>'
    '<button type="button" data-t="0.5" data-play="1" data-vox="1">Hear her from the first line</button></li>\n</ol>')
rep("The last seven are observings, of the drawing, of the rows, of the nows, of the strings, of the six, of her three moves and of the two cues, and no reports.",
    "The seven before the last are observings, of the drawing, of the rows, of the nows, of the strings, of the six, of her three moves and of the two cues, and no reports. The last is a way of telling, and no report.")

# ---------------------------------------------------------------- sources
a = re.search(r'<dt>Her story</dt><dd>.*?</dd>', s, flags=re.S).group(0)
rep(a, a + "\n<dt>Her voice</dt><dd>With Voice on, each line of her story is said aloud as it becomes the line now, once in a telling: a line that comes again is not said again, and a jump in the film opens the telling anew. "
    "The script is seen and her message is heard: the caption tells what she does, and her voice tells it as I. "
    "The voice is the device&rsquo;s own, British English and a woman&rsquo;s where the device has one, and other-than that where it has none; the chip&rsquo;s note names the voice in use. With no voice on the device, the chip says none here. "
    "At Auto pace the film waits for her to end a line before the next new line comes. Her voice adds nothing her story does not say, and it is not a report of what a spider thinks.</dd>")
rep("The sixteenth draws two cues of each tie; see Two cues at each tie.", "The sixteenth draws two cues of each tie; see Two cues at each tie. The seventeenth is heard: her story, said aloud; see Her voice.")

# ---------------------------------------------------------------- the Script view: not in line, as the lesson says
rep("mark(296,'On the coil, 414 is in line with this, 118 steps on.');mark(414,'On the coil, this is in line with 296, 118 steps back.');",
    "mark(296,'On the coil, 414 is nearest to being in line with this, 118 steps on, and is not in line.');mark(414,'On the coil, this is nearest to being in line with 296, 118 steps back, and is not in line.');")

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters')
