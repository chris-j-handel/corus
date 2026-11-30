"""v411illustrating · Exhibit ONE's code, its observing re-said by other-than alone, its same-existing names same-named:
a partner's sayings of 29 November executed.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/exhibit_one_s_code_re_said_by_other_than_alone.py .
  python3 -I incoming/v411illustrating/instruments/exhibit_one_s_code_re_said_by_other_than_alone.py . --say

The sayings, as said: *there is only other-than is-or-is-not?* and *same-as means same-named thing. this is not observing
same. this is the result of all the other-than-ing in the social all-parity*. This instrument opens Exhibit ONE's living
file and its code, as code. Its comparisons of its observing names, 7-now-observing and 15-next-observing,
are re-said by one question, other_than(a, b), with its is, and with its is-not as `not other_than(a, b)`. Its
same-existing names, 4, 8, 12 and 16, are as they are: same-named, a parity under its name and found by it. It executes the
re-said code with the living code and says a line apiece: is or is-not. With --say it shows the re-said code, too.
It writes no file.

What is executed here, a line apiece:
  1  The code's comparisons, as code: of its observing names alone, and of a name.
  2  The code re-said: its observing by one question, other-than, is-or-is-not; its comparison of a name as it is.
  3  The re-said code with the living code: spirals of 1 to 10 mes at all openings, and two spirals of mes
     observing one another, at newborns 2 to 13, three ways; the two codes' moments other-than at no moment.
  4  Its same-existing names, same-named: in no comparison of the observing; 4 a parity's name, by which a parity is
     under its name and found; and 16-next-same-existing, the society's next, from all the mes' other-than-ings at a
     moment along the society's routes, and from no other.
  5  At a comparison's is-not the code possibles a 0, a between; at its is, an inverting, the prior's other-than.
  6  A spiral of one, its pair of priors with its moment: other-than at all moments. With the moment dropped, a pair
     four moments on is-not other-than: a round's again is of the moment dropped, a fixing.
  7  The places of the word dissolving, *alike*, in the living files and the gathering files at ROOT, with the number
     Natural Naming's gathering file says; and none in this session's own folder past a quotation in italics.

A parity in the code is +1, 0 or −1, as the code has it; a parity's + re-said is a parity is-not other-than +1. The
universe of the is: the openings and moments executed here.
"""
import ast, glob, itertools, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
SAY = "--say" in sys.argv
OBSERVING, SAME_EXISTING = {7, 15}, {4, 8, 12, 16}


def the_living_code(root):
    f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")),
            key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return os.path.basename(f), re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)


NAME, CODE = the_living_code(ROOT)
TREE = ast.parse(CODE)


def number(node):
    """A name of Exhibit ONE's code by its number: _7_now_observing is 7."""
    m = re.match(r"_(\d+)_", node.id) if isinstance(node, ast.Name) else None
    return int(m.group(1)) if m else None


def names_in(node):
    return {number(x) for x in ast.walk(node)} - {None}


def other_than(a, b):
    return a != b


class ObservingByOtherThanAlone(ast.NodeTransformer):
    """A comparison of the observing re-said by the one question: other_than(a, b), its is; not other_than(a, b), its is-not.
    A comparison of a name, same-named, is as it is."""

    def visit_Compare(self, node):
        self.generic_visit(node)
        assert len(node.ops) == 1, "a comparison of more than two sides"
        if not names_in(node) <= OBSERVING:
            return node                                               # a name, same-named: as it is
        a, op, b = node.left, node.ops[0], node.comparators[0]
        ask = lambda x, y: ast.Call(func=ast.Name("other_than", ast.Load()), args=[x, y], keywords=[])
        isnot = lambda e: ast.UnaryOp(op=ast.Not(), operand=e)
        if isinstance(op, ast.NotEq):
            return ask(a, b)
        if isinstance(op, ast.Eq):
            return isnot(ask(a, b))
        if isinstance(op, ast.Gt) and isinstance(b, ast.Constant) and b.value == 0:
            return isnot(ask(a, ast.Constant(1)))                    # a parity's +: is-not other-than +1
        if isinstance(op, ast.Is) and isinstance(b, ast.Constant) and b.value is None:
            return isnot(ask(a, ast.Constant(None)))                 # a parity reaching a me to now: is-not other-than none
        raise ValueError(f"a comparison of the observing this instrument has no re-saying for: {ast.unparse(node)}")


def compiled(tree, label):
    ns = {"other_than": other_than}
    exec(compile(ast.fix_missing_locations(tree), label, "exec"), ns)
    return ns


bad = 0


def say(ok, label):
    global bad
    bad += not ok
    print(f"  {'is' if ok else 'is-not'} · {label}")


# ---- 1 ---------------------------------------------------------------------------------------------------------------
print(f"1 · {NAME}, its code as code:")
compares = [n for n in ast.walk(TREE) if isinstance(n, ast.Compare)]
of_observing = [n for n in compares if names_in(n) <= OBSERVING]
of_a_name = [n for n in compares if not names_in(n) <= OBSERVING]
kinds = {}
for n in of_observing:
    kinds[type(n.ops[0]).__name__] = kinds.get(type(n.ops[0]).__name__, 0) + 1
words = {"NotEq": "other-than", "Eq": "is-not other-than", "Gt": "a parity's +", "Is": "a parity reaching a me to now"}
say(all(len(n.ops) == 1 for n in compares) and set(kinds) <= set(words) and len(of_a_name) == 1
    and ast.unparse(of_a_name[0]) == "_4_now_co_same_existing in _5_now_co_existing",
    f"{len(compares)} comparisons, all of two sides: {len(of_observing)} of the observing names 7 and 15 alone, "
    + ", ".join(f"{kinds[k]} {words[k]}" for k in words if k in kinds)
    + "; and 1 of a name, 4 in 5, a same-named route of the society")

# ---- 2 ---------------------------------------------------------------------------------------------------------------
print("2 · The code re-said, its observing by other-than alone:")
RESAID = ObservingByOtherThanAlone().visit(ast.parse(CODE))
in_it = [n for n in ast.walk(RESAID) if isinstance(n, ast.Compare)]
asks = [n for n in ast.walk(RESAID) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "other_than"]
say(len(asks) == len(of_observing) and [ast.unparse(n) for n in in_it] == ["_4_now_co_same_existing in _5_now_co_existing"],
    f"its observing compared by one question, other_than, at {len(asks)} places, its is-not by a not; its one comparison of a name, same-named, as it is")
LIVING, OTHER = compiled(ast.parse(CODE), "exhibit_one_living"), compiled(RESAID, "exhibit_one_re_said")
if SAY:
    print("\n" + ast.unparse(RESAID) + "\n")

# ---- 3 ---------------------------------------------------------------------------------------------------------------
print("3 · The re-said code with the living code, a moment at a time:")


def key(soc):
    return tuple((str(k), tuple(a), tuple(b)) for k, (a, b) in sorted(soc.items(), key=lambda kv: str(kv[0])))


def spiral(n, opening, tag):
    return ({(tag, i): ([("s", opening[i - 1])], []) for i in range(1, n + 1)},
            {((tag, i), 9): (tag, i % n + 1) for i in range(1, n + 1)})


def both_step(soc, routes, moments):
    a = b = soc
    for _ in range(moments):
        if key(a) != key(b):
            return None
        a, b = LIVING["_17_next_existing"](a, routes), OTHER["_17_next_existing"](b, routes)
    return moments if key(a) == key(b) else None


def two_spirals(p, q, way):
    one_minus = lambda n: tuple(-1 if i == 0 else 1 for i in range(n))
    sa, ra = spiral(p, one_minus(p), "A")
    sb, rb = spiral(q, one_minus(q), "B")
    routes = {**ra, **rb}
    if way != "side by side":
        routes[(("A", 1), 10)] = ("B", 1)
    if way == "both observing":
        routes[(("B", 1), 10)] = ("A", 1)
    return {**sa, **sb}, routes


stepped, openings, other = 0, 0, 0
for n in range(1, 11):
    for o in itertools.product((1, -1), repeat=n):
        m = both_step(*spiral(n, o, "A"), 4 * n + 4)
        openings += 1
        stepped += m or 0
        other += m is None
say(other == 0, f"spirals of 1 to 10 mes at all {openings:,} openings, {stepped:,} moments: the two codes' moments other-than at no moment")
newborns = [2, 3, 5, 7, 11, 13]
WAYS = ("side by side", "one observing", "both observing")
stepped2, ways, other2 = 0, 0, 0
for p, q in itertools.permutations(newborns, 2):
    for way in WAYS:
        m = both_step(*two_spirals(p, q, way), 4 * p * q + 2 * (p + q))
        ways += 1
        stepped2 += m or 0
        other2 += m is None
say(other2 == 0, f"two spirals of mes observing one another, newborns 2 to 13, {ways} ways, {stepped2:,} moments: other-than at no moment")

# ---- 4 ---------------------------------------------------------------------------------------------------------------
print("4 · Its same-existing names, same-named:")
parent = {ch: p for p in ast.walk(TREE) for ch in ast.iter_child_nodes(p)}
in_observing = [x for n in of_observing for x in ast.walk(n) if number(x) in SAME_EXISTING]
four = [x for x in ast.walk(TREE) if number(x) == 4]
as_key = sum(1 for x in four if isinstance(parent[x], ast.Subscript) and parent[x].slice is x)
as_lookup = sum(1 for x in four if isinstance(parent[x], ast.Call) and isinstance(parent[x].func, ast.Attribute) and parent[x].func.attr == "get")
beside_parity = sum(1 for x in four if isinstance(parent[x], ast.Tuple) and names_in(parent[x]) & OBSERVING)
say(not in_observing and as_key + as_lookup + beside_parity == len(four) - len(of_a_name),
    f"4, 8, 12 and 16 are in no comparison of the observing; 4 is a parity's name, a key at {as_key} places, "
    f"a parity found by it at {as_lookup}, and with its parity at {beside_parity}; and once a route's name in the society, 4 in 5")


def by_hand(soc, routes):
    """The society's next, made here from all the mes' 1-now-existing along the routes, with 17's own."""
    nxt = {me: (None, []) for me in soc}
    for me, (prior, got) in soc.items():
        lays, after = LIVING["_1_now_existing"](prior, got)
        nxt[me] = (after, nxt[me][1])
        for n in (6, 10, 9):
            if (me, n) in routes:
                nxt[routes[(me, n)]][1].extend(lays)
    return nxt


def as_a_set(soc):
    return {str(me): (tuple(sorted(a)), tuple(sorted(b))) for me, (a, b) in soc.items()}


laid, other3 = 0, 0
for soc, routes in [spiral(5, (-1, 1, -1, 1, -1), "A"), spiral(7, (-1, 1, 1, 1, 1, 1, 1), "A")] + [two_spirals(3, 5, w) for w in WAYS]:
    for _ in range(60):
        nxt = LIVING["_17_next_existing"](soc, routes)
        other3 += as_a_set(nxt) != as_a_set(by_hand(soc, routes))
        laid += 1
        soc = nxt
say(other3 == 0, f"16-next-same-existing, the society's next, is all the mes' 1-now-existing, their other-than-ings, along the society's routes, "
    f"and no other: 17's own and one made by hand other-than at no moment, {laid} moments of five societies")

# ---- 5 ---------------------------------------------------------------------------------------------------------------
print("5 · A comparison's is-not possibles a 0, and its is an inverting:")
for code, label in ((LIVING, "the living code"), (OTHER, "the re-said code")):
    lay = lambda prior, got: dict(code["_1_now_existing"]([("s", prior)], got)[0])["s"]
    say(lay(1, [("s", 1)]) == 0 and lay(-1, [("s", -1)]) == 0
        and lay(1, [("s", -1)]) == -1 and lay(-1, [("s", 1)]) == 1 and lay(1, []) == -1 and lay(1, [("s", 0)]) == -1,
        f"{label}: a prior and a parity of one name reaching it other-than, is-not: its possibling a 0, a between; is, or none reaching it: its possibling the prior's other-than")

# ---- 6 ---------------------------------------------------------------------------------------------------------------
print("6 · A spiral of one: its pair with its moment, and with the moment dropped:")
soc, routes = spiral(1, (1,), "A")
x = []
for _ in range(17):
    x.append(dict(soc[("A", 1)][0])["s"])
    soc = OTHER["_17_next_existing"](soc, routes)
pairs = [(x[m], x[m + 1]) for m in range(16)]
say(all(other_than((pairs[m], m), (pairs[k], k)) for m in range(16) for k in range(16) if m != k),
    "a pair with its moment, sixteen moments: other-than at all moments, no again")
say(all(not other_than(pairs[m], pairs[m + 4]) for m in range(12)) and all(other_than(pairs[m], pairs[m + k]) for m in range(12) for k in (1, 2, 3)),
    "with the moment dropped, a pair four moments on is-not other-than, and one, two or three on is: a round's again is the moment dropped, a fixing")

# ---- 7 ---------------------------------------------------------------------------------------------------------------
print("7 · The places of the word dissolving, *alike*:")


def places(paths):
    n = f = 0
    for p in paths:
        k = len(re.findall(r"(?i)\balike\b", open(p, encoding="utf-8").read()))
        n, f = n + k, f + (k > 0)
    return n, f


ln, lf = places(glob.glob(os.path.join(ROOT, "*_v*.md")))
gn, gf = places(glob.glob(os.path.join(ROOT, "gathering-value", "*.md")))
nn = open(os.path.join(ROOT, "gathering-value", "Natural_Naming.md"), encoding="utf-8").read()
m = re.search(r"The living files have \*alike\* in (\d+) places of (\d+) files", nn)
say(bool(m) and (int(m.group(1)), int(m.group(2))) == (ln, lf),
    f"the living files have it at {ln} places of {lf} files, as Natural Naming's gathering file says them; the gathering files at {gn} places of {gf}")


def outside_italics(t):
    return re.sub(r"\*[^*\n]*\*", "", t.replace("**", ""))


HERE = os.path.join(ROOT, "incoming", "v411illustrating")
pages = [p for p in glob.glob(os.path.join(HERE, "*.md")) if re.search(r"(?i)\balike\b", outside_italics(open(p, encoding="utf-8").read()))]


def tool_words(p):
    """An instrument's strings, past a quotation in italics and past a living file's sentence it looks for, said(...)."""
    import ast
    tree = ast.parse(open(p, encoding="utf-8").read())
    looked_for = {id(a) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "said" for a in n.args}
    return " ".join(outside_italics(n.value) for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in looked_for)


tools = [p for p in glob.glob(os.path.join(HERE, "instruments", "*.py"))
         if os.path.basename(p) not in (os.path.basename(__file__), "the_words_resolved_out_of_this_session_s_naming.py") and re.search(r"(?i)\balike\b", tool_words(p))]
say(not pages and not tools, "this session's own folder has it at no place, past a quotation in italics, a living file's sentence an instrument looks for, "
    "this instrument's own lines and the words resolved out")

print(f"\n{'all is' if not bad else f'{bad} is-not'}")
