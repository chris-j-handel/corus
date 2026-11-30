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

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
