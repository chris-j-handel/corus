#!/usr/bin/env python3
"""The film's 28th version from its 27th: Exhibit ONE's resolver written into the page, executing on her eight legs; what the film is and is not, said."""
import sys, re
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
E = '/home/claude/orbweb_build/e8/'
port, engine, figure = (open(E + f, encoding='utf-8').read() for f in ('resolver_port.js', 'engine.js', 'figure.js'))
def once(old, new, what):
    global t
    n = t.count(old)
    assert n == 1, f'{what}: found {n} times'
    t = t.replace(old, new)

# 1. the resolver, and the eight selves, before her drawn legs
once("function plant(g,L){", port + engine + "function plant(g,L){", 'plant')
# 2. her drawn legs read which legs step together from the executing
once("    const hx=P.x+c*L[0]-s*L[1],hy=P.y+s*L[0]+c*L[1],q=P.g/STR+L[6],k=Math.floor(q),f=q-k;\n"
     "    let F=plant((k+.5-L[6])*STR,L);\n"
     "    if(f<.3){const F0=plant((k-.5-L[6])*STR,L),u=ease(f/.3);F=[F0[0]+(F[0]-F0[0])*u,F0[1]+(F[1]-F0[1])*u]}\n",
     "    const hx=P.x+c*L[0]-s*L[1],hy=P.y+s*L[0]+c*L[1],E=E8.phiAt(i,t);      // which legs step together is read from the eight selves; before the 28th version it was L[6], written in by hand\n"
     "    const foot=ph=>{const q=P.g/STR+ph,k=Math.floor(q),f=q-k;let F=plant((k+.5-ph)*STR,L);\n"
     "      if(f<.3){const F0=plant((k-.5-ph)*STR,L),u=ease(f/.3);F=[F0[0]+(F[0]-F0[0])*u,F0[1]+(F[1]-F0[1])*u]}return F};\n"
     "    let F=foot(E.v);if(E.was!=null){const F0=foot(E.was);F=[F0[0]+(F[0]-F0[0])*E.u,F0[1]+(F[1]-F0[1])*E.u]}\n", 'spiderGeom')
# 3. the small picture is brought up to date with the now box
once("else if(CK)moveLab(0);nbUpdate(t,G.P)}", "else if(CK)moveLab(0);nbUpdate(t,G.P);e8Update(t)}", 'nbUpdate call')
# 4. the two pictures' own code
once("/* lesson ten: this film's own web lifted onto a tube", figure + "/* lesson ten: this film's own web lifted onto a tube", 'lesson ten')
# 5. the test hook
once("window.__web={", "window.__web={e8:E8,res:{_1_now_existing,_9_next_co_discovering,_17_next_existing},", 'hook')

# 6. styles
once(".nbk{color:var(--dim)}.nbk .pk{color:var(--prime)}\n",
     ".nbk{color:var(--dim)}.nbk .pk{color:var(--prime)}\n"
     "/* her eight legs as eight selves: a small picture in the now box, and a figure in the eighteenth lesson */\n"
     "#e8{display:grid;grid-template-columns:96px minmax(0,1fr);gap:10px;align-items:center;border-top:1px solid var(--line);padding-top:6px}\n"
     "#e8v{width:96px;height:76px;display:block}#e8 h3{font:500 13px/1.3 Inter,system-ui,sans-serif;color:var(--dim);margin:0 0 2px}#e8s{min-height:2.7em}\n"
     "#e8v .bd{fill:#2a3b33;stroke:var(--dim);stroke-width:1}#e8v line{stroke:var(--dim);stroke-width:1.2}#e8v circle{stroke-width:1.5}\n"
     "#e8v .p{fill:var(--acc);stroke:var(--acc)}#e8v .m{fill:#0c1411;stroke:var(--ink)}#e8v .z{fill:none;stroke:var(--dim)}\n"
     "#e8f{margin:8px 0 4px;display:grid;gap:8px;max-width:440px}\n"
     "#e8g{display:grid;grid-template-columns:48px 72px 48px;grid-template-rows:repeat(4,48px);gap:8px 14px;justify-content:start;align-items:center}\n"
     "#less li #e8g button{width:48px;height:48px;border-radius:50%;padding:0;margin:0;font:600 20px/1 Inter,system-ui,sans-serif;display:grid;place-items:center;justify-self:center}\n"
     "#e8g button.p{background:var(--acc);border-color:var(--acc);color:#0c1411}#e8g button.m{background:#0c1411;border-color:var(--ink);color:var(--ink)}\n"
     "#e8g button.z{background:none;border-color:var(--dim);border-style:dashed;color:var(--dim)}#e8g button.q{box-shadow:0 0 0 3px var(--stk)}\n"
     "#e8g i{grid-column:2;grid-row:1/span 4;justify-self:center;width:46px;height:168px;border-radius:50%;background:#2a3b33;border:1px solid var(--dim)}\n"
     "#e8fs{min-height:3em}#e8fl{margin:0;min-height:8.7em;font:500 14px/1.45 ui-monospace,Menlo,Consolas,monospace;color:var(--dim);white-space:pre;overflow:auto}\n"
     ".e8b{display:flex;flex-wrap:wrap;gap:8px}#less li .e8b button{margin-top:0}#e8f figcaption{font-size:13px;line-height:1.4;color:var(--dim)}\n", 'styles')
once("#nbd,#nb .nbk,#nbw,#nbch{display:none}", "#nbd,#nb .nbk,#nbw,#nbch,#e8{display:none}", 'narrow now box')

# 7. the small picture, in the now box
once('  <p id="nbmsg">',
     '  <div id="e8"><svg id="e8v" viewBox="0 0 96 76" role="img" aria-label="Her eight legs as eight selves, front at the top. A bright mark is a leg sharing plus, a dark mark a leg sharing minus, and a small ring a leg at rest, sharing nought.">'
     '<ellipse class="bd" cx="48" cy="30" rx="8" ry="10"/><ellipse class="bd" cx="48" cy="52" rx="11" ry="14"/><g id="e8l"></g></svg>'
     '<div><h3>Her eight legs, eight selves</h3><p id="e8s"></p></div></div>\n'
     '  <p id="nbmsg">', 'now box')

once("These are rows of the sheet The 441 now boxes, laid beside the film; no study of spiders reports them. How a now has its number is under Sources.</p>",
     "These are rows of the sheet The 441 now boxes, laid beside the film; no study of spiders reports them. How a now has its number is under Sources. Her eight legs: Exhibit ONE&rsquo;s resolver, executing here, and how the film takes her legs is under Sources.</p>", 'now box note')

# 8. the eighteenth lesson, and the note that closes the lessons
lesson = ('<li><h3>Her eight legs, eight selves</h3>'
 '<p><b>Watch</b> In the now box of a wide window, the small picture of her eight legs; in a narrow one, the figure below. As she walks and spins, four marks are bright and four are dark, and each changes over with each half stride. Head down at the hub they are all alike: a turn, a rest, a turn, a rest. Then a fly touches the web. One leg parts from the others, the parting goes to its partner across and to the next leg along, and the eight are two sets again.</p>'
 '<p><b>What executes</b> Exhibit ONE&rsquo;s resolver, 1 to 17, is written into this page line for line, and it executes as the film plays, with nothing in store between moments but each leg&rsquo;s own prior. A mark shows a leg&rsquo;s sharing with that moment: +, &minus;, or 0 at rest. Her drawn legs step in the two sets the executing holds, read from it with each half stride.</p>'
 '<p><b>The film&rsquo;s own</b> The living file Natural Exploring has her eight legs as two sides across and four legs along each side. Taking them as Exhibit ONE&rsquo;s torus of selves, four along and two across, is this film&rsquo;s own. The film&rsquo;s own too: a moment with each half stride, the beat of the moments at the hub, one parity to the leg on a radius beside the fly, and the eight opened alike where she settles head down. Her path is no executing. Each step of it was worked out from observings before the film plays.</p>'
 '<p><b>Found, and not found</b> From rest, a parity parting from what a leg holds brings the eight to the same two sets: from each leg, each moment and both parities. A parity agreeing with it changes nothing. Nothing tried here brings the eight to rest together again. With the four legs of a side as a line, and with six legs, no one pattern comes.</p>'
 '<p><b>Not claimed</b> That a spider is these selves. Observers report two such sets of one kind of running spider, and no two whole sets of another: it is under Sources.</p>'
 '<button type="button" data-t="664.5" data-play="1">Watch her eight from rest</button>'
 '<figure id="e8f"><div id="e8g" role="group" aria-label="Her eight legs as eight selves, front at the top, her left on the left"><i></i></div><p id="e8fs" aria-live="polite"></p>'
 '<p class="e8b"><button type="button" id="e8fa">Open alike</button><button type="button" id="e8fb">Open as two sets</button><button type="button" id="e8fn">One moment on</button><button type="button" id="e8fh" aria-pressed="false">Hold</button></p>'
 '<pre id="e8fl" aria-label="The last moments: each leg&rsquo;s sharing, front to hind"></pre>'
 '<figcaption>Here the same three functions execute with your own openings and touches. Press a leg and one + reaches it with the next moment. Front legs are at the top.</figcaption></figure></li>\n')
once("</ol>\n<p>What spiders are reported to do is under Sources.", lesson + "</ol>\n<p>What spiders are reported to do is under Sources.", 'lesson 18')
once("The seven before the last are observings, of the drawing, of the rows, of the nows, of the strings, of the six, of her track by move and of the two cues, and no reports. The last is a way of telling, and no report.</p>",
     "The seven before the seventeenth are observings, of the drawing, of the rows, of the nows, of the strings, of the six, of her track by move and of the two cues, and no reports. The seventeenth is a way of telling, and no report. The eighteenth is the method executing on her eight legs, with what is the film&rsquo;s own said beside it.</p>", 'closing note')

# 9. Sources: which film this is; what it is and is not; the last group
i = t.index('<dt>Which film this is</dt><dd>'); j = t.index('</dd>', i)
t = t[:i] + ('<dt>Which film this is</dt><dd>Aiming a self-interest universe, its 28th version, of 29 December 2026 (UTC). Its rows, its drawing and its 441 nows are as in each version before it. '
  'This version has the method executing: Exhibit ONE&rsquo;s resolver is written into the page and executes on her eight legs, with a small picture of the eight in the now box and an eighteenth lesson. '
  'What the film is and is not stands next below. Her drawn legs are the same, picture for picture. A reader who speaks of the film says which version was read.</dd>\n'
  '<dt>What this film is, and is not</dt><dd>Three things are in this film, and each is said for what it is. Her spinning, step by step, is what observers of garden cross spiders report, laid as a field lays an animation: '
  'each step was worked out before the film plays, by rules and lengths this film chose. The living file Natural Illustrating, 8.3, has that as a field&rsquo;s animation, exact with its own subject. It is no executing of the method. '
  'The rows of the sheet The 441 now boxes are laid on her stitches in the order she makes them. That is a naming and no finding: whatever she does, each stitch has the row of its place in that order. '
  'The method, executing, is with her eight legs: Exhibit ONE&rsquo;s resolver, 1 to 17, as the eighteenth lesson and the last group here have it. '
  'Not claimed: that the method lays her path, that a stitch comes to its number by the method, or that a spider is these selves. '
  'Not yet with any living file: which of her movements in a stitch are a self&rsquo;s along and its across. In Natural Intelligence, 2.1, along is a self&rsquo;s own going on and across is sharing now with an other; '
  'where this film says along a radius and across to the next, those are directions on its drawing.') + t[j:]
group = ('<h3>Her eight legs, eight selves</h3>\n<dl>\n'
 '<dt>The resolver in this page</dt><dd>Exhibit ONE&rsquo;s code is three functions: 1-now-existing, 9-next-co-discovering and 17-next-existing. They are written into this page line for line in its own language, each name kept. '
 'One thing is written another way: a bi-coupling&rsquo;s pair, a self with 6, 10 or 9, is one string. Held against the exhibit&rsquo;s own code: 1,200 societies made by chance, of one to nine selves and one to four sharings, '
 '14,974 moments in all, and the same with each. Exhibit ONE&rsquo;s own table of a torus of selves comes again with the page&rsquo;s functions: 3 along and 5 across with 12 moments, 5 and 7 with 20, 3 and 13 with 13.</dd>\n'
 '<dt>Eight selves, and how the film takes them</dt><dd>Natural Exploring, 6.8: eight legs are two sides across and four legs along each side. Exhibit ONE: a torus of selves, each going along with 9 to the next along, the last to the first, '
 'and each sharing across with 10 to the next across. The film takes her eight legs as that torus, four along and two across, with one sharing. That taking is the film&rsquo;s own: no living file says it. '
 'The eight open as Exhibit ONE opens a torus: one self with prior &minus;, and parities inverting one to the next along and across.</dd>\n'
 '<dt>Two sets</dt><dd>With that opening, legs alike in parity are two sets: first and third of one side with second and fourth of the other. Each leg inverts with each moment and the executing keeps the two sets. '
 'One parity reaching one leg changes nothing there: each leg, both parities, two moments. Before this version her drawn legs stepped in these same two sets, written in by hand from the reports below. '
 'From this version the film reads them from the executing with each half stride. The drawing is the same, picture for picture.</dd>\n'
 '<dt>From rest to two sets</dt><dd>Opened alike, the eight go together: each shares a parity, then 0, then the other parity, then 0, and comes round in four moments. One parity reaching one leg once, held against each leg, '
 'four moments and both parities: 32 agree with what the leg holds and change nothing, and each of the 32 that part comes to the two sets above, with no leg at rest. '
 'The parting goes to the leg&rsquo;s partner across and to the next leg along, and on from those.</dd>\n'
 '<dt>The film&rsquo;s own, with the eight</dt><dd>A moment with each half stride of hers. Where she waits head down at the hub, a moment with the film&rsquo;s own beat, and no leg drawn stepping with it. '
 'The eight opened alike where she settles there, three times: nothing tried here brings them to rest together again, with one same parity reaching each leg with each moment, or one set, one side or the front pair. '
 'The fly: with each moment of a blow or a struggle drawn reaching the hub, one + to the leg whose foot lies nearest each of the two radii beside the fly. '
 'Her turning toward the fly is drawn from the reports. The executing gives which leg parts first, and no turning.</dd>\n'
 '<dt>What does not come whole</dt><dd>With the four legs of a side as a line, the last not going along to the first: of the 32 that part, 8 come to the two sets and 24 to other patterns. '
 'With six legs, three along each side: the parting comes to one of three patterns of two sets, and to no one pattern. '
 'With each tie of her web as a self and each thread as a bi-coupling, nothing whole came, and the film does not show it.</dd>\n'
 '<dt>What observers report of a spider&rsquo;s stepping</dt><dd>In tarantulas, legs opposite each other and legs next to each other along a side tend to step in antiphase, with much variation '
 '(<a href="https://doi.org/10.1242/jeb.47.1.133">Wilson 1967</a> <span class="nr">(not read in full)</span>). Running in two sets of four, one and then the other, is reported of a vagrant wolf spider at high speed and not of a burrowing one '
 '(<a href="https://doi.org/10.1242/jeb.92.1.305">Ward &amp; Humphreys 1981</a> <span class="nr">(not read in full)</span>), and of two fast-running funnel weavers '
 '(<a href="https://doi.org/10.1636/B10-45.1">Spagna, Valdivia &amp; Mohan 2011</a> <span class="nr">(not read in full)</span>). In the large hunting spider <i>Cupiennius salei</i> no two whole sets were found: '
 'partner legs of the first, third and fourth pairs stepped opposite each other, the second pair held to no pattern, and the front legs and the hind legs were loosely tied to each other '
 '(<a href="https://doi.org/10.1371/journal.pone.0065788">Weihmann 2013</a>). These are spiders running on the ground. Of a garden cross spider&rsquo;s stepping on her own web this film has read no report.</dd>\n'
 '<dt>What reaches her legs at the hub</dt><dd>In the golden orb weaver <i>Nephila clavipes</i>, with the web set trembling at one point, the vibration measured round the hub and at the spider&rsquo;s feet differed in strength from side to side, '
 'and that difference told the direction of the point (<a href="https://doi.org/10.1007/BF00192316">Landolfa &amp; Barth 1996</a> <span class="nr">(not read in full)</span>). '
 'The living file Natural Exploring, 6.8, has a <i>Cupiennius</i> spider turning toward the legs a vibration reaches first, or with larger amplitude. In this film one leg is given one parity and no strength: a parity has no size.</dd>\n'
 '</dl>\n')
once("</dl>\n<p><b>Coverage:</b> Papers without a mark were read", "</dl>\n" + group + "<p><b>Coverage:</b> Papers without a mark were read", 'last group')
open(out, 'w', encoding='utf-8').write(t)
print('written', out, len(t), 'chars')
