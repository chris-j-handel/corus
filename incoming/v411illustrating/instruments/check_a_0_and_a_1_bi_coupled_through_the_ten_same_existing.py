"""v411illustrating · the check of the 91st drawing: a 0 and a 1 bi-coupled through the ten, same-existing; the 440 joined round.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/check_a_0_and_a_1_bi_coupled_through_the_ten_same_existing.py .

A partner's saying of 30 November, 07:55, at this session: *the ten between math and logic are 0-9. 0+1 is me-parity. this
0+1 bi-coupling needs to survive the journey through the ten without separating and re attaching. this is same-existing.
there are 440 other-thans in 0-17*. A parity + is a 0 and − a 1, as v412pvnp's instrument names them. This check opens
Exhibit ONE's living file and executes its code as the file has it: two universes bi-coupled me 1 with me 1, both
observing, from all openings, any parity at any me; and the 17 prime universes from 2 to 59 linked one to the next at their
me 1s, joined round. It opens Exhibit THIRTY's living file and v412pvnp's table of the ten. It says a line apiece of what the 91st drawing
draws: is, is-not, found or a placing. The drawing's numbers are made here, and the maker draws what this check gives. It
writes no file.

A moment is one 17-next-existing, from 1, the opening; the ten moments are 1 to 10, the ten's 0 to 9.
"""
import collections, glob, importlib.util, itertools, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("the_check_88", os.path.join(HERE, "check_math_and_logic_away_from_the_origin_and_bothbothing.py"))
t88 = importlib.util.module_from_spec(spec); spec.loader.exec_module(t88)
c, universes = t88.c, t88.universes
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
SHOWN_OPEN = ((3, 4), ((1, -1, 1), (-1, 1, -1, 1)))      # the 3 and the 4, their me 1s a + and a −: a 0 and a 1
SHOWN_ONE = ((3, 4), ((1, 1, -1), (1, -1, 1, 1)))        # their me 1s both +: at one parity
parity = lambda st: dict(st[0])["s"]
bit = lambda v: 0 if v > 0 else 1


def bi_coupling_mes(ns, sizes, opening, moments):
    soc, routes = universes(sizes, opening, True)
    r, m = c.the_round(ns, soc, routes, cap=100000)
    rows = []
    for _ in range(max(moments, m + 12)):
        rows.append((parity(soc[(0, 1)]), parity(soc[(1, 1)])))
        soc = ns["_17_next_existing"](soc, routes)
    return r, m, rows


def checks(root):
    lines, own = [], {}
    say = lambda kind_, text: lines.append((kind_, text))
    said = lambda text, words: text in words
    name, src, ns = c.the_code(root)
    own["file"] = name
    cell = ns["_1_now_existing"]
    outcome = lambda prior, got: (dict(cell(prior, got)[0]).get("s", 0), dict(cell(prior, got)[1]).get("s"))
    versions = sorted(glob.glob(os.path.join(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    thirty = open(versions[-1], encoding="utf-8").read() if versions else ""
    ten = "".join(open(p, encoding="utf-8").read() for p in glob.glob(os.path.join(root, "incoming", "*", "The_ten_between_more_than_we_need.csv")))

    # 1 · the ten's rows and Exhibit THIRTY's ring of 440
    ok = said("1,an opening fixed as a place", ten) and said("0,a between fixed as a cut", ten) and said("=,a same-existing fixed as a store", ten)
    ok &= said("347. Primes two to fifty-nine, seventeen, add to four hundred forty, and ring of four hundred forty is primes' own surface.", thirty)
    ok &= said("346. With a ring of four hundred forty each number pairs with its far side about its waist, 220", thirty)
    say("is" if ok else "is-not", "the ten's rows, as v412pvnp's table has them: *1, an opening fixed as a place*; *0, a between fixed as a cut*; *=, a same-existing "
        "fixed as a store*. Exhibit THIRTY's 347, *Primes two to fifty-nine, seventeen, add to four hundred forty, and ring of four hundred forty is primes' own "
        "surface*, and its 346, *With a ring of four hundred forty each number pairs with its far side about its waist, 220*")

    # 2 · the code's reason: the other's parity across, other-than its own, and a bi-coupling me inverts whatever its along brings
    ok = all(outcome([("s", p)], got) == (-p, -p) for p in (1, -1)
             for got in ([("s", 0), ("s", -p)], [("s", -p), ("s", 0)], [("s", -p), ("s", -p)], [("s", -p), ("s", p)], [("s", p), ("s", -p)]))
    say("is" if ok else "is-not", "at Exhibit ONE's cell: a bi-coupling me with the other's parity reaching it across, other-than its own, inverts, whatever its along "
        "brings, a 0, its other-than, or its own parity: its other-than surfacing or a 0 between")

    # 3, 4 and 5 · all openings of two universes bi-coupled, to 10 mes
    tally = collections.Counter()
    for a in range(1, t88.PAIRED):
        for b in range(a, t88.PAIRED):
            if a + b > t88.PAIRED:
                continue
            kind = "one odd and one even" if (a + b) % 2 else ("two odd" if a % 2 else "two even")
            for opening in itertools.product((1, -1), repeat=a + b):
                r, m, rows = bi_coupling_mes(ns, (a, b), (opening[:a], opening[a:]), 10)
                rel = [x != y for x, y in rows]
                changes = sum(rel[t] != rel[t + 1] for t in range(len(rel) - 1))
                if rel[0]:
                    tally["opened a 0 and a 1"] += 1
                    tally["a 0 and a 1 at all moments"] += all(rel)
                    tally["a 0 and a 1 at the ten moments"] += all(rel[:10])
                    tally["their round of two from moment 1"] += all(rows[t] == rows[t + 2] != rows[t + 1] for t in range(len(rows) - 2))
                else:
                    tally["opened at one parity"] += 1
                    tally["attaching once, never separating"] += changes == 1
                    never = changes == 0
                    tally["never attaching"] += never
                    if never:
                        one = len(set(opening)) == 1
                        along = lambda ps: all(ps[i] != ps[(i + 1) % len(ps)] for i in range(len(ps)))
                        in_step = kind == "two even" and along(opening[:a]) and along(opening[a:])
                        one_opening = a == b and opening[:a] == opening[a:]
                        why = "one parity" if one else ("two even inverting together" if in_step else ("one opening" if one_opening else "other"))
                        tally[("never attaching", kind, why)] += 1
                tally["separating and re-attaching"] += changes >= 2
    own["tally"] = dict(tally)
    T = lambda key: tally.get(key, 0)
    ok = T("a 0 and a 1 at all moments") == T("opened a 0 and a 1") == T("a 0 and a 1 at the ten moments") > 0
    say("is" if ok else "is-not", f"executed at all openings of two universes bi-coupled to {t88.PAIRED} mes: opened a 0 and a 1 at their bi-coupling mes, they are "
        f"a 0 and a 1 at all moments, both inverting, at the ten moments and to the two and on, {T('a 0 and a 1 at all moments'):,} of "
        f"{T('opened a 0 and a 1'):,}: the 0+1 bi-coupling never separating")
    other = sum(v for k, v in tally.items() if isinstance(k, tuple) and k[2] == "other")
    one_odd_one_even_never = sum(v for k, v in tally.items() if isinstance(k, tuple) and k[1] == "one odd and one even")
    ok = T("separating and re-attaching") == 0 and other == 0 and T("attaching once, never separating") + T("never attaching") == T("opened at one parity")
    why = lambda w: sum(v for k, v in tally.items() if isinstance(k, tuple) and k[2] == w)
    say("found" if ok else "is-not", f"opened at one parity: attaching once and never separating after, {T('attaching once, never separating'):,}; never attaching, "
        f"{T('never attaching')}: {why('one parity')} openings of one parity, {one_odd_one_even_never} of them of one odd and one even; {why('two even inverting together')} of "
        f"two even, both inverting one to the next along; {why('one opening')} of two of a kind with one opening. Separating and re-attaching, at none of all "
        f"{T('opened a 0 and a 1') + T('opened at one parity'):,} openings")
    ok = T("their round of two from moment 1") == T("opened a 0 and a 1")
    say("found" if ok else "is-not", f"same-existing: opened a 0 and a 1, the two bi-coupling mes are at their round of two from moment 1, prior and next one way and "
        f"now the other, at all {T('opened a 0 and a 1'):,}")

    # 6 · the drawing's two pairs, the 3 and the 4
    shown = {}
    for tag, (sizes, opening) in (("a 0 and a 1", SHOWN_OPEN), ("one parity", SHOWN_ONE)):
        r, m, rows = bi_coupling_mes(ns, sizes, opening, 10)
        shown[tag] = (sizes, opening, m, rows[:10])
    own["shown"] = shown

    # 7 · the 440 joined round: the 17 prime universes linked one way at their me 1s
    ring, ok = {}, sum(PRIMES) == 440 and len(PRIMES) == 17
    for tag, opening in (("one − at me 1 apiece", tuple(tuple(-1 if i == 0 else 1 for i in range(p)) for p in PRIMES)),
                         ("one − at the 2's me 1", tuple(tuple(-1 if (u == 0 and i == 0) else 1 for i in range(p)) for u, p in enumerate(PRIMES)))):
        soc, routes = universes(PRIMES, opening, False)
        for u in range(len(PRIMES)):
            routes[((u, 1), 6)] = ((u + 1) % len(PRIMES), 1)
        r, m = c.the_round(ns, soc, routes, cap=20000)
        for _ in range(m - 1):
            soc = ns["_17_next_existing"](soc, routes)
        all_inv, aps = True, []
        for _ in range(4):
            nxt = ns["_17_next_existing"](soc, routes)
            all_inv &= all(parity(soc[k]) != parity(nxt[k]) for k in soc)
            aps.append(math.prod(parity(soc[k]) for k in soc))
            soc = nxt
        ring[tag] = (r, m, all_inv, aps)
        ok &= r == 2 and all_inv and len(set(aps)) == 1
    own["ring"] = ring
    say("found" if ok else "is-not", "440 other-thans: the 17 primes from 2 to 59 add to 440, and their 17 universes linked one to the next at their me 1s, 440 mes "
        "joined round, come to the round of two, " + " and ".join(f"from {tg} at {v[1]}" for tg, v in ring.items()) + ": all 440 mes invert at all moments, and the "
        "all-parity, −1 raised to 440, is same-existing at all")

    # 8 · the set's artboards ahead
    boards = sorted(glob.glob(os.path.join(root, "incoming", "*", "illustrations", "artboards", "*.dc.html")))
    number = lambda p: int(m_.group(1)) if (m_ := re.search(r"Draft(\d+)\.dc\.html$", p)) else 1
    ahead = [p for p in boards if number(p) < 91]
    def words(p):
        t = open(p, encoding="utf-8").read()
        return re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
    named = [os.path.basename(p) for p in ahead if re.search(r"a 0 and a 1 bi-coupled|440 joined round", words(p), re.I)]
    own["boards"] = len(ahead)
    say("found" if not named else "is-not", f"the words of the set's {len(ahead)} artboards ahead of this one: a 0 and a 1 bi-coupled, the 440 joined round, drawn in none")

    # 9 · the drawing's own
    say("placing", "the ten 0 to 9 drawn as ten moments, and a + as a 0 and a − as a 1; the 17 prime universes linked one to the next at their me 1s as the 440 "
        "joined round; the strips, the table and the circle as figures: the drawing's own")
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind_, t in lines:
        print(f"{kind_:8}{t}")
    tally = {}
    for kind_, _ in lines:
        tally[kind_] = tally.get(kind_, 0) + 1
    print()
    print("; ".join(f"{v} {'are' if v > 1 else 'is'} {kind_}" for kind_, v in tally.items()))
    sys.exit(1 if tally.get("is-not") else 0)
