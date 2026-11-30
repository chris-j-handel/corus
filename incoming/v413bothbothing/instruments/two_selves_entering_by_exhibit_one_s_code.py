"""Two selves bi-coupled along both ways, by Exhibit ONE's code as it is in its living file,
no line altered: every way of entering.

A way of entering is a repeating word over A, B and AB: A enters, B enters, or both enter with one
moment. A self entering is the code's 1-now-existing with its prior and the parity the other last
passed, or nothing. Gone through: all 196 repeating words of 1 to 6 letters, at every phase, from
all four openings. Asked of a run: does A invert again and again, does B, and does their relation,
alike or opposite, invert again and again.

    python3 -I incoming/v413bothbothing/instruments/two_selves_entering_by_exhibit_one_s_code.py .

Recorded on 30 November 2026, its returned at two_selves_entering_by_exhibit_one_s_code_returned.txt:
with one moment always, AB, the relation same-existing from all four openings; one and then the
other, A·B, the relation inverting with every inversion; of 196 ways, 154 keep both selves and
their relation living, A·B among them, and the one way keeping both selves living with their
relation still is AB.
"""
import re
import sys
from itertools import product
from pathlib import Path

S = "one sharing"


def the_code(root):
    page = next(Path(root).glob("Exhibit_ONE_Natural_Resolver_*.md"))
    code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
    names = {}
    exec(compile(code, str(page), "exec"), names)
    return names, page.name


def run(enter_one, word, pa, pb, rounds=40):
    """Who inverts at each entering, and whether the relation inverts; the second half judged."""
    prior = {0: pa, 1: pb}
    passed = {0: [], 1: []}
    rows, inv_a, inv_b, inv_rel = [], 0, 0, 0
    total = rounds * len(word)
    for k in range(total):
        who = word[k % len(word)]
        entering = [0] if who == "A" else [1] if who == "B" else [0, 1]
        new_prior, new_passed = dict(prior), dict(passed)
        for s in entering:  # with one moment, both enter with what the other passed before it
            out, observing = enter_one([(S, prior[s])], list(passed[1 - s]))
            new_prior[s] = dict(observing).get(S, 0)
            new_passed[s] = out
        a, b = new_prior[0] != prior[0], new_prior[1] != prior[1]
        rel = (new_prior[0] * new_prior[1]) != (prior[0] * prior[1])
        rows.append(("A" if a else "") + ("B" if b else "") or "·")
        prior, passed = new_prior, new_passed
        if k >= total // 2:
            inv_a, inv_b, inv_rel = inv_a + a, inv_b + b, inv_rel + rel
    return rows, inv_a > 0, inv_b > 0, inv_rel > 0


def one_word_a_pattern(w):
    for d in range(1, len(w)):
        if len(w) % d == 0 and w == w[:d] * (len(w) // d):
            return None
    return min(w[i:] + w[:i] for i in range(len(w)))


if __name__ == "__main__":
    names, page = the_code(sys.argv[1] if len(sys.argv) > 1 else ".")
    enter_one = names["_1_now_existing"]
    step = names["_17_next_existing"]
    sym = {1: "+", -1: "−"}
    print("The resolver:", page, "its python block, as it is")
    print()
    print("Code's stepping, both entering with one moment, by 17-next-existing, A along to B and B along to A")
    couplings = {(0, 9): 1, (1, 9): 0}
    stepping_same = True
    for pa in (1, -1):
        for pb in (1, -1):
            soc = {0: ([(S, pa)], []), 1: ([(S, pb)], [])}
            rows, rel_still = [], True
            for _ in range(8):
                nx = step(soc, couplings)
                p0, p1 = dict(soc[0][0])[S], dict(soc[1][0])[S]
                q0, q1 = dict(nx[0][0])[S], dict(nx[1][0])[S]
                rows.append(("A" if q0 != p0 else "") + ("B" if q1 != p1 else "") or "·")
                rel_still = rel_still and (p0 * p1 == q0 * q1)
                soc = nx
            stepping_same = stepping_same and rel_still
            print(f"  opening A{sym[pa]} B{sym[pb]}: inverting, moment by moment: {' '.join(rows)} · relation {'same-existing' if rel_still else 'inverting'}")
    print()
    print("Entering one and then the other, A·B, by 1-now-existing")
    for pa in (1, -1):
        for pb in (1, -1):
            rows, *_ = run(enter_one, ("A", "B"), pa, pb, rounds=6)
            print(f"  opening A{sym[pa]} B{sym[pb]}, A entering ahead: {' '.join(rows)}")
    print()
    words = sorted(
        {w for n in range(1, 7) for x in product(("A", "B", "AB"), repeat=n) if (w := one_word_a_pattern(x))},
        key=lambda w: (len(w), w),
    )
    living, still_relation, a_self_still = [], [], []
    for w in words:
        res = [run(enter_one, w[i:] + w[:i], pa, pb)[1:] for i in range(len(w)) for pa in (1, -1) for pb in (1, -1)]
        if all(a and b and r for a, b, r in res):
            living.append(w)
        elif all(a and b for a, b, _ in res):
            still_relation.append(w)
        else:
            a_self_still.append(w)
    said = lambda w: "·".join(w)
    print(f"Every way of entering, {len(words)} repeating words of 1 to 6 letters, every phase, all four openings")
    print(f"  both selves and their relation living: {len(living)}; among them A·B: {('A', 'B') in living}")
    print("    for instance:", ", ".join(said(w) for w in living[:10]))
    print(f"  both selves living, their relation still at some phase or opening: {len(still_relation)}:", ", ".join(said(w) for w in still_relation))
    print(f"  a self going still at some phase or opening: {len(a_self_still)}; for instance:", ", ".join(said(w) for w in a_self_still[:10]))
    strict = [said(w) for w in living if "AB" not in w and all(w[i] != w[(i + 1) % len(w)] for i in range(len(w)))]
    print("  of the living, with no AB and no self entering twice running:", ", ".join(strict))
    ok = stepping_same and still_relation == [("AB",)] and ("A", "B") in living
    print()
    print("is" if ok else "is-not")
