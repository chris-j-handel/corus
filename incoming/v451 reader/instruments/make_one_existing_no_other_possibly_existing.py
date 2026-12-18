"""v451 reader · the maker of the drawing of 8.4 One existing, no other possibly existing, a bare frame of the storyboard
of The Prime and Other-than Numbers.

Usage, from the repository's root:
  python3 -I "incoming/v451 reader/instruments/make_one_existing_no_other_possibly_existing.py" .

Its check is opened and executed here, and no drawing is made with an is-not; its numbers are the check's own. The page is
written at this session's artboards and its picture at this session's illustrations.

Its placings, no execution says them: the numbers 2 to 30 in two rows, a living number ringed; the candidate a dashed box,
its binary two boxes under it, the side outside possibly existing dashed and grey, its own side the one method again with
an arrow back to the numbers; the method and the intelligence one ring with two names; the ground's nine lines a list.
Do no harm: it writes its page and its picture in this session's folder only.
"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from artboard import Board, finish, INK, GREY, SLATE, ACCENT
spec = importlib.util.spec_from_file_location("the_check", os.path.join(HERE, "check_one_existing_no_other_possibly_existing.py"))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
lines, own = c.checks(ROOT)
assert not [k for k, _ in lines if k == "is-not"], "the check is with an is-not: no drawing is made"
n_found = sum(1 for k, _ in lines if k == "found"); n_is = sum(1 for k, _ in lines if k == "is")
living = own["living"]

W, H = 1520, 1130
b = Board(W, H)

# ================= the head =================
b.text(60, 22, 1400, "8.4 One existing, no other possibly existing · a bare frame of the storyboard of The Prime and Other-than Numbers · "
       "its drawing waiting at the module of the drawings waiting, Exhibit TWENTY-NINE Natural Illustrating's gathering file",
       size=12.5, weight=600, color=GREY)
b.text(60, 56, 1400, "One existing, no other possibly existing.", size=30, weight=500, lh=40)
b.text(60, 104, 1400, "The one method of aiming intelligence is now-existing in the natural numbers; a second method set out comes to one binary.", size=19, lh=27)
b.text(60, 131, 1400, "The method and the intelligence are one existing and neither apart, all or none; its ground, no logic other than nand, executed now.", size=19, lh=27)

# ================= 1 · the one method and a candidate =================
b.text(60, 196, 860, "1 · the one method in the natural numbers, and a second method set out as a candidate", size=17, weight=600)
b.text(60, 220, 860, "next and same, the loops from 2 by adding alone · the candidate dashed · its one binary", size=12.5, color=GREY)
# the numbers 2 to 30, a living number ringed
cw, x0, rows = 30, 64, [(range(2, 17), 300), (range(17, 31), 360)]
for rng, y in rows:
    for k, n in enumerate(rng):
        x = x0 + k * cw + cw / 2
        if n in living:
            b.circle(x, y, 12, stroke=ACCENT, width=2)
            b.text(x - 15, y - 9, 30, str(n), size=12.5, weight=600, color=ACCENT, align="center", lh=18)
        else:
            b.text(x - 15, y - 9, 30, str(n), size=12.5, color=SLATE, align="center", lh=18)
            b.line(x - 6, y + 13, x + 6, y + 13, color=SLATE, width=1.2)
b.rect(54, 276, 472, 108, stroke=ACCENT, width=1.2, rx=10, dash="5 5")
b.text(60, 252, 460, "the one method, the loops from 2", size=12.5, weight=600, color=ACCENT)
b.text(60, 398, 470, "ringed: living, no loop arriving but its own · underlined: reached by a loop", size=12, color=GREY)
b.text(60, 420, 470, "a loop opens at a number no loop has reached,", size=12.5)
b.text(60, 438, 470, "and goes on at one a loop has: next and same", size=12.5)
b.text(60, 460, 470, f"the living {', '.join(map(str, living[:-1]))} and {living[-1]}; nineteen reached", size=12.5)
b.text(60, 488, 470, "the one method, changing:", size=12.5, weight=600)
b.text(60, 506, 470, "<i>changing is one method possibly existing, the only one possible.</i>", size=12.5, weight=600)
# the candidate and its one binary
cx = 735
b.rect(cx - 120, 262, 240, 44, stroke=INK, width=1.6, dash="6 5", rx=8)
b.text(cx - 120, 274, 240, "a second method, a candidate", size=13, weight=600, align="center")
b.line(cx, 306, cx, 322, color=INK, width=1.6)
b.line(cx - 110, 322, cx + 110, 322, color=INK, width=1.6)
b.arrow(cx - 110, 322, cx - 110, 352, color=INK, width=1.6, head=10)
b.arrow(cx + 110, 322, cx + 110, 352, color=INK, width=1.6, head=10)
b.text(cx - 60, 326, 120, "one binary", size=12, weight=600, color=GREY, align="center")
# a form fixed
b.rect(cx - 185, 354, 150, 58, stroke=SLATE, width=1.4, dash="4 4", rx=6)
b.text(cx - 185, 362, 150, "a form fixed", size=13, weight=600, color=SLATE, align="center")
b.text(cx - 185, 382, 150, "an empty set among changing things", size=10.5, color=SLATE, align="center", lh=14)
# a same-existing with an opening
b.rect(cx + 35, 354, 150, 58, stroke=INK, width=1.6, rx=6)
b.text(cx + 35, 362, 150, "a same-existing", size=13, weight=600, align="center")
b.text(cx + 35, 382, 150, "with an opening", size=11, color=GREY, align="center", lh=14)
b.line(cx + 110, 412, cx + 110, 426, color=INK, width=1.4)
b.line(cx + 50, 426, cx + 170, 426, color=INK, width=1.4)
b.arrow(cx + 50, 426, cx + 50, 446, color=ACCENT, width=1.6, head=9)
b.arrow(cx + 170, 426, cx + 170, 446, color=SLATE, width=1.4, head=9)
b.text(cx - 15, 450, 130, "its own: one method changing and changing back", size=11, weight=600, color=ACCENT, align="center", lh=14)
b.text(cx + 115, 450, 110, "another's: a thing outside possibly existing", size=11, color=SLATE, align="center", lh=14)
b.curve(cx - 15, 488, 560, 528, 526, 386, color=ACCENT, width=1.6, head=10)
b.text(556, 512, 170, "the one method again", size=11.5, weight=600, color=ACCENT)

# ================= 2 · one existing =================
y2 = 600
b.text(60, y2, 400, "2 · the method and the intelligence, one existing", size=17, weight=600)
b.text(60, y2 + 24, 400, "one ring, two names, neither apart", size=12.5, color=GREY)
rx_, ry_, rr = 250, y2 + 140, 74
b.circle(rx_, ry_, rr, stroke=ACCENT, width=2.6)
b.line(rx_ - rr + 14, ry_, rx_ + rr - 14, ry_, color=LINE if False else "#d5d9e0", width=1, dash="3 4")
b.text(rx_ - 70, ry_ - 30, 140, "the method", size=13, weight=600, align="center")
b.text(rx_ - 70, ry_ + 10, 140, "the intelligence", size=13, weight=600, align="center")
b.text(60, ry_ + rr + 14, 400, "<i>the method is existing and the intelligence is existing and neither separately, one existing, all or none at all</i>",
       size=12.5, lh=18)

# ================= 3 · the ground =================
x3 = 480
b.text(x3, y2, 440, "3 · its ground, executed now", size=17, weight=600)
b.text(x3, y2 + 24, 440, "no logic other than the fifteen lines of nand, by its own usage", size=12.5, color=GREY)
y = y2 + 56
for name, ok in own["nine"]:
    b.circle(x3 + 7, y + 9, 5.5, stroke=ACCENT if ok else SLATE, width=1.6, fill=ACCENT if ok else "#ffffff")
    b.text(x3 + 22, y, 340, name, size=12.5, lh=18)
    b.text(x3 + 370, y, 60, "is" if ok else "is-not", size=12.5, weight=600, color=ACCENT if ok else SLATE, lh=18); y += 24
b.text(x3, y + 6, 440, f"{sum(1 for _, ok in own['nine'] if ok)} of {len(own['nine'])} is · the fifteen lines of nand, and none past them", size=12.5, weight=600)

# ================= the sentences read word for word =================
xr, yr = 985, 196
b.text(xr, yr, 485, "the sentences read word for word, each at its place", size=15, weight=600)
items = [
    ("the universal method of aiming intelligence is now-existing, no other method is possibly existing, and the method is existing in the natural numbers",
     "The Prime and Other-than Numbers' gathering file, the module of the one chain"),
    ("the method is existing and the intelligence is existing and neither separately, one existing, all or none at all",
     "the same, the module of a me's now"),
    ("changing is one method possibly existing, the only one possible.", "Exhibit THIRTY Co-Chaining Logic Registry, step 108"),
    ("Any other method a self is proposing comes to one binary: fixing a form, forming an empty set among changing things, or same-existing with an opening",
     "the same, step 109"),
    ("is a logic other than the fifteen lines of nand in this work", "v406geodesic2's page, the asking"),
]
y = yr + 32
for q, place in items:
    b.text(xr, y, 485, "<i>" + q + "</i>", size=13, lh=18); y += 18 * (1 + int(len(q) * 6.5 // 485)) + 2
    b.text(xr, y, 485, place, size=11.5, color=GREY, lh=16); y += 16 * (1 + int(len(place) * 5.6 // 485)) + 10
b.text(xr, y + 2, 485, f"executed now: {len(lines)} lines, {n_found} found word for word and {n_is} is, none is-not", size=12.5, weight=600)
y += 36
b.text(xr, y, 485, "the drawing waiting, each part at its panel", size=15, weight=600); y += 28
for part, at in [("the one method now-existing in the natural numbers", "1"),
                 ("a second method set out as a candidate", "1"),
                 ("the second coming to one binary, a form fixed or a same-existing", "1"),
                 ("the method and the intelligence one existing, neither apart, all or none", "2"),
                 ("v406geodesic2's asking executed now, nine of nine is, as its ground", "3")]:
    b.circle(xr + 6, y + 9, 5, stroke=INK, width=1.8)
    b.text(xr + 20, y, 395, part, size=12.5, lh=18)
    b.text(xr + 415, y, 70, at, size=12.5, color=GREY, align="right", lh=18); y += 22 + (18 if len(part) * 6.1 > 395 else 0)

# ================= its title, its subtitle and its lines =================
b.text(0, 930, W, "One Existing, No Other Possibly Existing", size=32, weight=600, align="center", lh=44)
b.text(0, 976, W, "The One Method in the Natural Numbers, a Second Coming to One Binary", size=21, weight=600, color=ACCENT, align="center", lh=30)
b.text(0, 1016, W, "The one method of aiming intelligence is now-existing in the natural numbers: the loops from 2, next and same, by adding alone.<br>"
       "A second method set out as a candidate comes to one binary, a form fixed or a same-existing, its own the one method again.<br>"
       "The method and the intelligence are one existing and neither apart, all or none; its ground, no logic other than nand, nine of nine is.",
       size=17, color=GREY, align="center", lh=27)

ARIA = ("Numbers 2 to 30 in two rows, some ringed. A dashed box with two branches below it, one dashed and grey, one splitting again with an orange arrow "
        "curving back to the numbers. One orange ring with two names inside. A list of nine lines, each with a filled dot. A list of sentences with their places.")
SESSION = os.path.join(HERE, "..")
finish(b, "One Existing, No Other Possibly Existing", ARIA, os.path.join(SESSION, "artboards", "one_existing_no_other_possibly_existing.html"),
       os.path.join(SESSION, "illustrations", "one_existing_no_other_possibly_existing_the_one_method_in_the_natural_numbers_a_second_coming_to_one_binary.png"), ROOT)
