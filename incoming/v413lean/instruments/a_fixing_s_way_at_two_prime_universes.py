"""A fixing's way at two prime universes: the bi-coupling let go for a moment, 0 and +1 going their own ways, and next back together.
By Exhibit ONE's code as it is, with Exhibit ONE's own wiring of two spirals bi-coupling across.

Two prime universes: spirals of p and q mes, p and q primes, p less than q, each me going along with 9 to the next, the last to the first.
Bi-coupled across: me 1 of each shares with 10 to me 1 of the other, both ways.
Let go: for k moments the across is not there, and each universe goes its own way; next, the across is back.

Asked of the executing, all or none:
  1. at the pairs of primes to 12 mes, all openings but the two of one parity come to one round of two moments;
  2. let go for 1 to 60 moments from that round, at both of its moments, at all pairs of primes to 13:
     me 1 of each, the 0 and the 1, other-than again at all moments once the society is back in its round;
     the society from then on: itself at all moments, the same as the society never let go, or its own other-than at all moments;
     with 2 in the pair, an odd number of mes, the new me, the all-parity inverting at all moments, missing in the let-go.

    python3 -I incoming/v413lean/instruments/a_fixing_s_way_at_two_prime_universes.py .
"""
import re, sys, itertools, math
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
step = names["_17_next_existing"]
S = "one sharing"

def wiring(p, q, across):
    c = {(("a", i), 9): ("a", (i + 1) % p) for i in range(p)}
    c.update({(("b", j), 9): ("b", (j + 1) % q) for j in range(q)})
    if across:
        c[(("a", 0), 10)] = ("b", 0); c[(("b", 0), 10)] = ("a", 0)
    return c

def mes(p, q): return [("a", i) for i in range(p)] + [("b", j) for j in range(q)]

def lay(p, q, opening, moments, let_go):
    soc = {s: ([(S, v)], []) for s, v in zip(mes(p, q), opening)}
    P = [list(opening)]
    for t in range(moments):
        soc = step(soc, wiring(p, q, t not in let_go))
        P.append([soc[s][0][0][1] for s in mes(p, q)])
    return P

def in_its_round_from(P, frm):
    last = len(P) - 1
    for t in range(frm, last):
        if all(P[u + 1][i] == -P[u][i] for u in range(t, last) for i in range(len(P[0]))):
            return t
    return None

primes = [2, 3, 5, 7, 11, 13]
pairs = [(p, q) for p in primes for q in primes if p < q]

print("1. One round, all openings:")
for p, q in [(p, q) for p, q in pairs if p + q <= 12]:
    rounds, none = set(), 0
    for opening in itertools.product((1, -1), repeat=p + q):
        P = lay(p, q, opening, 120, set())
        if in_its_round_from(P, 0) is None:
            none += 1; continue
        rounds.add(frozenset({tuple(P[120]), tuple(P[119])}))
    print(f"   {p}·{q}: {2 ** (p + q)} openings; {len(rounds)} round of two moments for all but {none}, the {none} of one parity, all + and all −")

print("2. Let go for k moments, k = 1 to 60, and back together:")
lines = []
for p, q in pairs:
    base = [(-1 if i % 2 == 0 else 1) for i in range(p)] + [(1 if j % 2 == 0 else -1) for j in range(q)]
    W = lay(p, q, base, 120, set()); R = W[100]
    me_parity_back, itself, other, mixed, new_me_missing = True, set(), set(), set(), set()
    for start in (R, [-v for v in R]):
        for k in range(1, 61):
            s, moments = 4, 4 + k + 160
            living = lay(p, q, start, moments, set())
            fixing = lay(p, q, start, moments, set(range(s, s + k)))
            back = in_its_round_from(fixing, s + k)
            if back is None:
                mixed.add(k); continue
            if not all(fixing[t][0] != fixing[t][p] for t in range(back, moments + 1)):
                me_parity_back = False
            if all(fixing[t] == living[t] for t in range(back, moments + 1)): itself.add(k)
            elif all(fixing[t] == [-v for v in living[t]] for t in range(back, moments + 1)): other.add(k)
            else: mixed.add(k)
            if (p + q) % 2 == 1:
                ap = [math.prod(fixing[t]) for t in range(moments + 1)]
                if any(ap[t + 1] == ap[t] for t in range(s, s + k)): new_me_missing.add(k)
    def spans(ks):
        ks, out = sorted(ks), []
        for k in ks:
            if out and out[-1][1] == k - 1: out[-1][1] = k
            else: out.append([k, k])
        return ", ".join(f"{a}" if a == b else f"{a} to {b}" for a, b in out) or "none"
    if itself & other: mixed |= itself & other
    print(f"   {p}·{q}: the 0 and the 1 back together at all lengths: {'is' if me_parity_back else 'is-not'}"
          f" | itself at lengths {spans(itself - other)} | its own other-than at lengths {spans(other - itself)}"
          f" | neither: {spans(mixed)}"
          + (f" | the new me missing in the let-go at lengths {spans(new_me_missing)}" if (p + q) % 2 == 1 else ""), flush=True)
