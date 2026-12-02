"""Draws one drawing of the illustration as a widget's one-line JSX, and its words for the word checks.

    python3 make_twins_and_a_third.py
    python3 jsx_to_svg.py twins_and_a_third.widget.txt OUT.svg
"""
import math
def isprime(n): return n >= 2 and all(n % d for d in range(2, n))
out = []; w = out.append
texts = []; fits = []
def est(words, size, weight):
    return len(words) * size * (0.58 if weight else 0.55)
def T(tid, x, y, words, size=11, weight=None, fill='quiet', anchor=None, room=None):
    a = f" textAnchor='{anchor}'" if anchor else ''
    wt = f" fontWeight='{weight}'" if weight else ''
    texts.append(words)
    if room:
        fits.append((tid, round(est(words, size, weight)), room))
    return f"<text data-claude-text-id='{tid}' x='{x}' y='{y}'{a} fontSize='{size}'{wt} fill={{{fill}}}>{words}</text>"
TITLE = "Twin primes and a third number, on a six's surface"
H = 652
w("export default () => { const ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', edge = 'var(--cds-chart-axis)', rule = 'var(--cds-chart-grid)', tint = 'var(--cds-chart-reference-tint)', odd = 'var(--cds-chart-categorical-1)', even = 'var(--cds-chart-categorical-2)';")
w(" const cell = (x, y, col, p) => <rect x={x} y={y} width='40' height='18' rx='4' fill={p ? col : 'none'} fillOpacity={p ? 0.2 : 0} stroke={col} strokeWidth='1.25'/>;")
w(f" return <svg viewBox='0 0 760 {H}' role='img' aria-label={{`{TITLE}`}} fontSize='13'>")
w(T('title', 24, 30, TITLE, 15, 600, 'ink', None, 712))
w(T('subtitle', 24, 50, "decided at all numbers at Lean's kernel, no library; gone through below 100; open past it in the field", 11.5, None, 'quiet', None, 712))
# the surface from above: a ring of six meridians, 0 at the front, 3 across from it
CX, CY, R = 64, 124, 32
w("<g data-claude-anchor='from-above'>")
w(f"<circle cx='{CX}' cy='{CY}' r='{R}' fill='none' stroke={{edge}} strokeWidth='1.25'/>")
for m in range(6):
    ang = math.radians(90 - 60 * m)
    x = CX + R * math.cos(ang); y = CY + R * math.sin(ang)
    col = 'odd' if m % 2 else 'even'
    prime_place = m in (1, 5)
    if m == 3:
        w(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='10' fill={{tint}} stroke={{{col}}} strokeWidth='1.5'/>")
    else:
        w(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='10' fill={{{col if prime_place else 'tint'}}} fillOpacity={{{0.2 if prime_place else 1}}} stroke={{{col}}} strokeWidth='1.5'/>")
    w(T(f'ring-{m}', f'{x:.1f}', f'{y + 4:.1f}', str(m), 11, 600, 'ink', 'middle'))
w(T('above-1', 112, 106, "A six's surface, from above:", 11.5, 600, 'ink', None, 228))
w(T('above-2', 112, 122, 'six meridians round it, 0 to 5;', 11, None, 'quiet', None, 228))
w(T('above-3', 112, 138, '5 and 1 beside the 0,', 11, None, 'quiet', None, 228))
w(T('above-4', 112, 154, '3 across from it.', 11, None, 'quiet', None, 228))
w("</g>")
# the surface laid open: a turn a six, meridians 3 4 5 0 1 2, its edges meeting
X0, P, CW, CH, RP, Y1 = 52, 44, 40, 18, 22, 200
ORDER = [3, 4, 5, 0, 1, 2]
TURNS = 17
w("<g data-claude-anchor='laid-open'>")
w(f"<rect x='{X0 - 2}' y='{Y1 - 20}' width='{CW + 4}' height='{TURNS * RP + 22}' rx='6' fill={{tint}}/>")
w(T('turn-head', 34, Y1 - 6, 'turn', 10, None, 'quiet', 'middle'))
for i, m in enumerate(ORDER):
    w(T(f'head-{m}', X0 + i * P + CW // 2, Y1 - 6, str(m), 12, 700, 'ink', 'middle'))
twin_rows = []; nums = []
for k in range(1, TURNS + 1):
    y = Y1 + (k - 1) * RP
    w(T(f'turn-{k}', 34, y + 13, str(k), 10, None, 'quiet', 'middle'))
    for i, m in enumerate(ORDER):
        n = 6 * k + (m if m <= 2 else m - 6)
        col = 'odd' if n % 2 else 'even'
        pr = isprime(n)
        x = X0 + i * P
        w("{cell(%d, %d, %s, %d)}" % (x, y, col, 1 if pr else 0))
        nums.append((n, x + CW // 2, y + 13, pr))
    if isprime(6 * k - 1) and isprime(6 * k + 1):
        twin_rows.append(k)
w("<g textAnchor='middle' fontSize='10.5' fill={ink}>")
for n, x, y, pr in nums:
    texts.append(str(n))
    wt = " fontWeight='600'" if pr else ''
    w(f"<text data-claude-text-id='n{n}' x='{x}' y='{y}'{wt}>{n}</text>")
w("</g>")
# the boxes round a twin pair and its 0; turn 1 round 3, 5 and 7
for k in twin_rows:
    y = Y1 + (k - 1) * RP
    if k == 1:
        w(f"<rect x='{X0 - 3}' y='{y - 3}' width='{5 * P + 2}' height='{CH + 6}' rx='6' fill='none' stroke={{ink}} strokeWidth='1.5'/>")
    else:
        w(f"<rect x='{X0 + 2 * P - 3}' y='{y - 3}' width='{3 * P + 2}' height='{CH + 6}' rx='6' fill='none' stroke={{ink}} strokeWidth='1.5'/>")
w("</g>")
# decided, gone through, open
RX = 360; NX = 360; TX = 378; ROOM = 736 - TX
w("<g data-claude-anchor='decided'>")
w(T('decided-head', RX, 98, "Decided at all numbers, at Lean's kernel", 13, 600, 'ink', None, 376))
L = [('1', ["Past 3, twin primes are the two sides of a six's 0:", "the one at its 5, the other at the next six's 1."]),
     ('2', ["Their third odd, two on or two before, is across the", "surface from that 0, at a six's 3, a place 3 arrives at."]),
     ('3', ["A third prime two on comes at 3, 5 and 7 alone."]),
     ('4', ["At a step leaving 4 by 6, as 4, 10 and 16, a third", "prime comes beside the twin pair 3 and 5 alone."]),
     ('5', ["At an odd step, a third number is even and past 2:", "never a prime."])]
y = 120
for num, lines in L:
    w(T(f'd{num}-n', NX, y, num, 11, 700, 'ink'))
    for j, ln in enumerate(lines):
        w(T(f'd{num}-{j + 1}', TX, y + 16 * j, ln, 11, None, 'ink', None, ROOM))
    y += 16 * len(lines) + 6
w("</g>")
w("<g data-claude-anchor='gone-through'>")
y += 14
w(T('window-head', RX, y, 'Gone through below 100, one and then the next', 13, 600, 'ink', None, 376))
y += 22
G = [('6', 'twin pairs from 3, 5, 11, 17, 29, 41, 59 and 71'),
     ('7', 'a third prime 6 on, by the pairs from 5, 11, 17 and 41'),
     ('8', 'a third prime 8 on, by the pairs from 3, 5, 11, 29, 59, 71')]
for num, ln in G:
    w(T(f'd{num}-n', NX, y, num, 11, 700, 'ink'))
    w(T(f'd{num}-1', TX, y, ln, 11, None, 'ink', None, ROOM))
    y += 22
w("</g>")
w("<g data-claude-anchor='open'>")
y += 14
w(T('open-head', RX, y, 'Open in the field, past any window', 13, 600, 'ink', None, 376))
y += 22
O = [('9', 'twin primes without end'),
     ('10', 'a third prime at a step leaving 0 or 2 by 6, without end')]
for num, ln in O:
    w(T(f'd{num}-n', NX, y, num, 11, 700, 'ink'))
    w(T(f'd{num}-1', TX, y, ln, 11, None, 'ink', None, ROOM))
    y += 22
y += 12
w(T('known-1', RX, y, 'Known to the field of old: lines 1 to 8. Decided here by Lean’s', 10.5, None, 'quiet', None, 376))
w(T('known-2', RX, y + 14, 'kernel with no library and no Classical.choice, at', 10.5, None, 'quiet', None, 376))
w(T('known-3', RX, y + 28, 'TwinPrimesAndAThirdNumber.lean; lines 9 and 10 decided nowhere.', 10.5, None, 'quiet', None, 376))
PANEL_END = y + 28
w("</g>")
# the key, under the laid-open surface
KY = Y1 + TURNS * RP + 18
w("<g data-claude-anchor='key'>")
K = ["a tinted number, a prime; a box round 5, 0 and 1, a twin pair beside a six's 0; at turn 1, 3, 5 and 7, the one triple",
     "the shaded meridian, a six's 3: 3 arrives at all of it, and past 3 no prime is on it",
     "laid open, the surface's edges join: walked one number and then the next, the numbers go round it a turn a six,",
     "a helix, odd then even by turns, staying other-than the other: its geodesic, 4.1 and 4.5"]
for j, ln in enumerate(K):
    w(T(f'key-{j + 1}', 24, KY + 14 * j, ln, 10.5, None, 'quiet', None, 712))
w("</g>")
assert KY + 14 * 3 + 10 <= H, (KY, H)
assert PANEL_END < Y1 + TURNS * RP, (PANEL_END, Y1 + TURNS * RP)
w("</svg>; };")
code = ''.join(out)
assert '"' not in code and '\n' not in code
open('twins_and_a_third.widget.txt', 'w').write(code)
open('twins_and_a_third.words.md', 'w').write('\n'.join(texts) + '\n')
over = [(t, e, r) for t, e, r in fits if e > r]
for t, e, r in sorted(fits, key=lambda f: f[1] / f[2], reverse=True)[:6]:
    print(f'  {t}: ~{e} of {r}')
print(len(code), 'twin rows', twin_rows, 'key y', KY, 'panel end', PANEL_END, 'over:', over)
