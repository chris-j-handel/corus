# Exhibit ONE's two selves, three moments, five parities, executed by its living code: the five as a chain of three moments,
# an other's prior and sharing at a moment, a self's prior and sharing at the next, the self's next prior at the third. Writes no file.
import glob, itertools, os, re, sys
root = sys.argv[1]
f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
ns = {}; exec(compile(re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1), "ex1", "exec"), ns)
S = {1: "+", -1: "−", 0: "0", None: "0"}
table = {(1,-1,-1,0,-1), (1,-1,1,-1,-1), (1,0,1,-1,-1), (-1,1,1,0,1), (-1,1,-1,1,1), (-1,0,-1,1,1)}   # Exhibit ONE's own six, as its file has them
forms, n, inv = set(), 0, True
for o in itertools.product((1, -1), repeat=2):
    soc = {1: ([("s", o[0])], []), 2: ([("s", o[1])], [])}; routes = {(1, 9): 2, (2, 9): 1}
    pri, sha = [], []
    for t in range(202):
        pri.append({i: dict(soc[i][0]).get("s") for i in soc})
        sha.append({i: dict(ns["_1_now_existing"](*soc[i])[0]).get("s", 0) for i in soc})
        soc = ns["_17_next_existing"](soc, routes)
    for t in range(1, 198):
        for self_, other in ((1, 2), (2, 1)):
            five = (pri[t][other], sha[t][other], pri[t+1][self_], sha[t+1][self_], pri[t+2][self_])
            forms.add(five); n += 1; inv &= five[4] == -five[0]
print("is" if forms == table and inv else "is-not", f"two selves bi-coupling both ways along, all 4 openings, moments 2 to 198, both selves: {n} fives, {len(forms)} forms,",
      "the table's own six" if forms == table else "not the table's six", "; the fifth, a self's next prior, the first, an other's prior, inverting:", "at all" if inv else "not at all")
for fm in sorted(forms, key=lambda x: (-x[0], x)): print("   ", " ".join(S[v] for v in fm), "  bi:", S[fm[0]], " the fifth:", S[fm[4]])
