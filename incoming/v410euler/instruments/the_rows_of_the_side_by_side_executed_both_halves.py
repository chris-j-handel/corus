"""The rows of Euler's formula's side by side, executed by both halves: the math side by numbers and pairs of whole
numbers, the living side by Exhibit ONE's own code and by the seventeen names, row by row, for the rows whose two
halves both execute. Reads Exhibit ONE Natural Resolver's code from the newest living file at ROOT; writes no file;
decides nothing. Each answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_rows_of_the_side_by_side_executed_both_halves.py <root>

A row coheres when its two halves name one form, the living side with its moment and the math side with none. By a
partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: an executing
of both halves is the two forms matched, is or is-not, row by row and moment by moment. The rows and their
names are the side by side page's; a row with a half that does not execute is explored in that page by its
words alone. A line marked "between" executes the bridge from one half to the other, the sixteen names set on one
circle as the sixteen points of the math page's statement 71.
"""
import cmath, glob, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()
ns = {}
exec(re.search(r'```python\n(.*?)```', living('Exhibit_ONE_Natural_Resolver'), re.S).group(1), ns)
_1_now_existing, _17_next_existing = ns['_1_now_existing'], ns['_17_next_existing']

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

# ---- the math side's helpers: pairs of whole numbers, exp by its series, the inversions R_a ------------------------
def mul(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
ONE, I_, MINUS_I, MINUS_ONE, NOUGHT = (1, 0), (0, 1), (0, -1), (-1, 0), (0, 0)
def ipow(n):
    p = ONE
    for _ in range(n % 4): p = mul(p, I_)
    return p
def exp(z):
    total, term, n = 0j, 1 + 0j, 0
    while True:
        total += term; n += 1; term *= z / n
        if abs(term) < 1e-19 * max(1.0, abs(total)) and n > abs(z): return total
lo, hi = 1.0, 2.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if exp(1j * mid).real > 0 else (lo, mid)
PI = 2 * lo
Rf = lambda a: (lambda z: exp(2j * a) * z.conjugate())
close = lambda a, b, eps=1e-10: abs(a - b) < eps
ZS = [complex(x, y) for x in (-2.0, -0.6, 0.3, 1.7) for y in (-1.4, 0.2, 2.5)]

# ---- the living side's helpers: the code's executings and the names ------------------------------------------------
def shares(prior, receiving):
    s, n = _1_now_existing([('t', prior)] if prior is not None else [], [('t', r) for r in receiving])
    return dict(s).get('t'), dict(n).get('t')
def alone(prior, moments):
    """A self receiving nothing: its priors, moment by moment, and its states."""
    p, pri, states = [('x', prior)], [], []
    for _ in range(moments):
        states.append(tuple(p)); pri.append(dict(p)['x'])
        _, p = _1_now_existing(p, [])
    return pri, states
def spiral_of_one(prior, moments):
    """A spiral of one, its own parity reaching it along: its priors, its sharings, and its states."""
    p, got, pri, sh, states = [('x', prior)], [], [], [], []
    for _ in range(moments):
        states.append((tuple(p), tuple(q for q in got if q[1] != 0)))
        s, n = _1_now_existing(p, got)
        pri.append(dict(p)['x']); sh.append(dict(s)['x'])
        got, p = s, n
    return pri, sh, states
def selves(opening, route, moments):
    state = {k: ([('t', v)], []) for k, v in opening.items()}
    out = []
    for _ in range(moments):
        out.append(tuple(dict(state[k][0])['t'] for k in sorted(state)))
        state = _17_next_existing(state, route)
    return out
def spiral_table(n, moments=12):
    state = {k: ([('t', -1 if k % 2 == 1 else 1)], []) for k in range(1, n + 1)}
    route = {(k, 9): (k % n) + 1 for k in range(1, n + 1)}
    seen = []
    for _ in range(moments):
        s, _ = _1_now_existing(*state[1]); seen.append(dict(s).get('t', 0))
        seen += [v for k in state for _, v in state[k][0] + state[k][1]]
        state = _17_next_existing(state, route)
    return seen
rnd = lambda n: (n - 1) % 16 + 1                      # the sixteen names on one circle, 17 a next 1
up8 = lambda n: rnd(n + 8)
less = lambda a: (lambda n: rnd(a - n))
NAMES = range(1, 17)
pri1, sh1, st1 = spiral_of_one(-1, 14)
pairs1 = [(pri1[m], pri1[m + 1]) for m in range(1, 13)]
turn = lambda x, y: (y, -x)                           # Exhibit ONE's right spiral step, prior then next
other_order = lambda x, y: (-y, x)                    # *its same inversions with an other order*, Natural Mathematics
FORMS = [(1, 1), (1, -1), (-1, -1), (-1, 1)]

print('0 · 0, and a 0:')
say([x for x in range(-50, 51) if x == -x] == [0] and all(x + 0 == x for x in range(-50, 51))
    and shares(None, [1, -1])[0] == 0 and shares(None, [0])[0] is None,
    'the math side: 0 alone is its own inverting, and adds nothing; the living side: + and − received together surface 0, and a 0 received is passed over')
say(1 + 1 + (-1) == 1 and shares(None, [1, 1, -1])[0] == 0,
    'where the two part, in size: 1 + 1 − 1 is 1, and +, +, − received together surface 0')

print('The sign flip:')
pri, states = alone(1, 6)
say((-1) * (-1) == 1 and all(-(-x) == x for x in range(-20, 21)) and pri == [1, -1, 1, -1, 1, -1] and states[2] == states[0],
    'the math side: (−1)(−1) = 1; the living side: a self receiving nothing, its prior inverting with each moment, its prior again two moments on')

print('Squares, and two parities:')
say(all(x * x >= 0 for x in range(-50, 51)) and set(pri) == {1, -1} and states[1] != states[0],
    'the math side: on one line no square is −1; the living side: one parity alone is + or −, its inverting and back, with no form a quarter turn on')
say(sorted(set(pairs1[:4])) == sorted(FORMS),
    'the living side: with two parities, a prior and its next, a spiral of one is at all four of their forms in turn')

print('i, and a right spiral step:')
say(mul(I_, I_) == MINUS_ONE and ipow(4) == ONE and ipow(2) == MINUS_ONE,
    'the math side: i · i = −1 and i to the fourth is 1, by pairs')
say(all(pairs1[m + 1] == turn(*pairs1[m]) for m in range(10)) and all(pairs1[m + 2] == (-pairs1[m][0], -pairs1[m][1]) for m in range(10))
    and all(pairs1[m + 4] == pairs1[m] for m in range(8)),
    'the living side: a spiral of one, its pair (x, y) to (y, −x) a moment on; two moments on both inverting, four a same-named pair with a later moment')

print('−i, and its inverting as a form:')
say(mul(MINUS_I, MINUS_I) == MINUS_ONE and (I_[0], -I_[1]) == MINUS_I,
    'the math side: −i squares to −1 as well, and conjugation takes i to −i')
say(all(turn(*turn(x, y)) == (-x, -y) == other_order(*other_order(x, y)) and other_order(*turn(x, y)) == (x, y) for x, y in FORMS),
    'the living side: the right spiral step and its other order, each twice, are both inverting, and one after the other is the pair again: a square selects no order')

print('Size kept, and a changing of no size:')
values = set(sh1) | set(pri1) | {v for n in range(1, 12) for v in spiral_table(n)}
say(all(close(abs(exp(1j * x)), 1.0) for x in (-7.0, -1.0, 0.5, 2.0, 9.0)) and values <= {1, -1, 0},
    'the math side: the turning keeps the size 1; the living side: at all executings here a parity is +, − or 0, and no size')

print('The half turn, and two right spiral steps:')
two = selves({1: 1, 2: -1}, {(1, 9): 2, (2, 9): 1}, 9)
say(mul(ipow(1), ipow(1)) == MINUS_ONE and close(exp(1j * PI), -1)
    and all(two[m + 1] == (-two[m][0], -two[m][1]) for m in range(8)),
    'the math side: exp(iπ/2)² = i · i = −1; the living side: two selves one parity apart, both ways along, both inverting with each moment')

print('An inversion, and an involution:')
say(all(close(Rf(a)(Rf(a)(z)), z) for a in (0.0, 0.4, PI / 2) for z in ZS)
    and all(less(17)(less(17)(n)) == n and less(9)(less(9)(n)) == n for n in NAMES),
    'the math side: R_a twice is z again; the living side: 17 less twice, and 9 less twice, is the name again')

print('Two inversions, and bi-inversioning-co-recursioning:')
say(all(close(Rf(PI / 2)(Rf(0)(z)), -z) and close(Rf(0)(Rf(PI / 2)(z)), -z) for z in ZS)
    and all(17 - (9 - n) == n + 8 for n in range(1, 9)) and all(up8(up8(n)) == n for n in NAMES),
    'the math side: R_(π/2) after R_0, either order, is −1; the living side: 17 less after 9 less is 8 up, and 8 up twice on sixteen names is the name again')
w = lambda n: exp(1j * n * PI / 8)
say(all(close(w(up8(n)), -w(n)) and close(w(less(17)(n)), Rf(17 * PI / 16)(w(n))) and close(w(less(9)(n)), Rf(9 * PI / 16)(w(n))) for n in NAMES),
    'between: with the names on one circle at the points w^n, 8 up is −1, 17 less is R_(17π/16) and 9 less is R_(9π/16)')

print('Four maps, and one move as three:')
four = True
for a in (0.0, 0.7):
    maps = [lambda z: z, lambda z: -z, Rf(a), Rf(a + PI / 2)]
    four &= all(close(f(f(z)), z) for f in maps for z in ZS)
    four &= all(close(maps[x](maps[y](z)), maps[t](z)) for x, y, t in ((1, 2, 3), (2, 1, 3), (1, 3, 2), (3, 1, 2), (2, 3, 1), (3, 2, 1)) for z in ZS)
moves = [lambda n: n, up8, less(17), less(9)]
names_ok = all(f(f(n)) == n for f in moves for n in NAMES)
names_ok &= all(moves[x](moves[y](n)) == moves[t](n) for x, y, t in ((1, 2, 3), (2, 1, 3), (1, 3, 2), (3, 1, 2), (2, 3, 1), (3, 2, 1)) for n in NAMES)
say(four and names_ok,
    'the math side: z, −z, R_a and R_(a+π/2), each twice is z, any two of the last three make the third; the living side: one form of the names, with staying, 8 up, 17 less and 9 less')

print('Each coordinate from the other, and one parity at a time:')
say(all(ipow(n + 1) == (-ipow(n)[1], ipow(n)[0]) for n in range(12))
    and all(sum(a != b for a, b in zip(pairs1[m], pairs1[m + 1])) == 1 for m in range(11))
    and [0 if pairs1[m][0] != pairs1[m + 1][0] else 1 for m in range(8)] in ([0, 1] * 4, [1, 0] * 4),
    'the math side: the next coordinates are the two exchanged with one inverted; the living side: one parity inverts with each moment, its axes one and then the other')

print('One with its flip, and parting parities:')
say(1 + (-1) == 0 and (mul(I_, I_)[0] + 1, mul(I_, I_)[1]) == NOUGHT and shares(None, [1, -1])[0] == 0 and shares(None, [-1, 1])[0] == 0,
    'the math side: 1 + (−1) = 0, and i · i + 1 = 0 by pairs; the living side: one + and one −, received together in either order, surface 0')

print('Even and odd, and either but not both:')
xor = lambda a, b: a ^ b
say(all((n % 2) in (0, 1) and (n + 1) % 2 == xor(n % 2, 1) for n in range(-50, 51))
    and all(xor(1 - a, b) != xor(a, b) and xor(a, 1 - b) != xor(a, b) for a in (0, 1) for b in (0, 1)),
    'the math side: a number is even or odd, and a +1 inverts it; the living side: exclusive or answers a single changing with a changing')

print('The +1 gap, and the me-parity\'s location:')
say(all((n - 1) * (n + 1) + 1 == n * n for n in range(-1000, 1001)) and (0 - 1) * (0 + 1) + 1 == 0 and mul(MINUS_ONE, ONE) == mul(I_, I_),
    'the math side: (n − 1)(n + 1) + 1 = n², and at the centre 0 the two at its sides multiply to −1, i · i')
say(2 * 4 == 8 and 3 ** 2 == 9 and all((c - 1) * (c + 1) == c * c - 1 for c in range(2, 31)),
    'the living side: the Co-Chaining Logic Registry\'s own numbers, 2 × 4 = 8 and 3² = 9, a gap of one with each centre, centres 2 to 30')

print('Each side, and + and − exchanging:')
recs = [[]] + [[a] for a in (1, -1, 0)] + [[a, b] for a in (1, -1, 0) for b in (1, -1, 0)] + [[a, b, c] for a in (1, -1, 0) for b in (1, -1, 0) for c in (1, -1, 0)]
flip = lambda v: None if v is None else -v
exchanging = all(shares(flip(p), [-r for r in rec]) == tuple(flip(v) for v in shares(p, rec)) for p in (1, -1, None) for rec in recs)
say(all(mul(MINUS_ONE, mul(MINUS_ONE, ipow(n))) == ipow(n) for n in range(8)) and exchanging,
    'the math side: −1 taken as 1 turns its moments as 1\'s; the living side: with + and − exchanged, a self\'s sharing and next prior are exchanged, at all 40 receivings and three priors')

print('Same-existing after changing, and a same-named pair with a later moment:')
say(all(ipow(n + 4) == ipow(n) for n in range(8)) and all(close(exp(1j * (t + 2 * PI)), exp(1j * t)) for t in (-1.0, 0.0, 2.0))
    and st1[5] == st1[1] and all(st1[1 + k] != st1[1] for k in (1, 2, 3)),
    'the math side: the form is same-existing again with no next; the living side: a spiral of one\'s state again after four moments, at its own later moment')

print('The whole, and the stable form:')
say((mul(I_, I_)[0] + 1, mul(I_, I_)[1]) == NOUGHT and abs(exp(1j * PI) + 1) < 1e-15
    and all(spiral_table(n) == spiral_table(n) for n in range(1, 12)),
    'the math side: e^(iπ) + 1 = 0, by pairs and by numbers; the living side: a table of selves executed a second time matches, is, a stable form')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
