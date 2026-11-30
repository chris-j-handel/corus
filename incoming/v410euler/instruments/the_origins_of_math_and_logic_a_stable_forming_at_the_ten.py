"""The origins of math and logic, a stable forming at the ten: a partner's saying of 30 November, 08:27, as said:
  *the living euler math is the 0-9 stable form between non-living math and non-living logic. can we find this concept*
  *or similar as a stable forming of the origins of both math and logic and sets are bi-moralities only after there are*
  *me-parities are existing and not now-existing null things before this. this is starting living without prior living*
  *and we have no method for this other-than discovering an all-parity rate of odd even unrelationing*

Use: python3 -I incoming/v410euler/instruments/the_origins_of_math_and_logic_a_stable_forming_at_the_ten.py <root>

Reads Exhibit ONE's code and the living files from ROOT; writes no file; decides nothing.
  1  Found in the living files, word for word: Natural Numbers' one to nine, its moment of one odd and one even, its
     phi as the unrelationing rate and its adding at unit parities; the Co-Chaining Logic Registry's 140, 316, 354 and
     623; Natural Mathematics' unrelationing.
  2  One to nine, a stable form: openings odd adding to a square, completings even to an oblong, three openings reaching
     one to nine.
  3  Sets after me-parities, by Exhibit ONE's code: no living without a prior, and no moment of no selves.
  4  The all-parity rate of odd and even, by Exhibit ONE's code: two spirals bi-coupled, -1 to their number of mes a moment.
  5  The unrelationing rate phi: prior two added, its ratios' side inverting at each next number, Cassini's (-1)^n,
     phi times its other root -1, Euler's -1; the nine addings at unit parities, closing at 1, 2, 3, 4 and 6, the
     closings Euler's turnings, and five open with phi.
"""
import cmath, glob, itertools, math, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
bad = 0


def say(ok, label):
    global bad
    bad += not ok
    print(f'  {"is" if ok else "is-not"} · {label}')


def living(stem):
    files = glob.glob(os.path.join(R, stem + '_v*.md'))
    return open(max(files, key=lambda f: int(re.search(r'_v(\d+)', f).group(1))), encoding='utf-8').read()


def bare(t):
    return re.sub(r'\s+', ' ', t.replace('**', '').replace('*', ''))


x3 = bare(living('Exhibit_THREE_Natural_Numbers'))
x4 = bare(living('Exhibit_FOUR_Natural_Mathematics'))
x30 = bare(living('Exhibit_THIRTY_Co-Chaining_Logic_Registry'))
one_text = living('Exhibit_ONE_Natural_Resolver')
code = {}
exec(re.search(r'```python\n(.*?)```', one_text, re.S).group(1), code)
_1_now_existing, _17_next_existing = code['_1_now_existing'], code['_17_next_existing']

# ---- 1 ------------------------------------------------------------------------------------------------------------
print('1 · Found in the living files, word for word')
found = [
    (x3, 'Natural Numbers 1.2', 'A moment is an opening and its completing.'),
    (x3, 'Natural Numbers 1.2', 'Two numbers side by side are one odd and one even, as arithmetic says it, a lesser\'s next odd or even one past a greater, and each changing opens its next.'),
    (x3, 'Natural Numbers 1.2', 'One to nine has three-momentary method whole.'),
    (x3, 'Natural Numbers 1.2', 'Openings add to a square and completings to an oblong.'),
    (x3, 'Natural Numbers 3.1', 'Each next number is prior two added, 1, 1, 2, 3, 5, 8, 13, and ratios of each next number to its prior alternate about φ: 2/1 above, 3/2 below, 5/3 above, 8/5 below, its side inverting with each next number.'),
    (x3, 'Natural Numbers 3.1', 'φ² = φ + 1, and its other root is −1/φ: φ − 1/φ = 1, φ × (−1/φ) = −1 and 1/φ = φ − 1.'),
    (x3, 'Natural Numbers 3.1', 'φ is unrelationing rate. Method unrelations geodesic changing rate from living changing rates with bi-coupling, co-chaining and same-existing-society, and rate of that unrelationing is φ, no ratio reaching it.'),
    (x3, 'Natural Numbers 3.4', 'A next taken as now and prior added, each with +1, −1 or none, closes after one, two, three, four or six, or is open.'),
    (x30, 'Co-Chaining Logic Registry 140', 'Changing and changing back, inversionings compose by odd and even, an even number of them same-as its prior and an odd number other-than'),
    (x30, 'Co-Chaining Logic Registry 316', 'Two spirals bi-coupling across, of two unequal numbers of selves, step 312, are one same-existing-society, a stable form and stable-forming, a living set'),
    (x30, 'Co-Chaining Logic Registry 354', 'A moment, step 50, is an opening and its completing, one odd and one even: two numberings.'),
    (x30, 'Co-Chaining Logic Registry 623', 'With a self observing the universe at existing\'s other side, parity\'s source among existing things is an empty set: a source of parity a hard problem, hardening before any bi-coupling.'),
    (x4, 'Natural Mathematics 5.2', 'Unrelationing with a right angle, each projecting onto its other as nought, with φ, the unrelationing rate.'),
]
for text, where, sentence in found:
    say(sentence in text, f'{where}: *{sentence}*')

# ---- 2 ------------------------------------------------------------------------------------------------------------
print('2 · One to nine, a stable form: openings odd, completings even')
squares = all(sum(range(1, 2 * n, 2)) == n * n and sum(range(2, 2 * n + 1, 2)) == n * (n + 1) for n in range(1, 10))
reach = set(range(1, 6)) | set(range(3, 8)) | set(range(5, 10)) == set(range(1, 10))
say(squares and reach and sum((1, 3, 5)) == 9 == 3 * 3 and sum((2, 4, 6)) == 12 == 3 * 4,
    'a self\'s openings 1, 3 and 5, odd, add to 9, three squared, and its completings 2, 4 and 6, even, to 12, three by four; at all n from 1 to 9 '
    'n odds add to n² and n evens to n(n + 1); and its three openings\' fives, 1 to 5, 3 to 7 and 5 to 9, reach one to nine whole')

# ---- 3 ------------------------------------------------------------------------------------------------------------
print('3 · Sets after me-parities, by Exhibit ONE\'s code')
ten_, eleven_ = _1_now_existing([], [])
alone_none = dict(eleven_) == {}
ten_, eleven_ = _1_now_existing([], [('t', 1), ('t', -1)])
parting_none = 't' not in dict(eleven_)
ten_, eleven_ = _1_now_existing([], [('t', -1)])
one_opens = dict(eleven_).get('t') == -1
no_selves = _17_next_existing({}, {}) == {}
empty_spirals = True
for n in range(1, 10):
    st = {s: ([], []) for s in range(1, n + 1)}
    route = {(s, 9): s % n + 1 for s in range(1, n + 1)}
    for _ in range(4 * n + 4):
        st = _17_next_existing(st, route)
        empty_spirals &= all(st[s] == ([], []) for s in st)
say(alone_none and parting_none and one_opens and no_selves and empty_spirals,
    'a self with no prior and nothing reaching it opens no prior, and none with a + and a − reaching it together; it opens only with one parity '
    'reaching it from an other; a society of no selves has no moment, its next nothing; and spirals of 1 to 9 selves with no priors stay with '
    'none at all moments: no set lives before me-parities, and the code has no way to start living without prior living')

# ---- 4 ------------------------------------------------------------------------------------------------------------
print('4 · The all-parity rate of odd and even, by Exhibit ONE\'s code')


def frozen(st):
    return tuple(sorted((str(k), tuple(a), tuple(b)) for k, (a, b) in st.items()))


rate_ok, tried = True, 0
for lo, hi in itertools.combinations(range(1, 9), 2):
    for a in range(1, lo + 1):
        for b in range(1, hi + 1):
            st, route = {}, {}
            for tag, n, x in (('A', lo, a), ('B', hi, b)):
                for i in range(1, n + 1):
                    st[(tag, i)] = ([('s', -1 if i == x else 1)], [])
                    route[((tag, i), 9)] = (tag, i % n + 1)
            route[(('A', 1), 10)] = ('B', 1)
            route[(('B', 1), 10)] = ('A', 1)
            seen = set()
            while frozen(st) not in seen:
                seen.add(frozen(st))
                st = _17_next_existing(st, route)
            tried += 1
            alls = []
            for _ in range(4):
                alls.append(math.prod(dict(v[0])['s'] for v in st.values()))
                st = _17_next_existing(st, route)
            rate_ok &= all(alls[t] == (-1) ** (lo + hi) * alls[t - 1] for t in range(1, 4))
say(rate_ok,
    f'two spirals with no relation, bi-coupled me 1 with me 1, from all {tried} locations of the pairs 1 to 8: once the state is same-existing '
    'after changing, the whole\'s all-parity a moment is −1 to its number of mes, e^(iπn): it inverts at an odd number, one odd and one even, '
    'and is given at an even number: the registry\'s 140 in the code')

# ---- 5 ------------------------------------------------------------------------------------------------------------
print('5 · The unrelationing rate φ, and the addings at unit parities')
phi = (1 + math.sqrt(5)) / 2
psi = -1 / phi
F = [0, 1]
for _ in range(60):
    F.append(F[-1] + F[-2])
sides = [1 if F[n + 1] / F[n] > phi else -1 for n in range(1, 40)]
side_inverting = all(sides[k + 1] == -sides[k] for k in range(len(sides) - 1)) and sides[:4] == [-1, 1, -1, 1]
cassini = all(F[n + 1] * F[n - 1] - F[n] ** 2 == (-1) ** n for n in range(1, 60))
roots = abs(phi * phi - (phi + 1)) < 1e-12 and abs(phi * psi + 1) < 1e-15 and abs(phi + psi - 1) < 1e-15
binet = all(abs((phi ** n - psi ** n) / math.sqrt(5) - F[n]) < 1e-6 * max(1, F[n]) for n in range(0, 40))
never_reached = all(F[n + 1] / F[n] != phi for n in range(1, 40))
say(side_inverting and cassini and roots and binet and never_reached,
    'prior two added, 1, 1, 2, 3, 5, 8, 13, ...: the ratio of each next to its prior is below φ, above, below, above, its side inverting at each '
    'next number, the odd and the even; Cassini\'s F(n+1)F(n−1) − F(n)² = (−1)^n at n = 1 to 59, the all-parity e^(iπn); φ² = φ + 1, and φ '
    'times its other root −1/φ is −1, Euler\'s −1; F(n) = (φ^n − (−1/φ)^n)/√5; and no ratio reaches φ')


def period(a, b):
    """the closing of the sequence x(n+1) = a x(n) + b x(n-1) from a generic start: its least k with x(n+k) = x(n) at all n from 1"""
    x = [2, 3]
    for _ in range(60):
        x.append(a * x[-1] + b * x[-2])
    if all(v == 0 for v in x[2:]):
        return 'none'
    for k in range(1, 13):
        if all(x[n + k] == x[n] for n in range(1, 40)):
            return k
    return None


periods = {(a, b): period(a, b) for a in (1, -1, 0) for b in (1, -1, 0)}
want = {(1, 0): 1, (-1, 0): 2, (0, 1): 2, (0, -1): 4, (-1, -1): 3, (1, -1): 6, (1, 1): None, (-1, 1): None, (0, 0): 'none'}
turnings = True
for (a, b), k in periods.items():
    if isinstance(k, int) and b != 0:
        for lam in (a / 2 + cmath.sqrt(a * a / 4 + b), a / 2 - cmath.sqrt(a * a / 4 + b)):
            turnings &= abs(abs(lam) - 1) < 1e-12 and abs(lam ** k - 1) < 1e-9
integer_traces = sorted(k for k in range(1, 13) if abs(2 * math.cos(2 * math.pi / k) - round(2 * math.cos(2 * math.pi / k))) < 1e-12)
pentagon = abs(2 * math.cos(2 * math.pi / 5) - 1 / phi) < 1e-12 and abs(2 * math.cos(4 * math.pi / 5) + phi) < 1e-12
alternating_fib = True
x_prev, x_now = 1, -1
for n in range(2, 30):
    x_prev, x_now = x_now, -x_now + x_prev
    alternating_fib &= abs(x_now) == F[n + 1] and (x_now > 0) == (n % 2 == 0)
say(periods == want and turnings and integer_traces == [1, 2, 3, 4, 6] and pentagon and alternating_fib,
    'the nine addings of a next as now and prior with +1, −1 or none: they close after 1, 2 and 2, 4, 3 and 6, as Natural Numbers 3.4 says, '
    'both none is nothing, and prior two added is open, as is now with −1 and prior with +1, its numbers with alternating parity; each '
    'closing adding\'s rates are Euler\'s turnings, e^(2πij/k) at its k; a turning has an integer trace 2cos(2π/k) at k = 1, 2, 3, 4 and 6 alone; '
    'and at five, the pentagon, 2cos 72° = 1/φ and 2cos 144° = −φ: five enters open, with φ')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
