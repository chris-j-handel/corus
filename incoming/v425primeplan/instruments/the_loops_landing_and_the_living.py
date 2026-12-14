# v425primeplan · the loops landing on the numbers, and the living as where no loop lands but its own
# usage: python3 -I the_loops_landing_and_the_living.py
# A loop of k lands on k, 2k, 3k, ... A number from 2 on is living when no loop of 2 on lands on it but its own.

def living(n):
    return n > 1 and all(n % d for d in range(2, n))

def loops_landing(n):
    return [k for k in range(2, n + 1) if n % k == 0]

print("the living from 2 to 30, as where no loop lands but its own:",
      [n for n in range(2, 31) if loops_landing(n) == [n]])
print("the loops landing on 6:", loops_landing(6), "| on 7:", loops_landing(7), "| on 25:", loops_landing(25))

# the loops of the living found so far tell the living exactly as far as one less than the next origin
def told_exactly_to(found):
    nxt = next(p for p in range(found[-1] + 1, 10**6) if living(p))
    reach = nxt * nxt - 1
    for n in range(2, reach + 1):
        left = all(n % p for p in found if p != n)
        assert left == living(n) or n in found, n
    return reach, nxt

for found in ([2, 3], [2, 3, 5], [p for p in range(2, 25) if living(p)]):
    reach, nxt = told_exactly_to(found)
    print(f"the loops of {found} tell the living exactly as far as {reach}; the next origin is {nxt} by {nxt} = {nxt*nxt}")

# an origin stands one more than a count of twenty-fours
print("origins and their twenty-fours:", [(p * p, (p * p - 1) // 24) for p in (1, 5, 7, 11, 13, 17, 19, 23, 25)],
      "| each one more than a whole count:", all((p * p - 1) % 24 == 0 for p in (1, 5, 7, 11, 13, 17, 19, 23, 25)))
