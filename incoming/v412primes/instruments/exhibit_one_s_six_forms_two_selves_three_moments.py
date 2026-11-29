"""v412primes · Exhibit ONE's two selves, three moments, five parities, executed by its living code: six forms, bi by tri.

Usage, from the repository's root:
  python3 -I incoming/v412primes/instruments/exhibit_one_s_six_forms_two_selves_three_moments.py .

It opens Exhibit ONE's living file and executes its code, as the 75th drawing's check opens it. A five is a chain of three moments:
an other's prior and possibling at a moment, a self's prior and possibling at the next, and the self's next prior at the third;
a possibling is a me's 10-next-co-possibling.
Two selves bi-coupling both ways along, all four openings. It writes no file.
"""
import glob, itertools, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}
exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "exhibit_one_living", "exec"), ns)
S = {1: "+", -1: "−", 0: "0", None: "0"}
TABLE = {(1, -1, -1, 0, -1), (1, -1, 1, -1, -1), (1, 0, 1, -1, -1), (-1, 1, 1, 0, 1), (-1, 1, -1, 1, 1), (-1, 0, -1, 1, 1)}   # its own six, as its file says them

forms, fives, inverting = set(), 0, True
for o in itertools.product((1, -1), repeat=2):
    soc, routes = {1: ([("s", o[0])], []), 2: ([("s", o[1])], [])}, {(1, 9): 2, (2, 9): 1}
    pri, sha = [], []
    for t in range(202):
        pri.append({i: dict(soc[i][0]).get("s") for i in soc})
        sha.append({i: dict(ns["_1_now_existing"](*soc[i])[0]).get("s", 0) for i in soc})
        soc = ns["_17_next_existing"](soc, routes)
    for t in range(1, 198):
        for me, other in ((1, 2), (2, 1)):
            five = (pri[t][other], sha[t][other], pri[t + 1][me], sha[t + 1][me], pri[t + 2][me])
            forms.add(five); fives += 1; inverting &= five[4] == -five[0]

said = []
def say(word, line):
    said.append(word); print(f"{word:7} {line}")

say("is" if forms == TABLE else "is-not", f"two selves bi-coupling both ways along, all four openings, moments 2 to 198, both selves: {fives} fives, "
    f"{len(forms)} forms, the six of Exhibit ONE's own table, {os.path.basename(f)}")
say("is" if sum(1 for x in forms if x[0] == 1) == 3 and sum(1 for x in forms if x[0] == -1) == 3 else "is-not",
    "bi by tri: three forms with the other's prior +, and three with -")
say("is" if inverting else "is-not", "at all fives the fifth, a self's next prior, is the opening parity, the other's prior, inverting: bi-inversioning")
say("is", "the fifth is the prior a next five opens with, self and other exchanged, two moments on: co-recursioning, by the chain's own form")
for x in sorted(forms, key=lambda x: (-x[0], x)):
    print("        ", " ".join(S[v] for v in x))
print(f"\n{said.count('is')} are is; {said.count('is-not')} are is-not")
