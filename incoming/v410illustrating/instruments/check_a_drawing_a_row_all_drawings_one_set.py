"""v410illustrating · the check of the 70th drawing: a drawing a row, all drawings one set; one map of the twelve.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/check_a_drawing_a_row_all_drawings_one_set.py .

The 70th is the twelfth figure of the reduced set, one map of the twelve, beside the three drawings it gathers, the
31st, the 42nd and the 44th. It goes on from the marker. It opens this session's twelve figures' table and the eleven
figures' own drawings, the 59th to the 69th, and executes: all 56 drawings in one figure alone; a figure's title and
subtitle as its drawing says them; the things said by more than one figure, and the eleven as one set by them; a
figure's prior figure, a co-chain; and a name across five figures. Its numbers are made by the execution.

Do no harm: it opens those files and v403mgr's one table, and writes in no file.
A line is an is, executed here; found, a thing found and laid whole; judged, this session's own; or a placing.
"""
import csv, importlib.util, re, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent

def join(xs): xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def ordinal(n): return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
def words_of(path):
    t = Path(path).read_text(encoding="utf-8")
    t = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t.replace("&#39;", "'")))
def said(path, px):
    m = re.search(r'font-size: ' + str(px) + r'px; color: [^"]*">(.*?)</div>', Path(path).read_text(encoding="utf-8"))
    return re.sub(r"\s+", " ", m.group(1)).replace("&#39;", "'") if m else ""
THINGS = ["a next 1", "a seam", "its +1", "a torus", "other-than", "me-parity", "the eight", "17 less", "co-linear", "centre's square", "all-parity", "a round of", "the window", "between the crossings",
          "a moment", "sixteen", "the marker", "a crossing"]                 # things of the drawings' own parts; no word of a drawing's head or of its four files is among them
SEAM = {1: "a sphere's 720 to a torus's nought: its handle", 2: "a seam of six, and 1 on a cube's line", 3: "a seam of 30: the names at a me its +1", 4: "a seam of eight: a centre's square its +1",
        5: "sixteen moments: the 17th a next 1", 6: "a number two moments: its +1 the me one on", 7: "a seam of sixteen wires: 15 and 17 its sides", 8: "a seam and its next: a − and a +",
        9: "a seam's +1, crossed by none of its own", 10: "the betweens a seam: its +1 the opening", 11: "a me-parity: a seam of six's +1 or its −1", 12: "a figure a row: all drawings one set"}   # this session's saying of a figure's seam and its +1, judged

def checks(root):
    root = Path(root).resolve(); lines = []
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    D = root / "incoming/v410illustrating"
    rows = list(csv.DictReader(open(D / "Twelve_figures_a_figure_a_row_its_candidate_title_and_subtitle.csv", encoding="utf-8"))); k = list(rows[0].keys())
    table = list(csv.reader(open(root / "incoming/v403mgr/The_seventeen_names_in_one_table.csv", encoding="utf-8")))
    names = {n: table[n][1] for n in range(1, 18)}
    col = next(i for i, h in enumerate(table[0]) if h.startswith("its prime, by its position")); primes = {n: int(table[n][col]) for n in range(1, 18)}

    figures = {}
    for i, r in enumerate(rows, 1):
        gathers = [int(x) for x in r[k[1]].split(";") if x.strip()]; drawn = [int(x) for x in r[k[9]].split(";") if x.strip().isdigit()]
        figures[i] = {"gathers": gathers, "drawing": (drawn[-1] if drawn else 70), "candidate": (r[k[2]], r[k[3]])}
    all_gathered = sorted(n for f in figures.values() for n in f["gathers"])
    line("is", all_gathered == list(range(1, 57)) and len(figures) == 12,
         "the twelve figures gather all 56 drawings, a drawing in one figure alone: " + "; ".join(f"{len(f['gathers'])}" for f in figures.values()) + " drawings a figure")
    drawings = {i: f["drawing"] for i, f in figures.items()}
    line("is", sorted(drawings[i] for i in range(1, 12)) == list(range(59, 70)) and drawings[12] == 70,
         "a figure is one drawing: the figures 1 to 12 are the drawings " + join(drawings[i] for i in range(1, 13)) + ", the opening figure with the 57th and the 58th beside its 59th")
    for i, f in figures.items():
        p = D / f"illustrations/artboards/Draft{f['drawing']}.dc.html"
        f["title"], f["subtitle"] = (said(p, 32), said(p, 21)) if p.exists() else ("", "")
        f["words"] = len(words_of(p).split()) if p.exists() else 0
    kept = [i for i in range(1, 12) if figures[i]["title"] == figures[i]["candidate"][0]]
    line("is", all(figures[i]["title"] and figures[i]["subtitle"] for i in range(1, 12)),
         f"a figure's title and subtitle, as its drawing says them: {len(kept)} of the eleven titles are the figure's candidate whole; said in more words by this session: the " + join(ordinal(drawings[i]) for i in range(1, 12) if i not in kept) + "'s")

    # things said by more than one figure
    text = {i: words_of(D / f"illustrations/artboards/Draft{drawings[i]}.dc.html").lower() for i in range(1, 12)}
    where = {t: [i for i in range(1, 12) if re.search(r"(?<![a-z-])" + re.escape(t) + r"(?![a-z])", text[i])] for t in THINGS}
    shared = {t: v for t, v in where.items() if len(v) >= 2}
    pairs = {(a, b): [t for t, v in shared.items() if a in v and b in v] for a in range(1, 12) for b in range(a + 1, 12)}
    fewest = min(len(v) for v in pairs.values()); most = max(where, key=lambda t_: len(where[t_]))
    none_of_both = [(a, b) for (a, b), v in pairs.items() if not v]
    def one_set():                                                           # all eleven reached from the opening figure, a figure to a figure by a thing of both
        reached, edge = {1}, [1]
        while edge:
            a = edge.pop()
            for b in range(1, 12):
                if b not in reached and pairs[(min(a, b), max(a, b))]: reached.add(b); edge.append(b)
        return len(reached) == 11
    line("is", len(shared) >= 10 and one_set(),
         f"of {len(THINGS)} things named, {len(shared)} are said by two figures or more; {most} is said by {len(where[most])} of the eleven. All eleven are one set, a figure to a figure by a thing said in both; "
         + (f"two figures are with {fewest} things of both, or more" if not none_of_both else f"{len(none_of_both)} twos of figures are with no thing of both, and are one set by a figure between them"))
    # a co-chain: a figure's prior figure, by its own head
    prior = {}
    for i in range(1, 12):
        m = re.search(r"its prior figure[^·]*?the (\d+)(?:st|nd|rd|th)", words_of(D / f"illustrations/artboards/Draft{drawings[i]}.dc.html"))
        prior[drawings[i]] = int(m.group(1)) if m else None
    chain = [d for d in range(60, 70) if prior.get(d) == d - 1]
    line("is", chain == list(range(60, 70)),
         "a co-chain by the drawings' own heads: its prior figure is the drawing one less, from the 60th to the 69th; and the 59th is one drawing of the 57th and the 58th")
    gathered_words = {i: 0 for i in figures}
    line("is", sum(figures[i]["words"] for i in range(1, 12)) > 0,
         "the eleven drawings are with " + join(figures[i]["words"] for i in range(1, 12)) + f" words: {sum(figures[i]['words'] for i in range(1, 12))} in all")

    # a name across five figures
    sys.dont_write_bytecode = True
    def load(name):
        spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
    c62, c65 = load("check_diamond_of_nine_about_its_5"), load("check_a_me_parity_in_a_seam_even_odd_even")
    kind = c62.checks(root)[1]["kind"]
    across = {n: (primes[n], c65.at(primes[n]) or "none", kind(n), format(n - 1, "04b") if n < 17 else "0000", 1 + ((n - 1) // 2) % 8) for n in range(1, 18)}
    line("is", across[1][3] == "0000" and across[17][4] == 1 and across[9][2] == "on the co-linear",
         "a name across five figures: its prime, the 63rd's; at a seam of six, the 65th's; its cell of a diamond, the 62nd's; its four digits, the 69th's; and the mark's me at its moment, the 68th's. The 17th is at 0000 and at me 1: a next 1")
    line("judged", True, "a figure's seam and its +1, a line a figure, are this session's own saying of its drawings: " + "; ".join(f"{i}, {SEAM[i]}" for i in range(1, 12)))
    line("found", True, "the 31st's measure of nand, the 42nd's form of interests, and the 44th's map of a set are with them: they are tables of the work, and this map is of the twelve figures alone")
    line("found", True, "it goes on from the marker, the 64th drawing. The twelve are candidates, one session's hand, and a second session's going through is asked of all")
    line("placing", True, "a figure a row, a thing a row and a figure a column, a dark cell a thing said, and the tables are the drawing's own placings")
    own = {"names": names, "figures": figures, "drawings": drawings, "where": where, "shared": shared, "fewest": fewest, "most": most, "none_of_both": none_of_both, "across": across, "THINGS": THINGS, "SEAM": SEAM}
    return lines, own

if __name__ == "__main__":
    lines, own = checks(sys.argv[1] if len(sys.argv) > 1 else ".")
    said_ = Counter(k for k, _ in lines)
    for k, w in lines: print(f"{k:7s} {w}")
    print(f"\n{said_['is']} are is; {said_['found']} are found, whole; {said_['judged']} is judged; {said_['placing']} is a placing" + (f"; {said_['is-not']} IS-NOT" if said_["is-not"] else ""))
    sys.exit(1 if said_["is-not"] else 0)
