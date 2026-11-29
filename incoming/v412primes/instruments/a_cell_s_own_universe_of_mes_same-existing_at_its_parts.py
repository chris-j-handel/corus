"""v412primes · a cell's own universe of mes, resolved by Exhibit ONE's living code: same-existing at its parts, a newborn's and a two's.

Usage, from the repository's root, under a second:
  python3 -I incoming/v412primes/instruments/a_cell_s_own_universe_of_mes_same-existing_at_its_parts.py .

A universe of n mes is v411illustrating's of its 75th drawing: a me's possibling reaches its next me by its 9, the last me's
reaching me 1. Same-existing at N nows on: the state same-named N nows on, now never returning; N the least, the moment dropped. 6 and 10 mes are gone through at all openings;
13 and 15 mes at all openings of an opening's own repeat but its whole, and at 40 of the whole, the same 40 at all executings.
It writes no file.
"""
import glob, itertools, os, random, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one_living", "exec"), ns)


def universe(n, o):
    return {i: ([("s", o[i - 1])], []) for i in range(1, n + 1)}, {(i, 9): i % n + 1 for i in range(1, n + 1)}


def key(soc):
    return tuple((i, tuple(sorted(a)), tuple(sorted(b))) for i, (a, b) in sorted(soc.items()))


def its_round(n, o):
    soc, routes = universe(n, o); seen, m = {}, 0
    while key(soc) not in seen:
        seen[key(soc)] = m; soc = ns["_17_next_existing"](soc, routes); m += 1
    return m - seen[key(soc)]


def repeat(o):
    n = len(o)
    return next(d for d in range(1, n + 1) if n % d == 0 and all(o[i] == o[(i + d) % n] for i in range(n)))


random.seed(29)
rounds = {}
for n, whole in ((6, True), (10, True), (13, False), (15, False)):
    openings = list(itertools.product((1, -1), repeat=n)) if whole else []
    if not whole:
        for d in [d for d in range(1, n + 1) if n % d == 0]:
            blocks = [b for b in itertools.product((1, -1), repeat=d) if repeat(b * (n // d)) == d]
            openings += [b * (n // d) for b in (blocks if len(blocks) <= 40 else random.sample(blocks, 40))]
    rounds[n] = sorted({its_round(n, o) for o in openings})

said = []
def say(word, line):
    said.append(word); print(f"{word:7} {line}")

say("is" if rounds[13] == [4, 52] else "is-not", f"13 mes, a newborn: same-existing at {rounds[13]} nows on, two alone, the four and its own")
say("is" if rounds[15] == [4, 12, 20, 60] else "is-not", f"15 mes, 3 by 5: same-existing at {rounds[15]} nows on, the four, four times both its parts and its own: a two is a torus")
say("found", f"even sizes are same-existing at more spacings: 6 mes {rounds[6]}; 10 mes {rounds[10]}")
print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not; {said.count('found')} are found")
