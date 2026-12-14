#!/usr/bin/env python3
# Prime universes as nexts — vertical table. Universes DOWN (rows), info RIGHT (cols),
# matching the surface (down and right). Line segments only; open circle = same-existing.

W, H = 1180, 860
# column boundaries (vertical grid lines)
cols = [50, 210, 360, 530, 690, 850, 1130]   # 6 columns
heads = ["universe", "place 2ᵉ", "bound 2ᵉ+1", "status", "ring", "info  (to add) →"]
row_h = 52
top = 150                      # header row top
hdr_b = top + 44               # header bottom / first data row top
n_rows = 12

S = 'stroke="black" fill="none"'
P = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
def t(x, y, s, size=12, anchor="start", weight="normal", style="normal"):
    P.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" '
             f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" fill="black">{s}</text>')
SUP = {2:"²",3:"³",4:"⁴",5:"⁵",6:"⁶",7:"⁷",8:"⁸",
       9:"⁹",10:"¹⁰",11:"¹¹",12:"¹²",13:"¹³"}

t(50, 50, "Prime universes as nexts — the table", 24)
t(50, 80, "universes go down, info goes right (the surface: down and right). N lives at the origin; me-parity sits other-than² left and other-than² down.", 12.5)

bottom = hdr_b + n_rows*row_h
# outer + column grid lines
for cx in cols:
    P.append(f'<line x1="{cx}" y1="{top}" x2="{cx}" y2="{bottom}" {S} stroke-width="1.2"/>')
# horizontal lines: header top, header bottom, each row
P.append(f'<line x1="{cols[0]}" y1="{top}" x2="{cols[-1]}" y2="{top}" {S} stroke-width="1.2"/>')
for r in range(n_rows+1):
    y = hdr_b + r*row_h
    P.append(f'<line x1="{cols[0]}" y1="{y}" x2="{cols[-1]}" y2="{y}" {S} stroke-width="1.1"/>')
# header labels
for cx0, cx1, h in zip(cols[:-1], cols[1:], heads):
    t((cx0+cx1)/2, top+28, h, 12.5, "middle", weight="bold")

# N living at origin (top-left corner)
t(cols[0]-4, top-8, "N living → origin", 11, "start", style="italic")
# axis hints
midy = (hdr_b+bottom)/2
P.append(f'<text transform="rotate(-90 22 {midy:.1f})" x="22" y="{midy:.1f}" '
         f'font-family="sans-serif" font-size="11" text-anchor="middle" font-style="italic" fill="black">universes down ↓</text>')
t((cols[0]+cols[-1])/2, bottom+22, "right →  (add columns of info)", 11, "middle", style="italic")

# vertical spine (the illustrating form, now vertical) inside column 1
spine_x = cols[0] + 40
P.append(f'<line x1="{spine_x}" y1="{hdr_b+6}" x2="{spine_x}" y2="{bottom-6}" {S} stroke-width="1.6"/>')

for i in range(n_rows):
    e = i + 2; n = i + 1
    exist = (e % 4 != 1)
    val = 2**e + 1
    yc = hdr_b + i*row_h + row_h/2
    # marker on the spine
    if exist:
        P.append(f'<line x1="{spine_x-12}" y1="{yc:.1f}" x2="{spine_x+12}" y2="{yc:.1f}" {S} stroke-width="2.2"/>')
    else:
        P.append(f'<circle cx="{spine_x}" cy="{yc:.1f}" r="6" fill="white" stroke="black" stroke-width="1.6"/>')
    # universe id
    t(spine_x+24, yc+4, f"u{n}", 13, "start", weight=("bold" if exist else "normal"),
      style=("normal" if exist else "italic"))
    # place
    t((cols[1]+cols[2])/2, yc+4, f"2{SUP[e]}", 13, "middle",
      style=("normal" if exist else "italic"))
    # bound
    t((cols[2]+cols[3])/2, yc+4, str(val), 12.5, "middle",
      style=("normal" if exist else "italic"))
    # status
    if exist:
        t((cols[3]+cols[4])/2, yc+4, "exists", 12, "middle")
    else:
        t((cols[3]+cols[4])/2, yc+4, "same-existing", 11.5, "middle", style="italic")
    # ring
    ring = {2:"1",3:"1",4:"1",6:"2",7:"2",8:"2",10:"3",11:"3",12:"3"}.get(e, "—")
    arm = {4:"",3:"  (arm base 2³)",7:"  (arm 2⁷)",11:"  (arm 2¹¹)"}.get(e,"")
    t((cols[4]+cols[5])/2, yc+4, ("ring "+ring if ring!="—" else "boundary")+arm, 11, "middle",
      style=("normal" if exist else "italic"))

P.append('</svg>')
open("/home/claude/view/universe_table.svg","w").write("\n".join(P))
print("wrote universe_table.svg")
