"""A listing beside the round of the self it lists: the sixteen listings of two selves laid at Exhibit ONE's torus of selves, 3 by 4.

Usage, from the set's root: python3 -I incoming/v412pvnp/instruments/a_listing_beside_its_self_s_round.py .

The sixteen are found as in a_listing_at_its_next_moment.py. At all four openings of a listing, the self listed is
executed with Exhibit ONE's own code from its listing's moment, 80 moments on: its round, the moments to a next at
its listing's parities, and at how many nows of its round it is at its listed parity. A listing is one now of a self's
round; the round's other nows are not in it. No file is written.
"""
import glob
import itertools
import os
import sys

import numpy as np

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
EXHIBIT_ONE = sorted(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_*.md")))[-1]
text = open(EXHIBIT_ONE, encoding="utf-8").read()
code = text.split("```python", 1)[1].split("```", 1)[0]
ns = {}
exec(compile(code, "Exhibit_ONE_Natural_Resolver", "exec"), ns)
STEP = ns["_17_next_existing"]
K = "k"


def torus(p, q):
    selves = [(i, j) for i in range(p) for j in range(q)]
    index = {s: n for n, s in enumerate(selves)}
    couplings = {}
    for (i, j) in selves:
        couplings[((i, j), 9)] = ((i + 1) % p, j)
        couplings[((i, j), 10)] = (i, (j + 1) % q)
    in1 = np.array([index[((i - 1) % p, j)] for (i, j) in selves])
    in2 = np.array([index[(i, (j - 1) % q)] for (i, j) in selves])
    return selves, couplings, in1, in2


def exhibit_one(selves, couplings, opening, moments):
    state = {s: ([(K, v)] if v else [], []) for s, v in zip(selves, opening)}
    out = []
    for _ in range(moments):
        state = STEP(state, couplings)
        out.append([dict(state[s][0]).get(K, 0) for s in selves])
    return np.array(out, dtype=np.int8)


def quick(openings, in1, in2, moments):
    S = openings.astype(np.int8).copy()
    L = np.zeros_like(S)
    out = np.empty((moments,) + S.shape, dtype=np.int8)
    for t in range(moments):
        plus = (L[:, in1] == 1) | (L[:, in2] == 1)
        minus = (L[:, in1] == -1) | (L[:, in2] == -1)
        one = plus ^ minus
        o = np.where(plus, 1, -1).astype(np.int8)
        has = S != 0
        newS = S.copy()
        lay = np.zeros_like(S)
        m1 = has & one
        same = m1 & (o == S)
        newS[m1] = o[m1]
        lay[m1 & ~same] = o[m1 & ~same]
        m2 = has & ~one
        newS[m2] = -S[m2]
        lay[m2] = -S[m2]
        m3 = ~has & one
        newS[m3] = o[m3]
        lay[m3] = o[m3]
        S, L = newS, lay
        out[t] = S
    return out


GIVENS = [(True, True), (True, False), (False, True), (False, False)]
p, q, moments = 3, 4, 24
selves, couplings, in1, in2 = torus(p, q)
N = len(selves)
A, B, x, y = 0, 1, 1, -1
others = [n for n in range(N) if n not in (A, B)]
progs = np.array(list(itertools.product((1, -1, 0), repeat=len(others))), dtype=np.int8)
P = len(progs)
openings = np.zeros((P, 4, N), dtype=np.int8)
openings[:, :, others] = progs[:, None, :]
for g, (a, b) in enumerate(GIVENS):
    openings[:, g, A] = x if a else y
    openings[:, g, B] = x if b else y
H = quick(openings.reshape(P * 4, N), in1, in2, moments).reshape(moments, P, 4, N)
found = {}
for T in range(1, moments - 8):
    v = H[T]
    steady = (H[T + 4] == v) & (H[T + 8] == v)
    ok_all = (((v == x) | (v == y)) & steady).all(axis=1)
    bits = (v == y).astype(np.int64)
    idx = bits[:, 0] * 8 + bits[:, 1] * 4 + bits[:, 2] * 2 + bits[:, 3]
    for r in np.unique(idx[ok_all]):
        r = int(r)
        if r not in found:
            pi, z = np.argwhere(ok_all & (idx == r))[0]
            found[r] = (T + 1, int(z), progs[pi].tolist())


def shown(r):
    return ", ".join("is-not" if (r >> (3 - g)) & 1 else "is" for g in range(4))



import collections
rounds = collections.Counter()
nows = collections.Counter()
for r, (T, z, prog) in sorted(found.items()):
    for g, (a, b) in enumerate(GIVENS):
        opening = [0] * N
        for n, v in zip(others, prog):
            opening[n] = v
        opening[A] = x if a else y
        opening[B] = x if b else y
        Hx = exhibit_one(selves, couplings, opening, T + 80)
        seq = [int(Hx[t - 1][z]) for t in range(T, T + 80)]
        k = next(k for k in range(1, 40) if all(seq[j] == seq[j + k] for j in range(40)))
        rounds[k] += 1
        nows[(k, sum(1 for j in range(k) if seq[j] == seq[0]))] += 1
print(f"Listings found, the given at {selves[A]} and {selves[B]}, is laid + and is-not -: {len(found)}, at {4 * len(found)} openings.")
for k in sorted(rounds):
    at = {n: c for (kk, n), c in nows.items() if kk == k}
    print(f"  a round of {k} moments at {rounds[k]} openings; the self at its listed parity at " +
          ", ".join(f"{n} of its {k} nows at {c}" for n, c in sorted(at.items())))
print("\nA listing is one now of the self's round, and the round goes on, prior to next, at all openings executed.")
