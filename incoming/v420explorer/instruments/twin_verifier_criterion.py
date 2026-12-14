#!/usr/bin/env python3
# The twin-verifier criterion, as one executable test. A second hand runs this and finds the same.
#
# v419best-ever set up the five-ring (six-block out-and-back) walk and named the twin primes
# (41,43) and (239,241) as the base-ten verifiers, but left the walk "not yet run".
# This brings the CRITERION home as one executable test: a base-ten pair read off the walk
# is a genuine twin-prime verifier is-or-is-not it is two primes differing by 2.
#
# The 624 test: referenced by the managing but not laid anywhere in the set as an executable
# spec (searched; "624" occurs only as 8,624 locations and as a Fibonacci-loop moment, neither
# this test). So it is NOT run here -- said in one line, not made up.

def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def is_twin_verifier(a, b):
    """is-or-is-not a genuine twin-prime verifier: two primes two apart."""
    return abs(a - b) == 2 and isprime(a) and isprime(b)

if __name__ == "__main__":
    for a, b in [(41, 43), (239, 241), (53, 61), (53, 59)]:
        print(f"({a},{b}) twin-prime verifier: {is_twin_verifier(a, b)}")
    print("\nthe criterion is one executable test; v419's named verifiers (41,43) and (239,241) pass.")
    print("the 624 test is not laid as an executable spec in the set, so it is not run here.")
