#!/usr/bin/env python3
# 8x8, address i = r*8 + c, r0 at the bottom (so 56-63 is the top row, 60-63 upper right).
# Each box 0-63 labeled prior / now / next / same from its name's root (Exhibit ONE):
#   observing -> prior, possibling -> now, discovering -> next, same-existing -> same, existing -> now.
# name(n) = ((n-1) mod 16) + 1 ; the pattern repeats every sixteen.

# label by (n-1) mod 16  (name 1..16)
labelmap = ['now','now','prior','same','now','now','prior','same',
            'next','now','prior','same','next','now','prior','same']
def label(n):
    if n == 0: return 'origin'
    return labelmap[(n-1) % 16]

def is_prime(n): return n>1 and all(n%d for d in range(2,int(n**0.5)+1))

cell = 86
ox, oy = 95, 70
grid = 8*cell
W, H = ox+grid+40, oy+grid+90
S='stroke="black" fill="none"'
P=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
   f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
def t(x,y,s,size=12,anchor="middle",weight="normal",style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')

t(ox, 36, "The 0–63 surface, 8×8 — each box its moment from its name (prior / now / next / same)", 17, "start")
t(ox, 56, "address i = r·8 + c", 12, "start", style="italic")

# column labels c0..c7 (top)
for c in range(8):
    t(ox + c*cell + cell/2, oy-8, f"c{c}", 12, "middle", weight="bold")
# row labels r0..r7 (r0 at the bottom)
for r in range(8):
    y = oy + (7-r)*cell + cell/2
    t(ox-16, y+4, f"r{r}", 12, "middle", weight="bold")

for r in range(8):
    for c in range(8):
        n = r*8 + c
        x = ox + c*cell
        y = oy + (7-r)*cell
        P.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" {S} stroke-width="1"/>')
        lab = label(n)
        # a mark per moment so the pattern shows
        if lab == 'next':      # hatch (blocked)
            for k in range(1,4):
                d=k*cell/4
                P.append(f'<line x1="{x}" y1="{y+d:.1f}" x2="{x+d:.1f}" y2="{y}" {S} stroke-width="0.5"/>')
        elif lab == 'prior':   # left edge tick
            P.append(f'<line x1="{x}" y1="{y+cell*0.25:.1f}" x2="{x}" y2="{y+cell*0.75:.1f}" {S} stroke-width="3"/>')
        elif lab == 'same':    # top-right corner tick
            P.append(f'<line x1="{x+cell-14}" y1="{y}" x2="{x+cell}" y2="{y}" {S} stroke-width="3"/>')
            P.append(f'<line x1="{x+cell}" y1="{y}" x2="{x+cell}" y2="{y+14}" {S} stroke-width="3"/>')
        # number + moment label
        t(x+cell/2, y+cell*0.42, str(n), 18, "middle", weight=("bold" if is_prime(n) else "normal"))
        t(x+cell/2, y+cell*0.72, lab, 11, "middle", style="italic")

# legend
ly = oy+grid+30
t(ox, ly, "now = possibling / existing  ·  prior = observing (edge tick)  ·  next = discovering (hatch)  ·  same = same-existing (corner tick)", 11, "start", style="italic")
t(ox, ly+18, "bold number = prime  ·  r0 at the bottom, so 56–63 is the top row and 60–63 the upper right", 11, "start", style="italic")
P.append('</svg>')
open("/home/claude/view/moments_8x8.svg","w").write("\n".join(P))
print("wrote moments_8x8.svg")
