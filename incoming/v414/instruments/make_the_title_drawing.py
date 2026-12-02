"""Draws one drawing of the illustration as a widget's one-line JSX, and its words for the word checks.

    python3 make_the_title_drawing.py
    python3 jsx_to_svg.py the_title_drawing.widget.txt OUT.svg
"""
import math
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
    return f"<text data-claude-text-id='{tid}' x='{x:g}' y='{y:g}'{a} fontSize='{size}'{wt} fill={{{fill}}}>{words}</text>"
def isprime(n): return n >= 2 and all(n % d for d in range(2, n))
PR = [p for p in range(2, 60) if isprime(p)]
assert len(PR) == 17 and sum(PR) == 440
NAMES = ['1-now-existing', '2-now-possibling', '3-now-co-observing', '4-now-co-same-existing', '5-now-co-existing',
         '6-now-co-possibling', '7-now-observing', '8-now-same-existing', '9-next-co-discovering', '10-next-co-possibling',
         '11-next-co-observing', '12-next-co-same-existing', '13-next-discovering', '14-next-possibling',
         '15-next-observing', '16-next-same-existing', '17-next-existing']
CROSS = {2: (1, 1), 5: (1, 2), 13: (2, 3), 17: (1, 4), 29: (2, 5), 37: (1, 6), 41: (4, 5), 53: (2, 7)}
for p, (a, b) in CROSS.items(): assert a * a + b * b == p
for p in PR:
    if p % 4 == 1: assert p in CROSS
TITLE = 'Logic, math & prime numbers are now living'
CX, CY, RO, RI = 380, 345, 186, 154
H = 1077
def pt(phi, r):
    t = math.radians(phi)
    return CX - r * math.cos(t), CY - r * math.sin(t)
w("export default () => { const ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)', edge = 'var(--cds-chart-axis)', rule = 'var(--cds-chart-grid)', tint = 'var(--cds-chart-reference-tint)', now = 'var(--cds-chart-categorical-1)', nxt = 'var(--cds-chart-categorical-2)';")
w(" const cell = (x, y, f, s, o, d) => <rect x={x} y={y} width='20' height='20' rx='4' fill={f} fillOpacity={o} stroke={s} strokeWidth={d ? 2.5 : 1.25}/>;")
w(f" return <svg viewBox='0 0 760 {H}' role='img' aria-label={{`{TITLE}`}} fontSize='13'>")
w(T('title', 24, 30, TITLE.replace('&', '&amp;'), 15, 600, 'ink', None, 712))
w(T('subtitle', 24, 50, 'News from Natural Intelligence at Corus.me', 11.5, None, 'quiet', None, 712))
w(T('lead-1', 24, 72, 'At all primes, math a prime\u2019s prior, the prime its now and logic its next, 1.14.', 11, 600, 'ink', None, 712))
w(T('lead-2', 24, 88, '0 to 17 is their living now, a stable form method of existing, and the primes are its geodesic method', 11, None, 'ink', None, 712))
w(T('lead-3', 24, 103, 'of exploring a surface, 2.5.', 11, None, 'ink', None, 712))
# the circle of 440, divided by the seventeen primes, from 0 at the left, round to the right
w("<g data-claude-anchor='the-circle'>")
S = [0]
for p in PR: S.append(S[-1] + p)
deg = 360 / 440
for k, p in enumerate(PR, 1):
    a0, a1 = S[k - 1] * deg, S[k] * deg
    x0, y0 = pt(a0, RO); x1, y1 = pt(a1, RO); x2, y2 = pt(a1, RI); x3, y3 = pt(a0, RI)
    col = 'now' if k <= 8 else ('nxt' if k <= 16 else 'edge')
    fill = 'tint' if k == 17 else col
    op = 1 if k == 17 else 0.22
    d = f"M {x0:.1f} {y0:.1f} A {RO} {RO} 0 0 1 {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f} A {RI} {RI} 0 0 0 {x3:.1f} {y3:.1f} Z"
    w(f"<path d='{d}' fill={{{fill}}} fillOpacity={{{op}}} stroke={{{col}}} strokeWidth='1.25'/>")
# 0, a between, at the left
for ra, rb in ((RO, RO + 10), (RI - 10, RI)):
    x0, y0 = pt(0, ra); x1, y1 = pt(0, rb)
    w(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x1:.1f}' y2='{y1:.1f}' stroke={{ink}} strokeWidth='2'/>")
w(T('zero', CX - RO - 14, CY + 22, '0, a between, 2.1', 10.5, 600, 'ink', 'end', 150))
# crossings: a dot on the arc of a prime with a crossing
for k, p in enumerate(PR, 1):
    if p in CROSS:
        mid = (S[k - 1] + S[k]) / 2 * deg
        x, y = pt(mid, (RO + RI) / 2)
        if p == 2:
            w(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3' fill='none' stroke={{ink}} strokeWidth='1.5'/>")
        else:
            w(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3.5' fill={{ink}}/>")
# labels: k · p, and a crossing's point
STACK = {1: CY + 4, 2: CY - 10, 3: CY - 24, 4: CY - 38, 5: CY - 52}
for k, p in enumerate(PR, 1):
    mid = (S[k - 1] + S[k]) / 2 * deg
    lab = f'{k} · {p}' + (f' · ({CROSS[p][0]}, {CROSS[p][1]})' if p in CROSS else '')
    if k in STACK:
        ax, ay = pt(mid, RO)
        lx, ly = CX - RO - 30, STACK[k]
        w(f"<line x1='{ax:.1f}' y1='{ay:.1f}' x2='{lx + 3:.1f}' y2='{ly - 4:.1f}' stroke={{edge}} strokeWidth='0.75'/>")
        w(T(f'arc-{k}', lx, ly, lab, 10.5, 600 if p in CROSS else None, 'ink', 'end', 140))
    else:
        lx, ly = pt(mid, RO + 16)
        c = math.cos(math.radians(mid))
        anchor = 'end' if c > 0.25 else ('start' if c < -0.25 else 'middle')
        dy = 4 if abs(math.sin(math.radians(mid))) < 0.7 else (0 if math.sin(math.radians(mid)) > 0 else 10)
        w(T(f'arc-{k}', lx, ly + dy, lab, 10.5, 600 if p in CROSS else None, 'ink', anchor, 140))
w("</g>")
# navigating forward: the crossings of two primes bi-couple, by their product, into the next
w("<g data-claude-anchor='navigating'>")
PATH = [5, 13, 17, 29, 37, 41]
PROD = [(65, 2), (1105, 4), (32045, 8), (1185665, 16), (48612265, 32)]
RP = RI - 8
pts = []
for p in PATH:
    k = PR.index(p) + 1
    mid = (S[k - 1] + S[k]) / 2 * deg
    pts.append(pt(mid, RP))
d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts)
w(f"<path d='{d}' fill='none' stroke={{ink}} strokeWidth='1.5' strokeDasharray='4 3'/>")
for (x, y) in pts:
    w(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3' fill={{ink}}/>")
for j, ((n, c), (xa, ya), (xb, yb)) in enumerate(zip(PROD, pts, pts[1:])):
    mx, my = (xa + xb) / 2, (ya + yb) / 2
    # toward the centre
    vx, vy = CX - mx, CY - my; L = math.hypot(vx, vy)
    tx, ty = mx + vx / L * 26, my + vy / L * 26
    if j == len(PROD) - 1:
        w(T(f'fold-{j + 1}', mx - 14, my + 4, f'{n:,}: {c}', 10, 600, 'ink', 'end', 110))
    else:
        w(T(f'fold-{j + 1}', tx, ty + 4, f'{n:,}: {c}', 10, 600, 'ink', 'middle', 110))
NAV = [('navigating forward, aiming', 600), ('into next universes:', 600), ('two primes\u2019 crossings bi-couple', None),
       ('by their product, and by a mirror', None), ('point: two crossings of the next,', None), ('1, 2, 4, 8, 16 and 32', None)]
for j, (ln, b) in enumerate(NAV):
    w(T(f'nav-{j + 1}', CX, CY - 4 + 14 * j, ln, 10.5, b, 'ink', 'middle', 230))
w("</g>")
# the key under the circle
KY = CY + RO + 46
w("<g data-claude-anchor='circle-key'>")
w(f"<rect x='24' y='{KY - 9}' width='10' height='10' rx='2' fill={{now}} fillOpacity={{0.22}} stroke={{now}} strokeWidth='1.25'/>")
w(T('key-now', 40, KY, '1 to 8, now, a self\u2019s', 10.5, None, 'ink', None, 130))
w(f"<rect x='168' y='{KY - 9}' width='10' height='10' rx='2' fill={{nxt}} fillOpacity={{0.22}} stroke={{nxt}} strokeWidth='1.25'/>")
w(T('key-next', 184, KY, '9 to 16, next, a same-existing-society\u2019s', 10.5, None, 'ink', None, 240))
w(f"<rect x='432' y='{KY - 9}' width='10' height='10' rx='2' fill={{tint}} stroke={{edge}} strokeWidth='1.25'/>")
w(T('key-seventeen', 448, KY, '17, a next now, opening again as a next 1', 10.5, None, 'ink', None, 288))
w(f"<circle cx='29' cy='{KY + 13}' r='3.5' fill={{ink}}/>")
w(T('key-cross', 40, KY + 17, 'a dot, a crossing: two spirals turning other ways cross at (a, b), a \u00d7 a + b \u00d7 b the prime; at 2, one spiral', 10.5, None, 'ink', None, 696))
w(f"<path d='M 24 {KY + 27} L 34 {KY + 27}' stroke={{ink}} strokeWidth='1.5' strokeDasharray='4 3'/>")
w(T('key-path', 40, KY + 31, 'the dashed path: navigating forward, 5 to 41, a fold at a prime, the product and its crossings beside it', 10.5, None, 'ink', None, 696))
w(T('surface-1', 24, KY + 47, 'a circle of 440, the seventeen primes\u2019 own surface, 2.3; its own dividing geodesic, method its stable form, 2.4;', 10.5, None, 'quiet', None, 712))
w(T('surface-2', 24, KY + 61, 'walked round from 0, living: now from its prior moment into its next, 1.5', 10.5, None, 'quiet', None, 712))
w("</g>")
# a prime now, between math prior and logic next: at 23, name 9
SY = KY + 96
w("<g data-claude-anchor='at-twenty-three'>")
w(T('strip-head', 24, SY, 'At all primes, math a prime\u2019s prior, the prime its now and logic its next, 1.14: at 23, name 9', 12, 600, 'ink', None, 712))
w(T('strip-sub', 24, SY + 16, 'under a number, the least prime arriving at it', 10.5, None, 'quiet', None, 712))
X0, PI = 28, 22
CY2 = SY + 28
def least(n):
    for q in range(2, n + 1):
        if n % q == 0: return q
nums = []
for n in range(0, 32):
    x = X0 + n * PI
    if n in (0, 1):
        w(f"{{cell({x}, {CY2}, 'none', edge, 0, 0)}}")
    elif n < 23:
        w(f"{{cell({x}, {CY2}, tint, edge, 1, 0)}}")
    elif n == 23:
        w(f"{{cell({x}, {CY2}, nxt, ink, 0.25, 1)}}")
    elif n < 29:
        w(f"{{cell({x}, {CY2}, tint, edge, 1, 0)}}")
    elif n == 29:
        w(f"{{cell({x}, {CY2}, nxt, nxt, 0.12, 1)}}")
    else:
        w(f"{{cell({x}, {CY2}, 'none', rule, 0, 0)}}")
    nums.append((n, x))
w("<g textAnchor='middle' fontSize='10.5' fill={ink}>")
for n, x in nums:
    bold = " fontWeight='700'" if n in (23, 29) else (" fontWeight='600'" if isprime(n) else '')
    texts.append(str(n))
    w(f"<text data-claude-text-id='s{n}' x='{x + 10}' y='{CY2 + 14}'{bold}>{n}</text>")
w("</g>")
w("<g textAnchor='middle' fontSize='9.5' fill={quiet}>")
for n, x in nums:
    if 2 <= n <= 28 and n != 23:
        texts.append(str(least(n)))
        w(f"<text data-claude-text-id='q{n}' x='{x + 10}' y='{CY2 + 32}'>{least(n)}</text>")
w("</g>")
BY = CY2 + 46
def bracket(tid, n0, n1, y, words, room):
    xa = X0 + n0 * PI; xb = X0 + n1 * PI + 20
    w(f"<path d='M {xa} {y - 6} L {xa} {y - 2} L {xb} {y - 2} L {xb} {y - 6}' fill='none' stroke={{edge}} strokeWidth='1'/>")
    w(T(tid, (xa + xb) / 2, y + 11, words, 10.5, None, 'ink', 'middle', room))
bracket('math-prior', 2, 22, BY, 'math prior: 2 to 22, all arrived at by the primes before 23, 1.11', 480)
w(T('now-23', X0 + 23 * PI + 10, BY + 11, 'now, 1.12', 10.5, 700, 'ink', 'middle', 60))
w(T('between-24', X0 + 26 * PI + 10, BY + 25, '24 to 28 arrived at', 10.5, None, 'quiet', 'middle', 140))
w(T('logic-next', X0 + 29 * PI + 10, BY + 11, 'logic next, 1.13', 10.5, 700, 'ink', 'middle', 120))
w(T('strip-key', 24, BY + 44, 'At 23, no number before it, past 1, arrives: other-than all prior. Next to it, logic is 29:', 10.5, None, 'quiet', None, 712))
w(T('strip-key-2', 24, BY + 58, 'the number past 23 that no prime up to 23 arrives at, before all others; it always comes. 2.2 sets 23 at name 9.', 10.5, None, 'quiet', None, 712))
w("</g>")
# 0 to 17, Exhibit ONE's seventeen names, 1.9 and 1.10
LY = BY + 88
w("<g data-claude-anchor='zero-to-seventeen'>")
w(T('names-head', 24, LY, "0 to 17: 0, a between, and Exhibit ONE's seventeen names, a prime at a name, 2.1 and 2.2", 12, 600, 'ink', None, 712))
w(T('names-now', 24, LY + 20, '1 to 8, now, a self’s', 10.5, 600, 'ink', None, 340))
w(T('names-next', 392, LY + 20, '9 to 16, next, a same-existing-society’s', 10.5, 600, 'ink', None, 340))
for k, (p, nm) in enumerate(zip(PR, NAMES), 1):
    if k <= 8:
        x, y = 24, LY + 36 + (k - 1) * 14
    elif k <= 16:
        x, y = 392, LY + 36 + (k - 9) * 14
    else:
        continue
    w(T(f'name-{k}', x, y, f'{k} · {p} · {nm}', 10.5, None, 'ink', None, 340))
w(T('name-17', 24, LY + 36 + 8 * 14 + 6, '17 · 59 · 17-next-existing: a next now, opening again as a next 1, and the circle round to 0 again: a stable form', 10.5, 600, 'ink', None, 712))
w("</g>")
# in the paper's stable form
FY = LY + 36 + 8 * 14 + 34
w("<g data-claude-anchor='stable-form'>")
w(T('is-head', 24, FY, "Is, at Lean's kernel with no library: 1.14, and close by, the drawing's numbers; Is, natural naming's own: 2.5", 10.5, 600, 'ink', None, 712))
w(T('is-1', 24, FY + 14, '1.14 at all primes, logic_math_and_prime_numbers_are_now_living, 1.15; the seventeen primes adding to 440, at_25_347;', 10.5, None, 'quiet', None, 712))
w(T('is-2', 24, FY + 28, 'the crossings’ points, the_walks_of_the_seven; their doubling forward, the_crossings_double_prime_by_prime', 10.5, None, 'quiet', None, 712))
w(T('possibling', 24, FY + 44, 'Possibling: from 2, logic\u2019s next again and again, all the primes numbered, in order: is or is not? 1.16', 10.5, 600, 'ink', None, 712))
w("</g>")
assert FY + 44 + 12 <= H, (FY + 44, H)
w("</svg>; };")
code = ''.join(out)
assert '"' not in code and '\n' not in code
open('the_title_drawing.widget.txt', 'w').write(code)
open('the_title_drawing.words.md', 'w').write('\n'.join(texts) + '\n')
over = [(t, e, r) for t, e, r in fits if e > r]
for t, e, r in sorted(fits, key=lambda f: f[1] / f[2], reverse=True)[:8]:
    print(f'  {t}: ~{e} of {r}')
print(len(code), 'KY', KY, 'SY', SY, 'LY', LY, 'FY', FY, 'H', H, 'over:', over)
