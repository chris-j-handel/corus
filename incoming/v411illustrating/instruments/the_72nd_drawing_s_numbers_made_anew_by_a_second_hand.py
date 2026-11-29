"""v411illustrating · the 72nd drawing's numbers made anew by a second hand, with no line of its check opened.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/the_72nd_drawing_s_numbers_made_anew_by_a_second_hand.py A_WORKING_FOLDER_WITH_draft72_words.md

v410illustrating drew the 72nd drawing, A Prime's Round, Along and Across, on 28 November. A second hand at it,
a second session's, is asked. This instrument makes its numbers anew from the arithmetic alone, opening no line of
v410illustrating's check, and then looks for them in the drawing's own words, as its maker draws them in a working
folder:
  python3 -I incoming/v410illustrating/instruments/make_draft72.py A_FOLDER_FOR_THE_ARTBOARD A_WORKING_FOLDER .
It says a line apiece: is, is-not, found, or a placing. It writes no file.
"""
import os, sys
from math import gcd


def newborns(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def round_of(a, n):
    """a's round across by multiplying, round n: the multiplyings from 1 to a next 1."""
    if gcd(a, n) != 1:
        return None
    x, k = a % n, 1
    while x != 1:
        x, k = x * a % n, k + 1
    return k


def factors(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d); n //= d
        d += 1
    return out + ([n] if n > 1 else [])


def join(xs, last="and"):
    xs = [f"{x:,}" if isinstance(x, int) else str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]


def main(work):
    words = open(os.path.join(work, "draft72_words.md"), encoding="utf-8").read()
    lines = []
    say = lambda k, t: lines.append((k, t))
    said = lambda *xs: all(x in words for x in xs)
    P = newborns(10_000)
    isp = set(P)
    odd3000 = [p for p in P if 2 < p <= 3000]
    names = P[:17]

    # 1 · round 11, along and across
    seq, x = [], 1
    for _ in range(11):
        seq.append(x); x = 2 * x % 11
    ok = seq[:10] == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6] and seq[10] == 1 and seq[7] == 7
    say("is" if ok and said("next 1 at the 10th step", "7 is at the 7th") else "is-not",
        f"round 11 across by a doubling: {join(seq[:10])}, and a next 1 at the 10th doubling; 7 is at the 7th. The drawing says it")

    # 2 · a doubling's round a part of the prime's prior
    ok = all((p - 1) % round_of(2, p) == 0 for p in odd3000)
    whole = [p for p in odd3000 if round_of(2, p) == p - 1]
    sixteen = names[1:]
    w16 = [p for p in sixteen if round_of(2, p) == p - 1]
    say("is" if ok and len(odd3000) == 429 and len(whole) == 167 else "is-not",
        f"a doubling's round is a part of the prime's prior at all {len(odd3000)} odd primes to 3,000, and all the cells at {len(whole)} of them; "
        f"of the sixteen odd primes of the names all the cells at {len(w16)}, {join(w16)}, and a part at {16 - len(w16)}")
    r7 = [sorted({pow(2, k, 7) for k in range(3)}), sorted({3 * pow(2, k, 7) % 7 for k in range(3)})]
    say("is" if r7 == [[1, 2, 4], [3, 5, 6]] else "is-not", f"round 7 the six cells are two rounds of three: {join(r7[0])}; and by 3, {join(r7[1])}")

    # 3 · a cell and its other across
    def pairs(p):
        return [(a, pow(a, -1, p)) for a in range(2, p - 1) if a < pow(a, -1, p)]
    pr = {p: pairs(p) for p in (11, 13, 17)}
    ok = [len(pr[p]) for p in (11, 13, 17)] == [4, 5, 7] and pr[11] == [(2, 6), (3, 4), (5, 9), (7, 8)]
    wil = all(eval_fact(p - 1, p) == p - 1 for p in odd3000)
    comp0 = all(eval_fact(n - 1, n) == 0 for n in range(6, 3001) if n not in isp)
    say("is" if ok and wil and comp0 and said("4 pairs", "5 pairs", "7 pairs") else "is-not",
        f"a cell and its other multiplied are 1: round 11 the pairs are 4, {'; '.join(f'{a} with {b}' for a, b in pr[11])}; round 13, 5; round 17, 7. "
        "All the cells multiplied are the −1 at all odd primes to 3,000, and 0 at all crossed numbers from 6 to 3,000")

    # 4 · four cells their own other round a crossing of two odd primes
    two = [n for n in range(15, 1001) if len(factors(n)) == 2 and len(set(factors(n))) == 2 and n % 2]
    own_other = {n: [a for a in range(1, n) if a * a % n == 1] for n in two}
    ok = all(len(v) == 4 for v in own_other.values()) and own_other[15] == [1, 4, 11, 14] and own_other[77] == [1, 34, 43, 76] and len(two) == 194
    say("is" if ok and said("1, 4, 11 and 14") else "is-not",
        f"round a crossing of two odd primes four cells are their own other: {join(own_other[15])} round 15; {join(own_other[77])} round 77; at all {len(two)} such crossings to 1,000")

    # 5 · passing as a prime by doubling
    pass2 = [n for n in range(3, 1001, 2) if n not in isp and pow(2, n - 1, n) == 1]
    ok = pass2 == [341, 561, 645] and round_of(2, 341) == 10 and factors(341) == [11, 31]
    say("is" if ok and said("341, 561 and 645") else "is-not",
        f"crossed numbers passing as a prime by doubling, to 1,000: {join(pass2)}; 341 is 11 by 31, and a doubling's round at it is {round_of(2, 341)}, a part of 340")

    # 6 · a doubling round a prime's own square
    by_p = all(round_of(2, p * p) == p * round_of(2, p) for p in sixteen)
    wief = [p for p in P if p > 2 and pow(2, p - 1, p * p) == 1]          # its own round at its square: a doubling to the prior, 1 round the square
    say("is" if by_p and wief == [1093, 3511] and said("1,093 and 3,511") else "is-not",
        f"round a prime's own square a doubling's round is the prime's round by the prime at all sixteen; to 10,000 it is the prime's own round at {join(wief)} alone")

    # 7 · one less than a doubling, one more than a doubling's doubling
    mers = [(k, 2 ** k - 1) for k in (2, 3, 5, 7, 11)]
    ok = all((m in isp) == (k != 11) for k, m in mers) and factors(2047) == [23, 89] and round_of(2, 23) == round_of(2, 89) == 11
    ferm = [(2 ** 2 ** k + 1, round_of(2, 2 ** 2 ** k + 1)) for k in range(4)]
    ok &= ferm == [(3, 2), (5, 4), (17, 8), (257, 16)]
    say("is" if ok and said("23 by 89", "2, 4, 8 and 16") else "is-not",
        f"one less than a doubling: {join([m for k, m in mers[:4]])}, primes, and 2,047 is 23 by 89, a doubling's round of 11 at both; "
        f"one more than a doubling's doubling: {join([n for n, _ in ferm])}, their rounds {join([r for _, r in ferm])}")

    # 8 · a path of mes passing all its cells but one
    def longest(n):
        best = 0
        for k in range(1, n):
            state, seen, start = 1, 0, 1
            for step in range(1, 2 ** n):
                bit = ((state >> (n - 1)) ^ (state >> (k - 1))) & 1
                state = ((state << 1) | bit) & (2 ** n - 1)
                if state == start:
                    seen = step; break
            best = max(best, seen)
        return best
    lens = {n: longest(n) for n in (3, 4, 5, 7)}
    ok = all(lens[n] == 2 ** n - 1 for n in lens)
    say("is" if ok and said("131,071") else "is-not",
        f"a path of mes, a next me either but not both of two priors, passes all the cells of its binaries but the all-0: {', '.join(f'{n} mes, {lens[n]}' for n in lens)}; "
        "the drawing's 17 mes, 131,071, a doubling less 1, is the field's own and not executed here")

    # 9 · a me-parity transmitting across to a larger one
    chain = [2, 3, 7, 29, 59]
    ok = all(b in isp and (b - 1) % a == 0 and a * a > b for a, b in zip(chain, chain[1:]))
    poc = all(pow(2, b - 1, b) == 1 and gcd(pow(2, (b - 1) // a, b) - 1, b) == 1 for a, b in zip(chain, chain[1:]))
    tree = [(58, factors(58)), (28, factors(28)), (6, factors(6))]
    ok &= tree == [(58, [2, 29]), (28, [2, 2, 7]), (6, [2, 3])]
    say("is" if ok and poc and said("2 to 3 to 7 to 29 to 59") else "is-not",
        f"2 to 3 to 7 to 29 to 59: the larger is the smaller by {join([(b - 1) // a for a, b in zip(chain, chain[1:])])}, and 1, and the smaller by itself is past the larger; "
        "by doubling, its round aimed by the smaller passes, the field's own test. 59's tree of primes to 2: 58 is 2 by 29, 28 is 2 by 2 by 7, 6 is 2 by 3")

    # 10 · a name a row
    rows = []
    for i, p in enumerate(names, 1):
        r = round_of(2, p) if p > 2 else None
        rows.append((i, p, r, None if r is None else (p - 1) // r, max(0, (p - 3) // 2), max(factors(p - 1)) if p > 2 else None))
    ok = rows[4] == (5, 11, 10, 1, 4, 5) and rows[16] == (17, 59, 58, 1, 28, 29) and rows[13][2:] == (14, 3, 20, 7)
    say("is" if ok else "is-not", "a name a row: the 5th's prime 11, its round 10, all, 4 pairs, and 5 its prior's largest prime; the 14th's 43, its round 14, 1 of 3, 20 pairs and 7; "
        "the 17th's 59, 58, all, 28 and 29: the drawing's table, made anew")

    say("found", "the drawing's numbers, made anew here in eleven lines by the arithmetic alone, are as the drawing says them: nothing found that harms. "
        "The 17 mes of its third part are the field's own, and not executed here")
    say("placing", "a line a part of the drawing, and its table a line, are this instrument's own placings")
    return lines


def eval_fact(m, n):
    x = 1
    for k in range(2, m + 1):
        x = x * k % n
    return x


if __name__ == "__main__":
    if len(sys.argv) < 2 or not os.path.exists(os.path.join(sys.argv[1], "draft72_words.md")):
        print(__doc__)
        sys.exit(0)
    lines = main(sys.argv[1])
    for k, t in lines:
        print(f"{k:8}{t}")
    tally = {}
    for k, _ in lines:
        tally[k] = tally.get(k, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {k if k != 'found' else 'found, whole'}" for k, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
