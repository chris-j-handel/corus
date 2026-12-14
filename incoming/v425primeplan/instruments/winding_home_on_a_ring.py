# v425primeplan · the criterion comes home: N walked around a ring of k cells, one cell a step, comes home to 0 exactly when the loop of k lands on N
# usage: python3 -I winding_home_on_a_ring.py
# Counting only: no dividing. This is the one executable test, and it is the test the checked file's procedure runs.

def comes_home(N, k):
    cell = 0
    for _ in range(N):
        cell = cell + 1
        if cell == k:
            cell = 0
    return cell == 0

def living_by_winding(N):
    return N > 1 and not any(comes_home(N, k) for k in range(2, N))

BOUND = 400
assert all(comes_home(N, k) == (N % k == 0) for N in range(1, BOUND) for k in range(2, N + 1))
print("N from 1 to", BOUND - 1, ", k from 2 to N: N comes home on the ring of k exactly when k goes into N: holds")
print("the living to 60 by winding alone:", [N for N in range(2, 61) if living_by_winding(N)])
print("35 on the ring of 5 comes home:", comes_home(35, 5), "| 35 on the ring of 7:", comes_home(35, 7), "| 37 on the rings 2 to 36:", any(comes_home(37, k) for k in range(2, 37)))
