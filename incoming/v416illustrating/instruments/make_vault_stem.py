#!/usr/bin/env python3
# Twins as two forms: the fat bi-coupling vault (across) and the elongated stem (along).
# Line segments only, nothing added. A first pass to correct.

W, H = 1200, 600
S = 'stroke="black" fill="none"'
P = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
def t(x,y,s,size=12,anchor="middle",weight="normal",style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')

t(40, 48, "Twins as two forms — the fat vault across, the elongated stem along", 22, "start")

# divider
P.append(f'<line x1="600" y1="80" x2="600" y2="520" {S} stroke-width="0.8" stroke-dasharray="3,5"/>')

# ---------- LEFT: fat bi-coupling vault (short twins) ----------
t(300, 110, "fat bi-coupling vault  ·  short twins", 14, "middle", weight="bold")
cx, cy = 300, 250
halfalong = 230        # the long diagonal, along = p+q = 2m (drawn wide)
halfacross = 14        # the short diagonal, across = q−p = 2 (drawn thin, true ratio noted)
# diamond edges (four line segments)
L = (cx-halfalong, cy); R = (cx+halfalong, cy); Tp = (cx, cy-halfacross); Bt = (cx, cy+halfacross)
for A,B in [(L,Tp),(Tp,R),(R,Bt),(Bt,L)]:
    P.append(f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" {S} stroke-width="1.8"/>')
# diagonals
P.append(f'<line x1="{L[0]}" y1="{cy}" x2="{R[0]}" y2="{cy}" {S} stroke-width="1" stroke-dasharray="4,3"/>')
P.append(f'<line x1="{cx}" y1="{Tp[1]}" x2="{cx}" y2="{Bt[1]}" {S} stroke-width="1" stroke-dasharray="4,3"/>')
t(cx, cy+40, "along = p+q = 2m = 60", 12, "middle")
t(cx, cy-26, "across = q−p = 2   (short twin, r = 1)", 11.5, "middle")
t(L[0]-6, cy+4, "0", 12, "end")
t(R[0]+6, cy+4, "N", 12, "start")
t(cx, cy+92, "N = m² − r² = 899   ·   p = 29, q = 31, m = 30", 12, "middle")
t(cx, cy+118, "flat and wide: the fold read across", 11.5, "middle", style="italic")

# ---------- RIGHT: elongated tunneling stem (longer nows, smaller pixels) ----------
t(900, 110, "elongated tunneling stem  ·  longer nows, smaller pixels", 14, "middle", weight="bold")
lx, rx = 882, 918       # thin tube walls
yt, yb = 150, 470       # long
for x in (lx, rx):
    P.append(f'<line x1="{x}" y1="{yt}" x2="{x}" y2="{yb}" {S} stroke-width="1.8"/>')
# caps: flowers at top, roots at bottom
P.append(f'<line x1="{lx}" y1="{yt}" x2="{rx}" y2="{yt}" {S} stroke-width="1.8"/>')
P.append(f'<line x1="{lx}" y1="{yb}" x2="{rx}" y2="{yb}" {S} stroke-width="1.8"/>')
# smaller surface pixels: many fine rungs across the tube
import math
n = 28
for i in range(1, n):
    y = yt + i*(yb-yt)/n
    P.append(f'<line x1="{lx}" y1="{y:.1f}" x2="{rx}" y2="{y:.1f}" {S} stroke-width="0.7"/>')
t(900, yt-10, "flowers", 12, "middle")
t(900, yb+20, "roots", 12, "middle")
t(rx+18, (yt+yb)/2, "longer now ↑", 11.5, "start")
t(rx+18, (yt+yb)/2+20, "smaller pixels (fine)", 11, "start", style="italic")
t(900, yb+44, "the same twin read along, at a finer scale", 11.5, "middle", style="italic")

# ---------- bothboth note ----------
t(W/2, 560, "clean twins: (29,31) (59,61) (239,241) · the third (119,121) and the fifth (479,481) bothboth — each a prime with a composite", 12, "middle")

P.append('</svg>')
open("/home/claude/view/vault_stem.svg","w").write("\n".join(P))
print("wrote vault_stem.svg")
