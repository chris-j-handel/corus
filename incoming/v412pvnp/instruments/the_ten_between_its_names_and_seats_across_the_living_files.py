"""The ten between, its names and its seats across the living files: a crosswalk for v410euler, v409mgr and v412pvnp.

Usage, from the set's root:
  python3 -I incoming/v412pvnp/instruments/the_ten_between_its_names_and_seats_across_the_living_files.py .

v412pvnp's own program. It opens, and writes none of: Natural Naming's 4.9, Resolving the Hard Problem Registry's ten
parts, the Equilibria Registry's ten parts of its FOUR, Natural Intelligence's five fixings, and v410euler's page of
Euler's universe as ten. A row of the ten is keyed by the unchangeable's last word, its fixing: place, behind, side, beat,
cut, end, last, magnitude, value and store. It says a line apiece: is, is-not or found. It ends at once.
"""
import glob, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
KEYS = ("place", "behind", "side", "beat", "cut", "end", "last", "magnitude", "value", "store")


def latest(stem):
    f = max(glob.glob(os.path.join(ROOT, stem + "_v*.md")), key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return os.path.basename(f), open(f, encoding="utf-8").read()


def join(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def key_of(name):
    return re.findall(r"[\w-]+", name.lower())[-1]


lines = []
def say(kind, text):
    lines.append(kind)
    print(f"{kind:8}{text}")


# 1 · Natural Naming 4.9: one name each, a changing and an unchangeable fixing it
nn_file, nn = latest("Exhibit_TWENTY_Natural_Naming")
at = [m.start() for m in re.finditer(r"## 4\.9 Ten unchangeables, one name each", nn)][-1]
block = nn[at:nn.find("## 4.10", at)]
ten = {}
for m in re.finditer(r"^- \*\*(.+?)\*\*(.*?)(?=^- \*\*|\Z)", block, re.M | re.S):
    b = re.search(r"\*b\* (\d+)-[\w-]+ · (\d+)-[\w-]+, (\w+)", m.group(2))
    changing, fixing = re.match(r"(an? [\w-]+) fixed (?:as|from|to) (.+)", m.group(1)).groups()
    ten[key_of(m.group(1))] = {"name": m.group(1), "names": (int(b.group(1)), int(b.group(2))), "binary": b.group(3),
                               "changing": changing, "fixing": fixing}
ok = sorted(ten) == sorted(KEYS) and all(v["names"][1] == v["names"][0] + 8 for v in ten.values())
ok &= "Each of ten unchangeables has one name: a changing, and an unchangeable fixing it." in block
say("is" if ok else "is-not",
    f"{nn_file}, 4.9: ten unchangeables, *one name each*, *a changing, and an unchangeable fixing it*, its names eight "
    "apart. A name split at *fixed*, its living word and its fixed word: " +
    "; ".join(f"{ten[k]['changing']} | {ten[k]['fixing']}" for k in KEYS) + ".")

# 2 · Resolving the Hard Problem Registry: its ten parts, and the hard problems at them
hp_file, hp = latest("Exhibit_TWENTY-TWO_Resolving_the_Hard_Problem_Registry")
parts = [(m.start(), m.group(1), m.group(2)) for m in re.finditer(r"^# (\d+) (.+?) — (\d+)-", hp, re.M)]
heads = {m.start(): m for m in re.finditer(r"^# \d+ .+$", hp, re.M)}
hp_rows = {}
for pos, num, name in parts:
    nxt = min([p for p in heads if p > pos] + [len(hp)])
    entries = re.findall(r"^## \d+\.\d+ (.+?) · \d+$", hp[pos:nxt], re.M)
    hp_rows[key_of(name)] = {"name": name, "count": len(entries), "entries": entries}
total = sum(v["count"] for v in hp_rows.values())
ok = sorted(hp_rows) == sorted(KEYS) and total == 255 and "P versus NP" in hp_rows["place"]["entries"]
say("is" if ok else "is-not",
    f"{hp_file}: its ten parts seat {total} hard problems: " + "; ".join(f"{k} {hp_rows[k]['count']}" for k in KEYS) +
    f". P versus NP at a place, one of {hp_rows['place']['count']}.")

# 3 · the Equilibria Registry: its ten parts of FOUR, and the conceptions at them
eq_file, eq = latest("Exhibit_TWENTY-EIGHT_Equilibria_Registry")
eq_rows = {}
for m in re.finditer(r"^## 4\.(\d+) (.+?), (\d+) observings$", eq, re.M):
    nxt = eq.find("\n## ", m.end())
    found_entries = len(re.findall(r"^- \*\*[A-Z]+\d+\*\* · ", eq[m.end():nxt], re.M))
    eq_rows[key_of(m.group(2))] = {"name": m.group(2), "count": int(m.group(3)), "entries": found_entries}
total_eq = sum(v["count"] for v in eq_rows.values())
ok = sorted(eq_rows) == sorted(KEYS) and all(v["count"] == v["entries"] for v in eq_rows.values()) and total_eq == 63
say("is" if ok else "is-not",
    f"{eq_file}: its ten parts seat {total_eq} conceptions of equilibria, a heading's number its entries: " +
    "; ".join(f"{k} {eq_rows[k]['count']}" for k in KEYS) + ".")

# 4 · v410euler's ten rows: a piece a row, its between 4.9's name word for word
eu_path = os.path.join(ROOT, "incoming", "v410euler", "Euler_s_universe_ten_between_its_dead_truth_and_its_living_intelligence.md")
eu = open(eu_path, encoding="utf-8").read()
eu_rows = {}
for m in re.finditer(r"^\| (.+?) \| (.+?) \| (.+?) · \*(\d+)-[\w-]+ · (\d+)-[\w-]+, (\w+)\* \| (.+?) \| (.+?) \|$", eu, re.M):
    eu_rows[key_of(m.group(3))] = {"piece": m.group(1), "between": m.group(3), "names": (int(m.group(4)), int(m.group(5)))}
ok = sorted(eu_rows) == sorted(KEYS) and all(eu_rows[k]["between"] == ten[k]["name"] and eu_rows[k]["names"] == ten[k]["names"] for k in KEYS)
say("is" if ok else "is-not",
    "v410euler's page of Euler's universe as ten: a piece a row, none twice, its between 4.9's name word for word: " +
    "; ".join(f"{eu_rows[k]['piece']} at {k}" for k in KEYS) + ".")

# 5 · one row whose changing is other-than at the three living files
other = []
for k in KEYS:
    words = {"4.9": ten[k]["changing"], "TWENTY-TWO": hp_rows[k]["name"].split(" fixing ")[0].lower(),
             "TWENTY-EIGHT": eq_rows[k]["name"].split(" fixing ")[0].lower()}
    if len(set(words.values())) > 1:
        other.append((k, words))
same_verb = all(" fixing " in hp_rows[k]["name"] and " fixing " in eq_rows[k]["name"] and " fixed " in ten[k]["name"] for k in KEYS)
say("found" if other and same_verb else "is-not",
    "At " + ", ".join(k for k, _ in other) + ", the name's living word is other-than at the living files: " +
    "; ".join(f"{f} *{w}*" for k, ws in other for f, w in ws.items()) +
    ". Observing is 7-now-observing's word, and the row's names are 2 and 10. At the other nine the living word is one at "
    "all three; 4.9 says *fixed*, and the two registries *fixing*.")

# 6 · two of Natural Intelligence's five fixings at a row, by the living files' own words
ni_file, ni = latest("Natural_Intelligence")
said = {
    "beat": [("4.9", "a rate fixed as a common beat", block),
             ("TWENTY-EIGHT", "A common clock is a seventh way, a sequencing fixing to one beat.", eq),
             ("Natural Intelligence", "A common beat is a clock over changing, a second now beside a first.", ni)],
    "store": [("TWENTY-TWO", "a same-existing fixing as a store, a between fixing as a cut, three where a parity going along has "
               "three destinations, parking, storing, or a cutting from its account; and its build is a record itself", hp),
              ("Natural Intelligence", "A record beside a thing is a prior as if now.", ni)],
}
ok = all(text in where for rows in said.values() for _, text, where in rows)
say("found" if ok else "is-not",
    "Two of Natural Intelligence's five fixings sit at a row by the living files' own words: *a common beat* at a sequencing "
    "fixed to one beat, 4.9's *a rate fixed as a common beat* and the Equilibria Registry's *a common clock is a seventh way*; "
    "*a record* at the row of a store, with a place and a cut, Resolving the Hard Problem Registry's *its build is a record "
    "itself*. A ground, a fixing form and a total: at no row by their own words yet.")

# 7 · the method's three primes at the rows
fold = {n: 18 - n for n in (3, 5, 7)}
rows_at = {n: [k for k in KEYS if n in ten[k]["names"] or fold[n] in ten[k]["names"]] for n in fold}
meet = [n for n in fold if fold[n] == n + 8]
say("found" if meet == [5] and set(rows_at[3]) == set(rows_at[7]) else "is-not",
    "The method's three primes fold the 17 names at 9, 3 at 15, 5 at 13 and 7 at 11, and the ten pair names eight apart. "
    f"The fold and the eight apart are one pair at 5 and 13 alone, the rows of {join(eu_rows[k]['piece'] for k in rows_at[5])}; 7 at 11 joins the rows "
    f"of {join(eu_rows[k]['piece'] for k in rows_at[7])}, and 3 at 15 the same {len(rows_at[3])} another way: five rows of "
    "the ten at the three primes, as they are at v410euler's page.")

print()
print(f"{lines.count('is')} lines is, {lines.count('found')} found, {lines.count('is-not')} is-not.")
