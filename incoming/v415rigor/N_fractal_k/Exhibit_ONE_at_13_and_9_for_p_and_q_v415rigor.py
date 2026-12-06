"""v415 rigor, N-fractal-k code testing, at the partner's word of 13:59:
Exhibit ONE's resolver as it is (the Python block of Exhibit_ONE_Natural_Resolver_v402mgr.md),
all-parity alternating 0101... into 2 (2-now-possibling, its 14-next-possibling the aggregate),
N's me-parity string, N = p x q, into 1 (1-now-existing's 3-now-co-observing, the self's prior),
seen at 13 (the self's 8-now-same-existing, its 11-next-co-observing) and along 9
(9-next-co-discovering, the 10-next-co-possibling routed along). The partner's pattern idea:
the two come to p and q.
python3 -I Exhibit_ONE_at_13_and_9_for_p_and_q_v415rigor.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys

md = open(sys.argv[1], encoding="utf-8").read()
code = re.findall(r"```python\n(.*?)```", md, re.S)[0]
ex1 = {}
exec(code, ex1)
step = ex1["_17_next_existing"]

def places(n, k):           # N's string, highest place at the start, 1 as + and 0 as -
    return [(i, 1 if (n >> (k - 1 - i)) & 1 else -1) for i in range(k)]

def alternating(k, inverted):   # ...0101 with its 1 at N's lowest place; inverted: ...1010
    out = []
    for i in range(k):
        bit = 1 if (k - 1 - i) % 2 == 0 else 0
        if inverted: bit ^= 1
        out.append((i, 1 if bit else -1))
    return out

def numberings_of(lst, k):
    d = dict(lst)
    s_pm = "".join("1" if d.get(i, 0) > 0 else "0" for i in range(k))      # + as 1, - and 0 as 0
    s_nz = "".join("1" if d.get(i, 0) != 0 else "0" for i in range(k))     # other-than as 1
    r = {}
    for name, s in (("+ as 1", s_pm), ("other-than as 1", s_nz)):
        r[name + ", highest place at the start"] = int(s, 2) if s else 0
        r[name + ", lowest place at the start"] = int(s[::-1], 2) if s else 0
    return r

def moments_of(n, moments=8, inverting=False):
    k = n.bit_length()
    S, R = "self", "reader"
    routes = {(S, 9): R}
    prior = places(n, k)                 # N into 1, once
    rows = []
    for t in range(1, moments + 1):
        alt = alternating(k, inverting and t % 2 == 0)   # the all-parity alternating into 2, at all moments
        state = {S: (prior, alt), R: ([], [])}
        out = step(state, routes)
        at13 = out[S][0]                 # the self's 8-now-same-existing: its 11-next-co-observing
        at9 = out[R][1]                  # along 9: the 10-next-co-possibling, arrived at the reader
        rows.append((t, at13, at9))
        prior = at13
    return k, rows

def two_primes(n):
    fs, m, d = [], n, 2
    while d * d <= m:
        while m % d == 0: fs.append(d); m //= d
        d += 1
    if m > 1: fs.append(m)
    return fs

if __name__ == "__main__":
    show = [15, 21, 35, 77, 143, 161, 187, 13, 14, 165, 166, 167, 105, 231, 169, 101, 251]
    for inverting in (False, True):
        print(f"\n=== the alternating {'inverting at all moments' if inverting else 'the same at all moments'} ===")
        for n in show:
            k, rows = moments_of(n, 3, inverting)
            fs = two_primes(n)
            line = []
            for t, a13, a9 in rows:
                r13, r9 = numberings_of(a13, k), numberings_of(a9, k)
                line.append(f"m{t}: 13={r13['+ as 1, highest place at the start']:>4} 9={r9['+ as 1, highest place at the start']:>4} 9other={r9['other-than as 1, highest place at the start']:>4}")
            print(f"N={n:>4} {'x'.join(map(str, fs)):>9} | " + " | ".join(line))
    # all odd N of two primes apart, short of 2's power at 12: does any numbering, at any moment 1 to 8, come to p or q?
    pool = [n for n in range(9, 4096, 2) if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]
    for inverting in (False, True):
        hits = {}
        for n in pool:
            p, q = two_primes(n)
            k, rows = moments_of(n, 8, inverting)
            for t, a13, a9 in rows:
                for at, lst in (("13", a13), ("9", a9)):
                    for name, v in numberings_of(lst, k).items():
                        key = (at, name)
                        hits.setdefault(key, [0, 0])
                        hits[key][0] += 1
                        hits[key][1] += (v == p or v == q)
        both = 0
        for n in pool:
            p, q = two_primes(n)
            k, rows = moments_of(n, 8, inverting)
            for t, a13, a9 in rows:
                v13 = set(numberings_of(a13, k).values()); v9 = set(numberings_of(a9, k).values())
                if (p in v13 and q in v9) or (q in v13 and p in v9): both += 1
        print(f"\n{len(pool)} odd N of two primes apart, short of 4,096; moments 1 to 8; the alternating {'inverting' if inverting else 'the same'}:")
        for key, (tot, h) in sorted(hits.items()):
            print(f"  at {key[0]:>2}, {key[1]:<44}: {h:>5} of {tot} numberings come to p or q")
        print(f"  13 and 9 together at p and q, at one moment: {both} of {len(pool) * 8} moments")
