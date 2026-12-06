"""v415 rigor, at the partner's words of 14:16 and 14:18: prime language at Exhibit ONE.

A string of 0s with the binary codes of primes in it as item messages, pauses between; one prime
into 1 and one prime into 2, in one living society opened once and never again, the next society
being 17's outcome, the reader too; seen at 17 (all selves' 8 and 14) and at 9 (the routed 10).
Does the product N = p x q come at 17 or 9, and does it lock in?

Sixteen ways:
  0 as silence (a 1 lays or brings +, a 0 lays or brings nothing) or 0 as - (a 1 is +, a 0 is -);
  spoken (one place, one digit a moment) or laid (the item over sixteen places at one moment);
  together (p and q at the same moments) or in turn (p while 2 pauses, q while 1 pauses);
  lowest place at the start or highest.
An item has sixteen places: N (below 4,096, at most twelve places) has places of 0 above it.

python3 -I prime_language_at_17_and_9.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1, e9, e17 = ex1["_1_now_existing"], ex1["_9_next_co_discovering"], ex1["_17_next_existing"]

S, R = "self", "reader"
ROUTES = {(S, 9): R}
W = 16            # an item's places
PAUSE_SPOKEN = 16 # 0s between spoken items
PAUSE_LAID = 4    # moments of 0s between laid items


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


def code(n, lowest):
    d = [(n >> i) & 1 for i in range(W)]
    return d if lowest else d[::-1]


def moments_of(arrangement, timing, lowest, pairs):
    """(pair index, area, A's digits by place, B's digits by place) at all moments of the speaking."""
    zero = [0] * W
    for i, (p, q) in enumerate(pairs):
        cp, cq = code(p, lowest), code(q, lowest)
        items = [(cp, cq, "item")] if timing == "together" else [(cp, zero, "item"), (zero, cq, "item")]
        for a, b, area in items:
            if arrangement == "spoken":
                for t in range(W):
                    yield i, area, {0: a[t]}, {0: b[t]}
                for t in range(PAUSE_SPOKEN):
                    yield i, "pause", {0: 0}, {0: 0}
            else:
                yield i, area, dict(enumerate(a)), dict(enumerate(b))
                for t in range(PAUSE_LAID):
                    yield i, "pause", dict.fromkeys(range(W), 0), dict.fromkeys(range(W), 0)


def living(moments, silence):
    society = {S: ([], []), R: ([], [])}                      # opened once, and never again
    for i, area, a, b in moments:
        prior = dict(society[S][0])
        for k, d in a.items():                                 # into 1
            if d:
                prior[k] = 1
            elif not silence:
                prior[k] = -1
        arrivings = list(society[S][1]) + [(k, 1 if d else -1) for k, d in b.items() if d or not silence]  # into 2
        society = {S: (list(prior.items()), arrivings), R: society[R]}
        out10 = e1(*society[S])[0]
        at9 = e9([((S, 9), out10)], ROUTES)                    # 9
        at17 = e17(society, ROUTES)                            # 17
        yield i, area, at17, at9
        society = at17                                         # 17's outcome is the next society


LISTS = ("17 self's 8", "17 self's 14", "17 reader's 8", "17 reader's 14", "9 to the reader")
NUMBERINGS = (("+ as 1", lambda v: v > 0), ("other-than as 1", lambda v: v != 0), ("- as 1", lambda v: v < 0))


def lists_at(at17, at9):
    return (dict(at17[S][0]), dict(at17[S][1]), dict(at17[R][0]), dict(at17[R][1]),
            dict(at9[0][1]) if at9 else {})


def speak_and_see(arrangement, timing, lowest, silence, pairs=PAIRS):
    moms, starts, slot, before = [], {}, {}, None
    for i, area, at17, at9 in living(moments_of(arrangement, timing, lowest, pairs), silence):
        if area == "item" and before != "item":                # the moment an item begins
            starts.setdefault(i, []).append(len(moms))
        before = area
        slot.setdefault(i, []).append(len(moms))
        moms.append(lists_at(at17, at9))

    def place_number(j, li, f):           # laid: one moment over the places
        d = moms[j][li]
        return sum(int(f(d.get(k, 0))) << (k if lowest else W - 1 - k) for k in range(W))

    def moment_number(s, li, f):          # spoken: W moments at the one place
        if s + W > len(moms):
            return None
        return sum(int(f(moms[s + t][li].get(0, 0))) << (t if lowest else W - 1 - t) for t in range(W))

    tally = dict.fromkeys(("N", "N locked in", "p", "q", "the next pair's N"), 0)
    found_at = {"N": [], "the next pair's N": []}
    for i, (p, q) in enumerate(pairs):
        n, n_next = p * q, pairs[(i + 1) % len(pairs)][0] * pairs[(i + 1) % len(pairs)][1]
        seen, locked = {}, False
        for li in range(len(LISTS)):
            for fname, f in NUMBERINGS:
                if arrangement == "spoken":
                    for s in starts[i]:
                        for lag in (0, 1):
                            here = moment_number(s + lag, li, f)
                            seen.setdefault(here, (LISTS[li], fname, f"the item's moment {lag}"))
                            after = moment_number(s + W + lag, li, f)
                            locked = locked or (here == n and after == n)
                else:
                    nums = [place_number(j, li, f) for j in slot[i]]
                    for x, j in zip(nums, slot[i]):
                        seen.setdefault(x, (LISTS[li], fname, f"the slot's moment {j - slot[i][0]}"))
                    locked = locked or all(x == n for x in nums[-PAUSE_LAID:])
        tally["N"] += n in seen
        tally["N locked in"] += locked
        tally["p"] += p in seen
        tally["q"] += q in seen
        tally["the next pair's N"] += n_next in seen
        if n in seen:
            found_at["N"].append((p, q, n, seen[n]))
        if n_next in seen:
            found_at["the next pair's N"].append((p, q, n_next, seen[n_next]))
    return tally, moms, slot, found_at


def pluses_and_minuses(moms, idx, li, key=0):
    return "".join({1: "+", -1: "-", 0: "0"}.get(moms[j][li].get(key), ".") for j in idx)


print(f"{len(PAIRS)} pairs of two primes apart, N = p x q odd and below 4,096, spoken one after another")
print("N, p, q: seen at 17 or 9 in any numbering; N locked in: N at 17 or 9 through the item and the pause after it")
for silence in (True, False):
    for arrangement in ("spoken", "laid"):
        for timing in ("together", "in turn"):
            for lowest in (True, False):
                tally, _, _, found_at = speak_and_see(arrangement, timing, lowest, silence)
                print(f"0 as {'silence' if silence else '-      '} | {arrangement:6} | {timing:8} | "
                      f"{'lowest' if lowest else 'highest'} place at the start | "
                      + " | ".join(f"{k} {v}" for k, v in tally.items()))
                for k, hits in found_at.items():
                    for p, q, x, at in hits:
                        print(f"      {k} {x} seen while {p} and {q} were spoken: {at[0]}, {at[1]}, {at[2]}")

print()
print("N = 15 = 3 x 5, spoken, lowest place at the start, the opening pair of a living society; "
      "a moment's + - 0 at the one place, . for nothing at it")
for silence in (True, False):
    for timing in ("together", "in turn"):
        _, moms, slot, _ = speak_and_see("spoken", timing, True, silence, pairs=[(3, 5)])
        idx = slot[0]
        print(f"0 as {'silence' if silence else '-'}, {timing}:")
        print("   into 1 :", "".join(str(d) for d in ([*code(3, True), *[0] * PAUSE_SPOKEN] if timing == "together"
                                                       else [*code(3, True), *[0] * (PAUSE_SPOKEN + W + PAUSE_SPOKEN)])))
        print("   into 2 :", "".join(str(d) for d in ([*code(5, True), *[0] * PAUSE_SPOKEN] if timing == "together"
                                                       else [*[0] * (W + PAUSE_SPOKEN), *code(5, True), *[0] * PAUSE_SPOKEN])))
        print("   17 self's 8   :", pluses_and_minuses(moms, idx, 0))
        print("   17 reader's 8 :", pluses_and_minuses(moms, idx, 2))
        print("   9 to the reader:", pluses_and_minuses(moms, idx, 4))
