"""The math side's statements of Euler's formula, checked by numbers: a second hand at the math page's lines.
Reads nothing; writes no file; decides nothing. Each answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_math_side_s_statements_checked_by_numbers.py

The math page's proofs of its statements from its givens are the math side's records. This instrument executes each
statement it names at finitely many numbers, its is or is-not number by number, a pattern matched by a
partner's saying of 29 November at v410primes: exactly with whole numbers
and pairs of whole numbers where it can, and otherwise
with floating numbers to a stated closeness. exp is made here by its own series, cos and sin as its two parts, and pi
as twice the first zero of cos found by halving, so no library constant enters a statement; the library's pi and e
are only set with them at the end. The statement numbers are the math page's.
"""
import math
from fractions import Fraction as F

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

# ---- pairs of whole numbers: C as pairs (D31) ------------------------------------------------------------------
def mul(p, q): return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
def neg(p): return (-p[0], -p[1])
ONE, I_, MINUS_ONE = (1, 0), (0, 1), (-1, 0)
def ipow(n):
    p = ONE
    for _ in range(n % 4): p = mul(p, I_)
    return p

print('Whole numbers and pairs, exactly:')
say((-1) * (-1) == 1, 'T16 · (−1)(−1) = 1')
say(mul(I_, I_) == MINUS_ONE, 'T32 · i · i = −1, with i := (0, 1): (0, 1)(0, 1) = (−1, 0)')
say(all(ipow(n + 1) == (-ipow(n)[1], ipow(n)[0]) for n in range(40)),
    'T72 · Re i^(n+1) = −Im i^n and Im i^(n+1) = Re i^n, n = 0 to 39')
say(all((n % 2 == 0) != (n % 2 == 1) and ((n % 2) != ((n + 1) % 2)) for n in range(-50, 51)),
    'T73 · each whole number −50 to 50 is even or odd and not both, and of m and m + 1 one is each')
say(all((n - 1) * (n + 1) + 1 == n * n for n in range(-1000, 1001)), 'T74 · (n − 1)(n + 1) + 1 = n², n = −1000 to 1000')
say((0 - 1) * (0 + 1) + 1 == 0 and (0 - 1) * (0 + 1) == -1, 'T75 · at the centre 0: (−1)·1 + 1 = 0, and (−1)·1 = −1')
say([ipow(0), ipow(1), ipow(2)] == [ONE, I_, MINUS_ONE] and mul(MINUS_ONE, MINUS_ONE) == ONE,
    'T76 · 1, i and −1, a multiplying by i apart each, and the flip of −1 is 1 again')
say(all(mul(MINUS_ONE, mul(MINUS_ONE, ipow(n))) == ipow(n) for n in range(8)), 'T77 · u⁻¹ · (u · i^n) = i^n with u = −1, n = 0 to 7')
say(all(neg(ipow(n)) == ipow(n + 2) for n in range(8)), 'T78 · −i^n = i^(n+2), n = 0 to 7')
p = lambda a: (lambda n: a - n)
say(all(p(a)(p(a)(n)) == n for a in (9, 17) for n in range(-40, 41)) and all(p(17)(p(9)(n)) == n + 8 and p(9)(p(17)(n)) == n - 8 for n in range(-40, 41)),
    'T71 · p_a undoes itself, p_17 after p_9 is n + 8, and p_9 after p_17 is n − 8, n = −40 to 40')

# ---- exp by its series, cos, sin and pi --------------------------------------------------------------------------
def exp(z):
    total, term, n = 0j, 1 + 0j, 0
    while True:
        total += term; n += 1; term *= z / n
        if abs(term) < 1e-19 * max(1.0, abs(total)) and n > abs(z): return total
def cos(x): return exp(1j * x).real
def sin(x): return exp(1j * x).imag
print('Floating numbers, to a closeness of one in a million million:')
lo, hi = 1.0, 2.0
say(cos(lo) > 0 > cos(hi), 'T54 · cos 1 > 0 and cos 2 < 0, by the series')
for _ in range(80):
    mid = (lo + hi) / 2
    if cos(mid) > 0: lo = mid
    else: hi = mid
PI = 2 * lo
E = exp(1).real
close = lambda a, b, eps=1e-12: abs(a - b) < eps
zs = [complex(x, y) for x in (-2.5, -0.7, 0.0, 0.4, 1.9) for y in (-3.1, -0.2, 0.0, 1.3, 2.8)]

say(close(exp(0), 1), 'T44 · exp(0) = 1')
say(all(close(exp(z + w), exp(z) * exp(w), 1e-10) for z in zs for w in zs[::3]), 'T43 · exp(z + w) = exp(z) · exp(w) at 225 pairs')
say(all(close(abs(exp(1j * x)), 1) for x in (-7.0, -1.0, 0.5, 2.0, 9.0)), 'T51 · |exp(ix)| = 1, so cos² x + sin² x = 1, at five x')
say(all(sin(x) > 0 for x in [k / 100 for k in range(1, 201)]), 'T55 · sin x > 0 at x = 0.01 to 2 in increments of 0.01')
say(close(exp(1j * PI / 2), 1j), 'T57 · exp(iπ/2) = i, with π twice the first zero of cos')
say(close(exp(1j * PI), -1), 'T63 · e^(iπ) = −1')
say(abs(exp(1j * PI) + 1) < 1e-15, 'T64 · e^(iπ) + 1 = 0, its size under one in a thousand million million')
say(close(exp(-1j * PI), -1), 'T65 · e^(−iπ) = −1 as well')
say(all(close(exp(1j * (t + 2 * PI)), exp(1j * t), 1e-11) for t in (-3.0, -0.5, 0.0, 1.0, 4.0)), 'T65 · exp(i(t + 2π)) = exp(it) at five t')
say(all(close(exp(1j * (t + PI)), -exp(1j * t), 1e-11) for t in (-3.0, -0.5, 0.0, 1.0, 4.0)), 'T78 · e^(i(t + π)) = −e^(it) at five t')

print('A turn as two inversions, R_a(z) := e^(2ia) · conj(z):')
R = lambda a: (lambda z: exp(2j * a) * z.conjugate())
angles = (0.0, 0.3, PI / 4, PI / 2, 1.1, 2.9)
say(all(close(R(a)(R(a)(z)), z, 1e-11) for a in angles for z in zs), 'T67 · R_a undoes itself, six angles, 25 points')
say(all(close(R(a)(r * exp(1j * a)), r * exp(1j * a), 1e-11) for a in angles for r in (-2.0, 0.5, 3.0)), 'T67 · R_a leaves its line r·e^(ia) in place')
say(all(close(R(a)(R(b)(z)), exp(2j * (a - b)) * z, 1e-10) for a in angles for b in angles for z in zs[::4]), 'T68 · R_a after R_b is e^(2i(a − b)) · z')
say(all(close(R(PI / 4)(R(0)(z)), 1j * z) and close(R(0)(R(PI / 4)(z)), -1j * z) for z in zs),
    'T69 · R_(π/4) after R_0 is i, and in the other order −i')
say(all(close(R(PI / 2)(R(0)(z)), -z) and close(R(0)(R(PI / 2)(z)), -z) for z in zs),
    'T69 · R_(π/2) after R_0 is −1, and in the other order −1 again')
four_ok = True
for a in angles:
    maps = [lambda z: z, lambda z: -z, R(a), R(a + PI / 2)]
    for f in maps: four_ok &= all(close(f(f(z)), z, 1e-11) for z in zs)
    for x, y, third in ((1, 2, 3), (2, 1, 3), (1, 3, 2), (3, 1, 2), (2, 3, 1), (3, 2, 1)):
        four_ok &= all(close(maps[x](maps[y](z)), maps[third](z), 1e-10) for z in zs)
say(four_ok, 'T70 · z, −z, R_a and R_(a+π/2): each undoes itself, and any two of the last three make the third')
w = exp(1j * PI / 8)
wp = lambda n: exp(1j * n * PI / 8)
say(all(close(wp(a - n), R(a * PI / 16)(wp(n)), 1e-11) for a in (9, 17) for n in range(16)), 'T71 · on sixteen points, p_9 and p_17 are R_(9π/16) and R_(17π/16)')
say(all(close(wp(n + 8), -wp(n), 1e-11) and close(wp(n + 16), wp(n), 1e-11) for n in range(16)), 'T71 · adding 8 is the half turn, and adding 16 is one point again')

print('With them, the library\'s own numbers, entering no statement above:')
say(close(PI, math.pi, 1e-14) and close(E, math.e, 1e-14), f'π made here, {PI!r}, and e made here, {E!r}, are the library\'s to 14 places')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
