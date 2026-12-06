#!/usr/bin/env python3
# A candidate, in the living language: the smallest bore, 7 and 11.
# Side view of 0 to 120; radius r=1 at the ends, held at r=2 across 24->96,
# the diameter there reading q - p = 4.
W, H = 1120, 560
x0, x1 = 90.0, 1010.0
def X(v): return x0 + (x1 - x0) * v / 120.0
CY = 300.0          # centerline
U = 34.0            # pixels per unit radius (r=1 -> 34, r=2 -> 68)
def TOP(r): return CY - r * U
def BOT(r): return CY + r * U

BLUE, INK, SUB, GRAY = "#2f74d0", "#202124", "#5f6368", "#9aa0a6"
s = []
def t(x, y, txt, size=11, fill=INK, w="normal", anchor="start"):
    s.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' font-weight='{w}' fill='{fill}' text-anchor='{anchor}'>{txt}</text>")

s.append(f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' font-family='Inter, Helvetica, Arial, sans-serif' font-size='13'>")
s.append(f"<rect width='{W}' height='{H}' fill='#ffffff'/>")

t(24, 30, "Two primes discovering: the smallest bore, 7 and 11", 15, INK, "600")
t(24, 50, "News from Natural Intelligence at Corus.me", 11.5, SUB)
t(24, 74, "A bore on the line 0 to 120: radius 1 at the ends, held at radius 2 across 24 to 96; the diameter there reads q − p = 4.", 11, INK, "600")
t(24, 90, "The smallest bore is 7 and 11 — the gap of 4. Nesting four bores is a transmissioning of transmissioning; one unit ring added takes the single (4) to four of four, 16.", 11, INK)

# the tube: top profile left->right, cubic opens 0->24 and closes 96->120
xA, xB, xC, xD = X(0), X(24), X(96), X(120)
top1, top2 = TOP(1), TOP(2)
bot1, bot2 = BOT(1), BOT(2)
mO = (xA + xB) / 2.0
mC = (xC + xD) / 2.0
path = (f"M {xA:.1f} {top1:.1f} "
        f"C {mO:.1f} {top1:.1f} {mO:.1f} {top2:.1f} {xB:.1f} {top2:.1f} "
        f"L {xC:.1f} {top2:.1f} "
        f"C {mC:.1f} {top2:.1f} {mC:.1f} {top1:.1f} {xD:.1f} {top1:.1f} "
        f"L {xD:.1f} {bot1:.1f} "
        f"C {mC:.1f} {bot1:.1f} {mC:.1f} {bot2:.1f} {xC:.1f} {bot2:.1f} "
        f"L {xB:.1f} {bot2:.1f} "
        f"C {mO:.1f} {bot2:.1f} {mO:.1f} {bot1:.1f} {xA:.1f} {bot1:.1f} Z")
s.append(f"<path d='{path}' fill='{BLUE}' fill-opacity='0.10' stroke='{BLUE}' stroke-width='1.5'/>")

# centerline
s.append(f"<line x1='{xA:.1f}' y1='{CY}' x2='{xD:.1f}' y2='{CY}' stroke='{GRAY}' stroke-width='1' stroke-dasharray='4 4'/>")

# the base line 0..120 with ticks
YL = 470
s.append(f"<line x1='{xA:.1f}' y1='{YL}' x2='{xD:.1f}' y2='{YL}' stroke='{INK}' stroke-width='1.1'/>")
for v in (0, 24, 60, 96, 120):
    s.append(f"<line x1='{X(v):.1f}' y1='{YL}' x2='{X(v):.1f}' y2='{YL+7}' stroke='{SUB}' stroke-width='1'/>")
    lab = "60 · waist" if v == 60 else ("24 · held" if v==24 else ("96 · held" if v==96 else str(v)))
    t(X(v), YL + 22, lab, 10, SUB, "normal", "middle")
# held span marker on the line
s.append(f"<line x1='{xB:.1f}' y1='{YL-5}' x2='{xC:.1f}' y2='{YL-5}' stroke='{BLUE}' stroke-width='2'/>")

# r=1 at an end (left)
s.append(f"<line x1='{xA:.1f}' y1='{top1:.1f}' x2='{xA:.1f}' y2='{CY:.1f}' stroke='{INK}' stroke-width='1' marker-start='url(#a)' marker-end='url(#a)'/>")
t(xA + 8, (top1+CY)/2, "r = 1", 11, INK, "600", "start")
# r=2 held, diameter 4 at the waist
xm = X(60)
s.append(f"<line x1='{xm:.1f}' y1='{top2:.1f}' x2='{xm:.1f}' y2='{bot2:.1f}' stroke='{INK}' stroke-width='1.2' marker-start='url(#a)' marker-end='url(#a)'/>")
t(xm + 10, CY - 6, "diameter 4", 12, INK, "600", "start")
t(xm + 10, CY + 12, "q − p = 4  (r = 2)", 11, INK, "normal", "start")

# the two primes
t(X(7), CY, "", 10)
s.append(f"<circle cx='{X(0):.1f}' cy='{CY:.1f}' r='4' fill='{INK}'/>")
s.append(f"<circle cx='{X(120):.1f}' cy='{CY:.1f}' r='4' fill='{INK}'/>")
t(X(0), CY - 14, "p = 7", 11, INK, "600", "middle")
t(X(120), CY - 14, "q = 11", 11, INK, "600", "middle")

# marker def
s.insert(1, "<defs><marker id='a' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M2 2 L5 5 L2 8' fill='none' stroke='#202124' stroke-width='1.2'/></marker></defs>")

# is / is-not footer
fy = 512
t(24, fy, "Is: the bore draws q − p = 4, the diameter of the held section, for the two primes 7 and 11 in hand.", 11, INK, "600")
t(24, fy + 16, "Is-not: the bore is drawn from 7 and 11; from the product 77 alone it is not reached — finding p and q from the product is the factoring, open.", 11, INK)

s.append("</svg>")
open("/home/claude/view/bore_7_11.svg", "w").write("".join(s))
print("wrote bore_7_11.svg")
