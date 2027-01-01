#!/usr/bin/env python3
"""v18: measures out of the illustrating, and kept under Sources. The film's lessons and the key by her say what is and what is not;
each measure and each figure with a decimal point is kept under Sources and nowhere else in the film.
  - the key of Two cues names each of the two while it is, with no length set against the other;
  - lesson sixteen tells the two as is or is not; lessons twelve and fifteen lose their three measured clauses;
  - Sources keeps each of those measures: Two cues at each tie (with the two that stood only in the lesson and the key), What is drawn,
    and a line under Lessons saying where the measures are.
Built on the v17 page. The pictures are as in v17 but for the key of Two cues."""
import re, html, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/orbweb_test/index_v17_backup.html'
DST = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/orbweb/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, n, a[:90])
    s = s.replace(a, b)


# ---------------------------------------------------------------- the key by her: each of the two named while it is
rep("if(cq.o)parts.push(['last lap',STK]);if(cq.o&&cq.i)parts.push(['1 : '+(cq.din/cq.dout).toFixed(1),SILK]);if(cq.i)parts.push(['first spiral',AUX]);",
    "if(cq.o)parts.push(['last lap',STK]);if(cq.i)parts.push(['first spiral',AUX]);")
rep("let w=7*(parts.length-1);for(const q of parts)w+=(q[2]=ctx.measureText(q[0]).width);", "let w=10*(parts.length-1);for(const q of parts)w+=(q[2]=ctx.measureText(q[0]).width);")
rep("if(ph!==1)ctx.fillText(q[0],x,y);x+=q[2]+7}}", "if(ph!==1)ctx.fillText(q[0],x,y);x+=q[2]+10}}")
rep("   the hub that still has a piece on the web as she ties), with the two distances along the radius. The papers' inner loop and temporary spiral. */",
    "   the hub that still has a piece on the web as she ties). The film shows each as is or is not; the two distances along the radius are kept for the measures under Sources. */")

# ---------------------------------------------------------------- lesson sixteen, as is or is not
rep("in its blue. She ties in the gap between them. At her last tie a stub runs out along the radius to the sticky lap before, and a stub runs in to the first spiral. By her the two are named, with the inward length set against the outward one as 1.</p>",
    "in its blue. At her last tie a stub runs out along the radius to the sticky lap before, and a stub runs in to the first spiral. By her each of the two is named while it is: last lap, first spiral.</p>")
rep("<p><b>On the surface</b> The outward stub is the steady one: on the film&rsquo;s web half of the ties have it between 14.7 and 16.7, and its median is 15.6. The inward one runs from 2 to 79, with a median of 25.8: on any one radius it is shorter by her step with each lap, for three laps or so, and long again with that lap of the first spiral bitten away. The yellow line stays on the web and the blue one goes. In the papers these are two of at least seven cues for where a tie goes, and her step is wider where the first spiral is farther. In the film her step does not answer to the first spiral; see Sources.</p>",
    "<p><b>On the surface</b> At each now each of the two is or is not. The last lap is not at the first now on a radius, and is at each now after it there. The first spiral is while a lap of it stands inward of her on that radius; with its last lap there bitten away it is not, on to the hub. With both, her tie is between the two, along the radius: on one side her own line before, on the other the line that goes. The yellow line stays on the web and the blue one goes. Cues is the papers&rsquo; word for the two; what the papers report of them, and each measure taken on the film&rsquo;s web, is under Sources.</p>")
rep("The last seven are observings, of the drawing, of the rows, of the nows, of the strings, of the six, of her three moves and of the two cues. Six are no reports; the sixteenth sets the film beside the reports.",
    "The last seven are observings, of the drawing, of the rows, of the nows, of the strings, of the six, of her three moves and of the two cues, and no reports.")

# ---------------------------------------------------------------- lessons twelve and fifteen: their three measured clauses
rep("The coil of nows sets them on a spiral of square roots: now n is &radic;n from the middle, each step one unit long.",
    "The coil of nows sets them on a spiral of square roots: each step is the same one step, set square to the line from the middle.")
rep("118 steps and one winding apart, 0.0001&deg; off.", "118 steps and one winding apart, and not in line.")
rep("Of her path in the sticky spiral 44 parts in 100 are along and 56 between. Laying the rim and radii it is 82 along, 15 between and 3 around.",
    "In the sticky spiral each step is along or is between. Laying the rim and radii all three are in her path.")

# ---------------------------------------------------------------- sources: each measure kept here
rep("Under Track, Two cues draws stronger the two lines she ties between in the sticky spiral: the innermost sticky line all around, and the outermost lap of the first spiral still on the web. At her last tie a stub runs out to the sticky lap before on its radius and a stub runs in to the first spiral, as the two stood with that tie. "
    "The papers call them the inner loop and the temporary spiral. In two other orb weavers",
    "Under Track, Two cues draws two lines stronger in the sticky spiral: the innermost sticky line all around, and the outermost lap of the first spiral still on the web. At her last tie a stub runs out to the sticky lap before on its radius and a stub runs in to the first spiral, as the two stood with that tie, and by her each is named while it is. The film shows the two as is or is not, and each measure is kept here. "
    "The papers call them the inner loop and the temporary spiral, and cues is the papers&rsquo; word. In two other orb weavers")
rep("Measured on the film&rsquo;s own web, in its own units: outward, median 15.6, with half of the ties between 14.7 and 16.7; inward, median 25.8, from 2.1 to 78.9. Of the 440 ties, 25 are the first on their radius and 47 have no first spiral left inward. "
    "Where the film does not do what is reported: its step does not answer to the first spiral. With the distance from the hub taken out of both, the outward step and the inward distance do not go together (rank correlation &minus;0.01). "
    "And the film&rsquo;s step is 9 parts in 100 wider below the hub&rsquo;s level than above it, a setting of the film&rsquo;s own: in this species",
    "Measured on the film&rsquo;s own web, in its own units: outward, median 15.6, with half of the ties between 14.7 and 16.7; inward, median 25.8, from 2.1 to 78.9; inward against outward as 1, median 1.6, with half of the ties between 0.9 and 2.3. "
    "On one radius, from a tie to the next tie there, the inward length is shorter by exactly her step in 250 of 367 pairs, and long again in the other 117, with that lap of the first spiral bitten away. Of the 440 ties, 25 are the first on their radius, 47 have no first spiral left inward, and at 4 a piece of the first spiral still stands outward of the tie on its radius (a point within half a unit of the tie is taken as at the tie; there is one such, at tie 36). "
    "The film&rsquo;s web is its own and is no measured spider&rsquo;s. In the film her step is not set by the first spiral: with the distance from the hub taken out of both, the outward step and the inward distance do not go together (rank correlation &minus;0.01). "
    "Its step is 9 parts in 100 wider below the hub&rsquo;s level than above it, a setting of the film&rsquo;s own; in this species")
rep("The coil is the square-root spiral of the tunnel section carried on to 440 points: 6.33 windings, out to 20.98 steps from the middle.",
    "The coil is the square-root spiral of the tunnel section carried on to 440 points: point n lies &radic;n steps from the middle, each step one unit long; 6.33 windings, out to 20.98 steps from the middle.")
rep("The sixteenth draws two cues of each tie; see Two cues at each tie.",
    "The sixteenth draws two cues of each tie; see Two cues at each tie. The lessons say what is and what is not; each measure taken on the film&rsquo;s own web is kept here, at its entry.")

m = re.search(r'<meta name="claude:search" content="([^"]*)">', s)
assert len(html.unescape(m.group(1))) < 600
open(DST, 'w', encoding='utf-8').write(s)
print('written', len(s), 'characters')
