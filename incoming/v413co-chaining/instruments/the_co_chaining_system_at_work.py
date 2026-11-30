"""The co-chaining system at work: a sentence, or a gathering file's droplets, reviewed by the pieces joined.

Use, from the set's root, at a tree of the next version:
    python3 -I -B incoming/v413co-chaining/instruments/the_co_chaining_system_at_work.py ROOT --sentence "A sentence."
    python3 -I -B incoming/v413co-chaining/instruments/the_co_chaining_system_at_work.py ROOT --droplets [--csv OUT]

The pieces, opened as they are by path, and written in nowhere:
  the line     v408natural's register of Natural Intelligence: a droplet's names with the rows naming them, its
               priors; its words no row says, open; the living sentences it is with most; its place after its
               last prior.
  the ten      Natural Naming 4.9's ten unchangeables by their own words, "fixed as a place" and the others, and
               their families, "criterion-regressing" and the others; and beside them the kit's rigorizer's six.
               A seat is a candidate, and its look a session's.
  the moment   Exhibit ONE's own _1_now_existing at the names the droplets say of: the living file a self's prior,
               +1 at a name a living row names; the droplets arriving, +1 for a saying and -1 for a saying opening
               with No or Not or saying its name is not.
  the surface  a word no row of Natural Intelligence says, found at an other living file, across; or at no
               living file, new. The notes' own working words, *read*, *session*, *section* and the others of
               WORKING below, are passed over: they say the work, and no concept of the file.
  the finding  one of four, a candidate, in this order:
               dissolving    all its sentences word for word living sentences;
               bothbothing   an asking with its is and its is-not, for a look and a partner's is: the gatherer's
                             possible incohering, a living name inverted, two droplets parting, or a word at no
                             living file;
               cohering      across: its words beyond Natural Intelligence all living at other living files, a
                             concept the surface says, its place by its priors;
               co-chaining   its names and words all at rows of Natural Intelligence ahead of its place.
A link, a version's mark and a file's name are passed over ahead of the review.
It decides nothing. With --csv it writes one table in OUT, a directory outside the set, a link said as (a link).
"""
import csv
import glob
import importlib.util
import os
import re
import sys
from collections import Counter, defaultdict

sys.dont_write_bytecode = True
REGISTER = "incoming/v408natural/instruments/the_register_of_co-chaining_sentences_made.py"
KIT = "kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/rigorize.py"
WORDS = "incoming/v404mgr/instruments/words_of_no_natural_naming_in_a_page.py"
RELEASED = "kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/released_words.txt"


def opened(root, rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(root, rel))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def newest(root, pattern):
    files = sorted(glob.glob(os.path.join(root, pattern)))
    if not files:
        sys.exit("not at " + root + ": " + pattern)
    return files[-1]


def exhibit_one_moment(root):
    text = open(newest(root, "Exhibit_ONE_Natural_Resolver_v*.md"), encoding="utf-8").read()
    ns = {}
    exec(compile(re.search(r"```python\n(.*?)```", text, re.S).group(1), "Exhibit_ONE", "exec"), ns)
    return ns["_1_now_existing"]


def the_ten(root):
    """Natural Naming 4.9's ten, a row apiece: its head, and the patterns of its own words and its families."""
    text = open(newest(root, "Exhibit_TWENTY_Natural_Naming_v*.md"), encoding="utf-8").read()
    at = text.rfind("## 4.9 Ten unchangeables")
    block = text[at:text.find("## 4.10", at)]
    rows = []
    for m in re.finditer(r"^- \*\*(an? [^*]+?)\*\*(.*?)(?=^- \*\*|^\*\*|\Z)", block, re.M | re.S):
        head, rest = m.group(1).strip(), m.group(2)
        a = re.search(r"\*a\*\s*(.+?)(?:\s*·\s*\*b\*|\n\s*- \*b\*)", rest, re.S)
        phrases = [head] + ([p.strip() for p in a.group(1).split(";")] if a else [])
        pats = []
        for p in phrases:
            fixed = re.search(r"\bfixed\s+(as|to|from|of|with)\s+(.+)$", p)
            if fixed:
                tail = re.escape(fixed.group(2).strip()).replace(r"\ ", r"\s+")
                tail = re.sub(r"^(an?|one)\\s\+", r"(?:an?|one)\\s+", tail)
                pats.append(r"\bfix(?:ed|ing)\s+" + fixed.group(1) + r"\s+" + tail + r"\b")
            elif re.fullmatch(r"[\w-]+-(?:regressing|seeking|enumerating|choosing|demanding|reaching|pinning)", p):
                pats.append(r"\b" + re.escape(p) + r"\b")
        if pats:
            rows.append((head, re.compile("|".join(pats), re.I)))
    return rows


def the_words_that_dissolve(root):
    """The one list's words, by v404mgr's instrument, and the kit's released words: patterns, a word apiece."""
    one_list = [(w, re.compile(p, re.I)) for w, p in opened(root, WORDS, "words").WORDS]
    released = [l.strip() for l in open(os.path.join(root, RELEASED), encoding="utf-8") if l.strip() and not l.startswith("#")]
    return one_list + [(w, re.compile(r"\b" + re.escape(w) + r"\b", re.I)) for w in released]


def the_kits_six(root):
    kit = opened(root, KIT, "rigorize")
    return [(k, re.compile(r"\b(?:" + v + r")\b", re.I)) for k, v in kit.SIX.items()]


def other_files_words(root):
    words = set()
    for f in glob.glob(os.path.join(root, "*.md")):
        if os.path.basename(f).startswith("Natural_Intelligence_v"):
            continue
        words |= set(re.findall(r"[a-z0-9][a-z0-9'-]*", open(f, encoding="utf-8").read().lower()))
    return words


# The notes' own working words, about the work and no concept of the file: passed over at the surface, a list
# laid open for a session's weighing.
WORKING = set("""read reads reading re-read november session sessions section sections suggesting suggestings
suggested candidate candidates page pages laid said says say saying working worked executed executes managing
plainly tracked excerpt concern concerns resolved re-said re-saying re-sayings asked asking askings answered answer
found check checks checked transcript droplet droplets note notes row rows column md py instrument instruments kit
incoming gathering-value gathered incohering incoherings exploring explorings cohering placing placed offered
v391 v395 v387""".split())

LABEL = re.compile(r"^(?:[+−-]?\d+|\d+[a-z](?:-[a-z])?|[a-z]\d+)$")    # a signed parity, a part's label

PASSED_OVER = re.compile(r"https?://\S+|`[^`]*`|\bv\d{3}[\w-]*|\b[\w-]+\.(?:md|py|txt|csv|tsv)\b")


def bold_names_by_file(root):
    by = {}
    for f in glob.glob(os.path.join(root, "*.md")):
        m = re.match(r"(.+)_v\d+[A-Za-z]*\.md$", os.path.basename(f))
        if not m:
            continue
        spans = re.findall(r"\*\*([^*]+)\*\*", open(f, encoding="utf-8").read())
        by[m.group(1)] = " | ".join(s.lower() for s in spans)
    return by


def the_droplets(root):
    path = os.path.join(root, "gathering-value", "Natural_Intelligence.md")
    lines = open(path, encoding="utf-8").read().split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("## Droplets"))
    out = []
    for i in range(start + 1, len(lines)):
        line = lines[i]
        if line.startswith("## "):
            break
        if not line.startswith("- "):
            continue
        kind = re.search(r"\*\(([^)]+)\)\*\s*$", line)
        body = re.sub(r"\s*\*\([^)]+\)\*\s*$", "", line[2:]).strip()
        lead = re.match(r"^\*\*([A-Z][^*]{2,40}?)\*\*\s*·\s*", body)
        name = kind.group(1) if kind else (lead.group(1) if lead else "")
        if lead:
            body = body[lead.end():]
        out.append((i + 1, name.lower(), body))
    return out


NEGATION = re.compile(r"^(?:no|not)\b|(?<!or-)\b(?:is|are)(?:-| )not\b", re.I)   # is-or-is-not is no negation


def review(root, items):
    """items: (place, kind, text). Returns the rows of the review, a droplet apiece, and the moment's return."""
    regmod = opened(root, REGISTER, "register")
    reg = regmod.Register(root)
    moment = exhibit_one_moment(root)
    ten, six, bold = the_ten(root), the_kits_six(root), bold_names_by_file(root)
    elsewhere = other_files_words(root)
    dissolve = the_words_that_dissolve(root)
    living = {regmod.norm(r[3]).lower().rstrip(".") for r in reg.rows}
    rows, arriving, prior = [], [], {}
    for place, kind, text in items:
        clean = PASSED_OVER.sub(" ", text)
        sents = [s for s in regmod.sentences(clean) if re.search(r"[A-Za-z]", s)]
        said = {}
        for s in sents:
            said.update(reg.co_chain(s))
        named = sorted(((k, reg.naming[k]) for k, v in said.items() if v == "NAME"), key=lambda x: x[1])
        with_row = sorted(((k, reg.entering[k]) for k, v in said.items() if v == "WORD" and k in reg.entering), key=lambda x: x[1])
        open_ = [k for k, v in said.items() if v == "WORD" and k not in reg.entering]
        open_ = [k for k in open_ if k not in WORKING and not LABEL.match(k)]
        across_words = [k for k in open_ if k in elsewhere or k.rstrip("s") in elsewhere]
        new_words = [k for k in open_ if k not in across_words]
        near = reg.nearest(said, 2)
        last = max([n for _, n in named] + [n for _, n in with_row], default=None)
        subject = regmod.says_of(reg, sents[0]) if sents else ""
        parity = -1 if sents and NEGATION.search(sents[0]) else +1
        if subject:
            arriving.append((subject, parity))
            if subject in reg.naming or subject in reg.entering:
                prior[subject] = +1
        seats = [h for h, p in ten if p.search(text)]
        outside = re.sub(r"(?<!\*)\*(?!\*)[^*\n]{3,}?(?<!\*)\*(?!\*)", " ", clean)   # quotations in italics kept
        dissolving_words = sorted({w.split(",")[0] for w, p in dissolve if p.search(outside)})
        kit = [k for k, p in six if p.search(text)]
        across = sum(1 for spans in bold.values() if subject and re.search(r"\b" + re.escape(subject) + r"\b", spans))
        dissolving = bool(sents) and all(regmod.norm(s).lower().rstrip(".") in living for s in sents)
        rows.append({
            "place": place, "kind": kind, "text": re.sub(r"https?://\S+", "(a link)", text), "says of": subject, "parity": parity,
            "names at rows": "; ".join(f"{k} {reg.place[n]}" for k, n in named),
            "words at rows": "; ".join(f"{k} {reg.place[n]}" for k, n in with_row),
            "open words": "; ".join(open_), "across words": "; ".join(across_words),
            "new words": "; ".join(new_words), "after": reg.place[last] if last is not None else "",
            "nearest": "; ".join(reg.place[j] for _, j, _ in near),
            "the ten, by 4.9's words": "; ".join(seats), "the kit's six": "; ".join(kit),
            "across": across, "dissolving": dissolving, "open": len(open_),
            "words that dissolve": "; ".join(dissolving_words),
        })
    given, next_prior = moment(list(prior.items()), arriving)
    at = dict(given)
    parted = {k for k, v in at.items() if v == 0 and k not in prior}
    for r in rows:
        s = r["says of"]
        m = at.get(s)
        r["the moment"] = "" if m is None else ("0, the same as the living" if m == 0 and s in prior else
                                                 "0, two sayings parting" if s in parted else
                                                 "the living inverted" if s in prior and m == -prior[s] else
                                                 f"{m:+d}, a new name")
        why = []
        if r["dissolving"]:
            finding = "dissolving"
        else:
            if "incohering" in r["kind"]:
                why.append("a possible incohering, the gatherer's")
            if r["the moment"] in ("the living inverted", "0, two sayings parting"):
                why.append(r["the moment"])
            if r["new words"]:
                why.append("a word at no living file: " + r["new words"])
            if why:
                finding = "bothbothing"
            elif r["across words"]:
                finding = "cohering"
                why.append("across, its words living at other files: " + r["across words"])
            else:
                finding = "co-chaining"
        r["finding"] = finding
        r["for a look"] = " | ".join(why + (["after " + r["after"]] if r["after"] and finding != "dissolving" else []))
    return rows, given, next_prior


FIELDS = ["place", "kind", "finding", "for a look", "says of", "the moment", "names at rows", "words at rows",
          "across words", "new words", "words that dissolve", "after", "nearest", "the ten, by 4.9's words",
          "the kit's six", "text"]


def main():
    args = sys.argv[1:]
    if not args or not os.path.isdir(args[0]):
        sys.exit(__doc__)
    root = args[0]
    if "--sentence" in args:
        rows, _, _ = review(root, [("the sentence", "", args[args.index("--sentence") + 1])])
        for k in FIELDS:
            print(f"  {k}: {rows[0].get(k, '')}")
        return
    if "--droplets" not in args:
        sys.exit(__doc__)
    items = the_droplets(root)
    rows, given, _ = review(root, items)
    print(f"Natural Intelligence's droplets at the next version: {len(rows)}")
    found = Counter(r["finding"].split(",")[0] for r in rows)
    for k in ("dissolving", "bothbothing", "cohering", "co-chaining"):
        print(f"  {k}: {found.get(k, 0)}")
    why = Counter()
    for r in rows:
        if r["finding"] == "bothbothing":
            for w in r["for a look"].split(" | "):
                if not w.startswith("after "):
                    why[w.split(":")[0]] += 1
    print("  the bothbothing's grounds:", dict(why))
    moment = Counter(r["the moment"] for r in rows if r["the moment"])
    print("  the moment at the names said of:", dict(moment))
    new = Counter(w for r in rows for w in r["new words"].split("; ") if w)
    print("  the words at no living file, at most droplets:", ", ".join(f"{w} {n}" for w, n in new.most_common(30)))
    acr = Counter(w for r in rows if r["finding"] == "cohering" for w in r["across words"].split("; ") if w)
    print("  the words across, at most cohering droplets:", ", ".join(f"{w} {n}" for w, n in acr.most_common(30)))
    dw = Counter(w for r in rows for w in r["words that dissolve"].split("; ") if w)
    print(f"  droplets with a word that dissolves: {sum(1 for r in rows if r['words that dissolve'])};",
          ", ".join(f"{w} {n}" for w, n in dw.most_common(14)))
    seats = Counter(s for r in rows for s in r["the ten, by 4.9's words"].split("; ") if s)
    print("  the ten, seated by 4.9's own words:", dict(seats) or "none")
    kit = Counter(s for r in rows for s in r["the kit's six"].split("; ") if s)
    print("  the kit's six, seated:", dict(kit))
    places = Counter(r["after"].split("·")[0] for r in rows if "·" in r["after"])
    print("  where the co-chaining droplets go, a section after its last prior:",
          ", ".join(f"{k} {v}" for k, v in sorted(Counter(r["after"].split("·")[0] for r in rows
                                                            if r["finding"] == "co-chaining" and "·" in r["after"]).items())))
    if "--csv" in args:
        out = args[args.index("--csv") + 1]
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "Natural_Intelligence_s_droplets_by_the_co_chaining_system.csv")
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        print("  the table:", path)


if __name__ == "__main__":
    main()
