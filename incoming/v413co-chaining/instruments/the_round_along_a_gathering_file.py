"""The round along a gathering file: the method of resolving along, a note at a time, in the file's own order.

Use, from the set's root, at a tree of the next version:
    python3 -I -B incoming/v413co-chaining/instruments/the_round_along_a_gathering_file.py ROOT TITLE [TITLE ...]
    python3 -I -B incoming/v413co-chaining/instruments/the_round_along_a_gathering_file.py ROOT --all [--csv OUT]
    python3 -I -B incoming/v413co-chaining/instruments/the_round_along_a_gathering_file.py ROOT TITLE --sentence "A sentence." [--at N.N]
TITLE is a gathering file's name, as gathering-value/TITLE.md: Natural_Physics for one.

A note's round ahead of its living file's surface passes it through ten, 0 to 9, its logic living already; a note is
found from arriving to living through it, as valuable priors of a me-parity. This instrument's pieces are rules, a
rule dissolving to its value at Exhibit TWENTY-FOUR's 5.1, the round's side at writing scale:
  the stay        co-chaining: its words given by sentences ahead of its place: its living file's own rows, a
                  section's sentences a row apiece, and the opening's lines of both, v408chain's; a note word for
                  word a living sentence is the same thing once.
  the inverting   alternating, with the stay: its is-not laid: the gatherer's possible incohering, a parting laid
                  for watching over, an asking not yet answered.
  across          co-chaining across: a word no row of its living file says, living at an other living file.
  new             adding: a word at no living file, a new name for both partners' is.
  dissolving      co-chaining: the one list's words, v404mgr's, and the kit's released words, outside its
                  quotations, a word re-said place by place.
  its quote       conserving: the living sentence a note is at, found word for word or not.
  its place       between: by its threads: after its last prior row of its living file; a note with a prior at a
                  row past its own section has its place further on.
  its order       own-rate: a gathering file a note at a time, in its own order.
Not executed here: *sign-only*, its is or its is-not whole by Exhibit ONE's code's own lines at a case a note names,
the instrument the note names executed again; *momentary*, no story of a working carried in a note; *free emanating*,
no doing asked of anyone; and *self-welcoming*, a note living ahead of its file's surface, its prior same-existing
explaining found ahead of it.
Its finding, one of four, a candidate, in this order:
  dissolving      the note word for word a living sentence;
  bothbothing     an asking with its is and its is-not: a possible incohering, a parting, an asking not yet
                  answered, or a word at no living file;
  cohering        across: its words beyond its living file all living at other living files;
  co-chaining     its words all at rows of its living file or at the opening's lines: living, its place known.
The notes' own working words, *read*, *session*, *section* and the others of WORKING, say the work and no concept: they
are passed over, with links, code, version marks and a part's labels.
It decides nothing and writes nothing in the set. With --csv it writes one table in OUT, a directory outside the set,
its lean columns; with --full beside it, all its columns, a note's names and words with their rows.
"""
import csv
import glob
import importlib.util
import os
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
CHAIN = "incoming/v408chain/instruments/a_sentence_co-chained_by_the_opening_s_lines.py"
WORDS = "incoming/v404mgr/instruments/words_of_no_natural_naming_in_a_page.py"
RELEASED = "kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/released_words.txt"

WORKING = set("""read reads reading re-read november nov session sessions section sections suggesting suggestings
suggested candidate candidates page pages laid said says say saying working worked executed executes executing
managing plainly tracked excerpt concern concerns resolved re-said re-saying re-sayings asked asking askings answered
answer answers found check checks checked transcript droplet droplets note notes row rows column md py instrument
instruments kit incoming gathering-value gathered incohering incoherings exploring explorings cohering placing placed
offered explaining explainings possible file files living-file head heading whole reply replies person partner
partners""".split())
LABEL = re.compile(r"^(?:[+−-]?\d+(?:\.\d+)*|\d+[a-z](?:-[a-z])?|[a-z]\d+|v\d+\w*)$")
PASSED_OVER = re.compile(r"https?://\S+|`[^`]*`|\bv\d{3}[\w-]*|\b[\w-]+\.(?:md|py|txt|csv|tsv)\b")
ITALIC = re.compile(r"(?<!\*)\*(?!\*)[^*\n]{2,}?(?<!\*)\*(?!\*)")
SECTION = re.compile(r"^## (\d+\.\d+) ")
GATHER_SECTION = re.compile(r"^### (\d+\.\d+) ")
PARTING = re.compile(r"\bA parting\b|\bTwo sides\b|not yet answered|\bnot sure\b", re.I)


def opened(root, rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(root, rel))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def plain(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s.replace("*", "")).strip()


def sentences(line):
    text = plain(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line.strip()))
    if not re.search(r"[A-Za-z]", text):
        return []
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[^a-z\s])", text) if s.strip()]


def living_of(root, title):
    found = [p for p in glob.glob(os.path.join(root, "*.md"))
             if re.match(r"^(Exhibit_[A-Z-]+_)?" + re.escape(title) + r"_v\d+[A-Za-z]*\.md$", os.path.basename(p))]
    found.sort(key=lambda p: int(re.search(r"_v(\d+)", p).group(1)))
    return found[-1] if found else None


class Living:
    """A living file's rows, its names in bold with the row naming them, and its words with the row they enter at."""

    def __init__(self, path, chain):
        self.path, self.chain = path, chain
        self.rows, self.bold_at, raw = [], [], []
        section, n, in_code = "head", 0, False
        for line in open(path, encoding="utf-8"):
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code or line.startswith("|"):
                continue
            m = SECTION.match(line)
            if m:
                section, n = m.group(1), 0
                continue
            if line.startswith("#"):
                continue
            first = len(self.rows)
            for s in sentences(line):
                n += 1
                self.rows.append((f"{section}·{n}", section, s))
            if len(self.rows) > first:
                for b in re.findall(r"\*\*([^*]+)\*\*", line):
                    self.bold_at.append((b, first))
        self.vocab = set()
        toks = [[t.lower() for t in chain.words_of(r[2])] for r in self.rows]
        for ts in toks:
            self.vocab.update(t.strip("'") for t in ts)
        self.entering = {}
        for i, ts in enumerate(toks):
            for t in ts:
                self.entering.setdefault(self.canon(t), i)
        self.section_end = {}
        for i, r in enumerate(self.rows):
            self.section_end[r[1]] = i
        self.section_start = {}
        for i, r in enumerate(self.rows):
            self.section_start.setdefault(r[1], i)

    def canon(self, w):
        w = w.lower().strip("'").replace("’", "'")
        w = re.sub(r"'s$", "", w)
        for f in self.chain.singular(w)[1:]:
            if f in self.vocab:
                return f
        return w


def the_names(living, chain, root):
    names = {}
    for name, num in chain.the_names(chain.the_lines(root))[0].items():
        key = " ".join(living.canon(t) for t in chain.words_of(name))
        names.setdefault(key, (-1, f"L{num}"))
    for b, i in living.bold_at:
        key = " ".join(living.canon(t) for t in chain.words_of(b.strip(" .,:;")))
        if key and len(key.split()) <= 4:
            names.setdefault(key, (i, living.rows[i][0]))
    return names


def all_living(root):
    vocab_by, sents = {}, set()
    for f in glob.glob(os.path.join(root, "*.md")):
        if not re.match(r".+_v\d+[A-Za-z]*\.md$", os.path.basename(f)):
            continue
        t = open(f, encoding="utf-8").read()
        vocab_by[f] = set(re.findall(r"[a-z0-9][a-z0-9'-]*", t.lower()))
        for line in t.split("\n"):
            for s in sentences(line):
                sents.add(s.lower().rstrip("."))
    return vocab_by, sents


def the_notes(path):
    section, zone, out = "", "", []
    for i, line in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        g = GATHER_SECTION.match(line)
        if g:
            section, zone = g.group(1), "a section"
            continue
        h = re.match(r"^## (.+)$", line)
        if h:
            section, zone = "", h.group(1).split(",")[0].strip()
            continue
        if line.startswith("- "):
            kind = re.match(r"^- \*\*([^*]{2,40}?)\*\*\s*·\s*", line)
            tail = re.search(r"\*\(([^)]+)\)\*\s*$", line)
            out.append((i, section, zone, (kind.group(1) if kind else tail.group(1) if tail else "").lower(), line))
    return out


def review_file(root, title, chain, dissolve, vocab_by, all_sents, items=None):
    lpath = living_of(root, title)
    gpath = os.path.join(root, "gathering-value", title + ".md")
    if not lpath or not os.path.exists(gpath):
        return []
    living = Living(lpath, chain)
    names = the_names(living, chain, root)
    longest = max(len(k.split()) for k in names)
    elsewhere = set().union(*(v for f, v in vocab_by.items() if os.path.abspath(f) != os.path.abspath(lpath)))
    living_plain = {plain(r[2]).lower() for r in living.rows}
    givens = chain.GIVEN | chain.PLAIN | chain.FRAME | chain.KNOWN
    out = []
    for line_no, section, zone, kind, line in (items if items is not None else the_notes(gpath)):
        quote = re.search(r' — at "(.*)"\s*$', line) or re.match(r'- \*\*Possible incohering\*\* · "(.*?)" →', line)
        body = re.sub(r' — at ".*"\s*$', "", line[2:])
        body = re.sub(r'^\*\*Possible incohering\*\* · ".*?" →', "", body)
        body = re.sub(r"^\*\*[^*]{2,40}?\*\*\s*·\s*", "", body)
        own = ITALIC.sub(" ", PASSED_OVER.sub(" ", body))
        toks = [living.canon(t) for t in chain.words_of(plain(own))]
        named, words, across, new = [], [], [], []
        i = 0
        while i < len(toks):
            hit = None
            for n in range(min(longest, len(toks) - i), 0, -1):
                cand = " ".join(toks[i:i + n])
                if cand in names and (n > 1 or cand not in givens):
                    hit = (cand, n)
                    break
            if hit:
                named.append((hit[0], names[hit[0]]))
                i += hit[1]
                continue
            t = toks[i]
            i += 1
            if t in givens or t in WORKING or LABEL.match(t) or len(t) < 2:
                continue
            if t in living.entering:
                words.append((t, (living.entering[t], living.rows[living.entering[t]][0])))
            elif t in elsewhere or t.rstrip("s") in elsewhere:
                across.append(t)
            else:
                new.append(t)
        priors = [p for _, p in named + words]
        last = max(priors, key=lambda p: p[0]) if priors else None
        end = living.section_end.get(section)
        further = bool(last and end is not None and last[0] > end)
        sents = [s for s in sentences(plain(ITALIC.sub(" ", body)))]
        same = bool(sents) and all(s.lower().rstrip(".") in all_sents for s in sents)
        quote_found = "" if not quote else ("found" if plain(quote.group(1)).lower() in " ".join(living_plain) else "not found")
        outside = ITALIC.sub(" ", PASSED_OVER.sub(" ", line))
        dissolving_words = sorted({w.split(",")[0] for w, p in dissolve if p.search(outside)})
        why = []
        if same:
            finding = "dissolving"
        else:
            if "incohering" in kind:
                why.append("a possible incohering")
            if PARTING.search(line):
                why.append("a parting or an asking open")
            if new:
                why.append("a word at no living file: " + "; ".join(dict.fromkeys(new)))
            if why:
                finding = "bothbothing"
            elif across:
                finding = "cohering"
                why.append("across: " + "; ".join(dict.fromkeys(across)))
            else:
                finding = "co-chaining"
        out.append({
            "gathering file": title, "line": line_no, "zone": zone, "section": section, "kind": kind,
            "finding": finding, "for a look": " | ".join(why),
            "its place": ("further on, after " + last[1]) if further else ("after " + last[1] if last else ""),
            "names at rows": "; ".join(f"{k} {p[1]}" for k, p in named),
            "words at rows": "; ".join(f"{k} {p[1]}" for k, p in words),
            "across words": "; ".join(dict.fromkeys(across)), "new words": "; ".join(dict.fromkeys(new)),
            "words that dissolve": "; ".join(dissolving_words), "its quote": quote_found,
            "note, its opening": re.sub(r"https?://\S+", "(a link)", line[2:])[:200],
        })
    return out


FIELDS = ["gathering file", "line", "zone", "section", "kind", "finding", "for a look", "its place", "names at rows",
          "words at rows", "across words", "new words", "words that dissolve", "its quote", "note, its opening"]
LEAN = ["gathering file", "line", "section", "kind", "finding", "for a look", "its place", "new words",
        "words that dissolve", "its quote", "note, its opening"]


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if len(args) < 2 or not os.path.isdir(args[0]):
        sys.exit(__doc__)
    root = args[0]
    chain = opened(root, CHAIN, "chain")
    dissolve = [(w, re.compile(p, re.I)) for w, p in opened(root, WORDS, "words").WORDS]
    released = [l.strip() for l in open(os.path.join(root, RELEASED), encoding="utf-8") if l.strip() and not l.startswith("#")]
    dissolve += [(w, re.compile(r"\b" + re.escape(w) + r"\b", re.I)) for w in released]
    vocab_by, all_sents = all_living(root)
    if "--sentence" in args:
        sentence = args[args.index("--sentence") + 1]
        at = args[args.index("--at") + 1] if "--at" in args else ""
        title = args[1]
        got = review_file(root, title, chain, dissolve, vocab_by, all_sents,
                          items=[(0, at, "a section" if at else "Droplets", "", "- " + sentence)])
        for k in FIELDS:
            print(f"  {k}: {got[0].get(k, '') if got else ''}")
        return
    titles = ([os.path.basename(p)[:-3] for p in sorted(glob.glob(os.path.join(root, "gathering-value", "*.md")))]
              if "--all" in args else [a for a in args[1:] if not a.startswith("--") and a not in (args[args.index("--csv") + 1:args.index("--csv") + 2] if "--csv" in args else [])])
    rows = []
    for title in titles:
        got = review_file(root, title, chain, dissolve, vocab_by, all_sents)
        rows += got
        f = Counter(r["finding"] for r in got)
        print(f"{title}: {len(got)} notes; dissolving {f.get('dissolving', 0)}, co-chaining {f.get('co-chaining', 0)}, "
              f"cohering {f.get('cohering', 0)}, bothbothing {f.get('bothbothing', 0)}; "
              f"its place further on {sum(1 for r in got if r['its place'].startswith('further'))}; "
              f"a quote not found {sum(1 for r in got if r['its quote'] == 'not found')}")
    f = Counter(r["finding"] for r in rows)
    print(f"all: {len(rows)} notes at {len(titles)} gathering files; dissolving {f.get('dissolving', 0)}, co-chaining "
          f"{f.get('co-chaining', 0)}, cohering {f.get('cohering', 0)}, bothbothing {f.get('bothbothing', 0)}")
    grounds = Counter()
    for r in rows:
        if r["finding"] == "bothbothing":
            for w in r["for a look"].split(" | "):
                grounds[w.split(":")[0]] += 1
    print("  the bothbothing's grounds:", dict(grounds))
    new = Counter(w for r in rows for w in r["new words"].split("; ") if w)
    print("  the words at no living file, at most notes:", ", ".join(f"{w} {n}" for w, n in new.most_common(24)))
    if "--csv" in args:
        out = args[args.index("--csv") + 1]
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "The_round_along_the_gathering_files.csv")
        with open(path, "w", newline="", encoding="utf-8") as fh:
            fields = FIELDS if "--full" in args else LEAN
            w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                if "--full" not in args:
                    r = dict(r, **{"for a look": r["for a look"][:240], "note, its opening": r["note, its opening"][:120]})
                w.writerow(r)
        print("  the table:", path)


if __name__ == "__main__":
    main()
