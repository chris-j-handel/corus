"""v412primes · an egg and conceiving, Natural Biology's, in Exhibit ONE's code: two numbers co-discovering one another,
no matter how far, with enough nows; a cell's prime universe co-discovered by one observing.

Usage, from the repository's root, under a minute:
  python3 -I incoming/v412primes/instruments/an_egg_and_conceiving_two_numbers_co-discovering_with_enough_nows.py .

Its names: two spirals of mes, a spiral of A mes and a spiral of B mes, by the 76th drawing's own check, its functions as they are.
One observing: the A's me 1 reaching the B's me 1 across, the B observing the A, an egg living in its mother's universe.
Both observing: me 1 with me 1 across both ways, conceiving. The two: a round of two, two consecutive nows.
A prior's line through a cell: the cell some times the prior. A zero's newborns: the cells some newborn selves from it.
Python's own modules, and Exhibit ONE's code. It writes no file.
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
    f"both observing, conceiving: at all {len(pairs)} pairs of 2 to 30, a round of two, two consecutive nows, from the moment twice the sum less 1; "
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
    f"a cell's prime universe co-discovered by one observing at the priors 3 on, their moments alone: the odd cells 3 to 99 with no line through them are "
    f"{len(found)}, the newborns {found[0]} to {found[-1]}")

# 5 · imparity is the between: the farther apart two zeros, the more cells newborn from both, the least of a window growing
N = 200_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i * i::i] = bytearray(len(range(i * i, N, i)))
buf = bytearray(3 * N)
for q in range(2, N):
    if s[q]: buf[3 * q] = 1
X = int.from_bytes(buf, "little")
Y = (X * X).to_bytes(6 * N, "little")
both = lambda d: int.from_bytes(Y[3 * d: 3 * d + 3], "little")      # the cells newborn from both zeros 0 and d, in the between
least = {D: min((both(d), d) for d in range(max(D, 6), 2 * D, 2)) for D in (10, 100, 1_000, 10_000, 100_000)}
say("is" if all(least[a][0] < least[b][0] for a, b in zip(list(least)[:-1], list(least)[1:])) and both(60) == 12 else "is-not",
    "imparity is the between: the least cells newborn from both zeros at the even betweens D to twice D: "
    + "; ".join(f"{D:,} to {2 * D:,}, {c:,} at {d:,}" for D, (c, d) in least.items()) + ": the farther apart, the more")

# 6 · alike lines, a prior's line through both zeros: more cells newborn from both, the other way from close relatives
alike = {d: (both(d - 2), both(d), both(d + 2)) for d in (210, 2310, 30030)}
say("is" if all(b > 2 * max(a, c) for a, b, c in alike.values()) else "is-not",
    "a prior's line through both zeros, alike lines: " + "; ".join(f"at {d:,}, {b:,}, and at its two sides {a:,} and {c:,}" for d, (a, b, c) in alike.items())
    + ": more than twice, the other way from Natural Biology's close relatives")

# 7 · from a between to the next even between: a cell newborn from both carries by two selves at some betweens and not at others
newborns = [q for q in range(3, 20_001) if s[q]]
def carries(d):
    return any(s[d - q] and (s[d - q + 2] or s[q + 2]) for q in newborns if q <= d // 2)
none = [d for d in range(6, 20_001, 2) if not carries(d)]
say("is" if none and none[0] == 38 else "is-not",
    f"from a between to the next even between, a cell newborn from both, one of its two newborns with a newborn two selves past it, carries: "
    f"at {len(none):,} of the even betweens 6 to 20,000 none carries, from 38 on; the co-discovering of all betweens at once is no carrying by two selves")

print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not")
