# v415 rigor: 450 executings of Exhibit ONE's code as it is beside the Lean of R27.
# python3 -I R27_executings_beside_exhibit_one_v415rigor.py <exhibit_one_code_as_it_is.py> <folder>
# writes <folder>/DiffCheck.lean (import ExhibitOneR27) and <folder>/expect.json; Lean executes DiffCheck.lean
# with the R27 Lean built as ExhibitOneR27, and compare its lines with expect.json, spaces passed over.
import importlib.util, random, sys, json, os
spec = importlib.util.spec_from_file_location("ex1", sys.argv[1])
ex1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex1)
rnd = random.Random(20261203)
os.makedirs(sys.argv[2], exist_ok=True)
def lst(l): return "[" + ", ".join(f"({k}, {v})" for k, v in l) + "]"
lean = ["import ExhibitOneR27", "open ExhibitOne", ""]
expect = []
for i in range(300):
    pk = rnd.sample(range(6), rnd.randint(0, 5))
    prior = [(k, rnd.choice([-1, 1, 0, 2, -3])) for k in pk]
    if rnd.random() < 0.3 and prior:  # a prior with a key twice, as a harness may have it
        prior.append((prior[0][0], rnd.choice([-1, 1])))
    arr = [(rnd.randrange(6), rnd.choice([-2, -1, 0, 1, 2])) for _ in range(rnd.randint(0, 9))]
    out, newp = ex1._1_now_existing(prior, arr)
    lean.append(f"#eval (nowExisting ({lst(prior)} : List (Nat × Int)) ({lst(arr)} : List (Nat × Int)))")
    expect.append(f"({lst(out)}, {lst(newp)})")
for i in range(150):
    selves = list(range(rnd.randint(1, 4)))
    routes = {}
    for s in selves:
        for n in (6, 10, 9):
            if rnd.random() < 0.6: routes[(s, n)] = rnd.choice(selves)
    if rnd.random() < 0.3: routes[(99, 6)] = selves[0]   # a route of no self in the society
    state = {}
    for s in selves:
        pk = rnd.sample(range(5), rnd.randint(0, 4))
        state[s] = ([(k, rnd.choice([-1, 1])) for k in pk], [(rnd.randrange(5), rnd.choice([-1, 0, 1])) for _ in range(rnd.randint(0, 6))])
    res = ex1._17_next_existing(state, routes)
    rl = "[" + ", ".join(f"({s}, {n}, {t})" for (s, n), t in routes.items()) + "]"
    sl = "[" + ", ".join(f"({s}, {lst(p)}, {lst(a)})" for s, (p, a) in state.items()) + "]"
    lean.append(f"#eval (let rs : List (Nat × Nat × Nat) := {rl}; let st : List (Nat × List (Nat × Int) × List (Nat × Int)) := {sl}; "
                f"{selves}.map (fun t => nextExisting {selves} (fun s n => (rs.find? (fun r => r.1 == s && r.2.1 == n)).map (·.2.2)) "
                f"(fun s => ((st.find? (fun x => x.1 == s)).map (·.2)).getD ([], [])) t))")
    expect.append("[" + ", ".join(f"({lst(res[t][0])}, {lst(res[t][1])})" for t in selves) + "]")
open(sys.argv[2] + "/DiffCheck.lean", "w").write("\n".join(lean) + "\n")
json.dump(expect, open(sys.argv[2] + "/expect.json", "w"))
print(len(expect), "cases")
