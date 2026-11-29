#!/usr/bin/env python3
"""The places of a word in Natural Intelligence, ONE to SIX.

v408natural's own instrument, of 29 November 2026. It opens Natural
Intelligence's living file at a root and writes nothing in the set.

Usage:  python3 -I the_places_of_a_word_in_ONE_to_SIX.py ROOT [--csv OUT_FILE]

ROOT is a folder with Natural_Intelligence_v*.md: the set's root for the live
file, or the next version's tree for its copy. The parts ONE to SIX are the
sentences under the titles ONE, TWO, THREE, FOUR, FIVE and SIX; the opening
and Exhibit ONE written in the file are passed over.

The words are the ones a partner spoke of from 17 to 29 November that this
session's parts have: within, round, ring, cycle and a torus as a thing.
A place is a sentence, or a title, with the word in it. It decides nothing.
"""
import csv, glob, os, re, sys

WORDS = [
    ("within", r"\bwithin\b"),
    ("round", r"\brounds?\b"),
    ("ring", r"\brings?\b"),
    ("cycle", r"cycl(?:e|es|ing|ings)\b"),
    ("a torus", r"\b(?:a|the|one) torus\b|\btorus's\b|\btori\b"),
]
PARTS = ("ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX")


def sentences(line):
    return [s.strip() for s in re.split(r"(?<=[.!?:])\s+(?=[A-Z*\"0-9])", line.strip()) if s.strip()]


def places(root):
    files = sorted(glob.glob(os.path.join(root, "Natural_Intelligence_v*.md")))
    if not files:
        sys.exit("no Natural_Intelligence_v*.md at " + root)
    part, section, out = None, "", []
    for line in open(files[-1], encoding="utf-8").read().split("\n"):
        h1 = re.match(r"^# (.+)$", line)
        if h1:
            head = h1.group(1).split(" ")[0].strip("·")
            part = head if head in PARTS else None
            continue
        if part is None:
            continue
        h2 = re.match(r"^## (\d+\.\d+) (.*)$", line)
        if h2:
            section = h2.group(1)
            units = [("the title", h2.group(2))]
        else:
            units = [("a sentence", s) for s in sentences(line)]
        for kind, text in units:
            plain = text.replace("*", "")
            for word, pat in WORDS:
                if re.search(pat, plain, re.I):
                    out.append((word, part, section, kind, plain))
    return os.path.basename(files[-1]), out


def main():
    args = [a for a in sys.argv[1:] if a != "--csv"]
    if not args or not os.path.isdir(args[0]):
        sys.exit(__doc__)
    name, out = places(args[0])
    print(name)
    for word, _ in WORDS:
        rows = [r for r in out if r[0] == word]
        by = {}
        for r in rows:
            by[r[2]] = by.get(r[2], 0) + 1
        order = sorted(by, key=lambda s: [int(x) for x in s.split(".")])
        print(f"  {word}: {len(rows)} places" + (": " + ", ".join(f"{s} has {by[s]}" for s in order) if rows else ""))
    if "--csv" in sys.argv:
        target = sys.argv[sys.argv.index("--csv") + 1]
        with open(target, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["The word", "The part", "The section", "A sentence or the title", "Its words"])
            w.writerows(out)
        print("written:", target, len(out), "places")


if __name__ == "__main__":
    main()
