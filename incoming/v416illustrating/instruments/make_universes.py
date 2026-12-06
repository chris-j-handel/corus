#!/usr/bin/env python3
# Prime universes as nexts — line segments only, nothing the math doesn't give.
# Frames drawn the same length (self-similar); the numbering grows finer = the x4.
# Extended: two more universes of next, to 2049 = 2^11+1 and 4*2048+1 = 2^13+1.

W, H = 1200, 1000
AX0, AX1 = 420, 1040           # axis span, same for every universe (self-similar frame)

def x_of(i, lo, hi):
    return AX0 + (i - lo) / (hi - lo) * (AX1 - AX0)

S = 'stroke="black" fill="none"'
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']

def text(x, y, s, size=12, anchor="start", weight="normal"):
    parts.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
                 f'text-anchor="{anchor}" font-weight="{weight}" fill="black">{s}</text>')

text(30, 56, "Prime universes as nexts", 26)
text(30, 86, "one form re-numbered — each universe ×4 numbering to the next and ×4 to the prior (the bi-coupling); the interleave of both chains steps ×2", 13)

def full_frame(y, key, lo, hi, naming, living):
    text(24, y-10, key, 15, weight="bold")
    text(24, y+12, naming, 12.5)
    parts.append(f'<line x1="{AX0}" y1="{y}" x2="{AX1}" y2="{y}" {S} stroke-width="1.6"/>')
    for i in range(lo, hi+1):
        x = x_of(i, lo, hi)
        if i == 0 and living:
            parts.append(f'<line x1="{x:.1f}" y1="{y-16}" x2="{x:.1f}" y2="{y+16}" {S} stroke-width="2.2"/>')
            text(x, y-22, "0 living", 11, "middle")
        elif key.startswith("stem") and i == 24:
            parts.append(f'<line x1="{x:.1f}" y1="{y-12}" x2="{x:.1f}" y2="{y+12}" {S} stroke-width="2"/>')
            text(x, y-17, "24 apex", 11, "middle")
        else:
            parts.append(f'<line x1="{x:.1f}" y1="{y-7}" x2="{x:.1f}" y2="{y+7}" {S} stroke-width="1.1"/>')
    labs = range(lo, hi+1) if hi-lo <= 17 else [lo, hi]
    for i in labs:
        text(x_of(i, lo, hi), y+29, str(i), 12, "middle")
    text(AX1+12, y+5, f"→ {hi}", 13)

def big_frame(y, key, hi, naming, quarter=None):
    # numbering too fine to resolve: draw the line, mark 0 living and the bound, name it.
    text(24, y-10, key, 15, weight="bold")
    text(24, y+12, naming, 12.5)
    parts.append(f'<line x1="{AX0}" y1="{y}" x2="{AX1}" y2="{y}" {S} stroke-width="1.6"/>')
    # 0 living
    parts.append(f'<line x1="{AX0}" y1="{y-16}" x2="{AX0}" y2="{y+16}" {S} stroke-width="2.2"/>')
    text(AX0, y-22, "0 living", 11, "middle")
    # bound tick
    parts.append(f'<line x1="{AX1}" y1="{y-16}" x2="{AX1}" y2="{y+16}" {S} stroke-width="2.2"/>')
    text(AX1+12, y+5, f"→ {hi}", 13)
    # quarter mark (the prior universe ends here = x4)
    if quarter is not None:
        xq = AX0 + 0.25*(AX1-AX0)
        parts.append(f'<line x1="{xq:.1f}" y1="{y-12}" x2="{xq:.1f}" y2="{y+12}" {S} stroke-width="1.6"/>')
        text(xq, y-17, quarter, 11, "middle")
    # numbering too fine to draw at this scale — say it in words, not stray ticks
    text((AX0+AX1)/2, y-10, "numbering too fine to resolve", 10.5, "middle")

# the small universes
full_frame(150, "U1   1–5",   1,  5,  "me-parity in all-parity  ·  no living, no orienting", False)
full_frame(300, "U2   0–9",   0,  9,  "bi-coupling me-parity  ·  other-than-all-parity", True)
full_frame(450, "U3   0–17",  0, 17,  "other-than-other-than-all-parity", True)
full_frame(600, "stem  0–59", 0, 59,  "first stem bound (small scale)", True)

# the gap: the bi-coupling continues by x4
gy = 695
parts.append(f'<line x1="{AX0}" y1="{gy}" x2="{AX1}" y2="{gy}" {S} stroke-width="1" stroke-dasharray="3,5"/>')
text((AX0+AX1)/2, gy-8, "⋯  the bi-coupling continues, ×4 each step  ⋯", 12, "middle")

# two more universes of next, at the working scale
big_frame(790, "next   0–2049", 2049,
          "2049 = 2¹¹ + 1  ·  N-fractal-2048 + 1  (end of ring 2)")
big_frame(930, "next   0–8193", 8193,
          "8193 = 4×2048 + 1 = 2¹³ + 1  ·  one ×4 beyond",
          quarter="2048 · prior ends (×4)")

# x4 bracket between the two big frames, on the right
bx = AX1 + 60
parts.append(f'<line x1="{bx}" y1="795" x2="{bx+10}" y2="795" {S} stroke-width="1.3"/>')
parts.append(f'<line x1="{bx+10}" y1="795" x2="{bx+10}" y2="925" {S} stroke-width="1.3"/>')
parts.append(f'<line x1="{bx+10}" y1="925" x2="{bx}" y2="925" {S} stroke-width="1.3"/>')
text(bx+15, 863, "×4", 14)

parts.append('</svg>')
open("/home/claude/view/universes.svg", "w").write("\n".join(parts))
print("wrote universes.svg")
