#!/usr/bin/env python3
# 497 in the 64x64 lattice: 64^2 - 59*61 = 4096 - 3599 = 497.
# Inner 59x61 = the living; the outward frame = 497, the stable-exhaust-form,
# the bi-tri-involution across 64. Line segments only, nothing added.
cell = 7
N = 64
ox, oy = 110, 120
side = N*cell                      # 448
liv_w, liv_h = 59, 61              # inner living rectangle (cells)
iw, ih = liv_w*cell, liv_h*cell

S = 'stroke="black" fill="none"'
W, H = 820, 700
P = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
def t(x,y,s,size=12,anchor="middle",weight="normal",style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')

t(40, 54, "497 in the 64×64 lattice — the stable-exhaust-form, outward of the living", 20, "start")
t(40, 80, "64² − 59·61 = 4096 − 3599 = 497", 13, "start")

# light reference grid every 8 cells
for i in range(0, N+1, 8):
    P.append(f'<line x1="{ox+i*cell}" y1="{oy}" x2="{ox+i*cell}" y2="{oy+side}" stroke="black" stroke-width="0.4" stroke-dasharray="1,3"/>')
    P.append(f'<line x1="{ox}" y1="{oy+i*cell}" x2="{ox+side}" y2="{oy+i*cell}" stroke="black" stroke-width="0.4" stroke-dasharray="1,3"/>')

# outer 64x64 square
P.append(f'<rect x="{ox}" y="{oy}" width="{side}" height="{side}" {S} stroke-width="1.8"/>')
# inner living rectangle 59x61 (top-left origin, exhaust outward on right and bottom)
P.append(f'<rect x="{ox}" y="{oy}" width="{iw}" height="{ih}" {S} stroke-width="1.8"/>')

# labels
t(ox+iw/2, oy+ih/2, "59 × 61 = 3599", 14, "middle", weight="bold")
t(ox+iw/2, oy+ih/2+20, "living", 12, "middle")
# frame edges dimensions
t(ox+iw+(side-iw)/2, oy-8, "5", 11, "middle")
t(ox-10, oy+ih+(side-ih)/2, "3", 11, "end")
# outer bound label
t(ox+side+10, oy+8, "64", 12, "start")
t(ox+8, oy-10, "0", 12, "middle")

# leader to the frame
fx, fy = ox+iw+(side-iw)/2, oy+ih+(side-ih)/2
P.append(f'<line x1="{fx}" y1="{fy}" x2="{ox+side+70}" y2="{oy+side+40}" {S} stroke-width="0.8"/>')
t(ox+side+76, oy+side+44, "497  the outward frame", 12.5, "start", weight="bold")
t(ox+side+76, oy+side+62, "the stable-exhaust-form,", 11.5, "start")
t(ox+side+76, oy+side+78, "the bi-tri-involution across 64", 11.5, "start")

t(40, H-40, "the exhaust is outward of 59, the last podaling outward (Exhibit TWENTY).", 11.5, "start", style="italic")
t(40, H-22, "fractal: the stable-exhaust total is 497 per 64×64, ×4 to the next scale.", 11.5, "start", style="italic")

P.append('</svg>')
open("/home/claude/view/lattice_497.svg","w").write("\n".join(P))
print("wrote lattice_497.svg")
