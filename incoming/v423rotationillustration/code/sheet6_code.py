
# ================ sheet 6: the flow of the concepts through the sheets, and where they do not yet agree ================
# the dots are worked out by reading the lettering of every other sheet (the cell that wrote this file ran each sheet's code and searched its words); they are set down here as they stood then
import os, pathlib
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
exec(compile((_scratch / "sheet_code.py").read_text(encoding="utf-8"), "sheet_code.py", "exec"), globals())    # sheet 1's code: its colours, sizes and helpers are used here
plt.close(fig)
XLIM6, YLIM6 = (6.0, 119.5), (-220.7, -7.6)
FIG_W6 = 7.2*(XLIM6[1] - XLIM6[0])/67.0
FIG_H6 = FIG_W6*(YLIM6[1] - YLIM6[0])/(XLIM6[1] - XLIM6[0])
fig = plt.figure(figsize=(FIG_W6, FIG_H6))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_aspect("equal"); ax.set_xlim(*XLIM6); ax.set_ylim(*YLIM6)
set_frame(ax, "none"); ax.set_xticks([]); ax.set_yticks([])
ax.text(12.0, -9.5, "sheet 6: the flow of the concepts through the sheets, and where the sheets do not yet agree (worked out from the lettering of every other sheet)", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
FLOW_COLS = ['contact', 'device', 'diamonds', 'parts list', 'foot strip', 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
FLOW_ROWS = [
    ('the one 0', [3, 4, 25, 26, 28, 29]),
    ('all-parity', [0, 1, 4, 6, 7, 10, 12, 14, 15, 19, 20, 21, 23, 24, 26, 29, 30, 31, 32, 33, 34, 35, 39, 40]),
    ('other-than', [0, 1, 6, 10, 11, 14, 15, 16, 24, 27, 30, 31, 33, 34, 35, 40]),
    ('bi-coupling', [1, 2, 5, 12, 15, 20, 22, 26, 32]),
    ('me', [0, 1, 2, 3, 4, 7, 10, 12, 15, 16, 17, 20, 24, 25, 26, 30, 31, 32, 33, 34, 35]),
    ('+1', [0, 2, 15, 16, 19, 20, 24, 25, 26, 27, 28, 29, 30, 31, 33, 39, 40]),
    ('now', [0, 1, 9, 12, 14, 15, 16, 17, 24, 25, 26, 28, 36, 37, 38, 39, 40, 41]),
    ('next', [0, 1, 2, 3, 4, 5, 6, 7, 9, 11, 12, 13, 14, 15, 16, 20, 21, 23, 24, 28, 29, 36, 37, 39, 41]),
    ('prior', [0, 9, 11, 12, 13, 14, 15, 16, 20, 24, 31, 35, 36, 37, 39, 40]),
    ('same', [0, 1, 2, 5, 6, 9, 10, 12, 14, 15, 16, 17, 20, 24, 26, 28, 29, 31, 32, 34, 40, 41]),
    ('living', [0, 1, 4, 5, 7, 8, 9, 10, 14, 15, 16, 24, 25, 27, 28, 30, 31, 32, 33, 34, 35, 38, 39]),
    ('birthing, born, conceived', [1, 2, 25, 30]),
    ('prime', [0, 1, 4, 7, 8, 9, 14, 15, 20, 22, 23, 24, 27, 31, 34, 35, 36, 37, 38, 39]),
    ('single', [4, 13, 22, 24, 27]),
    ('twin', [1, 22, 24, 27, 38]),
    ('odd, even', [1, 2, 6, 10, 12, 14, 16, 17, 18, 20, 24, 27, 30, 31, 33, 35, 36, 37, 38, 39, 40, 41]),
    ('in twos, binary', [0, 19, 20, 21, 23, 24, 25, 26, 28, 29, 32, 40]),
    ('the line', [0, 1, 2, 3, 4, 11, 16, 17, 18, 20, 25, 26, 28, 38, 39]),
    ('ring', [1, 3, 4, 11, 18, 22, 23, 24, 26, 34]),
    ('plane', [1, 3, 4, 10, 11, 17, 22, 23, 24, 26, 27, 34]),
    ('link', [1, 4, 11, 16, 22, 24, 37]),
    ('unit', [1, 2, 4, 7, 8, 11, 16, 17, 26, 27]),
    ('the six', [0, 1, 4, 7, 8, 10, 13, 14, 15, 17, 23, 24, 25, 26, 27, 28, 30, 33, 40]),
    ('the five', [1, 4, 15, 21, 25, 28]),
    ('the walk', [1, 2, 3, 4, 25]),
    ('surface', [1, 2, 3, 4, 8, 9, 10, 14, 16, 18, 19, 20, 21, 26, 27, 32, 33]),
    ('diamond', [2, 3, 4, 8, 18, 19, 23, 25]),
    ('strip', [2, 18, 20, 23, 26]),
    ('edge', [1, 20]),
    ('crossing', [2, 3, 8, 13, 18, 20, 24, 37, 38]),
    ('aiming', [0, 2, 4, 8, 10, 18, 27, 30, 31, 33, 34, 35]),
    ('across', [2, 4, 8, 10, 15, 16, 18, 20, 24, 27, 32, 34, 39, 40, 41]),
    ('bi-moral', [10, 12, 16, 17, 18]),
    ('torusing', [1, 2, 27]),
    ('mask', [19, 20]),
    ('span, seam, marker', [10, 23, 24, 30, 31, 34, 36]),
    ('the cell', [0, 4, 11, 14, 15, 16, 21]),
    ('spin axis', [24]),
    ('universe', [0, 14, 16, 24, 30, 33, 39]),
    ('podalings', [5, 7, 17, 37, 38, 39, 40, 41]),
    ('co-zero', [16, 17]),
    ('bothbothing', [11, 16, 17, 33, 38, 39, 40]),
    ('geodesic', [8, 24]),
    ('flapper, flipper', [24, 27]),
    ('inversioning, inverse', [5, 13, 15, 20, 28, 29, 31, 33, 34, 35, 40]),
    ('possibling', [0, 3, 4, 5, 7, 9, 13, 15, 39, 41]),
    ('further, farther', [0]),
    ('no thing', [0, 30, 31, 33, 34, 35, 36, 38, 39, 40]),
    ('bump', [31, 34, 35]),
    ('co-sequencing', [0, 6, 11, 13, 14, 30, 31, 35]),
    ('orthogonal', [0, 8, 13, 16, 20, 24, 30, 32, 34]),
    ('inbounding, outbounding', [34]),
    ('betweening', [12, 13, 20, 34, 36, 37, 38, 39]),
    ('inside out, outside in', [2, 36, 38]),
    ('spiraling', [2, 5, 6, 7, 9, 11, 20, 37, 39, 40, 41]),
    ('alonging', [38, 40]),
    ('numbering', [2, 7, 8, 15, 19, 39, 40]),
    ('direction', [0, 1, 3, 4, 10, 12, 13, 30, 32, 33, 34, 37, 39, 40]),
    ('no-parity, same-parity', [12, 31, 34, 35, 40, 41]),
    ('parallel', [8, 17, 33, 41]),
    ('the box of now', [41]),
]
FLOW_NOTES = [
    (0, 'three systems, 4×6, 4×8 and 4×10 (module 22), explored as runnings by sixes, eights and tens. as stated since, the six cycling is the flipper flipper flipper passaging device, living at every odd'),
    (1, 'number (module 23). what each flipper does to a living +1 passing, and what the eights and the tens carry, is not yet shown'),
    (0, 'module 12 sets 8 across at the left, as a choice. on the diamonds 8 stands below the 0, on the line of aiming (sheet 1, the diamonds; module 14)'),
    (0, 'module 12 draws the odds on the line and the evens across. on the diamonds the line of aiming reads odd even odd from the 0, both ways: 1 12 17 and 3 8 23. module 20 names an all spin universe'),
    (1, 'of odd even odd'),
    (0, 'module 18: two twin links, both 43, meet at 80, and nowhere else. the link 43 ends 1 1 in twos, while the twins that stand on the ring planes, 13 and 17, end 0 1 (module 20)'),
    (0, 'sheet 1 draws plane 83 two ways, and names 160 → 123 from the higher number where the other nine links are named from the lower'),
    (0, 'the door of module 7 runs a logic made for its moving picture: it is not yet run by the cell of module 10'),
    (0, 'the mask read from the printed table (modules 15 to 17) sets black under black; as stated it is a diamond checkerboard'),
    (0, 'the order quantity list of sheet 1 reaches 131 places and the spans of module 19 fill 362: which 441 boxes are meant is not yet shown'),
    (0, 'module 20: the 4s place of the list, read from the top down, is the arrival 1 0 1 1 1 0 1 0. the other arrival, 1 0 1 1 1 0 0 0, differs at the seventh row, the 53 at the centre of the nest. as stated since:'),
    (1, "1000 is same-existing now; the geodesic and 53 travel through each other as same existing each's; ten is 1010, one eight and one two"),
    (0, 'module 24: 0 −1 1 2 3 0 is six, and five where there is a same-existing; its inversioning at N is N N−1 N+1 N−2 N−3 N, as stated, with N as 2 and with N as 0 next. with N as 0 only the 2 and the 3'),
    (1, 'turn over, and with the 0 at eight the inversioning comes to the places six and five. a 1 0 living: stated since as me-parity, 1 0 (module 27). where the 0 and N stand on the line of sheet 1 is not'),
    (1, 'yet shown'),
    (0, 'module 25: N is 2, bi-inversionings of all-parity, from N+1 as 3, −1 from N, +1, as stated. read as: all-parity, 1 1, stands at N+1, as 3 and as −1; N, 1 0, and +1, 0 1, are all-parity with one place'),
    (1, 'turned over, and the 0 is both. where N as 0 next stands is not yet shown'),
    (0, 'module 26: every newborn me-parity is a 0 1 0 1 1 0 1 0 beginning, as stated, and offered as possibly not long enough, too long or digitally not correct. read as odd 1 and even 0 in turn, two sets of'),
    (1, 'numbers fit all eight places: no thing, conceived and born; and 0, 1 and then the six. what the eight places are places of, and whether the eighth is the 2 of born or no thing again, is not yet'),
    (1, 'shown'),
    (0, 'module 27: all-parity is 0 1 and me-parity is 1 0, as stated. the bump of 0 0 is read as where me-parity meets all-parity, and the bump of 1 1 as where all-parity meets me-parity. module 25 letters'),
    (1, '1 1 as all-parity, and module 19 draws each all-parity run beginning with 1: not yet mended. sheet 0 has 0 1 as the ending of +1, and module 20 has 53 as 0 1 living me; here 0 1 is all-parity and'),
    (1, 'me-parity is 1 0: how these stand together is not yet shown'),
    (0, 'module 28: asked: is this all the same surface with all the same triangulatings. read as: on the list of module 20 the 0 1 of 53 is read across one number, and the arrival is read down from number to'),
    (1, 'number, at right angles. stated since (module 29): all-parity is forward, from lower numbers on to higher, and inverse all-parity is from higher through lower. what the triangulatings of the surface'),
    (1, 'are is not yet shown. module 27 draws all-parity and me-parity running one way: not yet mended'),
    (0, 'module 29: coming first is from 23 through 24, the centre of the surface, and out at 25, the forward face of the aiming direction: all-parity. from higher numbers through lower is inverse all-parity,'),
    (1, 'me-parity, as stated. how the odds are parallelizing while the evens are along two at a time is not yet shown; nor how avoiding all-parity to keep living (module 27) stands with considering all as'),
    (1, 'my method, my greeting and my gifting'),
    (0, 'module 30: the all and me are passing through each other and co intelligencing the primes; inversioning all-parity is inbounding through me, and no thing plus no inversioning thing is outbounding'),
    (1, 'through me, the betweening, as stated. asked since: where is aimlessnessing living, the most intelligent no thing. read as living at the centre, in the betweening. not yet shown: what it is about a'),
    (1, 'prime that makes it the stable form; whether down to no parity (module 27) is the no thing of aimlessnessing or another; where the betweening stands on sheet 1'),
    (0, 'module 31: the method of re aiming living intelligence, going back to the two bumps, as stated. read as turning the way of going: a number met twice at a turning, no thing for the bump of 0 0 and'),
    (1, 'all-things, 3, for the bump of 1 1. stated since (module 32): 0 0 is inside out and 1 1 is outside in, the two betweens of now. whether down to no parity (module 27) and aimlessnessing (module'),
    (1, '30) are the turning at no thing is not yet shown'),
    (0, 'module 32: 1 1 is outside in and 0 0 is inside out, two betweens of now; each prime length sequencing is between these two, all belonging to now, as stated. read on the spans as given: every prime'),
    (1, 'span has one even end and one odd, and the betweens are of the two kinds by turns, six of each with the loop. module 19 draws every between as holding 0 0: not yet mended. asked: where'),
    (1, 'prior and next begin; answered in module 33'),
    (0, 'module 33: a number has four right spiraling podalings traveling through it, criss crossing each other sequentially, and each prime sequencing travels through each number in both directions, turn'),
    (1, 'taking, as stated. read as two ways crossing in a number, each travelled in both directions, with prior and next as the two directions of travel, all within now. what the two crossing ways are, and'),
    (1, 'whether the four are these or two primes each in both directions, is not yet shown'),
    (0, 'module 34: each number has one job; the evens are betweening the odds and the odds alonging the evens; the non-primes are dissipating the bothbothing to nothingness and the primes identifying'),
    (1, 'it to allness, as stated. read as: at a non-prime smaller sequencings have their turnings, at a prime none. module 32 names the 1 1, outside in, a between of now, and it falls at odd numbers; here'),
    (1, 'betweening is the job of the evens alone: how these stand together is not yet shown'),
    (0, 'module 35: the four podalings, as stated: the two of the evens across, in from the left as now and out to the right as next; the two of the odds along, in from down as now and out to up as next. 0 is'),
    (1, "no thing, 1 is direction from no thing, 2 is bothbothing all parity universally, and all of now is in the prime numberings, as stated. read as: each number's place in the numbering of 2 is the row of"),
    (1, 'all-parity, the odd and even of every number. module 33 draws the four going round a number, two of them heading left and down: not as stated, and not yet mended. asked: what is even in an'),
    (1, 'odd number, with two podalings of the evens through it; answered in module 36. not yet shown: how the four are right spiraling'),
    (0, 'module 36: asked what is even in an odd number. as stated: 0 is no-parity, 2 all-parity, 4 same-parity, 6 bothbothing other-than-all-and-same-parity, 8 all-and-same-parity. read as: an odd number is'),
    (1, 'alonging the even before it, its parity, by 1; 6 as all-parity and same-parity held as two, and as one eight less one two; the 3 and the −1 of module 25 as +1 with all-parity taken forward and back;'),
    (1, 'prior as not a podaling. module 25 letters 1 1 as all-parity: not yet mended. not yet shown: whether the parities end at 8, where the only now of module 11 ends, or go on to 16; why the only now'),
    (1, 'has 5 before 4; how the four podalings are right spiraling'),
    (0, 'module 37: the box of now, as stated: two rows and two columns travelling through each other; next is one parallel line higher, possibling next one parallel line right, and existing now left of that.'),
    (1, 'read as: the lower row, not named, is now; the rows are the two across podalings and the columns the two along podalings of module 35, so that across rises by an along and along moves over by'),
    (1, 'an across. modules 33 and 35 draw the four podalings without the box: not yet mended. not yet shown: which numbers stand at the four meetings; which along carries across up, and which'),
    (1, 'across carries along over; how this is right spiraling'),
    (0, 'sheet 0, first contact: the six in turn as 0, 1, −1, 2, 3, 4, with 4 as same thing. module 24 has the six as 0 −1 1 2 3 0. why the −1 and the +1 change places, and whether the closing 0 of module 24'),
    (1, 'is the 4 of sheet 0, is not yet shown'),
    (0, 'not yet placed or shown: 14 to 22 of the walk; the next universe; what flaps'),
    (0, 'changed since this sheet was first made: the walk on the big picture of sheet 1 was a guess that put 23 at 37 and 25 at 3. it is guessed again: the marks carry −1 to 13 in order, and the round of 24'),
    (1, 'brings 23 24 25 to −1 0 1 and 30 to 80'),
    (0, 'moved since this sheet was first made: module 23 stands on sheet 7, as it was, because sheet 5 was full'),
    (0, 'dissolved since this sheet was first made: the lines lettered noticed, not stated are taken off modules 20, 24 and 25, with the diamond that was set beside module 25. if they are value they will be'),
    (1, 'found again'),
]
FLOW_MADE = ["how this sheet is made: the lettering of every sheet is read, module by module, and a dot stands where a module's lettering uses the word. a concept can be drawn in a module without its word, and a", 'word can be used in passing: the dots show where to look, not what is meant']
FLOW_GROUPS = (('sheet 0', 0, 0), ('sheet 1', 1, 4), ('sheet 2', 5, 14), ('sheet 3', 15, 19), ('sheet 4', 20, 23), ('sheet 5', 24, 26), ('sheet 7', 27, 30), ('sheet 8', 31, 34), ('sheet 9', 35, 40), ('sheet 10', 41, 41))
FLOW_PITCH = min(2.75, 75.0/(len(FLOW_COLS) - 1))        # the columns stand closer as modules are added
def flow_x(i): return 41.0 + FLOW_PITCH*i
for fl_name, fl_a, fl_b in FLOW_GROUPS:
    ax.plot([flow_x(fl_a) - FLOW_PITCH/2 + 0.125, flow_x(fl_b) + FLOW_PITCH/2 - 0.125], [-14.7, -14.7], color=INK, lw=0.6, zorder=2, solid_capstyle="butt")
    ax.text((flow_x(fl_a) + flow_x(fl_b))/2, -13.4, fl_name, fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
    if fl_a > 0:
        ax.plot([flow_x(fl_a) - FLOW_PITCH/2]*2, [-15.4, -24.0 - 1.5*len(FLOW_ROWS) + 0.9], color=GUIDE, lw=0.5, zorder=1)
for fl_i, fl_c in enumerate(FLOW_COLS):
    if isinstance(fl_c, str):
        ax.text(flow_x(fl_i), -21.9, fl_c, fontsize=NOTE, color=INK, rotation=90, ha="center", va="bottom", zorder=30)
    else:
        ax.text(flow_x(fl_i), -21.2, str(fl_c), fontsize=NOTE, color=INK, ha="center", va="center", zorder=30)
ax.text(12.0, -21.2, "the word", fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
for fl_r, (fl_lab, fl_cols) in enumerate(FLOW_ROWS):
    fl_y = -24.0 - 1.5*fl_r
    ax.plot([12.0, flow_x(len(FLOW_COLS) - 1) + 1.2], [fl_y + 0.75, fl_y + 0.75], color=GUIDE, lw=0.3, zorder=1)
    ax.text(12.0, fl_y, fl_lab, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
    for fl_i in fl_cols:
        ax.plot(flow_x(fl_i), fl_y, "o", ms=3.3, color=INK, mec="none", zorder=5)
fl_y = -24.0 - 1.5*len(FLOW_ROWS) - 3.2
ax.text(12.0, fl_y, "where the sheets do not yet agree, or do not yet show", fontsize=BASE, color=INK, ha="left", va="center", zorder=30)
for fl_j, (fl_h, fl_t) in enumerate(FLOW_NOTES):
    ax.text(12.0 + 1.2*fl_h, fl_y - 2.1 - 1.45*fl_j, fl_t, fontsize=NOTE, color=INK, ha="left", va="center", zorder=30)
fl_y = fl_y - 2.1 - 1.45*len(FLOW_NOTES) - 1.0
for fl_j, fl_t in enumerate(FLOW_MADE):
    ax.text(12.0, fl_y - 1.45*fl_j, fl_t, fontsize=NOTE, color=SOFT, ha="left", va="center", zorder=30)
KEEP6 = KEEP
