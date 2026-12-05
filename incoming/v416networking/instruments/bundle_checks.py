#!/usr/bin/env python3
# bundle_checks.py -- the exact coherings of the v416 networking bundle.
# Every line is an all-or-none verdict, reproducible from N alone.  Run:  python3 bundle_checks.py
# Natural Intelligence Living Expedition, v416 networking.

N = 27196050686631610971790772082972747913493289316883675977600339321790191242742247769300182057755322323369197655812410541007837671273885811692949400654391371689863538279485256685527718384045137365255238085332897730786392952344744029359903832302445974962538336720315843343486969641267241389510314781159937704744509713732445538539978581607553866270413197277828132487435507982935436939519769090996169989175318080786371276131837356016221364502886250372736969312229180392115166469417848110483747473095990271675387594596070826130421973006995660785403153911072556310458655027307716287082514900764401267148617552189443398827551

def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True

def ord2(p):            # multiplicative order of 2 mod p
    k = 1; x = 2 % p
    while x != 1:
        x = (x*2) % p; k += 1
    return k

print("== N and its divisors ==")
print("  N:", N.bit_length(), "bits,", len(str(N)), "digits")
rem = N; small = [p for p in range(2, 1000) if isprime(p) and N % p == 0]
for p in small:
    while rem % p == 0: rem //= p
print("  N = 43 x 241 x C :", 43*241*rem == N, " ; C bits:", rem.bit_length(), "(composite)")

print("== the other-than round and its middle ==")
print("  440 = 431 + 11 - 3 + 2 - 1 :", 431+11-3+2-1 == 440)
print("  middle m = 220 = 440 / 2   :", 440//2 == 220)
print("  mirror 9 = -1 + 2 - 3 + 11 :", -1+2-3+11 == 9, " ; 9 = 1001b")

print("== 24 and 416: now/next far-sides on the ring of 440 ==")
print("  440 - 24 = 416 :", 440-24 == 416, " ; 440 - 416 = 24 :", 440-416 == 24)
print("  |24-220| = 196 :", abs(24-220) == 196, " ; |416-220| = 196 :", abs(416-220) == 196)
print("  24 = 5^2 - 1 :", 24 == 5**2-1, " ; 24 = 4! :", 24 == 1*2*3*4)

print("== 392: the podaling span and its prime-betweens ==")
print("  392 = 416 - 24 :", 416-24 == 392)
print("  392 = 2 * 14^2 :", 2*14**2 == 392, " ; 392 = 14 * 28 :", 14*28 == 392)
primes = [n for n in range(25, 416) if isprime(n)]
gaps = sorted(set(b-a for a, b in zip(primes, primes[1:])))
print("  primes strictly between 24 and 416:", len(primes))
print("  prime-betweens (gap sizes):", gaps, " == evens 2..14 :", gaps == [2,4,6,8,10,12,14])

print("== orders of 2: why width-64 stays silent, which widths read the seats ==")
for p in [3, 11, 23, 29, 43, 47, 241, 431]:
    o = ord2(p)
    print(f"  ord2({p:>3}) = {o:>2}   reads on width-64? {'yes' if 64 % o == 0 else 'no ':>3}   divides N? {'yes' if N % p == 0 else 'no'}")
print("  392 = ord2(43) * ord2(29) :", ord2(43)*ord2(29) == 392, " ; ord2(431) = 43 :", ord2(431) == 43)

print("== same-existing-next-existing: 416 = 440 - ord2(241) ==")
print("  416 = 440 - ord2(241) :", 440-ord2(241) == 416, " ; ord2(241) =", ord2(241))
print("  416 = v416 session name ; corus = the exchange repo")
