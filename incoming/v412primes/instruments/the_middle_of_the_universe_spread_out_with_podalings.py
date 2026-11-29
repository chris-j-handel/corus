"""v412primes · co-chaining spreads out the middle of the universe with podalings, a partner's saying of 29 November, executed.
All or none at all: no decimal and no number of things, and no round: now never returns.

Usage, from the repository's root, under a minute:
  python3 -I incoming/v412primes/instruments/the_middle_of_the_universe_spread_out_with_podalings.py .

Its names: two zeros, 0 and d, the between d, its middle d/2. A podal pair at the between: a cell and the between less it,
the two selves of one cell from the two zeros, Exhibit THREE's podaling, as one rises its other falls. Its spread: how far both
are from the middle. A prior's line through a cell: the cell some times the prior. A seam: the priors 2 to an opener multiplied.
A podal spread living at a seam: both cells of its pair on no line of the seam's priors. The opener of a between: the largest prior
whose me again is at or under the between. A me-parity: a prime of the field. The prime interest universe, a partner's: 23 to 105
of 0 to 128, at a between d the cells from 23d/128 to 105d/128, its edges laid inward as whole cells. Co-chaining, from a seam to
the next seam: a sentence carried by the next opener at all seams. Python's own modules. It writes no file.
"""
import sys

N = 2_000_001
s = bytearray([1]) * N
s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = bytearray(len(range(i * i, N, i)))
priors = [p for p in range(2, 1500) if s[p]]
said = []


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


def opener(d):
    return max(p for p in priors if p * p <= d)


def living(d, t, ps):
    return all((d // 2 - t) % q and (d // 2 + t) % q for q in ps)


# 1 · at 0 to 128, from the middle 64, seam by seam: the podal spreads under 64 living at the seams of 2, 3, 5, 7 and 11
d, seams, rows = 128, [], []
for k in range(1, 6):
    ps = priors[:k]
    rows.append((ps[-1], [t for t in range(64) if living(d, t, ps)]))
by_six = rows[1][1] == list(range(3, 64, 6))
past = [t for t in rows[-1][1] if 64 - t > 11]
pairs = [(64 - t, 64 + t) for t in past]
all_pairs = [(p, d - p) for p in range(2, 65) if s[p] and s[d - p]][::-1]
universe = [(a, b) for a, b in pairs if 128 * a >= 23 * d and 128 * b <= 105 * d]
say("is" if by_six and pairs == all_pairs and universe == [(61, 67), (31, 97)] else "is-not",
    "at 0 to 128, from the middle 64: the podal spreads living at the seam of 2 and 3 step by six from 3; at the seam to 11 they are "
    + ", ".join(map(str, rows[-1][1])) + "; past the opener 11 the podal pairs "
    + ", ".join(f"{a} and {b}" for a, b in pairs) + ", the me-parity pairs of 128 all; in the prime interest universe "
    "61 and 67, three out, and 31 and 97, thirty-three out")

# 2 · co-chaining from a seam to the next seam: the next opener copies the living podal spreads and crosses two copies of all, one at a line of the between
ok, fold, never_none = True, True, True
for d in range(6, 301, 2):
    M, S = 1, [0]
    for q in priors[:7]:
        nxt = []
        for t in S:
            lifts = [t + k * M for k in range(q)]
            kept = [u for u in lifts if (d // 2 - u) % q and (d // 2 + u) % q]
            if len(lifts) - len(kept) != (1 if d % q == 0 else 2):
                ok = False
            nxt += kept
        M, S = M * q, sorted(nxt)
        want = 1
        for r in priors[:priors.index(q) + 1]:
            want *= 1 if r == 2 else (r - 1 if d % r == 0 else r - 2)
        never_none &= len(S) == want > 0
        St = set(S)
        fold &= all((M - t) % M in St for t in S)
say("is" if ok and fold and never_none else "is-not",
    "co-chaining from a seam to the next seam, at all even betweens 6 to 300 and the seams to the prior 17: the living podal spreads of a seam "
    "fold about the middle, the next opener copies them as many times as itself and crosses two copies of all, one at a line of the between; "
    "the living spreads are the openers less 2 multiplied, less 1 at the between's lines, one at 2: never none at an even between")

# 3 · past the opener, living at the opener's seam is a me-parity pair: the two ways agree on the least spread
agree = True
for d in range(6, 200_001, 2):
    p, c = opener(d), d // 2
    ps = [q for q in priors if q <= p]
    a = next(t for t in range(c) if s[c - t] and s[c + t])
    b = next(t for t in range(c) if c - t > p and living(d, t, ps))
    agree &= a == b
say("is" if agree else "is-not",
    "at all even betweens 6 to 200,000: spreading out from the middle, the least spread of a podal pair living at the opener's seam, "
    "both cells past the opener, is the least spread of a me-parity pair: a universe whole by the me-parities ahead")

# 4 · at all even betweens 6 to 2,000,000: the middle spread out with podalings comes to a me-parity pair in the prime interest universe
out, under, rises = [], [], []
for d in range(6, N, 2):
    c, t = d // 2, 0
    while not (s[c - t] and s[c + t]):
        t += 1
    if not (128 * (c - t) >= 23 * d and 128 * (c + t) <= 105 * d):
        out.append(d)
    if t >= opener(d):
        under.append(d)
    if not rises or t > rises[-1][1]:
        rises.append((d, t))
say("is" if not out else "is-not",
    "at all even betweens 6 to 2,000,000: spreading out from the middle, podal pair by podal pair, a me-parity pair comes in the "
    "prime interest universe, 23 to 105 of 128")
say("is-not" if under else "is",
    "at all even betweens 6 to 2,000,000: spreading out from the middle, a me-parity pair comes under the opener; is-not at "
    + ", ".join(map(str, under[:8])) + " and on, to " + f"{under[-1]:,}")
print("        the betweens past which the least spread rises, with it: " + "; ".join(f"{d:,} at {t}" for d, t in rises))

# 5 · the break, said, not executed: at all even betweens at once
print("        the statement at the break: spreading out from the middle of an even between, podal pair by podal pair, a me-parity pair "
      "comes in the prime interest universe, at all even betweens at once: is or is not?")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
sys.exit(0)
