import numpy as np, time
t = time.time()
pr = [2, 3, 5, 7, 11, 13, 17, 19, 23]
R = 1
for p in pr: R *= p
alive = np.empty(R, dtype=bool)
worst = (0, None)
for d in list(range(530, 560, 2)) + [600, 700, 800, 840]:
    alive[:] = True
    for p in pr:
        alive[0::p] = False
        alive[d % p::p] = False
    idx = np.flatnonzero(alive)
    gaps = np.diff(idx)
    run = int(max(gaps.max() - 1, idx[0] + R - idx[-1] - 1))
    if run > worst[0]: worst = (run, d)
    print(d, run, run < d - 1, round(time.time() - t, 1), "s", flush=True)
print("worst", worst)
