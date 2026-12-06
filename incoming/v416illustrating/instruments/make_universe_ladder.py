#!/usr/bin/env python3
# Prime universes as nexts — which exist. Line segments only, nothing added.
# u_n sits at 2^(n+1). Every fourth (u4,u8,u12,... ; exponent 2^(4k+1)) is
# same-existing and does NOT exist. The existing ones fall in triples = the rings.

W, H = 1240, 560
x0, x1 = 110, 1150
baseline = 270
E = list(range(2, 14))               # exponents 2..13  -> u1..u12
step = (x1 - x0) / (len(E) - 1)

S = 'stroke="black" fill="none"'
P = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']

def t(x, y, s, size=12, anchor="middle", weight="normal", style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')

t(40, 54, "Prime universes as nexts — which exist", 24, "start")
t(40, 84, "uₙ sits at 2ⁿ⁺¹; every fourth (u4, u8, u12 …) is same-existing and does not exist. The existing ones fall in triples — the rings.", 13, "start")

SUP = {2:"²",3:"³",4:"⁴",5:"⁵",6:"⁶",7:"⁷",8:"⁸",
       9:"⁹",10:"¹⁰",11:"¹¹",12:"¹²",13:"¹³"}

# baseline
P.append(f'<line x1="{x0-25}" y1="{baseline}" x2="{x1+25}" y2="{baseline}" {S} stroke-width="1.6"/>')

xs = {}
for idx, e in enumerate(E):
    x = x0 + idx*step; xs[e] = x
    n = e - 1
    exist = (e % 4 != 1)
    val = 2**e + 1
    if exist:
        P.append(f'<line x1="{x:.1f}" y1="{baseline-46}" x2="{x:.1f}" y2="{baseline+10}" {S} stroke-width="2"/>')
        t(x, baseline-72, f"u{n}", 14, weight="bold")
        t(x, baseline-52, f"2{SUP[e]}", 13)
        t(x, baseline+30, f"→ {val}", 12)
    else:
        P.append(f'<circle cx="{x:.1f}" cy="{baseline}" r="6" fill="white" stroke="black" stroke-width="1.6"/>')
        P.append(f'<line x1="{x:.1f}" y1="{baseline-22}" x2="{x:.1f}" y2="{baseline+22}" {S} stroke-width="1" stroke-dasharray="2,3"/>')
        t(x, baseline-72, f"u{n}", 13, style="italic")
        t(x, baseline-52, f"(2{SUP[e]})", 12, style="italic")
        t(x, baseline+30, "same-existing", 11, style="italic")
        t(x, baseline+46, "does not exist", 11, style="italic")

# ring brackets under the triples
triples = [(2,3,4,"ring 1"), (6,7,8,"ring 2"), (10,11,12,"ring 3")]
by = baseline + 92
for a,b,c,lab in triples:
    xa, xc = xs[a]-14, xs[c]+14
    P.append(f'<line x1="{xa:.1f}" y1="{by}" x2="{xc:.1f}" y2="{by}" {S} stroke-width="1.3"/>')
    P.append(f'<line x1="{xa:.1f}" y1="{by}" x2="{xa:.1f}" y2="{by-9}" {S} stroke-width="1.3"/>')
    P.append(f'<line x1="{xc:.1f}" y1="{by}" x2="{xc:.1f}" y2="{by-9}" {S} stroke-width="1.3"/>')
    mid = (xa+xc)/2
    arm = {"ring 1":"base 2³","ring 2":"2⁷","ring 3":"2¹¹ = N-fractal-2048"}[lab]
    t(mid, by+18, f"{lab}  ·  arm {arm}", 12)

P.append('</svg>')
open("/home/claude/view/universe_ladder.svg","w").write("\n".join(P))
print("wrote universe_ladder.svg")
