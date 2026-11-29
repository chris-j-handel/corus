"""Three selves laid as the given, at selves coupled as Exhibit ONE's torus of selves, 3 by 4, the opening alone laid.

Usage, from the set's root: python3 -I incoming/v412pvnp/instruments/three_selves_laid_at_exhibit_one_s_torus_of_selves.py .

As two_selves_laid_at_exhibit_one_s_torus_of_selves.py, with three selves laid, is as + and is-not as -, and all
openings of the other nine selves. A listing of the eight openings of the given is found at one self, at one moment
and at moments four apart, and executed again with Exhibit ONE's own code to moment 60. No self observes a listing.
No file is written. It ends in about two minutes.
"""
import glob
import itertools
import os
import random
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
lines = []


def say(sentence, ok):
    lines.append(ok)
    print(("is      " if ok else "is-not  ") + sentence)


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



GIVENS = list(itertools.product((True, False), repeat=3))
p, q, moments = 3, 4, 24
selves, couplings, in1, in2 = torus(p, q)
N = len(selves)
x, y, A = 1, -1, 0
weights = np.array([1 << (7 - i) for i in range(8)], dtype=np.int64)
found = {}
for B, C in itertools.combinations(range(1, N), 2):
    others = [n for n in range(N) if n not in (A, B, C)]
    progs = np.array(list(itertools.product((1, -1, 0), repeat=len(others))), dtype=np.int8)
    P = len(progs)
    openings = np.zeros((P, 8, N), dtype=np.int8)
    openings[:, :, others] = progs[:, None, :]
    for g, (a, b, c) in enumerate(GIVENS):
        openings[:, g, A] = x if a else y
        openings[:, g, B] = x if b else y
        openings[:, g, C] = x if c else y
    H = quick(openings.reshape(P * 8, N), in1, in2, moments).reshape(moments, P, 8, N)
    for T in range(1, moments - 8):
        v = H[T]
        steady = (H[T + 4] == v) & (H[T + 8] == v)
        ok_all = (((v == x) | (v == y)) & steady).all(axis=1)
        idx = np.tensordot((v == y).astype(np.int64), weights, axes=([1], [0]))
        for r in np.unique(idx[ok_all]):
            r = int(r)
            if r not in found:
                pi, z = np.argwhere(ok_all & (idx == r))[0]
                found[r] = dict(B=B, C=C, T=T + 1, Z=int(z), prog=progs[pi].tolist(), others=others)

whole = set()
for r, f in found.items():
    ok = True
    for g, (a, b, c) in enumerate(GIVENS):
        opening = [0] * N
        for n, v in zip(f["others"], f["prog"]):
            opening[n] = v
        opening[A] = x if a else y
        opening[f["B"]] = x if b else y
        opening[f["C"]] = x if c else y
        Hx = exhibit_one(selves, couplings, opening, 60)
        want = y if (r >> (7 - g)) & 1 else x
        ok &= all(Hx[T - 1][f["Z"]] == want for T in range(f["T"], 61, 4))
    if ok:
        whole.add(r)


def shown(r):
    return " ".join("n" if (r >> (7 - g)) & 1 else "i" for g in range(8))


odd = 0b01101001
say(f"2.1 3 by 4 selves, all openings of the other nine: {len(whole)} of the 256 listings of three selves laid have a self at "
    f"the listed is or is-not, at all eight openings, at one moment and at moments four apart to moment 60, by Exhibit ONE's own code.",
    len(whole) == 256)
say("2.2 The listing is-not at the openings with one or three selves laid is-not, and is at the others, is among them.", odd in whole)
absent = [shown(r) for r in range(256) if r not in whole]
print(f"\n          Not found, {len(absent)}, a listing's eight places i for is and n for is-not, at the openings")
print("          (is, is, is), (is, is, is-not), (is, is-not, is), (is, is-not, is-not), (is-not, is, is), and on:")
for k in range(0, len(absent), 4):
    print("          " + "    ".join(absent[k:k + 4]))
print(f"\n{sum(lines)} lines is, {len(lines) - sum(lines)} is-not.")
