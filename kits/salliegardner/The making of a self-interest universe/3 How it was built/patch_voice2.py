#!/usr/bin/env python3
"""v21: her phrases float free. The film no longer waits for her voice, and her phrases are not set to the film's pace.
  - each new line of her story is said whole, after a beat of watching, with an empty between before the next phrase;
  - where the film runs ahead she is behind it and the between stays; she is with the film again in the next long stretch of her work;
  - with the film at its end she says what waits; at a pace faster than her telling the phrases waiting longest are let go (four may wait);
  - eight lines of her story that ran on into each other with dots now stand each by itself.
Built on the v20 page: with Voice off the film is as before, but for those eight lines in her story box."""
import re, html, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/orbweb_test/index_v20_backup.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()
WAS_NOW = []


def rep(a, b, n=1, where=None):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)
    if where:
        WAS_NOW.append((where, a, b))


# ---------------------------------------------------------------- the film does not wait; her phrases wait their turn, each with its between
rep("/* Her voice, off until asked for. With Voice on, each line of her story is said aloud as it becomes the line now, once in a telling: a line that comes again is\n"
    "   not said again, and a jump in the film opens the telling anew. The voice is the device's own (the Web Speech API): British English and a woman's where the\n"
    "   device has one. At Auto pace the film waits for her to end a line before the next new line comes. */",
    "/* Her voice, off until asked for. With Voice on, each line of her story is said aloud after it becomes the line now, once in a telling: a line that comes again\n"
    "   is not said again, and a jump in the film opens the telling anew. The voice is the device's own (the Web Speech API): British English and a woman's where\n"
    "   the device has one. The film does not wait for her and her phrases are not set to its pace: each is said whole, after a beat of watching (VOX.BEAT), with an\n"
    "   empty between before the next (VOX.GAP). Where the film runs ahead she is behind it and the between stays; she is with it again in the next long stretch of\n"
    "   her work. With the film at its end she says what waits. At a pace faster than her telling the phrases waiting longest are let go: VOX.MAX may wait. */")
rep("on:false,v:null,said:new Set(),u:null,busy:false,t0:0,until:0,row:-1};", "on:false,v:null,said:new Set(),q:[],u:null,busy:false,t0:0,until:0,free:0,row:-1,GAP:1200,BEAT:600,MAX:4};")
rep("u.onend=u.onerror=()=>{if(VOX.u===u){VOX.busy=false;VOX.u=null}};", "u.onend=u.onerror=()=>{if(VOX.u===u){VOX.busy=false;VOX.u=null;VOX.free=performance.now()+VOX.GAP}};")
a = s[s.index("function voxNext(t){"):s.index("function voxOn(v,quiet){")]
b = ("function voxTick(){if(!VOX.on)return;const n=performance.now();\n"
     "  if(VOX.busy){const S=speechSynthesis;if(n>VOX.until||(n>VOX.t0+700&&!S.speaking&&!S.pending)){VOX.busy=false;VOX.u=null;VOX.free=n+VOX.GAP}}      // a device that does not say when a line has ended\n"
     "  const i=sim.capIx(st.t);\n"
     "  if(i!==VOX.row){VOX.row=i;const txt=stRows[i].textContent;      // a new line now: it waits its turn, and at least a beat\n"
     "    if(st.playing&&!VOX.said.has(txt)){VOX.said.add(txt);VOX.q.push(i);if(VOX.q.length>VOX.MAX)VOX.q.shift();VOX.free=Math.max(VOX.free,n+VOX.BEAT)}}\n"
     "  if(!VOX.busy&&VOX.q.length&&n>=VOX.free&&(st.playing||st.t>=sim.T-1e-6))voxSay(VOX.q.shift())}      // one phrase at a time, the between kept; with the film held she holds too\n"
     "function voxSeek(){if(!VOX||!VOX.on)return;VOX.said.clear();VOX.q.length=0;VOX.row=-1;VOX.free=0;if(VOX.busy){speechSynthesis.cancel();VOX.busy=false;VOX.u=null}}\n")
s = s.replace(a, b)
rep("  VOX.on=!!v;voxLab();if(!VOX.on){speechSynthesis.cancel();VOX.busy=false;VOX.u=null;return}\n  VOX.said.clear();VOX.row=-1;",
    "  VOX.on=!!v;voxLab();VOX.q.length=0;VOX.free=0;if(!VOX.on){speechSynthesis.cancel();VOX.busy=false;VOX.u=null;return}\n  VOX.said.clear();VOX.row=-1;")
rep("      // from a lesson's button: her line comes with the film's next moment", "      // from a lesson's button: her first phrase comes a beat after the film opens there")
a = s[s.index("    if(VOX.on&&VOX.busy&&st.speed==='auto'){const tn=voxNext(st.t);"):s.index("    st.t+=dtw*r;")]
s = s.replace(a, "")
rep("  if(st.playing){let r=st.speed==='auto'?sim.autoRate(st.t):+st.speed;const t0=st.t;\n    st.t+=dtw*r;", "  if(st.playing){const r=st.speed==='auto'?sim.autoRate(st.t):+st.speed,t0=st.t;st.t+=dtw*r;")
rep("vox:{S:VOX,on:voxOn,pick:voxPick,rank:voxRank,next:voxNext,text:voxText}", "vox:{S:VOX,on:voxOn,pick:voxPick,rank:voxRank,text:voxText}")
assert 'voxNext' not in s

# ---------------------------------------------------------------- her story: eight lines that ran on into each other now stand each by itself
rep('"From the fork I drop to the twig below…"', '"From the fork I drop to the twig below."', 1, 'Her story')
rep('"…and pull tight: a Y. Its fork is my hub."', '"I pull it tight: a Y. Its fork is my hub."', 1, 'Her story')
rep('"Two more lines out the long way, each a thread…"', '"Two more lines go out the long way, each as one thread."', 1, 'Her story')
rep('"…reeled up as I walk back, a new thread behind me."', '"Walking back, I reel that thread up and lay a new one behind me."', 1, 'Her story')
rep('"A rim thread: I tie on far out on one radius…"', '"A rim thread: I tie on far out on one radius."', 1, 'Her story')
rep('"…through my hub, out the next radius, pulled tight."', '"I carry it through my hub and out the next radius, and pull it tight."', 1, 'Her story')
rep('"I end before the hub, and lay its tangled centre anew…"', '"I end before the hub, and lay its tangled centre anew."', 1, 'Her story')
rep('"…and I am head down, feet on the radii, waiting."', '"I am head down, feet on the radii, waiting."', 1, 'Her story')

# ---------------------------------------------------------------- lesson seventeen and Sources
rep("<p><b>Hear</b> Press Voice, on the film. Each line of her story is said aloud as it becomes the line now. A line that comes again is not said again. At Auto pace the film waits for her to end a line before the next new line comes.</p>",
    "<p><b>Hear</b> Press Voice, on the film. Each line of her story is said aloud after it becomes the line now: whole, with an empty between before the next. A line that comes again is not said again. The film does not wait for her and she does not hurry. Where the film runs ahead she is behind it, and she is with it again in the next long stretch of her work.</p>",
    1, 'Lesson 17')
rep("The caption above the web tells what she does; her voice tells it as I. Both tell the one sequence, and her voice adds nothing to it.",
    "The caption above the web tells what she does; her voice tells it as I, after the watching. Each phrase stands by itself, free of the one before and the one next. Both tell the one sequence, and her voice adds nothing to it.",
    1, 'Lesson 17')
rep("With Voice on, each line of her story is said aloud as it becomes the line now, once in a telling: a line that comes again is not said again, and a jump in the film opens the telling anew. ",
    "With Voice on, each line of her story is said aloud after it becomes the line now, once in a telling: a line that comes again is not said again, and a jump in the film opens the telling anew. ")
rep("At Auto pace the film waits for her to end a line before the next new line comes. Her voice adds nothing her story does not say, and it is not a report of what a spider thinks.</dd>",
    "The film does not wait for her, and her phrases are not set to its pace. Each is said whole, after a beat of watching, with an empty between before the next. Where the film runs ahead she is behind it and the between stays; she is with the film again in the next long stretch of the spider&rsquo;s work, and with the film at its end she says what waits. "
    "By the page&rsquo;s clock the between is at least 1.2 seconds and the beat 0.6 of a second. At a pace faster than her telling the phrases waiting longest are let go: four may wait. "
    "Her voice adds nothing her story does not say, and it is not a report of what a spider thinks.</dd>")

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters;', len(WAS_NOW), 'was-and-now pairs')
