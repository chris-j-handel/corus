"""v410primes, 28 November 2026. Whole numbers alone. Executed as: python3 -I <the instrument>, about ten seconds.

Fourteen lines of numbers, and one line broken on purpose. All of the sentences are mathematics' own:
Euler's and Gauss's of a prime's round by multiplying, Lucas's of the number below a prime, Fermat's of two
squares, Kummer's of a carry, Liouville's of odd and even, Bang's of a doubling's loop. A line is or is-not with
the numbers stepped, and proves nothing past the numbers stepped.
"""
from math import gcd, comb

IS_NOTS = 0


def line(name, is_, saying):
    global IS_NOTS
    if not is_:
        IS_NOTS += 1
    print(f"{name:>3}  {'is' if is_ else 'is-not':6}  {saying}")


def sieve(to):
    least = list(range(to + 1))
    for n in range(2, int(to ** 0.5) + 1):
        if least[n] == n:
            for k in range(n * n, to + 1, n):
                if least[k] == k:
                    least[k] = n
    return least


LEAST = sieve(200_000)


def newborn(n):
    return n >= 2 and LEAST[n] == n


def crossing(n):
    """The me-parities crossing a number, a me-parity with the times of crossing."""
    out = {}
    while n > 1:
        r = LEAST[n]
        out[r] = out.get(r, 0) + 1
        n //= r
    return out


def open_cells(n):
    return [x for x in range(1, n) if gcd(x, n) == 1]


def moments(g, n, loop, parts):
    """The moments of a cell's loop of multiplying on a round; loop is a number closing all loops of the round."""
    m = loop
    for r in parts:
        while m % r == 0 and pow(g, m // r, n) == 1:
            m //= r
    return m


def totient(n):
    t = n
    for r in crossing(n):
        t = t // r * (r - 1)
    return t


# 1. A newborn's round is one loop of multiplying, and the loop bi-folded is the podal.
one = True
makers_all = 0
for p in range(3, 2001):
    if not newborn(p):
        continue
    parts = list(crossing(p - 1))
    makers = [g for g in range(1, p) if moments(g, p, p - 1, parts) == p - 1]
    makers_all += len(makers)
    one = one and len(makers) == totient(p - 1) and all(pow(g, (p - 1) // 2, p) == p - 1 for g in makers)
line(1, one, "newborns 3 to 2,000: the open cells of a newborn's round are one loop of multiplying, the loop's moments "
     f"the number below the newborn; at all {makers_all:,} cells making the loop, the loop bi-folded is the podal, "
     "the newborn less the cell")

# 2. The cells of a round closing in two moments.
two = True
for n in range(3, 3001, 2):
    own = sum(1 for x in range(1, n) if x * x % n == 1)
    two = two and own == 2 ** len(crossing(n))
line(2, two, "odd numbers 3 to 3,000: the cells closing in two moments, a cell multiplied by the cell's own being 1, are 2 "
     "with one me-parity crossing the number, 4 with two, 8 with three: a doubling a me-parity")

# 3. One loop or a torus.
three = True
for n in range(3, 1501, 2):
    t = totient(n)
    parts = list(crossing(t))
    a_loop = any(moments(g, n, t, parts) == t for g in open_cells(n))
    three = three and a_loop == (len(crossing(n)) == 1)
line(3, three, "odd numbers 3 to 1,500: the open cells are one loop of multiplying with one me-parity crossing the "
     "number, a newborn or a newborn multiplied by the newborn; with two or more, no cell's loop is all the open cells")

# 4. Two newborns multiplied: four cells close in two moments, and one of the two more alone shows the two.
four = True
pairs = 0
for n in range(15, 5001, 2):
    c = crossing(n)
    if len(c) != 2 or any(v != 1 for v in c.values()):
        continue
    a, b = sorted(c)
    own = [x for x in range(1, n) if x * x % n == 1]
    alone = [x for x in own if x not in (1, n - 1)]
    pairs += 1
    four = four and len(own) == 4 and len(alone) == 2 and alone[0] + alone[1] == n \
        and alone[0] * alone[1] % n == n - 1 \
        and all({x % a, x % b} == {1, a - 1} or {x % a, x % b} == {1, b - 1} for x in alone) \
        and all(sorted((gcd(x - 1, n), gcd(x + 1, n))) == [a, b] for x in alone)
line(4, four, f"two odd newborns multiplied, {pairs:,} numbers to 5,000: the cells closing in two moments are 4: 1, the podal "
     "of 1, and two more, 1 on one newborn's round and the podal of 1 on the other's; the two multiplied are the "
     "podal of 1; and one of the two alone, with 1 added or 1 less, shows the two newborns")

# 5. Lucas: a newborn is known by the me-parities crossing the number below.
five = True
for n in range(3, 2001):
    parts = list(crossing(n - 1))
    known = any(pow(g, n - 1, n) == 1 and all(pow(g, (n - 1) // r, n) != 1 for r in parts) for g in range(2, n))
    five = five and known == newborn(n)
line(5, five, "numbers 3 to 2,000: a newborn, and no other number, is with a cell closing a loop in the moments of the "
     "number below and closing no loop with a me-parity crossing the number below divided out")

# 6. The +1 gap at now, and at the living bi-coupling.
six_a = all((p - 1) * (p + 1) + 1 == p * p and (p <= 3 or (p - 1) * (p + 1) % 24 == 0)
            for p in range(2, 200_001) if newborn(p))
line(6, six_a, "newborns to 200,000: now, a newborn by the newborn, is 1 past the number below by the number above; "
     "past 3 the number below by the number above is a number of 24s")
odd = [p for p in range(3, 200_001) if newborn(p)]
six_b = True
two_apart = 0
for p, q in zip(odd, odd[1:]):
    h, m = (q - p) // 2, (p + q) // 2
    six_b = six_b and p * q + h * h == m * m and p * q < m * m < q * q
    if q - p == 2:
        two_apart += 1
        six_b = six_b and m * m == p * q + 1 and (p + 1) ** 2 == m * m and (p + 2) ** 2 == q * q
line(7, six_b, "a newborn and the next, to 200,000: the living bi-coupling, with the between bi-folded by the between "
     "bi-folded added, is the centre by the centre, a number between the living bi-coupling and next; at the "
     f"{two_apart:,} with the two 2 apart, the centre by the centre is 1 past the living bi-coupling and is the one "
     "square between now and next")

# 7. A right spiral step on a newborn's round.
seven = True
for p in range(3, 20_001):
    if not newborn(p):
        continue
    step = any(j * j % p == p - 1 for j in range(1, p))
    squares = any(int((p - a * a) ** 0.5) ** 2 == p - a * a for a in range(1, int(p ** 0.5) + 1))
    seven = seven and step == (p % 4 == 1) and squares == (p % 4 == 1)
line(8, seven, "newborns 3 to 20,000: a cell multiplied by the cell's own being the podal of 1, a right spiral step of four "
     "moments, is on the round of a newborn 1 more than a number of fours and on no round of a newborn 3 more; "
     "the newborns 1 more are two squares added, a point and the point's mirror multiplied, and the newborns 3 "
     "more are not")


# 8. Adding's carry is multiplying, at a newborn's round.
def carries(a, b, p):
    c = k = 0
    while a or b or c:
        c = 1 if a % p + b % p + c >= p else 0
        k += c
        a //= p
        b //= p
    return k


def times(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


small = [p for p in range(2, 48) if newborn(p)]
eight = all(times(comb(a + b, a), p) == carries(a, b, p) for p in small for a in range(0, 151) for b in range(0, 151))
line(9, eight, "newborns 2 to 47, two numbers of 0 to 150: the newborn crosses the triangle's cell of the two a time "
     "a carry of the two added in the newborn's round")
nine = True
for n in range(2, 3001):
    built = comb(2 * n, n)
    for p in range(3, 2 * n + 1):
        if not newborn(p):
            continue
        if p > n:
            nine = nine and carries(n, n, p) == 1 and times(built, p) == 1
        elif 3 * p > 2 * n:
            nine = nine and carries(n, n, p) == 0 and built % p != 0
line(10, nine, "numbers 2 to 3,000, row 30's built number: a newborn past the number, to the number doubled, is one "
     "carry of the number added to the number and crosses the built number one time; an odd newborn to the number, "
     "with 3 of the newborn past the number doubled, is no carry and does not cross")

# 9. The dividers added, an inverting a me-parity crossing.
TO = 100_000
flip = [1] * (TO + 1)
for n in range(2, TO + 1):
    flip[n] = -flip[n // LEAST[n]]
added = [0] * (TO + 1)
for d in range(1, TO + 1):
    for k in range(d, TO + 1, d):
        added[k] += flip[d]
ten = all(added[n] == (1 if int(n ** 0.5) ** 2 == n else 0) for n in range(1, TO + 1))
line(11, ten, "numbers 1 to 100,000, an inverting a me-parity crossing, + and then −: a number's dividers added are 1 at a "
     "square and 0 at all other numbers")

# 10. The seventeen.
makers = [g for g in range(1, 17) if moments(g, 17, 16, [2]) == 16]
eleven = makers == [3, 5, 6, 7, 10, 11, 12, 14] \
    and all(pow(g, 8, 17) * n % 17 == 17 - n for g in makers for n in range(1, 17)) \
    and all(pow(g, 16, 17) == 1 for g in makers) and crossing(16) == {2: 4}
line(12, eleven, "17: the round's 16 open cells are one loop of multiplying, 3 making the loop; 8 moments on the loop "
     "is 17 less, the podal, at all 16 cells; 16 moments on is a next 1; and 16 is four bi-foldings and no more")

# 11. A round with 1 added: one, one, one, one, two.
rounds = [(6, [7]), (30, [31]), (210, [211]), (2310, [2311]), (30030, [59, 509])]
twelve = all(sorted(r for r, k in crossing(n + 1).items() for _ in range(k)) == parts for n, parts in rounds)
line(13, twelve, "a round with 1 added: 7, 31, 211 and 2,311 are newborns, a newborn's loop the round below; 30,031 is "
     "59 by 509, two multiplied")

# 12. A newborn 1 past a number of a centre's, by a loop of the centre's moments.
def parts_of(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def loop_of(g, p):
    x, k = g % p, 1
    while x != 1:
        x, k = x * g % p, k + 1
    return k


fourteen = True
least_found = {}
for n in range(2, 61):
    g = 3 if n == 6 else 2
    new = [p for p in sorted(set(parts_of(g ** n - 1))) if loop_of(g, p) == n]
    fourteen = fourteen and len(new) >= 1 and all(p % n == 1 for p in new)
    least_found[n] = new[0] if new else None
line(14, fourteen, "centres 2 to 60: a doubling's loop is of the centre's moments at a newborn, and all such newborns "
     f"are 1 past a number of the centre's: 30 at {least_found[30]}, 17 at {least_found[17]:,}, 60 at "
     f"{least_found[60]}; at 6 no doubling's loop is of 6 moments, and a tripling's is, at {least_found[6]}")

# Broken on purpose: Lucas's sentence with the second part away.
broken = all(newborn(n) == all(pow(g, n - 1, n) == 1 for g in open_cells(n)) for n in range(3, 601))
print(f"  M  {'is' if broken else 'is-not':6}  broken on purpose: a number with all open cells closing in the moments "
      "of the number below is a newborn, 3 to 600; at 561, 3 by 11 by 17, all 320 open cells close in 560 moments")

print(f"\nis-nots: {IS_NOTS}, and the line broken on purpose says {'is' if broken else 'is-not'}")
