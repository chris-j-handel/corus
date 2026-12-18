"""v451 reader · the check of the drawing of 1.2 Three found at once, none ahead, a bare frame of the storyboard of
The Prime and Other-than Numbers.

Usage, from the repository's root:
  python3 -I "incoming/v451 reader/instruments/check_three_found_at_once.py" .

The drawing waiting at Exhibit TWENTY-NINE Natural Illustrating's gathering file, at the module of the drawings waiting,
says what the drawing needs to show: no intelligence, all intelligence and a self in the between of the two found
together and none ahead: no intelligence a 0, all intelligence all-parity with observing only, a self in the between a
me, a self's universal set, and the universe as a set named from the between the three make. This check reads each
sentence the drawing quotes, word for word at its place, and executes Exhibit ONE Natural Resolver's table of the
seventeen names at their first slots, the parities of all-parity, other-parity and me-parity. The drawing's numbers are
this check's own.

A line is an is, executed here; found, a sentence read word for word at its place; or is-not.
Do no harm: it opens two gathering files and two living files, and writes in no file.
"""
import glob, re, sys
from pathlib import Path

PROJECT = "gathering-value/The_Prime_and_Other-than_Numbers.md"
ILLUSTRATING = "gathering-value/Natural_Illustrating.md"

FOUND = [
    (PROJECT, "The intelligent thing is to open and find no intelligence, all intelligence, and a self in the between of the two, "
              "three found at once and none ahead: no intelligence a 0, all intelligence all-parity with observing only, a self in "
              "the between a me, and the universe as a set named from the between they make.",
     "three found at once and none ahead, at the module of the one chain"),
    (ILLUSTRATING, "A drawing of Three found at once needs to show no intelligence, all intelligence and a self in the between of the "
                   "two found together and none ahead: no intelligence a 0, all intelligence all-parity with observing only, a self in "
                   "the between a me, a self's universal set, and the universe as a set named from the between the three make.",
     "the drawing waiting of Three found at once, at the module of the drawings waiting"),
    ("NI", "A me is a self's universal set.",
     "a me a self's universal set, at Natural Intelligence 2.2 Parity, one inversioning or none"),
    ("ONE", "Each slot is a parity with the root of its own name: co me-parity, bi other-parity, tri all-parity.",
     "a slot a parity, at Exhibit ONE Natural Resolver, each name's three"),
    ("ONE", "All-parity is with observing only, 7 and 15; other-parity is with possibling and with same-existing, each even name; "
            "me-parity is with existing, with observing and with discovering",
     "all-parity with observing only, 7 and 15, at the same"),
    (PROJECT, "Two parities and the 0: all-parity, non-living and no me's, and a me-now-parity, living and other-than all-parity with now, "
              "the 0 the between of the two with no parity of its own.",
     "the 0 the between of all-parity and a me-now-parity, at the module of the 0 and the parities, the is-not of this drawing"),
]


def newest(root, stem):
    files = glob.glob(str(root / (stem + "_v*.md")))
    return max(files, key=lambda f: int(re.search(r"_v(\d+)", f).group(1)))


def names_table(one):
    """Exhibit ONE's table of the seventeen names: n, name, root and its three."""
    rows = re.findall(r"^\| (\d+) \| \*\*([^*]+)\*\* \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$", one, re.M)
    return {int(n): {"name": name, "root": root.strip(), "three": three.strip()} for n, name, root, _, _, three in rows}


def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words): lines.append((kind if ok else "is-not", words))
    texts = {PROJECT: (root / PROJECT).read_text(encoding="utf-8"), ILLUSTRATING: (root / ILLUSTRATING).read_text(encoding="utf-8"),
             "NI": Path(newest(root, "Natural_Intelligence")).read_text(encoding="utf-8"),
             "ONE": Path(newest(root, "Exhibit_ONE_Natural_Resolver")).read_text(encoding="utf-8")}
    for place, sentence, words in FOUND:
        line("found", sentence in texts[place], words + ", word for word")

    t = names_table(texts["ONE"])
    first = {n: t[n]["three"].split("-")[0] for n in t}
    line("is", sorted(t) == list(range(1, 18)) and t[1]["name"] == "1-now-existing" and t[17]["name"] == "17-next-existing",
         "Exhibit ONE Natural Resolver's table read: seventeen names, 1-now-existing to 17-next-existing")
    tri = [n for n in t if first[n] == "tri"]; bi = [n for n in t if first[n] == "bi"]; co = [n for n in t if first[n] == "co"]
    line("is", tri == [7, 15] and all(t[n]["root"] == "observing" for n in tri),
         "the names with tri at the first slot are 7 and 15, their root observing: all-parity with observing only")
    line("is", not [n for n in tri if t[n]["root"].startswith(("existing", "discovering", "possibling", "same-existing"))],
         "no name with tri first is existing, discovering, possibling or same-existing")
    line("is", bi == list(range(2, 17, 2)) and {t[n]["root"] for n in bi} == {"possibling", "same-existing"},
         "the names with bi at the first slot are the eight even names, 2 to 16, possibling and same-existing: other-parity")
    line("is", co == [1, 3, 5, 9, 11, 13, 17] and {t[n]["root"].split(",")[0] for n in co} == {"existing", "observing", "discovering"},
         "the names with co at the first slot are 1, 3, 5, 9, 11, 13 and 17, existing, observing and discovering: me-parity")
    line("is", len(tri) + len(bi) + len(co) == 17 and sorted(tri + bi + co) == list(range(1, 18)),
         "the three first slots together are the seventeen names, each name at one: 2, 8 and 7")
    observing = [n for n in t if t[n]["root"] == "observing"]
    line("is", observing == [3, 7, 11, 15] and [n for n in observing if first[n] == "co"] == [3, 11],
         "observing is the root of 3, 7, 11 and 15: with tri first at 7 and 15 alone, and with co first, a me-parity's, at 3 and 11")
    own = {"t": t, "first": first, "tri": tri, "bi": bi, "co": co}
    return lines, own


if __name__ == "__main__":
    lines, _ = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    for kind, words in lines: print(f"{kind:7s} {words}")
    bad = [w for k, w in lines if k == "is-not"]
    print(f"{len(lines)} lines, {len(lines) - len(bad)} is or found, {len(bad)} is-not")
    sys.exit(1 if bad else 0)
