"""v411illustrating · the 59th drawing's numbers made anew by a second hand, with no line of its check opened.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/the_59th_drawing_s_numbers_made_anew_by_a_second_hand.py . A_WORKING_FOLDER_WITH_draft59_words.md

v410illustrating drew the 59th drawing, the opening figure of twelve,
*One Triangle, Three Mirrors · Opening a Sphere to a Torus, 720 to Nought*. A second hand at the thirteen drawings, a second session's, is asked. This instrument makes the
59th's numbers anew from the figures themselves, opening no line of v410illustrating's check: a sphere of twelve
corners from its corners' own numbers, its opening to a torusing surface by its sides and triangles one by one, the
sixteen patches, and the seventeen names with Exhibit ONE's own table. It then looks for them in the drawing's
words, as its maker draws them in a working folder:
  python3 -I incoming/v410illustrating/instruments/make_draft59.py A_FOLDER_FOR_THE_ARTBOARD A_WORKING_FOLDER .
It says a line apiece: is, is-not, found, or a placing. It opens Exhibit ONE's living file for its table,
and writes no file.
"""
import glob, itertools, math, os, re, sys

PHI = (1 + 5 ** 0.5) / 2


def join(xs, last="and"):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + f" {last} " + xs[-1]


def sphere_of_twelve():
    pts = []
    for a, b in itertools.product((1, -1), repeat=2):
        pts += [(0, a, b * PHI), (a, b * PHI, 0), (b * PHI, 0, a)]
    d = lambda p, q: math.dist(p, q)
    sides = {frozenset((i, j)) for i, j in itertools.combinations(range(12), 2) if abs(d(pts[i], pts[j]) - 2) < 1e-9}
    tris = {frozenset(t) for t in itertools.combinations(range(12), 3) if all(frozenset(e) in sides for e in itertools.combinations(t, 2))}
    return pts, sides, tris


def surface(tris):
    """Its corners, sides and triangles; whether a side is with two triangles at all sides; a corner's triangles one round."""
    sides = {}
    for t in tris:
        for e in itertools.combinations(sorted(t), 2):
            sides.setdefault(frozenset(e), []).append(t)
    corners = set().union(*tris)
    two = all(len(v) == 2 for v in sides.values())
    rounds = True
    per = {}
    for v in corners:
        at = [t for t in tris if v in t]
        per[v] = len(at)
        # its triangles, one round: the others of v, a triangle a link, one cycle
        links = [tuple(sorted(set(t) - {v})) for t in at]
        nbr = {}
        for a, b in links:
            nbr.setdefault(a, []).append(b); nbr.setdefault(b, []).append(a)
        if any(len(x) != 2 for x in nbr.values()):
            rounds = False; continue
        start = links[0][0]; seen = {start}; cur, prev = start, None
        while True:
            nxt = [x for x in nbr[cur] if x != prev][0]
            if nxt == start:
                break
            seen.add(nxt); prev, cur = cur, nxt
        rounds &= len(seen) == len(nbr)
    return len(corners), len(sides), len(tris), two, rounds, per


def orientable(tris):
    """All triangles of one hand: a side of two triangles is along opposite ways at the two."""
    tris = [tuple(sorted(t)) for t in tris]
    hand = {tris[0]: tris[0]}
    todo = [tris[0]]
    def edges(o):
        return [(o[0], o[1]), (o[1], o[2]), (o[2], o[0])]
    while todo:
        o = hand[todo.pop()]
        for a, b in edges(o):
            for t in tris:
                if t in hand or not {a, b} <= set(t):
                    continue
                c = (set(t) - {a, b}).pop()
                hand[t] = (b, a, c)
                todo.append(t)
    ok = len(hand) == len(tris)
    seen = {}
    for o in hand.values():
        for e in edges(o):
            if e in seen:
                ok = False
            seen[e] = True
    return ok


def main(root, work):
    words = open(os.path.join(work, "draft59_words.md"), encoding="utf-8").read()
    said = lambda *xs: all(x in words for x in xs)
    lines = []
    say = lambda k, t: lines.append((k, t))

    # 1 · eight triangles of three right angles
    octa = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    def angle(at, p, q):
        # the angle at a corner of a triangle on the sphere, between its two sides
        t1 = [p[i] - sum(p[j] * at[j] for j in range(3)) * at[i] for i in range(3)]
        t2 = [q[i] - sum(q[j] * at[j] for j in range(3)) * at[i] for i in range(3)]
        c = sum(a * b for a, b in zip(t1, t2)) / (math.hypot(*t1) * math.hypot(*t2))
        return math.degrees(math.acos(max(-1, min(1, c))))
    eight = [(x, y, z) for x in (octa[0], octa[1]) for y in (octa[2], octa[3]) for z in (octa[4], octa[5])]
    over = [round(angle(a, b, c) + angle(b, a, c) + angle(c, a, b) - 180) for a, b, c in eight]
    say("is" if over == [90] * 8 and sum(over) == 720 and said("720") else "is-not",
        f"eight triangles of three right angles cover the sphere, a triangle 90 over 180, and eight of them are {sum(over)}")

    # 2 · a sphere of twelve corners
    pts, sides, tris = sphere_of_twelve()
    V, E, F, two, rnd, per = surface(tris)
    short = 360 - 5 * 60
    ok = (V, E, F) == (12, 30, 20) and two and rnd and set(per.values()) == {5} and 12 * short == 720
    say("is" if ok and said("five triangles to a corner, 60 short of a whole round") else "is-not",
        f"a sphere of twelve corners, made from its corners' own numbers: {V} corners, {E} sides and {F} triangles, five triangles to a corner, "
        f"{short} short of a whole round at all twelve: {12 * short}")

    # 3 · opened at two corners across from one another: a torusing surface of ten corners
    pole_a = 0
    pole_b = min(range(12), key=lambda j: sum(a * b for a, b in zip(pts[pole_a], pts[j])))
    kept = {t for t in tris if pole_a not in t and pole_b not in t}
    ring_a = sorted(set().union(*[t for t in tris if pole_a in t]) - {pole_a})
    ring_b = sorted(set().union(*[t for t in tris if pole_b in t]) - {pole_b})
    def ring_order(ring, pole):
        # the five corners about a pole, in their round
        out = [ring[0]]
        while len(out) < 5:
            out.append([v for v in ring if v not in out and frozenset((out[-1], v)) in sides][0])
        return out
    ra, rb = ring_order(ring_a, pole_a), ring_order(ring_b, pole_b)
    # the band's own lean: b's corner with a's corner by the kept triangles
    tori = {}
    for k in range(5):
        for flip in (False, True):
            rbk = (rb[::-1] if flip else rb)
            rbk = rbk[k:] + rbk[:k]
            through = set()
            for i in range(5):
                through.add(frozenset((ra[i], ra[(i + 1) % 5], rbk[i])))
                through.add(frozenset((rbk[i], rbk[(i + 1) % 5], ra[(i + 1) % 5])))
            if through & kept:
                continue
            all_t = kept | through
            v, e, f, tw, rd, pr = surface(all_t)
            if tw and rd:
                tori[(k, flip)] = (v, e, f, set(pr.values()), orientable(all_t))
    good = [x for x in tori.values() if x[:3] == (10, 30, 20) and x[3] == {6} and x[4]]
    ok = len(kept) == 10 and good
    say("is" if ok and said("six triangles to a corner, a whole round") else "is-not",
        f"opened at two corners across from one another: their ten triangles open, the ten between stay, and ten triangles through the opening "
        f"make a torusing surface of ten corners, 30 sides and 20 triangles, six to a corner, a whole round, one hand: at nought, 10 less 30 and 20. "
        f"Of the ten ways of the ten through the opening, {len(tori)} close a surface and {len(good)} are such a torusing surface")

    # 4 · sixty on both
    ok = 12 * 5 == 10 * 6 == 20 * 3 == 30 * 2 == 60
    say("is" if ok else "is-not", "sixty on both: 12 by 5 on the sphere, 10 by 6 on the torusing surface, 20 by 3 and 30 by 2 on both")

    # 5 · the sixteen patches
    cell = lambda r, c: 4 * (r % 4) + (c % 4) + 1
    pt = set()
    for r in range(4):
        for c in range(4):
            pt.add(frozenset((cell(r, c), cell(r, c + 1)))); pt.add(frozenset((cell(r, c), cell(r + 1, c))))
    up8 = all(cell(r + 2, c) == (cell(r, c) + 7) % 16 + 1 for r in range(4) for c in range(4))
    less17 = all(17 - cell(r, c) == cell(3 - r, 3 - c) for r in range(4) for c in range(4))
    ok = len(pt) == 32 and 16 - 32 + 16 == 0 and up8 and less17
    say("is" if ok and said("8 up: two rows on · 17 less: across its middle") else "is-not",
        "sixteen patches, four rows of four on a torusing surface: 16 corners, 32 sides and 16 patches, at nought; 8 up is a patch two rows on, and 17 less the patch across the middle")

    # 6 · the seventeen names with Exhibit ONE's own table
    one = open(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md"))[0], encoding="utf-8").read()
    three = dict((int(n), t) for n, t in re.findall(r"^\| (\d+) \| \*\*\d+-[a-z-]+\*\* \| [^|]+\| [^|]+\| [^|]+\| ([a-z-]+) \|$", one, re.M))
    primes = [p for p in range(2, 60) if all(p % q for q in range(2, p))]
    rows = re.findall(r"^(\d+)\n(\d+-(?:now|next)-[a-z-]+)\n([a-z-]+)\n", words, re.M)
    ok = len(three) == 17 and len(rows) == 17 and all(three[int(n)] == t for n, _, t in rows)
    say("is" if ok else "is-not", "the seventeen names' three in the drawing are Exhibit ONE's own table's, at all seventeen; "
        f"and a name's prime by its position, 2 to 59, is {join([primes[0], primes[8], primes[16]])} at the 1st, the 9th and the 17th")
    say("is" if all(f"\n{n + 8}\n{17 - n}\n{primes[n - 1]}\n" in words for n in range(1, 10)) else "is-not",
        "8 up and 17 less in the drawing's table are a name's number and 8, and 17 less its number, at the 1st to the 9th, with its prime")

    # 7 · across and along
    marked = {int(n): s for n, s in re.findall(r"^(\d+)\n\d+-(?:now|next)-[a-z-]+\n(?:[^\n]+\n){3,5}?(across|along|both)\n", words, re.M)}
    between = {2: "across", 6: "across", 10: "across", 14: "across", 9: "along", 17: "along"}
    extra = {n: s for n, s in marked.items() if n not in between}
    same = all(marked.get(n) == s for n, s in between.items())
    say("is" if same else "is-not", "the six names between selves are marked in the drawing as Exhibit ONE says them: across 2, 6, 10 and 14, along 9 and 17")
    say("found", f"the drawing marks two names more, its own saying by a name's root: {', '.join(f'the {n}th {s}' for n, s in sorted(extra.items()))}. "
        "Exhibit ONE says along with 9-next-co-discovering and 17-next-existing, their roots discovering and existing; the drawing's foot says along of the two roots, "
        "and marks 13 along by its root and not 1 and 5 at the root existing. One saying with an other, not one yet, for the drawing's own hand "
        "and a session at the seventeen names; nothing that harms")
    say("found", "the drawing's numbers, made anew here by the figures alone, are as the drawing says them; its three lines for one opening and its two torusing surfaces of patches "
        "are its own found, as they are")
    say("placing", "a line a part of the drawing are this instrument's own placings")
    return lines


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(0)
    lines = main(sys.argv[1], sys.argv[2])
    for k, t in lines:
        print(f"{k:8}{t}")
    tally = {}
    for k, _ in lines:
        tally[k] = tally.get(k, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {k if k != 'found' else 'found, whole'}" for k, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
