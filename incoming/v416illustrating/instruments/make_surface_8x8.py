#!/usr/bin/env python3
# The 0-63 surface, 8x8 (0-7 rows and columns), row 0 at the bottom.
# now = 1-8,17-24,33-40,49-56 ; next = 9-16,25-32,41-48,57-63 (the second eight of every sixteen).
# Primes ringed. 60-63 the last nexts, upper right. Line segments only.

def is_prime(n): return n>1 and all(n%d for d in range(2,int(n**0.5)+1))
def is_next(n):  return n>=1 and ((n-1)//8)%2==1          # second eight of each sixteen
squares = {0,1,4,9,16,25,36,49}

cell = 74
ox, oy = 90, 60
grid = 8*cell

S='stroke="black" fill="none"'
P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{ox*2+grid}" height="{oy+grid+120}" viewBox="0 0 {ox*2+grid} {oy+grid+120}">',
   f'<rect x="0" y="0" width="{ox*2+grid}" height="{oy+grid+120}" fill="white"/>']
def t(x,y,s,size=12,anchor="middle",weight="normal",style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')

t(ox, 40, "The 0–63 surface — 8×8, the nexts blocked out (second eight of every sixteen)", 18, "start")

for r in range(8):            # r=0 bottom
    for c in range(8):
        n = r*8 + c
        x = ox + c*cell
        y = oy + (7-r)*cell    # row 0 at the bottom
        P.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" {S} stroke-width="1"/>')
        if is_next(n):
            # blocked cell: hatch with a few line segments
            for k in range(1,5):
                d = k*cell/5
                P.append(f'<line x1="{x}" y1="{y+d:.1f}" x2="{x+d:.1f}" y2="{y}" {S} stroke-width="0.6"/>')
                P.append(f'<line x1="{x+cell-d:.1f}" y1="{y+cell}" x2="{x+cell}" y2="{y+cell-d:.1f}" {S} stroke-width="0.6"/>')
        if is_prime(n):
            P.append(f'<circle cx="{x+cell/2}" cy="{y+cell*0.40}" r="{cell*0.30:.1f}" {S} stroke-width="1.4"/>')
        if n in squares and n not in (0,1):
            P.append(f'<line x1="{x}" y1="{y}" x2="{x+12}" y2="{y}" {S} stroke-width="2.4"/>')
            P.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+12}" {S} stroke-width="2.4"/>')
        t(x+cell/2, y+cell*0.46, str(n), 15, "middle", weight=("bold" if is_prime(n) else "normal"))
        lab = "prime" if is_prime(n) else ("next" if is_next(n) else "now")
        t(x+cell/2, y+cell-10, lab, 8.5, "middle", style="italic")

# the 60-63 band, upper right
x0 = ox + 4*cell; y0 = oy
P.append(f'<rect x="{x0}" y="{y0}" width="{4*cell}" height="{cell}" {S} stroke-width="2.4"/>')
t(x0+2*cell, y0-6, "60 61 62 63 — outside now (the top-right band)", 11.5, "middle")

t(ox, oy+grid+40, "ringed = prime · hatched = next (blocked) · corner-tick = a square (25, 49) · row 0 at the bottom, so 56–63 is the top row", 11, "start", style="italic")
t(ox, oy+grid+60, "plain now/next combs by row; the jagged arc comes from winding the living me-parity torus, cell(n) = (n mod p, n mod q).", 11, "start", style="italic")
P.append('</svg>')
open("/home/claude/view/surface_8x8.svg","w").write("\n".join(P))
print("wrote surface_8x8.svg")
