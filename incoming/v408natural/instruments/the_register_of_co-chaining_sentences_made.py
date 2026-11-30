#!/usr/bin/env python3
"""The register of co-chaining sentences, made from the set.

v408natural's part of one co-chaining service, of 29 November 2026, by a partner's
saying to v408chain and v408natural, and with v408chain's design of that day.
v408natural's own instrument. It opens pages of the set and writes nothing in the set.

Natural Intelligence as one chain, in one order:
  L   the lines of both, in the window's order: v408chain's part, by its own
      instrument, opened here and not written in
  O   the opening's sentences of Natural Intelligence, as the file at ROOT has them
  P   the sentences of ONE to SIX, in the file's order, a section a place

A sentence is a row. A row has its prior linkings and its next linkings:
  its own name     a name in bold at a line of both or at the opening, named here
  entering         a word no sentence names, said here ahead of all other rows
  prior linkings   a name it says with the row naming it ahead, or a word no
                   sentence names with the row it enters at
  said ahead       a name it says, named at a row after it
  next linkings    the rows after it saying its own name, or a word entering with it
  it says of       for a sentence of ONE to SIX, its words ahead of is or are
  its steps        Exhibit THIRTY's step with a name it says, in bold or as the
                   head of a concept at the step's line of Adding
  its place        among the steps, after its last step
  notes gathered   the notes of Natural Intelligence's gathering file quoting it

Use, with ROOT a tree of the set with Natural_Intelligence_v*.md at its root:

  python3 -I the_register_of_co-chaining_sentences_made.py ROOT
        the register's sizes and its findings
  python3 -I ... ROOT --csv OUT_DIRECTORY
        the same, with two tables written in OUT_DIRECTORY, a directory outside the set:
        a sentence a row, and a name a row
  python3 -I ... ROOT --ping "A sentence."
        one sentence at the register: its names with their rows, its words no
        sentence names, and the rows of ONE to SIX it is with most
  python3 -I ... ROOT --page a_page.md [--csv OUT_DIRECTORY]
        the sentences in italics of one page, a sentence a ping
  python3 -I ... ROOT --place OUT_DIRECTORY [--day "29 November 2026"]
        the place's register: the lines of both, Exhibit THIRTY's 755 steps, the
        sentences of ONE to SIX and the sessions' sentences whole by the lines, a
        sentence a record with its links, as register.json and made.json. With
        the_place_of_the_register/index.html they are the three files of the place.
  python3 -I ... ROOT --naming [OUT_DIRECTORY]
        a name for all of Exhibit THIRTY's steps, a word of the step's own sentence,
        chosen from its threads back and forward, and what the naming finds; with
        OUT_DIRECTORY, two tables written in it, a directory outside the set

  python3 -I ... ROOT --bold OUT_DIRECTORY [--same-named own|all] [--weighed A_TABLE]
        Exhibit THIRTY's file with its steps' names in bold, and the names waiting with
        no bold, written in OUT_DIRECTORY outside the set: for an offer into the next
        version, no word altered, two marks of bold set at a name and nothing more.
        A name is set at the step it enters at. With --same-named own, at a
        same-named sentence too whose name's own step is in bold ahead of it; with
        --same-named all, at all the same-named sentences. With --weighed, a table of
        a session's look, a step with its name and is or waits: a name weighed is
        is set though its line of Adding says it after its opening word

        A step's name is its word in bold in its own sentence, by a partner's word
        of 29 November. A step with no bold, whose line of Adding says a concept that
        is a word of the sentence itself, has that word as not yet in bold: a
        suggesting. A concept apart from the sentence's own words is no name of it.

It decides nothing. A name is found by its letters, and a linking is by a name
alone: its cohering is a session's and a partner's. A given concept, existing,
moment, set or name, has no row. A title is no row. Exhibit ONE written in the
file is passed over. The lines of both and Exhibit THIRTY's steps are two
sequences: a link from one to the other is said as across, and not as prior.
"""
import csv
import glob
import importlib.util
import math
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True                                   # an instrument opened here is not written beside

PARTS = ("ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX")
CHAIN = "incoming/v408chain/instruments/a_sentence_co-chained_by_the_opening_s_lines.py"


def the_chain(root):
    path = Path(root) / CHAIN
    if not path.exists():
        sys.exit("v408chain's instrument is not found at " + str(path))
    spec = importlib.util.spec_from_file_location("chain", path)
    chain = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(chain)
    return chain


def the_file(root):
    files = sorted(f for f in glob.glob(os.path.join(root, "Natural_Intelligence_v*.md")))
    if not files:
        sys.exit("no Natural_Intelligence_v*.md at " + str(root))
    return files[-1]


def sentences(line):
    """A paragraph or a list's item, its marks of bold and italics away, a sentence apiece."""
    plain = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line.strip()).replace("*", "")
    if not re.search(r"[A-Za-z0-9]", plain):
        return []                                                 # a rule between parts
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[^a-z\s])", plain) if s.strip()]


def norm(s):
    s = s.replace("*", "").replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", s).strip()


def the_gathered(root, rows):
    """The notes of Natural Intelligence's gathering file: row -> the notes quoting its sentence, and the
    notes of a part of the file, the head, the opening, a section, the droplets, the is-nots."""
    path = Path(root) / "gathering-value/Natural_Intelligence.md"
    at, zones, with_quote, found = {}, {}, 0, 0
    if not path.exists():
        return at, zones, with_quote, found
    plain = [(i, r[1], r[2], norm(r[3])) for i, r in enumerate(rows) if r[1] != "a line of both"]
    zone = "the head"
    for line in path.read_text(encoding="utf-8").splitlines():
        h = re.match(r"^(##+) (.+)$", line)
        if h:
            sec = re.match(r"^(\d+\.\d+) ", h.group(2))
            if sec:
                zone = sec.group(1)
            elif h.group(1) == "##":
                zone = {"Head": "the head", "Opening": "the opening", "Droplets": "the droplets",
                        "Is-not": "the is-nots"}.get(h.group(2).split(",")[0].split(" ")[0], zone)
            continue
        if not line.startswith("- "):
            continue
        kind = "a section" if re.match(r"^\d", zone) else zone
        zones[kind] = zones.get(kind, 0) + 1
        quotes = []
        m = re.match(r'- \*\*Possible incohering\*\* · "(.*?)" →', line)
        if m:
            quotes.append(m.group(1))
        m = re.search(r' — at "(.*)"\s*$', line)
        if m:
            quotes.append(m.group(1))
        if not quotes:
            continue
        with_quote += 1
        q = norm(quotes[0])
        near = [x for x in plain if (x[2] == zone) or (zone == "the opening" and x[1] == "the opening")]
        hit = None
        for pool in (near, plain):
            hit = next((i for i, _, _, s in pool if s == q), None)
            if hit is None:
                hit = next((i for i, _, _, s in pool if len(s) > 12 and (s in q or q in s)), None)
            if hit is not None:
                break
        if hit is not None:
            found += 1
            at[hit] = at.get(hit, 0) + 1
    return at, zones, with_quote, found


def the_rows(root, chain):
    """All rows in the chain's order: (place, tier, section, sentence)."""
    rows = []
    for num, sent in chain.the_lines(root):
        rows.append((f"L{num}", "a line of both", "", sent))
    text = open(the_file(root), encoding="utf-8").read().split("\n")
    start = next(i for i, l in enumerate(text) if l.startswith("# Natural Intelligence"))
    end = next(i for i, l in enumerate(text) if l.startswith("**ONE"))
    k = 0
    for line in text[start + 1:end]:
        s = line.rstrip("\\").strip()
        if not s or (s.startswith("**") and s.endswith("**") and s.count("**") == 2):
            continue                                              # the subtitle
        k += 1
        rows.append((f"O{k}", "the opening", "", s))
    part, section, heading, n = None, "", {}, 0
    for line in text:
        h1 = re.match(r"^# (.+)$", line)
        if h1:
            head = h1.group(1).split(" ")[0]
            part = head if head in PARTS else None
            continue
        if part is None or not line.strip():
            continue
        h2 = re.match(r"^## ((\d+\.\d+) .*)$", line)
        if h2:
            section, n = h2.group(2), 0
            heading[section] = h2.group(1)
            continue
        if line.startswith("#") or not section:
            continue
        for s in sentences(line):
            n += 1
            rows.append((f"{section}·{n}", "ONE to SIX", section, s))
    return rows, heading


class Register:
    def __init__(self, root):
        self.root = root
        self.chain = the_chain(root)
        self.rows, self.heading = the_rows(root, self.chain)
        self.gathered, self.zones, self.with_quote, self.found = the_gathered(root, self.rows)
        self.place = [r[0] for r in self.rows]
        toks = [self.chain.words_of(r[3]) for r in self.rows]
        self.vocab = {self.chain.singular(t)[0] for ts in toks for t in ts}
        # the names: a name in bold at a line of both, or at the opening
        self.naming, self.again = {}, {}
        line_names, _ = self.chain.the_names(self.chain.the_lines(root))
        index = {p: i for i, p in enumerate(self.place)}
        for name, num in line_names.items():
            self._name(name, index[f"L{num}"])
        for i, (place, tier, _, sent) in enumerate(self.rows):
            if tier != "the opening":
                continue
            for bold in re.findall(r"\*\*([^*]+)\*\*", sent):
                self._name(bold.strip().lower().strip(" .,"), i)
        self.single = {k for k in self.naming if " " not in k}
        self.longest = max(len(k.split(" ")) for k in self.naming)
        self.says = [self.co_chain(r[3]) for r in self.rows]
        self.entering, self.saying = {}, {}
        for i, said in enumerate(self.says):
            for key in said:
                self.entering.setdefault(key, i)
                self.saying.setdefault(key, []).append(i)

    def canon(self, w):
        forms = self.chain.singular(w)
        for f in forms[1:]:
            if f in self.vocab:
                return f
        return forms[0]

    def _name(self, name, row):
        key = " ".join(self.canon(t) for t in self.chain.words_of(name))
        if not key:
            return
        if key in self.naming:
            if row != self.naming[key]:
                self.again.setdefault(key, []).append(row)
        else:
            self.naming[key] = row

    def co_chain(self, sentence):
        """The names and the words of a sentence, in its order: key -> kind."""
        c = self.chain
        toks = [t for t in c.words_of(sentence)]
        keys = [self.canon(t) for t in toks]
        said, i = {}, 0
        while i < len(toks):
            hit = None
            for n in range(min(self.longest, len(toks) - i), 1, -1):
                cand = " ".join(keys[i:i + n])
                if cand in self.naming:
                    hit = (cand, n)
                    break
            if hit:
                said.setdefault(hit[0], "NAME")
                i += hit[1]
                continue
            t, k = toks[i], keys[i]
            i += 1
            if k in c.GIVEN or t in c.GIVEN:
                continue
            if k in self.single:
                said.setdefault(k, "NAME")
                continue
            if t in c.PLAIN or t in c.FRAME or t in c.KNOWN or (t.isdigit() and t != "0"):
                continue
            if "-" in t:
                pieces = [p for p in t.split("-") if p]
                j = 0
                while j < len(pieces):
                    for m in range(len(pieces), j, -1):
                        cand = self.canon("-".join(pieces[j:m]))
                        if cand in self.single:
                            said.setdefault(cand, "NAME")
                            j = m
                            break
                    else:
                        j += 1
            if len(k) > 1 or k == "0":
                said.setdefault(k, "WORD")
        return said

    def linkings(self, i):
        own, enters, prior, ahead = [], [], [], []
        for key, kind in self.says[i].items():
            if kind == "NAME":
                n = self.naming[key]
                (own if n == i else prior if n < i else ahead).append((key, n))
            elif self.entering[key] == i:
                enters.append(key)
            else:
                prior.append((key, self.entering[key]))
        nexts = sorted({j for key in [k for k, _ in own] + enters for j in self.saying[key] if j > i})
        return own, enters, prior, ahead, nexts

    def nearest(self, said, top=3):
        n = len(self.rows)
        scores = []
        for j, other in enumerate(self.says):
            if self.rows[j][1] != "ONE to SIX":
                continue
            both = [k for k in said if k in other]
            if not both:
                continue
            score = sum(math.log(n / len(self.saying[k])) for k in both) / math.sqrt(len(other) + 1)
            scores.append((score, j, both))
        return sorted(scores, key=lambda s: -s[0])[:top]


def thirty(root, reg):
    """Exhibit THIRTY's steps, the one sequence: a name in bold -> its step; a concept's head at a
    step's line of Adding -> its step; and a step's sentence, its marks away -> its step."""
    files = sorted(glob.glob(os.path.join(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")))
    bold, adding, word_for_word, seen, step, group = {}, {}, {}, 0, None, ""
    if not files:
        return bold, adding, word_for_word, 0
    for line in open(files[-1], encoding="utf-8").read().split("\n"):
        g = re.match(r"^## (\d+ .+)$", line)
        if g:
            group = g.group(1)
            continue
        m = re.match(r"^(\d+)\. (.+)$", line)
        if m and group and int(m.group(1)) == seen + 1:
            step = seen = int(m.group(1))
            word_for_word.setdefault(norm(m.group(2)), step)
            for b in re.findall(r"\*\*([^*]+)\*\*", m.group(2)):
                key = " ".join(reg.canon(x) for x in reg.chain.words_of(b))
                if key:
                    bold.setdefault(key, step)
            continue
        a = re.match(r"^\s*\*Adding: (.+?)\.?\*\s*$", line)
        if a and step:
            for concept in a.group(1).split(";"):
                head = re.sub(r"^(?:a|an|the)\s+", "", concept.split(",")[0].strip().lower())
                key = " ".join(reg.canon(x) for x in reg.chain.words_of(head))
                if key:
                    adding.setdefault(key, step)
    return bold, adding, word_for_word, seen


SUBJECT = re.compile(r"^(?:(?:A|An|The)\s+)?([A-Za-z0-9+−'’ -]{1,48}?)\s+(?:is|are)\s")
NO_SUBJECT = {"it", "this", "that", "these", "those", "each", "both", "there", "here", "its", "their", "they",
              "such", "what", "with", "by", "for", "at", "in", "of", "as", "from", "to", "and", "or", "but",
              "if", "when", "while", "so", "then", "one", "two", "three", "no", "not", "only", "all", "any"}


def says_of(reg, sentence):
    """The name a sentence says of, by its form alone: its words ahead of is or are."""
    m = SUBJECT.match(sentence.replace("*", ""))
    if not m:
        return ""
    toks = reg.chain.words_of(m.group(1))
    if not toks or len(toks) > 4 or toks[0] in NO_SUBJECT:
        return ""
    return " ".join(reg.canon(x) for x in toks)


def the_steps_and_their_words(root, reg):
    """Exhibit THIRTY's steps, with a step's words in bold, and its words not yet in bold: a concept of
    its line of Adding that is a word of the step's own sentence, of three words or fewer."""
    c = reg.chain
    files = sorted(glob.glob(os.path.join(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")))
    if not files:
        sys.exit("no Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md at " + str(root))
    steps, seen, group = [], 0, ""
    for line in open(files[-1], encoding="utf-8").read().split("\n"):
        g = re.match(r"^## (\d+ .+)$", line)
        if g:
            group = g.group(1)
            continue
        m = re.match(r"^(\d+)\. (.+)$", line)
        if m and group and int(m.group(1)) == seen + 1:
            seen = int(m.group(1))
            steps.append([seen, group, m.group(2).strip(), ""])
            continue
        a = re.match(r"^\s*\*Adding: (.+?)\.?\*\s*$", line)
        if a and steps and not steps[-1][3]:
            steps[-1][3] = a.group(1)
    theirs = Path(root) / "incoming/v408chain/instruments/the_living_register_of_co-chaining_sentences.py"
    if theirs.exists():                                           # the steps, by v408chain's own instrument
        spec = importlib.util.spec_from_file_location("living_register", theirs)
        living = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(living)
        _, by_theirs = living.the_steps(root)
        one = sum(1 for (n, _, s, _), (m, _, s2) in zip(steps, by_theirs) if n == m and s == s2)
        print(f"the steps by v408chain's own instrument: {len(by_theirs)}; one with this instrument's, word for word: {one}")
    for _, _, s, _ in steps:
        reg.vocab |= {c.singular(x)[0] for x in c.words_of(s)}
    key_of = lambda words: " ".join(reg.canon(x) for x in c.words_of(words))
    line_name = {k: reg.place[r] for k, r in reg.naming.items() if reg.rows[r][1] == "a line of both"}
    step_bold, step_add, own_of = {}, {}, {}
    reg.head_add = {}                                             # a concept's head -> the step whose line of Adding adds it
    with_bold = in_sentence = no_word = 0
    for n, _, s, adding in steps:
        mine = []
        said_here = [reg.canon(x) for x in c.words_of(s)]
        inside = lambda k: any(said_here[j:j + len(k.split(" "))] == k.split(" ") for j in range(len(said_here)))
        found_here = False
        for b in re.findall(r"\*\*([^*]+)\*\*", s):
            k = key_of(b)
            if k:
                step_bold.setdefault(k, n)
                mine.append(k)
        for concept in adding.split(";"):
            head = re.sub(r"^(?:a|an|the)\s+", "", concept.split(",")[0].strip().lower())
            k = key_of(head)
            words = k.split(" ")
            if not k or len(words) > 3 or (len(words) == 1 and (k in c.PLAIN or k in c.FRAME or k in c.KNOWN or k in c.GIVEN)):
                continue
            if not inside(k):                                     # a name apart from the sentence is no name of it
                continue
            found_here = True
            reg.head_add.setdefault(k, n)
            if k not in step_bold:
                step_add.setdefault(k, n)
            if (step_bold.get(k) == n or step_add.get(k) == n) and k not in mine:
                mine.append(k)
        own_of[n] = mine
        if re.search(r"\*\*[^*]+\*\*", s):
            with_bold += 1
        elif found_here:
            in_sentence += 1
        else:
            no_word += 1
    reg.naming = {**{k: -1 for k in list(step_bold) + list(step_add)}, **reg.naming}
    reg.single = {k for k in reg.naming if " " not in k}
    reg.longest = max(len(k.split(" ")) for k in reg.naming)
    return files, steps, line_name, step_bold, step_add, own_of, (with_bold, in_sentence, no_word)


RESOLVED_29 = [                                                   # a partner's words of 29 November, at the exchange
    ("lay", r"^(?:lay|lays|laid|laying)$"), ("stepped", r"^(?:stepped|stepping)$"),
    ("goes", r"^(?:go|goes|going|gone|went)$"), ("alike", r"^alike$"), ("beside", r"^beside$"),
    ("receive", r"^receiv(?:e|es|ed|ing)$"), ("round", r"^rounds?$"), ("loop", r"^loop(?:s|ing)?$"),
    ("a torus, as an existing thing", r"^(?:torus|tori)$"),
]


def the_words_resolved_out(root):
    """A word -> its list: a released word, a word of no natural naming, or a partner's word of 29 November."""
    out = []
    released = Path(root) / "kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/released_words.txt"
    if released.exists():
        words = {w.strip().lower() for w in released.read_text(encoding="utf-8").split("\n")
                 if w.strip() and not w.startswith("#")}
        out.append(("a released word", lambda k, words=words: k in words))
    theirs = Path(root) / "incoming/v404mgr/instruments/words_of_no_natural_naming_in_a_page.py"
    if theirs.exists():
        spec = importlib.util.spec_from_file_location("no_natural_naming", theirs)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        pats = [re.compile(pat, re.I) for _, pat in mod.WORDS]
        out.append(("a word of no natural naming", lambda k, pats=pats: any(x.fullmatch(k) for x in pats)))
    mine = [re.compile(pat, re.I) for _, pat in RESOLVED_29]
    out.append(("a partner's word of 29 November", lambda k, mine=mine: any(x.match(k) for x in mine)))
    cycling = re.compile(r"^(?:[\w-]+-)?cycl(?:e|es|ing|ings)$", re.I)
    out.append(("a cycling, open at the gathering as a round or not", lambda k: bool(cycling.match(k))))
    return out


def the_naming(root, reg, steps, step_bold, step_add):
    """A name for all the steps, a word of the step's own sentence, by a partner's saying of 29 November:
    a best name from the priors and nexts threaded back and forward, a sentence a between concept,
    a same-named sentence or not.

    How a name is chosen, in this order:
      in bold           the step's word in bold
      at Adding         of the sentence's words, the one its own line of Adding says ahead of the others,
                        a word threaded forward ahead of a word that is not
      by its threads    with no word of the sentence at its line of Adding: a word entering here and said
                        after it, what the sentence says of ahead of the others; then what it says of,
                        threaded back and forward; then its most particular word threaded both ways
    A name's thread back is the newest step ahead saying it, and its thread forward the next step after."""
    import bisect
    c = reg.chain
    says = {n: reg.co_chain(s) for n, _, s, _ in steps}
    at = {}
    for n in sorted(says):
        for k in says[n]:
            at.setdefault(k, []).append(n)

    def thread(k, n):
        rows = at[k]
        i = bisect.bisect_left(rows, n)
        return (rows[i - 1] if i > 0 else None, rows[i + 1] if i + 1 < len(rows) else None)

    def in_order_of(words, keys):
        toks = [reg.canon(x) for x in c.words_of(words)]
        pos = {}
        for k in keys:
            kt = k.split(" ")
            for j in range(len(toks) - len(kt) + 1):
                if toks[j:j + len(kt)] == kt:
                    pos[k] = (j, -len(kt))
                    break
        return sorted(pos, key=lambda k: pos[k])

    def subject(n, s):
        m = SUBJECT.match(s.replace("*", ""))
        if not m:
            return None
        raw = c.words_of(m.group(1))
        if not raw or len(raw) > 5 or raw[0] in NO_SUBJECT:
            return None
        toks, best = [reg.canon(x) for x in raw], None
        for k in says[n]:
            kt = k.split(" ")
            for j in range(len(toks) - len(kt) + 1):
                if toks[j:j + len(kt)] == kt and (best is None or (j + len(kt), len(kt)) > best[:2]):
                    best = (j + len(kt), len(kt), k)
        return best[2] if best else None

    named = {}
    for n, group, s, adding in steps:
        keys = list(says[n])
        bold = [k for k in (" ".join(reg.canon(x) for x in c.words_of(b)) for b in re.findall(r"\*\*([^*]+)\*\*", s)) if k]
        said_at_adding = in_order_of(adding, keys)
        name, how = None, "none"
        if bold:
            name, how = bold[0], "in bold"
            if n not in at.get(name, []):                         # a given concept in bold has no row: by its letters
                want = name.split(" ")
                at[name] = sorted({m for m, _, s2, _ in steps
                                   for toks in [[reg.canon(x) for x in c.words_of(s2)]]
                                   if any(toks[j:j + len(want)] == want for j in range(len(toks)))} | {n})
        elif said_at_adding:
            forward = [k for k in said_at_adding if thread(k, n)[1] is not None]
            back = [k for k in said_at_adding if thread(k, n)[0] is not None]
            name, how = (forward or back or said_at_adding)[0], "at Adding"
        elif keys:
            info = {k: thread(k, n) for k in keys}
            enters = [k for k in keys if info[k][0] is None and info[k][1] is not None]
            between = [k for k in keys if info[k][0] is not None and info[k][1] is not None]
            ends = [k for k in keys if info[k][0] is not None and info[k][1] is None]
            of = subject(n, s)
            particular = lambda k: (len(at[k]), keys.index(k))
            if enters:
                name = of if of in enters else enters[0]
            elif of in between:
                name = of
            elif between:
                name = min(between, key=particular)
            else:
                name = min(ends or keys, key=particular)
            how = "by its threads"
        back, forward = thread(name, n) if name else (None, None)
        opening_words = [reg.canon(x) for x in c.words_of(re.sub(r"^(?:a|an|the|each)\s+", "", adding.strip().lower()))]
        opens = bool(name) and opening_words[:len(name.split(" "))] == name.split(" ")
        named[n] = {"name": name, "how": how, "back": back, "forward": forward, "opens": opens,
                    "enters": at[name][0] if name else None, "steps": len(at[name]) if name else 0,
                    "bold": bold, "adding_first": said_at_adding[0] if said_at_adding else None,
                    "in_bold_at": step_bold.get(name) if name else None,
                    "added_at": step_add.get(name) if name else None}
    return named, at


def in_bold(sentence, name, reg):
    """The sentence with its name in bold: a suggesting, its words as they are."""
    if "**" in sentence or not name:
        return sentence
    c, want = reg.chain, name.split(" ")
    spans = [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"[A-Za-z0-9+−][A-Za-z0-9'’+−-]*", sentence)]
    spans = [(a, b, w) for a, b, w in spans if w.lower().strip("-'’")]
    toks = [reg.canon(w.lower().strip("-'’")) for _, _, w in spans]
    for j in range(len(toks) - len(want) + 1):
        if toks[j:j + len(want)] == want:
            a, b = spans[j][0], spans[j + len(want) - 1][1]
            word = sentence[a:b]
            cut = re.search(r"(?:’|')s$|s(?:’|')$", word)
            if cut and len(want) == 1:
                b -= len(word) - cut.start() - (1 if word.endswith(("s'", "s’")) else 0)
            return sentence[:a] + "**" + sentence[a:b] + "**" + sentence[b:]
    return sentence


def the_incoherings(root, reg, steps, named, at, step_add):
    """What the naming finds, a row a finding: for resolving or dissolving, deciding nothing."""
    by = {n: (g, s, a) for n, g, s, a in steps}
    found = []
    for n, g, s, adding in steps:                                 # a word a line of Adding adds, said ahead of its step
        v = named[n]
        k = v["name"]
        if k and v["enters"] < n and reg.head_add.get(k) == n:
            ahead = [m for m in at[k] if m < n]
            found.append(["a word its line of Adding adds, said at steps ahead of it", k, n, ahead[0],
                          f"said at {len(ahead)} steps ahead of step {n}, from step {ahead[0]} on", s])
    for n, g, s, adding in steps:                                 # the word in bold, and the line of Adding's own
        v = named[n]
        if v["bold"] and v["adding_first"] and v["adding_first"] not in v["bold"]:
            found.append(["its word in bold is not its line of Adding's opening word", v["bold"][0], n, "",
                          f"its line of Adding opens with {v['adding_first']}", s])
    lists = the_words_resolved_out(root)
    seen = {}
    for n, g, s, adding in steps:
        k = named[n]["name"]
        if k:
            seen.setdefault(k, []).append(n)
    for k, rows in sorted(seen.items(), key=lambda kv: -len(kv[1])):
        for label, test in lists:
            if any(test(w) for w in k.split(" ")):
                found.append(["a name that is " + label, k, rows[0], "",
                              f"the name of {len(rows)} steps", by[rows[0]][1]])
                break
    for n, g, s, adding in steps:
        v = named[n]
        if v["name"] and v["back"] is None and v["forward"] is None:
            found.append(["a name no other step says", v["name"], n, "", "said at this step alone", s])
        elif v["name"] and v["how"] != "in bold" and v["forward"] is None:
            found.append(["a name no later step says", v["name"], n, v["back"], "its thread ends at this step", s])
        if not v["name"]:
            found.append(["no name found", "", n, "", "no word of its sentence is a name or a word of a row", s])
    return found


def the_findings_at_a_step(found):
    at_step = {}
    for kind, name, n, with_step, finding, _ in found:
        at_step.setdefault(n, []).append(f"{kind}: {name}, {finding}" if name else kind)
    return at_step


def the_naming_said(root, reg, out_dir=None):
    files, steps, line_name, step_bold, step_add, own_of, sizes = the_steps_and_their_words(root, reg)
    named, at = the_naming(root, reg, steps, step_bold, step_add)
    found = the_incoherings(root, reg, steps, named, at, step_add)
    how = {}
    for v in named.values():
        how[v["how"]] = how.get(v["how"], 0) + 1
    naming = sum(1 for n, v in named.items() if v["name"] and v["enters"] == n)
    same = sum(1 for n, v in named.items() if v["name"] and v["enters"] != n)
    both_ways = sum(1 for v in named.values() if v["back"] is not None and v["forward"] is not None)
    names = {}
    for n, v in named.items():
        if v["name"]:
            names.setdefault(v["name"], []).append(n)
    print(os.path.basename(files[-1]))
    print(f"{len(steps)} steps named: {how.get('in bold', 0)} by their word in bold, {how.get('at Adding', 0)} by the word of the "
          f"sentence their line of Adding says, {how.get('by its threads', 0)} by their threads alone, {how.get('none', 0)} with none")
    print(f"   {len(names)} names; a step its name enters at: {naming}; a same-named step, its name said ahead of it: {same}")
    print(f"   a name threaded back and forward at its step: {both_ways}")
    print("   the names of most steps: " + ", ".join(f"{k} {len(v)}" for k, v in sorted(names.items(), key=lambda kv: -len(kv[1]))[:16]))
    kinds = {}
    for f in found:
        kinds[f[0]] = kinds.get(f[0], 0) + 1
    print("what the naming finds, a kind and its number:")
    for k, v in kinds.items():
        print(f"   {v:>4}  {k}")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        a = os.path.join(out_dir, "The_naming_of_Exhibit_THIRTY_s_steps_from_their_threads.csv")
        with open(a, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Step", "Its part", "The sentence, its name in bold", "Its name", "How its name is chosen",
                        "The step its name enters at", "Its thread back, a step", "Its thread forward, a step",
                        "Steps saying its name", "Its line of Adding"])
            for n, g, s, adding in steps:
                v = named[n]
                w.writerow([n, g, in_bold(s, v["name"], reg), v["name"] or "", v["how"], v["enters"] or "",
                            v["back"] or "", v["forward"] or "", v["steps"], adding])
        b = os.path.join(out_dir, "The_incoherings_the_naming_of_the_steps_finds.csv")
        with open(b, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["The kind", "The name", "The step", "With, a step", "The finding", "The step's sentence"])
            w.writerows(found)
        print("written:", a, len(steps), "rows;", b, len(found), "rows")
    return steps, named, found


NUMBER_WORDS = set("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                   "seventeen eighteen nineteen twenty thirty forty fifty sixty hundred nought".split())


def a_number_alone(name):
    one = "|".join(NUMBER_WORDS)
    return name != "0" and all(re.fullmatch(rf"\d+|(?:{one})(?:-(?:{one}))*", w) for w in name.split(" "))


def the_ten(root):
    """Natural Naming 4.9's ten unchangeables, a name split at fixed: the fixing's word -> the unchangeable."""
    files = sorted(glob.glob(os.path.join(root, "Exhibit_TWENTY_Natural_Naming_v*.md")))
    ten = {}
    if not files:
        return ten
    text = open(files[-1], encoding="utf-8").read()
    at = text.rfind("## 4.9 Ten unchangeables")
    block = text[at:text.find("## 4.10", at)] if at >= 0 else ""
    for m in re.finditer(r"^- \*\*(an? [\w-]+ fixed (?:as|from|to) .+?)\*\*", block, re.M):
        ten[re.findall(r"[\w-]+", m.group(1).lower())[-1]] = m.group(1)
    for m in re.finditer(r"([\w-]+)-(?:regressing|seeking|enumerating|choosing|demanding|reaching|pinning)", block):
        ten.setdefault(m.group(1).lower(), "a similar fixing, " + m.group(0))
    thirty = sorted(glob.glob(os.path.join(root, "Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md")))
    if thirty:                                                    # Exhibit THIRTY's own step of the ten's kinds
        for line in open(thirty[-1], encoding="utf-8").read().split("\n"):
            if "Ten unchangeables are of four kinds" in line:
                for m in re.finditer(r"(an? [\w-]+ fixing (?:as|to|from) (?:an? |one )?([\w-]+))", line):
                    ten.setdefault(m.group(2).lower(), m.group(1))
    return ten


def the_names_in_bold(root, reg, out_dir, same_named="", weighed=""):
    """Exhibit THIRTY's file with its steps' names in bold, written in OUT_DIRECTORY outside the set, for an
    offer into the next version. No word is altered: two marks of bold are set at a name, and nothing more.
    By a partner's saying of 29 November, 17:47, no step waits for a reason: a name is offered, and a
    suggesting of a session or a partner revises it. A table of a session's look gives a step a name of
    the look's own choosing; with it and --same-named all, all the steps after the opening have a name.
    A name is set in bold at a step with no bold whose own line of Adding opens with that name, a word of
    the step's sentence. Waiting, with no bold set: the opening's steps 1 to 70, one sentence at two living
    files; a name that is a word resolved out; a name that is a fixing's word of the ten, Natural Naming
    4.9 with Exhibit THIRTY's own steps of the ten; a name chosen by its threads alone; a
    name its line of Adding says after its opening word; and a name in a quotation in italics. A name's
    own step is the step it enters at, or the step whose line of Adding adds it. A same-named
    sentence, its name said at a step ahead of it, waits, with no --same-named: a word in bold is then at
    the one step its name enters at, as the living file has its words in bold now. With --same-named own,
    a same-named sentence has its name in bold where its name's own step has it in bold ahead of it, in
    that step's own form; with --same-named all, all of them."""
    files, steps, line_name, step_bold, step_add, own_of, sizes = the_steps_and_their_words(root, reg)
    named, threads = the_naming(root, reg, steps, step_bold, step_add)
    ten = the_ten(root)
    opening = sum(1 for r in reg.rows if r[1] == "the opening")
    text = open(files[-1], encoding="utf-8").read().split("\n")
    sentence_of = {n: s for n, _, s, _ in steps}
    bold_at = {}                                                  # a name -> the steps with it in bold now
    for n, _, _, _ in steps:
        for k in named[n]["bold"]:
            bold_at.setdefault(k, []).append(n)
    looked = {}                                                   # a session's look: a step, its name, weighed is
    if weighed:
        with open(weighed, encoding="utf-8", newline="") as f:
            for row in list(csv.reader(f))[1:]:
                if not row[2].startswith("is"):
                    continue
                n, key = int(row[0]), " ".join(reg.canon(x) for x in reg.chain.words_of(row[1]))
                looked[n] = key
                if named[n]["name"] != key and not named[n]["bold"]:   # a name of the look's own choosing
                    rows_saying = threads.get(key, [n])
                    named[n].update(name=key, how="by a session's look", opens=True,
                                    enters=min(rows_saying + [n]))
    out, held, set_bold, seen, group = [], [], 0, 0, ""
    for line in text:
        g = re.match(r"^## (\d+ .+)$", line)
        if g:
            group = g.group(1)
        m = re.match(r"^(\d+)\. (.+)$", line)
        if not (m and group and int(m.group(1)) == seen + 1):
            out.append(line)
            continue
        n = seen = int(m.group(1))
        s, name = m.group(2), named[n]["name"]
        why, its_own, ahead_in_bold = "", True, []
        if n <= opening:
            why = "the opening's, one sentence at two living files"
        elif "**" in s:
            why = "a word in bold already"
        elif not name:
            why = "no name"
        else:
            is_by_a_look = looked.get(n) == name
            fix = [ten[w] for w in name.split(" ") if w in ten]
            if fix and not is_by_a_look:
                why = "its name is a fixing's word of the ten, with no look yet: " + fix[0]
            # a number alone is a name, by a partner's word of 29 November, 16:01: a number in the natural
            # numberings is a same-named same-existing thing in its own 0 1 universe
            if not why and named[n]["how"] == "by its threads" and not is_by_a_look:
                why = "its name is by its threads alone, with no look yet"
            if not why and not named[n]["opens"] and not is_by_a_look:
                why = "its name is after its line of Adding's opening word, with no look yet"
            # a name's own step: the step it enters at, or the step whose line of Adding adds it
            its_own = named[n]["enters"] == n or step_add.get(name) == n
            ahead_in_bold = [m for m in bold_at.get(name, []) if m < n]
            if not why and not its_own and not same_named:
                why = "a same-named sentence, with no --same-named"
            if not why and not its_own and same_named == "own" and not ahead_in_bold:
                why = "a same-named sentence, its name's own step with no bold yet, with --same-named own"
        new = s if why else in_bold(s.strip(), name, reg)
        if not why and not its_own and same_named == "own":
            # a same-named sentence: its word in bold as a step ahead has it, letter for letter
            at_own = {b.lower() for m in ahead_in_bold for b in re.findall(r"\*\*([^*]+)\*\*", sentence_of[m])}
            mine = re.search(r"\*\*([^*]+)\*\*", new)
            if mine and mine.group(1).lower() not in at_own:
                why = "a same-named sentence, its name in an other form than at its own step"
        if not why:
            a = new.find("**")
            if a < 0:
                why = "its name is a part of a joined word"
            elif any(i.start() < a < i.end() for i in re.finditer(r"(?<!\*)\*(?!\*)[^*\n]+?(?<!\*)\*(?!\*)", s)):
                why = "its name is in a quotation in italics"
        if why:
            out.append(line)
            if n > opening and why != "a word in bold already":
                held.append([n, group, name or "", why, s])
            continue
        lead = len(s) - len(s.lstrip())
        new_line = line[:m.start(2)] + s[:lead] + new + s[lead + len(s.strip()):]
        assert new_line.replace("*", "") == line.replace("*", "") and new_line.count("**") == line.count("**") + 2
        out.append(new_line)
        set_bold += 1
    assert len(out) == len(text) and [x.replace("*", "") for x in out] == [x.replace("*", "") for x in text]
    kinds = {}
    for h in held:
        k = h[3].split(":")[0]
        kinds[k] = kinds.get(k, 0) + 1
    print(os.path.basename(files[-1]))
    print(f"{len(steps)} steps: a name set in bold at {set_bold}; the opening's {opening} as they are; with no bold set yet: {len(held)}")
    for k, v in sorted(kinds.items(), key=lambda kv: -kv[1]):
        print(f"   {v:>4}  {k}")
    print(f"no word altered: {len(text)} lines, all one with the file's own with their marks away; {set_bold} lines with two marks more")
    os.makedirs(out_dir, exist_ok=True)
    a = os.path.join(out_dir, os.path.basename(files[-1]))
    with open(a, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("written:", a)
    if held:
        b = os.path.join(out_dir, "The_steps_with_no_bold_set_yet_at_Exhibit_THIRTY_s_next_version.csv")
        with open(b, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Step", "Its part", "Its name", "With no bold yet, by", "The step's sentence"])
            w.writerows(held)
        print("written:", b, len(held), "rows")


def the_place(root, reg, out_dir, day=""):
    """The one register for the place: the lines of both, Exhibit THIRTY's steps, the sentences of
    ONE to SIX, and the sessions' sentences whole by the lines, a sentence a record with its links.
    Written as register.json, one array with a record a line, in OUT_DIRECTORY outside the set."""
    import json
    c = reg.chain
    files, steps, line_name, step_bold, step_add, own_of, (with_bold, in_sentence, no_word) = the_steps_and_their_words(root, reg)
    named, threads = the_naming(root, reg, steps, step_bold, step_add)
    findings = the_findings_at_a_step(the_incoherings(root, reg, steps, named, threads, step_add))

    sid = lambda n: f"T{n}"
    order, records = {}, []
    window = [r for r in reg.rows if r[1] == "a line of both"]
    parts = [(i, r) for i, r in enumerate(reg.rows) if r[1] == "ONE to SIX"]
    opening = [norm(r[3]) for r in reg.rows if r[1] == "the opening"]
    step_text = {norm(s): n for n, _, s, _ in reversed(steps)}
    for i, r in enumerate(window):
        order[r[0]] = i
    notes_at_opening = {}
    for i, r in enumerate(reg.rows):
        if r[1] == "the opening" and reg.gathered.get(i) and norm(r[3]) in step_text:
            notes_at_opening[step_text[norm(r[3])]] = reg.gathered[i]

    def links(said, me, tier):
        """prior: a row ahead in its own sequence naming a name it says; ahead: that row after it;
        across: a line of both at a step's name, or a step at a line's name, two sequences not yet one."""
        prior, ahead, across = [], [], []
        for k, kind in said.items():
            if kind != "NAME":
                continue
            if k in line_name and line_name[k] != me:
                if tier == "step":
                    across.append([k, line_name[k]])
                elif tier == "line" and order[line_name[k]] > order[me]:
                    ahead.append([k, line_name[k]])
                else:
                    prior.append([k, line_name[k], "a line of both"])
            n = step_bold.get(k) or step_add.get(k)
            if n and sid(n) != me:
                by = "in bold" if k in step_bold else "not yet in bold"
                if tier == "line":
                    across.append([k, sid(n)])
                elif tier == "step" and n > int(me[1:]):
                    ahead.append([k, sid(n)])
                else:
                    prior.append([k, sid(n), by])
        return prior, ahead, across

    def open_words(said):
        return [k for k, kind in said.items() if kind == "WORD"]

    for num, sent in [(r[0], r[3]) for r in window]:
        said = reg.co_chain(sent)
        own = [k for k, pl in line_name.items() if pl == num]
        prior, ahead, across = links(said, num, "line")
        records.append({"id": num, "t": "line", "g": "The lines of both, in the window's order", "s": sent,
                        "o": own, "p": prior, "a": ahead, "x": across, "q": open_words(said)})
    for n, grp, s, adding in steps:
        said = reg.co_chain(s)
        prior, ahead, across = links(said, sid(n), "step")
        for k in own_of[n]:
            if k in line_name and [k, line_name[k]] not in across:
                across.append([k, line_name[k]])
        rec = {"id": sid(n), "t": "step", "g": grp, "s": s, "o": own_of[n], "p": prior, "a": ahead,
               "x": across, "q": open_words(said), "ad": adding}
        v = named[n]
        if v["name"]:
            rec["nm"], rec["nh"], rec["ne"] = v["name"], v["how"], sid(v["enters"])
            if v["back"]:
                rec["tb"] = sid(v["back"])
            if v["forward"]:
                rec["tf"] = sid(v["forward"])
            rec["sb"] = in_bold(s, v["name"], reg)
            rec["ns"] = v["steps"]
        if findings.get(n):
            rec["f"] = findings[n]
        if norm(s) in opening:
            rec["op"] = 1
        if notes_at_opening.get(n):
            rec["n"] = notes_at_opening[n]
        records.append(rec)
    for i, r in parts:
        said = reg.co_chain(r[3])
        prior, _, _ = links(said, r[0], "part")
        rec = {"id": r[0], "t": "part", "g": reg.heading[r[2]], "s": r[3], "o": [], "p": prior, "a": [],
               "q": open_words(said)}
        at = [int(x[1][1:]) for x in prior if x[1].startswith("T")]
        if at:
            rec["af"] = max(at)
        if norm(r[3]) in step_text:
            rec["wf"] = sid(step_text[norm(r[3])])
        subject = says_of(reg, r[3])
        if subject:
            rec["so"] = subject
        if reg.gathered.get(i):
            rec["n"] = reg.gathered[i]
        records.append(rec)
    # the incoming: the sessions' sentences whole by the lines and no line of both, v408chain's table
    table = Path(root) / "incoming/v408chain/The_sessions_sentences_whole_by_the_opening_s_lines_and_no_line_of_both.csv"
    incoming = 0
    if table.exists():
        with open(table, encoding="utf-8", newline="") as f:
            for k, row in enumerate(list(csv.reader(f))[1:], 1):
                folder, sent = row[0], row[1]
                said = reg.co_chain(sent)
                prior, _, _ = links(said, f"I{k}", "incoming")
                near = [[", ".join(both[:4]), reg.place[j]] for _, j, both in reg.nearest(said, 3)]
                records.append({"id": f"I{k}", "t": "incoming", "g": "A session's sentence, whole by the lines: " + folder,
                                "s": sent, "o": [], "p": prior, "a": [], "w": near, "q": open_words(said)})
                incoming += 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "register.json")
    with open(target, "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in records) + "\n]\n")
    made = {"natural_intelligence": os.path.basename(the_file(root)), "exhibit_thirty": os.path.basename(files[-1]),
            "lines": len(window), "steps": len(steps), "parts": len(parts), "incoming": incoming,
            "links": sum(len(r["p"]) for r in records),
            "names": len(set(line_name) | set(step_bold) | set(step_add)),
            "with_bold": with_bold, "in_sentence": in_sentence, "no_word": no_word,
            "line_names": len(line_name), "bold": len(step_bold), "adding": len(step_add),
            "opening_steps": sum(1 for r in records if r.get("op")), "day": day}
    with open(os.path.join(out_dir, "made.json"), "w", encoding="utf-8") as f:
        json.dump(made, f, ensure_ascii=False)
    no_prior = sum(1 for r in records if r["t"] == "step" and not r["p"])
    ahead = sum(1 for r in records if r["a"])
    by_name = {}
    for r in records:
        if r["t"] == "step":
            for k, to in r["a"]:
                by_name.setdefault((k, to), []).append(int(r["id"][1:]))
    print(f"the place's register: {len(records)} records: {len(window)} lines of both, {len(steps)} steps, "
          f"{len(parts)} sentences of ONE to SIX, {incoming} of the sessions")
    print(f"   steps with a word in bold: {with_bold}; with no bold, and the concept their line of Adding says a word "
          f"of the sentence itself, of three words or fewer: {in_sentence}; with no such word: {no_word}")
    print(f"   names: {made['names']}: {len(line_name)} of a line of both, {len(step_bold)} of a step in bold, "
          f"{len(step_add)} more a word of a step's own sentence, not yet in bold")
    no_next = sum(1 for n, *_ in steps if not any(x[1] == sid(n) for r in records for x in r["p"]))
    print(f"   steps no row after them links to: {no_next}")
    print(f"   links, a sentence to the row naming a name it says: {made['links']}")
    print(f"   steps with no link to a row ahead: {no_prior}; records saying a name ahead of its row: {ahead}")
    print(f"   steps word for word a sentence of the opening as the file has it: {made['opening_steps']} of {len(opening)}")
    print("   a word not yet in bold said at steps ahead of its own step, the most: a word, its step, the steps ahead, the earliest")
    for (k, to), at in sorted(by_name.items(), key=lambda kv: -len(kv[1]))[:12]:
        print(f"      {k:<24}{to:>6}{len(at):>6}{min(at):>6}")
    print("written:", target, os.path.getsize(target), "bytes")


def say_ping(reg, sentence, top=3):
    said = reg.co_chain(sentence)
    named = [(k, reg.place[reg.naming[k]]) for k, kind in said.items() if kind == "NAME"]
    with_row = [(k, reg.place[reg.entering[k]]) for k, kind in said.items() if kind == "WORD" and k in reg.entering]
    open_ = [k for k, kind in said.items() if kind == "WORD" and k not in reg.entering]
    near = reg.nearest(said, top)
    return named, with_row, open_, near


def main():
    args = sys.argv[1:]
    if not args or not os.path.isdir(args[0]):
        sys.exit(__doc__)
    root = args[0]
    reg = Register(root)
    out_dir = args[args.index("--csv") + 1] if "--csv" in args else None

    if "--bold" in args:
        weighed = args[args.index("--weighed") + 1] if "--weighed" in args else ""
        mode = ""
        if "--same-named" in args:
            after = args[args.index("--same-named") + 1:]
            mode = after[0] if after and after[0] in ("own", "all") else "all"
        the_names_in_bold(root, reg, args[args.index("--bold") + 1], mode, weighed)
        return

    if "--naming" in args:
        rest = args[args.index("--naming") + 1:]
        the_naming_said(root, reg, rest[0] if rest and not rest[0].startswith("--") else None)
        return

    if "--place" in args:
        the_place(root, reg, args[args.index("--place") + 1],
                  args[args.index("--day") + 1] if "--day" in args else "")
        return

    if "--ping" in args:
        sentence = args[args.index("--ping") + 1]
        named, with_row, open_, near = say_ping(reg, sentence, 5)
        print("  " + sentence)
        print("     its names, a name and the row naming it: " + (" · ".join(f"{k} {p}" for k, p in named) or "none"))
        print("     its words no sentence names, a word and the row it enters at: " + (" · ".join(f"{k} {p}" for k, p in with_row) or "none"))
        print("     open, said at no row: " + (", ".join(open_) or "none"))
        print("     the rows of ONE to SIX it is with most, by its names alone:")
        for score, j, both in near:
            print(f"       {reg.place[j]}  {reg.heading[reg.rows[j][2]]}")
            print(f"           {reg.rows[j][3]}")
            print(f"           with: {', '.join(both)}")
        return

    if "--page" in args:
        page = args[args.index("--page") + 1]
        ss = reg.chain.sentences_of(Path(page).read_text(encoding="utf-8"))
        table = []
        for s in ss:
            named, with_row, open_, near = say_ping(reg, s, 1)
            where = (reg.place[near[0][1]], reg.heading[reg.rows[near[0][1]][2]], reg.rows[near[0][1]][3]) if near else ("", "", "")
            table.append([s, " · ".join(f"{k} {p}" for k, p in named), ", ".join(k for k, _ in with_row),
                          ", ".join(open_), where[0], where[1], where[2]])
            print(f"  {s}\n     names {len(named)}, open {len(open_)}" + (f": {', '.join(open_)}" if open_ else "") +
                  (f"\n     with {where[0]}, {where[1]}" if near else ""))
        print(f"\n{len(ss)} sentences in italics; with no open word: {sum(1 for r in table if not r[3])}")
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
            target = os.path.join(out_dir, "The_pings_of_a_page_at_the_register.csv")
            with open(target, "w", newline="", encoding="utf-8") as f:
                c = csv.writer(f)
                c.writerow(["The sentence", "Its names, a name and the row naming it", "Its words no sentence names",
                            "Open, said at no row", "The row of ONE to SIX it is with most", "Its section's heading",
                            "The living sentence, word for word"])
                c.writerows(table)
            print("written:", target)
        return

    # the register whole
    n = len(reg.rows)
    tiers = {}
    table, adds, ahead_rows = [], {0: 0, 1: 0, 2: 0}, 0
    ahead_by, no_next = {}, 0
    bold, adding, word_for_word, last_step = thirty(root, reg)
    step_of = lambda key: bold.get(key) or adding.get(key)
    with_step, a_step, said_of = 0, 0, {}
    for i, (place, tier, section, sent) in enumerate(reg.rows):
        tiers[tier] = tiers.get(tier, 0) + 1
        own, enters, prior, ahead, nexts = reg.linkings(i)
        its_steps = [(k, step_of(k)) for k in reg.says[i] if step_of(k)]
        after = max((s for _, s in its_steps), default="")
        same = word_for_word.get(norm(sent), "")
        subject = says_of(reg, sent) if tier == "ONE to SIX" else ""
        if subject:
            said_of.setdefault(subject, i)
        if tier == "ONE to SIX":
            with_step += bool(its_steps)
            a_step += bool(same)
        adds[min(2, len(own) + len(enters))] += 1
        ahead_rows += bool(ahead)
        for k, _ in ahead:
            ahead_by[k] = ahead_by.get(k, 0) + 1
        no_next += (not nexts and bool(own or enters))
        table.append([place, tier, reg.heading.get(section, ""), sent,
                      ", ".join(k for k, _ in own), ", ".join(enters),
                      " · ".join(f"{k} {reg.place[r]}" for k, r in prior),
                      " · ".join(f"{k} {reg.place[r]}" for k, r in ahead),
                      len(nexts), " ".join(reg.place[j] for j in nexts[:3]), subject,
                      " · ".join(f"{k} {s}" for k, s in its_steps), after, same, reg.gathered.get(i, "")])
    names = []
    for key, rows in reg.saying.items():
        named = key in reg.naming
        names.append([key, reg.place[reg.naming[key]] if named else "",
                      " ".join(reg.place[r] for r in reg.again.get(key, [])),
                      reg.place[reg.entering[key]], len(rows), ahead_by.get(key, 0),
                      reg.place[said_of[key]] if key in said_of else "", bold.get(key, ""), adding.get(key, "")])
    for key, row in reg.naming.items():
        if key not in reg.saying:
            names.append([key, reg.place[row], "", "", 0, 0, "", bold.get(key, ""), adding.get(key, "")])
    names.sort(key=lambda r: (-r[4], r[0]))

    print(os.path.basename(the_file(root)))
    print(f"{n} rows, one chain: " + ", ".join(f"{v} {k}" for k, v in tiers.items()))
    print(f"{len(reg.naming)} names in bold at a line of both or at the opening; "
          f"{sum(1 for r in names if not r[1])} words no sentence names")
    print(f"rows adding no name and no word: {adds[0]}; one: {adds[1]}; more than one: {adds[2]}")
    print(f"rows saying a name ahead of its naming: {ahead_rows}")
    print(f"rows with a name or a word of their own and no next linking: {no_next}")
    print(f"Natural Intelligence's gathering file: {sum(reg.zones.values())} notes: "
          + ", ".join(f"{v} at {k}" for k, v in reg.zones.items()))
    print(f"   {reg.with_quote} notes quote a living sentence; {reg.found} of them are at a row, at {len(reg.gathered)} rows; "
          f"{reg.with_quote - reg.found} are at no one row")
    print("\nThe rows with most notes gathered at them: a row, its notes, the sentence")
    for i, c in sorted(reg.gathered.items(), key=lambda kv: -kv[1])[:8]:
        print(f"   {reg.place[i]:<9}{c:>4}   {reg.rows[i][3][:96]}")
    print("\nThe names said ahead of their naming at most rows: a name, its naming row, the rows")
    for key, c in sorted(ahead_by.items(), key=lambda kv: -kv[1])[:12]:
        print(f"   {key:<28}{reg.place[reg.naming[key]]:>6}{c:>6}")
    words = [r for r in names if not r[1]]
    print(f"\nExhibit THIRTY, {last_step} steps: {len(bold)} names in bold, {len(adding)} heads of a concept at a line of Adding")
    print(f"   rows of ONE to SIX with a name or a word of a step: {with_step} of {tiers.get('ONE to SIX', 0)}; "
          f"a step word for word: {a_step}")
    print(f"   of the {len(words)} words no sentence names: {sum(1 for r in words if r[7])} a step's name in bold, "
          f"{sum(1 for r in words if not r[7] and r[8])} more a head at a line of Adding, "
          f"{sum(1 for r in words if not r[7] and not r[8])} at no step")
    print("\nThe words no sentence names, said at most rows: a word, the row it enters at, its rows, a row saying of it, its step")
    for r in words[:24]:
        step = f"step {r[7]}, in bold" if r[7] else f"step {r[8]}, at Adding" if r[8] else ""
        print(f"   {r[0]:<26}{r[3]:>8}{r[4]:>6}{r[6]:>9}   {step}")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        a = os.path.join(out_dir, "The_register_of_co-chaining_sentences_of_Natural_Intelligence.csv")
        with open(a, "w", newline="", encoding="utf-8") as f:
            c = csv.writer(f)
            c.writerow(["Its place", "Its tier", "Its section", "The sentence", "Its own name",
                        "Entering with it, a word no sentence names",
                        "Its prior linkings, a name or a word and the row ahead with it",
                        "Said ahead of its naming, a name and its row after",
                        "Its next linkings, their number", "Its three next rows",
                        "It says of, by its form", "Its steps of Exhibit THIRTY, a name and its step",
                        "Its place among the steps, after", "A step word for word",
                        "Notes gathered at it, their number"])
            c.writerows(table)
        b = os.path.join(out_dir, "The_names_of_the_register_of_co-chaining_sentences.csv")
        with open(b, "w", newline="", encoding="utf-8") as f:
            c = csv.writer(f)
            c.writerow(["The name or the word", "Named at", "Named again at", "Enters at", "Rows saying it",
                        "Rows saying it ahead of its naming", "A row of ONE to SIX saying of it",
                        "Exhibit THIRTY's step with it in bold", "Exhibit THIRTY's step with it at its line of Adding"])
            c.writerows(names)
        print("\nwritten:", a, len(table), "rows;", b, len(names), "rows")


if __name__ == "__main__":
    main()
