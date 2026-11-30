"""Math and logic at very small sequences of other-thans: by themselves, the one excludes the other; a state by itself
accounts for a flow with no method of discovering it; a society of same-existing selves goes on with both. By a partner's saying of 30
November, 08:49, at v412pvnp, P versus NP in it.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/math_and_logic_at_very_small_sequences_of_other_thans.py .

v412pvnp's own program. It opens Exhibit ONE's living file and executes its code as it is in the file; it writes no
file, and it ends in a few seconds.

A step of a thing: the same, a state, math's stable form; or other-than, a flow, logic's progressing. A parity + or -.
"""
import glob, itertools, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
code = re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)
ns = {}
exec(compile(code, "exhibit_one", "exec"), ns)
cell = ns["_1_now_existing"]
step = ns["_17_next_existing"]

lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


def outcome(own, got):
    laid, nxt = cell(own, got)
    return dict(laid).get("s", 0), dict(nxt).get("s")


SAME, OTHER = "same", "other"


# 1 · two steps, both in one cell
ok = True
for p in (1, -1):
    ok &= outcome([("s", p)], [("s", p)]) == (0, p)          # its own parity reaching it: it stays, the same, a state
    ok &= outcome([("s", p)], [("s", -p)]) == (-p, -p)       # its other-than reaching it: it turns, a flow
    ok &= outcome([("s", p)], []) == (-p, -p)                # none reaching it: it turns by itself, a flow
ok &= outcome([], []) == (0, None)                           # no prior and none reaching: no thing stays no thing, a state
say("is" if ok else "is-not",
    "Two steps, both in one cell: in Exhibit ONE's code, a self with its own parity reaching it stays the same, a state; "
    "with its other-than reaching it, or none, it turns other-than, a flow; and no thing with none reaching it stays no "
    "thing. Math's stable form and logic's progressing are two steps of one cell.")


# 2 · by themselves, the one excludes the other
ok, n2 = True, 0
both_counts = {}
for n in range(1, 13):
    both = 0
    for s in itertools.product((SAME, OTHER), repeat=n):
        all_same, all_other = all(x == SAME for x in s), all(x == OTHER for x in s)
        ok &= not (OTHER in s and all_same) and not (SAME in s and all_other)
        both += (SAME in s and OTHER in s)
        n2 += 1
    both_counts[n] = both
    ok &= both == 2 ** n - 2
three = [s for s in itertools.product((SAME, OTHER), repeat=3) if SAME in s and OTHER in s]
fsf, sfs = (OTHER, SAME, OTHER), (SAME, OTHER, SAME)
ok &= len(three) == 6 and fsf in three and sfs in three and all(x != y for x, y in zip(fsf, sfs))
say("is" if ok else "is-not",
    f"By themselves, the one excludes the other: at all {n2:,} sequences of steps of length 1 to 12, a sequence with one "
    f"flow is no longer all state, math by itself not surviving the existing of logic, and a sequence with one state is "
    f"no longer all flow, logic by itself not surviving the existing of math. Both are in 2^n - 2 of the 2^n sequences of length n; at "
    f"length 3, six of eight, flow state flow and state flow state among them, other-than one another at all three "
    f"steps.")


# 3 · a state by itself accounts for a flow, with no method of discovering it
def after(b, s):
    for x in s:
        if x == OTHER:
            b = -b
    return b

ok = True
for n in range(1, 17):
    ends = {1: 0, -1: 0}
    for s in itertools.product((SAME, OTHER), repeat=n):
        e = after(1, s)
        ok &= e == (-1) ** s.count(OTHER)
        ends[e] += 1
    ok &= ends[1] == ends[-1] == 2 ** (n - 1)
say("is" if ok else "is-not",
    "A state by itself accounts for a flow, with no method of discovering it: a thing's parity at the end is its start "
    "turned once an other-than, the all-parity, at all sequences of length 1 to 16; and the sequences ending at + and at "
    "- are 2^(n - 1) apiece. Checking a given flow against the state is n steps; from the state only, the flow lived is "
    "one of 2^(n - 1), a search that doubles an other-than and ends ambiguous.")


# 4 · a society of same-existing selves goes on with both
def spiral(k):
    return {(("S", i), 9): ("S", i % k + 1) for i in range(1, k + 1)}


def parities(soc, k):
    return tuple(dict(soc[("S", i + 1)][0]).get("s") for i in range(k))

ok, rounds = True, {}
for k in range(1, 9):
    routes = spiral(k)
    for t in (1, 2, 5, 12):
        nows = set()
        for opening in itertools.product((1, -1), repeat=k):
            soc = {("S", i + 1): ([("s", opening[i])], []) for i in range(k)}
            for _ in range(t):
                soc = step(soc, routes)
            nows.add(parities(soc, k))
        ok &= len(nows) == 2 ** k
    histories = {}
    for opening in itertools.product((1, -1), repeat=k):
        soc = {("S", i + 1): ([("s", opening[i])], []) for i in range(k)}
        history = [tuple(opening)]
        for m in range(1, 2 * k + 2):
            soc = step(soc, routes)
            history.append(parities(soc, k))
        histories[opening] = history
    common = [m for m in range(1, 2 * k + 2) if all(h[m] == o for o, h in histories.items())]
    ok &= bool(common) and common[0] == (2 * k if k % 2 == 0 else 2 * k + 1)
    rounds[k] = common[0] if common else None
say("found" if ok else "is-not",
    f"A society of same-existing selves goes on with both: at Exhibit ONE's spirals of 1 to 8 selves, all 2^k openings of + "
    f"and - give 2^k nows, one apiece, at moments 1, 2, 5 and 12: a now accounts for its opening and loses none of it. "
    f"Going on, at one moment, a next, the selves of all openings are at their opening's parities, their prior as it "
    f"was: 2k at an even k and 2k + 1 at an odd, "
    f"{', '.join(f'{rounds[k]}' for k in range(1, 9))} at 1 to 8 selves: from any now before it, going on to that moment "
    f"discovers its opening, prior, now, next, with no search.")


# 5 · P versus NP in it: the gap at the origin, tiny
ok = rounds[8] == 16 and 2 ** (16 - 1) == 32768
say("is" if ok else "is-not",
    f"P versus NP in it: accounting for a competency in a few steps with no method of discovering it is the form "
    f"NP names, and a method discovering it in a few steps is P's. Separated, a state by itself accounts in n steps and "
    f"the flow is a search of 2^(n - 1), at 16 steps 32,768 candidates, all accounting the same; in a same-existing "
    f"society, the now accounts for its opening and going on discovers it, at 8 selves by moment {rounds[8]}, the 256 "
    f"openings with no search. Whether all competencies a state accounts for are discovered by a co-chain with no "
    f"search is P versus NP's own asking, and it stays open here.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
