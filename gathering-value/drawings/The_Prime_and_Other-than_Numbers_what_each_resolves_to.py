"""What each resolves to, a bare frame of the storyboard of The Prime and Other-than Numbers, at 7.3.

A candidate drawing, deciding nothing, for the drawing waiting at Natural Illustrating's module of the drawings waiting.
- Seven rows, a conception of the primes apiece, at its fixing: a count, a building block, a procedure,
  a density, a randomness, a gap, a last.
- Left, the field's result beside it as the field's, executed here from the numbers alone.
- Right, what it resolves to, in the module's own words, *The field's conceptions at their fixings,
  and what each resolves to*: a count to a location, a building block to one other-than, a procedure
  to a method of next and same, a density to a spacing not settled and not needed, a randomness to
  all-parity unseen by a self at its 0, a gap to a between of a round, a last to no last.
  The drawing waiting's droplet says *one binary* for the building block; the module's naming now is *one other-than*.
Run: python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_what_each_resolves_to.py > gathering-value/drawings/The_Prime_and_Other-than_Numbers_what_each_resolves_to.svg
     python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_what_each_resolves_to.py check
"""
import sys
from html import escape


def living(n):
    """the loops: a number from 2 on is living if no loop of a smaller living number arrives at it."""
    reached = set()
    out = []
    for k in range(2, n + 1):
        if k not in reached:
            out.append(k)
            reached.update(range(k * k, n + 1, k))
    return out


P1000 = living(1000)
P30 = living(30)


def rows():
    count = len(living(30))
    block = [p for p in P30 if 30 % p == 0]
    left = [p for p in range(2, 31)]
    density = [(10 ** k, len(living(10 ** k))) for k in (1, 2, 3)]
    ends = {d: sum(1 for p in P1000 if p > 5 and p % 10 == d) for d in (1, 3, 7, 9)}
    q = 2 * 3 * 5 * 7 + 1
    return [
        ("a count", f"to 30 there are {count} primes; the {count}th is {P30[-1]}",
         "a count resolves to a location", ("count", count)),
        ("a building block", f"30 is {' × '.join(map(str, block))}, one way alone",
         "a building block to one other-than", ("block", block)),
        ("a procedure", f"the loops from 2 leave {len(P30)} living of the {len(left)} numbers 2 to 30",
         "a procedure to a method of next and same", ("procedure", len(P30))),
        ("a density", "to 10, 100, 1000: " + ", ".join(str(c) for _, c in density) + " primes",
         "a density to a spacing not settled and not needed", ("density", density)),
        ("a randomness", "last digits of the primes 7 to 997: " + ", ".join(f"{d}: {ends[d]}" for d in (1, 3, 7, 9)),
         "a randomness to all-parity unseen by a self at its 0", ("randomness", ends)),
        ("a gap", "29 and 31, a gap of 2 about 30, a seam of 6",
         "a gap to a between of a round", ("gap", (29, 31))),
        ("a last", f"2 × 3 × 5 × 7 + 1 = {q}, a prime past all four",
         "a last to no last", ("last", q)),
    ]


def check():
    R = {k: v for *_, (k, v) in rows()}
    out = []
    assert R["count"] == 10 and P30[-1] == 29
    out.append("a count: ten primes to 30, the tenth 29: is")
    assert R["block"] == [2, 3, 5] and 2 * 3 * 5 == 30
    out.append("a building block: 30 is 2 × 3 × 5: is")
    assert R["procedure"] == 10 and P30 == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    out.append("a procedure: the loops leave 2, 3, 5, 7, 11, 13, 17, 19, 23, 29: is")
    assert R["density"] == [(10, 4), (100, 25), (1000, 168)]
    out.append("a density: 4, 25 and 168 to 10, 100 and 1000: is")
    e = R["randomness"]
    assert sum(e.values()) == 168 - 3 and all(36 <= v <= 46 for v in e.values())
    out.append(f"a randomness: the last digits 1, 3, 7, 9 at {e[1]}, {e[3]}, {e[7]}, {e[9]}, near even: is")
    assert 29 in P1000 and 31 in P1000 and 30 % 6 == 0
    out.append("a gap: 29 and 31 living, 30 a multiple of 6: is")
    q = R["last"]
    assert q == 211 and q in living(211) and all(q % p for p in (2, 3, 5, 7))
    out.append("a last: 211 living, no loop of 2, 3, 5 or 7 arriving: is")
    return out


def svg():
    W, H0, RH = 1000, 110, 78
    R = rows()
    h = H0 + RH * len(R) + 30
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{W}" height="{h}" fill="white"/>',
         f'<text x="{W/2}" y="38" text-anchor="middle" font-size="21">What each resolves to</text>',
         f'<text x="250" y="84" text-anchor="middle" font-size="14" fill="#777">the field\'s conception, its result as the field\'s</text>',
         f'<text x="790" y="84" text-anchor="middle" font-size="14" fill="#2a5db0">what it resolves to</text>']
    for i, (name, field, res, _) in enumerate(R):
        y = H0 + RH * i
        s.append(f'<rect x="20" y="{y}" width="480" height="{RH - 12}" rx="10" fill="#f3f3f3" stroke="#ccc"/>')
        s.append(f'<text x="40" y="{y + 26}" font-size="16" fill="#333">{escape(name)}</text>')
        s.append(f'<text x="40" y="{y + 50}" font-size="13" fill="#666">{escape(field)}</text>')
        s.append(f'<line x1="510" y1="{y + (RH - 12) / 2}" x2="575" y2="{y + (RH - 12) / 2}" stroke="#2a5db0" stroke-width="2"/>')
        s.append(f'<polygon points="575,{y + (RH - 12) / 2 - 6} 587,{y + (RH - 12) / 2} 575,{y + (RH - 12) / 2 + 6}" fill="#2a5db0"/>')
        s.append(f'<rect x="595" y="{y}" width="385" height="{RH - 12}" rx="10" fill="#eaf0fb" stroke="#2a5db0"/>')
        s.append(f'<text x="615" y="{y + (RH - 12) / 2 + 5}" font-size="14" fill="#1d3f7a">{escape(res)}</text>')
    s.append('</svg>')
    return "\n".join(s)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        print("\n".join(check()))
    else:
        check()
        print(svg())
