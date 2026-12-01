"""A menu of words by their naming: a naming sorting device, for do-no-harm improving in batches.

Use, from the set's root:
    python3 -I -B incoming/v413co-chaining/instruments/a_menu_of_words_by_their_naming.py ROOT PAGE
    python3 -I -B incoming/v413co-chaining/instruments/a_menu_of_words_by_their_naming.py ROOT --words "a, an, at"
PAGE is a living report with an appendix of common-meaning words, its list the last paragraph under
the heading "## Appendix · Common-meaning words", the words after its last colon where it has one.

A word is sorted by its naming:
  in, living at Exhibit THIRTY       a step of the Co-Chaining Logic Registry says it: its sentence's
                                     subject is the word, "A word is", "Words are", "The word is".
  out, dissolved at Natural Naming   no such step, and Natural Naming's part two dissolves it, an entry of
                                     its lists, with its saying: a word re-said with it.
  in, named at Natural Naming        neither, and Natural Naming says it so, a sentence "A word is".
  out, a common meaning              none of these: its meaning, common, given in plain words.
Beside a word: its steps at Exhibit THIRTY and their sentences, its entry at Natural Naming's part two and
its saying, and its parts at Natural Naming. A pronoun is named by a bold naming alone.

It decides nothing and writes nothing in the set. With --csv OUT it writes one table in OUT, a
directory outside the set.
"""
import csv
import os
import re
import sys

sys.dont_write_bytecode = True
THIRTY = "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v402mgr.md"
NAMING = "Exhibit_TWENTY_Natural_Naming_v402mgr.md"
HEAD = "## Appendix · Common-meaning words"
HEAD_AT = re.compile(r"^## (?:[\w.]+ · )?Appendix · Common-meaning words.*$", re.M)
STEP = re.compile(r"^(\d+)\.\s+(.*)$")
PART = re.compile(r"^## (\d+\.\d+) ")
ARTICLE = r"(?:(?:a|an|the|one|each)\s+)?"
PRONOUN = {"it", "its", "they", "them", "their", "this", "that", "these", "those", "he", "she"}
DISSOLVED_PARTS = {"2.1", "2.2", "2.3", "2.4", "2.5", "2.6"}


def plain(s):
    s = re.sub(r"`[^`]*`", " ", s)
    return s.replace("**", "").replace("*", "").replace("_", " ")


def forms(w):
    w = w.lower()
    out = {w}
    if len(w) <= 2:
        return out
    if w.endswith("ies"):
        out.add(w[:-3] + "y")
    elif w.endswith("es"):
        out |= {w[:-2], w[:-1]}
    elif w.endswith("s") and not w.endswith("ss"):
        out.add(w[:-1])
    else:
        out |= {w + "s", w + "es"}
    return out


def says_it(sentence, w):
    alts = "|".join(re.escape(f) for f in sorted(forms(w), key=len, reverse=True))
    return re.match(r"^\s*" + ARTICLE + r"(?:" + alts + r")\s+(?:is|are)\b", sentence, re.I) is not None


def sentences_of(line):
    return [s for s in re.split(r"(?<=[.?!])\s+(?=[A-Z0-9*])", plain(line).strip()) if s]


def thirty_steps(root):
    steps = []
    for row in open(os.path.join(root, THIRTY), encoding="utf-8"):
        m = STEP.match(row.rstrip("\n"))
        if m:
            steps.append((int(m.group(1)), plain(m.group(2))))
    return steps


def naming_parts(root):
    parts, part = [], "0"
    for row in open(os.path.join(root, NAMING), encoding="utf-8"):
        m = PART.match(row)
        if m:
            part = m.group(1)
            continue
        parts.append((part, row.rstrip("\n")))
    return parts


def dissolved_entries(root):
    """Natural Naming's 2.4: an entry's italic words, its line, and its saying."""
    lines = open(os.path.join(root, NAMING), encoding="utf-8").read().split("\n")
    entries, part, cur = [], "0", None
    for row in lines:
        m = PART.match(row)
        if m:
            part = m.group(1)
            continue
        if part not in DISSOLVED_PARTS:
            continue
        if row.startswith("- *"):
            head, _, said = row[2:].partition(" · *a* ")
            cur = {"words": [w.strip().lower() for w in re.findall(r"\*([^*]+)\*", head)],
                   "entry": plain(head).strip(), "saying": plain(said).strip(), "part": part}
            entries.append(cur)
        elif row.startswith("- "):
            cur = None
        elif cur is not None and row.strip().startswith("- *a*") and not cur["saying"]:
            cur["saying"] = plain(row.strip()[len("- *a*"):]).strip()
    return entries


def the_words(root, args):
    if "--words" in args:
        return [w.strip().lower() for w in args[args.index("--words") + 1].split(",") if w.strip()]
    page = open(os.path.join(root, args[1]), encoding="utf-8").read()
    at = HEAD_AT.search(page)
    if not at:
        sys.exit("no appendix of common-meaning words in " + args[1])
    tail = [p for p in page[at.end():].split("\n\n") if p.strip()]
    last = tail[-1]
    if last.lstrip().startswith("|"):
        rows = [r.strip() for r in last.strip().split("\n")
                if r.strip().startswith("|") and not re.match(r"^\|\s*:?-", r.strip())]
        last = rows[-1].strip("|").split("|")[0]
    last = last.rsplit(":", 1)[-1]
    return [w.strip(" .\n").lower() for w in last.split(",") if w.strip(" .\n")]


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if len(args) < 2 or not os.path.isdir(args[0]):
        sys.exit(__doc__)
    root = args[0]
    words = the_words(root, args)
    steps = thirty_steps(root)
    parts = naming_parts(root)
    entries = dissolved_entries(root)
    rows = []
    for w in words:
        at30 = [(n, s) for n, s in steps if any(says_it(x, w) for x in sentences_of(s))]
        bold = re.compile(r"\*\*(?:" + "|".join(re.escape(f) for f in forms(w)) + r")\*\*", re.I)
        named = sorted({p for p, line in parts
                        if (bold.search(line) if w in PRONOUN else any(says_it(x, w) for x in sentences_of(line)))},
                       key=lambda p: tuple(int(x) for x in p.split(".")))
        gone = [e for e in entries if forms(w) & set(e["words"])]
        if at30:
            sort = "in, living at Exhibit THIRTY"
        elif gone:
            sort = "out, dissolved at Natural Naming"
        elif named:
            sort = "in, named at Natural Naming"
        else:
            sort = "out, a common meaning"
        rows.append({"word": w, "sort": sort,
                     "Exhibit THIRTY steps": " ".join(str(n) for n, _ in at30[:6]),
                     "its Word-is sentence": at30[0][1][:160] if at30 else "",
                     "dissolved, its entry": (gone[0]["part"] + ", " + gone[0]["entry"][:120]) if gone else "",
                     "its saying": gone[0]["saying"][:160] if gone else "",
                     "Natural Naming parts": " ".join(named[:6])})
    for sort in ("in, living at Exhibit THIRTY", "out, dissolved at Natural Naming",
                 "in, named at Natural Naming", "out, a common meaning"):
        got = [r for r in rows if r["sort"] == sort]
        print(f"{sort}: {len(got)}")
        for r in got:
            beside = []
            if r["Exhibit THIRTY steps"]:
                beside.append(f"step {r['Exhibit THIRTY steps']}: {r['its Word-is sentence']}")
            if r["dissolved, its entry"]:
                beside.append(f"dissolved at Natural Naming {r['dissolved, its entry']}: said by {r['its saying']}")
            if r["Natural Naming parts"]:
                beside.append("Natural Naming " + r["Natural Naming parts"])
            print(f"  {r['word']}" + (f" | {' | '.join(beside)}" if beside else ""))
    if "--csv" in args:
        out = args[args.index("--csv") + 1]
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "A_menu_of_words_by_their_naming.csv"), "w", newline="", encoding="utf-8") as fh:
            wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
            wr.writeheader()
            wr.writerows(rows)


if __name__ == "__main__":
    main()
