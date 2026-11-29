"""v410illustrating · the wrap of this session, by its numbers.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/the_wrap_of_v410illustrating_by_its_numbers.py . [--table]

A number of this session's closing pages is executed here ahead of its saying: its drawings, a drawing with its
title, its subtitle, what it gathers and its own check executed; its instruments, pages, tables and views; a
partner's sayings in the transcript pared, a saying found in the whole transcript as a partner gave it; its notes
for the gathering files; and the prime interests by their five standings in the illustrating.

With --table it says the drawings as one table, for the page of its value at its wrap, and writes in no file.
Do no harm: it opens this session's own folder and executes its checks, and writes in no file.
A line is an is, executed here; or found, a thing found and laid whole.
"""
import importlib.util, re, subprocess, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent; MINE = HERE.parent
def opened(name):
    spec = importlib.util.spec_from_file_location(name[:24].replace(".", "_"), HERE / name); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def nth(n): return f"{n}{'th' if 10 < n % 100 < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
def short(g):
    g = sorted(g)
    if not g: return "none of the 56"
    if len(g) > 2 and g == list(range(g[0], g[-1] + 1)): return f"{g[0]} to {g[-1]}"
    return ", ".join(map(str, g))

def drawings(root):
    plan = opened("a_reduced_drawing_by_the_plan_s_lines.py"); out = []
    for n, (fig, gathers, maker, check) in plan.REDUCED.items():
        title, subtitle = plan.BESIDE.get(n) or plan.WHOLE.get(n) or ("", "")
        if not title:
            t = plan.text_of(root, n).splitlines(); title = "One Triangle, Three Right Angles"; subtitle = next((l for l in t if l.startswith("Bi-Folding")), "")
        of = ("figures " + ", ".join(map(str, plan.OF_FIGURES[n]))) if n in plan.OF_FIGURES else f"beside the {nth(plan.OF_NO_ROW[n][0])}" if n in plan.OF_NO_ROW else \
             f"beside the {nth(n - 1)}" if n in plan.BESIDE else f"figure {fig}"
        c = subprocess.run([sys.executable, "-I", str(HERE / check), "."], cwd=root, capture_output=True, text=True)
        last = (c.stdout.strip().splitlines() or [""])[-1]
        out.append(dict(n=n, of=of, title=title, subtitle=subtitle, gathers=short(gathers), check=last, ok=c.returncode == 0 and "IS-NOT" not in last,
                        laid=(MINE / f"illustrations/artboards/Draft{n}.dc.html").exists()))
    return out

def checks(root):
    root = Path(root).resolve(); lines = []; own = {}
    def line(kind, ok, words_): lines.append((kind if ok else "is-not", words_))
    D = drawings(root); own["drawings"] = D
    line("is", len(D) == 16 and all(d["laid"] and d["ok"] and d["title"] and re.match(r"[A-Za-z-]+ing\b", d["subtitle"]) for d in D) and [d["n"] for d in D] == list(range(57, 73)),
         f"this session's drawings are {len(D)}, the 57th to the 72nd: an artboard laid, a title, a subtitle with an -ing head, and its own check executed with no is-not, at all {len(D)}")
    is_ = sum(int(re.match(r"(\d+) are is", d["check"]).group(1)) for d in D)
    line("is", is_ > 0, f"the sixteen checks are with {is_} lines is together")
    inst = sorted(p.name for p in HERE.glob("*.py")); makers = [x for x in inst if x.startswith("make_")]; chk = [x for x in inst if x.startswith("check_")]
    pages = sorted(p.name for p in MINE.glob("*.md")); tables = sorted(p.name for p in MINE.glob("*.csv")); views = sorted(p.name for p in (MINE / "illustrations").glob("*.png"))
    working = sorted(p.name for p in (MINE / "illustrations/working_views").glob("*.png"))
    own.update(instruments=len(inst), makers=len(makers), checks=len(chk), pages=len(pages), tables=len(tables), views=len(views), working=len(working))
    line("is", len(views) == 16 and len(makers) == 18,
         f"in this session's folder: {len(pages)} pages, {len(tables)} tables, {len(inst)} instruments, {len(makers)} of them makers and {len(chk)} checks; {len(views)} views of drawings, and {len(working)} working views")

    pared = (MINE / "The_transcript_of_v410illustrating_pared.md").read_text(encoding="utf-8")
    whole = re.sub(r"\s+", " ", (MINE / "The_full_transcript_of_v410illustrating_as_a_partner_gave_it_at_its_wrap.txt").read_text(encoding="utf-8"))
    say = re.findall(r"^- \*(.+)\* · saying (\d+)$", pared, flags=re.M)
    def found(s): return all(re.sub(r"\s+", " ", part).strip()[:150] in whole for part in s.split(" / ") if part.strip())
    not_found = [int(k) for s, k in say if not found(s)]
    own.update(sayings=len(say), not_found=not_found)
    line("is", [int(k) for _, k in say] == list(range(1, len(say) + 1)) and len(not_found) <= 1 and (not not_found or not_found == [len(say)]),
         f"a partner's sayings in the transcript pared are {len(say)}, numbered in their order; {len(say) - len(not_found)} are found in the whole transcript as a partner gave it at the wrap"
         + (f", and the {nth(not_found[0])}, the saying that gave it, is after it" if not_found else ""))

    notes = (MINE / "The_notes_of_v410illustrating_for_the_gathering_files_a_note_a_droplet.md").read_text(encoding="utf-8")
    drops = re.findall(r"^- \*\*(Possible exploring|Possible incohering|An explaining)\*\* · .*\*\(v410illustrating\)\*\s*$", notes, flags=re.M)
    files = re.findall(r"^## \d For (.+?)'s? gathering file", notes, flags=re.M)
    own.update(notes=len(drops), files=len(files))
    line("is", len(drops) >= 16 and len(files) >= 6, f"its notes for the gathering files are {len(drops)}, a note a droplet, for {len(files)} gathering files: " + "; ".join(f"{k}, {v}" for k, v in Counter(drops).items()))

    m = opened("the_prime_interests_in_the_illustrating.py"); by = Counter(v[0] for v in m.MAP.values())
    own["by"] = by
    line("is", sum(by.values()) == 63, "the 63 interests in the primes by their standing in the illustrating, judged: " + "; ".join(f"{by[x]} {x}" for x in (m.A, m.B, m.C, m.D, m.E)))

    def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
    def parts_added(n): return sum(d for d in range(1, n) if n % d == 0)
    line("is", all(is_prime(n) for n in (7, 37, 67, 97, 127, 157)) and not is_prime(187) and all(is_prime(n) and int((n - 1) ** 0.5) ** 2 == n - 1 for n in (37, 101, 197))
         and all(is_prime(n) for n in (11, 13, 17, 19, 101, 103, 107, 109, 191, 193, 197, 199)) and 13 * 17 == 221 and parts_added(6) == 6 and parts_added(28) == 28,
         "the openings seen in the page for resuming, by their numbers: 7, 37, 67, 97, 127 and 157 are six newborns at one between, and 187 is crossed; 37, 101 and 197 are a newborn one past a square; "
         "11 to 19, 101 to 109 and 191 to 199 are fours; 13 by 17 is 221; and the parts of 6 and of 28 add to them")

    plan = opened("a_reduced_drawing_by_the_plan_s_lines.py")
    giving = {n: len(re.findall(r"(?<![\w-])(?:giv(?:e|es|ing|en|er)|gave)(?![\w-])", plan.text_of(root, n), flags=re.I)) for n in range(57, 73)}
    own["giving"] = {n: k for n, k in giving.items() if k}
    line("found", True, "a word a partner named an is-not on 24 November, a giving, is in this session's drawings, not restored at its wrap: "
         + "; ".join(f"the {nth(n)}, {k} places" for n, k in own["giving"].items()))
    return lines, own

if __name__ == "__main__":
    root = Path(next((a for a in sys.argv[1:] if not a.startswith("--")), ".")).resolve()
    if "--table" in sys.argv:
        print("| Drawing | Of | Its title · its subtitle | It gathers | Its check, executed |\n|---|---|---|---|---|")
        for d in drawings(root): print(f"| the {nth(d['n'])} | {d['of']} | *{d['title']}* · *{d['subtitle']}* | {d['gathers']} | {d['check']} |")
        sys.exit(0)
    lines, own = checks(root)
    for kind, words_ in lines: print(f"{kind:<8}{words_}")
    n = Counter(a for a, _ in lines)
    print(f"\n{n['is']} are is; {n['found']} are found, whole" + (f"; {n['is-not']} IS-NOT" if n["is-not"] else ""))
    sys.exit(1 if n["is-not"] else 0)
