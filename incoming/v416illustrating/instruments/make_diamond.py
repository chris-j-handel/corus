#!/usr/bin/env python3
# Link 22, "The diamond on 0-N", from the spine (The stable forming method).
# Through 0: along = number line, across = u's line. length along = p+q = 2m,
# width across = q-p = 2r, along^2 - across^2 = 4N. Fold: N = m^2 - r^2.
# Smallest: N=77=7x11, m=(p+q)/2=9, r=(q-p)/2=2.  Line segments only.
p, q = 7, 11
m, r = (p+q)//2, (q-p)//2          # 9, 2
N = p*q                            # 77
along, across = p+q, q-p           # 18, 4

W, H = 1120, 470
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
ORANGE, GREEN, GOLD = "#e5652e", "#1a9e74", "#c08a1e"
cx, cy = 560.0, 250.0
PU = 34.0                          # px per unit
Lx, Rx = cx - m*PU, cx + m*PU      # along vertices (+/- m)
Ty, By = cy - r*PU, cy + r*PU      # across vertices (+/- r)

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

t(24, 28, "The diamond on 0–N — link 22, the stable forming method", 14, INK, "600")
t(24, 46, "Through 0: along = the number line, across = u's line. Length along = p + q = 2m, width across = q − p = 2r, along² − across² = 4N. Fold: N = m² − r².", 11, SUB)

# the two orthogonal lines through 0 (extended past the diamond)
ln(Lx-50, cy, Rx+50, cy, GRAY, 1, "4 4")      # along
ln(cx, Ty-40, cx, By+40, GRAY, 1, "4 4")       # across
t(Rx+56, cy+4, "along", 11, SUB, "normal", "start")
t(cx+8, Ty-46, "across (u)", 11, SUB, "normal", "start")
t(cx-8, cy+16, "0", 11, SUB, "normal", "end")

# the diamond (line segments)
s.append(f"<polygon points='{Lx:.1f},{cy:.1f} {cx:.1f},{Ty:.1f} {Rx:.1f},{cy:.1f} {cx:.1f},{By:.1f}' "
         f"fill='none' stroke='{INK}' stroke-width='1.4'/>")
# vertices
for X,Y in [(Lx,cy),(Rx,cy),(cx,Ty),(cx,By)]:
    s.append(f"<circle cx='{X:.1f}' cy='{Y:.1f}' r='3.4' fill='{INK}'/>")

# half-diagonals: m (center->right) and r (center->top)
ln(cx, cy-10, Rx, cy-10, INK, 1, "", "a"); t((cx+Rx)/2, cy-16, f"m = {m}", 11, INK, "600", "middle")
ln(cx+10, cy, cx+10, Ty, INK, 1, "", "a");  t(cx+16, (cy+Ty)/2, f"r = {r}", 11, INK, "600", "start")
# full diagonals labelled on the figure
t(cx, By+28, f"along = p + q = 2m = {along}", 11.5, INK, "600", "middle")
t(Lx-56, cy+4, f"across = q − p = 2r = {across}", 11.5, INK, "600", "end")

# p and q derived (text block, right)
bx = 940
t(bx, 110, "From the diamond:", 11.5, INK, "600")
t(bx, 132, f"p = m − r = {p}", 11)
t(bx, 150, f"q = m + r = {q}", 11)
t(bx, 168, f"N = m² − r² = {N}", 11)
t(bx, 186, f"along² − across² = {along**2-across**2} = 4N", 10.5, SUB)
t(bx, 210, "p at turn p, q at turn q,", 10.5, SUB)
t(bx, 226, "by ±u on the crossing lines", 10.5, SUB)
t(bx, 242, "(Joining at u, link 15).", 10.5, SUB)

# footer: is / is-not (stable form), with the spine's open frontier
fy = 400
t(24, fy, "Is (spine, v415 rigor, link 22): along² − across² = 4N; m = (p+q)/2; r = (q−p)/2; across by u at turn r is m; checked 73 of 73 N below 400.", 11, INK, "600")
t(24, fy+16, "Is-not: m is not N/4 — for 77, m = 9, N/4 = 19.25. The reach from N alone at N-fractal-2048 stays open: the window of middles ~512 wide, K29.", 11, INK)

s.append("</svg>")
open("/home/claude/view/diamond.svg","w").write("".join(s))
print("ok", p,q,m,r,N,along,across)
