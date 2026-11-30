import runpy
g = runpy.run_path("new_me_17b.py", run_name="lib5")
setup, step, m, kinds = g["setup"], g["step"], g["m"], g["kinds"]
def track(a, b, show=False):
    soc, routes = setup(a, b, 1, 1)
    seen, hist, t = {}, [], 0
    while True:
        k = m.key(soc)
        if k in seen: break
        seen[k] = t; hist.append(kinds(soc)); soc = step(soc, routes); t += 1
    start = seen[k]
    zeros = []      # at each now: the mes with nothing shared (a 0 reaching them) or the same at 7 and 15
    for i, h in enumerate(hist):
        zeros.append(sorted((kk, v) for kk, v in h.items() if v != "other-than"))
    if show:
        for i in list(range(0, 8)) + list(range(start - 3, start + 3)):
            print(f"  now {i+1}: {zeros[i]}")
    # the 0s off the bi-coupling mes, before the round: do they move one me a now along a spiral?
    moves = True
    for i in range(1, start):
        prev = {kk for kk, v in zeros[i - 1] if kk[1] != 1}
        cur = {kk for kk, v in zeros[i] if kk[1] != 1}
        n = {"A": a, "B": b}
        for (tag, j) in cur:
            if (tag, (j - 2) % n[tag] + 1) not in prev and (tag, j) not in prev and j != 2:
                moves = False
    settled = {kk for h in hist[start:] for kk, v in h.items() if v != "other-than"}
    return start + 1, sorted(settled), moves
print(track(3, 8, show=True))
for a, b in [(3, 8), (5, 12), (23, 128), (7, 4), (3, 5), (4, 6)]:
    print(a, b, track(a, b))
