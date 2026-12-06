#!/usr/bin/env python3
# A candidate, in the living language of v414's drawings:
# the side view of 0 to 120, rounds of four as rings named by the prime numbers.
import math

W, H = 1120, 600
x0, x1 = 80.0, 1050.0          # value 0 .. 120 on the line
def X(v): return x0 + (x1 - x0) * v / 120.0
YL = 380.0                     # the line

BLUE, ORANGE, GRAY = "#2f74d0", "#e5652e", "#9aa0a6"
INK, SUB = "#202124", "#5f6368"

rings = [  # name, primes
    (1,  [7, 11, 13, 17]),
    (2,  [19, 23, 29, 31]),
    (3,  [37, 41, 43, 47]),
    (5,  [53, 59, 61, 67]),
    (7,  [71, 73, 79, 83]),
    (11, [89, 97, 101, 103]),
    (13, [107, 109, 113]),
]
seed = [2, 3, 5]
shells = [7, 19, 37, 61, 91]   # a cube's shells; 7,19,37 start rings 1,2,3

s = []
def t(x, y, txt, size=11, fill=INK, w="normal", anchor="start"):
    s.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' font-weight='{w}' "
             f"fill='{fill}' text-anchor='{anchor}'>{txt}</text>")

s.append(f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' "
         f"font-family='Inter, Helvetica, Arial, sans-serif' font-size='13'>")
s.append(f"<rect x='0' y='0' width='{W}' height='{H}' fill='#ffffff'/>")

# head
t(24, 30, "Two primes discovering: the side view of 0 to 120, rounds of four as rings", 15, INK, "600")
t(24, 50, "News from Natural Intelligence at Corus.me", 11.5, SUB)
t(24, 74, "A prime is a step on the line; four steps are a ring. A ring is named by the prime numbers, 1, 2, 3, 5, 7… — 4 skipped, not prime: the scaling fractal.", 11, INK, "600")
t(24, 90, "Rings 1, 2 and 3 close at a cube's shells 7, 19 and 37; from ring 5 the fours no longer land on a shell, drawing 40.", 11, INK)

# the line
s.append(f"<line x1='{x0:.1f}' y1='{YL}' x2='{x1:.1f}' y2='{YL}' stroke='{INK}' stroke-width='1.25'/>")
for v in (0, 30, 60, 90, 120):
    s.append(f"<line x1='{X(v):.1f}' y1='{YL}' x2='{X(v):.1f}' y2='{YL+7}' stroke='{SUB}' stroke-width='1'/>")
    lab = f"{v} · waist" if v == 60 else str(v)
    t(X(v), YL + 22, lab, 10.5, SUB, "normal", "middle")

# seed 2 3 5
for p in seed:
    s.append(f"<circle cx='{X(p):.1f}' cy='{YL}' r='3.2' fill='{GRAY}'/>")
t(X(3), YL - 16, "seed", 10.5, SUB, "600", "middle")
t(X(3), 420 + 0, "", 10)  # spacer
t(X(2) - 4, YL + 40, "names 1 · 2 · 3 · 5 are the first four prime numbers", 10.5, SUB, "normal", "start")

# shells (a cube's shell markers under the line)
for sh in shells:
    hit = sh in (7, 19, 37)
    col = INK if hit else GRAY
    dash = "" if hit else " stroke-dasharray='3 3'"
    s.append(f"<line x1='{X(sh):.1f}' y1='{YL}' x2='{X(sh):.1f}' y2='{YL+30}' stroke='{col}' stroke-width='1'{dash}/>")
    t(X(sh), YL + 44, f"shell {sh}" if hit else f"{sh}", 9.5, col, "normal", "middle")

# rings as arcs above the line
for i, (name, ps) in enumerate(rings):
    col = [BLUE, ORANGE][i % 2] if name != 13 else GRAY
    xa, xb = X(ps[0]), X(ps[-1])
    r = (xb - xa) / 2.0
    cx = (xa + xb) / 2.0
    # upper semicircle
    s.append(f"<path d='M {xa:.1f} {YL:.1f} A {r:.1f} {r:.1f} 0 0 1 {xb:.1f} {YL:.1f}' "
             f"fill='{col}' fill-opacity='0.10' stroke='{col}' stroke-width='1.5'/>")
    # the four primes as dots on the line + labels
    for p in ps:
        s.append(f"<circle cx='{X(p):.1f}' cy='{YL:.1f}' r='3.6' fill='{INK}'/>")
        t(X(p), YL - 8, str(p), 9.5, INK, "normal", "middle")
    # ring name at the apex
    apex_y = YL - r - 8
    if apex_y < 120: apex_y = 120
    t(cx, apex_y, str(name), 15, col, "600", "middle")
    t(cx, apex_y + 15, "ring", 9.5, SUB, "normal", "middle")

# legend
ly = 520
s.append(f"<circle cx='34' cy='{ly-4}' r='3.6' fill='{INK}'/>")
t(46, ly, "a dot: a prime, a step on the line", 11, INK)
s.append(f"<path d='M 300 {ly-4} A 14 14 0 0 1 328 {ly-4}' fill='none' stroke='{BLUE}' stroke-width='1.5'/>")
t(338, ly, "an arc: a ring, four primes", 11, INK)
s.append(f"<line x1='560' y1='{ly-12}' x2='560' y2='{ly+2}' stroke='{INK}' stroke-width='1'/>")
t(570, ly, "a shell: a ring closing at a cube's shell, 7 · 19 · 37", 11, INK)

# is / possibling footer
fy = 556
t(24, fy, "Is, restated at drawing 40: rings 1, 2 and 3 close at the cube's shells 7, 19 and 37, a round of four at each.", 11, INK, "600")
t(24, fy + 16, "Is-not: from ring 5 on, a round of four no longer closes at a shell — round four is 8 short of 61. A naming: the ring-names are the prime numbers, 4 skipped.", 11, INK)

s.append("</svg>")
open("/home/claude/view/side_view_0_120.svg", "w").write("".join(s))
print("wrote side_view_0_120.svg")
