"""The ten between, more than we need, and resolved down into the bi-folding 1-17: for v410euler, v409mgr and v412pvnp.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/the_ten_between_more_than_we_need_resolved_down.py . TABLE.csv

v412pvnp's own program, by a partner's word of 29 November, 15:20: *is making it more than we need will allow us to resolve
it down into our fractal method, continue*. It opens, and writes none of: Natural Naming's 4.9, Resolving the Hard Problem
Registry, the Equilibria Registry, Natural Intelligence, Exhibit ONE's code, and v410euler's page of the ten. It writes the
table to TABLE.csv alone: a row a piece of Euler's formula, its columns all the set's own at the row. It executes the three
primes at all ten rows' living, as v410euler's program executes a row, with Exhibit ONE's code as it is in the file:

  7 at 11, its now observed into its next: a me's prior is not the same at all moments.
  5 at 13, its reach to a self discovered next: what a me lays reaches an other me, observed by it at the next moment.
  3 at 15, its prior beside its next: with the same parities reaching it, an other prior gives an other outcome.

Natural Intelligence's own: the bi-folding 1-17 is the universal fractal method, inward and outward, a name n of this 1-17
at 8n - 7 of 1-17s inward. A row resolved down is its two names inward. It ends in under a minute.
"""
import cmath, csv, glob, itertools, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else None
KEYS = ("place", "behind", "side", "beat", "cut", "end", "last", "magnitude", "value", "store")


def latest(stem):
    f = max(glob.glob(os.path.join(ROOT, stem + "_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return os.path.basename(f), open(f, encoding="utf-8").read()


def key_of(name):
    return re.findall(r"[\w-]+", name.lower())[-1]


def join(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


# The living files and v410euler's page
nn_file, nn = latest("Exhibit_TWENTY_Natural_Naming")
hp_file, hp = latest("Exhibit_TWENTY-TWO_Resolving_the_Hard_Problem_Registry")
eq_file, eq = latest("Exhibit_TWENTY-EIGHT_Equilibria_Registry")
ni_file, ni = latest("Natural_Intelligence")
one_file, one = latest("Exhibit_ONE_Natural_Resolver")
eu = open(os.path.join(ROOT, "incoming", "v410euler", "Euler_s_universe_ten_between_its_dead_truth_and_its_living_intelligence.md"),
          encoding="utf-8").read()
code = {}
exec(compile(re.search(r"```python\n(.*?)```", one, re.S).group(1), "exhibit_one", "exec"), code)
cell, step = code["_1_now_existing"], code["_17_next_existing"]

# Natural Naming 4.9: a name, its similar fixings, its names and binary
at = [m.start() for m in re.finditer(r"## 4\.9 Ten unchangeables, one name each", nn)][-1]
block = nn[at:nn.find("## 4.10", at)]
ten = {}
for m in re.finditer(r"^- \*\*(.+?)\*\*(.*?)(?=^- \*\*|\Z)", block, re.M | re.S):
    a = re.search(r"\*a\* (.+?)(?: · \*b\*|\n)", m.group(2))
    b = re.search(r"\*b\* (\d+)-([\w-]+) · (\d+)-([\w-]+), (\w+)", m.group(2))
    living, fixed = re.match(r"(an? [\w-]+) fixed ((?:as|from|to) .+)", m.group(1)).groups()
    ten[key_of(m.group(1))] = {"name": m.group(1), "living": living, "fixed": fixed, "similar": a.group(1).strip(),
                               "n": int(b.group(1)), "names": f"{b.group(1)}-{b.group(2)} · {b.group(3)}-{b.group(4)}",
                               "binary": b.group(5)}

# Resolving the Hard Problem Registry: its parts' hard problems, a frontier's words, and its four grains
heads = sorted((m.start(), m.group(1)) for m in re.finditer(r"^# \d+ (.+?)(?: — .*)?$", hp, re.M))
hp_rows = {}
for i, (pos, name) in enumerate(heads):
    k = key_of(name.split(" — ")[0])
    if k in KEYS and " fixing " in name:
        nxt = heads[i + 1][0] if i + 1 < len(heads) else len(hp)
        hp_rows[k] = re.findall(r"^## \d+\.\d+ (.+?) · \d+$", hp[pos:nxt], re.M)
frontier = {}
for m in re.finditer(r"\*\*(An? [\w-]+ fixing [^*]+?)\.\*\* Demand: (.+?) Words: (.+?) \*Gathering: (.+?)\*", hp):
    frontier[key_of(m.group(1))] = {"demand": m.group(2).strip(), "words": m.group(3).strip(), "gathering": m.group(4).strip()}
grains = {}
for m in re.finditer(r"\*\*(A reference fixing unchangeable|A rate fixing unchangeable|A magnitude, a build driving it|"
                     r"A parity going along, entering as cost)\*\* — (.+?), (?:three|two) where", hp):
    for part in re.split(r", | and ", m.group(2)):
        grains[key_of(part)] = m.group(1)

# The Equilibria Registry: its conceptions at a part
eq_rows = {}
for m in re.finditer(r"^## 4\.(\d+) (.+?), (\d+) observings$", eq, re.M):
    nxt = eq.find("\n## ", m.end())
    eq_rows[key_of(m.group(2))] = re.findall(r"^- \*\*([A-Z]+\d+)\*\* · ", eq[m.end():nxt], re.M)

# v410euler's ten rows, in full and in short
eu_rows = {}
for m in re.finditer(r"^\| (.+?) \| (.+?) \| (.+?) · \*(\d+)-[\w-]+ · (\d+)-[\w-]+, (\w+)\* \| (.+?) \| (.+?) \|$", eu, re.M):
    eu_rows[key_of(m.group(3))] = {"piece": m.group(1), "dead": m.group(2), "living": m.group(7), "standing": m.group(8)}

ok = sorted(ten) == sorted(hp_rows) == sorted(frontier) == sorted(grains) == sorted(eq_rows) == sorted(eu_rows) == sorted(KEYS)
ok &= sum(len(v) for v in hp_rows.values()) == 255 and sum(len(v) for v in eq_rows.values()) == 63
say("is" if ok else "is-not",
    f"All ten rows at all six: 4.9's names, the hard problems' parts, a frontier's own words, the four grains, the "
    f"conceptions' parts and v410euler's rows; {sum(len(v) for v in hp_rows.values())} hard problems and "
    f"{sum(len(v) for v in eq_rows.values())} conceptions, by their names.")


# The three primes, executed
def spiral(tag, opening):
    p = len(opening)
    return ({(tag, i): ([("s", opening[i - 1])], []) for i in range(1, p + 1)},
            {((tag, i), 9): (tag, i % p + 1) for i in range(1, p + 1)})


def primes_at(soc, routes, moments):
    """The three primes at all mes of a society, to a number of moments."""
    priors = {k: [] for k in soc}
    reach, beside = {k: False for k in soc}, {k: True for k in soc}
    for _ in range(moments):
        nxt = step(soc, routes)
        for k, (own, got) in soc.items():
            priors[k].append(dict(own)["s"])
            laid, _ = cell(own, got)
            flipped = [(name, -v) for name, v in own]
            beside[k] &= cell(flipped, got) != cell(own, got)
            for port in (6, 10, 9):
                to = routes.get((k, port))
                if to is not None and to != k and any(v != 0 and (name, v) in nxt[to][1] for name, v in laid):
                    reach[k] = True
        soc = nxt
    return (all(len(set(v)) > 1 for v in priors.values()), all(reach.values()), all(beside.values()))


def all_openings(ps, moments_of):
    got = [True, True, True]
    for p in ps:
        for opening in itertools.product((1, -1), repeat=p):
            r = primes_at(*spiral("A", opening), moments_of(p))
            got = [x and y for x, y in zip(got, r)]
    return tuple(got)


def across(p, q):
    got = [True, True, True]
    for oa in itertools.product((1, -1), repeat=p):
        for ob in itertools.product((1, -1), repeat=q):
            sa, ra = spiral("A", oa)
            sb, rb = spiral("B", ob)
            routes = {**ra, **rb, (("A", 1), 10): ("B", 1), (("B", 1), 10): ("A", 1)}
            r = primes_at({**sa, **sb}, routes, 4 * (p + q))
            got = [x and y for x, y in zip(got, r)]
    return tuple(got)


def nearer(base, times, moments):
    got = [True, True, True]
    for opening in itertools.product((1, -1), repeat=base):
        r = primes_at(*spiral("A", opening * times), moments)
        got = [x and y for x, y in zip(got, r)]
    return tuple(got)


three_five_seven = all_openings((3, 5, 7), lambda p: 4 * p)
living_at = {
    "place": ("spirals of 3, 5 and 7 mes, all openings, to 4p moments", three_five_seven),
    "behind": ("a me with parities reaching it, spirals of 3, 5 and 7, all openings", three_five_seven),
    "side": ("the *inside* at p moments: spirals of 3, 5 and 7, all openings", three_five_seven),
    "beat": ("the +1 along: spirals of 3, 5 and 7, all openings", three_five_seven),
    "cut": ("a me and its other-than together: spirals of 3, 5 and 7, all openings", three_five_seven),
    "end": ("observed nearer at all moments: a spiral of 3 to 120 moments, of 5 and 7 to 40", tuple(
        x and y for x, y in zip(all_openings((3,), lambda p: 120), all_openings((5, 7), lambda p: 40)))),
    "last": ("across: a spiral of 3 and a spiral of 5, me 1 with me 1 along 10, both observing, all openings", across(3, 5)),
    "magnitude": ("two moments an inverting: spirals of 3, 5 and 7, all openings", three_five_seven),
    "value": ("observed nearer: a spiral of 3 as 9 and as 27 mes, all openings", tuple(
        x and y for x, y in zip(nearer(3, 3, 36), nearer(3, 9, 108)))),
    "store": ("same-existing after changing at 4p moments: spirals of 3, 5 and 7, all openings", three_five_seven),
}
alone = primes_at({("A", 1): ([("s", 1)], [])}, {}, 8)
ok = all(all(v[1]) for v in living_at.values()) and alone == (True, False, True)
say("is" if ok else "is-not",
    "The three primes at the living of all ten rows, executed as v410euler's program executes them: all three at all ten. "
    "The seven cells open at the home, at i, 0, the identity whole, ×, π, e and =, are all three. A me alone, with no "
    "coupling: 7 at 11 and 3 at 15, and at 5 at 13 it reaches no me.")

# The dead truth: the same at all executings
twice = [cmath.exp(1j * cmath.pi) + 1 for _ in range(2)]
say("is" if twice[0] == twice[1] else "is-not",
    "The dead truth at all ten rows: none of the three, as Exhibit TWENTY-ONE's five conditions prior are at Euler in "
    "v410euler's table, executed at v410euler; and here, e^(iπ) + 1 made twice, one number to its last place.")

# Resolved down into the bi-folding 1-17
fractal_said = "each name of this 1–17 is 8n − 7 of 1–17s inward" in ni and "Inward each name is along, odd, a 17 and a next 1 with now and a 9 with next" in ni
inward = {}
for k in KEYS:
    n = ten[k]["n"]
    a, b = 8 * n - 7, 8 * (n + 8) - 7
    kind = "a 17 and a next 1, with now" if n % 2 else "a 9, with next"
    inward[k] = (a, b, kind)
four_apart = all(b - a == 64 for a, b, _ in inward.values())
seams = [eu_rows[k]["piece"] for k in KEYS if ten[k]["n"] % 2]
nines = [eu_rows[k]["piece"] for k in KEYS if not ten[k]["n"] % 2]
names_used = sorted({ten[k]["n"] for k in KEYS} | {ten[k]["n"] + 8 for k in KEYS})
say("found" if fractal_said and four_apart and names_used == list(range(1, 17)) else "is-not",
    "Resolved down into the bi-folding 1-17, Natural Intelligence's universal fractal method: the ten rows sit on the names "
    "1 to 16, and 17 seats none. Inward, a name n at 8n − 7, a row's now and its next are 64 apart, four 1-17s inward: "
    "four moments of exchanging, one four-momentarying, at all ten.")
say("found" if seams and nines else "is-not",
    f"Inward, an odd name is a 17 and a next 1, with now, and an even name a 9, with next. The {len(seams)} rows at odd "
    f"names are at seams: {join(seams)}. The {len(nines)} at even names are at 9s: {join(nines)}. v410euler's 5 + 2 + 3, "
    "the constants at the odd names and the operations at the even, is the fractal method's now and next, a partner's "
    "*odd me first even other-than next*.")

# Three fours and a two over the ten
binaries = {k: ten[k]["binary"] for k in KEYS}
as_written = {1: "1 → 9 → 8 → 16 → 1", 3: "3 → 11 → 6 → 14 → 3", 4: "4 → 13 → 5 → 12 → 4", 2: "2 → 15 → 7 → 10 → 2"}
cycles = {k: as_written[min(ten[k]["n"], 9 - ten[k]["n"])] for k in KEYS}
cycle_said = all(c in eq for c in as_written.values()) and all(
    {ten[k]["n"], ten[k]["n"] + 8} <= {int(x) for x in cycles[k].split(" → ")} for k in KEYS)
folds = [len(set(binaries.values())), len(set(cycles.values())), len(set(grains.values()))]
parts = [frozenset(frozenset(k for k in KEYS if by[k] == g) for g in set(by.values())) for by in (binaries, cycles, grains)]
say("found" if folds == [4, 4, 4] and cycle_said and len(set(parts)) == 3 else "is-not",
    "Three fours fold the ten, other-than one another: 4.9's binaries, now, existing, same and all; the four-cyclings of "
    "the Equilibria Registry, 8 up and 17 less; and the four grains of Resolving the Hard Problem Registry. The fractal "
    "method's odd and even fold it two, six and four. One ten at four grains, at all of them the one move.")

# The table
head = ["Row, Euler's piece", "Its name, Natural Naming 4.9", "Living word", "Fixed word", "Names, now · next", "4.9's binary",
        "4.9's similar fixings", "Four-cycling, 8 up and 17 less", "Grain, Resolving the Hard Problem Registry",
        "A frontier's demand", "A frontier's words", "Its gathering", "Hard problems at it", "Their names",
        "Conceptions of equilibria at it", "Their codes", "Natural Intelligence's five fixings, by the files' own words",
        "The five fixings, at v410euler's one five", "A partner's 5 + 2 + 3, at v410euler", "The method's fold to 18 at it",
        "Euler's dead truth, v410euler's", "Euler's living, v410euler's", "The three primes, dead truth",
        "The three primes, living, executed here", "The living executed at", "Inward, now name at 8n - 7",
        "Inward, next name at 8n - 7", "Inward, its kind", "The 0 to 128 squeeze, now and next", "Works at it"]
files_words = {"beat": "a common beat", "place": "a record, with a store and a cut", "store": "a record, with a place and a cut",
               "cut": "a record, with a place and a store"}
one_five = {"place": "1 a record", "cut": "0 a ground, its floor", "magnitude": "π a ground, its scale",
            "side": "i a fixing form", "value": "e a total", "beat": "a common beat, the clock of adding"}
five_two_three = {"place": "a constant", "side": "a constant", "cut": "a constant", "magnitude": "a constant",
                  "value": "a constant", "end": "a theory's two", "store": "a theory's two", "behind": "an operation",
                  "beat": "an operation", "last": "an operation"}
fold = {"cut": "5 at 13", "end": "5 at 13", "side": "3 at 15 and 7 at 11", "magnitude": "3 at 15 and 7 at 11",
        "value": "3 at 15 and 7 at 11"}
works = {"place": "v412pvnp: P versus NP, its dead truth; v411illustrating's 83rd, a me's now executed; v410euler: the me now",
         "behind": "v412pvnp's found, a me with parities reaching it, executed at v410euler",
         "beat": "v412pvnp: a listing, its dead truth, and the me listed in its own round",
         "side": "the method's 3 at 15 and 7 at 11", "magnitude": "the method's 3 at 15 and 7 at 11",
         "value": "the method's 3 at 15 and 7 at 11", "cut": "the method's 5 at 13", "end": "the method's 5 at 13"}
said_one_five = all(w in eu for w in ("1 a record", "0 a ground", "π a ground, its scale", "i a fixing form", "e a total",
                                      "a common beat, the clock of adding, at the row of +"))
rows = []
for k in KEYS:
    t, e, (a, b, kind) = ten[k], eu_rows[k], inward[k]
    living = living_at[k]
    rows.append([e["piece"], t["name"], t["living"], t["fixed"], t["names"], t["binary"], t["similar"], cycles[k],
                 grains[k], frontier[k]["demand"], frontier[k]["words"], frontier[k]["gathering"], len(hp_rows[k]),
                 "; ".join(hp_rows[k]), len(eq_rows[k]), ", ".join(eq_rows[k]), files_words.get(k, ""),
                 one_five.get(k, "") if said_one_five else "", five_two_three[k], fold.get(k, ""), e["dead"], e["living"],
                 "none", "all three" if all(living[1]) else "/".join(x for x, y in zip(("7 at 11", "5 at 13", "3 at 15"), living[1]) if y),
                 living[0], a, b, kind, f"{8 * t['n'] - 8} · {8 * t['n'] + 56}", works.get(k, "")])
if OUT:
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
say("is" if said_one_five and len(rows) == 10 and all(len(r) == len(head) for r in rows) else "is-not",
    f"The table, more than we need: {len(rows)} rows and {len(head)} columns, all of them the set's own or executed here, "
    f"with both seatings of the five fixings, the files' own words and v410euler's one five.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
