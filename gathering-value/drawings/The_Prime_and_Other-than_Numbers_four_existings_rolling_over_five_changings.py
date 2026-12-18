"""Four existings rolling over five changings, a bare frame of the storyboard of The Prime and Other-than Numbers, at 5.3.

A candidate drawing, deciding nothing, for the drawing waiting at Natural Illustrating's module of the drawings waiting.
- The four existings, prior, now, next and same, a row each; the five changings, 1 to 5, a column each.
- At each step one existing and one changing go on together, each by one: the existings round four, the changings round five.
- A cell holds the step at which its existing is at its changing.
- No existing is at the same changing twice until all four have been at all five: the twenty cells hold the twenty steps 0 to 19, once each.
- The rolling is at its parities again together at twenty, 4 x 5, and at no step sooner.
- The path of the steps is drawn through the cells, wrapping at the edges, a winding on a torus of four by five.
Run: python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_four_existings_rolling_over_five_changings.py > gathering-value/drawings/The_Prime_and_Other-than_Numbers_four_existings_rolling_over_five_changings.svg
     python3 -I gathering-value/drawings/The_Prime_and_Other-than_Numbers_four_existings_rolling_over_five_changings.py check
"""
import sys

EXISTINGS = ["prior", "now", "next", "same"]
CHANGINGS = 5
STEPS = len(EXISTINGS) * CHANGINGS


def at(t):
    return t % len(EXISTINGS), t % CHANGINGS


def check():
    cells = [at(t) for t in range(STEPS)]
    assert len(set(cells)) == STEPS, "an existing at the same changing twice"
    again = next(t for t in range(1, 10 * STEPS) if at(t) == at(0))
    assert again == STEPS
    for t in range(1, STEPS):
        e, c = at(t)
        assert not (e == 0 and c == 0)
    return [f"the {len(EXISTINGS)} existings at the {CHANGINGS} changings, {STEPS} steps, each pair once: is",
            f"at its parities again together at {again}, {len(EXISTINGS)} x {CHANGINGS}, and at no step sooner: is"]


def svg():
    U, X0, Y0 = 92, 150, 130
    w, h = X0 + U * CHANGINGS + 60, Y0 + U * len(EXISTINGS) + 70
    cx = lambda c: X0 + U * c + U / 2
    cy = lambda e: Y0 + U * e + U / 2
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{w}" height="{h}" fill="white"/>',
         f'<text x="{w/2}" y="36" text-anchor="middle" font-size="20">Four existings rolling over five changings</text>',
         f'<text x="{w/2}" y="60" text-anchor="middle" font-size="13" fill="#555">a cell holds the step its existing is at its changing; each pair once in twenty steps</text>',
         f'<text x="{w/2}" y="80" text-anchor="middle" font-size="13" fill="#555">0 and 20 the one cell: at its parities again together at twenty, 4 x 5, and nowhere sooner</text>']
    for c in range(CHANGINGS):
        s.append(f'<text x="{cx(c)}" y="{Y0 - 14}" text-anchor="middle" font-size="15" fill="#333">changing {c + 1}</text>')
    for e, name in enumerate(EXISTINGS):
        s.append(f'<text x="{X0 - 16}" y="{cy(e) + 5}" text-anchor="end" font-size="15" fill="#333">{name}</text>')
        for c in range(CHANGINGS):
            s.append(f'<rect x="{X0 + U * c}" y="{Y0 + U * e}" width="{U}" height="{U}" fill="none" stroke="#ccc"/>')
    for t in range(STEPS):
        (e1, c1), (e2, c2) = at(t), at(t + 1)
        if e2 == e1 + 1 and c2 == c1 + 1:
            s.append(f'<line x1="{cx(c1)}" y1="{cy(e1)}" x2="{cx(c2)}" y2="{cy(e2)}" stroke="#2a5db0" stroke-width="2" opacity="0.55"/>')
        else:
            x2 = cx(c1) + U / 2 if c2 == 0 else cx(c2)
            y2 = cy(e1) + U / 2 if e2 == 0 else cy(e2)
            s.append(f'<line x1="{cx(c1)}" y1="{cy(e1)}" x2="{x2}" y2="{y2}" stroke="#2a5db0" stroke-width="2" stroke-dasharray="4 4" opacity="0.55"/>')
    for t in range(STEPS):
        e, c = at(t)
        first = t == 0
        s.append(f'<circle cx="{cx(c)}" cy="{cy(e)}" r="22" fill="{"#c0392b" if first else "#2a5db0"}"/>')
        s.append(f'<text x="{cx(c)}" y="{cy(e) + 5}" text-anchor="middle" font-size="15" fill="white">{"0 · 20" if first else t}</text>')
    s.append(f'<text x="{w/2}" y="{h - 24}" text-anchor="middle" font-size="12" fill="#777">a dashed line leaves at an edge and comes in at the other side: a winding on a torus of four by five</text>')
    s.append('</svg>')
    return "\n".join(s)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        print("\n".join(check()))
    else:
        check()
        print(svg())
