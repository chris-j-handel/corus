"""v412primes · the between's newborns to living, of the round's living cells: two zeros co-discovering, two discoverings multiplied.

Usage, from the repository's root, under a minute:
  python3 -I incoming/v412primes/instruments/the_between_s_newborns_to_living_two_discoverings_multiplied.py .

Its names: two zeros, 0 and d, the between d. The round of the priors whose me again is at or under the between.
Its living part from both zeros: one in two at 2; at a prior p, p less 1 over p at its line through both zeros, p less 2 over p at its lines through one.
The round's living cells at the between: the living part times the between, and of one zero, the same with p less 1 over p at all priors.
The between's newborns to living: the cells newborn from both, past the priors' root at both sides, over the round's living cells at the between.
One zero's newborns to living: the newborns past the priors' root, and 1, under a number, over the round's living cells of one zero.
Side by side: two spirals of mes and no me across, by the 76th drawing's own check. Python's own modules, and Exhibit ONE's code. It writes no file.
"""
import importlib.util, math, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
said = []
def say(word, line):
    said.append(word); print(f"{word:7} {line}")

N = 2_000_001
s = bytearray([1]) * N; s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]: s[i * i::i] = bytearray(len(range(i * i, N, i)))
buf = bytearray(3 * N)
for q in range(2, N):
    if s[q]: buf[3 * q] = 1
X = int.from_bytes(buf, "little")
Y = (X * X).to_bytes(6 * N, "little")
both = lambda d: int.from_bytes(Y[3 * d: 3 * d + 3], "little")          # cells newborn from both zeros 0 and d, in the between
priors = [p for p in range(3, 1500) if s[p]]
def part(d, one=False):
    r, sh = math.isqrt(d), 0.5
    for p in priors:
        if p > r: break
        sh *= (p - 1) / p if (one or d % p == 0) else (p - 2) / p
    return sh
def past_root(d):
    r = math.isqrt(d)
    return both(d) - 2 * sum(1 for p in [2] + priors if p <= r and s[d - p])

# windows of even betweens, D to twice D
win = {}
for D in (1_000, 10_000, 100_000, 1_000_000):
    rows = [(past_root(d) / (d * part(d)), d, past_root(d), d * part(d)) for d in range(D, 2 * D, 2)]
    least = min(rows, key=lambda z: z[2])
    win[D] = {"lo": min(rows)[:2], "hi": max(rows)[:2], "mean": sum(z[0] for z in rows) / len(rows), "least": least}

# 1 · the round's living cells at the between of a window's least cell grow
leasts = [win[D]["least"] for D in win]
say("is" if all(a[3] < b[3] and a[2] < b[2] for a, b in zip(leasts, leasts[1:])) else "is-not",
    "the round's living cells at the between of a window's least cells newborn from both: "
    + "; ".join(f"at {d:,}, {liv:,.0f}, the cells {c:,}" for k, d, c, liv in leasts) + ": growing, window by window")

# 2 · one zero's newborns to living, falling slowly
pi, at = 0, {}
marks = {1_000, 10_000, 15_000, 100_000, 150_000, 1_000_000, 1_500_000, 2_000_000}
for x in range(N):
    if s[x]: pi += 1
    if x in marks: at[x] = pi
def one_ntl(x):
    r = math.isqrt(x)
    small = sum(1 for p in range(2, r + 1) if s[p])
    return (at[x] - small + 1) / (x * part(x, one=True))
k1 = {x: one_ntl(x) for x in (1_000, 10_000, 100_000, 1_000_000, 2_000_000)}
far = math.exp(0.5772156649015329) / 2
say("is" if all(a > b for a, b in zip(list(k1.values())[1:], list(k1.values())[2:])) and min(k1.values()) > far else "is-not",
    "one zero's newborns to living: " + "; ".join(f"to {x:,}, {v:.3f}" for x, v in k1.items()) + f": falling slowly, above mathematics' far value {far:.4f}")

# 3 · two zeros' newborns to living: its range narrowing, its least never under 0.7
say("is" if all(win[a]["hi"][0] - win[a]["lo"][0] > win[b]["hi"][0] - win[b]["lo"][0] for a, b in zip(list(win)[:-1], list(win)[1:]))
    and min(w["lo"][0] for w in win.values()) > 0.7 else "is-not",
    "two zeros' newborns to living, the even betweens D to twice D: " + "; ".join(
        f"{D:,} to {2 * D:,}, from {w['lo'][0]:.3f} to {w['hi'][0]:.3f}, the mean {w['mean']:.3f}" for D, w in win.items()) + ": its range narrowing")

# 4 · two discoverings multiplied: two zeros' newborns to living about one zero's squared
sq = {D: one_ntl(3 * D // 2) ** 2 for D in (10_000, 100_000, 1_000_000)}
say("is" if all(abs(win[D]["mean"] - sq[D]) < 0.02 for D in sq) else "is-not",
    "two discoverings multiplied: " + "; ".join(f"the betweens {D:,} to {2 * D:,}, two zeros' mean newborns to living {win[D]['mean']:.3f}, one zero's at {3 * D // 2:,} squared {sq[D]:.3f}" for D in sq))

# 5 · side by side in Exhibit ONE's code: two spirals' rounds multiplied at other-than newborns, and not at alike ones
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
rounds = {(a, b): m.the_round(ns, *m.two(a, b, "side by side"))[0] for a, b in ((3, 5), (3, 7), (5, 7), (7, 11), (3, 9), (5, 15))}
say("is" if all(rounds[(a, b)] == 4 * a * b for a, b in ((3, 5), (3, 7), (5, 7), (7, 11))) and rounds[(3, 9)] == 36 and rounds[(5, 15)] == 60 else "is-not",
    "side by side, by Exhibit ONE's code: " + "; ".join(f"{a} and {b}, one round of {r}" for (a, b), r in rounds.items())
    + ": four times the two multiplied at other-than newborns, and at alike lines the larger's own")

print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not")
