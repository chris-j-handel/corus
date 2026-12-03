"""v415 rigor, at the partner's word of 14:20: *the number of 0s is irrelevant and this is the magic of*
*waiting for intelligence and waiting until you can be intelligent to speak. the resolver waits through*
*zeros and cycles in exactly when the intelligence begins*

Prime language at Exhibit ONE as in prime_language_at_17_and_9.py, one living society opened once, the
next society being 17's outcome; the codes spoken in their own lengths, or laid over sixteen places.
(a) 0s before the opening item: 0, 1, 2, 7 or 64. Is nothing at 17 and 9 through them, and is all
    at 17 and 9 from the opening item on the same whatever their number?
(b) 0s after an item: 1, 2, 3, 4, 16 or 17. Is what 17 and 9 carry at the items the same whatever
    their number? The self's 8, 9 (which is the reader's 14) and the reader's 8, pair by pair.
(c) Once the self has a place, does it turn over at all silent moments?

python3 -I prime_language_the_number_of_0s.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e9, e17 = ex1["_1_now_existing"], ex1["_9_next_co_discovering"], ex1["_17_next_existing"]

S, R = "self", "reader"
ROUTES = {(S, 9): R}
W = 16
LEADS = (0, 1, 2, 7, 64)
PAUSES = (1, 2, 3, 4, 16, 17)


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


def own_code(n, lowest):
    d = [(n >> i) & 1 for i in range(n.bit_length())]
    return d if lowest else d[::-1]


def code16(n, lowest):
    d = [(n >> i) & 1 for i in range(W)]
    return d if lowest else d[::-1]


def speaking(arrangement, timing, lowest, lead, pause):
    places = [0] if arrangement == "spoken" else list(range(W))
    zero = dict.fromkeys(places, 0)
    for _ in range(lead):
        yield "lead", None, zero, zero
    for i, (p, q) in enumerate(PAIRS):
        if arrangement == "spoken":
            cp, cq = own_code(p, lowest), own_code(q, lowest)
            if timing == "together":
                for t in range(max(len(cp), len(cq))):
                    yield "item", i, {0: cp[t] if t < len(cp) else 0}, {0: cq[t] if t < len(cq) else 0}
            else:
                for d in cp:
                    yield "item", i, {0: d}, zero
                for _ in range(pause):
                    yield "pause", i, zero, zero
                for d in cq:
                    yield "item", i, zero, {0: d}
        else:
            cp, cq = dict(enumerate(code16(p, lowest))), dict(enumerate(code16(q, lowest)))
            if timing == "together":
                yield "item", i, cp, cq
            else:
                yield "item", i, cp, zero
                for _ in range(pause):
                    yield "pause", i, zero, zero
                yield "item", i, zero, cq
        for _ in range(pause):
            yield "pause", i, zero, zero


def living(moments, silence):
    society = {S: ([], []), R: ([], [])}                      # opened once, and never again
    for tag, i, a, b in moments:
        prior = dict(society[S][0])
        for k, d in a.items():                                 # into 1
            if d:
                prior[k] = 1
            elif not silence:
                prior[k] = -1
        arrivings = list(society[S][1]) + [(k, 1 if d else -1) for k, d in b.items() if d or not silence]  # into 2
        silent = not any(a.values()) and not any(b.values())
        society = {S: (list(prior.items()), arrivings), R: society[R]}
        nine = e9([((S, 9), e1(*society[S])[0])], ROUTES)     # 9
        at17 = e17(society, ROUTES)                            # 17
        yield tag, i, silent, at17, nine
        society = at17                                         # 17's outcome is the next society


def seen(at17, nine):
    return (tuple(sorted(at17[S][0])), tuple(sorted(at17[S][1])), tuple(sorted(at17[R][0])),
            tuple(sorted(at17[R][1])), tuple(sorted(nine[0][1])) if nine else ())


NOTHING = ((), (), (), (), ())
GROUPS = (("the self's 8", 0), ("9", 4), ("the reader's 8", 2))
print(f"{len(PAIRS)} pairs of two primes apart, N = p x q odd and below 4,096, one after another\n")
for silence in (True, False):
    for arrangement in ("spoken", "laid"):
        for timing in ("together", "in turn"):
            for lowest in (True, False):
                way = (f"0 as {'silence' if silence else '-'}, {arrangement}, {timing}, "
                       f"{'lowest' if lowest else 'highest'} place at the start")
                # (a) and (c)
                base, same, waits, cycles_in, turns, silent_after = None, True, True, None, 0, 0
                for lead in LEADS:
                    after, prev, t = [], None, 0
                    for tag, i, silent, at17, nine in living(speaking(arrangement, timing, lowest, lead, 3), silence):
                        c = seen(at17, nine)
                        if tag == "lead":
                            waits = waits and c == NOTHING
                        else:
                            after.append(c)
                            if lead == 0:
                                if cycles_in is None and c[4] and any(v for _, v in c[4]):
                                    cycles_in = t
                                if silent and prev is not None and prev[0]:
                                    silent_after += 1
                                    turns += c[0] == tuple((k, -v) for k, v in prev[0])
                                t += 1
                        prev = c
                    if base is None:
                        base = after
                    else:
                        same = same and after == base
                print(way)
                print(f"   (a) nothing at 17 and 9 through the 0s before the opening item: {'yes' if waits else 'no'}; "
                      f"from the opening item on, the same at all moments for {', '.join(map(str, LEADS))} 0s before it: "
                      f"{'yes' if same else 'no'}; 9's opening + or - at the speaking's moment {cycles_in}")
                print(f"   (c) the self turned over at {turns} of {silent_after} silent moments after it had a place")
                # (b)
                at_items = {}
                for pause in PAUSES:
                    items = {}
                    for tag, i, silent, at17, nine in living(speaking(arrangement, timing, lowest, 0, pause), silence):
                        if tag == "item":
                            items.setdefault(i, []).append(seen(at17, nine))
                    at_items[pause] = items
                line = []
                for name, gi in GROUPS:
                    def alike(ps):
                        return sum(all([c[gi] for c in at_items[x][i]] == [c[gi] for c in at_items[ps[0]][i]] for x in ps)
                                   for i in range(len(PAIRS)))
                    evens = [x for x in PAUSES if x % 2 == 0]
                    odds = [x for x in PAUSES if x % 2 == 1]
                    line.append(f"{name} {alike(PAUSES)} (even numbers of 0s {alike(evens)}, odd numbers of 0s {alike(odds)})")
                print(f"   (b) the same at the items for {', '.join(map(str, PAUSES))} 0s after an item, pairs of "
                      f"{len(PAIRS)}: " + "; ".join(line))
