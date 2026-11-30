"""The tiny sequence of other-thans in the living: by Exhibit ONE's code as it is.

A me whose 9-next-co-discovering reaches its own 17-next-existing, a spiral of one, both openings, + and −.
A step of a me: the same, a 0 laid, a stable form's step; or other-than, a parity laid, a progressing step.
A me's pair at a moment: its prior and its now; a pair's step orthogonal to the one before when the sum of their products is 0.

Asked of the executing, all or none, 40 moments:
  the spiral of one: its laid parities a parity and a 0, one and then the other, at all moments;
    its pairs, a pair's step orthogonal to the one before, at all moments;
  a me with no prior and none reaching it: no thing at all moments, no progressing;
  a me with a prior and none reaching it: other-than at all steps, a pair's step the one before reversed, never orthogonal;
  a me opened + and the same me opened −: other-than at all moments, which parity kept.
And by numbers beside, all 64 sequences of + and − six long: a pair's step orthogonal to the one before at all steps
  if and only if its steps alternate, the same and other-than.

    python3 -I incoming/v413lean/instruments/the_tiny_sequence_in_the_living.py .
"""
import re, sys, itertools
from pathlib import Path
root = Path(sys.argv[1])
page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
names = {}; exec(compile(code, str(page), "exec"), names)
step, one = names["_17_next_existing"], names["_1_now_existing"]
S, T = "one sharing", 40

def moments(soc, c):
    H = [soc]
    for _ in range(T): H.append(step(H[-1], c))
    return H

def prior(soc): return soc[0][0][0][1] if soc[0][0] else None
def laid(soc): return dict(one(soc[0][0], soc[0][1])[0]).get(S, 0)
def yes(b): return "is" if b else "is-not"

alternating, orthogonal, histories = True, True, {}
for c0 in (1, -1):
    H = moments({0: ([(S, c0)], [])}, {(0, 9): 0})
    P = [prior(h) for h in H]
    L = [laid(h) for h in H[:-1]]
    histories[c0] = P
    if any((L[t] == 0) == (L[t + 1] == 0) for t in range(len(L) - 1)): alternating = False
    for t in range(2, len(P)):
        a, b = (P[t - 2], P[t - 1]), (P[t - 1], P[t])
        if a[0] * b[0] + a[1] * b[1] != 0: orthogonal = False
print(f"a spiral of one, priors from opening +: {', '.join('+' if v > 0 else '−' for v in histories[1][:9])}, …")
print(f"  its laid, a parity and a 0, one and then the other, at all {T} moments, both openings: {yes(alternating)}")
print(f"  a pair's step orthogonal to the one before, at all moments, both openings: {yes(orthogonal)}")

H = moments({0: ([], [])}, {})
print(f"a me with no prior and none reaching it, no thing at all {T} moments: {yes(all(h[0] == ([], []) for h in H))}")

reversed_all, ever_orthogonal = True, False
for c0 in (1, -1):
    P = [prior(h) for h in moments({0: ([(S, c0)], [])}, {})]
    for t in range(1, len(P)):
        if P[t] != -P[t - 1]: reversed_all = False
    for t in range(2, len(P)):
        a, b = (P[t - 2], P[t - 1]), (P[t - 1], P[t])
        if a[0] * b[0] + a[1] * b[1] == 0: ever_orthogonal = True
print(f"a me with a prior and none reaching it, other-than at all steps: {yes(reversed_all)}; a pair's step ever orthogonal: {yes(ever_orthogonal)}")
print(f"the spiral of one opened + and opened −, other-than at all moments: {yes(all(a == -b for a, b in zip(histories[1], histories[-1])))}")

iff = True; count = 0
for s in itertools.product((1, -1), repeat=6):
    steps = [s[i + 1] == s[i] for i in range(5)]
    alt = all(steps[i] != steps[i + 1] for i in range(4))
    orth = all((s[i] * s[i + 1] + s[i + 1] * s[i + 2]) == 0 for i in range(4))
    if alt != orth: iff = False
    count += orth
print(f"by numbers, all 64 sequences six long: a pair's step orthogonal at all steps if and only if the steps alternate: {yes(iff)}; {count} such sequences")
