#!/usr/bin/env python3
# v26: her introduction and closing; the title set in a box and the caption shown only where her story is hidden; the film opens with each setting on, held until Begin.
# usage: patch_open.py <v25 file> <out file> <was/now json> <stage label min-width px, at 14 px type> <the same at 13 px type>
import sys, re, json
s = open(sys.argv[1], encoding='utf-8').read(); pairs = []
def rep(old, new, where=None, n=1):
    global s
    c = s.count(old); assert c == n, (c, old[:90]); s = s.replace(old, new)
    if where: pairs.append([where, old, new])
INTRO = ["I am a garden cross spider with natural intelligence.", "Today, the Natural Intelligence Living Expedition is sharing my method of webbing an intelligent food aiming surface."]
CLOSE = ["I hope explaining my journey today has been helpful.", "I am an ordinary garden spider and all of us know how to do what I showed you today.", "I wonder why this amazes humans?"]
# ---- the header: title and subtitle in a box, centred; the caption only where her story is hidden
NOHEAD = len(sys.argv) > 6 and sys.argv[6] == 'nohead'      # for tests alone: this version with the header of the version before, so that each other thing can be held against that version
if not NOHEAD:
    m = re.search(r'<header>.*?<p id="cap">', s, re.S); assert m
    h1 = re.search(r'<h1>.*?</h1>', m.group(0), re.S).group(0); stg = re.search(r'<div id="stg">.*?</div>', m.group(0), re.S).group(0); sub = re.search(r'<p id="sub">.*?</p>', m.group(0), re.S).group(0)
    src = re.search(r'<div id="src">.*?</span></div>', m.group(0), re.S).group(0)
    s = s.replace(m.group(0), f'<header>\n  <div id="tbox">{h1}{sub}</div>\n  {stg}\n  {src}\n  <p id="cap">')
    # under 1040 px: the title box, then the stage and the cohering line as one centred pair, then (her story hidden) the caption, centred.
    # from 1040 px: the title box in the middle with air at each side, the stage at the left and the cohering line at the right; the caption (her story hidden) under them, centred.
    rep("header{padding:12px max(16px,3vw) 6px;display:grid;gap:4px}", "header{padding:10px max(16px,3vw) 6px;display:grid;grid-template-columns:auto auto;justify-content:center;align-items:baseline;gap:6px 18px}\n#tbox{grid-column:1/-1;justify-self:center;display:grid;gap:5px;justify-items:center;text-align:center;padding:11px 28px 12px;border:1px solid rgba(233,239,233,.17);border-radius:14px;background:rgba(233,239,233,.035);max-width:100%}")
    rep("#sub{margin:0;font:500 15px/1.3 Inter,system-ui,sans-serif;color:var(--ink)}", "#sub{margin:0;font:500 16px/1.3 Inter,system-ui,sans-serif;color:var(--ink)}")
    rep(".top{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 18px}", "")
    rep("h1{font:600 clamp(24px,3.4vw,34px)/1.05 Spectral,Georgia,serif;margin:0}", "h1{font:600 clamp(26px,3.8vw,40px)/1.05 Spectral,Georgia,serif;margin:0}")
    rep("#stg{font-size:14px;font-weight:600;color:var(--dim);display:flex;align-items:center;gap:8px}", "#stg{font-size:14px;font-weight:600;color:var(--dim);display:flex;align-items:center;gap:8px;justify-self:end;justify-content:flex-end;white-space:nowrap;min-width:__STG__px}")
    rep("#src{margin-left:auto;font-size:13px;color:var(--dim)}", "#src{font-size:13px;color:var(--dim);justify-self:start}")
    rep("#cap{font:500 17px/1.32 Spectral,Georgia,serif;margin:0;min-height:2.64em;max-width:74ch}", "#cap{font:500 17px/1.32 Spectral,Georgia,serif;margin:0;min-height:__CAPMID__em;max-width:74ch;display:none;grid-column:1/-1;justify-self:center;text-align:center}header.cap #cap{display:block}")
    rep("@media(max-width:520px){#cap{min-height:3.96em;font-size:16px}#src{margin-left:0;flex-basis:100%}}",
        "@media(min-width:1040px){header{grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);justify-content:stretch;align-items:center;gap:6px 26px}#tbox{grid-column:2}"
        "#stg{grid-column:1;grid-row:1;justify-self:start;justify-content:flex-start;min-width:0}#src{grid-column:3;grid-row:1;justify-self:end;text-align:right;max-width:40ch}}\n"
        "@media(max-width:699px){header{display:block;text-align:center;padding-top:8px;font-size:13px;line-height:1.3}#tbox{width:fit-content;margin:0 auto 4px;padding:7px 14px 8px;gap:3px}"
        "#stg{display:inline-flex;font-size:13px;min-width:__STGN__px;margin-right:12px}#src{display:inline}#prov{text-align:left}#cap{margin:4px auto 0}}\n"
        "@media(max-width:520px){#cap{min-height:3.96em;font-size:16px}#tbox{padding:7px 10px 8px}h1{font-size:clamp(20px,5.6vw,24px)}#sub{font-size:15px}}")
rep("const stOn=v=>{st.story=v;$('sty').hidden=!v;$('styo').hidden=v;", "const stOn=v=>{st.story=v;$('sty').hidden=!v;$('styo').hidden=v;document.querySelector('header').classList.toggle('cap',!v);")      # the caption stands above the web only where her story is hidden
# ---- the opening: each setting on, held until Begin; ?plain opens as before
rep("const st={t:0,playing:true,", "const PLAIN=/[?&]plain\\b/.test(location.search);      // with ?plain in the address the film opens as before its 26th version: running, with Sound, Strings, Voice and Six on the web off\nconst ARM={snd:false,vox:false,begin:false};      // Sound and her voice, on and waiting for the first press; Begin, shown until that press\nconst st={t:0,playing:true,")
rep("$('play').onclick=()=>{if(over())setView('web');if(!st.playing&&st.t>=sim.T-.01)st.t=0;st.playing=!st.playing;dirty=true;sndHush()};",
    "$('play').onclick=()=>{const go=!st.playing;if(over())setView('web');if(go&&st.t>=sim.T-.01){st.t=0;if(!ARM.vox)voxSeek()}if(go)armFire();st.playing=go;dirty=true;sndHush()};")
rep("$('rst').onclick=()=>{if(over())setView('web');st.t=0;st.playing=true;dirty=true};", "$('rst').onclick=()=>{const w=ARM.vox;if(over())setView('web');st.t=0;st.playing=true;dirty=true;armFire();if(!w)voxSeek()};")
# a chip that shows as on and waits: a press on Sound moves it on to ringing, a press on Voice turns her voice off
rep("$('snd').onclick=()=>sndSet(SND.on?(SND.hold?0:2):1);sndLab();", "$('snd').onclick=()=>{if(ARM.snd){ARM.snd=false;sndSet(2)}else sndSet(SND.on?(SND.hold?0:2):1)};sndLab();")
rep("$('vox').onclick=()=>voxOn(!VOX.on);", "$('vox').onclick=()=>{if(ARM.vox){ARM.vox=false;voxLab()}else voxOn(!VOX.on)};")
rep("seek(+b.dataset.t);st.playing=!!b.dataset.play;dirty=true};", "seek(+b.dataset.t);st.playing=!!b.dataset.play;dirty=true;armFire()};")
rep("b.onclick=()=>{setView('web');seek(f.t);st.playing=true};board.appendChild(b)", "b.onclick=()=>{setView('web');seek(f.t);st.playing=true;armFire()};board.appendChild(b)")
rep("function setView(v){st.view=v;", "function setView(v){st.view=v;beginLab();")
rep("nbOn(!st.nowbox);nbOn(innerWidth>=700);", "nbOn(!st.nowbox);nbOn(innerWidth>=(PLAIN?700:520));")
rep("$('styo').onclick=()=>stOn(true);stOn(innerWidth>=700);", "$('styo').onclick=()=>stOn(true);stOn(innerWidth>=(PLAIN?700:520));")
rep("document.querySelector('header').classList.toggle('cap',!v);", "document.querySelector('header').classList.toggle('cap',!v);$('begin').classList.toggle('st',v);")
# what a page open through an update restores: a snapshot of this version or later; an earlier one opens anew
rep("const start=d=>{\n  if(d&&typeof d.t==='number'){", "const start=d=>{\n  if(d&&typeof d.t==='number'&&(PLAIN||d.v>=26)){")
rep("if(d.view)setView(d.view)}\n  else if(matchMedia('(prefers-reduced-motion:reduce)').matches){st.t=sim.tGhost;st.playing=false}",
    "if(d.view)setView(d.view);if(d.arm&&!PLAIN){st.playing=false;ARM.snd=ARM.vox=ARM.begin=true;sndLab();voxLab();beginLab()}}\n  else{if(matchMedia('(prefers-reduced-motion:reduce)').matches){st.t=sim.tGhost;st.playing=false}if(!PLAIN)openAll()}")
rep("playing:st.playing,nowbox:st.nowbox,story:st.story,strings:st.strings,six:st.six,pick:TG.pick}))", "playing:st.playing,nowbox:st.nowbox,story:st.story,strings:st.strings,six:st.six,pick:TG.pick,v:26,arm:ARM.begin}))")
a = "if(hot&&hot.ready)hot.ready(start);else start(hot&&hot.data);"
rep(a, a + "\n$('begin').onclick=()=>{armFire();if(over())setView('web');st.playing=true;dirty=true};")
rep("const SND={on:false,", """/* The opening. Each setting is on, and the film is held at its first moment until Begin: a browser lets sound start only with a press. Begin, Play, Restart,
   a lesson's button or a storyboard picture lets Sound and her voice start; until then their chips show them as on. */
function beginLab(){$('begin').hidden=!ARM.begin||over()}
function openAll(){sgOn(true);sixOn(true);st.playing=false;ARM.snd=ARM.vox=ARM.begin=true;sndLab();voxLab();beginLab();dirty=true}
function armFire(){ARM.begin=false;beginLab();if(ARM.snd){ARM.snd=false;if(!SND.on)sndSet(1);sndLab()}if(ARM.vox){ARM.vox=false;if(!VOX.on)voxOn(true);voxLab()}}
const SND={on:false,""")
m = re.search(r'<section id="sty"', s); assert m and s.count('<section id="sty"') == 1
s = s.replace('<section id="sty"', '<button id="begin" type="button" title="Start the film, with its sound and her voice" hidden>Begin</button>\n  <section id="sty"')
rep("#vox[hidden]{display:none}", "#vox[hidden]{display:none}\n#begin{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:6;min-height:56px;padding:0 34px;border:0;border-radius:28px;font:600 19px/1 Inter,system-ui,sans-serif;background:var(--ink);color:var(--bg);box-shadow:0 6px 28px rgba(0,0,0,.5);cursor:pointer}#begin[hidden]{display:none}\n@media(max-width:699px){#begin.st{left:max(76px,26%)}}")
rep("b.setAttribute('aria-pressed',SND.on);b.textContent=SND.on?(SND.hold?'Sound: ringing':'Sound: stitches'):'Sound';", "b.setAttribute('aria-pressed',SND.on||ARM.snd);b.textContent=SND.on?(SND.hold?'Sound: ringing':'Sound: stitches'):ARM.snd?'Sound: stitches':'Sound';")
rep("'Each stitch sounds its row. Press for the ringing setting'):'Sound is off. Press for a row at each stitch, and again for ringing strings'};", "'Each stitch sounds its row. Press for the ringing setting'):ARM.snd?'Sound starts with the film: each stitch sounds its row. Press for the ringing setting':'Sound is off. Press for a row at each stitch, and again for ringing strings'};")
rep("b.setAttribute('aria-pressed',VOX.on);b.title='Her story, told aloud in passages. Voice: '", "b.setAttribute('aria-pressed',VOX.on||ARM.vox);b.title='Her story, told aloud in passages. Voice: '")
# ---- her introduction and her closing
rep("var VOX={can:true,keep:true,told:false,", "const SAY={i:" + json.dumps([['i%d' % i, t] for i, t in enumerate(INTRO)], ensure_ascii=False) + ",c:" + json.dumps([['c%d' % i, t] for i, t in enumerate(CLOSE)], ensure_ascii=False) + "};      // her introduction, said at the film's first line, and her closing, said after its end: the partner's words\nvar VOX={can:true,keep:true,told:false,led:false,lead:false,closed:false,last:0,")
rep("function voxEnd(){const n=performance.now();VOX.busy=false;VOX.u=null;VOX.dev=false;if(VOX.q.length)VOX.pend={it:VOX.q.shift(),at:n+260};else VOX.nx=n+VOX.BR}",
    "function voxEnd(){const n=performance.now();VOX.busy=false;VOX.u=null;VOX.dev=false;VOX.last=n;if(VOX.q.length)VOX.pend={it:VOX.q.shift(),at:n+(VOX.P?260:520)};else{VOX.nx=n+VOX.BR;if(!VOX.P)VOX.free=Math.max(VOX.free,n+1500)}}\n"
    "// her introduction or her closing: sentences of their own, outside her passages\n"
    "function voxExtra(list,kind,atOnce){VOX.q=list.map(x=>({id:x[0],txt:x[1]}));VOX.log.push([kind,-1,list.map(x=>x[1]).join(' '),VOX.q.length,-1,performance.now(),VOX.q.map(x=>x.id).join(' ')]);const it=VOX.q.shift();if(atOnce)voxSay(it,1);else VOX.pend={it,at:performance.now()}}")
rep("if(!P.ns){k=VOX.ptr;kind='s0'}", "if(!P.ns&&VOX.ptr>=0){k=VOX.ptr;kind='s0'}")
rep("if(C.length&&P.ns<VOX.CAP){k=C[Math.max(0,C.length-(VOX.CAP-P.ns))];kind='s'}else P.ph=1}", "if(C.length&&P.ns<VOX.CAP){k=C[Math.max(0,C.length-(VOX.CAP-P.ns))];kind=P.ns||VOX.ptr<0?'s':'s0'}else P.ph=1}")      # her first passage after her introduction has no passage before it: it opens without Then
rep("""  if(n<VOX.free||n<VOX.rowAt+VOX.BEAT||!(st.playing||end))return;      // the between is kept; with the film held she holds too
  if(VOX.n&&!(j>VOX.ptr&&voxNew(j,end)))return;      // some journey between her passages: it has passed her prior ending, and brings a new thing
  VOX.P={ph:VOX.n?0:1,ns:0,na:0};VOX.n++;voxNext(j,end)}""",
"""  const more=j>VOX.ptr&&voxNew(j,end);
  if(end&&VOX.n&&!more&&!VOX.closed&&n>=VOX.last+2500){VOX.closed=true;voxExtra(SAY.c,'c');return}      // after the film's end, her telling done, her closing
  if(n<VOX.free||n<VOX.rowAt+VOX.BEAT||!(st.playing||end))return;      // the between is kept; with the film held she holds too
  if(!VOX.n&&!VOX.led&&st.t<3&&!end){VOX.led=VOX.lead=true;voxExtra(SAY.i,'i');return}      // at the film's first line she first says who she is
  if(VOX.n&&!more)return;      // some journey between her passages: it has passed her prior ending, and brings a new thing
  VOX.P={ph:VOX.n||VOX.lead?0:1,ns:0,na:0};VOX.lead=false;VOX.n++;voxNext(j,end)}""")
rep("function voxReset(){VOX.key.clear();VOX.tl.clear();VOX.q.length=0;VOX.ptr=-1;VOX.n=0;VOX.P=null;VOX.pend=null;VOX.free=0;VOX.nx=0;VOX.row=-1}", "function voxReset(){VOX.key.clear();VOX.tl.clear();VOX.q.length=0;VOX.ptr=-1;VOX.n=0;VOX.P=null;VOX.pend=null;VOX.free=0;VOX.nx=0;VOX.row=-1;VOX.led=VOX.lead=VOX.closed=false}")
rep("  else{VOX.P={ph:1,ns:0,na:0};VOX.n=1;voxNext(j,st.t>=sim.T-1e-6);if(VOX.pend){const p=VOX.pend;VOX.pend=null;voxSay(p.it,1)}}}      // from the chip: what she does now, at once, then her two next thens",
    "  else if(st.t<3){VOX.led=VOX.lead=true;voxExtra(SAY.i,'i',1)}      // at the film's first line: who she is, at once\n"
    "  else{VOX.P={ph:1,ns:0,na:0};VOX.n=1;voxNext(j,st.t>=sim.T-1e-6);if(VOX.pend){const p=VOX.pend;VOX.pend=null;voxSay(p.it,1)}}}      // from the chip: what she does now, at once, then her two next thens")
m = re.search(r"function voxWarm\(j\)\{.*?\n.*?\n", s); assert m
s = s.replace(m.group(0), "function voxWarm(j){if(!VOX.rec||!window.fetch)return;const ids=(st.t<3?['i0','i1']:[]).concat(j>=VU.length-3?['c0','c1','c2']:[]);for(let x=Math.max(0,j-1);x<Math.min(VU.length,j+4);x++){for(const k of['s0','s','n','a1','a2'])ids.push(VU[x].q+'_'+k);if(VU[x].tail)ids.push(VU[x].q+'_t')}\n"
    "  for(const id of ids)if(!VOX.got.has(id)){VOX.got.add(id);fetch(VOX.DIR+id+'.mp3').then(r=>r.ok?r.blob():null).then(b=>{if(b)VOX.blob.set(id,URL.createObjectURL(b))}).catch(()=>{})}}\n")
rep("cut:voxCut,rec:VREC,warm:voxWarm}", "cut:voxCut,rec:VREC,warm:voxWarm,say:SAY,arm:ARM,plain:PLAIN}")
# ---- the words
rep("The film does not wait for her and she does not hurry.</p>", "The film does not wait for her and she does not hurry. At the film&rsquo;s first line she first says who she is, and after its end she says her closing.</p>", 'Lesson 17, Her telling, heard')
rep("The script is seen and her message is heard: the caption above the web tells what she does, and her voice tells it as I.", "The script is seen and her message is heard: her lines stand in her story box, and her voice tells them. Where her story box is hidden, the caption stands above the web.", 'Lesson 17, Her telling, heard')
rep("With the film held she ends her passage and holds; with the film at its end she tells what is left, with no nexts. ",
    "With the film held she ends her passage and holds; with the film at its end she tells what is left, with no nexts. With the film at its first line she first says her introduction; after the film&rsquo;s end, her telling done, she says her closing. Her first passage after her introduction opens without Then: no passage is before it. Both her introduction and her closing are the partner&rsquo;s words. "
    "Her introduction: &ldquo;" + ' '.join(INTRO) + "&rdquo; Her closing: &ldquo;" + ' '.join(CLOSE) + "&rdquo; ", 'Sources, Her voice')
old = "its 25th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it; its words, its lessons and its sound are as in the 23rd, but for the lines on her telling and her voice, and for one word of the thirteenth lesson; her recorded voice and its score are this version&rsquo;s."
new = "its 26th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it. This version&rsquo;s are: its title and subtitle set in a box, her introduction and her closing, and its opening with each setting on."
rep(old, new, 'Sources, Which film this is')
m = re.search(r"A reader who speaks of the film says which version was read\.</dd>", s); assert m and s.count(m.group(0)) == 1
OPEN = "The film opens held at its first moment, with each setting on: Sound, Strings, Voice, Move names, the now box, Six on the web and her story. In a window narrower than 520 px her story and the now box open closed, for the film&rsquo;s room. A browser lets sound start only with a press, so Sound and her voice wait for Begin, Play, Restart, a lesson&rsquo;s button or a storyboard picture; until then their chips show them as on. A press on the Voice chip in that wait turns her voice off, and a press on the Sound chip moves it on to ringing. The caption stands above the web only where her story box is hidden. A page open through an update from an earlier version opens anew. With ?plain added to its address the film opens as before this version: running, with Sound, Strings, Voice and Six on the web off, and with her story and the now box open from 700 px."
s = s.replace(m.group(0), m.group(0) + "\n<dt>How the film opens</dt><dd>" + OPEN + "</dd>")
pairs.append(['Sources, How the film opens', '(none)', OPEN.replace('&rsquo;', '\u2019')])
s = s.replace('__STG__', sys.argv[4]).replace('__STGN__', sys.argv[5]).replace('__CAPMID__', '2.64')
open(sys.argv[2], 'w', encoding='utf-8').write(s); json.dump(pairs, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('written', sys.argv[2], len(s), 'chars;', len(pairs), 'was/now pairs')
