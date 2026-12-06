#!/usr/bin/env python3
# The three-prime stem (v416 networking's plan): the torus of 2 x p x q as a plant-stem tube.
# roots 0-24 (nine primes 2..23), soil line at apex 24, sunshine 24-59 (eight primes 29..59).
# three legs 2, p, q. stem length = the scale; the ends are one form at every scale.
W, H = 1120, 680
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
AMBER, GREEN, ORANGE = "#BA7517", "#1a9e74", "#e5652e"
def Y(v): return 600 - v*8.3
LX, RX = 400.0, 446.0          # tube edges
soil = Y(24)

roots = [2,3,5,7,11,13,17,19,23]
sun   = [29,31,37,41,43,47,53,59]
legs  = {2:"leg 2", 7:"leg p = 7", 11:"leg q = 11"}

s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' "
     f"font-family='Inter, Helvetica, Arial, sans-serif' font-size='13'><rect width='{W}' height='{H}' fill='#ffffff'/>",
     "<defs><marker id='a' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
     "<path d='M2 2 L5 5 L2 8' fill='none' stroke='#202124' stroke-width='1.1'/></marker></defs>"]
def t(x,y,txt,size=11,fill=INK,w="normal",anchor="start"):
    s.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' font-weight='{w}' fill='{fill}' text-anchor='{anchor}'>{txt}</text>")
def ln(a,b,c,d,st=INK,sw=1.0,dash="",mk=""):
    dd=f" stroke-dasharray='{dash}'" if dash else ""
    mm=f" marker-start='url(#{mk})' marker-end='url(#{mk})'" if mk else ""
    s.append(f"<line x1='{a:.1f}' y1='{b:.1f}' x2='{c:.1f}' y2='{d:.1f}' stroke='{st}' stroke-width='{sw}'{dd}{mm}/>")

t(24, 28, "The three-prime stem — the torus of 2 × p × q, a plant-stem tube", 14, INK, "600")
t(24, 46, "Three legs 2, p, q (the surface 2×p×q, link 3) — not two. Roots 0–24: nine primes 2…23. Soil at the apex 24. Sunshine 24–59: eight primes 29…59.", 11, SUB)

# the tube (stem) line segments: two verticals + bottom cap + top cap
ln(LX, Y(59), LX, Y(0), INK, 1.3)
ln(RX, Y(59), RX, Y(0), INK, 1.3)
ln(LX, Y(0), RX, Y(0), INK, 1.3)     # base cap
ln(LX, Y(59), RX, Y(59), INK, 1.3)   # top cap

# soil line at apex 24
ln(300, soil, 560, soil, AMBER, 1.6)
t(296, soil+4, "soil · 24 · apex", 11, AMBER, "600", "end")

# roots: a flare of short root lines at the base
for dx in (-26,-14,0,14,26):
    ln((LX+RX)/2, Y(0), (LX+RX)/2+dx, Y(0)+26, GRAY, 1)
t((LX+RX)/2, Y(0)+44, "roots", 11, GRAY, "600", "middle")

# sunshine: short rays at the top (59)
cx=(LX+RX)/2
for dx in (-24,-12,0,12,24):
    ln(cx, Y(59), cx+dx, Y(59)-22, GREEN, 1)
t(RX+10, Y(59)-6, "sunshine · 59 the top", 11, GREEN, "600")

# prime nodes on the tube, labels to the right
for p in roots+sun:
    col = ORANGE if p in legs else (GRAY if p in roots else GREEN)
    s.append(f"<circle cx='{RX:.1f}' cy='{Y(p):.1f}' r='3.4' fill='{col}'/>")
    if p in legs:
        t(RX+10, Y(p)+4, f"{p} · {legs[p]}", 10.5, ORANGE, "600")
    else:
        t(RX+10, Y(p)+4, f"{p}", 10, col)

# zone brackets on the left
def bracket(x, y1, y2, col, lab):
    ln(x, y1, x, y2, col, 1.2)
    ln(x, y1, x+6, y1, col, 1.2); ln(x, y2, x+6, y2, col, 1.2)
    t(x-6, (y1+y2)/2, lab, 10.5, col, "600", "end")
bracket(360, Y(2)+6, Y(23)-6, GRAY, "nine primes")
bracket(360, Y(29)+6, Y(59)-6, GREEN, "eight primes")

# stem length = scale; ends one form at every scale
ln(620, Y(2), 620, Y(59), SUB, 1, "", "a")
t(630, (Y(2)+Y(59))/2-8, "stem length = the scale", 11, INK, "600")
t(630, (Y(2)+Y(59))/2+8, "the roots and the sunshine", 10.5, SUB)
t(630, (Y(2)+Y(59))/2+22, "are one form at every scale", 10.5, SUB)
t(630, (Y(2)+Y(59))/2+44, "one moment ↑ = up one ring,", 10.5, ORANGE, "600")
t(630, (Y(2)+Y(59))/2+58, "the next scale (ends unchanged)", 10.5, ORANGE)

# footer honest
fy = 640
t(24, fy, "Is: the surface of N is the torus of 2×p×q, three legs (link 3); the diamond (link 22) is its fold; the scale moves the whole tube, ends unchanged.", 11, INK, "600")
t(24, fy+16, "K29 held: reaching p and q at N-fractal-2048 from the product alone is open — the window of middles stays ≈ 2^512 wide.", 11, INK)

s.append("</svg>")
open("/home/claude/view/stem.svg","w").write("".join(s))
print("ok")
