#!/usr/bin/env python3
# All versions laid onto each other on one axis: bore (line segments) + p/q cross + m=N/4.
# Registration: 120 = N/2, waist 60 = N/4 = m = phi; held 24..96 = 24 .. N/2-24.
W, H = 1120, 430
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
ORANGE, GREEN, GOLD = "#e5652e", "#1a9e74", "#c08a1e"
x0, x1 = 90.0, 1040.0
def X(v): return x0 + (x1 - x0) * v / 120.0
CY, U = 200.0, 34.0
r1t, r2t, r1b, r2b = CY-U, CY-2*U, CY+U, CY+2*U

s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' "
     f"font-family='Inter, Helvetica, Arial, sans-serif' font-size='13'><rect width='{W}' height='{H}' fill='#ffffff'/>",
     "<defs><marker id='a' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
     "<path d='M2 2 L5 5 L2 8' fill='none' stroke='#202124' stroke-width='1.1'/></marker>"
     "<marker id='g' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
     "<path d='M2 2 L5 5 L2 8' fill='none' stroke='#c08a1e' stroke-width='1.1'/></marker></defs>"]
def t(x,y,txt,size=11,fill=INK,w="normal",anchor="start"):
    s.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' font-weight='{w}' fill='{fill}' text-anchor='{anchor}'>{txt}</text>")
def ln(a,b,c,d,st=INK,sw=1.0,dash="",mk=""):
    dd=f" stroke-dasharray='{dash}'" if dash else ""
    mm=f" marker-start='url(#{mk})' marker-end='url(#{mk})'" if mk else ""
    s.append(f"<line x1='{a:.1f}' y1='{b:.1f}' x2='{c:.1f}' y2='{d:.1f}' stroke='{st}' stroke-width='{sw}'{dd}{mm}/>")

t(24, 28, "The bi-tunneling method — the bore, the p/q cross and m = N/4, laid onto each other", 14, INK, "600")
t(24, 46, "One axis: 120 = N/2, the waist 60 = N/4 = m. The held 24 to 96 is 24 to N/2−24; p and q are its diagonals, crossing at m.", 11, SUB)

xA,xB,xC,xD = X(0),X(24),X(96),X(120)
# bore outline, line segments only
s.append(f"<polyline points='{xA:.1f},{r1t:.1f} {xB:.1f},{r2t:.1f} {xC:.1f},{r2t:.1f} {xD:.1f},{r1t:.1f}' fill='none' stroke='{INK}' stroke-width='1.3'/>")
s.append(f"<polyline points='{xD:.1f},{r1b:.1f} {xC:.1f},{r2b:.1f} {xB:.1f},{r2b:.1f} {xA:.1f},{r1b:.1f}' fill='none' stroke='{INK}' stroke-width='1.3'/>")
ln(xA, r1t, xA, r1b, INK, 1.3); ln(xD, r1t, xD, r1b, INK, 1.3)
# axis
ln(xA, CY, xD, CY, GRAY, 1, "4 4")

# p and q: the diagonals of the held rectangle, crossing at m
s.append(f"<line x1='{xB:.1f}' y1='{r2t:.1f}' x2='{xC:.1f}' y2='{r2b:.1f}' stroke='{ORANGE}' stroke-width='1.7'/>")  # p
s.append(f"<line x1='{xB:.1f}' y1='{r2b:.1f}' x2='{xC:.1f}' y2='{r2t:.1f}' stroke='{GREEN}' stroke-width='1.7'/>")   # q
t(X(42), r2t-4, "p", 12, ORANGE, "600", "middle")
t(X(42), r2b+14, "q", 12, GREEN, "600", "middle")
# hub m at the waist
xm = X(60)
s.append(f"<circle cx='{xm:.1f}' cy='{CY:.1f}' r='10' fill='#ffffff' stroke='{GOLD}' stroke-width='2'/>")
s.append(f"<circle cx='{xm:.1f}' cy='{CY:.1f}' r='2.6' fill='none' stroke='{GOLD}' stroke-width='1'/>")

# q - p = held height, at the waist (left of hub)
xq = X(54)
ln(xq, r2t, xq, r2b, INK, 1.2, "", "a")
t(xq-8, CY+4, "q − p = 4", 12, INK, "600", "end")
# r labels
t(xA+6, (r1t+CY)/2, "r = 1", 11, INK, "600")
t(xB+8, r2t-6, "r = 2", 11, INK, "600")

# top spans 24 | 72 | 24
yd = r2t-26
for a,b,lab in [(0,24,"24"),(24,96,"72"),(96,120,"24")]:
    ln(X(a), yd, X(b), yd, SUB, 1, "", "a")
    t((X(a)+X(b))/2, yd-6, lab, 11, SUB, "normal", "middle")

# ticks on the line (dual labels)
for v,lab in [(0,"0"),(24,"24"),(60,"60 = N/4 = m = φ"),(96,"96 = N/2 − 24"),(120,"120 = N/2")]:
    ln(X(v), r2b+8, X(v), r2b+15, SUB, 1)
    t(X(v), r2b+30, lab, 10, SUB, "normal", "middle")
t(X(60), r2b+50, "N = 77 = 7 × 11", 11.5, INK, "600", "middle")

# 48 margin arrows at the ends
ym = r2b + 66
ln(xA, ym, xB, ym, GOLD, 1, "", "g"); ln(xC, ym, xD, ym, GOLD, 1, "", "g")
t(X(60), ym+16, "24 + 24 = 48 margin", 10.5, SUB, "normal", "middle")

s.append("</svg>")
open("/home/claude/view/overlay.svg","w").write("".join(s))
print("ok")
