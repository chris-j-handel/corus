"""v415 rigor, at the partner's word of 14:10: 13 is inside the resolver; read from 17 and 9.
One living society, opened once and never again, N after N into 1, two's alternating into 2 at all
moments, a now of four moments a N, twelve places for all N. Read at 17: _17_next_existing's whole
outcome, all selves' 8-now-same-existing and 14-next-possibling; and at 9: _9_next_co_discovering's
outcome, the 10-next-co-possibling routed.
python3 -I at_17_and_9.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys
md = open(sys.argv[1], encoding="utf-8").read()
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e9, e17 = ex1["_1_now_existing"], ex1["_9_next_co_discovering"], ex1["_17_next_existing"]

def two_primes(n):
    fs, m, d = [], n, 2
    while d * d <= m:
        while m % d == 0: fs.append(d); m //= d
        d += 1
    if m > 1: fs.append(m)
    return fs

def numberings_of(lst, k=12):
    d = {}
    for key, v in lst: d[key] = v
    out = set()
    for f in (lambda v: v > 0, lambda v: v != 0, lambda v: v < 0):
        bits = [1 if f(d.get(i, 0)) else 0 for i in range(k)]
        out.add(sum(b << i for i, b in enumerate(bits)))
        out.add(sum(b << (k - 1 - i) for i, b in enumerate(bits)))
    return out

def living(seq, lowest_at_start, inverting, moments_a_now=4, k=12):
    S, R = "self", "reader"
    routes = {(S, 9): R}
    state = {S: ([], []), R: ([], [])}                  # opened once, and never again
    t, rows = 0, []
    for n in seq:
        npl = [(i, 1 if (n >> (i if lowest_at_start else k - 1 - i)) & 1 else -1) for i in range(k)]
        prior = dict(state[S][0]); prior.update(dict(npl))   # N into 1
        state = {S: (list(prior.items()), state[S][1]), R: state[R]}
        for m in range(moments_a_now):
            t += 1
            alt = []
            for i in range(k):
                place = i if lowest_at_start else k - 1 - i
                bit = (1 if place % 2 == 0 else 0) ^ (1 if inverting and t % 2 == 0 else 0)
                alt.append((i, 1 if bit else -1))
            society = {S: (state[S][0], list(state[S][1]) + alt), R: state[R]}
            out10 = e1(*society[S])[0]
            at9 = e9([((S, 9), out10)], routes)               # 9: the routed 10-next-co-possibling
            at17 = e17(society, routes)                       # 17: the whole outcome
            rows.append((n, at17, at9))
            state = {S: at17[S], R: (at17[R][0], [])}
    return rows

pool = [n for n in range(9, 4096, 2) if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]
for lowest in (True, False):
    for inverting in (False, True):
        rows = living(pool, lowest, inverting)
        both = single = 0
        for n, at17, at9 in rows:
            p, q = two_primes(n)
            v17 = set().union(*(numberings_of(lst) for s in at17 for lst in at17[s]))
            v9 = set().union(*(numberings_of(lst) for _, lst in at9)) if at9 else set()
            both += (p in v17 and q in v9) or (q in v17 and p in v9) or ({p, q} <= v17) or ({p, q} <= v9)
            single += bool({p, q} & (v17 | v9))
        print(f"{'lowest' if lowest else 'highest'} place at the start, the alternating {'inverting' if inverting else 'the same'}: "
              f"p and q both at 17 and 9 at {both} of {len(rows)} moments; p or q at one of them at {single}")
n, at17, at9 = living([15], True, False, 1)[0]
print("at N = 15, moment 1, 17's outcome:", {s: [len(a), len(b)] for s, (a, b) in at17.items()}, "lists; 9's outcome to", [s for s, _ in at9])
