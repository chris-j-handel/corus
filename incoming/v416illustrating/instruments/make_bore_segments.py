#!/usr/bin/env python3
# The bore, base, straight line segments only. Nothing added beyond what the math gives:
# r=1 at the ends (0,120), r=2 across the held (24..96), linear over the 24 margins.
W, H = 1120, 330
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
x0, x1 = 90.0, 1040.0
def X(v): return x0 + (x1 - x0) * v / 120.0
CY, U = 190.0, 28.0
r1t, r2t = CY - U, CY - 2*U
r1b, r2b = CY + U, CY + 2*U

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

t(24, 28, "The bore, base — straight line segments", 14, INK, "600")
t(24, 46, "r = 1 at 0 and 120, r = 2 across 24 to 96, linear over the 24 margins. Nothing else added.", 11, SUB)

xA,xB,xC,xD = X(0),X(24),X(96),X(120)
# outline, line segments only (top, then down the right end, bottom back, up the left end)
pts_top = f"{xA:.1f},{r1t:.1f} {xB:.1f},{r2t:.1f} {xC:.1f},{r2t:.1f} {xD:.1f},{r1t:.1f}"
pts_bot = f"{xD:.1f},{r1b:.1f} {xC:.1f},{r2b:.1f} {xB:.1f},{r2b:.1f} {xA:.1f},{r1b:.1f}"
s.append(f"<polyline points='{pts_top}' fill='none' stroke='{INK}' stroke-width='1.3'/>")
s.append(f"<polyline points='{pts_bot}' fill='none' stroke='{INK}' stroke-width='1.3'/>")
ln(xA, r1t, xA, r1b, INK, 1.3)   # left end cap
ln(xD, r1t, xD, r1b, INK, 1.3)   # right end cap
# axis / the line 0..120
ln(xA, CY, xD, CY, GRAY, 1, "4 4")

# q - p = held height (2r = 4)
xq = X(60)
ln(xq, r2t, xq, r2b, INK, 1.2, "", "a")
t(xq+10, CY-4, "q − p = 4", 12, INK, "600")
# r labels
t(xA+6, (r1t+CY)/2, "r = 1", 11, INK, "600")
t(xB+8, r2t-6, "r = 2", 11, INK, "600")

# ticks on the line
for v,lab in [(0,"0"),(24,"24"),(60,"60 = φ"),(96,"96"),(120,"120")]:
    ln(X(v), r2b+8, X(v), r2b+15, SUB, 1)
    t(X(v), r2b+30, lab, 10, SUB, "normal", "middle")
t(X(60), r2b+50, "N = 77 = 7 × 11", 11.5, INK, "600", "middle")

# the three spans 24 | 72 | 24
yd = r2t-26
for a,b,lab in [(0,24,"24"),(24,96,"72"),(96,120,"24")]:
    ln(X(a), yd, X(b), yd, SUB, 1, "", "a")
    t((X(a)+X(b))/2, yd-6, lab, 11, SUB, "normal", "middle")

s.append("</svg>")
open("/home/claude/view/bore_segments.svg","w").write("".join(s))
print("ok")
