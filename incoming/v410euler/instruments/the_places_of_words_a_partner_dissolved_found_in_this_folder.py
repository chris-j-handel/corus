"""v410euler · the places of words a partner dissolved, found in this folder's own sentences, for a next explorer to re-say.

Use, from the repository's root:
  python3 -I incoming/v410euler/instruments/the_places_of_words_a_partner_dissolved_found_in_this_folder.py .

A partner's sayings, as said, each found at the session that carries it:
  27 November, at v410illustrating, its saying 24: *there is no concept of an own 0 coming again in nature. nothing comes again and going back is not possibly existing*
  29 November, 12:01, to all the sessions, as v412primes carries it: *is a round 1-17. there are no rounds in resolving as now never returns*
  30 November, 07:14, at v412primes, its first two sentences: *moves is not natural naming. nothing is not natural naming.*
  30 November, 07:37, at this session: *coming is dissolved and we can send a droplet as it is directionless and resovling is directional prior now next*
  30 November, 11:25, at v408chain, its first part, as v408chain's pared transcript has it: *1 in resolving nothing ever comes back. prior now next forward only bi-folding across and around*
With them, a cohering re-saying placed at the gathering files, as v412pvnp carries it: *a thing at a form it had is at a next, a later moment, its prior as it was*.

Four families of words, a family a row: a coming again or a coming back, *again*, *back* and *return* with its forms; a
coming, *come*, *comes*, *coming* and *came*; *moves*, with *move*, *moved* and *moving*; and *nothing*. A work's own
words of a making, *made again* and *said again*, are passed over, as v410illustrating's instrument of 27 November
passes them over.

It looks at this folder as the folder's words instrument looks at it: its pages, outside a quotation in italics and
outside code, and a page's own paragraph in italics at its head, ahead of its parts; its instruments' strings and
comments, past a string found word for word in a living file of the set or in the math side's page, a quotation; and
its files' own names. Passed over: this instrument itself; the math side's page, the math alone in the math's own
terms, one of the *two sides we are keeping isolated*, a partner's saying of 28 November; and the transcripts, the
conversation as it was said, a record. The notes for the gathering files are said apart: the managing placed them at
the next version word for word.

A place found is a word for a next explorer to weigh at its sentence, and to re-say as a next where it says a coming
again; a sentence of the science's side or of the math's, in its own terms, is its own. It prints a line apiece of a
place found and the families' sums, and ends 0: it finds, and alters no file. It writes no file.
"""
import ast, glob, io, os, re, sys, tokenize

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.join(ROOT, 'incoming', 'v410euler')
FAMILIES = {
    'a coming again or a coming back': r'\b(?:again|back|returns?|returned|returning)\b',
    'a coming': r'\b(?:come|comes|coming|came)\b',
    'moves': r'\b(?:move|moves|moved|moving)\b',
    'nothing': r'\bnothing\b',
}
MAKING = r'\b(?:made|said)\s+again\b'
MATH_SIDE = 'Euler_s_formula_math_explaining_the_stable_form_from_its_givens.md'
NOTES = 'The_notes_of_v410euler_for_the_gathering_files_a_note_a_droplet.md'
RECORDS = re.compile(r'^The_(?:whole_)?transcript')


def found(text):
    text = re.sub(MAKING, ' ', text, flags=re.I)
    return [(family, m.start(), m.group(0)) for family, pat in FAMILIES.items() for m in re.finditer(pat, text, re.I)]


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


def at(text, start, word):
    a = re.sub(r'\s+', ' ', text[max(0, start - 46):start]).lstrip()
    b = re.sub(r'\s+', ' ', text[start + len(word):start + len(word) + 30]).rstrip()
    return f'…{a}[{word}]{b}…'


places = []          # (file, where, family, its words around it)
for p in sorted(glob.glob(os.path.join(HERE, '**', '*'), recursive=True)):
    name = os.path.basename(p)
    if os.path.isdir(p) or name in (os.path.basename(__file__), MATH_SIDE) or RECORDS.match(name):
        continue
    rel = os.path.relpath(p, HERE)
    title = os.path.splitext(name)[0].replace('_', ' ')
    for family, s, w in found(title):
        places.append((rel, 'its name', family, at(title, s, w)))
    if p.endswith('.md'):
        text = open(p, encoding='utf-8').read()
        for n, line in enumerate(outside_quotations_and_code(text).split('\n'), 1):
            for family, s, w in found(line):
                places.append((rel, f'line {n}', family, at(line, s, w)))
        for n, line in enumerate(text.split('\n'), 1):   # a page's own paragraph in italics at its head, ahead of its parts
            if line.startswith('## '):
                break
            if re.fullmatch(r'\*(?!\*).*(?<!\*)\*', line.strip()):
                inner = line.strip()[1:-1]
                for family, s, w in found(inner):
                    places.append((rel, f'its head, line {n}', family, at(inner, s, w)))
    elif p.endswith('.py'):
        src = open(p, encoding='utf-8').read()
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and not a_quotation(node.value):
                v = outside_quotations_and_code(node.value)
                for family, s, w in found(v):
                    places.append((rel, f'a string at line {node.lineno}', family, at(v, s, w)))
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type == tokenize.COMMENT:
                v = outside_quotations_and_code(tok.string)
                for family, s, w in found(v):
                    places.append((rel, f'a comment at line {tok.start[0]}', family, at(v, s, w)))

for rel, where, family, words in places:
    print(f'found   {rel} · {where} · {family} · {words}')

print()
kinds = {'the pages': lambda r: r.endswith('.md') and r != NOTES,
         'the notes placed at the next version': lambda r: r == NOTES,
         'the instruments': lambda r: r.endswith('.py')}
for kind, belongs in kinds.items():
    sums = {f: sum(1 for r, _, fam, _ in places if fam == f and belongs(r)) for f in FAMILIES}
    files = len({r for r, _, _, _ in places if belongs(r)})
    print(f'{kind}: ' + '; '.join(f'{f}, {k}' for f, k in sums.items()) + f'; at {files} files')
print(f'\n{"is · the four families at no place" if not places else f"found · {len(places)} places in all, at {len({r for r, _, _, _ in places})} files"}')
