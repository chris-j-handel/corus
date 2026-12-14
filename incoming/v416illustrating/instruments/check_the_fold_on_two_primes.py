#!/usr/bin/env python3
# The fold on two primes, its numbers executed ahead of the drawing.
# Close two primes: the middle (p+q)/2 is at the root, the fold reached at no steps.
# Far two primes: the middle is far above the root; the fourth root of N is the gap scale.
import random, math

def is_prime(n, k=40):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for _ in range(k):
        a = random.randrange(2, n - 1); x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def next_prime(n):
    if n % 2 == 0: n += 1
    while not is_prime(n): n += 2
    return n

def rand_prime(bits):
    while True:
        n = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(n): return n

def is_square(x):
    r = math.isqrt(x); return r * r == x

def run(seed=416):
    random.seed(seed)
    # close two primes
    p = rand_prime(1024); q = next_prime(p + 2)
    N = p * q; m = (p + q)//2; r = (q - p)//2
    assert m*m - r*r == N
    a = math.isqrt(N);  a += (a*a < N)
    steps = 0
    while not is_square(a*a - N):
        a += 1; steps += 1
    close = dict(gap=q - p, Nbits=N.bit_length(), fermat_steps=steps, m_found=(a == m))
    # far two primes
    p2 = rand_prime(1024); q2 = rand_prime(1024)
    if p2 > q2: p2, q2 = q2, p2
    N2 = p2 * q2; m2 = (p2 + q2)//2
    a2 = math.isqrt(N2); a2 += (a2*a2 < N2)
    window = m2 - a2
    far = dict(Nbits=N2.bit_length(), window_bits=window.bit_length(),
               fourth_root_bits=math.isqrt(math.isqrt(N2)).bit_length())
    return close, far

if __name__ == "__main__":
    close, far = run()
    checks = [
        ("close two primes reach the fold at no steps", close["fermat_steps"] == 0),
        ("close two primes land on the middle (p+q)/2",  close["m_found"] is True),
        ("far two primes put the middle far above the root (over 2^900)", far["window_bits"] > 900),
        ("the fourth root of a 2048-bit N is 2^512",      far["fourth_root_bits"] == 512),
    ]
    for name, ok in checks:
        print(("is  " if ok else "is-not  ") + name)
    print("close:", close)
    print("far:  ", far)
    assert all(ok for _, ok in checks), "a check is is-not"
