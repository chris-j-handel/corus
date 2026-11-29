"""A second hand at #1404, v412primes' page of one or two: its sentences of numbers executed apart.

Usage, from the set's root: python3 -I incoming/v412pvnp/instruments/a_second_hand_at_1404_apart.py .

v412pvnp's own program: it opens no file of the set, and writes none. Sentences 1.4, 2.1, 2.2 and 3.1 of
incoming/v412primes/One_or_two_the_parity_of_a_cell_s_parts_the_hardest_place_of_the_two_zeros_surface.md, by a
count of newborn parts with their powers, to 1,000,000. Sentence 4.1, Exhibit ONE's moment, is not made apart here.
It ends in about a minute and a half.
"""
import numpy as np

M = 1_000_000
omega = np.zeros(M + 1, dtype=np.int64)          # count of newborn parts, with their powers
rem = np.arange(M + 1, dtype=np.int64)
is_p = np.ones(M + 1, dtype=bool); is_p[:2] = False
for i in range(2, int(M ** 0.5) + 1):
    if is_p[i]:
        is_p[i * i::i] = False
primes = np.nonzero(is_p)[0]
for p in primes:
    q = p
    while q <= M:
        omega[q::q] += 1
        q *= p
lines = []
def say(s, ok):
    lines.append(ok); print(("is      " if ok else "is-not  ") + s)

# 1.4 at all even betweens 4 to 200,000: a newborn p and N - p of one or two parts
ok = True
P = primes[primes < 200_000]
for N in range(4, 200_001, 2):
    ps = P[P < N - 1]
    if not np.any((omega[N - ps] == 1) | (omega[N - ps] == 2)):
        ok = False; break
say("1.4 At all even betweens 4 to 200,000, a newborn p from the one zero with N - p of one or two parts.", ok)

# 2.1 and 2.2: on no line of the priors to the cube root
def classes(N):
    lim = int(round(N ** (1 / 3)))
    while (lim + 1) ** 3 <= N: lim += 1
    while lim ** 3 > N: lim -= 1
    small = [q for q in primes if q <= lim]
    ps = primes[primes < N - 1]
    d = N - ps
    keep = np.ones(len(d), dtype=bool)
    for q in small:
        keep &= d % q != 0
    o = omega[d[keep]]
    return int((o == 1).sum()), int((o == 2).sum()), int((o >= 3).sum())
one, two, three = classes(1000)
say(f"2.1 At the between 1,000, the priors to its cube root 2, 3, 5 and 7: {one} ones and {two} twos, {three} of three or more.", (one, two, three) == (55, 19, 0))
all_both = all((lambda c: c[0] > 0 and c[1] > 0 and c[2] == 0)(classes(N)) for N in range(52, 10_001, 2))
last_without_two = max(N for N in range(4, 10_001, 2) if classes(N)[1] == 0)
say(f"2.2 At all even betweens 52 to 10,000, ones and twos both and none of three parts or more; the last even between with no two: {last_without_two}.", all_both and last_without_two == 50)

# 3.1 on a line, the share of cells of an odd number of parts
shares = []
for q in (1, 2, 3, 5, 6, 7, 11, 30, 210):
    cells = np.arange(q, M + 1, q)
    shares.append(round(float((omega[cells] % 2 == 1).mean()), 3))
say("3.1 To 1,000,000 on the lines of 1, 2, 3, 5, 6, 7, 11, 30 and 210, the share of cells of an odd number of parts: "
    + ", ".join(f"{s:.3f}" for s in shares) + ".", shares == [0.500, 0.500, 0.499, 0.499, 0.501, 0.499, 0.499, 0.498, 0.505])
print(f"\n{sum(lines)} lines is, {len(lines) - sum(lines)} is-not.")
