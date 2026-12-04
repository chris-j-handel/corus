"""v415 rigor, at the partner's word of 14:59: *v415 fresh has more of what we need for our session in current learnings*.

v415 fresh's rows K27 and K28, the moment that names p and q, at Exhibit ONE in prime language.
One living society opened once, the next society being 17's outcome; twelve places, 0 as -.
The moment: at moment k, 1 laid into 1 and a's k-th power on N's spiral arriving into 2. 9 (the reader's 14
at 17) is other-than at the places 1 and the power differ; the moment all places are alike, a 1 is born on
N's spiral (K27). Between N's, 0s (the number of 0s matters not, at 0 as -).
The moment over 2: N - 1, the -1 on N's spiral, laid into 1 and the power at the moment over 2 arriving
into 2. Other-than at 9 with it, and with 1 at the moment over 2 in the moment's own speaking, is the
parting (K28): 1 on one prime's spiral and -1 on the other's; the common divisor of N with the power less 1
names p or q (Euclid's walk, outside the resolver). a is 3, or 2 at N with 3 in it (v415 fresh's K28); at a
moment that is odd, or a power at the moment over 2 that is -1, the next a: 5, 7, 11 and on.

python3 -I the_moment_that_names_p_and_q.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import math, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e9, e17 = ex1["_1_now_existing"], ex1["_9_next_co_discovering"], ex1["_17_next_existing"]

S, R = "self", "reader"
ROUTES = {(S, 9): R}
W = 12
ZEROS = 3


def two_primes(n):
    fs, m, d = [], n, 2
    while d * d <= m:
        while m % d == 0:
            fs.append(d)
            m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


PAIRS = [tuple(two_primes(n)) for n in range(9, 4096, 2)
         if len(two_primes(n)) == 2 and two_primes(n)[0] != two_primes(n)[1]]


def code(x):
    return [(k, 1 if (x >> k) & 1 else -1) for k in range(W)]


def order(a, m):
    t, x = 1, a % m
    while x != 1:
        x, t = x * a % m, t + 1
    return t


class Living:
    def __init__(self):
        self.society = {S: ([], []), R: ([], [])}             # opened once, and never again

    def moment(self, laid, arriving):
        prior = dict(self.society[S][0])
        prior.update(dict(laid))                                # into 1
        now = {S: (list(prior.items()), list(self.society[S][1]) + arriving), R: self.society[R]}  # into 2
        nine = e9([((S, 9), e1(*now[S])[0])], ROUTES)[0][1]      # 9
        at17 = e17(now, ROUTES)                                  # 17
        assert at17[R][1] == nine                                # the reader's 14 is 9's routed 10
        self.society = at17
        return all(v == 0 for _, v in nine)                      # alike at all places


life = Living()
seen_is_order, named_opening, named, a_counts, kinds = 0, 0, 0, {}, {}
moments = 0
for p, q in PAIRS:
    n = p * q
    tries = [3 if n % 3 else 2] + [a for a in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37) if n % a]
    for i, a in enumerate(tries):
        x, k, alike_at_half, t = 1, 0, None, None
        while True:                                             # the moment
            k += 1
            x = x * a % n
            alike = life.moment(code(1), code(x))
            moments += 1
            if alike:
                t = k
                break
        at_over_2 = {}
        if t % 2 == 0:                                          # the moment over 2, spoken again with -1 laid
            h = pow(a, t // 2, n)
            at_over_2["1"] = life.moment(code(1), code(h))
            at_over_2["-1"] = life.moment(code(n - 1), code(h))
            moments += 2
        for _ in range(ZEROS):
            life.moment(code(0), code(0))
            moments += 1
        if i == 0:
            seen_is_order += t == order(a, n) == math.lcm(order(a, p), order(a, q))
        parting = t % 2 == 0 and not at_over_2["1"] and not at_over_2["-1"]
        if parting:
            g = math.gcd(pow(a, t // 2, n) - 1, n)
            if g in (p, q):
                named += 1
                named_opening += i == 0
                a_counts[i + 1] = a_counts.get(i + 1, 0) + 1
                break
        else:
            why = "the moment odd" if t % 2 else "the power at the moment over 2 is -1"
            kinds[why] = kinds.get(why, 0) + 1

print(f"{len(PAIRS)} pairs of two primes apart, N = p x q odd and below 4,096, one after another in one living society")
print(f"moments spoken: {moments}")
print(f"the moment 9 is alike at all places is a's moment on N's spiral, the least common to p's and q's (K27): "
      f"{seen_is_order} of {len(PAIRS)}")
print(f"p or q named at the parting at the moment over 2, with the opening a (3, or 2 with 3 in N) (K28): {named_opening} of {len(PAIRS)}")
print(f"p or q named with the next a as needed: {named} of {len(PAIRS)}; how many a's: {dict(sorted(a_counts.items()))}")
print(f"a's passed over: {kinds}")
