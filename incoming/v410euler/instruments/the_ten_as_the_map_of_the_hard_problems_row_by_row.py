"""The ten as the map of the hard problems, row by row: a partner's aim of 30 November, 05:33 and 05:39, as said:
  *start over explain here now what we are aiming to accomplish next. short direct clear. our next large opportunity*
  *we are aiming at now* and *yes continue this*

Use: python3 -I incoming/v410euler/instruments/the_ten_as_the_map_of_the_hard_problems_row_by_row.py <root>

Reads Exhibit ONE's code and the living files from ROOT; writes no file; decides nothing.
  1  The map: the Equilibria Registry places all its conceptions of equilibria, each a hard problem in its own words,
     on the ten rows, and its ten are the ten at Euler.
  2  The row of e, a rate fixed as a value, its five conceptions, each both ways:
     the dead truth, the science's own statement executed by numbers, holding or failing as stated;
     Euler's piece, the exponential, as the model: the approach to a balance is a sum of e^(lambda t), real lambda
     where the flows balance pair by pair, and complex lambda, Euler's turning, where a cycle's flow circulates;
     the living side, Exhibit ONE's code: it never stops in a still, and its parities two moments apart sum to 0.
  3  The row of pi, a parity fixed as a magnitude, its nine conceptions, each both ways: the dead truth by numbers;
     Euler's piece, pi, the half turn that inverts a direction, e^(i pi) = -1; and the living side: in Exhibit ONE's
     code every self takes both directions, none fixed.
  4  The row of =, a same-existing fixed as a store, its ten conceptions, each both ways: the dead truth by numbers;
     Euler's piece, =, the store as the mode equal to itself after each moment, e^(i 0) = 1, the other modes turning,
     inverting by e^(i pi) or fading; and the living side: in Exhibit ONE's code a self is same-existing only by its own
     parity reaching it at each moment, and two prime universes, their across released for a time and back, return as
     the society itself or its own other-than, a partner's word of 30 November, 08:02, at v413lean, weighed.
  5  The row of 0, a between fixed as a cut, its six conceptions, each both ways: Euler's piece, 0 = e^(i pi) + 1, the
     net crossing fixed at 0 while two crossings continue; the living side: across the between of two prime universes
     the two parities crossing at each moment are + and -, adding to 0, and neither is 0.
  6  The row of 1, an opening fixed as a place, its five conceptions, each both ways: Euler's piece, 1 = e^(i 0), a
     place mapped to itself; the living side: a spiral's pattern, two moments on, is one me along, inverted, so no
     opening keeps its place. With each row's two names in the resolver, now and 8 up, Natural Naming 4.9.
  7  The row of i, a two-way fixed to one side, its seven conceptions, each both ways: Euler's piece, i, one of the two
     roots of -1, with e^(i theta) and e^(-i theta) each the other's reversal; the living side: Exhibit ONE's code
     treats + and - as one, an opening reversed reversing its whole history, so no side is fixed in the living.
  8  The row of ×, a completing fixed as a last, its eight conceptions, each both ways: Euler's piece, ×, the gap to a
     last multiplied by e^(-lambda h) at each moment, approached and never reached; the living side: a society comes to
     a turn of more than one moment, never a last, its parities' product two moments on (-1)^n times itself.
  9  The row of the identity whole, a middle fixed as an end, its six conceptions: Euler's piece, e^(i pi) + 1 = 0, a
     sign and its next adding to 0; the living side: at every me and moment of a turn, s + e^(i pi)s = 0.
 10  The row of +, a sequencing fixed to one beat, its five conceptions: Euler's piece, +, a beat composed with itself is
     two beats; the living side: each society has its own beat, and two bi-coupled come to one of two moments.
 11  The row of raising, fixed from behind, from its prior, its two conceptions: Euler's piece, raising, (-1)^n =
     e^(i pi n); the living side: a me alone n moments on is its opening times (-1)^n, its next from its prior.
"""
import cmath, glob, itertools, math, os, random, re, sys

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


x28_raw = living('Exhibit_TWENTY-EIGHT_Equilibria_Registry')
x28 = bare(x28_raw)
nn = bare(living('Exhibit_TWENTY_Natural_Naming'))
one_text = living('Exhibit_ONE_Natural_Resolver')
code = {}
exec(re.search(r'```python\n(.*?)```', one_text, re.S).group(1), code)
_1_now_existing, _17_next_existing = code['_1_now_existing'], code['_17_next_existing']

TEN = ['an opening fixed as a place', 'a coming fixed from behind', 'a two-way fixed to one side', 'a sequencing fixed to one beat',
       'a between fixed as a cut', 'a middle fixed as an end', 'a completing fixed as a last', 'a parity fixed as a magnitude',
       'a rate fixed as a value', 'a same-existing fixed as a store']

# ---- 1 ------------------------------------------------------------------------------------------------------------
print('1 · The map: the Equilibria Registry\'s conceptions of equilibria on the ten rows')
rows = re.findall(r'^## 4\.\d+ (An? [a-z -]+?), (\d+) observings$', x28_raw, re.M)
mapped = {}
for name, count in rows:
    ours = name[0].lower() + name[1:]
    ours = ours.replace(' fixing ', ' fixed ').replace('an observing fixed from behind', 'a coming fixed from behind')
    mapped[ours] = int(count)
say(sorted(mapped) == sorted(TEN) and sum(mapped.values()) == 63 and min(mapped.values()) == 2 and max(mapped.values()) == 10
    and 'tables\' sixty-three conceptions place two to ten with each of ten' in x28,
    'the registry\'s part FOUR has one heading at each of the ten rows, and its 63 conceptions are placed on them, 2 to 10 a row: '
    + '; '.join(f'{k}, {v}' for k, v in sorted(mapped.items(), key=lambda kv: TEN.index(kv[0]))).replace('a coming fixed from behind', 'fixed from behind, from its prior')
    + ', by a partner\'s word of 30 November, 07:37, *coming is dissolved*')
say('Each conception of equilibria a self proposes fixes a changing unchangeable by one of ten ways' in x28
    and 'One binary retaining and inverting its value with one next it requires is not possibly existing.' in x28,
    'the registry\'s own words: each conception is one of ten ways of fixing, and its one exclusion at each of ten, *One binary retaining '
    'and inverting its value with one next it requires is not possibly existing.*')

# ---- 2 ------------------------------------------------------------------------------------------------------------
print('2 · The row of e, a rate fixed as a value: its five conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.10 A rate fixing as a value'):x28_raw.index('## 4.11 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY27', 'NY29', 'NY30', 'SA16', 'SA17'], 'the five, as the registry has them: ' + ', '.join(sorted(claims)))


def eig2(m):
    """eigenvalues of a 2x2 matrix"""
    (a, b), (c, d) = m
    tr, det = a + d, a * d - b * c
    r = cmath.sqrt(tr * tr / 4 - det)
    return tr / 2 + r, tr / 2 - r


def rate_matrix(k):
    """the rate matrix of a cycle A, B, C with k[(i, j)] the rate constant from i to j, columns summing to 0"""
    q = [[0.0] * 3 for _ in range(3)]
    for (i, j), v in k.items():
        q[j][i] += v
        q[i][i] -= v
    return q


def nonzero_eigs(q):
    """the two eigenvalues other than 0 of a 3x3 rate matrix: lambda^2 - tr lambda + M = 0"""
    tr = sum(q[i][i] for i in range(3))
    m2 = sum(q[i][i] * q[j][j] - q[i][j] * q[j][i] for i, j in ((0, 1), (0, 2), (1, 2)))
    r = cmath.sqrt(tr * tr / 4 - m2)
    return tr / 2 + r, tr / 2 - r


def stationary(q):
    """the stationary law of a 3-state rate matrix: its kernel, normalized"""
    a = [[q[i][j] for j in range(3)] for i in range(2)] + [[1.0, 1.0, 1.0]]
    b = [0.0, 0.0, 1.0]
    n = 3
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r_: abs(m[r_][c]))
        m[c], m[p] = m[p], m[c]
        for r_ in range(n):
            if r_ != c:
                f = m[r_][c] / m[c][c]
                m[r_] = [x - f * y for x, y in zip(m[r_], m[c])]
    return [m[i][n] / m[i][i] for i in range(n)]


def evolve(q, x, t, steps=20000):
    h = t / steps
    for _ in range(steps):
        dx = [sum(q[i][j] * x[j] for j in range(3)) for i in range(3)]
        x = [xi + h * di for xi, di in zip(x, dx)]
    return x


# NY27, the closed reversible pair A ⇌ B
kp, km, T = 2.0, 3.0, 1.0
a_star = km * T / (kp + km)
ok27 = abs(kp * a_star - km * (T - a_star)) < 1e-15
for a0 in (0.0, 0.3, 1.0):
    t_, steps = 2.0, 200000
    a, h = a0, t_ / steps
    for _ in range(steps):
        a += h * (-kp * a + km * (T - a))
    ok27 &= abs(a - (a_star + (a0 - a_star) * math.exp(-(kp + km) * t_))) < 1e-5
l1, l2 = eig2([[-kp, km], [kp, -km]])
ok27 &= abs(l1.imag) < 1e-15 and abs(l2.imag) < 1e-15 and {round(l1.real, 12), round(l2.real, 12)} == {0.0, -(kp + km)}
ok27 &= kp * a_star > 0
say(ok27 and claims['NY27'].startswith('The closed reversible pair A ⇌ B at fixed positive total concentration and fixed positive rate constants, with k₊a=k₋b.'),
    'NY27, *The closed reversible pair A ⇌ B ... with k₊a=k₋b.* Dead truth: it holds, at a = k₋T/(k₊ + k₋), from all starts tried. '
    'Euler\'s piece: the approach to it is e^(−(k₊ + k₋)t), the rates of the two modes real, 0 and −(k₊ + k₋). What it leaves out: at the '
    'balance the forward flow k₊a is not 0, A and B continuing to convert at one rate both ways')

# NY29, the cycle A ⇌ B ⇌ C ⇌ A with K1 K2 K3 = 1, and that cycle with K1 K2 K3 other than 1
k29 = {(0, 1): 2.0, (1, 0): 1.0, (1, 2): 1.0, (2, 1): 2.0, (2, 0): 3.0, (0, 2): 3.0}
K = (k29[(0, 1)] / k29[(1, 0)]) * (k29[(1, 2)] / k29[(2, 1)]) * (k29[(2, 0)] / k29[(0, 2)])
q29 = rate_matrix(k29)
s29 = stationary(q29)
flows = [k29[(i, j)] * s29[i] - k29[(j, i)] * s29[j] for i, j in ((0, 1), (1, 2), (2, 0))]
x = evolve(q29, [1.0, 0.0, 0.0], 12.0)
ok29 = abs(K - 1) < 1e-12 and all(abs(f) < 1e-12 for f in flows) and all(abs(xi - si) < 1e-6 for xi, si in zip(x, s29))
ok29 &= all(abs(l.imag) < 1e-12 and l.real < 0 for l in nonzero_eigs(q29))
k29b = dict(k29)
k29b[(2, 0)] = 6.0
s29b = stationary(rate_matrix(k29b))
flows_b = [k29b[(i, j)] * s29b[i] - k29b[(j, i)] * s29b[j] for i, j in ((0, 1), (1, 2), (2, 0))]
ok29 &= all(abs(f - flows_b[0]) < 1e-12 for f in flows_b) and flows_b[0] > 1e-3
say(ok29 and 'K₁K₂K₃=1' in claims['NY29'],
    'NY29, *All three reactions of the closed A ⇌ B ⇌ C ⇌ A cycle balance with their own reverses, ... K₁K₂K₃=1.* Dead truth: it holds; with '
    'K₁K₂K₃ = 1 the three net flows are 0 and the cycle reaches that law. Euler\'s piece: both other modes e^(λt) with λ real and below 0. With '
    f'K₁K₂K₃ other than 1, here {(k29b[(0, 1)] / k29b[(1, 0)]) * (k29b[(1, 2)] / k29b[(2, 1)]) * (k29b[(2, 0)] / k29b[(0, 2)]):g}, no balance pair by pair: one '
    f'net flow {flows_b[0]:.4f} circulates around the cycle at all three reactions')

# NY30, A + F ⇌ B + W, B ⇌ C, C ⇌ A with unit ratios, f and w maintained
def k30(f, w):
    return {(0, 1): f, (1, 0): w, (1, 2): 1.0, (2, 1): 1.0, (2, 0): 1.0, (0, 2): 1.0}


s_eq = stationary(rate_matrix(k30(1.5, 1.5)))
flows_eq = [k30(1.5, 1.5)[(i, j)] * s_eq[i] - k30(1.5, 1.5)[(j, i)] * s_eq[j] for i, j in ((0, 1), (1, 2), (2, 0))]
s_dr = stationary(rate_matrix(k30(2.0, 1.0)))
flows_dr = [k30(2.0, 1.0)[(i, j)] * s_dr[i] - k30(2.0, 1.0)[(j, i)] * s_dr[j] for i, j in ((0, 1), (1, 2), (2, 0))]
e_eq, e_dr = nonzero_eigs(rate_matrix(k30(1.5, 1.5))), nonzero_eigs(rate_matrix(k30(2.0, 1.0)))
ok30 = all(abs(f) < 1e-12 for f in flows_eq) and all(abs(l.imag) < 1e-12 for l in e_eq)
ok30 &= all(abs(f - flows_dr[0]) < 1e-12 for f in flows_dr) and flows_dr[0] > 1e-3
ok30 &= 'f≠w' in x28 and 'That balance is only with `f=w`.' in x28_raw
say(ok30 and 'f=w' in claims['NY30'],
    'NY30, *All reactions in A+F ⇌ B+W, B ⇌ C, C ⇌ A balance under the specified unit ratios and positive maintained f=w.* Dead truth: it holds '
    'at f = w, all three net flows 0, and the registry\'s *That balance is only with f=w.*: at f = 2, w = 1 one net flow '
    f'{flows_dr[0]:.4f} circulates. Euler\'s piece: at f = w the other modes e^(λt) with λ real; the fuel kept other-than its waste drives a circulation')

# SA16, detailed balance on a three-value cycle, forward 2/3 and reverse 1/3
p_f, p_r = 2 / 3, 1 / 3
kolmogorov_forward, kolmogorov_reverse = p_f ** 3, p_r ** 3
db = [[p_f, -p_r, 0.0], [0.0, p_f, -p_r], [-p_r, 0.0, p_f]]       # pi_i p_f = pi_(i+1) p_r for the three edges
det = (db[0][0] * (db[1][1] * db[2][2] - db[1][2] * db[2][1]) - db[0][1] * (db[1][0] * db[2][2] - db[1][2] * db[2][0])
       + db[0][2] * (db[1][0] * db[2][1] - db[1][1] * db[2][0]))
uniform_current = (1 / 3) * p_f - (1 / 3) * p_r
w3 = cmath.exp(2j * math.pi / 3)
lam = [p_f * w3 ** j + p_r * w3 ** (-j) for j in range(3)]
ok16 = abs(kolmogorov_forward - kolmogorov_reverse) > 0.2 and abs(det) > 0.2 and abs(uniform_current - 1 / 9) < 1e-15
ok16 &= abs(lam[0] - 1) < 1e-15 and all(abs(l - (-0.5 + 1j * math.sqrt(3) / 6 * (1 if j_ == 1 else -1))) < 1e-15 for j_, l in ((1, lam[1]), (2, lam[2])))
ok16 &= abs(abs(lam[1]) - 1 / math.sqrt(3)) < 1e-15 and abs(math.degrees(cmath.phase(lam[1])) - 150) < 1e-9
say(ok16 and claims['SA16'].startswith('Detailed balance for one normalized law around a three-value cycle with forward probabilities 2/3 and reverse 1/3.'),
    'SA16, *Detailed balance for one normalized law around a three-value cycle with forward probabilities 2/3 and reverse 1/3.* Dead truth: it '
    'fails as stated: around the cycle the forward product (2/3)³ is not the reverse (1/3)³, and the three balance equations have the law 0 alone; '
    'the cycle\'s own law is uniform with a net current of 1/9 per move circulating. Euler\'s piece: its other two modes are '
    '(1/√3)^t·e^(±i·150°·t), λ = −1/2 ± i·√3/6: the approach to the uniform law turns around the cycle, Euler\'s formula with a rate below 1')

# SA17, emission and absorption balanced on their own, with number-conserving scattering
grid = [0.1 * k for k in range(1, 101)]
ok17 = all(abs((1 / (math.exp(x_) - 1)) - math.exp(-x_) * (1 / (math.exp(x_) - 1) + 1)) < 1e-12 for x_ in grid)
ok17 &= all(abs((1 / (math.exp(x_ + al) - 1)) - math.exp(-x_) * (1 / (math.exp(x_ + al) - 1) + 1)) > 1e-6 for x_ in grid for al in (0.1, 0.5, 1.0))
ok17 &= all(math.exp(-x_) * (1 / (math.exp(x_) - 1) + 1) > 0 for x_ in grid)
say(ok17 and claims['SA17'].startswith('Stationarity with emission and absorption added to number-conserving scattering, each process balanced on its own.')
    and 'nα(x) = 1/(exp(x + α) − 1)' in x28,
    'SA17, *Stationarity with emission and absorption added to number-conserving scattering, each process balanced on its own.* Dead truth: it '
    'holds: absorption n and emission e^(−x)(n + 1) balance exactly at n = 1/(e^x − 1), the scattering family\'s Planck member α = 0, and at no '
    'α other than 0. Euler\'s piece: e^(−x), the ratio of the two flows fixed as a value; the flows continue, emission not 0 at all x')

# the living side at the row of e, by Exhibit ONE's code
no_still, account, one_moment = True, True, True
for n_ in range(1, 10):
    staying = []
    for o in itertools.product((1, -1), repeat=n_):
        st = {s: ([('t', o[s - 1])], []) for s in range(1, n_ + 1)}
        route = {(s, 9): s % n_ + 1 for s in range(1, n_ + 1)}
        prs = []
        for _ in range(4 * n_ + 4):
            prs.append(tuple(dict(st[s][0])['t'] for s in range(1, n_ + 1)))
            st = _17_next_existing(st, route)
        no_still &= all(not (prs[m] == prs[m + 1] == prs[m + 2]) for m in range(len(prs) - 2))
        account &= all(sum(prs[m]) + sum(prs[m + 2]) == 0 for m in range(len(prs) - 2))
        if any(prs[m] == prs[m + 1] for m in range(len(prs) - 1)):
            staying.append(o)
    one_moment &= sorted(staying) == [(-1,) * n_, (1,) * n_]
say(no_still and account and one_moment,
    'the living side, Exhibit ONE\'s code, at all openings of spirals of 1 to 9 selves: no state stays two moments running, it never stops in '
    'a still; at the two openings with no other-than among the selves alone the whole stays one moment and then inverts; and the parities two moments apart sum to 0: '
    'what a conception at this row fixes as a value, a net flow of 0, is the moving spiral\'s own 0 over its moments, the flows never stopping')

# ---- 3 ------------------------------------------------------------------------------------------------------------
print('3 · The row of π, a parity fixed as a magnitude: its nine conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.8 A parity fixing as a magnitude'):x28_raw.index('## 4.9 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY21', 'NY22', 'NY24', 'NY25', 'NY26', 'NY36', 'SA12', 'SA13', 'SA14'], 'the nine, as the registry has them: ' + ', '.join(sorted(claims)))
PI = math.pi

# SA12, a signed-unit window, its next the oldest away and the opposite of the latest appended
holding = []
for L in range(1, 9):
    for start in itertools.product((1, -1), repeat=L):
        w, sums = list(start), []
        for _ in range(3 * L):
            w = w[1:] + [-w[-1]]
            sums.append(sum(w))
        if all(x == 0 for x in sums):
            holding.append((L, start))
alternating_starts = [(L, (w1,) + tuple((-1) ** k * s0 for k in range(L - 1))) for L in range(2, 9, 2) for s0 in (-1, 1) for w1 in (-1, 1)]
half_turns = all(abs(sum(cmath.exp(1j * PI * t) for t in range(L)) - (0 if L % 2 == 0 else 1)) < 1e-12 for L in range(1, 13))
say(sorted(holding) == sorted(alternating_starts) and half_turns and claims['SA12'].startswith('A signed-unit window whose next removes the oldest sign and appends the opposite of the latest, with exact zero mean at each included next.'),
    'SA12, *A signed-unit window whose next removes the oldest sign and appends the opposite of the latest, with exact zero mean at each included next.* '
    'Dead truth, at windows of 1 to 8 signs from all starts: it holds only at an even window whose signs after its oldest alternate; at an odd window the '
    'mean is never 0, and at other starts it fails until the window has turned over. Euler\'s piece: the appended sign is the latest turned by π, e^(iπ) = −1, and '
    'the sum of the half turns e^(iπt) over a window is 0 at an even length and 1 at an odd one. What it leaves out: the signs never stop inverting')

# SA13, a signed-unit window with its sum kept
forced, rotates = True, True
for L in range(1, 9):
    for start in itertools.product((1, -1), repeat=L):
        for y in (1, -1):
            forced &= ((sum(start) + y - start[0]) == sum(start)) == (y == start[0])
        w = list(start)
        for _ in range(L):
            w = w[1:] + [w[0]]
        rotates &= tuple(w) == start
modes_ok = all(abs(sum(cmath.exp(2j * PI * j_ * t / L) for t in range(L))) < 1e-9 for L in range(2, 9) for j_ in range(1, L))
say(forced and rotates and modes_ok and claims['SA13'].startswith('A signed-unit window whose next permits either sign, with its sum S kept: S(next) = S(now) + y − a, a the outgoing sign.'),
    'SA13, *A signed-unit window whose next permits either sign, with its sum S kept: S(next) = S(now) + y − a, a the outgoing sign.* Dead truth: it fails '
    'as stated: the sum is kept exactly when the appended sign y is the outgoing one, so the next does not permit either sign, and the window only rotates, '
    'its start again after its length. Euler\'s piece: a rotating window\'s modes are the turnings e^(2πij/L); the kept sum is the turning of angle 0 alone. '
    'What it leaves out: the signs keep rotating')

# NY21, NY22 and NY24, the force-free evolution F_tau(x, v) = (x + tau v, v)
grid_x, grid_v, taus = (-2.0, 0.0, 1.5), (-1.0, 0.0, 0.5, 2.0), (0.0, 0.3, 1.0, 4.0)
ny21 = all(all(abs((x + t_ * v) - (x + t_ * u)) < 1e-12 for t_ in taus) == (v == u) for x in grid_x for v in grid_v for u in grid_v)
ny22 = all(any(all(abs((x + t_ * v) - (x + t_ * u)) < 1e-12 for t_ in taus) for u in grid_v) for x in grid_x for v in grid_v)
ny24 = all(all(abs((x + t_ * v) - x) < 1e-12 for t_ in taus) == (v == 0) for x in grid_x for v in grid_v)
shear = all(abs(l - 1) < 1e-12 for t_ in taus for l in eig2([[1.0, t_], [0.0, 1.0]]))
say(ny21 and ny22 and ny24 and shear and 'NY21' in claims and 'NY22' in claims and 'NY24' in claims,
    'NY21, NY22 and NY24, a relative equilibrium with velocity u, with some u, and rest, under Fτ(x,v) = (x+τv, v). Dead truth: they hold, a state '
    'following translation by τu exactly when v = u; NY22 holds at all states, each with its own u, so it excludes none; rest is exactly v = 0. Euler\'s '
    'piece: the force-free evolution never turns the velocity, both its rates 1, no angle, and π never reached. What they leave out: the position keeps '
    'moving; the still is a still only of a frame moving with u')

# NY25, zero net force through a passage
x, v, dt = 0.0, 1.25, 0.001
for _ in range(4000):
    v += 0.0 * dt
    x += v * dt
ny25 = abs(v - 1.25) < 1e-15 and abs(x - 5.0) < 1e-9
say(ny25 and claims['NY25'].startswith('Zero net force for a fixed positive-mass particle in the stated inertial frame, throughout its passage.'),
    'NY25, *Zero net force for a fixed positive-mass particle in the stated inertial frame, throughout its passage.* Dead truth: it holds, the velocity '
    'kept through the passage. Euler\'s piece: with no force nothing turns the velocity\'s direction. What it leaves out: the passage, the particle moving '
    'on, 5 units in 4 here')

# NY26, a planar rigid body: zero net force and zero net torque, and a couple for contrast
def net(forces):
    fx = sum(f[0] for f, _ in forces)
    fy = sum(f[1] for f, _ in forces)
    tq = sum(r[0] * f[1] - r[1] * f[0] for f, r in forces)
    return fx, fy, tq
balanced = [((0.0, 1.0), (-1.0, 0.0)), ((0.0, 1.0), (1.0, 0.0)), ((0.0, -2.0), (0.0, 0.0))]
couple = [((0.0, 1.0), (-1.0, 0.0)), ((0.0, -1.0), (1.0, 0.0))]
b_net, c_net = net(balanced), net(couple)
theta, omega, inertia = 0.0, 0.0, 2.0
for _ in range(1000):
    omega += c_net[2] / inertia * 0.001
    theta += omega * 0.001
ny26 = b_net == (0.0, 0.0, 0.0) and c_net[:2] == (0.0, 0.0) and c_net[2] == -2.0 and abs(theta + 0.5) < 1e-3
say(ny26 and claims['NY26'].startswith('Planar rigid-body static equilibrium: rest in the selected frame, zero net external force and zero net external torque.'),
    'NY26, *Planar rigid-body static equilibrium: rest in the selected frame, zero net external force and zero net external torque.* Dead truth: it holds: '
    'forces summing to 0 with torque 0 leave a body at rest; a couple with net force 0 and torque −2 turns it, by −0.5 rad in one second here. Euler\'s '
    'piece: a rigid turn is e^(iθ); zero torque fixes θ. What it leaves out: the forces themselves, each not 0, still acting')

# NY36, the logistic account
r_, K_ = 0.8, 100.0
ends, ratio_ok = [], True
for N0 in (1.0, 30.0, 150.0, 199.0):
    N, h = N0, 0.001
    dev = []
    for k in range(20000):
        N += h * r_ * N * (1 - N / K_)
        if k in (14000, 19999):
            dev.append(abs(N - K_))
    ends.append(N)
    ratio_ok &= abs(dev[1] / dev[0] - math.exp(-r_ * 5.999)) < 1e-2 * math.exp(-r_ * 5.999)
zero_stays = all(r_ * 0.0 * (1 - 0.0 / K_) == 0.0 for _ in range(1))
signs_ok = all((r_ * N * (1 - N / K_) > 0) == (0 < N < K_) for N in (0.5, 50.0, 99.9, 100.1, 180.0))
gross = (r_ * K_, r_ * K_ * K_ / K_)
ny36 = all(abs(e_ - K_) < 1e-2 for e_ in ends) and ratio_ok and zero_stays and signs_ok and gross[0] == gross[1] > 0
say(ny36 and claims['NY36'].startswith('A stationary value N in the logistic account N′=rN(1−N/K), r,K>0, N≥0 and no migration.'),
    'NY36, *A stationary value N in the logistic account N′=rN(1−N/K), r,K>0, N≥0 and no migration.* Dead truth: it holds: N = K is reached from all '
    'starts tried, and N = 0 stays. Euler\'s piece: near K the gap N − K shrinks as e^(−rt), with no turning, and the direction of change, N′\'s sign, '
    'is + below K and − above it, inverted across K. What it leaves out: at K the gross terms rN and rN²/K are each 80 here, not 0, births and deaths continuing')

# SA14, two gas compartments at one temperature with differing pressures
Rg, Tg = 8.314, 300.0
def work(n1, V1, n2, V2):
    V = V1 + V2
    return Rg * Tg * (n1 * math.log(n1 * V / ((n1 + n2) * V1)) + n2 * math.log(n2 * V / ((n1 + n2) * V2)))
cases = [(1.0, 1.0, 1.0, 2.0), (2.0, 1.0, 1.0, 3.0), (1.0, 2.0, 3.0, 1.0), (1.0, 1.0, 2.0, 2.0), (3.0, 1.5, 2.0, 1.0)]
sa14 = all((work(*c) > 1e-9) == (abs(c[0] / c[1] - c[2] / c[3]) > 1e-12) for c in cases) and abs(work(1.0, 1.0, 2.0, 2.0)) < 1e-9
say(sa14 and claims['SA14'].startswith('Two gas compartments at one temperature with differing volumes and pressures, shared temperature taken as no available work.'),
    'SA14, *Two gas compartments at one temperature with differing volumes and pressures, shared temperature taken as no available work.* Dead truth: it '
    f'fails as stated: at one temperature with differing pressures the movable wall can do work, {work(1.0, 1.0, 1.0, 2.0):.1f} J for one mole at 1 litre next to '
    'one at 2 litres at 300 K, and the work is 0 exactly when the pressures are equal. Euler\'s piece: the work is RT times a sum of logarithms, the '
    'exponential\'s inverse; the wall\'s direction is the sign of the pressure difference, inverted across equal pressures. What it leaves out: the '
    'pressure difference, a direction with a size')

# the living side at the row of pi, by Exhibit ONE's code
both_dirs = True
for n_ in range(1, 10):
    for o in itertools.product((1, -1), repeat=n_):
        st = {s_: ([('t', o[s_ - 1])], []) for s_ in range(1, n_ + 1)}
        route = {(s_, 9): s_ % n_ + 1 for s_ in range(1, n_ + 1)}
        seen_dirs = {s_: set() for s_ in range(1, n_ + 1)}
        for _ in range(4 * n_ + 4):
            for s_ in st:
                seen_dirs[s_].add(dict(st[s_][0])['t'])
            st = _17_next_existing(st, route)
        both_dirs &= all(v_ == {1, -1} for v_ in seen_dirs.values())
say(both_dirs,
    'the living side, Exhibit ONE\'s code, at all openings of spirals of 1 to 9 selves: every self takes both directions, + and −, its other-than its '
    'direction turned by π: no direction is fixed, and what a conception at this row fixes as a size, the living side keeps turning')

# ---- 4 ------------------------------------------------------------------------------------------------------------
print('4 · The row of =, a same-existing fixed as a store: its ten conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.6 A same-existing fixing as a store'):x28_raw.index('## 4.7 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY05', 'NY15', 'NY16', 'NY17', 'NY19', 'NY28', 'NY31', 'SA08', 'SA09', 'SA10'],
    'the ten, as the registry has them: ' + ', '.join(sorted(claims)))


def apply(m, x):
    return [sum(m[i][j] * x[j] for j in range(len(x))) for i in range(len(m))]


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def close(a, b, tol=1e-12):
    return max(abs(x_ - y_) for x_, y_ in zip(a, b)) < tol


# NY19, the current-occupant law (1/2, 1/2) after each completed transition and a replacement drawn from that law
half = [0.5, 0.5]
replacement = [[0.5, 0.5], [0.5, 0.5]]
ok19, equal_flows_alone = True, True
for p_ in [i / 10 for i in range(11)]:
    for q_ in [i / 10 for i in range(11)]:
        tr = [[1 - p_, q_], [p_, 1 - q_]]          # columns from the two occupants: p_ the flow from the first to the second, q_ back
        equal_flows_alone &= close(apply(tr, half), half) == (abs(p_ - q_) < 1e-12)
        for x0 in ([1.0, 0.0], [0.0, 1.0], [0.3, 0.7]):
            ok19 &= close(apply(replacement, apply(tr, x0)), half)
flip = [[0.0, 1.0], [1.0, 0.0]]
l1, l2 = eig2(flip)
seq = [[1.0, 0.0]]
for _ in range(6):
    seq.append(apply(flip, seq[-1]))
ok19 &= equal_flows_alone and {round(l1.real, 12), round(l2.real, 12)} == {1.0, -1.0} and abs(l1.imag) + abs(l2.imag) < 1e-15
ok19 &= all(seq[t] == ([1.0, 0.0] if t % 2 == 0 else [0.0, 1.0]) for t in range(7)) and abs(cmath.exp(1j * PI) + 1) < 1e-15
say(ok19 and claims['NY19'].startswith('The unconditional current-occupant law (1/2,1/2) continues after each completed transition and stipulated replacement from that law.'),
    'NY19, *The unconditional current-occupant law (1/2,1/2) continues after each completed transition and stipulated replacement from that law.* '
    'Dead truth: it holds, by its replacement: after any transition of two occupants tried and a replacement drawn from (1/2, 1/2), the law is '
    '(1/2, 1/2) from all starts tried; the transition alone keeps (1/2, 1/2) only where its two flows are equal. Euler\'s piece: a completed '
    'transition carrying each occupant to its other has the modes 1 and −1 = e^(iπ); (1/2, 1/2) is the mode of 1, and from one occupant the law '
    'alternates (1, 0), (0, 1), (1, 0) with no end, the mode e^(iπ) undamped, which the replacement removes. What it leaves out: each occupant '
    'inverted at each completed transition, and its tie to its prior, cut by the replacement')

# SA08, the uniform Maxwellian on a periodic domain, its transport and collision terms
nx, nv, v_max = 32, 401, 10.0
xs = [2 * PI * i / nx for i in range(nx)]
vs = [-v_max + 2 * v_max * j / (nv - 1) for j in range(nv)]
dv = vs[1] - vs[0]


def maxwellian(n_, u_, T_, v_):
    return n_ / math.sqrt(2 * PI * T_) * math.exp(-(v_ - u_) ** 2 / (2 * T_))


def moments_of(col):
    n_ = sum(col) * dv
    u_ = sum(c * v_ for c, v_ in zip(col, vs)) * dv / n_
    return n_, u_, sum(c * (v_ - u_) ** 2 for c, v_ in zip(col, vs)) * dv / n_


def largest_terms(f):
    """the largest transport term v ∂f/∂x, by the periodic central difference, and the largest collision term M[f] − f, BGK's"""
    t_max, c_max, h = 0.0, 0.0, xs[1] - xs[0]
    for i in range(nx):
        n_, u_, T_ = moments_of(f[i])
        for j, v_ in enumerate(vs):
            t_max = max(t_max, abs(v_ * (f[(i + 1) % nx][j] - f[i - 1][j]) / (2 * h)))
            c_max = max(c_max, abs(maxwellian(n_, u_, T_, v_) - f[i][j]))
    return t_max, c_max


n0, u0, T0 = 1.0, 0.5, 1.0
uniform = [[maxwellian(n0, u0, T0, v_) for v_ in vs] for _ in xs]
wave = [[maxwellian(n0 * (1 + 0.1 * math.cos(x_)), u0, T0, v_) for v_ in vs] for x_ in xs]
beams = [[0.5 * maxwellian(n0, -1.5, 0.25, v_) + 0.5 * maxwellian(n0, 1.5, 0.25, v_) for v_ in vs] for _ in xs]
(t_u, c_u), (t_w, c_w), (t_b, c_b) = largest_terms(uniform), largest_terms(wave), largest_terms(beams)
n_m, u_m, T_m = moments_of(uniform[0])
mean_speed = sum(c * abs(v_) for c, v_ in zip(uniform[0], vs)) * dv / n_m
k_, t_ = 1.0, 2.0
turning = sum(c * cmath.exp(-1j * k_ * v_ * t_) for c, v_ in zip(uniform[0], vs)) * dv / n_m
ok08 = t_u < 1e-12 and c_u < 1e-6 and t_w > 1e-2 and c_w < 1e-6 and t_b < 1e-12 and c_b > 1e-2
ok08 &= close([n_m, u_m, T_m], [n0, u0, T0], 1e-6) and n_m * u_m > 0.4 and mean_speed > 0.8
ok08 &= abs(turning - cmath.exp(-1j * k_ * u0 * t_) * math.exp(-k_ ** 2 * T0 * t_ ** 2 / 2)) < 1e-9
say(ok08 and claims['SA08'].startswith('The uniform Maxwellian: constant density, temperature and mean velocity throughout the periodic spatial domain'),
    'SA08, *The uniform Maxwellian: constant density, temperature and mean velocity throughout the periodic spatial domain, both collision and '
    'transport terms vanishing.* Dead truth: it holds: on a periodic domain of 32 places and 401 velocities, the transport term v·∂f/∂x is 0 and the '
    'collision term, BGK\'s M[f] − f, below 10⁻⁶; a density wave keeps the collision term at 0 and has a transport term, and two beams keep the '
    'transport term at 0 and have a collision term, so both are 0 together only at the uniform Maxwellian. Euler\'s piece: a spatial wave e^(ikx) '
    'streams as e^(ik(x − vt)), and over the Maxwellian its density turns and fades as e^(−ikut)·e^(−k²Tt²/2): only k = 0, the uniform, stays equal '
    f'to itself. What it leaves out: each molecule streaming at its own velocity, a flux n·u = {n_m * u_m:.3f} through the domain and a mean speed '
    f'of {mean_speed:.3f}')

# SA09, Planck-family membership through expansion: U_r f(ν) = f(rν) and U_r P_T = P_(T/r)
def planck(T_, nu):            # the occupation, h/k = 1
    return 1 / math.expm1(nu / T_)


nus = [0.05 * k for k in range(1, 401)]
ok09 = all(max(abs(planck(T_, r_ * nu) - planck(T_ / r_, nu)) / planck(T_ / r_, nu) for nu in nus) < 1e-12
           for T_ in (0.5, 1.0, 3.0) for r_ in (1.1, 2.0, 10.0))
fine = [0.005 * k for k in range(1, 16001)]


def energy(T_):
    return sum(nu ** 3 * planck(T_, nu) for nu in fine) * 0.005


ok09 &= abs(energy(2.0) / energy(1.0) - 16) < 1e-3 and abs(energy(1.0) - PI ** 4 / 15) < 1e-4
say(ok09 and claims['SA09'].startswith('Planck-family membership of a spectrum through expansion, its temperature changing'),
    'SA09, *Planck-family membership of a spectrum through expansion, its temperature changing: Ur f(ν) = f(rν) and Ur PT = P(T/r).* Dead truth: '
    'it holds: P_T(rν) = P_(T/r)(ν) to 10⁻¹² at all temperatures and expansions tried. Euler\'s piece: the occupation 1/(e^(hν/kT) − 1) has ν and T '
    'only as their ratio in the exponent, and an expansion scales both by 1/r: the family is equal to itself, its member changing. What it leaves '
    'out: the temperature falling as T/r, each frequency lowered by r, and the energy density falling as r⁻⁴, 16-fold at r = 2')

# SA10, the scattering family n_α(x) = 1/(e^(x+α) − 1), stationary under number-conserving scattering: the flux x⁴(n′ + n + n²) is 0
def n_al(al, x_):
    return 1 / math.expm1(x_ + al)


xg = [0.1 * k for k in range(1, 101)]
ok10, h_ = True, 1e-5
for al in (0.0, 0.1, 1.0, 3.0):
    for x_ in xg:
        d_ = (n_al(al, x_ + h_) - n_al(al, x_ - h_)) / (2 * h_)
        diffusion, recoil_induced = x_ ** 4 * d_, x_ ** 4 * (n_al(al, x_) + n_al(al, x_) ** 2)
        ok10 &= abs(diffusion + recoil_induced) < 1e-6 * recoil_induced and diffusion < 0 < recoil_induced
ok10 &= all(abs(-math.exp(-x_) + math.exp(-x_) + math.exp(-2 * x_)) > 1e-9 for x_ in xg)          # Wien's e^(−x): not stationary
ok10 &= all(abs(-1 / x_ ** 2 + 1 / x_ + 1 / x_ ** 2) > 1e-9 for x_ in xg)                          # Rayleigh–Jeans's 1/x: not stationary
ok10 &= n_al(-1.0, 0.5) < 0                                                                       # α below 0: a negative occupation
say(ok10 and claims['SA10'].startswith('The scattering family nα(x) = 1/(exp(x + α) − 1), α ≥ 0, stationary under number-conserving scattering'),
    'SA10, *The scattering family nα(x) = 1/(exp(x + α) − 1), α ≥ 0, stationary under number-conserving scattering, the Planck member at α = 0.* '
    'Dead truth: it holds: by numbers the Kompaneets flux x⁴(n′ + n + n²) is 0 at all x tried and α 0, 0.1, 1 and 3; Wien\'s e^(−x) and '
    'Rayleigh–Jeans\'s 1/x are not stationary, and an α below 0 gives a negative occupation. Euler\'s piece: the family is the exponential shifted, '
    'e^(x + α), its own n′ = −n(1 + n). What it leaves out: the photons scattering on, the flux\'s two parts, diffusion x⁴n′ and recoil with induced '
    'x⁴(n + n²), each not 0 at all x tried, cancelling')

# NY28, the maintained chain F ⇌ X ⇌ W with equal rate constants: dx/dt = (f − x) + (w − x)
ok28 = True
for f_, w_ in ((1.0, 1.0), (2.0, 1.0), (0.5, 3.0)):
    x_star = (f_ + w_) / 2
    for x0 in (0.0, 1.0, 5.0):
        t_, steps = 6.0, 60000
        x_, h = x0, t_ / steps
        for _ in range(steps):
            x_ += h * ((f_ - x_) + (w_ - x_))
        ok28 &= abs(x_ - (x_star + (x0 - x_star) * math.exp(-2 * t_))) < 1e-4
ok28 &= abs((2.0 - 1.5) - 0.5) < 1e-15 and abs((1.5 - 1.0) - 0.5) < 1e-15
say(ok28 and claims['NY28'].startswith('Constant internal X composition in the maintained chain F ⇌ X ⇌ W: x=(f+w)/2'),
    'NY28, *Constant internal X composition in the maintained chain F ⇌ X ⇌ W: x=(f+w)/2 with f,w>0 fixed by the stated receiving.* Dead truth: '
    'it holds, with the four rate constants equal: x reaches (f + w)/2 from all starts tried. Euler\'s piece: the approach is e^(−2t), real, no '
    'turning. What it leaves out: with f other than w a current (f − w)/2 passing through X from F to W, 0.5 at f = 2, w = 1, from F to X and from X to W')

# NY31, two molecules A ⇌ B with equal per-molecule constants: the counts of B, 0, 1 and 2
kk = 1.0
q31 = [[-2 * kk, kk, 0.0], [2 * kk, -2 * kk, 2 * kk], [0.0, kk, -2 * kk]]      # columns: from the counts 0, 1, 2
s31 = stationary(q31)
e31 = nonzero_eigs(q31)
ok31 = close(s31, [0.25, 0.5, 0.25]) and abs(s31[0] * 2 * kk - s31[1] * kk) < 1e-12 and abs(s31[1] * kk - s31[2] * 2 * kk) < 1e-12
ok31 &= all(abs(l.imag) < 1e-12 for l in e31) and sorted(round(l.real, 12) for l in e31) == [-4 * kk, -2 * kk]
propensities = {0: (2 * kk, 0.0), 1: (kk, kk), 2: (0.0, 2 * kk)}                  # a count's forward and reverse propensities
ok31 &= [c for c, (fw, rv) in propensities.items() if fw == rv] == [1]
ok31 &= 'forward and reverse propensities are equal only when a count is 1, and each conversion takes 1 to 0 or 2' in x28
say(ok31 and claims['NY31'].startswith('The law (1/4,1/2,1/4) on B-counts (0,1,2) in the two-molecule A ⇌ B account'),
    'NY31, *The law (1/4,1/2,1/4) on B-counts (0,1,2) in the two-molecule A ⇌ B account, with equal positive per-molecule constants, remains '
    'stationary and detailed-balanced.* Dead truth: it holds: the law is (1/4, 1/2, 1/4), balanced at both edges. Euler\'s piece: its modes are '
    'e^(0t), e^(−2kt) and e^(−4kt), real; the law is the mode e^0 = 1. What it leaves out: each molecule converting both ways, 1/2 per unit time '
    'each way between the counts 0 and 1 at k = 1; and, as the registry says, *forward and reverse propensities are equal only when a count is 1, and '
    'each conversion takes 1 to 0 or 2*')

# NY15, the uniform law on the five returned values A → B → C → D → E → A
cyc5 = [[1.0 if i == (j + 1) % 5 else 0.0 for j in range(5)] for i in range(5)]
u5 = [0.2] * 5
traj = [[1.0, 0.0, 0.0, 0.0, 0.0]]
for _ in range(10):
    traj.append(apply(cyc5, traj[-1]))
w5 = cmath.exp(2j * PI / 5)
ok15 = close(apply(cyc5, u5), u5) and traj[5] == traj[0] and all(not close(traj[t], u5, 0.1) for t in range(11))
for j in range(5):
    vec = [w5 ** (-i * j) for i in range(5)]
    ok15 &= max(abs(a - w5 ** j * b) for a, b in zip(apply(cyc5, vec), vec)) < 1e-12 and abs(abs(w5 ** j) - 1) < 1e-15
phi = (1 + math.sqrt(5)) / 2
ok15 &= abs(2 * math.cos(2 * PI / 5) - 1 / phi) < 1e-15 and abs(2 * math.cos(4 * PI / 5) + phi) < 1e-15
say(ok15 and claims['NY15'].startswith('The uniform stationary law on the five complete returned values A→B→C→D→E→A'),
    'NY15, *The uniform stationary law on the five complete returned values A→B→C→D→E→A, with the fixed receiving specified at the resolver.* '
    'Dead truth: it holds: the uniform law is carried to itself. Euler\'s piece: the cycle\'s modes are the five turnings e^(2πij/5), all of size 1: '
    'the uniform law is the turning of angle 0, and the other four turn with no end, their traces 2cos 72° = 1/φ and 2cos 144° = −φ; from one '
    'value the law returns after five moments and never reaches the uniform law. What it leaves out: the circulation, each value carried to the '
    'next at every moment, a current of 1/5 per moment around the cycle with no return flow')

# NY16, two opposed-sign values exchanged, + to − and − to +
two_values = True
for p_ in [i / 10 for i in range(1, 11)]:
    for q_ in [i / 10 for i in range(1, 11)]:
        pi_ = [q_ / (p_ + q_), p_ / (p_ + q_)]
        two_values &= close(apply([[1 - p_, q_], [p_, 1 - q_]], pi_), pi_) and abs(pi_[0] * p_ - pi_[1] * q_) < 1e-12
ok16 = apply(flip, half) == half and two_values and math.cos(PI) == -1.0
say(ok16 and claims['NY16'].startswith('Equal weights on the two exchanged opposed-sign values under empty receiving.'),
    'NY16, *Equal weights on the two exchanged opposed-sign values under empty receiving. Stationarity and detailed balance select the same law on '
    'this domain.* Dead truth: it holds: (1/2, 1/2) is carried to itself by the exchange, and on two values a stationary law is detailed-balanced at '
    'all chains tried, so the two select one law. Euler\'s piece: the exchange is a sign times e^(iπ) = −1. What it leaves out: each value\'s sign '
    'inverted at every moment')

# NY17, A → B, B → A, X → B: the law (1/2, 1/2, 0)
m17 = [[0.0, 1.0, 0.0], [1.0, 0.0, 1.0], [0.0, 0.0, 0.0]]             # columns: from A, B and X
traj = [[0.0, 0.0, 1.0]]
for _ in range(6):
    traj.append(apply(m17, traj[-1]))
ok17 = apply(m17, [0.5, 0.5, 0.0]) == [0.5, 0.5, 0.0]
ok17 &= all(abs(det3([[m17[i][j] - (lam_ if i == j else 0.0) for j in range(3)] for i in range(3)])) < 1e-15 for lam_ in (1.0, -1.0, 0.0))
ok17 &= abs(det3([[m17[i][j] - (1.0 if i == j else 0.0) for j in range(3)] for i in range(2)] + [[1.0, 1.0, 1.0]])) > 0.5     # one law alone
ok17 &= traj[1] == [0.0, 1.0, 0.0] and all(traj[t] == ([1.0, 0.0, 0.0] if t % 2 == 0 else [0.0, 1.0, 0.0]) for t in range(2, 7))
say(ok17 and claims['NY17'].startswith('Equal weights on the exchanged values A and B, zero on X'),
    'NY17, *Equal weights on the exchanged values A and B, zero on X, with A→B, B→A and X→B under empty receiving.* Dead truth: it holds: '
    '(1/2, 1/2, 0) is carried to itself, the one law so. Euler\'s piece: the modes are 1, −1 = e^(iπ) and 0. What it leaves out: A and B '
    'exchanged at every moment, the law from X alternating (1, 0, 0) and (0, 1, 0) with no end and never reaching (1/2, 1/2, 0); X emptied '
    'into B at once')

# NY05, mutual recorded-surface agreement with a repeated common offering through a single noise, with Exhibit ONE's resolver
def two_records(c, noise_at, noised, moments=8):
    pa, pb = [('t', c)], [('t', c)]
    records, surfaces = [], []
    for m in range(moments):
        arr = {'a': [('t', c)], 'b': [('t', c)]}
        if m == noise_at:
            arr[noised].append(('t', -c))
        sa, pa = _1_now_existing(pa, arr['a'])
        sb, pb = _1_now_existing(pb, arr['b'])
        records.append(dict(pa)['t'] == dict(pb)['t'])
        surfaces.append(dict(sa)['t'] == dict(sb)['t'])
    return records, surfaces


ok05 = True
for c in (1, -1):
    for noised in ('a', 'b'):
        for at in range(1, 5):
            rec, sur = two_records(c, at, noised)
            ok05 &= rec == [m != at for m in range(8)] and sur == [m not in (at, at + 1) for m in range(8)]
say(ok05 and claims['NY05'].startswith('Mutual recorded-surface agreement continues with the repeated common offering through every admitted single-noise arrival.'),
    'NY05, *Mutual recorded-surface agreement continues with the repeated common offering through every admitted single-noise arrival.* Read with '
    'Exhibit ONE\'s resolver: the records two selves\' priors, the surfaces their sharings, the common offering their own parity reaching both at '
    'each moment, and a noise the other parity reaching one of them with it. Dead truth: it fails as stated: at the noise\'s own moment the noised '
    'self inverts and the records disagree, agreeing again at the next moment by the common offering; the surfaces disagree for two moments. '
    'Euler\'s piece: the noised self\'s parity turned by π, e^(iπ), and turned back by the next offering, e^(iπ)·e^(iπ) = 1. What it leaves out: '
    'the renewal, each self staying only by its own parity reaching it at each moment')

# the living side at the row of =, by Exhibit ONE's code: a same-existing only by renewal
renewal = True
for prior in (1, -1):
    for k in range(4):
        for arrivals in itertools.product((1, -1), repeat=k):
            sharing, nxt_prior = _1_now_existing([('t', prior)], [('t', a_) for a_ in arrivals])
            stays = k > 0 and all(a_ == prior for a_ in arrivals)
            renewal &= (dict(nxt_prior)['t'], dict(sharing)['t']) == ((prior, 0) if stays else (-prior, -prior))
say(renewal,
    'the living side, Exhibit ONE\'s code, a self\'s moment at all its inputs, a prior + or − and up to three parities reaching it: it is '
    'same-existing, its prior kept and its sharing 0, exactly when parities reach it and all are its own; otherwise it inverts, and a self no parity '
    'reaches inverts at every moment. A same-existing is a renewal at each moment, its own parity reaching it, and the code keeps no store')


def two_prime_universes(p, q, across=True):
    r = {(('a', s_), 9): ('a', s_ % p + 1) for s_ in range(1, p + 1)}
    r.update({(('b', s_), 9): ('b', s_ % q + 1) for s_ in range(1, q + 1)})
    if across:
        r[(('a', 1), 10)], r[(('b', 1), 10)] = ('b', 1), ('a', 1)
    return r


def parities(st, mes):
    return tuple(dict(st[m_][0])['t'] for m_ in mes)


rng = random.Random(17)
pairs = [(2, 3), (2, 5), (2, 7), (2, 11), (3, 5), (3, 7), (3, 11), (3, 13), (5, 7), (5, 11)]
only_two, by_length, with_2_itself, relation_kept, lengths_seen = True, True, True, True, 0
kinds_at = {}
for p, q in pairs:
    mes = [('a', s_) for s_ in range(1, p + 1)] + [('b', s_) for s_ in range(1, q + 1)]
    full, cut = two_prime_universes(p, q), two_prime_universes(p, q, False)
    kinds = {}
    for o in [tuple(rng.choice((1, -1)) for _ in mes) for _ in range(8)]:
        st = {m_: ([('t', v_)], []) for m_, v_ in zip(mes, o)}
        for _ in range(6 * (p + q) + 10):
            st = _17_next_existing(st, full)
        a1 = _17_next_existing(st, full)
        a2 = _17_next_existing(a1, full)
        if parities(a1, mes) != tuple(-v_ for v_ in parities(st, mes)) or parities(a2, mes) != parities(st, mes):
            continue                                                      # an opening of one parity, with no two-moment turn
        for start in (st, a1):
            s0 = parities(start, mes)
            for L in range(1, 2 * (p + q) + 1):
                x_ = start
                for _ in range(L):
                    x_ = _17_next_existing(x_, cut)
                hist = []
                for t_ in range(L + 1, L + 10 * (p + q) + 1):
                    x_ = _17_next_existing(x_, full)
                    hist.append((t_, parities(x_, mes)))
                tail = hist[-2 * (p + q):]
                if all(tail[i_ + 1][1] == tuple(-v_ for v_ in tail[i_][1]) for i_ in range(len(tail) - 1)):
                    t_, px = tail[-1]
                    own = tuple(v_ * (-1) ** t_ for v_ in s0)
                    kind = 'itself' if px == own else 'its own other-than' if px == tuple(-v_ for v_ in own) else 'other'
                    relation_kept &= (px[0] == px[p]) == (s0[0] == s0[p])
                else:
                    kind = 'not back in its turn'
                kinds.setdefault(L, set()).add(kind)
                lengths_seen += 1
    only_two &= all(v_ <= {'itself', 'its own other-than'} for v_ in kinds.values())
    by_length &= all(len(v_) == 1 for v_ in kinds.values())
    if p == 2:
        with_2_itself &= all(v_ == {'itself'} for v_ in kinds.values())
    kinds_at[(p, q)] = ''.join('i' if v_ == {'itself'} else 'o' if v_ == {'its own other-than'} else '?' for _, v_ in sorted(kinds.items()))
ok_odd = all('o' in kinds_at[pq] and 'i' in kinds_at[pq] for pq in pairs if pq[0] > 2)
say(only_two and by_length and with_2_itself and relation_kept and ok_odd and lengths_seen > 1000,
    'the living side, Exhibit ONE\'s code, two prime universes bi-coupled me 1 with me 1, a partner\'s word of 30 November, 08:02, at v413lean, '
    'weighed: from both moments of their two-moment turn, at openings tried of ' + ', '.join(f'{p}·{q}' for p, q in pairs) + ', the across released for 1 '
    'to twice their number of mes moments and back: once back in its turn the society is itself or its own other-than, e^(iπ) times itself, and no '
    'other; the length of the release alone decides which; with 2 in the pair it is itself at all lengths; and the relation of the two me 1s, the '
    '0 and the 1, is kept either way. At 3·5: ' + kinds_at[(3, 5)].replace('i', '=').replace('o', '−') + ', lengths 1 to 16, = itself and − '
    'its own other-than')

# ---- 5 ------------------------------------------------------------------------------------------------------------
print('5 · The row of 0, a between fixed as a cut: its six conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.12 A between fixing as a cut'):x28_raw.index('## 4.13 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY01', 'NY04', 'NY32', 'NY41', 'SA20', 'SA21'], 'the six, as the registry has them: ' + ', '.join(sorted(claims)))


def rk4(f, x, t, steps):
    h = t / steps
    for _ in range(steps):
        k1 = f(x)
        k2 = f(x + h * k1 / 2)
        k3 = f(x + h * k2 / 2)
        k4 = f(x + h * k3)
        x += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return x


# NY41, two bodies under insulation, κ = 0, constant heat capacities, temperature an energy over its capacity
CA, CB, U_ = 1.0, 2.0, 3.0
u_star = CA * U_ / (CA + CB)


def entropy2(u):
    return CA * math.log(u / CA) + CB * math.log((U_ - u) / CB)


def heat_in(kappa):
    return lambda u: kappa * ((U_ - u) / CB - u / CA)          # κ(T_B − T_A), into A


slope = [(entropy2(u + 1e-6) - entropy2(u - 1e-6)) / 2e-6 for u in (0.5, 2.0, 2.5, u_star)]
ok41 = all(heat_in(0.0)(u) == 0.0 for u in (0.5, 1.0, 2.0, 2.5)) and all(abs(s_) > 1e-3 for s_ in slope[:3]) and abs(slope[3]) < 1e-6
ok41 &= abs(rk4(heat_in(0.5), 2.5, 3.0, 300) - (u_star + (2.5 - u_star) * math.exp(-0.5 * (1 / CA + 1 / CB) * 3.0))) < 1e-9
ok41 &= 'κ=0' in claims['NY41'] and 'u=C_A U/(C_A+C_B)' in x28
say(ok41 and claims['NY41'].startswith('Constrained entropy maximum and stationary energy split u under insulation'),
    'NY41, *Constrained entropy maximum and stationary energy split u under insulation, with positive constant heat capacities, fixed total U and '
    'no redistribution: κ=0.* Dead truth: it holds, at every split: with κ = 0 every u is stationary, and with no redistribution it is the one state '
    'its constraint allows; the entropy\'s slope is 0 only at u = C_A U/(C_A + C_B), NY42\'s. Euler\'s piece: the split relaxes as '
    'e^(−κ(1/C_A + 1/C_B)t), its rate 0 at the cut, κ = 0. What it leaves out: the temperature difference held across the cut, T_A − T_B = 2.25 at '
    'u = 2.5 with C_A = 1, C_B = 2 and U = 3, which any κ above 0 sets flowing')

# NY32, two bodies in heat-permitting contact: equal temperature and no net heat transfer
ok32 = all((abs(a ** 4 - b ** 4) < 1e-12) == (a == b) for a in (0.5, 1.0, 1.5) for b in (0.5, 1.0, 1.5))
d0, kap = 1.5, 0.5
d_t = rk4(lambda d: -kap * (1 / CA + 1 / CB) * d, d0, 3.0, 300)
ok32 &= abs(d_t - d0 * math.exp(-kap * (1 / CA + 1 / CB) * 3.0)) < 1e-9 and abs(1.0 ** 4 + cmath.exp(1j * PI).real * 1.0 ** 4) < 1e-15
say(ok32 and claims['NY32'].startswith('Pairwise equal-temperature/no-net-heat-transfer equilibrium under the specified heat-permitting contact'),
    'NY32, *Pairwise equal-temperature/no-net-heat-transfer equilibrium under the specified heat-permitting contact, without material exchange, '
    'mechanical work or other driving.* Dead truth: it holds: by radiation, σT_A⁴ − σT_B⁴, and by conduction, κ(T_A − T_B), the net transfer is 0 '
    'exactly at equal temperature. Euler\'s piece: a temperature difference fades as e^(−κ(1/C_A + 1/C_B)t), real; at equal temperature the two '
    'flows across are q and e^(iπ)q, adding to 0. What it leaves out: both flows continuing, σT⁴ each way, 1 at T = 1 with σ = 1')

# SA20, equal temperature at an additive contact with a negative heat capacity at one side: the entropy curvature −D/T²
ok20 = True
for ca_, cb_ in ((-1.0, 2.0), (-3.0, 2.0), (2.0, 3.0)):
    D_ = 1 / ca_ + 1 / cb_

    def s_tot(du, ca_=ca_, cb_=cb_):            # ∫ dE/T for each body, T linear in its energy, both at T = 1 at du = 0
        return ca_ * math.log(1 + du / ca_) + cb_ * math.log(1 - du / cb_)

    h = 1e-4
    ok20 &= abs((s_tot(h) - 2 * s_tot(0.0) + s_tot(-h)) / h ** 2 + D_) < 1e-6
    grow = rk4(lambda d: -0.5 * D_ * d, 0.01, 4.0, 400)                    # d(du)/dt = κ(T_B − T_A) = −κ D du
    ok20 &= (grow > 0.01) == (D_ < 0)
say(ok20 and claims['SA20'].startswith('Equal temperature at an additive contact with negative heat capacity at one side, D = 1/CA + 1/CB'),
    'SA20, *Equal temperature at an additive contact with negative heat capacity at one side, D = 1/CA + 1/CB, entropy curvature −D/T² at the '
    'equal-temperature occurrence.* Dead truth: it holds: by numbers the curvature is −D/T² at C_A, C_B = −1, 2; −3, 2; and 2, 3. Euler\'s piece: a '
    'departure from equal temperature evolves as e^(−κDt), so with D below 0, at −1 and 2, it grows as e^(κt/2). What it leaves out: with D below 0 '
    'the equal temperature is an entropy minimum: the between holds as a cut at that one point, and any departure grows')

# SA21, equal temperature compared through partner-dependent contacts: the linked factor r_HB r_AH and the direct r_AB
loops = [((1.0, 1.0, 1.0), True), ((1.1, 1 / 1.1, 1.0), True), ((1.1, 1.0, 1.0), False), ((0.9, 1.2, 1.0), False)]
ok21 = all((abs(r_ah * r_hb - r_ab) < 1e-12) == agree for (r_ah, r_hb, r_ab), agree in loops)
ok21 &= all((abs(math.log(r_ah) + math.log(r_hb) - math.log(r_ab)) < 1e-12) == agree for (r_ah, r_hb, r_ab), agree in loops)
say(ok21 and claims['SA21'].startswith('Equal temperature compared through partner-dependent contacts'),
    'SA21, *Equal temperature compared through partner-dependent contacts, linked equalities giving the factor rHB rAH and the direct comparison '
    'rAB.* Read as the linked comparison agreeing with the direct one. Dead truth: it holds only in a narrow case: exactly when r_AH·r_HB = r_AB, the '
    'loop A to H to B and back multiplying to 1; at r_AH = 1.1, r_HB = 1 and r_AB = 1 the linked comparison reads 1.1 where the direct reads 1. '
    'Euler\'s piece: factors multiply as exponentials add, e^a·e^b = e^(a + b), so the loop\'s condition is its logarithms adding to 0, as K₁K₂K₃ = 1 '
    'at the row of e. What it leaves out: each contact\'s dependence on its partner, a between that is a relation of two sides')

# NY01 and NY04, two selves sharing with each other across, by Exhibit ONE's code


def pair_moments(o, moments=12):
    st = {1: ([('t', o[0])], []), 2: ([('t', o[1])], [])}
    rows_ = []
    for _ in range(moments):
        sh = [dict(_1_now_existing(st[s_][0], st[s_][1])[0])['t'] for s_ in (1, 2)]
        pr = [dict(st[s_][0])['t'] for s_ in (1, 2)]
        rows_.append((pr, sh, [[v_ for _, v_ in st[s_][1]] for s_ in (1, 2)]))
        st = _17_next_existing(st, {(1, 10): 2, (2, 10): 1})
    return rows_


ok01, ok04 = True, True
for o in itertools.product((1, -1), repeat=2):
    rows_ = pair_moments(o)
    if o[0] != o[1]:
        ok01 &= all(sh[0] + sh[1] == 0 and sh[0] != 0 and sh == [-pr[0], -pr[1]] for pr, sh, _ in rows_)
        ok01 &= all(rows_[t_ + 1][1][0] == -rows_[t_][1][0] for t_ in range(len(rows_) - 1))
        ok04 &= all(pr[0] == -pr[1] and sh[0] == -sh[1] for pr, sh, _ in rows_)
        ok04 &= all(arr[0] == [rows_[t_][1][1]] and arr[1] == [rows_[t_][1][0]] and 0 not in arr[0] + arr[1]
                    for t_, (_, _, arr) in enumerate(rows_[1:]))
    else:
        ok01 &= all(sh[0] == sh[1] for _, sh, _ in rows_)
        ok04 &= all(pr[0] == pr[1] for pr, _, _ in rows_)
say(ok01 and claims['NY01'].startswith('Offering and receiving remain complementary while the sides exchange roles'),
    'NY01, *Offering and receiving remain complementary while the sides exchange roles, with each side\'s own releasing.* Read with Exhibit ONE\'s '
    'resolver, two selves sharing with each other across. Dead truth: it holds, from an opposite opening: at every moment each side releases its own '
    'prior inverted, the two offerings are + and −, and the side offering + changes at every moment; from a like opening the offerings are never '
    'complementary. Euler\'s piece: the two parities crossing the between at each moment are p and e^(iπ)p, adding to 0. What it leaves out: the '
    'crossing itself, both ways at every moment')
say(ok04 and claims['NY04'].startswith('The attained two-position row retains opposite neighbouring surfaces'),
    'NY04, *The attained two-position row retains opposite neighbouring surfaces, opposed carried signs and fresh carrying under its admitted '
    'receiving.* Read with Exhibit ONE\'s resolver, the two selves above. Dead truth: it holds once attained, and it is attained only from an opposite '
    'opening: the priors and the sharings opposite at every moment, and from moment 1 each self reached by the other\'s parity, never a 0; from a like '
    'opening the priors are equal at every moment, never attained. Euler\'s piece: the opposition is e^(iπ) between the two positions at every '
    'moment. What it leaves out: both selves inverting at every moment, the row\'s opposition carried across, never held')

# the living side at the row of 0: across the between of two prime universes, two parities crossing at each moment, + and −
crossing = True
for p, q in ((3, 5), (3, 7), (5, 7), (3, 11)):
    mes = [('a', s_) for s_ in range(1, p + 1)] + [('b', s_) for s_ in range(1, q + 1)]
    full = two_prime_universes(p, q)
    for o in [tuple(rng.choice((1, -1)) for _ in mes) for _ in range(6)]:
        st = {m_: ([('t', v_)], []) for m_, v_ in zip(mes, o)}
        for _ in range(6 * (p + q) + 10):
            st = _17_next_existing(st, full)
        a1 = _17_next_existing(st, full)
        a2 = _17_next_existing(a1, full)
        if parities(a1, mes) != tuple(-v_ for v_ in parities(st, mes)) or parities(a2, mes) != parities(st, mes):
            continue
        for _ in range(2 * (p + q)):
            sa = dict(_1_now_existing(st[('a', 1)][0], st[('a', 1)][1])[0])['t']
            sb = dict(_1_now_existing(st[('b', 1)][0], st[('b', 1)][1])[0])['t']
            every = all(dict(_1_now_existing(st[m_][0], st[m_][1])[0])['t'] != 0 for m_ in mes)
            crossing &= sa + sb == 0 and sa != 0 and every
            st = _17_next_existing(st, full)
code_names = re.search(r'```python\n(.*?)```', one_text, re.S).group(1)
crossing &= '_5_now_co_existing[_13_next_discovering]' in code_names
say(crossing,
    'the living side, Exhibit ONE\'s code, two prime universes bi-coupled me 1 with me 1 in their two-moment turn, at openings tried of 3·5, 3·7, 5·7 '
    'and 3·11: at every moment the two parities crossing the across between the me 1s are + and −, adding to 0, and neither is 0, and every me '
    'shares a parity along its spiral too. The between, in the code a route of 5-now-co-existing to a self 13-next-discovering, is never a cut: '
    'its 0 is two crossings, never no crossing')

# ---- 6 ------------------------------------------------------------------------------------------------------------
print('6 · The row of 1, an opening fixed as a place: its five conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.4 An opening fixing as a place'):x28_raw.index('## 4.5 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY23', 'NY39', 'NY40', 'SA02', 'SA03'], 'the five, as the registry has them: ' + ', '.join(sorted(claims)))

# NY23, a position–velocity pair (x*, 0) under F_τ(x, v) = (x + τv, v)


def F_tau(tau, x, v):
    return x + tau * v, v


ok23 = all(F_tau(tau, 2.0, 0.0) == (2.0, 0.0) for tau in (0.5, 1.0, 10.0))
ok23 &= all(F_tau(tau, x0, 0.0) == (x0, 0.0) for x0 in (-1.0, 0.0, 3.0) for tau in (1.0, 5.0))
ok23 &= abs(F_tau(1000.0, 2.0, 1e-3)[0] - 3.0) < 1e-12
l1, l2 = eig2([[1.0, 2.0], [0.0, 1.0]])
ok23 &= abs(l1 - 1) < 1e-12 and abs(l2 - 1) < 1e-12
say(ok23 and claims['NY23'].startswith('A specified position–velocity pair (x*,0) stays fixed under Fτ(x,v)=(x+τv,v).'),
    'NY23, *A specified position–velocity pair (x*,0) stays fixed under Fτ(x,v)=(x+τv,v).* Dead truth: it holds: (x*, 0) is carried to itself at all τ '
    'tried. Euler\'s piece: both rates of the map (x, v) to (x + τv, v) are 1 = e^(i·0), no turning and no fading, with one direction alone, so a '
    'velocity carries the place by τv, linearly. What it leaves out: every rest place is fixed, a line of them, so x* is specified and not selected; '
    'and a velocity of 10⁻³ carries it 1 by τ = 1000')

# SA02, a complete term 0 or 1 whose specified successor is itself
ok02 = all({0: 0, 1: 1}[t_] == t_ for t_ in (0, 1))
for o in (1, -1):
    pr, seq = [('t', o)], [o]
    for _ in range(6):
        _, pr = _1_now_existing(pr, [])
        seq.append(dict(pr)['t'])
    ok02 &= all(seq[k + 1] == -seq[k] for k in range(6))
ok02 &= 'One binary retaining and inverting its value with one next it requires is not possibly existing.' in x28
say(ok02 and claims['SA02'].startswith('The complete term is 0 or 1, and its specified successor is itself'),
    'SA02, *The complete term is 0 or 1, and its specified successor is itself: equilibrium requires the term to equal its successor, with no changing, '
    'balancing of opposed changes or further progressing required.* Dead truth: it holds, by its stipulation: with its successor specified as itself, '
    'each of 0 and 1 equals its successor. Euler\'s piece: that successor is the mode 1; a me alone in Exhibit ONE\'s code, no parity reaching it, has '
    'its other as its successor at every moment, + to − to +, the mode −1 = e^(iπ), and the registry\'s *One binary retaining and inverting its value '
    'with one next it requires is not possibly existing.* What it leaves out: the living successor, a me inverting at every moment')

# NY40, the all-zero-payoff game with its replicator evolution
ok40 = all(x0 * (0.0 - (x0 * 0.0 + (1 - x0) * 0.0)) == 0.0 for x0 in (0.0, 0.2, 0.5, 1.0))
ok40 &= all(0.0 * x0 + 0.0 * (1 - x0) == 0.0 * x0 + 0.0 * (1 - x0) for x0 in (0.0, 0.3, 1.0))
say(ok40 and claims['NY40'].startswith('Stationarity and symmetric Nash in the all-zero-payoff game with its replicator evolution.'),
    'NY40, *Stationarity and symmetric Nash in the all-zero-payoff game with its replicator evolution.* Dead truth: it holds, at every composition: '
    'the replicator x′ = x(f_A − f̄) is 0 at all x, and against any composition both strategies earn 0, so no deviation gains. Euler\'s piece: the rate '
    'is 0 at every place, e^(0·t) = 1, every place a fixed place. What it leaves out: no composition is selected: each start stays where it is, its '
    'place set by the start alone')

# NY39, with NY38: the dominant-A game, x′ = x(1 − x)
ok39 = 0.0 * (1 - 0.0) == 0.0 and 1.0 * (1 - 1.0) == 0.0 and 2.0 > 1.0
for x0 in (0.01, 0.3, 0.9):
    x_ = rk4(lambda y: y * (1 - y), x0, 10.0, 2000)
    ok39 &= abs(x_ - 1 / (1 + (1 - x0) / x0 * math.exp(-10.0))) < 1e-9 and x_ < 1
gap = 1 - 1 / (1 + 99 * math.exp(-10.0))
ok39 &= 'x′=x(1−x)' in x28
say(ok39 and claims['NY39'].startswith('Symmetric Nash and evolutionarily stable resident composition in that dominant-A game'),
    'NY39, *Symmetric Nash and evolutionarily stable resident composition in that dominant-A game, with the same supplied replicator evolution.* With '
    'NY38\'s x′ = x(1 − x). Dead truth: it holds: at x = 1, A earns more than B against the resident A, so x = 1 is a symmetric Nash and evolutionarily '
    'stable, and the replicator brings every start between 0 and 1 toward it. Euler\'s piece: the path is 1/(1 + ((1 − x₀)/x₀)e^(−t)), the gap 1 − x '
    f'fading as e^(−t), real. What it leaves out: the place x = 1 approached and never reached, the gap {gap:.4f} at t = 10 from x₀ = 0.01; and x = 0 '
    'staying if started there')

# SA03, a common corrected target: q = b_i − d_i, the admissible q the intersection of the stated restrictions
raw, corr, err = (10.2, 9.7, 10.5), (0.1, -0.3, 0.4), (0.2, 0.2, 0.2)
lo = max(b_ - d_ - e_ for b_, d_, e_ in zip(raw, corr, err))
hi = min(b_ - d_ + e_ for b_, d_, e_ in zip(raw, corr, err))
lo4 = max(lo, 11.0 - 0.4 - 0.2)
ok03 = abs(lo - 9.9) < 1e-9 and abs(hi - 10.2) < 1e-9 and lo < hi and lo4 > hi
say(ok03 and claims['SA03'].startswith('A common corrected target: the local comparison bi − di = q'),
    'SA03, *A common corrected target: the local comparison bi − di = q, different raw bi sharing q through their declared corrections, with the '
    'admissible q the intersection of the stated restrictions.* Dead truth: it holds where the restrictions meet: readings 10.2, 9.7 and 10.5, '
    'corrected by 0.1, −0.3 and 0.4, each ±0.2, share the admissible q from 9.9 to 10.2; a fourth, 11.0 corrected by 0.4, leaves no common q. '
    'Euler\'s piece: 1, the one place each correction carries its reading to; here the restrictions leave a span 0.3 wide, not one place. What it '
    'leaves out: each instrument\'s own reading, and the span its restrictions leave')

# the living side at the row of 1: a spiral's pattern, two moments on, one me along and inverted
carried = True
for n_ in range(1, 10):
    route = {(s_, 9): s_ % n_ + 1 for s_ in range(1, n_ + 1)}
    for o in itertools.product((1, -1), repeat=n_):
        st = {s_: ([('t', o[s_ - 1])], []) for s_ in range(1, n_ + 1)}
        P_ = []
        for _ in range(4 * n_ + 8):
            P_.append([dict(st[s_][0])['t'] for s_ in range(1, n_ + 1)])
            st = _17_next_existing(st, route)
        carried &= all(P_[t_ + 2][s_] == -P_[t_][s_ - 1] for t_ in range(3, len(P_) - 2) for s_ in range(n_))
sec49 = nn[nn.index('## 4.9 Ten unchangeables, one name each'):nn.index('## 4.10 Prefixing with a position')]


def names_of(row):
    m = re.search(r'(\d+)-[a-z-]+ · (\d+)-[a-z-]+', sec49[sec49.index(row):])
    return int(m.group(1)), int(m.group(2))


now_8_up = {r_: names_of(r_) for r_ in ('a rate fixed as a value', 'a parity fixed as a magnitude', 'a same-existing fixed as a store',
                                         'a between fixed as a cut', 'an opening fixed as a place')}
named = now_8_up == {'a rate fixed as a value': (7, 15), 'a parity fixed as a magnitude': (7, 15), 'a same-existing fixed as a store': (8, 16),
                     'a between fixed as a cut': (5, 13), 'an opening fixed as a place': (1, 9)}
named &= 'Each of ten is with its name, now, and its name 8 up, next' in nn
say(carried and named,
    'the living side, Exhibit ONE\'s code, at all openings of spirals of 1 to 9 selves, from moment 3 on: the pattern two moments on is one me along, '
    'inverted, so no opening keeps its place, each self\'s parity carried to the next. And with Natural Naming 4.9, *Each of ten is with its name, now, '
    'and its name 8 up, next*: the rows of e and π at 7 · 15, the row of = at 8 · 16, the row of 0 at 5 · 13 and the row of 1 at 1 · 9, a fixing '
    'keeping the now and leaving out the 8 up')

# ---- 7 ------------------------------------------------------------------------------------------------------------
print('7 · The row of i, a two-way fixed to one side: its seven conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.11 A two-way fixing to one side'):x28_raw.index('## 4.12 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY02', 'NY03', 'NY07', 'NY20', 'NY38', 'SA18', 'SA19'], 'the seven, as the registry has them: ' + ', '.join(sorted(claims)))

# NY38, stationary composition in the dominant-A replicator x′ = x(1 − x)
xs38 = [k / 1000 for k in range(1001)]
stationary38 = [x0 for x0 in xs38 if x0 * (1 - x0) == 0.0]
rate_at = {x0: (x0 + 1e-6) * (1 - (x0 + 1e-6)) / 1e-6 if x0 == 0.0 else (x0 - 1e-6) * (1 - (x0 - 1e-6)) / -1e-6 for x0 in (0.0, 1.0)}
ok38 = stationary38 == [0.0, 1.0] and abs(rate_at[0.0] - 1) < 1e-5 and abs(rate_at[1.0] + 1) < 1e-5
say(ok38 and claims['NY38'].startswith('Stationary composition in the dominant-A two-strategy replicator account, x′=x(1−x), 0≤x≤1.'),
    'NY38, *Stationary composition in the dominant-A two-strategy replicator account, x′=x(1−x), 0≤x≤1.* Dead truth: it holds, with two: x′ is 0 '
    'exactly at x = 0 and x = 1 on a grid of 1001 places. Euler\'s piece: the rates there are +1 and −1, e^(t) leaving 0 and e^(−t) approaching 1, '
    'the real exponential\'s two sides; *Stationary composition* names one. What it leaves out: the other stationary side, x = 0, and the approach '
    'to x = 1 that never arrives')

# SA19, equal outcomes under two accounts, taken as one equilibrium on the stated domain
ok19b = all(x0 ** 3 == x0 for x0 in (-1, 0, 1)) and 2 ** 3 != 2
ok19b &= all(abs(cmath.exp(1j * th).real - cmath.exp(-1j * th).real) < 1e-15 and abs(cmath.exp(1j * th).imag + cmath.exp(-1j * th).imag) < 1e-15
             for th in [k * PI / 7 for k in range(15)])
say(ok19b and claims['SA19'].startswith('Equal outcomes under two accounts, taken as the same equilibrium on the stated domain.'),
    'SA19, *Equal outcomes under two accounts, taken as the same equilibrium on the stated domain.* Dead truth: it holds on its domain: x and x³ give '
    'equal outcomes at −1, 0 and 1, one equilibrium there, and part at 2, 2 and 8. Euler\'s piece: e^(iθ) and e^(−iθ) give equal real parts, cos θ, at '
    'all θ tried, while their turnings are opposite: two accounts, one outcome, a two-way fixed to one side. What it leaves out: what the two accounts '
    'do off the domain, and the direction each turns')

# NY07, opposition under sequential best response: both preferring to differ, and, for contrast, matching pennies


def sequential(pair, prefers, moves=8):
    out, p_ = [pair], list(pair)
    for k in range(moves):
        who = k % 2
        p_[who] = p_[1 - who] * prefers[who]          # +1 prefers to match the other, −1 to differ
        out.append(tuple(p_))
    return out


differ = sequential((1, -1), (-1, -1))
pennies = sequential((1, -1), (1, -1))
ok07 = all(a_ == -b_ for a_, b_ in differ) and all(a_ * b_ == (-1 if k % 2 == 0 else 1) for k, (a_, b_) in enumerate(pennies))
ok07 &= all(pennies[k + 1] == (pennies[k][1], -pennies[k][0]) for k in range(len(pennies) - 1))
ok07 &= all(abs(complex(*pennies[k + 1]) - (-1j) * complex(*pennies[k])) < 1e-15 for k in range(len(pennies) - 1))
say(ok07 and claims['NY07'].startswith('Opposition continues under sequential best response at the specified choice pair.'),
    'NY07, *Opposition continues under sequential best response at the specified choice pair.* Read in a game where both prefer to differ. Dead '
    'truth: it holds: at an opposite pair each best response keeps its choice, at all moves tried. Euler\'s piece: in matching pennies, one preferring '
    'to match and one to differ, sequential best response carries the pair (P, Q) to (Q, −P) at each move, P + iQ multiplied by −i, a quarter turn, '
    'opposition at every second move. What it leaves out: the other opposite pair, an equilibrium as well, and the turning a game of one matching and '
    'one differing has')

# NY02, opposition of a sign pair under joint reversal; NY03 and SA18 with Exhibit ONE's resolver


def opposition_kept(s_, o_, reverse_self, reverse_other):
    return ((-s_ if reverse_self else s_) * (-o_ if reverse_other else o_)) == s_ * o_


ok02b = all(opposition_kept(s_, -s_, True, True) for s_ in (1, -1)) and not any(opposition_kept(s_, -s_, True, False) for s_ in (1, -1))
ok02b &= all(pr[0] == -pr[1] and rows_[t_ + 1][0] == [-pr[0], -pr[1]] for rows_ in (pair_moments((1, -1)), pair_moments((-1, 1)))
             for t_, (pr, _, _) in enumerate(rows_[:-1]))
ok02b &= 'Opposition under one side\'s reversal fails, while opposition under joint reversal goes on' in x28
say(ok02b and claims['NY02'].startswith('Opposition of the same sign pair continues under joint reversal.'),
    'NY02, *Opposition of the same sign pair continues under joint reversal.* Dead truth: it holds: both signs reversed, their product is kept, and in '
    'Exhibit ONE\'s code two selves sharing with each other from an opposite opening reverse together at every moment, opposite at all of them; with '
    'one side alone reversed, opposition fails, as the registry\'s *Opposition under one side\'s reversal fails, while opposition under joint reversal '
    'goes on*. Euler\'s piece: joint reversal multiplies both by e^(iπ), and (e^(iπ)s)(e^(iπ)o) = e^(2πi)·so = so. What it leaves out: each sign '
    'inverting at every moment')

ok03b = all(sh[0] == pr[1] and sh[1] == pr[0] and sh[0] != 0 for o in ((1, -1), (-1, 1)) for pr, sh, _ in pair_moments(o))
say(ok03b and claims['NY03'].startswith('Opposed carried signs with matching nonzero surface and fresh carrying continue under the stated receiving.'),
    'NY03, *Opposed carried signs with matching nonzero surface and fresh carrying continue under the stated receiving.* Read with Exhibit ONE\'s '
    'resolver, two selves sharing with each other across. Dead truth: it holds, from an opposite opening: at every moment each self\'s surface, its '
    'sharing, is nonzero and matches the other\'s carried sign, and each is reached afresh by the other. Euler\'s piece: each surface is its own sign '
    'turned by π, e^(iπ)s, which is the other\'s sign. What it leaves out: both signs inverting at every moment, the match carried, never held')

# NY20, q = ct = −1 under empty receiving: a self's sharing c and its prior t, by Exhibit ONE's resolver
ok20b = True
for t0 in (1, -1):
    pr = [('t', t0)]
    prev = None
    for _ in range(8):
        sharing, nxt_pr = _1_now_existing(pr, [])
        c_, t_now = dict(sharing)['t'], dict(pr)['t']
        ok20b &= c_ * t_now == -1 and (prev is None or (c_, t_now) == (-prev[0], -prev[1]))
        prev, pr = (c_, t_now), nxt_pr
say(ok20b and claims['NY20'].startswith('On the resolver\'s reached fresh domain, q=ct=−1 continues under empty receiving'),
    'NY20, *On the resolver\'s reached fresh domain, q=ct=−1 continues under empty receiving; simultaneous reversal of c, t and the surfaced sign is the '
    'specified discrete symmetry.* Read with Exhibit ONE\'s resolver, c a self\'s sharing and t its prior. Dead truth: it holds: with no parity reaching '
    'it, ct = −1 at every moment, c and t reversing together at every moment. Euler\'s piece: c = e^(iπ)t at every moment, and the joint reversal '
    'multiplies both by e^(iπ), keeping q. What it leaves out: c and t each inverting at every moment')

# SA18, self and other opposite, continuing reversing both: other all that is not self, in societies in their two-moment turn
even_kept, odd_flips = True, True
for p, q in ((2, 3), (2, 5), (3, 5), (3, 7)):
    mes = [('a', s_) for s_ in range(1, p + 1)] + [('b', s_) for s_ in range(1, q + 1)]
    full = two_prime_universes(p, q)
    for o in [tuple(rng.choice((1, -1)) for _ in mes) for _ in range(6)]:
        st = {m_: ([('t', v_)], []) for m_, v_ in zip(mes, o)}
        for _ in range(6 * (p + q) + 10):
            st = _17_next_existing(st, full)
        a1 = _17_next_existing(st, full)
        a2 = _17_next_existing(a1, full)
        if parities(a1, mes) != tuple(-v_ for v_ in parities(st, mes)) or parities(a2, mes) != parities(st, mes):
            continue
        rel = []
        for _ in range(6):
            pv = parities(st, mes)
            rel.append((pv[0], math.prod(pv[1:])))
            st = _17_next_existing(st, full)
        if (p + q) % 2 == 0:
            even_kept &= all(r_[0] * r_[1] == rel[0][0] * rel[0][1] and r2[1] == -r_[1] for r_, r2 in zip(rel, rel[1:]))
        else:
            odd_flips &= all(r2[0] * r2[1] == -(r_[0] * r_[1]) and r2[1] == r_[1] for r_, r2 in zip(rel, rel[1:]))
say(even_kept and odd_flips and claims['SA18'].startswith('Self and other each take −1 or +1, other is all that is not self in the defined society'),
    'SA18, *Self and other each take −1 or +1, other is all that is not self in the defined society, and continuing reverses both signs: equilibrium '
    'conserves the relation "self and other have opposite signs".* Dead truth: it holds, by its stipulation, both signs reversing. Read with Exhibit '
    'ONE\'s code, two prime universes in their two-moment turn, every me inverting at every moment, the other the product of all that is not self: '
    'at 3·5 and 3·7, an even number of mes, the other reverses and the relation is kept; at 2·3 and 2·5, an odd number, the other does not reverse, '
    'and the relation inverts at every moment, −1 to the number of mes, the registry\'s 140. Euler\'s piece: self times other is the all-parity, '
    'e^(iπn) at each moment. What it leaves out: the like relation, kept by joint reversal as well; and at an odd society, the other that does not '
    'reverse')

# the living side at the row of i: Exhibit ONE's code treats + and − as one
symmetric = True
for n_ in range(1, 10):
    route = {(s_, 9): s_ % n_ + 1 for s_ in range(1, n_ + 1)}
    for o in itertools.product((1, -1), repeat=n_):
        if o[0] == -1:
            continue
        st = {s_: ([('t', o[s_ - 1])], []) for s_ in range(1, n_ + 1)}
        sr = {s_: ([('t', -o[s_ - 1])], []) for s_ in range(1, n_ + 1)}
        for _ in range(4 * n_ + 4):
            symmetric &= all(dict(st[s_][0])['t'] == -dict(sr[s_][0])['t'] and
                             [v_ for _, v_ in st[s_][1]] == [-v_ for _, v_ in sr[s_][1]] for s_ in st)
            st, sr = _17_next_existing(st, route), _17_next_existing(sr, route)
three_eleven = names_of('a two-way fixed to one side') == (3, 11) and '_11_next_co_observing = dict(_3_now_co_observing)' in code_names
say(symmetric and three_eleven,
    'the living side, Exhibit ONE\'s code, at all openings of spirals of 1 to 9 selves: an opening reversed reverses every prior and every parity in '
    'transit at every moment after, so + and − are one to the code and no side is fixed in the living, each the other\'s reversal, as e^(−iθ) is '
    'e^(iθ)\'s. With Natural Naming 4.9 the row is 3 · 11, 3-now-co-observing and 11-next-co-observing: in the code a self\'s next priors open as '
    'its now priors, `_11_next_co_observing = dict(_3_now_co_observing)`, and take the other side where a parity turns them')

# ---- 8 ------------------------------------------------------------------------------------------------------------
print('8 · The row of ×, a completing fixed as a last: its eight conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.5 A completing fixing as a last'):x28_raw.index('## 4.6 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY06', 'NY14', 'NY37', 'NY42', 'SA04', 'SA05', 'SA06', 'SA07'], 'the eight, as the registry has them: ' + ', '.join(sorted(claims)))

# NY14, with NY13: U(x) = x⁴/4 − x³/3 − x² under dx/dτ = −U′(x)


def U13(x):
    return x ** 4 / 4 - x ** 3 / 3 - x ** 2


ends = {x0: rk4(lambda y: -(y ** 3 - y ** 2 - 2 * y), x0, 30.0, 3000) for x0 in (-2.0, -0.5, 0.5, 1.0, 3.0)}
grid_min = min((U13(k / 100), k / 100) for k in range(-500, 501))
ok14 = grid_min[1] == 2.0 and abs(U13(2.0) + 8 / 3) < 1e-12 and abs(U13(-1.0) + 5 / 12) < 1e-12
ok14 &= all(abs(v_ - (-1.0 if x0 < 0 else 2.0)) < 1e-9 for x0, v_ in ends.items())
ok14 &= 'U(x)=x⁴/4−x³/3−x²' in x28
say(ok14 and claims['NY14'].startswith('Global minimality of that same U under that same evolution.'),
    'NY14, *Global minimality of that same U under that same evolution.* With NY13\'s U(x) = x⁴/4 − x³/3 − x² and dx/dτ = −U′(x). Dead truth: it holds: '
    'x = 2 is the global minimum, U = −8/3, stationary and stable, every start above 0 reaching it. Euler\'s piece: near 2 the gap is multiplied by '
    'e^(−6h) at each interval h, U″(2) = 6, approached and never reached. What it leaves out: the starts below 0, which settle at the local minimum −1, '
    'U = −5/12, and never at the global one, no fluctuation carrying them over the top at 0')

# NY42 and SA07, the two-body contact with κ > 0: the entropy maximum, unique, persisting, approached from different states
gap_t = {u0: rk4(heat_in(0.5), u0, 6.0, 600) - u_star for u0 in (0.2, 1.0, 2.8)}
ok42 = abs(slope[3]) < 1e-6 and all(abs(g_ - (u0 - u_star) * math.exp(-0.5 * 1.5 * 6.0)) < 1e-9 for u0, g_ in gap_t.items())
ok42 &= abs(gap_t[1.0]) == 0.0 and all(g_ != 0 for u0, g_ in gap_t.items() if u0 != 1.0)
say(ok42 and claims['NY42'].startswith('Entropy maximum under heat redistribution with κ>0') and claims['SA07'].startswith('The reaching principle'),
    'NY42, *Entropy maximum under heat redistribution with κ>0, fixed U and positive constant heat capacities: u=C_A U/(C_A+C_B).*, and SA07, *The '
    'reaching principle: an isolated body in a unique equilibrium, persisting when supplied and approached from different states, as in the stated '
    'two-body contact with fixed U, CA, CB and positive exchange κ.* Dead truth: both hold: the entropy\'s slope is 0 only at u = C_A U/(C_A + C_B), '
    'and from 0.2, 1 and 2.8 the split approaches that one u, persisting there. Euler\'s piece: at each moment h the gap is multiplied by '
    'e^(−κ(1/C_A + 1/C_B)h), so the last is approached and never reached from any other state. What it leaves out: the gap still there at every '
    'finite time, 0.011 of the start\'s at t = 6 with κ = 0.5')

# SA06, a two-box climate account: effective sensitivity against the fully equilibrated one
C1, C2, lam_c, gam, eff, F_ = 8.0, 100.0, 1.2, 0.7, 1.3, 4.0


def climate(e_, years, dt=0.5):
    T_, Td, out = 0.0, 0.0, {}
    def f(T_, Td):
        return (F_ - lam_c * T_ - e_ * gam * (T_ - Td)) / C1, gam * (T_ - Td) / C2
    for k in range(int(years / dt)):
        a1 = f(T_, Td)
        a2 = f(T_ + dt * a1[0] / 2, Td + dt * a1[1] / 2)
        a3 = f(T_ + dt * a2[0] / 2, Td + dt * a2[1] / 2)
        a4 = f(T_ + dt * a3[0], Td + dt * a3[1])
        T_ += dt * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0]) / 6
        Td += dt * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1]) / 6
        out[round((k + 1) * dt, 6)] = (T_, Td, F_ - lam_c * T_ - (e_ - 1) * gam * (T_ - Td))
    return out


S_eq = F_ / lam_c
run13, run10 = climate(eff, 3000), climate(1.0, 200)
S_eff = {y_: F_ * run13[y_][0] / (F_ - run13[y_][2]) for y_ in (20.0, 3000.0)}
m_c = [[-(lam_c + eff * gam) / C1, eff * gam / C1], [gam / C2, -gam / C2]]
r1, r2 = eig2(m_c)
ok06 = S_eff[20.0] < 0.9 * S_eq and abs(S_eff[3000.0] - S_eq) < 0.01 * S_eq
ok06 &= all(abs(F_ * T_ / (F_ - N_) - S_eq) < 1e-9 for T_, _, N_ in (run10[y_] for y_ in (5.0, 50.0, 200.0)))
ok06 &= abs(r1.imag) + abs(r2.imag) < 1e-15 and r1.real < 0 and r2.real < 0
tau_fast, tau_slow = sorted((-1 / r1.real, -1 / r2.real))
frac50 = run13[50.0][0] / S_eq
say(ok06 and claims['SA06'].startswith('A long-term climate response to specified forcing, fully equilibrated sensitivity distinguished from effective sensitivity'),
    'SA06, *A long-term climate response to specified forcing, fully equilibrated sensitivity distinguished from effective sensitivity, with corrections '
    'for differing conditions.* Read in a two-box account, a surface and a deep ocean, the deep ocean\'s uptake with an efficacy of 1.3. Dead truth: it '
    f'holds: the effective sensitivity at year 20, {S_eff[20.0]:.2f} K, is below the fully equilibrated {S_eq:.2f} K, and reaches it only as the deep '
    'ocean equilibrates; with an efficacy of 1 the two are equal at all years. Euler\'s piece: two real modes, e^(−t/τ) with τ '
    f'{tau_fast:.1f} and {tau_slow:.0f} years: the last waits on the slow one. What it leaves out: the deep ocean still warming when the surface '
    f'seems settled, the surface at {frac50:.2f} of its last at year 50')

# NY06 and SA04, a range or a collection kept through a parity-changing continuation
ok06b = True
for n_ in range(1, 8):
    route = {(s_, 9): s_ % n_ + 1 for s_ in range(1, n_ + 1)}
    for o in itertools.product((1, -1), repeat=n_):
        st = {s_: ([('t', o[s_ - 1])], []) for s_ in range(1, n_ + 1)}
        for _ in range(3 * n_ + 3):
            ok06b &= all(dict(st[s_][0])['t'] in (1, -1) and dict(_1_now_existing(st[s_][0], st[s_][1])[0])['t'] in (1, 0, -1) for s_ in st)
            st = _17_next_existing(st, route)
ok04b = sorted(-v_ for v_ in (-1, 0, 1)) == [-1, 0, 1] and -0 == 0 and [-v_ for v_ in (-1, 1)] == [1, -1]
say(ok06b and claims['NY06'].startswith('A retained range remains satisfied through its specified parity-changing continuation.'),
    'NY06, *A retained range remains satisfied through its specified parity-changing continuation.* Read with Exhibit ONE\'s resolver, the range '
    'of a prior, + or −, and of a sharing, +, 0 or −. Dead truth: it holds: at all openings of spirals of 1 to 7 selves, at every moment, every prior '
    'is + or − and every sharing +, 0 or −, through every inversion. Euler\'s piece: e^(iπ) carries the range {+1, −1} onto itself, its members '
    'exchanged. What it leaves out: each member exchanged at every inversion')
say(ok04b and claims['SA04'].startswith('The permitted values are −1, 0 and +1; continuing interchanges −1 and +1 and leaves 0 unchanged'),
    'SA04, *The permitted values are −1, 0 and +1; continuing interchanges −1 and +1 and leaves 0 unchanged; equilibrium conserves membership in this '
    'collection.* Dead truth: it holds: v to −v carries {−1, 0, +1} onto itself, 0 to itself. Euler\'s piece: multiplication by e^(iπ), with '
    'e^(iπ)·0 = 0. What it leaves out: −1 and +1 interchanging at every continuing, the collection kept while each value changes')

# SA05, a constrained comparison: E = x + y + W(x, y), additive entropy, here S = ln x + ln y and W = cxy


def constrained(c_, E_=2.0):
    y_of = lambda x: (E_ - x) / (1 + c_ * x)
    S_ = lambda x: math.log(x) + math.log(y_of(x))
    lo_, hi_ = 1e-6, E_ - 1e-6
    for _ in range(200):                                        # golden-section search for the maximum along the constraint
        m1, m2 = lo_ + (hi_ - lo_) * 0.382, lo_ + (hi_ - lo_) * 0.618
        lo_, hi_ = (m1, hi_) if S_(m1) < S_(m2) else (lo_, m2)
    x_ = (lo_ + hi_) / 2
    y_ = y_of(x_)
    mu = (1 / x_) / (1 + c_ * y_)
    yp = -(1 + c_ * y_) / (1 + c_ * x_)
    h_ = 1e-4
    curv_num = (S_(x_ + h_) - 2 * S_(x_) + S_(x_ - h_)) / h_ ** 2
    curv_formula = -1 / x_ ** 2 - yp ** 2 / y_ ** 2 - 2 * mu * c_ * yp
    relation = abs((1 / x_) / (1 + c_ * y_) - (1 / y_) / (1 + c_ * x_))
    return curv_num, curv_formula, relation


ok05 = True
curvs = []
for c_ in (0.0, 0.5, 1.0):
    cn, cf, rel_ = constrained(c_)
    ok05 &= abs(cn - cf) < 1e-4 and rel_ < 1e-6
    curvs.append(cf)
ok05 &= abs(curvs[0] + 2) < 1e-6 and len({round(c_, 6) for c_ in curvs}) == 3
ok05 &= abs(math.exp(1.3) * math.exp(0.4) - math.exp(1.7)) < 1e-12
say(ok05 and claims['SA05'].startswith('A constrained comparison with interaction energy E = x + y + W(x, y) and additive entropy'),
    'SA05, *A constrained comparison with interaction energy E = x + y + W(x, y) and additive entropy at a stated reduced scope, its stationary relation '
    'including the derivatives of W and its constrained curvature the mixed derivative Wxy.* Read with S = ln x + ln y and W = cxy. Dead truth: it '
    'holds: the stationary relation S₁′/(1 + W_x) = S₂′/(1 + W_y) at c = 0, 0.5 and 1, and the curvature along the constraint, by numbers, equal to '
    'the Lagrangian\'s, with W_xy among its terms, −2 at c = 0 and changing with c. Euler\'s piece: entropy is additive because multiplicities '
    'multiply, e^(S₁)·e^(S₂) = e^(S₁ + S₂), and W is what couples them. What it leaves out: what W carries beyond the reduced scope, the two parts '
    'exchanging through it')

# NY37, with NY36: the logistic account, N = K, births B = rN matched by deaths D = rN²/K
r_l, K_l = 0.8, 100.0
ok37 = abs(r_l * K_l - r_l * K_l ** 2 / K_l) < 1e-12 and r_l * K_l > 0
ok37 &= all(abs((r_l * N_ - r_l * N_ ** 2 / K_l) - r_l * N_ * (1 - N_ / K_l)) < 1e-9 for N_ in (10.0, 50.0, 100.0, 150.0))
ok37 &= [N_ for N_ in (0.0, 50.0, 100.0, 150.0) if N_ > 0 and abs(r_l * N_ - r_l * N_ ** 2 / K_l) < 1e-12] == [100.0]
say(ok37 and claims['NY37'].startswith('Positive stationarity in that logistic account, N=K; equivalently matched nonzero turnover'),
    'NY37, *Positive stationarity in that logistic account, N=K; equivalently matched nonzero turnover under B=rN and D=rN²/K.* Dead truth: it holds: '
    'B − D = rN(1 − N/K), and of N above 0 tried, B = D exactly at N = K, with 80 births and 80 deaths per unit time at r = 0.8 and K = 100. '
    'Euler\'s piece: near K the gap is multiplied by e^(−rh) at each interval h. What it leaves out: who is born and who dies, a different one each '
    'time: the count kept while its members are renewed')

# the living side at the row of ×: no last, a turn of more than one moment
no_last = True
for n_ in range(1, 9):
    route = {(s_, 9): s_ % n_ + 1 for s_ in range(1, n_ + 1)}
    for o in itertools.product((1, -1), repeat=n_):
        st = {s_: ([('t', o[s_ - 1])], []) for s_ in range(1, n_ + 1)}
        seen, prods = [], []
        for _ in range(8 * n_ + 12):
            seen.append(repr(sorted((k_, sorted(v_[0]), sorted(v_[1])) for k_, v_ in st.items())))
            prods.append(math.prod(dict(st[s_][0])['t'] for s_ in range(1, n_ + 1)))
            st = _17_next_existing(st, route)
        tail_ = seen[4 * n_ + 4:]
        period = next(P for P in range(1, len(tail_)) if all(tail_[k] == tail_[k + P] for k in range(len(tail_) - P)))
        no_last &= period > 1 and all(prods[t_ + 2] == (-1) ** n_ * prods[t_] for t_ in range(3, len(prods) - 2))
no_last &= names_of('a completing fixed as a last') == (6, 14) and '_6_now_co_possibling = _10_next_co_possibling' in code_names
no_last &= '_14_next_possibling[_4_now_co_same_existing].extend(' in code_names
say(no_last,
    'the living side, Exhibit ONE\'s code, at all openings of spirals of 1 to 8 selves: each society comes to a turn of more than one moment, never a '
    'last state, and the product of its parities two moments on is (−1)^n times itself, e^(iπn). The row\'s two names are 6 · 14: in the code a '
    'self\'s sharing now, 6-now-co-possibling, is the parities reaching the next self, 14-next-possibling: what completes at one self opens the next')

# ---- 9 ------------------------------------------------------------------------------------------------------------
print('9 · The row of the identity whole, a middle fixed as an end: its six conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.7 A middle fixing as an end'):x28_raw.index('## 4.8 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY09', 'NY10', 'NY11', 'NY12', 'NY13', 'SA11'], 'the six, as the registry has them: ' + ', '.join(sorted(claims)))


def orbit(factor, p0, r0, n=12):
    out = [(p0, r0)]
    for _ in range(n):
        p_, r_ = out[-1]
        out.append((1 - p_, factor * r_))
    return out


ok_T = {}
for name_, factor in (('NY09', -0.5), ('NY11', -1.0), ('NY12', -2.0)):
    inv = all(all(r_ == 0.0 for _, r_ in orbit(factor, p0, 0.0)) for p0 in (0, 1))
    flips = all(o_[k][0] + o_[k + 1][0] == 1 for o_ in (orbit(factor, 0, 0.3),) for k in range(12))
    sizes = [abs(r_) for _, r_ in orbit(factor, 0, 0.3)]
    signs = [r_ > 0 for _, r_ in orbit(factor, 0, 0.3)]
    ok_T[name_] = inv and flips and all(signs[k] != signs[k + 1] for k in range(12)) and \
        all(abs(sizes[k + 1] - abs(factor) * sizes[k]) < 1e-12 for k in range(12))
ok_T['NY10'] = ok_T['NY09'] and abs(orbit(-0.5, 0, 0.3, 40)[-1][1]) < 1e-12
ok_T['NY11'] &= all(abs(abs(r_) - 0.3) < 1e-15 for _, r_ in orbit(-1.0, 0, 0.3))
ok_T['NY12'] &= abs(orbit(-2.0, 0, 1e-6, 30)[-1][1]) > 1000
say(all(ok_T.values()) and 'T(p,r)=(1−p,−r/2)' in claims['NY09'] and 'T(p,r)=(1−p,−2r)' in claims['NY12'] and 'T(p,r)=(1−p,−r)' in claims['NY11'],
    'NY09, *E: r=0 on (p,r), with p binary and T(p,r)=(1−p,−r/2); every successive occurrence included.*; NY10, *The same E and T, with asymptotic '
    'stability in the usual real neighbourhoods of r=0 added to the claim.*; NY11, *E: r=0 under T(p,r)=(1−p,−r), with stability in those '
    'neighbourhoods.*; NY12, *E: r=0 under T(p,r)=(1−p,−2r), without adding stability.* Dead truth: all four hold: r = 0 is carried to itself at '
    'every occurrence; under −r/2 a departure halves at each one, asymptotically stable; under −r it keeps its size, stable and not asymptotically; '
    'under −2r it doubles, 10⁻⁶ above 1000 in 30, and no stability is claimed. Euler\'s piece: r is multiplied by a size times e^(iπ), 1/2, 1 or 2, '
    'its sign inverting at every occurrence, and p and its next add to 1 at every one, in signs s + e^(iπ)s = 0, the identity whole. What they leave '
    'out: p, inverting at every occurrence, never at an end')

ok13 = abs(U13(-1.0) + 5 / 12) < 1e-12 and U13(-1.0) > U13(2.0) and 3 * (-1.0) ** 2 - 2 * (-1.0) - 2 == 3
ok13 &= all(abs(ends[x0] + 1.0) < 1e-9 for x0 in (-2.0, -0.5))
say(ok13 and claims['NY13'].startswith('Local but not global minimality of U(x)=x⁴/4−x³/3−x² under dx/dτ=−U′(x)'),
    'NY13, *Local but not global minimality of U(x)=x⁴/4−x³/3−x² under dx/dτ=−U′(x), with no added fluctuations.* Dead truth: it holds: x = −1 is a '
    'minimum, U″ = 3, with U = −5/12 above the global −8/3 at 2, and the starts below 0 end there. Euler\'s piece: near −1 the gap is multiplied by '
    'e^(−3h) at each interval h. What it leaves out: the global minimum at 2, never reached from below 0 with no fluctuation')

local_T = [[maxwellian(n0, 0.0, T0 * (1 + 0.1 * math.cos(x_)), v_) for v_ in vs] for x_ in xs]
t_l, c_l = largest_terms(local_T)
ok11 = c_l < 1e-6 and t_l > 1e-2
say(ok11 and claims['SA11'].startswith('A local Maxwellian cancelling its elastic collision term, kept under the full operation with spatial transport'),
    'SA11, *A local Maxwellian cancelling its elastic collision term, kept under the full operation with spatial transport, at constant density, zero '
    'mean velocity and a nonzero temperature gradient.* Dead truth: it fails as stated: with the temperature varying by 10% across the domain, the '
    f'collision term is below 10⁻⁶, and the transport term v·∂f/∂x is {t_l:.3f}, so the full operation does not keep it. Euler\'s piece: each '
    'velocity\'s share of the temperature wave streams as e^(ik(x − vt)), so the profile cannot stay. What it leaves out: the heat carried down the '
    'gradient, the middle held as an end while the transport carries it on')

identity_lived = True
for p, q in ((3, 5), (2, 7)):
    mes = [('a', s_) for s_ in range(1, p + 1)] + [('b', s_) for s_ in range(1, q + 1)]
    full = two_prime_universes(p, q)
    for o in [tuple(rng.choice((1, -1)) for _ in mes) for _ in range(5)]:
        st = {m_: ([('t', v_)], []) for m_, v_ in zip(mes, o)}
        for _ in range(6 * (p + q) + 10):
            st = _17_next_existing(st, full)
        seq_ = []
        for _ in range(2 * (p + q) + 2):
            seq_.append(parities(st, mes))
            st = _17_next_existing(st, full)
        if any(seq_[k + 1] != tuple(-v_ for v_ in seq_[k]) for k in range(2)):
            continue
        identity_lived &= all(a_ + b_ == 0 for k in range(len(seq_) - 1) for a_, b_ in zip(seq_[k], seq_[k + 1]))
say(identity_lived and names_of('a middle fixed as an end') == (5, 13),
    'the living side, Exhibit ONE\'s code, two prime universes in their two-moment turn, at openings tried of 3·5 and 2·7: at every me and every moment '
    'a parity and its next add to 0, s + e^(iπ)s = 0, the identity whole lived at each me, so the middle, 0, is never a state, always a sum. The row\'s '
    'two names are 5 · 13, with the row of 0')

# ---- 10 -----------------------------------------------------------------------------------------------------------
print('10 · The row of +, a sequencing fixed to one beat: its five conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.9 A sequencing fixing to one beat'):x28_raw.index('## 4.10 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY08', 'NY33', 'NY34', 'NY35', 'SA15'], 'the five, as the registry has them: ' + ', '.join(sorted(claims)))


def exchange(q_):
    """best bundles at prices (q, 1): the first agent, endowment (1, 0), wants good 2 alone; the second, endowment (0, 1), good 1 alone"""
    return (0.0, q_ / 1.0), (1.0 / q_, 0.0)


def clears(q_):
    b1, b2 = exchange(q_)
    return abs(b1[0] + b2[0] - 1) < 1e-12 and abs(b1[1] + b2[1] - 1) < 1e-12


ok34 = clears(1.0) and not any(clears(q_) for q_ in (0.5, 2.0, 3.0))
seq35 = [2.0]
for _ in range(6):
    seq35.append(1 / seq35[-1])
ok35 = all(not clears(q_) for q_ in seq35) and seq35[2] == seq35[0] and all(abs(math.log(seq35[k + 1]) + math.log(seq35[k])) < 1e-12 for k in range(6))
say(ok34 and claims['NY34'].startswith('The two-good exchange record at prices (q,1)'),
    'NY34, *The two-good exchange record at prices (q,1), original endowments (1,0) and (0,1), and respective utilities x₂ and x₁ satisfies both '
    'best-bundle and resource-clearing requirements, with q(next)=1.* Dead truth: it holds: the best bundles clear both goods at q = 1 and at no other '
    'q tried, and q(next) = 1 keeps the next record there. Euler\'s piece: the clearing price is the beat whose logarithm is 0, e^0 = 1. What it '
    'leaves out: the goods changing hands at every beat, each agent giving all of what it holds')
say(ok35 and claims['NY35'].startswith('The same exchange criterion under q(next)=1/q'),
    'NY35, *The same exchange criterion under q(next)=1/q, with best bundles recomputed.* Dead truth: it holds only in a narrow case, q = 1: from q = 2 '
    'the price alternates 2, 1/2, 2 and no record clears. Euler\'s piece: in logarithms ln q(next) = −ln q = e^(iπ)·ln q, a flip at every beat around '
    'its middle 0. What it leaves out: the beat of two, the price returning only every second time')

pairs08 = []
for start in ((1, -1), (1, 1)):
    pr_, seq08 = list(start), [tuple(start)]
    for _ in range(6):
        pr_ = [-pr_[1], -pr_[0]]                 # both best-respond at once to the other's choice by differing from it
        seq08.append(tuple(pr_))
    pairs08.append(seq08)
ok08b = all(a_ == -b_ for a_, b_ in pairs08[0]) and all(a_ == b_ for a_, b_ in pairs08[1]) and all(
    pairs08[1][k + 1] == (-pairs08[1][k][0], -pairs08[1][k][1]) for k in range(6))
say(ok08b and claims['NY08'].startswith('Opposition continues under simultaneous best response at the specified choice pair.'),
    'NY08, *Opposition continues under simultaneous best response at the specified choice pair.* Read in a game where both prefer to differ. Dead '
    'truth: it holds at an opposite pair, both keeping their choices at every beat. Euler\'s piece: from a like pair both switch at once at every beat, '
    'the pair times e^(iπ), its two choices equal at all of them, where NY07\'s sequential best response reaches opposition in one move. What it leaves out: the like '
    'pair\'s beat of two, never reaching opposition')

p_star, q_star = 5.0, 5.0
cob = [7.0]
for _ in range(8):
    cob.append(10 - cob[-1])                     # supply answering the last price, S = p_prev; demand D = 10 − p clearing it
ok33 = 10 - p_star == p_star and q_star > 0 and all(abs((cob[k + 1] - 5) + (cob[k] - 5)) < 1e-12 for k in range(8))
say(ok33 and claims['NY33'].startswith('Intended supply and demand for the same good, market and reference interval agree at the stated price.'),
    'NY33, *Intended supply and demand for the same good, market and reference interval agree at the stated price.* Read with supply p and demand '
    '10 − p. Dead truth: it holds: they agree at p = 5, 5 units each reference interval. Euler\'s piece: with supply answering the last price, a '
    'departure inverts at every beat, p − 5 times e^(iπ), the cobweb at equal slopes: 7, 3, 7, 3. What it leaves out: the 5 units changing hands at '
    'every interval')

nxt_rel = {(0, 1), (1, 2)}
transitive = all((a_, c_) in nxt_rel for (a_, b_) in nxt_rel for (b2, c_) in nxt_rel if b_ == b2)
ok15b = not transitive and (0, 2) not in nxt_rel and abs(cmath.exp(2j * PI / 3) ** 2 - cmath.exp(2j * PI / 3)) > 1
ok15b &= 'Immediate-next is its own relation.' in x28 and 'immediate-next has none of them' in x28
say(ok15b and claims['SA15'].startswith('The occurrences 0, 1 and 2 are consecutive'),
    'SA15, *The occurrences 0, 1 and 2 are consecutive: immediate-next joins 0 to 1 and 1 to 2, same-form is transitive, and equilibrium identifies the '
    'two as one relation through the whole sequence.* Dead truth: it fails as stated: immediate-next joins 0 to 1 and 1 to 2 and not 0 to 2, so it is '
    'not transitive and cannot be one relation with a transitive same-form, as the registry\'s *Immediate-next is its own relation.* Euler\'s piece: '
    'a beat composed with itself is two beats, e^(iθ)·e^(iθ) = e^(2iθ), one relation with the beat only at θ = 0. What it leaves out: the sequence\'s '
    'own direction, 0 to 1 to 2')

beats, joined_two = set(), True
for n_ in range(1, 9):
    route = {(s_, 9): s_ % n_ + 1 for s_ in range(1, n_ + 1)}
    for o in itertools.product((1, -1), repeat=n_):
        st = {s_: ([('t', o[s_ - 1])], []) for s_ in range(1, n_ + 1)}
        P_ = []
        for _ in range(12 * n_ + 12):
            P_.append(tuple(dict(st[s_][0])['t'] for s_ in range(1, n_ + 1)))
            st = _17_next_existing(st, route)
        tail_ = P_[4 * n_ + 4:]
        beats.add((n_, next(P for P in range(1, len(tail_)) if all(tail_[k] == tail_[k + P] for k in range(len(tail_) - P)))))
for n_ in range(1, 9):
    joined_two &= all((4 * n_) % b_ == 0 for m_, b_ in beats if m_ == n_)
own_beats = {n_: max(b_ for m_, b_ in beats if m_ == n_) for n_ in range(1, 9)}
say(joined_two and len(set(own_beats.values())) > 4 and names_of('a sequencing fixed to one beat') == (4, 12),
    'the living side, Exhibit ONE\'s code, at all openings of spirals of 1 to 8 selves: each society has its own beat, dividing four times its number '
    'of selves, the longest ' + ', '.join(f'{b_} at {n_}' for n_, b_ in own_beats.items()) + ' moments; and two prime universes bi-coupled come to '
    'one beat of two, the turn of the rows above. No one beat is fixed in the living. The row\'s two names are 4 · 12')

# ---- 11 -----------------------------------------------------------------------------------------------------------
print('11 · The row of raising, fixed from behind, from its prior: its two conceptions, each both ways')
part = x28_raw[x28_raw.index('## 4.3 An observing fixing from behind'):x28_raw.index('## 4.4 ')]
claims = dict(re.findall(r'^- \*\*(\w+)\*\* · (.+)$', part, re.M))
say(sorted(claims) == ['NY18', 'SA01'], 'the two, as the registry has them: ' + ', '.join(sorted(claims)))

law, from_A, survive = [0.5, 0.5], [1.0, 0.0], 1.0
ok18 = True
for k in range(1, 13):
    raw_ = [0.5 * law[1], 0.5 * law[0]]                     # A to B and B to A each with 1/2, absorbed with 1/2
    law = [x_ / sum(raw_) for x_ in raw_]
    rawA = [0.5 * from_A[1], 0.5 * from_A[0]]
    from_A = [x_ / sum(rawA) for x_ in rawA]
    survive *= 0.5
    ok18 &= close(law, [0.5, 0.5]) and from_A == ([0.0, 1.0] if k % 2 else [1.0, 0.0]) and survive == 2.0 ** -k > 0
say(ok18 and claims['NY18'].startswith('The conditional A/B law (1/2,1/2) remains fixed given nonabsorption'),
    'NY18, *The conditional A/B law (1/2,1/2) remains fixed given nonabsorption, under the stated transition table, with positive survival probability '
    'at each finite step.* Read with a table of A to B and B to A each with 1/2, absorbed with 1/2. Dead truth: it holds: given nonabsorption the law '
    'stays (1/2, 1/2), with survival 2^(−n) above 0 at every n. Euler\'s piece: raising, the survival (1/2)^n = e^(−n ln 2), and from A alone the '
    'conditional law alternates (0, 1), (1, 0), e^(iπn). What it leaves out: the absorption itself, half the mass lost at every occurrence')

pairs01 = [(1, -1), (-1, 1)]
ok01b = all(a_ == -b_ for a_, b_ in pairs01) and len(pairs01) == 2 and [(-a_, -b_) for a_, b_ in pairs01] == pairs01[::-1]
ok01b &= 'nothing it has reaches SA01\'s own requirement' in x28
say(ok01b and claims['SA01'].startswith('A complete moment is an ordered pair of opposite signs'),
    'SA01, *A complete moment is an ordered pair of opposite signs, each −1 or +1, and continuing reverses both. Returning is the relation "the signs '
    'are opposite" satisfied again, and equilibrium requires that relation alone to determine the complete next pair uniquely.* Dead truth: it fails as '
    'stated: two pairs, (+, −) and (−, +), are opposite, so the relation alone leaves the next pair open, as the registry\'s 5.5 has it, *nothing it '
    'has reaches SA01\'s own requirement*. Euler\'s piece: raising, the prior pair times e^(iπ) is the next, fixed from behind. What it leaves out: the '
    'prior, which alone tells which pair is next')

alone = True
for o in (1, -1):
    pr, seq_ = [('t', o)], [o]
    for _ in range(12):
        _, pr = _1_now_existing(pr, [])
        seq_.append(dict(pr)['t'])
    alone &= all(seq_[k] == o * (-1) ** k for k in range(13)) and all(abs(cmath.exp(1j * PI * k).real - (-1) ** k) < 1e-12 for k in range(13))
say(alone and renewal and names_of('a coming fixed from behind') == (2, 10),
    'the living side, Exhibit ONE\'s code: a me alone n moments on is its opening times (−1)^n, e^(iπn), the prior raised to the count, at n to 12; '
    'and at all inputs, as at the row of =, a me\'s next is its prior kept or inverted by what reaches it: always from behind, from its prior, and from what reaches it, both. '
    'The row\'s two names are 2 · 10, 2-now-possibling and 10-next-co-possibling')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
