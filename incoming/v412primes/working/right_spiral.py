import runpy
g = runpy.run_path("new_me_17b.py", run_name="lib4")
step, m, kinds = g["step"], g["m"], g["kinds"]
def setup2(a, b, b_turn):
    soc = {}
    for tag, n in (("A", a), ("B", b)):
        for i in range(1, n + 1):
            soc[(tag, i)] = ([("s", -1 if i == 1 else 1)], [])
    routes = {(("A", i), 9): ("A", i % a + 1) for i in range(1, a + 1)}
    for i in range(1, b + 1):
        routes[(("B", i), 9)] = ("B", i % b + 1) if b_turn == "same" else ("B", (i - 2) % b + 1)
    routes[(("A", 1), 10)] = ("B", 1); routes[(("B", 1), 10)] = ("A", 1)
    return soc, routes
def outcome(a, b, turn, cap=4000):
    soc, routes = setup2(a, b, turn)
    seen, hist, t = {}, [], 0
    while t < cap:
        k = m.key(soc)
        if k in seen: break
        seen[k] = t; hist.append(kinds(soc)); soc = step(soc, routes); t += 1
    period, start = t - seen[k], seen[k] + 1
    loop = hist[seen[k]:]
    all_new = all("same" not in h.values() for h in loop)
    return period, start, all_new
same_ok = opp_two = 0; opp_rows = []
pairs = [(a, b) for a in range(2, 11) for b in range(2, 11) if a != b]
for a, b in pairs:
    s = outcome(a, b, "same"); o = outcome(a, b, "opposite")
    same_ok += (s[0] == 2 and s[1] == 2 * (a + b) - 1 and s[2])
    opp_two += (o[0] == 2 and o[2])
    if len(opp_rows) < 8: opp_rows.append(((a, b), o))
print("both spirals turning the same way: the two at twice the sum less 1, all new:", same_ok, "of", len(pairs))
print("the even spiral turning the other way: the two, all new:", opp_two, "of", len(pairs))
print("the other way, period and from when, at some pairs:", opp_rows)
