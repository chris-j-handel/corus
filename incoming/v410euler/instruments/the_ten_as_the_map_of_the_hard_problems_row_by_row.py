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

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
