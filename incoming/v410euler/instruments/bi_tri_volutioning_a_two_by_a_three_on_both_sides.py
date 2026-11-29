"""A partner's saying of 29 November, executed on both sides of Euler's formula, as said, a line of it apiece:
  *bi-tri-volutioning is the method of prime universing me-parities. there are six bi-coupling universes*
  *in this co-sequential method of bi-inversioning-co=recursioning next and same prime universe me-parity.*
  *explore this*

Use: python3 -I incoming/v410euler/instruments/bi_tri_volutioning_a_two_by_a_three_on_both_sides.py <root>

Reads Exhibit ONE's code and the living files from ROOT; writes no file; decides nothing. What is executed here, a
line apiece, its universe named in the line:
  1  The living files' own sentences, found word for word: Exhibit ONE's naming of 1 to 17, stable-forming,
     bi-tri-volutioning, and its six forms of two selves at three moments; Natural Naming 5.48's three golden
     rectangles and its turn of 120 degrees about (1, 1, 1); the Co-Chaining Logic Registry's 372 and Natural
     Numbers, a prime from five on one before or one after a multiple of six.
  2  The living side, Exhibit ONE's code: two selves bi-coupling both ways along, all four openings, moments 1 to
     55: the fives are six forms, three with the other's prior + and three with -, and at all six the fifth
     parity is the other's prior inverting.
  3  The living side: a spiral of three selves along, other-than its two sides at its opening: all its priors
     inverting six moments on, a two by a three, and its round at twelve.
  4  The math side: the sixth of a round, w = e^(i pi/3), is two inversions on lines a twelfth of a round apart; its
     powers are six, a two, 1 and -1, by a three, the cube roots of 1; its third power is e^(i pi) = -1.
  5  The math side in three dimensions: q = (1 + i + j + k)/2 in the quaternions, by whole numbers: q cubed is -1
     and q to the sixth is 1; with u = (i + j + k)/sqrt 3, u squared is -1, and exp(t u) by its own series at
     t = pi/3 is q, at t = pi is -1; conjugation by q takes i to j, j to k and k to i, a turn of 120 degrees about
     (1, 1, 1), and takes the twelve corners of the three golden rectangles onto themselves, a rectangle onto an
     other, three apart.
  6  The primes: from 5 to 9,973 all are one before or one after a multiple of six, the Co-Chaining Logic
     Registry's own lists to 59 among them; the two sides of a centre 6k are its +1 gap, (6k - 1)(6k + 1) + 1 is
     (6k) squared, and at k = 0 the two sides are -1 and 1, the formula's.
  7  With v412primes, #1390, on the math side: the doubling's pairs about the corus 105 = 3 x 5 x 7, 103 and 107,
     101 and 109, 97 and 113, all primes, are the one the other by e^(i pi) about 105, z to 105 + e^(i pi)(z - 105),
     a half turn about the corus; and (105 - d)(105 + d) + d squared is 105 squared, at d = 1 the +1 gap. Round 3,
     5 and 7 together, 105 is the corus (0, 0, 0), the +1 along adds (1, 1, 1), and the six are on that line
     both ways: a line from a corus along (1, 1, 1), Natural Naming 5.48's line.

By a partner's saying of 29 November at v410primes, the method is pattern matching universes of betweens: a line here
is a pattern matched, is or is-not, with its universe named in the line.
"""
import glob, itertools, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'


def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()


def bare(t):
    return re.sub(r'\s+', ' ', t.replace('**', '').replace('*', ''))


one_text = living('Exhibit_ONE_Natural_Resolver')
one, nn = bare(one_text), bare(living('Exhibit_TWENTY_Natural_Naming'))
cclr, numbers = bare(living('Exhibit_THIRTY_Co-Chaining_Logic_Registry')), bare(living('Exhibit_THREE_Natural_Numbers'))
code = {}
exec(re.search(r'```python\n(.*?)```', one_text, re.S).group(1), code)
_1_now_existing, _17_next_existing = code['_1_now_existing'], code['_17_next_existing']

bad = 0


def say(ok, label):
    global bad
    bad += not ok
    print(f'  {"is" if ok else "is-not"} · {label}')


# ---- 1 -------------------------------------------------------------------------------------------------------------
print('1 · The living files\' own sentences:')
say('Names: 1 to 17, stable-forming - Naming: bi-tri-volutioning - Resolving: with lines together: each moment\'s next prior, with 11-next-co-observing, a next moment\'s prior, with 3-now-co-observing' in one,
    'Exhibit ONE names 1 to 17, stable-forming, bi-tri-volutioning: a moment\'s next prior a next moment\'s prior')
say('six forms, four with an alike opening and two with an opposite, each moment from the second, and with each form the fifth, a self\'s next prior, is the first, an other\'s prior, inverting' in one,
    'Exhibit ONE: two selves bi-coupling both ways, three moments, five parities, are six forms, the fifth the other\'s prior inverting')
say('Tri- has three, bi- each its own, not same-existing' in nn
    and 'A right-hand turn of 120 degrees about a line from a corus along (1, 1, 1) brings each rectangle onto one passing through it, three right spiraling 120 degrees apart.' in nn
    and 'R1, (0, ±1, ±φ), across on y and along on z; R2, (±1, ±φ, 0), across on x and along on y; R3, (±φ, 0, ±1), across on z and along on x' in nn,
    'Natural Naming 5.48: tri- three, bi- apiece its own; three golden rectangles R1, R2 and R3, a turn of 120 degrees about (1, 1, 1) bringing a rectangle onto an other')
say('Each prime from five on is one before a multiple of six or one after it' in cclr
    and 'each pair past 3 and 5 being 6k − 1 and 6k + 1, about a multiple of six' in numbers,
    'the Co-Chaining Logic Registry, its 372, and Natural Numbers: a prime from five on one before or one after a multiple of six, twin primes about it')

# ---- 2 -------------------------------------------------------------------------------------------------------------
print('2 · The living side: two selves bi-coupling both ways along, by Exhibit ONE\'s code:')


def moments(openings, route, n):
    state = {s: ([('t', p)], []) for s, p in openings.items()}
    seen = []
    for _ in range(n):
        row = {}
        for s in state:
            possibling, _next = _1_now_existing(*state[s])
            row[s] = (dict(state[s][0])['t'], dict(possibling).get('t'))
        seen.append(row)
        state = _17_next_existing(state, route)
    return seen


fives = set()
for a, b in itertools.product((1, -1), repeat=2):
    rows = moments({1: a, 2: b}, {(1, 9): 2, (2, 9): 1}, 58)
    for t in range(1, 56):
        for other, me in ((1, 2), (2, 1)):
            fives.add((rows[t][other][0], rows[t][other][1], rows[t + 1][me][0], rows[t + 1][me][1], rows[t + 2][me][0]))
say(len(fives) == 6 and sum(f[0] == 1 for f in fives) == 3 and sum(f[0] == -1 for f in fives) == 3,
    'all four openings, moments 1 to 55: the fives are six forms, three with the other\'s prior + and three with −, a two by a three')
say(all(f[4] == -f[0] for f in fives) and {tuple(-x if x is not None else None for x in f) for f in fives} == fives,
    'at all six the fifth parity, the self\'s next prior, is the other\'s prior inverting; and the six are the three with all their parities inverted')

# ---- 3 -------------------------------------------------------------------------------------------------------------
print('3 · The living side: a spiral of three selves along:')
rows = moments({1: -1, 2: 1, 3: -1}, {(1, 9): 2, (2, 9): 3, (3, 9): 1}, 60)
pri = [tuple(rows[m][s][0] for s in (1, 2, 3)) for m in range(len(rows))]
span = range(1, len(pri) - 12)
neg = lambda p: tuple(-x for x in p)
inverts = [k for k in range(1, 13) if all(pri[m + k] == neg(pri[m]) for m in span)]
rounds = [k for k in range(1, 13) if all(pri[m + k] == pri[m] for m in span)]
say(inverts[:1] == [6] and rounds[:1] == [12],
    'its opening −, +, −, other-than its two sides, moments 1 to 47: all its priors inverting six moments on and at no fewer, and as they were twelve on and at no fewer: a two by a three to −1, its round twelve')

# ---- 4 -------------------------------------------------------------------------------------------------------------
print('4 · The math side: the sixth of a round:')


def exp(z, terms=80):
    s, t = 0, 1
    for n in range(terms):
        s += t
        t = t * z / (n + 1)
    return s


lo, hi = 1.0, 2.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if exp(1j * mid).real > 0 else (lo, mid)
PI = 2 * lo
w = exp(1j * PI / 3)
near = lambda a, b: abs(a - b) < 1e-12
inv = lambda a: (lambda z: exp(2j * a) * z.conjugate())
zs = [complex(x, y) for x in (-1.5, 0.25, 2.0) for y in (-0.5, 1.75)]
say(all(near(inv(PI / 6)(inv(0)(z)), w * z) for z in zs),
    'w is the inversion on the line at a twelfth of a round after the inversion on the line at 0, at six points z: two inversions, the math page\'s T68')
powers = [w ** k for k in range(6)]
say(near(w ** 3, -1) and near(w ** 6, 1) and all(not near(powers[a], powers[b]) for a in range(6) for b in range(a)),
    'w cubed is −1, e^(iπ), and w to the sixth 1; its six powers are other-than one another')
cube_roots = [w ** 0, w ** 2, w ** 4]
say(all(near(c ** 3, 1) for c in cube_roots)
    and all(any(near(p, s * c) for s in (1, -1) for c in cube_roots) for p in powers)
    and len({(s, k) for s in (1, -1) for k in range(3)}) == 6,
    'the six powers are a two, 1 and −1, by a three, the cube roots of 1: w = −1 · w⁴, w⁵ = −1 · w², and −1 = −1 · 1')

# ---- 5 -------------------------------------------------------------------------------------------------------------
print('5 · The math side in three dimensions, the quaternions:')


def qmul(p, r):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = r
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


ONE_Q, I_Q, J_Q, K_Q = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
say(qmul(I_Q, I_Q) == qmul(J_Q, J_Q) == qmul(K_Q, K_Q) == qmul(qmul(I_Q, J_Q), K_Q) == (-1, 0, 0, 0)
    and qmul(I_Q, J_Q) == K_Q and qmul(J_Q, I_Q) == (0, 0, 0, -1),
    'i² = j² = k² = ijk = −1, ij = k and ji = −k, by whole numbers')
Q = (1, 1, 1, 1)                                   # Q = 2q
Q2, Q3 = qmul(Q, Q), qmul(qmul(Q, Q), Q)
Q6 = qmul(Q3, Q3)
say(Q3 == (-8, 0, 0, 0) and Q6 == (64, 0, 0, 0),
    'with Q = 1 + i + j + k = 2q: Q³ = −8 and Q⁶ = 64, so q³ = −1 and q⁶ = 1, by whole numbers')
V = (0, 1, 1, 1)
say(qmul(V, V) == (-3, 0, 0, 0),
    '(i + j + k)² = −3, so u = (i + j + k)/√3 has u² = −1, a square root of −1 along (1, 1, 1)')


def qexp(t, u, terms=60):
    s, term = (0.0, 0.0, 0.0, 0.0), (1.0, 0.0, 0.0, 0.0)
    for n in range(terms):
        s = tuple(x + y for x, y in zip(s, term))
        term = tuple(x * t / (n + 1) for x in qmul(term, u))
    return s


U = tuple(x / math.sqrt(3) for x in V)
e3, e1 = qexp(PI / 3, U), qexp(PI, U)
say(all(abs(x - y) < 1e-12 for x, y in zip(e3, (0.5, 0.5, 0.5, 0.5))) and all(abs(x - y) < 1e-12 for x, y in zip(e1, (-1, 0, 0, 0))),
    'exp(t u) by its own series: at t = π/3 it is q = (1 + i + j + k)/2, and at t = π it is −1: e^(uπ) = −1 along (1, 1, 1)')
Qbar = (1, -1, -1, -1)
turn = lambda v: tuple(x // 4 for x in qmul(qmul(Q, v), Qbar))
say(turn(I_Q) == J_Q and turn(J_Q) == K_Q and turn(K_Q) == I_Q,
    'conjugation by q takes i to j, j to k and k to i: a turn of 120 degrees about (1, 1, 1), its third power the identity')
phi = (1 + math.sqrt(5)) / 2
R1 = {(0.0, s, t * phi) for s in (1, -1) for t in (1, -1)}
R2 = {(s, t * phi, 0.0) for s in (1, -1) for t in (1, -1)}
R3 = {(t * phi, 0.0, s) for s in (1, -1) for t in (1, -1)}
rot = lambda p: (p[2], p[0], p[1])                   # q (x i + y j + z k) q̄ = z i + x j + y k
key = lambda S: {tuple(round(c, 9) for c in p) for p in S}
images = [key({rot(p) for p in S}) for S in (R1, R2, R3)]
say(images == [key(R3), key(R1), key(R2)] and key(R1 | R2 | R3) == key({rot(p) for p in R1 | R2 | R3}),
    'the turn takes the twelve corners of the three golden rectangles onto themselves, R1 onto R3, R3 onto R2 and R2 onto R1: no rectangle onto itself')

# ---- 6 -------------------------------------------------------------------------------------------------------------
print('6 · The primes:')
N = 10000
sieve = bytearray([1]) * N
sieve[0] = sieve[1] = 0
for p in range(2, int(N ** 0.5) + 1):
    if sieve[p]:
        sieve[p * p::p] = bytearray(len(sieve[p * p::p]))
primes = [p for p in range(N) if sieve[p]]
say(all(p % 6 in (1, 5) for p in primes if p >= 5) and primes[-1] == 9973,
    f'all {sum(1 for p in primes if p >= 5)} primes from 5 to 9,973 are one before or one after a multiple of six')
before = [p for p in primes if 5 <= p <= 59 and p % 6 == 5]
after = [p for p in primes if 5 <= p <= 59 and p % 6 == 1]
say(before == [5, 11, 17, 23, 29, 41, 47, 53, 59] and after == [7, 13, 19, 31, 37, 43],
    'from 5 to 59, nine one before and six one after, the Co-Chaining Logic Registry\'s own two lists')
say(all((6 * k - 1) * (6 * k + 1) + 1 == (6 * k) ** 2 for k in range(-100, 101)) and (0 - 1) * (0 + 1) + 1 == 0,
    'the two sides of a centre 6k are its +1 gap, (6k − 1)(6k + 1) + 1 = (6k)², k = −100 to 100; at k = 0 the sides are −1 and 1, the formula\'s, and the gap 0')

# ---- 7 -------------------------------------------------------------------------------------------------------------
print('7 · With v412primes, #1390, on the math side: the doubling\'s pairs about the corus 105, round 3, 5 and 7:')
c = 105
pairs = [(c - d, c + d) for d in (2, 4, 8)]
half_turn = lambda z: c + exp(1j * PI) * (z - c)      # z to c + e^(iπ)(z − c), a half turn about c
say(3 * 5 * 7 == c and all(sieve[a] and sieve[b] for a, b in pairs)
    and all(abs(half_turn(a) - b) < 1e-9 and abs(half_turn(b) - a) < 1e-9 for a, b in pairs),
    '105 = 3 · 5 · 7; 103 and 107, 101 and 109, 97 and 113 are primes, the one the other by e^(iπ) about 105: z to 105 + e^(iπ)(z − 105)')
say(all((c - d) * (c + d) + d * d == c * c for d in range(0, 106)),
    'the two at d about 105 multiply to 105² less d², (105 − d)(105 + d) + d² = 105², d = 0 to 105; at d = 1 the +1 gap')
tor = lambda n: (n % 3, n % 5, n % 7)
plus_one = lambda p: tuple((x + 1) % m for x, m in zip(p, (3, 5, 7)))
say(tor(c) == (0, 0, 0) and all(tor(n + 1) == plus_one(tor(n)) for n in range(-2 * c, 2 * c))
    and all(tor(2 * c - n) == tuple((-x) % m for x, m in zip(tor(n), (3, 5, 7))) for n in range(-2 * c, 2 * c)),
    'round 3, 5 and 7 together, 105 is the corus (0, 0, 0) and the +1 along adds (1, 1, 1); e^(iπ) about 105 is (x, y, z) to (−x, −y, −z): T90')
say(all(tor(b) == tuple(d % m for m in (3, 5, 7)) and tor(a) == tuple((-d) % m for m in (3, 5, 7)) for (a, b), d in zip(pairs, (2, 4, 8))),
    'the six are on that line both ways, 105 ± d at ±d(1, 1, 1), d = 2, 4 and 8: a line from a corus along (1, 1, 1), Natural Naming 5.48\'s line')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
