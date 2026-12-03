"""v415 rigor, at the partner's word of 14:05: one living society, opened once and never again (A44),
N after N fed into 1, two's alternating into 2 at all moments, a now of four moments per N, read at
13 and along 9. Places keyed lowest place at the start (key = the place's power of 2), and highest
place at the start, beside it.
python3 -I one_living_society.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys
md = open(sys.argv[1], encoding="utf-8").read()
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
step = ex1["_17_next_existing"]

def two_primes(n):
    fs, m, d = [], n, 2
    while d * d <= m:
        while m % d == 0: fs.append(d); m //= d
        d += 1
    if m > 1: fs.append(m)
    return fs

def numberings_of(lst, k, lowest_at_start):
    d = dict(lst)
    order = range(k) if lowest_at_start else range(k)
    out = {}
    for name, f in (("+ as 1", lambda v: v > 0), ("other-than as 1", lambda v: v != 0)):
        bits = [1 if f(d.get(i, 0)) else 0 for i in range(k)]   # bits[i] at key i
        if lowest_at_start:   # key i is the place 2^i
            out[name] = sum(b << i for i, b in enumerate(bits))
            out[name + ", turned"] = sum(b << (k - 1 - i) for i, b in enumerate(bits))
        else:                 # key i is the place 2^(k-1-i)
            out[name] = sum(b << (k - 1 - i) for i, b in enumerate(bits))
            out[name + ", turned"] = sum(b << i for i, b in enumerate(bits))
    return out

def living(sequence, lowest_at_start, inverting, moments_a_now=4, width=12):
    S, R = "self", "reader"
    routes = {(S, 9): R}
    state = {S: ([], []), R: ([], [])}          # opened once, here, and never again
    t = 0
    rows = []
    for n in sequence:
        k = width
        if lowest_at_start:
            npl = [(i, 1 if (n >> i) & 1 else -1) for i in range(k)]
        else:
            npl = [(i, 1 if (n >> (k - 1 - i)) & 1 else -1) for i in range(k)]
        prior = dict(state[S][0]); prior.update(dict(npl))      # N into 1: into the self's carried prior
        state = {S: (list(prior.items()), state[S][1]), R: state[R]}
        for m in range(moments_a_now):
            t += 1
            phase = (t % 2 == 0) if inverting else False
            alt = []
            for i in range(k):
                place = i if lowest_at_start else k - 1 - i      # the place's power of 2
                bit = 1 if place % 2 == 0 else 0                 # its 1 at N's lowest place
                if phase: bit ^= 1
                alt.append((i, 1 if bit else -1))
            arrivings = list(state[S][1]) + alt                  # the alternating into 2, with what arrived
            out = step({S: (state[S][0], arrivings), R: state[R]}, routes)
            rows.append((n, m + 1, out[S][0], out[R][1]))
            state = {S: (out[S][0], out[S][1]), R: (out[R][0], [])}   # the reader read and emptied
    return rows

pool = [n for n in range(9, 4096, 2) if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]
ladder = [15, 21, 35, 77, 143, 161, 187]
for lowest in (True, False):
    for inverting in (False, True):
        for name, seq in (("the ladder", ladder), ("all 798, smallest at the start", pool)):
            rows = living(seq, lowest, inverting)
            both = single = 0
            for n, m, a13, a9 in rows:
                p, q = two_primes(n)
                v13 = set(numberings_of(a13, 12, lowest).values()); v9 = set(numberings_of(a9, 12, lowest).values())
                if (p in v13 and q in v9) or (q in v13 and p in v9): both += 1
                single += len({p, q} & (v13 | v9)) > 0
            print(f"{'lowest' if lowest else 'highest'} place at the start, the alternating {'inverting' if inverting else 'the same'}, {name}: "
                  f"13 and 9 at p and q together at {both} of {len(rows)} moments; one of them at p or q at {single}")
        if not inverting:
            rows = living(ladder, lowest, False)
            for n, m, a13, a9 in rows[:8]:
                r13 = numberings_of(a13, 12, lowest); r9 = numberings_of(a9, 12, lowest)
                print(f"   N={n:>3} moment {m}: 13 = {r13['+ as 1']:>4}  along 9 = {r9['+ as 1']:>4} (other-thans {r9['other-than as 1']:>4})")
