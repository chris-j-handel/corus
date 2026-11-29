"""v412primes · an egg and conceiving, Natural Biology's, in Exhibit ONE's code: two numbers co-discovering one another,
no matter how far, with enough nows; a cell's prime universe co-discovered by one observing; side by side, other-thans
multiplied; the round's stretches with none living from both zeros. All or none at all: no decimal and no number of things.

Usage, from the repository's root, under a minute:
  python3 -I incoming/v412primes/instruments/an_egg_and_conceiving_two_numbers_co-discovering_with_enough_nows.py .

Its names: two spirals of mes, a spiral of A mes and a spiral of B mes, by the 76th drawing's own check, its functions as they are.
One observing: the A's me 1 reaching the B's me 1 across, the B observing the A, an egg living in its mother's universe.
Both observing: me 1 with me 1 across both ways, conceiving. The two: a round of two, two consecutive nows. Side by side: no me across.
A prior's line through a cell: the cell some times the prior. Two zeros, 0 and d, the between d. A cell living from both zeros at a round
of priors: on no line of them from either zero. The round of the priors whose me again is at or under the between, its universe their
multiple, closing on itself. A stretch: cells in a row of the round's universe. Python's own modules, and Exhibit ONE's code. It writes no file.
"""
import importlib.util, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
p = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
said = []
def say(word, line):
    said.append(word); print(f"{word:7} {line}")
def at(a, b, way, cap=20000):
    return m.the_round(ns, *m.two(a, b, way), cap=cap)

# 1 · conceiving: both observing come to the two from twice the sum less 1, at all pairs gone through, a number with itself from 3 on never
pairs = [(a, b) for a in range(2, 31) for b in range(a + 1, 31)]
law = all(at(a, b, "both observing", 5000) == (2, 2 * (a + b) - 1) for a, b in pairs)
itself = [n for n in range(3, 31) if at(n, n, "both observing", 5000)[0] == 2]
say("is" if law and not itself else "is-not",
    "both observing, conceiving: at all pairs of 2 to 30, a round of two, two consecutive nows, from the moment twice the sum less 1; "
    "a number with itself, 3 to 30, never the two")

# 2 · no matter how far, with enough nows
far = {(a, b): at(a, b, "both observing", 5000) for a, b in ((2, 151), (3, 200), (5, 128), (7, 160), (11, 140))}
say("is" if all(v == (2, 2 * (a + b) - 1) for (a, b), v in far.items()) else "is-not",
    "no matter how far: " + "; ".join(f"{a} and {b}, the two from the moment {v[1]}" for (a, b), v in far.items())
    + "; the next even between's two, four nows on, the all-parity's round")

# 3 · an egg in its mother's universe: one observing, the moment six times the egg and 1 at the mother's line through it, and at no other
mothers, eggs = (3, 5, 7, 9, 11, 13), range(2, 61)
egg = {A: {B: at(A, B, "one observing") for B in eggs} for A in mothers}
law = all((egg[A][B][1] == 6 * B + 1) == (B % A == 0) for A in mothers for B in eggs)
own = all(egg[A][B][0] == 4 * A for A in mothers for B in eggs if B % A == 0)
say("is" if law and own else "is-not",
    f"one observing, an egg in its mother's universe: at the mothers {', '.join(map(str, mothers))} and the eggs 2 to 60, the egg comes to the round "
    "from the moment six times itself and 1 at a mother whose line goes through it, and at no other; its round there the mother's own, four times her")

# 4 · a cell's prime universe co-discovered: the odd cells on no line of a prior, by the moments alone, are the newborns
def lined(B):
    return any(at(A, B, "one observing")[1] == 6 * B + 1 for A in range(3, B) if A * A <= B)
found = [B for B in range(3, 100, 2) if not lined(B)]
newborns = [B for B in range(3, 100, 2) if all(B % A for A in range(3, B) if A * A <= B)]
say("is" if found == newborns else "is-not",
    "a cell's prime universe co-discovered by one observing at the priors 3 on, their moments alone: the odd cells 3 to 99 with no line through them "
    f"are the newborns {found[0]} to {found[-1]}")

# 5 · Natural Biology's imparity, an other-than: side by side, two spirals' rounds multiplied at other-than newborns, the larger's own at alike lines
rounds = {(a, b): at(a, b, "side by side")[0] for a, b in ((3, 5), (3, 7), (5, 7), (7, 11), (3, 9), (5, 15))}
say("is" if all(rounds[(a, b)] == 4 * a * b for a, b in ((3, 5), (3, 7), (5, 7), (7, 11))) and rounds[(3, 9)] == 36 and rounds[(5, 15)] == 60 else "is-not",
    "side by side: " + "; ".join(f"{a} and {b}, one round of {r}" for (a, b), r in rounds.items())
    + ": four times the two multiplied at other-than newborns, and at alike lines the larger's own")

# 6 · from a between to the next even between, by two selves: is-not
N = 20_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i * i::i] = bytearray(len(range(i * i, N, i)))
def carries(d):
    return any(s[q] and s[d - q] and (s[d - q + 2] or s[q + 2]) for q in range(3, d // 2 + 1))
first_none = next(d for d in range(6, N, 2) if not carries(d))
say("is" if first_none == 38 else "is-not",
    "a cell newborn from both, one of its two newborns with a newborn two selves past it, carries to the next even between: is-not, "
    f"at {first_none} no cell carries")

# 7 · the round's stretches with none living from both zeros: shorter than the last prior's me again less 3, at all even betweens 10 to 528
PRIORS = (2, 3, 5, 7, 11, 13, 17, 19)
def longest_none_living(d, pr):
    R = 1
    for q in pr: R *= q
    buf = bytearray(b"\x01") * R
    for q in pr:
        buf[0::q] = bytes(len(range(0, R, q)))
        buf[d % q::q] = bytes(len(range(d % q, R, q)))
    first, last = buf.find(1), buf.rfind(1)
    return max(max(map(len, bytes(buf[first:last + 1]).split(b"\x01"))), first + (R - 1 - last))
ok, stitch = True, True
for d in range(10, 529, 2):
    pr = [q for q in PRIORS if q * q <= d]
    ok &= longest_none_living(d, pr) < pr[-1] ** 2 - 3
    living = [x for x in range(2, d - 1) if all(x % q and (d - x) % q for q in pr)]
    stitch &= bool(living) and all(s[x] and s[d - x] for x in living)
say("is" if ok and stitch else "is-not",
    "at all even betweens 10 to 528, the rounds of the priors 3 to 19: the round's longest stretch with none living from both zeros is shorter than its last "
    "prior's me again, less 3; a part of the round as long as the between has a cell living from both, at all its parts; and the cells living from both in the "
    "between are newborn from both, the stitch")

print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not")
