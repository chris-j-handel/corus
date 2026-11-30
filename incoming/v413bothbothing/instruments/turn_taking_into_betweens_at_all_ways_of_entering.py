"""Turn-taking into betweens, at all ways of entering: a second hand beside TurnTakingIntoBetweens.lean,
by a method other-than the kernel's.

Exhibit ONE's cell at one parity, re-said as in the Lean file and checked at the code as it is by
where_taking_turns_arises_by_the_code.py. Two selves bi-coupled both ways make a graph: 36 forms, a
form being two parities and what each last passed, and three letters, A, B and AB. An infinite way
of entering is an infinite path, and a thing again and again along a path, from some moment on, is
carried by a strongly connected part of the graph with an edge. So: keep only the edges with no
between, or only the edges with both entering together, and look at every such part.

    python3 -I incoming/v413bothbothing/instruments/turn_taking_into_betweens_at_all_ways_of_entering.py

Recorded on 30 November 2026, its returned beside it: with no between, no part lets both selves and
their relation live; its parts are both inverting together, their relation still, or one self alone;
with both always together, no part lets them live as two; the whole graph has one such part.
"""
import sys


def cell(p, r):
    """r: None for nothing or a 0, else a parity, True for +"""
    if r is not None:
        return (p, None) if r == p else (not p, not p)
    return (not p, not p)


FORMS = [(pa, pb, sa, sb) for pa in (True, False) for pb in (True, False)
         for sa in (None, True, False) for sb in (None, True, False)]


def step(x, w):
    pa, pb, sa, sb = x
    na, ra = cell(pa, sb)
    nb, rb = cell(pb, sa)
    if w == "A":
        return (na, pb, ra, sb), ra is None
    if w == "B":
        return (pa, nb, sa, rb), rb is None
    return (na, nb, ra, rb), ra is None or rb is None


EDGES = []
for x in FORMS:
    for w in ("A", "B", "AB"):
        y, zero = step(x, w)
        EDGES.append(dict(x=x, w=w, y=y, invA=y[0] != x[0], invB=y[1] != x[1],
                          flip=(y[0] == y[1]) != (x[0] == x[1]), between=zero))


def parts(edges):
    adj = {}
    for e in edges:
        adj.setdefault(e["x"], []).append(e["y"])
    index, low, stack, on, out, n = {}, {}, [], set(), [], [0]

    def strong(v):
        index[v] = low[v] = n[0]
        n[0] += 1
        stack.append(v)
        on.add(v)
        for u in adj.get(v, []):
            if u not in index:
                strong(u)
                low[v] = min(low[v], low[u])
            elif u in on:
                low[v] = min(low[v], index[u])
        if low[v] == index[v]:
            comp = set()
            while True:
                u = stack.pop()
                on.discard(u)
                comp.add(u)
                if u == v:
                    break
            out.append(comp)

    sys.setrecursionlimit(10000)
    for v in list(adj):
        if v not in index:
            strong(v)
    found = []
    for comp in out:
        inner = [e for e in edges if e["x"] in comp and e["y"] in comp]
        if inner:
            found.append((comp, inner))
    return found


def as_two(inner):
    return any(e["invA"] for e in inner) and any(e["invB"] for e in inner) and any(e["flip"] for e in inner)


if __name__ == "__main__":
    whole = [c for c, inner in parts(EDGES) if as_two(inner)]
    no_between = parts([e for e in EDGES if not e["between"]])
    together = parts([e for e in EDGES if e["w"] == "AB"])
    print(len(FORMS), "forms,", len(EDGES), "edges")
    print("parts of the whole graph letting both selves and their relation live:", len(whole))
    print("with no between: parts letting them live as two:", sum(as_two(i) for _, i in no_between))
    for comp, inner in no_between:
        print("   a part with no between:", len(comp), "forms, letters", "·".join(sorted({e["w"] for e in inner})),
              "| A inverting", any(e["invA"] for e in inner), "| B inverting", any(e["invB"] for e in inner),
              "| relation inverting", any(e["flip"] for e in inner))
    print("both always together: parts letting them live as two:", sum(as_two(i) for _, i in together))
    ok = whole and not any(as_two(i) for _, i in no_between) and not any(as_two(i) for _, i in together)
    print("is" if ok else "is-not")
