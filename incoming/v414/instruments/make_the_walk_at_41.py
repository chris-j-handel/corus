"""Draws one drawing of the illustration as a widget's one-line JSX, and its words for the word checks.

    python3 make_the_walk_at_41.py
    python3 jsx_to_svg.py the_walk_at_41.widget.txt OUT.svg
"""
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
P = 41
def zag(t):
    x, y, z = t
    if x + z < y: return (x + 2 * z, z, y - x - z)
    if x < 2 * y: return (2 * y - x, y, x + z - y)
    return (x - 2 * y, x + z - y, y)
def swap(t): return (t[0], t[2], t[1])
walk = [(1, 1, (P - 1) // 4)]; steps = ['the start']
t = walk[0]
while swap(t) != t:
    t = swap(t); walk.append(t); steps.append('the swap')
    if swap(t) == t: break
    t = zag(t); walk.append(t); steps.append('the retiling')
    if swap(t) == t: break
assert walk == [(1, 1, 10), (1, 10, 1), (3, 1, 8), (3, 8, 1), (5, 1, 4), (5, 4, 1), (3, 4, 2), (3, 2, 4), (1, 2, 5), (1, 5, 2), (5, 2, 2)], walk
for (x, y, z) in walk: assert x * x + 4 * y * z == P
TITLE = 'The walk by turns to the crossing, at 41'
U = 7
SW, X0, Y0, BOX, SH = 178, 24, 76, 150, 206
H = Y0 + 3 * SH + 110
w("export default () => { const ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', edge = 'var(--cds-chart-axis)', odd = 'var(--cds-chart-categorical-1)', even = 'var(--cds-chart-categorical-2)';")
w(f" const sq = (x, y, s) => <rect x={{x}} y={{y}} width={{s}} height={{s}} fill={{odd}} fillOpacity={{0.25}} stroke={{odd}} strokeWidth='1.5'/>;")
w(f" const arm = (x, y, a, b) => <rect x={{x}} y={{y}} width={{a}} height={{b}} fill={{even}} fillOpacity={{0.2}} stroke={{even}} strokeWidth='1.5'/>;")
w(f" return <svg viewBox='0 0 760 {H}' role='img' aria-label='{TITLE}' fontSize='13'>")
w(T('title', 24, 30, TITLE, 15, 600, 'ink', None, 712))
w(T('subtitle', 24, 50, 'a windmill of 41: an x by x square, four y by z rectangles round it; the swap and the retiling, by turns', 11.5, None, 'quiet', None, 712))
def windmill(cx, cy, t):
    x, y, z = t
    rects = [('S', 0, 0, x, x), ('A', 0, x, z, y), ('B', x, x - z, y, z), ('C', x - z, -y, z, y), ('D', -y, 0, y, z)]
    xmin = min(r[1] for r in rects); xmax = max(r[1] + r[3] for r in rects)
    ymin = min(r[2] for r in rects); ymax = max(r[2] + r[4] for r in rects)
    assert (xmax - xmin) * U <= BOX and (ymax - ymin) * U <= BOX, t
    ox = cx - (xmin + xmax) * U / 2; oy = cy - (ymin + ymax) * U / 2
    s = []
    for name, rx, ry, rw, rh in rects[1:]:
        s.append("{arm(%g, %g, %g, %g)}" % (ox + rx * U, oy + ry * U, rw * U, rh * U))
    s.append("{sq(%g, %g, %g)}" % (ox, oy, x * U))
    return ''.join(s)
for k, (t, st) in enumerate(zip(walk, steps)):
    col, row = k % 4, k // 4
    sx = X0 + col * SW; sy = Y0 + row * SH
    cx = sx + SW / 2; cy = sy + BOX / 2
    x, y, z = t
    w(f"<g data-claude-anchor='windmill-{k}'>")
    w(windmill(cx, cy, t))
    head = f'{k} · {st}'
    w(T(f'w{k}-step', f'{cx:g}', sy + BOX + 18, head, 11, 600, 'ink', 'middle', SW - 8))
    w(T(f'w{k}-triple', f'{cx:g}', sy + BOX + 32, f'({x}, {y}, {z}): {x * x} + {4 * y * z} = 41', 10.5, None, 'quiet', 'middle', SW - 8))
    if k == 0:
        w(T('w0-note', f'{cx:g}', sy + BOX + 46, 'the retiling leaves it alone', 10.5, None, 'quiet', 'middle', SW - 8))
    if k == len(walk) - 1:
        w(T(f'w{k}-note', f'{cx:g}', sy + BOX + 46, 'the swap leaves it alone', 10.5, None, 'quiet', 'middle', SW - 8))
    w("</g>")
# slot 12: the crossing, 5 by 5 and 4 by 4
k = 11; col, row = k % 4, k // 4
sx = X0 + col * SW; sy = Y0 + row * SH
cx = sx + SW / 2; cy = sy + BOX / 2
a, b = 5 * U, 4 * U
gx = cx - (a + 8 + b) / 2
w("<g data-claude-anchor='the-crossing'>")
w("{sq(%g, %g, %g)}" % (gx, cy - a / 2, a))
w(f"<rect x='{gx + a + 8:g}' y='{cy - a / 2 + (a - b):g}' width='{b:g}' height='{b:g}' fill={{even}} fillOpacity={{0.2}} stroke={{even}} strokeWidth='1.5'/>")
w(T('cross-step', f'{cx:g}', sy + BOX + 18, 'the crossing', 11, 600, 'ink', 'middle', SW - 8))
w(T('cross-sum', f'{cx:g}', sy + BOX + 32, '41 = 5 × 5 + 4 × 4', 10.5, None, 'quiet', 'middle', SW - 8))
w(T('cross-note', f'{cx:g}', sy + BOX + 46, 'at (5, 4) alone', 10.5, None, 'quiet', 'middle', SW - 8))
w("</g>")
FY = Y0 + 3 * SH + 18
w("<g data-claude-anchor='decided'>")
F = [('the retiling: the same 41 tiled again round another square; the swap: the rectangles turned, y and z traded', 0),
     ("Decided at all primes with remainder 1 by 4, at Lean's kernel, no library: a windmill the swap leaves alone,", 1),
     ("a crossing at one pair alone, #1688's 10.26 to 10.30", 1),
     ("Gone through: this walk, the walks at the seven such primes to 59, and the walk's end at all such primes below 500, 10.33", 0),
     ("Open: the walk's end at all such primes, 10.36", 0),
     ("Known to the field of old: the crossing, its proof and the retiling; their names close by, at the doc's end", 0)]
for j, (ln, b) in enumerate(F):
    w(T(f'foot-{j + 1}', 24, FY + 14 * j, ln, 10.5, 600 if b else None, 'ink' if b else 'quiet', None, 712))
w("</g>")
assert FY + 14 * (len(F) - 1) + 10 <= H, (FY, H)
w("</svg>; };")
code = ''.join(out)
assert '"' not in code and '\n' not in code
open('the_walk_at_41.widget.txt', 'w').write(code)
open('the_walk_at_41.words.md', 'w').write('\n'.join(texts) + '\n')
over = [(t, e, r) for t, e, r in fits if e > r]
for t, e, r in sorted(fits, key=lambda f: f[1] / f[2], reverse=True)[:6]:
    print(f'  {t}: ~{e} of {r}')
print(len(code), 'H', H, 'steps', len(walk) - 1, 'over:', over)
