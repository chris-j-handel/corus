"""v410euler · the words resolved out of this folder's naming and explaining, by a partner's sayings of 29 November.

Use, from the repository's root:
  python3 -I incoming/v410euler/instruments/the_words_resolved_out_of_this_folder_s_naming.py .

A partner's sayings at v411illustrating on 29 November, as typed: *lay is not natural naming. stepped is not. goes is
not.*; *there is no alilke in nature. this word is dissolving*; and *same-as means same-named thing. this is not
observing same.* With them *beside*, a word a partner dissolved at the managing session, as v411illustrating's own
word check names it; and a partner's sayings at this session, *there are no slots and i can not understand this*,
and a partner's is at *with* for *seat*; and a partner's word of 29 November, 12:01, to all the sessions, as
v412primes carries it, *is a round 1-17. there are no rounds in resolving as now never returns*. A partner carries a
learning across the sessions, and this folder's living
side is a resolving in natural naming: the words are resolved out of this folder too.

This instrument looks at the whole folder: its pages, outside a quotation in italics and outside code, and a page's
own paragraph in italics at its head, ahead of its parts; its
instruments' strings and comments, past a string found word for word in a living file of the set or in the math
side's page, a quotation; and its files' own names. It prints a line apiece of a place found, and all is at none. It writes no file.

Its words, a family a row: lay, lays, laid, laying; stepped, stepping, step and steps, with a spiral step, Natural
Mathematics' own naming, passed over; go, goes, going, gone, went; alike; beside; same said of an observing: same
as a word of its own, and not a name joined by a hyphen, as same-as, same-named and next-and-same-existing are; slot
and slots; seat, seats and seated; round and rounds, with around and ground, other words, passed over. In their place,
on the living side, the living files' own naming: same-existing after changing, Exhibit ONE's, for a round.

The math side's page is passed over: it is the math side alone, in the math's own terms, one of the *two sides we are
keeping isolated*, a partner's saying of 28 November, and its own header says nothing on the other sides moves a line
of it.
"""
import ast, glob, io, os, re, sys, tokenize

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.join(ROOT, 'incoming', 'v410euler')
FAMILIES = {
    'lay': r'\b(?:lay|lays|laid|laying)\b',
    'stepped': r'\b(?:stepped|stepping)\b|\b(?<!spiral )steps?\b',
    'goes': r'\b(?:go|goes|going|gone|went)\b',
    'alike': r'\balike\b',
    'beside': r'\bbeside\b',
    'same, of an observing': r'(?<![\w-])same(?![\w-])',
    'slot': r'\bslots?\b',
    'seat': r'\bseat(?:s|ed)?\b',
    'round': r'\brounds?\b',
}
MATH_SIDE = 'Euler_s_formula_math_explaining_the_stable_form_from_its_givens.md'


def found(text):
    return [m.group(0) for pat in FAMILIES.values() for m in re.finditer(pat, text, re.I)]


def outside_quotations_and_code(t):
    t = re.sub(r'```.*?```', ' ', t, flags=re.S)
    t = re.sub(r'`[^`\n]*`', ' ', t)
    t = t.replace('**', '')
    return re.sub(r'\*[^*\n]*\*', ' ', t)


def norm(s):
    return re.sub(r'\s+', ' ', s.replace('**', '').replace('*', '').replace('’', "'")).strip()


LIVING = [norm(open(f, encoding='utf-8').read()) for f in glob.glob(os.path.join(ROOT, '*.md'))]
LIVING.append(norm(open(os.path.join(HERE, MATH_SIDE), encoding='utf-8').read()))   # the math side's own words


def a_quotation(s):
    s = norm(s)
    return len(s.split()) >= 3 and any(s in t for t in LIVING)


places = []
for p in sorted(glob.glob(os.path.join(HERE, '**', '*'), recursive=True)):
    if os.path.isdir(p) or os.path.basename(p) in (os.path.basename(__file__), MATH_SIDE):
        continue
    rel = os.path.relpath(p, HERE)
    for w in found(os.path.splitext(os.path.basename(p))[0].replace('_', ' ')):
        places.append((rel, 'its name', w))
    if p.endswith('.md'):
        text = open(p, encoding='utf-8').read()
        for n, line in enumerate(outside_quotations_and_code(text).split('\n'), 1):
            for w in found(line):
                places.append((rel, f'line {n}', w))
        for n, line in enumerate(text.split('\n'), 1):   # a page's own word in italics at its head, ahead of its parts
            if line.startswith('## '):
                break
            if re.fullmatch(r'\*(?!\*).*(?<!\*)\*', line.strip()):
                for w in found(line.strip()[1:-1]):
                    places.append((rel, f'its head, line {n}', w))
    elif p.endswith('.py'):
        src = open(p, encoding='utf-8').read()
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and not a_quotation(node.value):
                for w in found(outside_quotations_and_code(node.value)):
                    places.append((rel, f'a string at line {node.lineno}', w))
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type == tokenize.COMMENT:
                for w in found(outside_quotations_and_code(tok.string)):
                    places.append((rel, f'a comment at line {tok.start[0]}', w))

for rel, at, w in places:
    print(f'  {rel} · {at} · {w}')
print(f'\n{"is · the words at no place" if not places else f"is-not · {len(places)} places"}')
sys.exit(1 if places else 0)
