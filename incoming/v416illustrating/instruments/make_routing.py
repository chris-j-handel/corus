#!/usr/bin/env python3
# The six prime connectors and the routing — literal, exactly as given. Line segments only.
# routing: 0 1 2 3 5 4 6 7 9 8   adds: 0 +1 +0 +1 +3 +0 +2 +3 +5 0
# primes among the routing (solid box): 0 1 2 3 5 7 ; non-primes (dashed): 4 6 8 9

routing = [0,1,2,3,5,4,6,7,9,8]
adds    = ["0","+1","+0","+1","+3","+0","+2","+3","+5","0"]
primes  = {0,1,2,3,5,7}

W, H = 1040, 420
x0, cw, gap = 70, 82, 10
boxy, boxh = 110, 54

S = 'stroke="black" fill="none"'
P = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
def t(x,y,s,size=12,anchor="middle",weight="normal",style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')

t(40,48,"The six prime connectors and the routing",23,"start")
t(40,76,"six prime connectors: 0 1 2 3 5 7  ·  stable-form connectors = five 0s along and five 0s across  ·  the routing adds up both directions",12.5,"start")

t(40, boxy+boxh/2+4, "routing", 12, "start", style="italic")
t(40, boxy+boxh+54, "add", 12, "start", style="italic")

for i,(v,a) in enumerate(zip(routing,adds)):
    x = x0 + i*(cw+gap)
    dash = '' if v in primes else ' stroke-dasharray="4,3"'
    P.append(f'<rect x="{x}" y="{boxy}" width="{cw}" height="{boxh}" {S} stroke-width="{2 if v in primes else 1.2}"{dash}/>')
    t(x+cw/2, boxy+boxh/2+7, str(v), 20, "middle", weight=("bold" if v in primes else "normal"))
    # add below each box
    t(x+cw/2, boxy+boxh+54, a, 16, "middle")

# both-directions note: the adds total 15 either way
tot = sum(int(a) for a in adds)
by = boxy+boxh+96
P.append(f'<line x1="{x0}" y1="{by}" x2="{x0+9*(cw+gap)+cw}" y2="{by}" {S} stroke-width="1"/>')
t(40, by+22, "both directions", 12, "start", style="italic")
t(x0+4.5*(cw+gap), by+22, f"←  adds up to {tot} either way  →", 13, "middle")

t(40, H-16, "solid box = prime connector (0 1 2 3 5 7) · dashed box = the between (4 6 8 9)", 11.5, "start", style="italic")
P.append('</svg>')
open("/home/claude/view/routing.svg","w").write("\n".join(P))
print("wrote routing.svg")
