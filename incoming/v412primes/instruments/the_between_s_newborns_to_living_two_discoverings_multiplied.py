"""v412primes · the between's newborns from both zeros, all or none at all: what stays of a page whose sentences of parts and
decimals are withdrawn at a partner's word of 29 November. No decimal and no number of things, and no round: now never returns.

Usage, from the repository's root, under a minute:
  python3 -I incoming/v412primes/instruments/the_between_s_newborns_to_living_two_discoverings_multiplied.py .

Its names: two zeros, 0 and d, the between d. A seam: the priors 2 to an opener multiplied. A cell living from both zeros at a
seam: on no line of the seam's priors from either zero. The opener of a between: the largest prior whose me again is at or under
the between. A cell newborn from both zeros: a me-parity from 0 and from d. Side by side: two spirals of mes and no me across, by
the 76th drawing's own check, its functions as they are. Same-existing at N nows on: the mes' parities same-named N nows on.
Python's own modules, and Exhibit ONE's code. It writes no file.
"""
import importlib.util, math, os, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
said = []


def say(word, line):
    said.append(word)
    print(f"{word:7} {line}")


N = 2_000_001
s = bytearray([1]) * N
s[0] = s[1] = 0
for i in range(2, int(N ** 0.5) + 1):
    if s[i]:
        s[i * i::i] = bytearray(len(range(i * i, N, i)))
priors = [p for p in range(2, 60) if s[p]]

# 1 · the seam's living cells from both zeros: its other-thans multiplied, never none at an even between
ok = True
for d in range(6, 401, 2):
    M = 1
    for k in range(1, 6):
        ps = priors[:k]
        M *= ps[-1]
        lived = sum(1 for r in range(M) if all(r % p and (d - r) % p for p in ps))
        want = 1
        for p in ps:
            want *= 1 if p == 2 else (p - 1 if d % p == 0 else p - 2)
        ok &= lived == want > 0
say("is" if ok else "is-not",
    "the seam's living cells from both zeros, at all even betweens 6 to 400 and the seams to the prior 11: one of two at 2; at a prior, "
    "the prior less 1 at its line through both zeros, the prior less 2 at its lines through one; multiplied, never none at an even between")

# 2 · a cell newborn from both zeros, past the opener at both sides, at all even betweens 6 to 2,000,000
past = True
for d in range(6, N, 2):
    c, t = d // 2, 0
    while not (s[c - t] and s[c + t]):
        t += 1
    past &= c - t > math.isqrt(d)
say("is" if past else "is-not",
    "at all even betweens 6 to 2,000,000: a cell newborn from both zeros, past the opener at both sides")

# 3 · side by side in Exhibit ONE's code: same-existing at four times the two multiplied at other-than me-parities, the larger's own at alike lines
p76 = os.path.join(root, "incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py")
spec = importlib.util.spec_from_file_location("the_76th_check", p76)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
nows = {(a, b): m.the_round(ns, *m.two(a, b, "side by side"))[0] for a, b in ((3, 5), (3, 7), (5, 7), (7, 11), (3, 9), (5, 15))}
say("is" if all(nows[(a, b)] == 4 * a * b for a, b in ((3, 5), (3, 7), (5, 7), (7, 11))) and nows[(3, 9)] == 36 and nows[(5, 15)] == 60 else "is-not",
    "side by side, by Exhibit ONE's code: " + "; ".join(f"{a} and {b}, same-existing at {n} nows on" for (a, b), n in nows.items())
    + ": four times the two multiplied at other-than me-parities, and at alike lines the larger's own")

# 4 · the break, said, not executed
print("        the statement at the break: a cell newborn from both zeros at all even betweens at once: is or is not?")
print(f"\n{said.count('is')} is" + (f", {said.count('is-not')} is-not" if "is-not" in said else ""))
