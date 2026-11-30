import numpy as np, math, time
t = time.time()
P = [2, 3, 5, 7, 11, 13, 17, 19, 23]
def longest_dead_run(d, priors):
    R = 1
    for p in priors: R *= p
    alive = np.ones(R, dtype=bool)
    for p in priors:
        alive[0::p] = False
        alive[d % p::p] = False
    # longest run of cells not living from both zeros, around the round's universe (it closes on itself)
    idx = np.flatnonzero(alive)
    gaps = np.diff(np.concatenate([idx, [idx[0] + R]])) - 1
    return int(gaps.max()), R
res = {}
for d in range(6, 529, 2):
    pr = [p for p in P if p * p <= d]
    run, R = longest_dead_run(d, pr)
    res[d] = (run, R, run < d - 1)
bad = [d for d, (run, R, ok) in res.items() if not ok]
print("even betweens 6..528: every part of the round as long as the between less 1 holds a living cell; not at:", bad[:20], round(time.time() - t, 1), "s")
for d in (48, 50, 120, 168, 170, 288, 290, 360, 362, 528):
    print(d, res[d])
