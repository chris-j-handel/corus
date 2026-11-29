"""Two selves laid as the given, at selves coupled as Exhibit ONE's torus of selves, the opening alone laid.

Usage, from the set's root: python3 -I incoming/v412pvnp/instruments/two_selves_laid_at_exhibit_one_s_torus_of_selves.py .

The couplings are Exhibit ONE's own torus of selves, a torusing society: a self goes along with 9 to the next
along, the last to the earliest, and shares across with 10 to the next across, the last to the earliest. No
coupling is laid by hand. The opening alone is laid: a self +, - or none. Two selves carry the given, in one of
six layings of is and is-not; the other selves' opening is the same at all four openings of the given.

A listing is this instrument's: the four openings executed apart, an is or an is-not set beside one self, at one
moment and at moments four apart, in the laying of the given. No self observes a listing: no self is in two
openings. A listing found is executed again with Exhibit ONE's own code, to moment 100.

A quick stepping of the same cell goes through all openings; it is set beside Exhibit ONE's own _17_next_existing
ahead of all else. No file is written. It ends in about three minutes.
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


rng = random.Random(1129)
ok = True
for (p, q) in ((2, 3), (3, 3), (3, 4), (4, 5)):
    selves, couplings, in1, in2 = torus(p, q)
    for _ in range(60):
        opening = [rng.choice((1, -1, 0)) for _ in selves]
        ok &= np.array_equal(exhibit_one(selves, couplings, opening, 16),
                             quick(np.array([opening]), in1, in2, 16)[:, 0, :])
say("1.1 The quick stepping is Exhibit ONE's own _17_next_existing at its torus of selves: 240 drawn openings of four sizes, 16 moments apiece.", ok)

VALUES = (1, -1, 0)
NAME = {1: "+", -1: "-", 0: "none"}
GIVENS = [(True, True), (True, False), (False, True), (False, False)]


def shown(r):
    return ", ".join("is-not" if (r >> (3 - g)) & 1 else "is" for g in range(4))


def search(p, q, moments=24):
    selves, couplings, in1, in2 = torus(p, q)
    N = len(selves)
    A, found = 0, {}
    for B in range(1, N):
        others = [n for n in range(N) if n not in (A, B)]
        progs = np.array(list(itertools.product(VALUES, repeat=len(others))), dtype=np.int8)
        P = len(progs)
        for x, y in itertools.permutations(VALUES, 2):
            openings = np.zeros((P, 4, N), dtype=np.int8)
            openings[:, :, others] = progs[:, None, :]
            for g, (a, b) in enumerate(GIVENS):
                openings[:, g, A] = x if a else y
                openings[:, g, B] = x if b else y
            H = quick(openings.reshape(P * 4, N), in1, in2, moments).reshape(moments, P, 4, N)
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
                        found[r] = dict(B=B, x=x, y=y, T=T + 1, Z=int(z), prog=progs[pi].tolist(), others=others)
    return selves, couplings, found


def to_moment(selves, couplings, f, r, last):
    N = len(selves)
    for g, (a, b) in enumerate(GIVENS):
        opening = [0] * N
        for n, v in zip(f["others"], f["prog"]):
            opening[n] = v
        opening[0] = f["x"] if a else f["y"]
        opening[f["B"]] = f["x"] if b else f["y"]
        H = exhibit_one(selves, couplings, opening, last)
        want = f["y"] if (r >> (3 - g)) & 1 else f["x"]
        if any(H[T - 1][f["Z"]] != want for T in range(f["T"], last + 1, 4)):
            return False
    return True


for (p, q) in ((2, 3), (3, 3), (3, 4)):
    selves, couplings, found = search(p, q)
    whole = {r for r, f in found.items() if to_moment(selves, couplings, f, r, 100)}
    absent = [shown(r) for r in range(16) if r not in whole]
    say(f"2.{p}{q} {p} by {q} selves, all openings: {len(whole)} of the 16 listings of two selves laid have an opening of the "
        f"others and a self at the listed is or is-not, at all four openings, at one moment and at moments four apart to "
        f"moment 100, by Exhibit ONE's own code" + (f". Not found: {'; '.join(absent)}" if absent else ""), len(whole) == 16)
    for r in sorted(whole):
        f = found[r]
        print(f"          {shown(r):28s} given at {selves[0]} and {selves[f['B']]}, is laid {NAME[f['x']]}, is-not "
              f"{NAME[f['y']]}; the self listed {selves[f['Z']]}, from moment {f['T']}")

print("\n          A listing's four places: the openings (is, is), (is, is-not), (is-not, is), (is-not, is-not).")
print(f"\n{sum(lines)} lines is, {len(lines) - sum(lines)} is-not.")
