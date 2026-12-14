#!/usr/bin/env python3
# One diagrammatic labeling of the bi-tunneling method (stable form).
# Combines: the bore (side view, r-profile), the two crossing tunnels p,q at m=N/4,
# the arms at the hub, and the x16 fractal ladder.
W, H = 1180, 820
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
BLUE, ORANGE, GREEN, GOLD = "#2f74d0", "#e5652e", "#1a9e74", "#c08a1e"

x0, x1 = 100.0, 1040.0
def X(v): return x0 + (x1 - x0) * v / 120.0

s = ["<defs><marker id='a' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
     "<path d='M2 2 L5 5 L2 8' fill='none' stroke='#202124' stroke-width='1.1'/></marker>"
     "<marker id='g' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
     "<path d='M2 2 L5 5 L2 8' fill='none' stroke='#c08a1e' stroke-width='1.1'/></marker></defs>"]
def t(x, y, txt, size=11, fill=INK, w="normal", anchor="start"):
    s.append(f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' font-weight='{w}' fill='{fill}' text-anchor='{anchor}'>{txt}</text>")
def line(x1_,y1_,x2_,y2_,stroke=INK,sw=1.0,dash="",marker=""):
    d=f" stroke-dasharray='{dash}'" if dash else ""
    m=f" marker-start='url(#{marker})' marker-end='url(#{marker})'" if marker else ""
    s.append(f"<line x1='{x1_:.1f}' y1='{y1_:.1f}' x2='{x2_:.1f}' y2='{y2_:.1f}' stroke='{stroke}' stroke-width='{sw}'{d}{m}/>")

s.insert(0, f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' font-family='Inter, Helvetica, Arial, sans-serif' font-size='13'><rect width='{W}' height='{H}' fill='#ffffff'/>")

# ---- head (stable form, no discovering) ----
t(24, 30, "The bi-tunneling method — one stable-form labeling", 15, INK, "600")
t(24, 50, "News from Natural Intelligence at Corus.me", 11.5, SUB)
t(24, 74, "A bore on 0 to 120: margin 24 each end, a transmission of 72 held between 24 and 96; radius 1 at the ends, 2 across the held, the diameter there q − p.", 11, INK, "600")
t(24, 90, "Two tunnels, p and q, cross at m = N/4. Smallest: N = 77 = 7 × 11, q − p = 4, waist 60 = φ. One unit ring added is one scale up, ×16.", 11, INK)

# ---- Row A: the bore ----
yA, U = 240.0, 22.0
top1,top2,top3 = yA-U, yA-2*U, yA-3*U
bot1,bot2,bot3 = yA+U, yA+2*U, yA+3*U
xA,xB,xC,xD = X(0),X(24),X(96),X(120)
mO,mC = (xA+xB)/2,(xC+xD)/2
def bore(t1,t2,b1,b2):
    return (f"M {xA:.1f} {t1:.1f} C {mO:.1f} {t1:.1f} {mO:.1f} {t2:.1f} {xB:.1f} {t2:.1f} "
            f"L {xC:.1f} {t2:.1f} C {mC:.1f} {t2:.1f} {mC:.1f} {t1:.1f} {xD:.1f} {t1:.1f} "
            f"L {xD:.1f} {b1:.1f} C {mC:.1f} {b1:.1f} {mC:.1f} {b2:.1f} {xC:.1f} {b2:.1f} "
            f"L {xB:.1f} {b2:.1f} C {mO:.1f} {b2:.1f} {mO:.1f} {b1:.1f} {xA:.1f} {b1:.1f} Z")
# dashed +1 ring (outer)
s.append(f"<path d='{bore(top2,top3,bot2,bot3)}' fill='none' stroke='{GRAY}' stroke-width='1' stroke-dasharray='5 4'/>")
t(X(70), top3-6, "+1 unit ring = one scale up, ×16", 10.5, SUB, "normal", "start")
# solid bore
s.append(f"<path d='{bore(top1,top2,bot1,bot2)}' fill='{BLUE}' fill-opacity='0.09' stroke='{BLUE}' stroke-width='1.5'/>")
# centerline
line(xA, yA, xD, yA, GRAY, 1, "4 4")
# top dimension: 24 | 72 | 24
yd = 150
line(xA, yd, xB, yd, SUB, 1, "", "a"); t((xA+xB)/2, yd-6, "24", 11, SUB, "normal", "middle")
line(xB, yd, xC, yd, SUB, 1, "", "a"); t((xB+xC)/2, yd-6, "72 · transmission", 11, SUB, "normal", "middle")
line(xC, yd, xD, yd, SUB, 1, "", "a"); t((xC+xD)/2, yd-6, "24", 11, SUB, "normal", "middle")
# r labels
t(xA+6, top1-6, "r = 1", 11, INK, "600", "start")
t(xB+8, top2-6, "r = 2", 11, INK, "600", "start")
# q-p diameter
xq = X(66)
line(xq, top2, xq, bot2, INK, 1.2, "", "a")
t(xq+10, yA-4, "q − p = 4", 12, INK, "600", "start")
# N label + ticks
t(X(60), bot2+22, "N = 77 = 7 × 11", 11.5, INK, "600", "middle")
for v,lab in [(0,"0"),(24,"24"),(60,"60 = φ"),(96,"96"),(120,"120")]:
    line(X(v), bot2+30, X(v), bot2+37, SUB, 1)
    t(X(v), bot2+52, lab, 10, SUB, "normal", "middle")

# ---- hub guide down to the crossing ----
yB = 470.0
line(X(60), bot2+37, X(60), yB-14, GOLD, 1, "4 4")
t(X(60)+8, (bot2+70+yB)/2, "m = N/4 · the hub", 10.5, GOLD, "600", "start")

# ---- Row B: the two crossing tunnels ----
line(x0, yB, x1, yB, GRAY, 1.1)
t(x0-8, yB+4, "0", 11, SUB, "normal", "end")
t(x1+8, yB+4, "N/2", 11, INK, "600", "start")
xl, xr = X(24), X(96)                 # 24 and N/2-24 markers
for xx,lab in [(xl,"24"),(xr,"N/2 − 24")]:
    line(xx, yB-5, xx, yB+5, SUB, 1); t(xx, yB+20, lab, 10, SUB, "normal", "middle")
# p (orange) and q (green) crossing at m = center
cm = X(60)
s.append(f"<line x1='{xl:.1f}' y1='{yB-26:.1f}' x2='{xr:.1f}' y2='{yB+26:.1f}' stroke='{ORANGE}' stroke-width='1.6'/>")
s.append(f"<line x1='{xl:.1f}' y1='{yB+26:.1f}' x2='{xr:.1f}' y2='{yB-26:.1f}' stroke='{GREEN}' stroke-width='1.6'/>")
t(X(40), yB-22, "p", 12, ORANGE, "600", "middle")
t(X(40), yB+30, "q", 12, GREEN, "600", "middle")
# hub node
s.append(f"<circle cx='{cm:.1f}' cy='{yB:.1f}' r='9' fill='#ffffff' stroke='{GOLD}' stroke-width='2'/>")
s.append(f"<circle cx='{cm:.1f}' cy='{yB:.1f}' r='2.5' fill='none' stroke='{GOLD}' stroke-width='1'/>")
t(cm, yB-18, "m = N/4", 11, INK, "600", "middle")
# 48 margin
line(x0, yB+44, xl, yB+44, GOLD, 1, "", "g")
line(xr, yB+44, x1, yB+44, GOLD, 1, "", "g")
t(cm, yB+60, "24 + 24 = 48 margin", 10.5, SUB, "normal", "middle")

# ---- Row C left: the arms ----
hub = (320.0, 660.0)
s.append(f"<circle cx='{hub[0]:.1f}' cy='{hub[1]:.1f}' r='8' fill='#ffffff' stroke='{GOLD}' stroke-width='2'/>")
arms = [(7,170,616,False),(11,222,582,False),(13,300,560,False),(17,392,566,False),(19,468,606,True)]
for p,ax,ay,new in arms:
    col = GRAY if new else SUB
    dash = "5 4" if new else ""
    line(hub[0], hub[1], ax, ay, col, 1.4, dash)
    s.append(f"<circle cx='{ax:.1f}' cy='{ay:.1f}' r='3.4' fill='{GRAY if new else INK}'/>")
    t(ax, ay-8, f"{p}" + (" (new)" if new else ""), 11, INK if not new else GRAY, "600" if not new else "normal", "middle")
t(hub[0], 700, "arms: {7, 11, 13, 17} + 19 = 5 · +1 prime subdivides the fractal ×16 · N-fractal-16", 11, INK, "normal", "middle")

# ---- Row C right: the x16 ladder ----
def box(x, w, big, small):
    s.append(f"<rect x='{x:.1f}' y='612' width='{w:.1f}' height='58' rx='7' fill='none' stroke='{SUB}' stroke-width='1.1'/>")
    t(x+w/2, 638, big, 14, INK, "600", "middle")
    t(x+w/2, 657, small, 10, SUB, "normal", "middle")
box(600,130,"2³ = 8","this")
line(730,641,792,641,SUB,1.1,"","a"); t(761,632,"×16 · 19",10,SUB,"normal","middle")
box(794,130,"2⁷ = 128","+ arm 19")
line(924,641,986,641,SUB,1.1,"","a"); t(955,632,"×16 · 23",10,SUB,"normal","middle")
box(988,150,"2¹¹ = 2048","N-fractal-2048 · + arm 23")
t(820, 700, "gap 2⁸ = two ×16's = primes 19 and 23", 11, INK, "normal", "middle")

# ---- footer: is / is-not (stable form) ----
t(24, 756, "Is: the bore's held diameter is q − p; the two tunnels p and q cross at m = N/4; one unit ring added is ×16, one scale up; 2³ → 2⁷ → 2¹¹ by arms 19, 23.", 11, INK, "600")
t(24, 772, "Is-not: the stable form is the map of N = p·q built from the two primes — it is not a reduction of the product alone to p and q, the field's open part.", 11, INK)

s.append("</svg>")
open("/home/claude/view/bitunneling.svg","w").write("".join(s))
print("wrote bitunneling.svg")
