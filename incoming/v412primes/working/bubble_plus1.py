import runpy
g = runpy.run_path("new_me_17b.py", run_name="lib6")
step, m = g["step"], g["m"]
def show(a, b, k=6):
    soc, routes = m.two(a, b, "both observing")
    seen, hist, t = {}, [], 0
    while True:
        key = m.key(soc)
        if key in seen: break
        seen[key] = t; hist.append(soc); soc = step(soc, routes); t += 1
    start = seen[key]
    odd_tag = "A" if a % 2 else "B"
    print(f"{a} and {b}: the two from {start+1}; the bubble at ({odd_tag}, 1)")
    for i in range(start - 2, start + k):
        s = hist[i]
        nxt = hist[i + 1] if i + 1 < len(hist) else step(s, routes)
        own = dict(s[(odd_tag, 1)][0])["s"]
        got = s[(odd_tag, 1)][1]
        nxt_own = dict(nxt[(odd_tag, 1)][0])["s"]
        others = {kk: dict(v[0])["s"] for kk, v in s.items()}
        print(f"  now {i+1}: own {own:+d}, received {got}, next own {nxt_own:+d} | all parities sum {sum(others.values()):+d}")
show(3, 8); show(7, 4); show(5, 2)
