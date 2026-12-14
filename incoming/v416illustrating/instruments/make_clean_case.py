#!/usr/bin/env python3
# The clean case, surface 4 (the fold), in the stable form.
# Numbers from the recorded computation (run_1t64rehbn3zk3h0pywpczfbdqx):
#   CLOSE: p,q 1025-bit, N 2049-bit, q-p=148, r=74, m = ceil(sqrt N) -> 0 Fermat steps.
#   FAR:   two independent 1024-bit primes, m - ceil(sqrt N) ~ 2^961 steps.
W, H = 1320, 560
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
GREEN, BLUE, AMBER, ORANGE = "#1a9e74", "#2f74d0", "#BA7517", "#e5652e"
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

t(24, 30, "Reading N — the fold (surface 4), the clean case", 14, INK, "600")
t(24, 48, "News from Natural Intelligence at Corus.me", 11.5, SUB)
t(24, 72, "Candidate middles m ≥ ⌈√N⌉; the true m has m² − N a square, and then p = m − r, q = m + r. Numbers from the recorded computation.", 11, INK, "600")

# the fold axis
ax0, ax1 = 120.0, 760.0
ay = 320.0
ln(ax0, ay, ax1, ay, INK, 1.2)
t(ax0, ay+40, "⌈√N⌉", 12, INK, "600", "middle")
t(ax0, ay+56, "step 0", 10, SUB, "normal", "middle")
for k in range(0,9):
    x = ax0 + k*((ax1-ax0)/12)
    ln(x, ay, x, ay+6, SUB, 1)
    if k: t(x, ay+20, f"+{k}", 9, SUB, "normal", "middle")

# CLOSE: the true m sits AT step 0 (0 Fermat steps) -> cone lands on the fold
s.append(f"<circle cx='{ax0:.1f}' cy='{ay:.1f}' r='6' fill='{GREEN}'/>")
s.append(f"<polygon points='{ax0:.1f},{ay:.1f} {(ax0-34):.1f},{(ay-90):.1f} {(ax0+34):.1f},{(ay-90):.1f}' fill='{GREEN}' fill-opacity='0.12' stroke='{GREEN}' stroke-width='1.3'/>")
t(ax0, ay-100, "CLOSE primes", 12, GREEN, "600", "middle")
t(ax0+44, ay-70, "the cone lands on the fold — m = ⌈√N⌉, 0 steps", 11, GREEN, "600", "start")
t(ax0+44, ay-54, "q − p = 148 · r = 74 · p = m − r · q = m + r (N 2049-bit)", 10.5, SUB, "normal", "start")

# the break to the FAR region
bx = ax1 + 20
ln(ax1, ay, bx, ay, INK, 1.2, "2 2")
ln(bx, ay, 1040, ay, GRAY, 1.2, "6 4", "a")
t((bx+1040)/2, ay-10, "≈ 2⁹⁶¹ steps", 12, GRAY, "600", "middle")
# far marker (off, gray)
s.append(f"<circle cx='1040' cy='{ay:.1f}' r='5' fill='{GRAY}'/>")
t(1040, ay-70, "FAR primes", 12, SUB, "600", "middle")
t(1040, ay-52, "the fold is ≈ 2⁹⁶¹ middles away", 10.5, SUB, "normal", "middle")
t(1040, ay-36, "— no cone lands: K29", 10.5, SUB, "normal", "middle")
# the K29 window band
s.append(f"<rect x='{(bx):.1f}' y='{(ay+14):.1f}' width='{(1040-bx):.1f}' height='16' fill='{AMBER}' fill-opacity='0.12'/>")
t((bx+1040)/2, ay+44, "the window of middles ≈ 2^512 wide after folding (K29)", 10, AMBER, "600", "middle")

# numbers panel
px = 120; py = 430
t(px, py, "From the recorded computation", 11.5, INK, "600")
t(px, py+18, "CLOSE (easy, Fermat): p, q 1025-bit · N 2049-bit · q−p = 148 · r = 74 · m − ⌈√N⌉ = 0", 10.5, GREEN, "600")
t(px, py+34, "FAR (hard, K29): two independent 1024-bit primes · q−p ≈ 2⁹⁹⁴ · m − ⌈√N⌉ ≈ 2⁹⁶¹ middles", 10.5, SUB)

# footer is/is-not
fy = 500
t(24, fy, "Is: on a known close-prime N the surface's cone lands exactly on the true fold — the geometry is validated (p = m−r, q = m+r, checked).", 11, INK, "600")
t(24, fy+16, "Is-not / K29: this is the easy case (close primes, Fermat). It does not move the hard case — far primes put the fold ≈ 2⁹⁶¹ away; the window stays ≈ 2^512 wide. No drawing closes it.", 11, INK)

s.append("</svg>")
open("/home/claude/view/clean_case.svg","w").write("".join(s))
print("ok")
