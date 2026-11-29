"""A second hand at #1442, #1446 and #1447, v411illustrating's 81st, 82nd and 83rd drawings: their numbers executed apart.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/a_second_hand_at_1442_1446_and_1447_apart.py . [TWO] [THREE]

v412pvnp's own program. It opens Exhibit ONE's living file and executes its code as it is in the file; it opens no
instrument of v411illustrating, and writes no file. A universe is a spiral of mes along 9; bi-coupled, me 1 of the one
and me 1 of the other along 10, both observing; in a round of three, me 1 of a universe reaches the next's me 1 by its
10 and the prior's by its 6. A moment is one 17-next-existing, from 1, the opening. The two is a round of two moments,
from the moment it opens. TWO, 20 unless given, is the largest of two natural numbers: the drawings have 12, and 13 to
20 are a second hand's further numbers. THREE, 9 unless given, is the largest of three, for the 82nd's next, a
round. It ends in about 90 seconds.
"""
import glob, itertools, math, os, re, sys, time

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
N = int(sys.argv[2]) if len(sys.argv) > 2 else 20
R = int(sys.argv[3]) if len(sys.argv) > 3 else 9
DRAWN = 12
began = time.time()
f = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one", "exec"), ns)
step = ns["_17_next_existing"]


def universe(tag, n, minus_at):
    """A spiral of n mes along 9, one − at its me minus_at and + at all its others."""
    return ({(tag, i): ([("s", -1 if i == minus_at else 1)], []) for i in range(1, n + 1)},
            {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)})


def bi_coupled(p, q, a, b):
    sa, ra = universe("A", p, a)
    sb, rb = universe("B", q, b)
    return {**sa, **sb}, {**ra, **rb, (("A", 1), 10): ("B", 1), (("B", 1), 10): ("A", 1)}


def parities(soc, tag, n):
    return [dict(soc[(tag, i)][0])["s"] for i in range(1, n + 1)]


def alternation(ps):
    """From me 1 along, the mes other-than their prior me, as a number of mes."""
    n = 1
    while n < len(ps) and ps[n] != ps[n - 1]:
        n += 1
    return n


def the_two(soc, routes, cap=5000):
    """The round, the moment it opens, and the moments from the opening to one past the round."""
    seen, states = {}, []
    for m in range(1, cap + 1):
        k = tuple(sorted((key, tuple(sorted(a)), tuple(sorted(b))) for key, (a, b) in soc.items()))
        if k in seen:
            return m - seen[k], seen[k], states
        seen[k] = m
        states.append(soc)
        soc = step(soc, routes)
    return None, None, states


lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


# 1 · the 82nd's part 1: the one me is all-parity, alone
odd_ok, even_ok, two_ok, four_ok = True, True, True, True
for n in range(1, 22):
    for a in range(1, n + 1):
        soc, routes = universe("A", n, a)
        wholes, ones = [], []
        for t in range(8 * n + 8):
            ps = parities(soc, "A", n)
            whole = math.prod(ps)
            alone = [i for i, x in enumerate(ps) if ps.count(x) == 1]
            if n == 2:
                two_ok &= ps[0] != ps[1]
            elif n % 2:
                odd_ok &= len(alone) == 1 and ps[alone[0]] == whole
            else:
                even_ok &= len(alone) == 1 and whole == -1
                ones.append(ps[alone[0]] if len(alone) == 1 else 0)
            wholes.append(whole)
            soc = step(soc, routes)
        if n % 2:
            four_ok &= all(w == (-1, 1, 1, -1)[t % 4] for t, w in enumerate(wholes))
        elif n > 2:
            even_ok &= all(sorted(ones[t:t + 4]) == [-1, -1, 1, 1] for t in range(0, len(ones) - 3, 4))
say("is" if odd_ok and even_ok and two_ok and four_ok else "is-not",
    "The 82nd's 1, alone: spirals of 1 to 21 mes, one − at all their mes in turn, to eight times their number of moments. "
    "At an odd number one me other-than all its others at all moments, its parity the all-parity, and the four −, +, + "
    "and − at all moments, not at the opening four alone. At an even number from 4, one me other-than at all moments, the "
    "all-parity −, and the one me's parity other-than it at two moments of four, all fours from the opening. The 2's two "
    "mes other-than one another at all moments.")

# 2 · bi-coupled: any two natural numbers 1 to N, from all locations
pairs = locations = drawn_pairs = drawn_locations = 0
two_at_all = explained = vertex_said = universes_ok = pair_ok = one_alternation = True
two_even_two_alternations = all_inverting = a_me_s = True
vertex_of_1 = {}
staying, ahead_all = 0, 0                         # the drawn 1 to 12, ahead of the two: mes staying, and all
for p in range(1, N + 1):
    for q in range(p + 1, N + 1):
        pairs += 1
        drawn_pairs += q <= DRAWN
        latest, at_latest = 0, 0
        for a in range(1, p + 1):
            for b in range(1, q + 1):
                locations += 1
                drawn_locations += q <= DRAWN
                r, m, states = the_two(*bi_coupled(p, q, a, b))
                if r != 2:
                    two_at_all = False
                    continue
                at = [(parities(states[t - 1], "A", p), parities(states[t - 1], "B", q)) for t in (m, m + 1)]
                for pa, pb in at:
                    two_at_all &= alternation(pa) == p and alternation(pb) == q and pa[0] != pb[0]
                    universes_ok &= math.prod(pa) == pa[0] ** p * (-1) ** (p // 2) and math.prod(pb) == pb[0] ** q * (-1) ** (q // 2)
                    ahead = [pa + pb] * (p % 2) + [pb + pa] * (q % 2)       # the odd's mes ahead; at two odd, either
                    if ahead:
                        one_alternation &= all(alternation(x) == p + q for x in ahead)
                    else:
                        two_even_two_alternations &= alternation(pa + pb) != p + q and alternation(pb + pa) != p + q
                two_at_all &= at[0][0][0] != at[1][0][0]
                all_inverting &= all(x != y for x, y in zip(at[0][0] + at[0][1], at[1][0] + at[1][1]))
                wholes = [math.prod(pa) * math.prod(pb) for pa, pb in at]
                carriers = [i for i in range(p + q) if all((pa + pb)[i] == w for (pa, pb), w in zip(at, wholes))]
                if (p + q) % 2:
                    pair_ok &= wholes[0] != wholes[1]
                    odd_me, even_me = (0, p) if p % 2 else (p, 0)          # the odd's bi-coupling me and the even's
                    a_me_s &= (odd_me if (p + q) % 4 == 1 else even_me) in carriers
                else:
                    pair_ok &= wholes[0] == wholes[1] == (-1) ** ((p + q) // 2)
                    a_me_s &= not carriers
                ones = [(states[t][("A", 1)][0], states[t][("B", 1)][0]) for t in range(len(states))]
                crossing = next(t + 1 for t, (x, y) in enumerate(ones) if x != y)
                ca, cb = parities(states[crossing - 1], "A", p), parities(states[crossing - 1], "B", q)
                yet = {"A": (p - alternation(ca), alternation(ca), p), "B": (q - alternation(cb), alternation(cb), q)}
                if m == crossing + 1 + 2 * max(y for y, _, _ in yet.values()):
                    for tag, (y, al, n) in yet.items():
                        explained &= all(alternation(parities(states[crossing - 1 + j], tag, n)) == al + j // 2 for j in range(2 * y + 1))
                else:
                    explained = False
                if q <= DRAWN:
                    for t in range(1, m):
                        now, nxt = states[t - 1], states[t]
                        staying += sum(now[key][0] == nxt[key][0] for key in now)
                        ahead_all += len(now)
                if m > latest:
                    latest, at_latest = m, 1
                elif m == latest:
                    at_latest += 1
        if p >= 2:
            vertex_said &= (latest, at_latest) == (4 * p + 2 * q - 3, 1)
        else:
            vertex_of_1[q] = (latest, at_latest)
say("is" if two_at_all and all_inverting else "is-not",
    f"The 81st's two: any two natural numbers 1 to {N}, all {pairs} pairs from all {locations:,} locations, a round of two "
    f"moments; at it all mes of both universes alternate from me 1 along, the bi-coupling mes other-than one another, and "
    f"all mes inverting at all moments, the 83rd's bi-parity at all me-nows. The drawn 1 to {DRAWN}: {drawn_pairs} pairs, {drawn_locations:,} locations.")
say("is" if explained else "is-not",
    f"The 81st's explaining at all {locations:,} locations: the two at the crossing, 1 and twice the most mes yet to "
    f"alternate in a universe, the alternation one me more per two moments from the crossing.")
ones_twice = all(v[0] == 2 * q for q, v in vertex_of_1.items())
say("is" if vertex_said else "is-not",
    f"The 81st's vertex at all pairs from the 2 to {N}: four times the less and twice the larger, less 3, at one location. "
    + (f"The 1's, with the 2 to {N}: twice the larger." if ones_twice else
       f"The 1's, with the 2 to {N}: {', '.join(f'{v[0]}' for v in vertex_of_1.values())}."))
say("is" if universes_ok else "is-not",
    "The 82nd's 3, at the two, the alternation's: an odd universe's all-parity follows its me 1, inverting at all moments; "
    "an even's is given, + at four times a number and − at two more, the 2, the 6 and the 10's −, the 4, the 8 and the "
    "12's +.")
say("found" if pair_ok else "is-not",
    "The pair's all-parity at the two, at the three ways alike: the all-parity of one alternation of the sum of the two "
    "numbers' mes. At an odd sum, one odd and one even, it inverts at all moments; at an even sum, two odd or two even, it "
    "is given, + at sums of four times a number and − at sums two more.")
say("is" if staying == 247_841 and ahead_all == 1_104_137 else "is-not",
    f"The 83rd's me-nows ahead of the two, the drawn 1 to {DRAWN}: {staying:,} of {ahead_all:,} mes staying, their own "
    f"parity next as now, the code's 0, co-parity; at the two none staying, all inverting.")
say("found" if a_me_s else "is-not",
    "At one odd and one even, at the two, the pair's all-parity is a bi-coupling me's parity at all moments: the odd's at "
    "sums one more than four times a number, and the even's, the odd's inverse, at sums three more. At two odd or two "
    "even, no me's parity is the pair's all-parity at all moments.")
say("found" if one_alternation and two_even_two_alternations else "is-not",
    "With an odd universe's mes ahead, from its me 1 along, and the other's from its me 1 along, the mes of both at the "
    "two are one alternation of the sum, at one odd and one even and at two odd; at two even they are two alternations, "
    "with either ahead.")

# 3 · for the 83rd: a round of three, me 1 of a universe reaching the next's me 1 by 10 and the prior's by 6
def a_round(nums, locs):
    soc, routes, tags = {}, {}, [chr(65 + k) for k in range(len(nums))]
    for k, (n, a) in enumerate(zip(nums, locs)):
        s, r = universe(tags[k], n, a)
        soc.update(s); routes.update(r)
        routes[((tags[k], 1), 10)] = (tags[(k + 1) % len(nums)], 1)
        routes[((tags[k], 1), 6)] = (tags[(k - 1) % len(nums)], 1)
    return soc, routes, list(zip(tags, nums))


threes = locations3 = 0
round_two = one_same = odd_sum_inverting = three_even_as_one = two_odd_by_me_1s = True
two_odd = {"other-than": 0, "the same": 0}
for nums in itertools.combinations(range(1, R + 1), 3):
    threes += 1
    for locs in itertools.product(*[range(1, n + 1) for n in nums]):
        locations3 += 1
        soc, routes, tags = a_round(nums, locs)
        r, m, states = the_two(soc, routes)
        if r != 2:
            round_two = False
            continue
        S, odd = sum(nums), [k for k in range(3) if nums[k] % 2]
        wholes = []
        for t in (m, m + 1):
            ps = [parities(states[t - 1], tg, n) for tg, n in tags]
            round_two &= all(alternation(x) == n for x, (_, n) in zip(ps, tags))
            x1 = [x[0] for x in ps]
            one_same &= sum(x1[k] == x1[(k + 1) % 3] for k in range(3)) == 1
            wholes.append(math.prod(math.prod(x) for x in ps))
        if S % 2:
            odd_sum_inverting &= wholes[0] != wholes[1]
        elif not odd:
            three_even_as_one &= wholes[0] == wholes[1] == (-1) ** (S // 2)
        else:
            other = x1[odd[0]] != x1[odd[1]]
            two_odd["other-than" if other else "the same"] += 1
            two_odd_by_me_1s &= wholes[0] == wholes[1] and (wholes[0] == (-1) ** (S // 2)) == other
say("is" if round_two and one_same else "is-not",
    f"For the 82nd's next, a round of three, any three natural numbers 1 to {R}: all {threes} threes from all {locations3:,} "
    f"locations, a round of two moments; at it all mes alternate from me 1 along, and of the three bi-couplings one with "
    f"its two me 1s the same and two with their two other-than, the one by location.")
say("found" if odd_sum_inverting and three_even_as_one and two_odd_by_me_1s else "is-not",
    f"The round's all-parity at the two: at an odd sum it inverts at all moments; at an even sum it is given, at three "
    f"even as one alternation of the sum, and at two odd as one alternation of the sum at the {two_odd['other-than']:,} "
    f"locations of the two odd universes' me 1s other-than, and other-than it at the {two_odd['the same']:,} of them the "
    f"same.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not. {round(time.time() - began)} s.")
