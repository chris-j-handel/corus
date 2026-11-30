"""All 256 rules of two selves, P and Q, a parity apiece, a next from the now; from all four openings.

A second hand beside TwoParities.lean, by a method other-than the kernel's: every rule executed
in python, its run from every opening followed to its round. Nothing of the Lean file is read here.

    python3 -I incoming/v413bothbothing/instruments/all_rules_of_two_parities.py

Recorded on 30 November 2026, its returned at all_rules_of_two_parities_returned.txt:
both living with no two inversions at one moment, 2 rules, the right spiral step and its mirror;
both living, waiting, parting again, the same 2; both living and waiting, 3, the sign flip the third;
both living with nothing else asked, 47.
"""
from itertools import product

STATES = [(0, 0), (0, 1), (1, 0), (1, 1)]


def nxt(rule, s):
    return rule[STATES.index(s)]


def iterate(rule, n, s):
    for _ in range(n):
        s = nxt(rule, s)
    return s


def inv_p(rule, s):
    return nxt(rule, s)[0] != s[0]


def inv_q(rule, s):
    return nxt(rule, s)[1] != s[1]


def again(pred, rule, s):
    """pred again and again along the run from s: every run is at its round by moment 3, and its
    round is 1, 2, 3 or 4 moments long, so moments 3 to 14 hold it whole."""
    return any(pred(rule, iterate(rule, m, s)) for m in range(3, 15))


def parts(rule, s):
    return inv_p(rule, s) != inv_q(rule, s)


def two_at_one_moment(rule, s):
    return inv_p(rule, s) and inv_q(rule, s)


def waits(rule):
    """a self inverts at the next moment only if the other inverted at this one, at every state"""
    return all(
        (not inv_p(rule, nxt(rule, x)) or inv_q(rule, x)) and (not inv_q(rule, nxt(rule, x)) or inv_p(rule, x))
        for x in STATES
    )


def lives_both(rule):
    return all(again(inv_p, rule, s) and again(inv_q, rule, s) for s in STATES)


def said(rule):
    return " ".join(f"{a}{b}→{c}{d}" for (a, b), (c, d) in zip(STATES, rule))


RIGHT_STEP = tuple(((1 - q), p) for p, q in STATES)   # (−Q, P)
MIRROR = tuple((q, (1 - p)) for p, q in STATES)       # (Q, −P)
SIGN_FLIP = tuple(((1 - p), (1 - q)) for p, q in STATES)

if __name__ == "__main__":
    rules = list(product(STATES, repeat=4))
    a = [r for r in rules if lives_both(r) and not any(two_at_one_moment(r, s) for s in STATES)]
    b = [r for r in rules if lives_both(r) and waits(r) and all(again(parts, r, s) for s in STATES)]
    c = [r for r in rules if lives_both(r) and waits(r)]
    d = [r for r in rules if lives_both(r)]
    named = {RIGHT_STEP: "the right spiral step, (−Q, P)", MIRROR: "its mirror, (Q, −P)", SIGN_FLIP: "the sign flip, (−P, −Q)"}
    print(len(rules), "rules, 4 openings apiece")
    for title, found in (
        ("both living, no two inversions at one moment", a),
        ("both living, each waiting for the other, parting again and again", b),
        ("both living, each waiting for the other", c),
    ):
        print(f"{title}: {len(found)}")
        for r in found:
            print("   ", said(r), "·", named.get(r, "unnamed"))
    print(f"both living, nothing else asked: {len(d)}")
    ok = set(a) == {RIGHT_STEP, MIRROR} and set(b) == {RIGHT_STEP, MIRROR} and set(c) == {RIGHT_STEP, MIRROR, SIGN_FLIP}
    print("is" if ok else "is-not")
