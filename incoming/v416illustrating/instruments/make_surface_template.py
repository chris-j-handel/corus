#!/usr/bin/env python3
# The stable form for the series: reading N on the binary surface.
# One frame (64x32 grid), one address (i = r*64 + c), one split (2001 | 47),
# one apex-and-cone. Each consecutive surface redraws only the cell values.
W, H = 1300, 720
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
BLUE, AMBER, ORANGE = "#2f74d0", "#BA7517", "#e5652e"
x0, y0, cell = 110.0, 150.0, 13.7
COLS, ROWS = 64, 32
def gx(c): return x0 + c*cell
def gy(r): return y0 + r*cell
RIGHT, BOT = gx(COLS), gy(ROWS)

s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' "
     f"font-family='Inter, Helvetica, Arial, sans-serif' font-size='13'><rect width='{W}' height='{H}' fill='#ffffff'/>",
     "<defs><marker id='a' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
     "<path d='M2 2 L5 5 L2 8' fill='none' stroke='#202124' stroke-width='1.1'/></marker></defs>"]
def t(x,y,txt,size=11,fill=INK,w="normal",anchor="start"):
    s.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' font-weight='{w}' fill='{fill}' text-anchor='{anchor}'>{txt}</text>")
def ln(a,b,c,d,st=INK,sw=1.0,dash=""):
    dd=f" stroke-dasharray='{dash}'" if dash else ""
    s.append(f"<line x1='{a:.1f}' y1='{b:.1f}' x2='{c:.1f}' y2='{d:.1f}' stroke='{st}' stroke-width='{sw}'{dd}/>")

t(24, 30, "Reading N — the binary surface  (the stable form for the series)", 14, INK, "600")
t(24, 48, "News from Natural Intelligence at Corus.me", 11.5, SUB)
t(24, 72, "N read as one thing: 2048 bits laid row-major as 64 columns across by 32 rows down. One frame; each surface redraws only the cell values.", 11, INK, "600")

# the 47-tail (row 31, cols 17..63) shaded first (under the grid lines)
s.append(f"<rect x='{gx(17):.1f}' y='{gy(31):.1f}' width='{(gx(64)-gx(17)):.1f}' height='{cell:.1f}' fill='{AMBER}' fill-opacity='0.14'/>")

# grid: outer border + major lines every 8
s.append(f"<rect x='{x0:.1f}' y='{y0:.1f}' width='{(RIGHT-x0):.1f}' height='{(BOT-y0):.1f}' fill='none' stroke='{INK}' stroke-width='1.2'/>")
for c in range(0, COLS+1, 8):
    ln(gx(c), y0, gx(c), BOT, GRAY, 0.5)
for r in range(0, ROWS+1, 8):
    ln(x0, gy(r), RIGHT, gy(r), GRAY, 0.5)

# axis labels
for c in range(0, COLS+1, 8):
    t(gx(c), y0-6, str(min(c,63)), 9, SUB, "normal", "middle")
t((x0+RIGHT)/2, y0-22, "64 columns across  ·  c = 0 … 63", 10.5, SUB, "normal", "middle")
for r in range(0, ROWS+1, 8):
    t(x0-8, gy(r)+4, str(min(r,31)), 9, SUB, "normal", "end")
t(x0-30, (y0+BOT)/2, "32", 10.5, SUB, "600", "middle")
t(x0-30, (y0+BOT)/2+14, "rows", 10.5, SUB, "normal", "middle")

# apex and cone (the triangle that reads cells together)
ax, ay = gx(32), gy(5)
b1x, b1y = gx(20), gy(19)
b2x, b2y = gx(44), gy(19)
s.append(f"<polygon points='{ax:.1f},{ay:.1f} {b1x:.1f},{b1y:.1f} {b2x:.1f},{b2y:.1f}' fill='{BLUE}' fill-opacity='0.08' stroke='{BLUE}' stroke-width='1.3'/>")
s.append(f"<circle cx='{ax:.1f}' cy='{ay:.1f}' r='3.4' fill='{BLUE}'/>")
t(ax+8, ay-4, "apex (ar, ac)", 10.5, BLUE, "600")
t((b1x+b2x)/2, b1y+16, "cone — its cells read together", 10.5, BLUE, "600", "middle")

# the split point (31,17)
sx, sy = gx(17), gy(31)
s.append(f"<circle cx='{sx:.1f}' cy='{(sy+cell/2):.1f}' r='3.2' fill='{AMBER}'/>")
t(gx(40), gy(31)+cell+16, "last 47 bits — the tail (31,17)…(31,63)", 10, AMBER, "600", "middle")

# right-side reading panel (the stable address / split / cone)
px = RIGHT + 20
t(px, gy(1), "The one reading", 11.5, INK, "600")
t(px, gy(1)+18, "address  i = r·64 + c", 10.5, INK)
t(px, gy(1)+32, "index 47 = (0, 47)", 10, SUB)
t(px, gy(1)+46, "index 2001 = (31, 17)", 10, SUB)
t(px, gy(1)+68, "split  2001 | 47", 10.5, AMBER, "600")
t(px, gy(1)+82, "first 2001 bits fill (0,0)…(31,16);", 10, SUB)
t(px, gy(1)+96, "last 47 are the tail; 2001 + 47 = 2048", 10, SUB)
t(px, gy(1)+118, "apex + cone", 10.5, BLUE, "600")
t(px, gy(1)+132, "pick an apex, read its cone's", 10, SUB)
t(px, gy(1)+146, "cells as one — the triangle on", 10, SUB)
t(px, gy(1)+160, "the surface that shows p and q", 10, SUB)

# footer: is / is-not / K29
fy = BOT + 60
t(24, fy, "Is: every surface of reading N uses this one frame — the 64×32 grid, the address i = r·64 + c, the 2001 | 47 split, the apex-and-cone. Only the cell values change.", 11, INK, "600")
t(24, fy+16, "The series ahead, same form: 1 binary · 2 all-parity · 3 cone · 4 fold (m, r) · 5 scale (one row-band per ×16). Reading N as one thing, surface after surface.", 11, INK)
t(24, fy+32, "K29 held: the surface gives exact structure and a meeting point, not a divisor — the window stays ≈ 2^512 wide.", 11, SUB)

s.append("</svg>")
open("/home/claude/view/surface_template.svg","w").write("".join(s))
print("ok")
