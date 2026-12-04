"""v415 rigor, at the partner's word of 17:55:
*testing speaking in primes by dropping prime sequence binary 0s 1s of seven and eleven and training the other*
*side with both of these two sequences dropped into strings of 0s of random length between these two prime*
*words. the resolver should begin also generating the third word for 77.*

One living society opened once: the resolver's self at one place, and its reader at 9. A digit a moment.
Side 1, laid into 1: 7's word and 11's word dropped in turn, a 0 between.
Side 2, arriving into 2: 7's word and 11's word in turn, dropped into strings of 0s of random length, 1 to 16.
Words as written, highest place at the start, or lowest place at the start; a 0 as - or as nothing.
Seen at 9 (the reader's 14) and at 17 (the self's 8 and the reader's 8), with + as 1, - as 1 or other-than as
1: a word between 0s. Does 77's word, 1001101, come, and more than the other words of seven places? And
49's, 110001, the product of 111 and 1011 with no carrying? Does 77's word come more in the later 20,000
moments than in the earlier 20,000? Beside it, 5's and 13's words spoken the same way, in place of 7's and 11's: does 77's
word come as often without 7 and 11? And their own product's word, 65?
Part two: the ten pairs of 3, 5, 7, 11 and 13 trained the same way; at a seeing, does the trained pair's own
product word come between 0s more often than all nine other products' words? By chance, about one seeing in ten.

python3 -I speaking_7_and_11.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import random, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e17 = ex1["_17_next_existing"]
S, R = "self", "reader"
ROUTES = {(S, 9): R}
MOMENTS = 40000


def word(x, highest_first):
    w = format(x, "b")
    return w if highest_first else w[::-1]


def streams(highest_first, seed, pair=(7, 11)):
    rng = random.Random(seed)
    w7, w11 = word(pair[0], highest_first), word(pair[1], highest_first)
    one, two = "", ""
    turn = 0
    while len(one) < MOMENTS:
        one += (w7 if turn % 2 == 0 else w11) + "0"
        turn += 1
    turn = 0
    while len(two) < MOMENTS:
        two += (w7 if turn % 2 == 0 else w11) + "0" * rng.randint(1, 16)
        turn += 1
    return one[:MOMENTS], two[:MOMENTS]


def speak(highest_first, nothing_for_0, seed=7711, pair=(7, 11)):
    one, two = streams(highest_first, seed, pair)
    society = {S: ([], []), R: ([], [])}                         # opened once, and never again
    seen = {name: [] for name in ("9 + ", "9 - ", "9 other-than", "17 self + ", "17 self - ", "17 reader + ",
                                  "17 reader - ")}
    for d1, d2 in zip(one, two):
        prior = dict(society[S][0])
        if d1 == "1" or not nothing_for_0:
            prior[0] = 1 if d1 == "1" else -1                    # side 1
        arriving = list(society[S][1])
        if d2 == "1" or not nothing_for_0:
            arriving.append((0, 1 if d2 == "1" else -1))         # side 2
        society = e17({S: (list(prior.items()), arriving), R: society[R]}, ROUTES)
        nine = dict(society[R][1]).get(0, 0)
        s8, r8 = dict(society[S][0]).get(0, 0), dict(society[R][0]).get(0, 0)
        for name, v in (("9 + ", nine > 0), ("9 - ", nine < 0), ("9 other-than", nine != 0),
                        ("17 self + ", s8 > 0), ("17 self - ", s8 < 0), ("17 reader + ", r8 > 0),
                        ("17 reader - ", r8 < 0)):
            seen[name].append("1" if v else "0")
    return {name: "".join(ds) for name, ds in seen.items()}


def between_0s(stream, w):
    """The places at which w is, with a 0 before and after it."""
    out, k = [], stream.find("0" + w + "0")
    while k >= 0:
        out.append(k)
        k = stream.find("0" + w + "0", k + 1)
    return out


SEVEN = [format(x, "b") for x in range(64, 128) if x % 2]        # words of seven places, odd
for highest_first in (True, False):
    for nothing_for_0 in (False, True):
        s = speak(highest_first, nothing_for_0)
        w77, w49 = word(77, highest_first), word(49, highest_first)
        control = speak(highest_first, nothing_for_0, pair=(5, 13))
        line = []
        for name, stream in s.items():
            at77 = between_0s(stream, w77)
            come_to = sorted(((len(between_0s(stream, w if highest_first else w[::-1])), w) for w in SEVEN), reverse=True)
            rank = f"{1 + sum(1 for c, w in come_to if c > len(at77))} of 64" if at77 else "none, it does not come"
            others = [len(between_0s(stream, w if highest_first else w[::-1])) for w in SEVEN if int(w, 2) != 77]
            line.append(f"{name.strip()}: 77 {len(at77)} (the earlier 20,000 moments {sum(1 for k in at77 if k < MOMENTS // 2)}, "
                        f"the later {sum(1 for k in at77 if k >= MOMENTS // 2)}), the other odd 7-place words "
                        f"{sum(others) / len(others):.1f} a word, at most {max(others)}; 77's rank {rank}; "
                        f"49 {len(between_0s(stream, w49))}; with 5 and 13 spoken in place of 7 and 11, 77 "
                        f"{len(between_0s(control[name], w77))} and their 65 {len(between_0s(control[name], word(65, highest_first)))}")
        print(f"{'highest' if highest_first else 'lowest'} place at the start, 0 as {'nothing' if nothing_for_0 else '-'}:")
        for x in line:
            print("   " + x)
print(f"\n{MOMENTS} moments a way; 7 = {word(7, True)}, 11 = {word(11, True)}, 77 = {word(77, True)}, 49 = {word(49, True)}")


# part two: the ten pairs, a pair's own product word against the nine others'
import itertools
PRIMES = (3, 5, 7, 11, 13)
PAIRS10 = list(itertools.combinations(PRIMES, 2))
leads = seeings = own_seen = 0
other_leads = 0
for a, b in PAIRS10:
    for highest_first in (True, False):
        for nothing_for_0 in (False, True):
            s2 = speak(highest_first, nothing_for_0, pair=(a, b))
            for name, stream in s2.items():
                come = {x * y: len(between_0s(stream, word(x * y, highest_first))) for x, y in PAIRS10}
                own = come[a * b]
                seeings += 1
                own_seen += own > 0
                leads += own > 0 and all(own > c for n, c in come.items() if n != a * b)
                for k in come:
                    if k != a * b:
                        other_leads += come[k] > 0 and all(come[k] > c for n, c in come.items() if n != k)
print(f"part two: the ten pairs of 3, 5, 7, 11 and 13, {seeings} seeings: the trained pair's own product word comes "
      f"in {own_seen}, and more often than all nine other products' words in {leads}; a product word not trained "
      f"comes more often than all the others in {other_leads / 9:.1f} seeings on the mean")
