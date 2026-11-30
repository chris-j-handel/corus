"""v411illustrating · the words resolved out of this session's naming and explaining, a partner's sayings of 29 November.

Usage, from the repository's root:
  python3 -I incoming/v411illustrating/instruments/the_words_resolved_out_of_this_session_s_naming.py .

A partner's saying, as said: *lay is not natural naming. stepped is not. goes is not.* With them the word dissolving at
a partner's saying of that morning, *alike*; *beside*, a partner's dissolving the managing session names; and *the same*
said of an observing, by a partner's saying *same-as means same-named thing. this is not observing same*. This instrument goes through all of this session's folder: its
pages, outside a quotation in italics and outside code; its drawings' words, the artboards' text; its instruments'
strings, their docstrings and the lines they say, past a string an instrument looks for in an other session's drawing, a
quotation; and its files' own names. It says a line apiece of a place found,
and all is at none. It writes no file.

Its words, a family a row: lay, lays, laid, laying; stepped, stepping, and step and steps but in a right spiral step,
Natural Mathematics' own naming; go, goes, going, gone, went; alike; beside; the same; and receive, receives, received and
receiving, this session's own: a parity reaching a me is Exhibit ONE's own naming of its 2-now-possibling. And a universe
of mes and the letter p, of a partner's asking of their value: Exhibit ONE's spiral of selves is a spiral of mes, and a
newborn number of them is its number, as 5 or 7, and no letter. And a torus, a partner's saying of 10:28: *we do not refer to a
dead torus as an existing thing. natural torusing socities are living things*; torusing is a living thing's, and a torus no
existing thing; a title of an other session's drawing, quoted in italics, is passed over. And moves and nothing, a
partner's word of 30 November, 07:05, at v412primes: *moves* and *nothing* are no natural naming; a living file's own
sentence quoted in italics, or in a string an instrument looks for in a living file, is passed over.
"""
import ast, glob, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
HERE = os.path.join(ROOT, "incoming", "v411illustrating")
FAMILIES = {
    "lay": r"\b(?:lay|lays|laid|laying)\b",
    "stepped": r"\b(?:stepped|stepping)\b|\b(?<!spiral )steps?\b",
    "goes": r"\b(?:go|goes|going|gone|went)\b",
    "alike": r"\balike\b",
    "beside": r"\bbeside\b",
    "the same": r"\bthe same\b(?!-)",
    "receiving": r"\breceiv(?:e|es|ed|ing)\b",
    "a universe of mes": r"\buniverses? of (?:p |\d+ )?mes\b",
    "the letter p": r"(?<![\w'^{])\d*p(?![\w'}])|2\^p",
    "a torus": r"\btor(?:us|i)\b",
    "moves": r"\b(?:moves?|moving|moved)\b",
    "nothing": r"\bnothing\b",
}


def found(text):
    return [(name, m.group(0)) for name, pat in FAMILIES.items() for m in re.finditer(pat, text, re.I)]


def outside_quotations_and_code(t):
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"`[^`\n]*`", " ", t)
    t = t.replace("**", "")
    return re.sub(r"\*[^*\n]*\*", " ", t)


places = []
for p in sorted(glob.glob(os.path.join(HERE, "**", "*"), recursive=True)):
    if os.path.isdir(p):
        continue
    rel = os.path.relpath(p, HERE)
    for name, w in found(os.path.splitext(os.path.basename(p))[0].replace("_", " ").replace("alike dissolving", "the word dissolving")):
        places.append((rel, "its name", w))   # a name saying the word it dissolves names the word, and is passed over
    if p.endswith(".md"):
        for n, line in enumerate(outside_quotations_and_code(open(p, encoding="utf-8").read()).split("\n"), 1):
            for name, w in found(line):
                places.append((rel, f"line {n}", w))
    elif p.endswith(".dc.html"):
        t = open(p, encoding="utf-8").read()
        t = re.sub(r"<[^>]+>", " ", re.sub(r"<svg.*?</svg>", " ", t, flags=re.S)).replace("&#x27;", "'")
        t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
        for name, w in found(t):
            places.append((rel, "its drawn words", w))
    elif p.endswith(".py") and os.path.basename(p) != os.path.basename(__file__):
        tree = ast.parse(open(p, encoding="utf-8").read())
        quoted = {id(a) for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "said" for a in n.args}
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in quoted:
                for name, w in found(outside_quotations_and_code(node.value)):
                    places.append((rel, f"a string at line {node.lineno}", w))

for rel, where, w in places:
    print(f"  {rel} · {where} · {w}")
print(f"\n{'all is: no place' if not places else f'{len(places)} places'}")
sys.exit(1 if places else 0)
