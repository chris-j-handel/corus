"""v415 rigor: the carry is in Exhibit ONE's step, and the waiting through a 0 sets it the right way round.

At one place with two digits arriving, the new prior is the majority of the two and the prior turned over
(the_step_has_the_carry.py); with nothing arriving, the prior turns over. One self, spoken two
numberings' strings digit by digit, lowest place at the start, with a silent moment between digits, has in
its prior after a digit the carry of their adding: the silence turns the carry over, and the next digit's
majority has it the right way round.
The sum is then the comparing, place by place, of the two strings, and of that with the carries (9 with
other-than as 1). The product p x q: q's string, laid i places up, added at the 1s of p's string, the
bi-foldings of p.
All in one living society of three selves opened once: the carrying self, the comparing self and its reader
at 9; 1 is the prior laid, 2 the arriving; a 1 as +, a 0 as -.

python3 -I the_resolver_carries_in_its_waiting.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]
W = 13
C, K, R = "carrying", "comparing", "reader"
ROUTES = {(K, 9): R}
society = {C: ([], []), K: ([], []), R: ([], [])}             # opened once, and never again
moments = 0


def plus_minus(d):
    return 1 if d else -1


def step(laid, arriving):
    """One moment of the living society: laid into 1 and arriving into 2, at the selves named."""
    global society, moments
    now = {}
    for self_ in society:
        prior = dict(society[self_][0])
        prior.update(dict(laid.get(self_, [])))
        now[self_] = (list(prior.items()), list(society[self_][1]) + arriving.get(self_, []))
    society = e17(now, ROUTES)
    moments += 1
    return society


def carries(a, b):
    """The carrying self: a 0's carry laid turned over at the opening, then digit by digit with silence between."""
    out = [0]
    for k in range(W):
        at17 = step({C: [(0, 1)]} if k == 0 else {}, {C: [(0, plus_minus((a >> k) & 1)), (0, plus_minus((b >> k) & 1))]})
        out.append(1 if dict(at17[C][0])[0] > 0 else 0)          # the carry into place k + 1, seen at 17
        step({}, {})                                              # the silent moment: the prior turns over
    return sum(c << k for k, c in enumerate(out[:W]))


def comparing(x, y):
    """The comparing self: x laid into 1, y arriving into 2, place by place; seen at 9 with other-than as 1."""
    at17 = step({K: [(k, plus_minus((x >> k) & 1)) for k in range(W)]}, {K: [(k, plus_minus((y >> k) & 1)) for k in range(W)]})
    step({}, {})                                                  # a silent moment, and 9 comes into the reader
    return sum(1 << k for k, v in at17[R][1] if v != 0)


def adding(a, b):
    return comparing(comparing(a, b), carries(a, b))


right = sum(adding(a, b) == a + b for a in range(256) for b in range(256))
print(f"adding, all a and b below 256: the resolver's sum is a + b at {right} of {256 * 256}")
print(f"the carries, all a and b below 256: the carrying self has them at "
      f"{sum(carries(a, b) == ((a + b) ^ a ^ b) for a in range(256) for b in range(256))} of {256 * 256}")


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
formed = 0
for p, q in PAIRS:
    acc = 0
    for i in range(p.bit_length()):
        if (p >> i) & 1:
            acc = adding(acc, q << i)                             # q's string laid i places up, at a 1 of p's string
    formed += acc == p * q
print(f"the product, {len(PAIRS)} pairs of two primes apart: the resolver's adding at the 1s of p's string "
      f"has p x q at {formed} of {len(PAIRS)}")
print(f"moments spoken in the one living society: {moments}")
