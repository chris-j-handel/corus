import time, math
t = time.time()
P = [2, 3, 5, 7, 11, 13, 17, 19]
def longest_dead_run(d, priors):
    R = 1
    for p in priors: R *= p
    buf = bytearray(b"\x01") * R
    for p in priors:
        z = bytes(len(range(0, R, p)))
        buf[0::p] = z
        buf[d % p::p] = bytes(len(range(d % p, R, p)))
    # the round closes on itself: a dead run may wrap from its end to its start
    first = buf.find(1); last = buf.rfind(1)
    inner = max(map(len, bytes(buf[first:last + 1]).split(b"\x01")))
    return max(inner, first + (R - 1 - last)), R
bad = []; worst = {}
for d in range(6, 529, 2):
    pr = [p for p in P if p * p <= d]
    run, R = longest_dead_run(d, pr)
    if run >= d - 1: bad.append(d)
    if pr[-1] not in worst or run > worst[pr[-1]][0]: worst[pr[-1]] = (run, d)
print("not at:", bad, worst, round(time.time() - t, 1), "s")
