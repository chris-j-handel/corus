#!/usr/bin/env python3
# The scale ladder resolved: a ring is one nibble (2^4 = four binary places 3,2,1,0).
# 12 binary places 0..11 in three nibbles: base 2^3, +arm 19 -> 2^7, +arm 23 -> 2^11 = 2048.
# Line segments only.
W, H = 1140, 400
INK, SUB, GRAY = "#202124", "#5f6368", "#9aa0a6"
BLUE, ORANGE, GREEN = "#2f74d0", "#e5652e", "#1a9e74"
x0, cw = 92.0, 85.0
def X(i): return x0 + i*cw
CY, CH = 150.0, 56.0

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

t(24, 28, "The scale ladder — a ring is one nibble: 2⁴ = four binary places 3·2·1·0", 14, INK, "600")
t(24, 46, "Twelve places of the 0s and 1s (link 18, place t = 2ᵗ). Three nibbles: base 2³, +arm 19 → 2⁷, +arm 23 → 2¹¹. Each nibble is ×16.", 11, SUB)

nib_cols = [GRAY, ORANGE, GREEN]
# 12 cells, place i (0..11), left=0 .. right=11
for i in range(12):
    x = X(i)
    s.append(f"<rect x='{x:.1f}' y='{CY:.1f}' width='{cw:.1f}' height='{CH:.1f}' fill='none' stroke='{INK}' stroke-width='1'/>")
    # global place above
    t(x+cw/2, CY-8, f"t = {i}", 10, SUB, "normal", "middle")
    # local place within its nibble (the four moments 3,2,1,0): local = i mod 4
    local = i % 4
    t(x+cw/2, CY+CH/2+5, f"{local}", 15, nib_cols[i//4], "600", "middle")
# nibble tops: t=3,7,11 -> 2^3, 2^7, 2^11
tops = [(3,"2³ = 8"),(7,"2⁷ = 128"),(11,"2¹¹ = 2048")]
for ti,lab in tops:
    x = X(ti)+cw/2
    s.append(f"<circle cx='{x:.1f}' cy='{CY:.1f}' r='3.4' fill='{INK}'/>")
    t(x, CY-26, lab, 11.5, INK, "600", "middle")

# nibble brackets below
labels = [("ring 0 · base · the three legs 2·p·q", GRAY),
          ("ring 1 · +arm 19 · ×16", ORANGE),
          ("ring 2 · +arm 23 · ×16 · N-fractal-2048", GREEN)]
yb = CY+CH+18
for n in range(3):
    xa, xb = X(n*4), X(n*4+4)
    ln(xa+3, yb, xb-3, yb, labels[n][1], 1.4)
    ln(xa+3, yb-4, xa+3, yb+4, labels[n][1], 1.4)
    ln(xb-3, yb-4, xb-3, yb+4, labels[n][1], 1.4)
    t((xa+xb)/2, yb+18, labels[n][0], 10.5, labels[n][1], "600", "middle")
    t((xa+xb)/2, yb+34, "four places = ×16 = 2⁴", 10, SUB, "normal", "middle")

# scaling arrows between nibble tops
for a,b,lab in [(3,7,"+1 nibble · ×16"),(7,11,"+1 nibble · ×16")]:
    xa, xb = X(a)+cw/2, X(b)+cw/2
    ln(xa+10, CY-44, xb-10, CY-44, SUB, 1, "", "a")
    t((xa+xb)/2, CY-50, lab, 10, SUB, "normal", "middle")

# the 11 - 8 = 3 note
t(24, 320, "11 − 8 = 3: take the two rings (two nibbles, +8) off place 11 and you are back at the base exponent 3, whose own places are 3·2·1·0.", 11, INK, "600")
# footer honest
t(24, 346, "Is: a ring = one nibble (2⁴, four places 3·2·1·0); 2³ + two nibbles = 2¹¹; the ladder is the 0s and 1s in nibbles.", 11, INK, "600")
t(24, 362, "Is-not / possibling: this is the scale label reaching 2¹¹. Reaching p and q there from N alone is K29, open — the nibble-count does not close it.", 11, INK)

s.append("</svg>")
open("/home/claude/view/nibble_ladder.svg","w").write("".join(s))
print("ok")
