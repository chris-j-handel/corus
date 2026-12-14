#!/usr/bin/env python3
# The universe of 64 (0-63), 8x8. r0 at the bottom, c0..c7, address i = r*8 + c.
# Living locations lower-left; the vertex / exhaust upper-right, walled by a jagged arc
# (the 80th's vertex, the 73rd's crossing-spiral). Each box: its number + its moment.
# A DRAFT to do-no-harm improve: the arc is a first staircase, to be jagged by the prime gaps.

labelmap = ['now','now','prior','same','now','now','prior','same',
            'next','now','prior','same','next','now','prior','same']
def moment(n):
    if n == 0: return 'opening'
    return labelmap[(n-1) % 16]
def is_prime(n): return n>1 and all(n%d for d in range(2,int(n**0.5)+1))
def exhaust(r,c): return (r + c) >= 11          # upper-right vertex, includes 60-63

cell = 84
ox, oy = 95, 72
grid = 8*cell
W, H = ox+grid+40, oy+grid+96
S='stroke="black" fill="none"'
P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
   f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
def t(x,y,s,size=12,anchor="middle",weight="normal",style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')

t(ox, 34, "The universe of 64 — the living locations, and the vertex walled in the upper right", 17, "start")
t(ox, 54, "0–63, address i = r·8 + c · a draft to improve", 12, "start", style="italic")

for c in range(8): t(ox+c*cell+cell/2, oy-8, f"c{c}", 12, "middle", weight="bold")
for r in range(8): t(ox-16, oy+(7-r)*cell+cell/2+4, f"r{r}", 12, "middle", weight="bold")

def X(c): return ox + c*cell
def Y(r): return oy + (7-r)*cell

for r in range(8):
    for c in range(8):
        n = r*8 + c
        x, y = X(c), Y(r)
        P.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" {S} stroke-width="1"/>')
        if exhaust(r,c):                       # vertex / exhaust: hatch
            for k in range(1,5):
                d=k*cell/5
                P.append(f'<line x1="{x}" y1="{y+d:.1f}" x2="{x+d:.1f}" y2="{y}" {S} stroke-width="0.5"/>')
        if is_prime(n):
            P.append(f'<circle cx="{x+cell/2}" cy="{y+cell*0.38}" r="{cell*0.27:.1f}" {S} stroke-width="1.3"/>')
        t(x+cell/2, y+cell*0.44, str(n), 16, "middle", weight=("bold" if is_prime(n) else "normal"))
        t(x+cell/2, y+cell*0.74, moment(n), 10.5, "middle", style="italic")

# the jagged arc: bold boundary between living and vertex (where exhaust meets living, left/below edges)
for r in range(8):
    for c in range(8):
        if exhaust(r,c):
            # left edge if the cell to the left is living
            if c==0 or not exhaust(r,c-1):
                P.append(f'<line x1="{X(c)}" y1="{Y(r)}" x2="{X(c)}" y2="{Y(r)+cell}" {S} stroke-width="3"/>')
            # bottom edge if the cell below is living
            if r==0 or not exhaust(r-1,c):
                P.append(f'<line x1="{X(c)}" y1="{Y(r)+cell}" x2="{X(c)+cell}" y2="{Y(r)+cell}" {S} stroke-width="3"/>')

ly = oy+grid+34
t(ox, ly, "hatched + heavy line = the vertex (the nexts blocked), walling the upper right  ·  ringed = prime  ·  r0 at the bottom", 11, "start", style="italic")
t(ox, ly+18, "moment under each number is its name's: now / prior / next / same.  The arc is a first staircase — to be jagged by the prime gaps.", 11, "start", style="italic")
P.append('</svg>')
open("/home/claude/view/surface_draft.svg","w").write("\n".join(P))
print("wrote surface_draft.svg")
