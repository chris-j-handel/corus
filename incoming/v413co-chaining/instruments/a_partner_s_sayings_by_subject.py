"""A partner's sayings in the sessions' pared transcripts and sayings pages, gathered by subject, with page and line.

Use, from the set's root:
    python3 -I incoming/v413co-chaining/instruments/a_partner_s_sayings_by_subject.py .            the subjects sized
    python3 -I incoming/v413co-chaining/instruments/a_partner_s_sayings_by_subject.py . SUBJECT    its sayings, one apiece

A saying is a numbered or bulleted line opening with a span in italics, at a page of incoming whose name says
transcript or sayings; a saying said at many pages is given once, at its earliest page found. Most such lines are a
partner's sayings; a page's own quotations in that form are among them. It writes no file and decides nothing.
"""
import glob
import os
import re
import sys

SUBJECTS = {
    "co-chaining": r"co.?chain",
    "surface": r"surface",
    "the ten": r"\bten\b|0.?9\b|0 to 9",
    "unrelationing": r"unrelation",
    "dissolving": r"dissolv",
    "bothbothing": r"both.?both",
    "the register and pings": r"register|\bping",
    "priors and nexts": r"prior[^.]{0,30}next|priors|nexts",
    "numberings": r"numbering",
    "rigor": r"rigor",
}
root = sys.argv[1] if len(sys.argv) > 1 else "."
pages = sorted(p for p in glob.glob(os.path.join(root, "incoming/**/*.md"), recursive=True)
               if re.search(r"transcript|saying", os.path.basename(p), re.I))
opening = re.compile(r"^\s*(?:\d+\.|-|\*)\s*\*(?!\*)(.+?)\*(?:\s|$)")
sayings, seen = [], set()
for p in pages:
    for n, line in enumerate(open(p, encoding="utf-8", errors="replace"), 1):
        m = opening.match(line)
        if m and len(m.group(1)) > 12:
            key = re.sub(r"\W+", "", m.group(1).lower())[:120]
            if key not in seen:
                seen.add(key)
                sayings.append((os.path.relpath(p, root), n, m.group(1).strip()))
if len(sys.argv) > 2:
    pattern = re.compile(SUBJECTS.get(sys.argv[2], re.escape(sys.argv[2])), re.I)
    for page, n, s in sayings:
        if pattern.search(s):
            print(f"{page}:{n}\n  {s}\n")
else:
    print(f"{len(sayings)} sayings, once apiece, at {len(pages)} pages")
    for name, pat in SUBJECTS.items():
        print(f"  {name}: {sum(1 for _, _, s in sayings if re.search(pat, s, re.I))}")
