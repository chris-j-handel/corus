"""v411illustrating · Exhibit ONE's code re-said by other-than alone: a partner's asking of 29 November executed.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/exhibit_one_s_code_re_said_by_other_than_alone.py .
  python3 -I incoming/v411illustrating/instruments/exhibit_one_s_code_re_said_by_other_than_alone.py . --say

The asking, as said: *there is only other-than is-or-is-not?* This instrument opens Exhibit ONE's living file, goes
through its code as code, and re-says all its comparisons by one question, other_than(a, b), with its is, and with its
is-not as `not other_than(a, b)`. It executes the re-said code beside the living code and lays a line apiece: is or
is-not. With --say it lays the re-said code, too. It writes no file.

What is executed here, a line apiece:
  1  The code's comparisons, gone through as code: how many, of what kinds, and all of two sides.
  2  The code re-said: no comparison in it but the one question, other-than, is-or-is-not.
  3  The re-said code beside the living code: spirals of 1 to 10 mes at all openings, and two universes of mes
     observing one another, at newborns 2 to 13, three ways; the two codes' moments other-than at no moment.
  4  At a comparison's is-not the code lays a 0, a between; at its is, an inverting, the prior's other-than.
  5  A spiral of one, its pair of priors with its moment: other-than at all moments. With the moment dropped, a pair
     four moments on is-not other-than: a round's again is of the moment dropped, a fixing.
  6  The places of the word dissolving, alike, in the living files and the gathering files at ROOT, beside the number
     Natural Naming's gathering file says; and none in this session's own folder past a quotation in italics.

A parity in the code is +1, 0 or −1, as the code lays it; a parity's + re-said is a parity is-not other-than +1. The
universe of the is: the openings and moments stepped here.
"""
import ast, glob, itertools, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
SAY = "--say" in sys.argv


def the_living_code(root):
    f = max(glob.glob(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v*.md")),
            key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return os.path.basename(f), re.search(r"```python\n(.*?)```", open(f, encoding="utf-8").read(), re.S).group(1)


NAME, CODE = the_living_code(ROOT)
TREE = ast.parse(CODE)


def other_than(a, b):
    return a != b


class ByOtherThanAlone(ast.NodeTransformer):
    """A comparison of two sides re-said by the one question: other_than(a, b), its is; not other_than(a, b), its is-not."""

    def visit_Compare(self, node):
        self.generic_visit(node)
        assert len(node.ops) == 1, "a comparison of more than two sides"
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
            return isnot(ask(a, ast.Constant(None)))                 # a name received to now: is-not other-than none
        if isinstance(op, ast.In):                                    # a route of the society: is-not other-than all
            k = ast.Name("_k", ast.Load())
            gen = ast.GeneratorExp(elt=ask(a, k), generators=[ast.comprehension(target=ast.Name("_k", ast.Store()), iter=b, ifs=[], is_async=0)])
            return isnot(ast.Call(func=ast.Name("all", ast.Load()), args=[gen], keywords=[]))
        raise ValueError(f"a comparison this instrument has no re-saying for: {ast.unparse(node)}")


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
print(f"1 · {NAME}, its code gone through as code:")
compares = [n for n in ast.walk(TREE) if isinstance(n, ast.Compare)]
kinds = {}
for n in compares:
    kinds[type(n.ops[0]).__name__] = kinds.get(type(n.ops[0]).__name__, 0) + 1
words = {"NotEq": "other-than", "Eq": "is-not other-than", "Gt": "a parity's +", "Is": "a name received to now", "In": "a route of the society"}
say(all(len(n.ops) == 1 for n in compares) and set(kinds) <= set(words),
    f"{len(compares)} comparisons, all of two sides: " + ", ".join(f"{kinds[k]} {words[k]}" for k in words if k in kinds))

# ---- 2 ---------------------------------------------------------------------------------------------------------------
print("2 · The code re-said by other-than alone:")
RESAID = ByOtherThanAlone().visit(ast.parse(CODE))
comparisons_in_it = [n for n in ast.walk(RESAID) if isinstance(n, ast.Compare)]
asks = [n for n in ast.walk(RESAID) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "other_than"]
say(not comparisons_in_it and len(asks) == len(compares),
    f"no comparison in it but one question, other_than, at {len(asks)} places, its is-not by a not")
LIVING, OTHER = compiled(ast.parse(CODE), "exhibit_one_living"), compiled(RESAID, "exhibit_one_re_said")
if SAY:
    print("\n" + ast.unparse(RESAID) + "\n")

# ---- 3 ---------------------------------------------------------------------------------------------------------------
print("3 · The re-said code beside the living code, a moment at a time:")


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


stepped, openings, other = 0, 0, 0
for n in range(1, 11):
    for o in itertools.product((1, -1), repeat=n):
        m = both_step(*spiral(n, o, "A"), 4 * n + 4)
        openings += 1
        stepped += m or 0
        other += m is None
say(other == 0, f"spirals of 1 to 10 mes at all {openings:,} openings, {stepped:,} moments: the two codes' moments other-than at no moment")
newborns = [2, 3, 5, 7, 11, 13]
one_minus = lambda n: tuple(-1 if i == 0 else 1 for i in range(n))
stepped2, ways, other2 = 0, 0, 0
for p, q in itertools.permutations(newborns, 2):
    for way in ("side by side", "one observing", "both observing"):
        sa, ra = spiral(p, one_minus(p), "A")
        sb, rb = spiral(q, one_minus(q), "B")
        routes = {**ra, **rb}
        if way != "side by side":
            routes[(("A", 1), 10)] = ("B", 1)
        if way == "both observing":
            routes[(("B", 1), 10)] = ("A", 1)
        m = both_step({**sa, **sb}, routes, 4 * p * q + 2 * (p + q))
        ways += 1
        stepped2 += m or 0
        other2 += m is None
say(other2 == 0, f"two universes of mes observing one another, newborns 2 to 13, {ways} ways, {stepped2:,} moments: other-than at no moment")

# ---- 4 ---------------------------------------------------------------------------------------------------------------
print("4 · A comparison's is-not lays a 0, and its is an inverting:")
for code, label in ((LIVING, "the living code"), (OTHER, "the re-said code")):
    lay = lambda prior, got: dict(code["_1_now_existing"]([("s", prior)], got)[0])["s"]
    say(lay(1, [("s", 1)]) == 0 and lay(-1, [("s", -1)]) == 0
        and lay(1, [("s", -1)]) == -1 and lay(-1, [("s", 1)]) == 1 and lay(1, []) == -1 and lay(1, [("s", 0)]) == -1,
        f"{label}: a prior and a received parity other-than, is-not: a 0 laid, a between; is, or none received: the prior's other-than laid")

# ---- 5 ---------------------------------------------------------------------------------------------------------------
print("5 · A spiral of one: its pair with its moment, and with the moment dropped:")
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

# ---- 6 ---------------------------------------------------------------------------------------------------------------
print("6 · The places of the word dissolving, alike:")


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
tools = [p for p in glob.glob(os.path.join(HERE, "instruments", "*.py"))
         if os.path.basename(p) != os.path.basename(__file__) and re.search(r"(?i)\balike\b", open(p, encoding="utf-8").read())]
say(not pages and not tools, "this session's own folder has it at no place, past a quotation in italics and this instrument's own lines")

print(f"\n{'all is' if not bad else f'{bad} is-not'}")
