"""The living sentences this folder quotes, each looked for word for word in the set.
Reads this folder's pages of the living side and of the tables between, and the newest version of each living file at
ROOT with the gathering files beside them; writes no file; decides nothing. Each answer is all or none at all.

Use: python3 -I incoming/v410euler/instruments/the_living_sentences_quoted_in_this_folder_found_in_the_set.py <root>

A quotation is a passage in italics within curly quotation marks, a sentence in italics heading a row of the
natural naming page's two tables of living sentences, or a passage in italics in a note of the notes page, a partner's saying named ahead of it passed over. A partner's sayings are not quotations of the set and are not
looked for. A passage with an ellipsis is looked for piece by piece. Emphasis marks of the living files are set
aside ahead of the looking, and a passage is found when it stands whole in one file.
"""
import glob, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
HERE = os.path.join(R, 'incoming', 'v410euler')
PAGES = ['Euler_s_formula_in_natural_naming_and_explaining.md',
         'Euler_s_formula_side_by_side_the_five_dimensions_and_the_competency.md',
         'Euler_s_formula_the_bridge_table_between_its_two_sides.md',
         'Exhibit_ONE_in_Natural_Intelligence_a_review.md',
         'The_notes_of_v410euler_for_the_gathering_files_a_note_a_droplet.md']

def bare(t):
    t = t.replace('’', "'").replace('**', '').replace('*', '')
    return re.sub(r'\s+', ' ', t)

newest = {}
for f in glob.glob(os.path.join(R, '*_v*.md')):
    stem = re.sub(r'_v\d+[A-Za-z]*\.md$', '', os.path.basename(f))
    if not re.match(r'(Exhibit_|Natural_)', stem): continue
    v = int(re.search(r'_v(\d+)', os.path.basename(f)).group(1))
    if stem not in newest or v > newest[stem][0]: newest[stem] = (v, f)
LIVING = {stem: bare(open(f, encoding='utf-8').read()) for stem, (v, f) in newest.items()}
GATHERING = {os.path.basename(f)[:-3]: bare(open(f, encoding='utf-8').read())
             for f in glob.glob(os.path.join(R, 'gathering-value', '*.md'))}

def quotations(page):
    t = open(os.path.join(HERE, page), encoding='utf-8').read()
    found = re.findall(r'“\*([^*”\n]{3,}?)\*”', t)
    if page.startswith('Euler_s_formula_in_natural_naming'):
        for line in t.split('\n'):
            m = re.match(r'\| \*([^*]+)\* \| (.+?) \|$', line)
            if m and not m.group(2).startswith("A partner's"):
                found.append(m.group(1))
    if page.startswith('The_notes_of_v410euler'):
        for line in t.split('\n'):
            if line.startswith('- **'):
                for m in re.finditer(r'(?<!\*)\*(?!\*)([^*\n]{3,}?)(?<!\*)\*(?!\*)', line):
                    if m.group(1) != '(v410euler)' and 'partner' not in line[max(0, m.start() - 40):m.start()]:
                        found.append(m.group(1))
    return found

bad = 0
def say(ok, label):
    global bad; bad += not ok; print(f'  {"is" if ok else "is-not"} · {label}')

for page in PAGES:
    qs = quotations(page)
    print(f'{page}: {len(qs)} quotations')
    in_living = in_gathering = 0
    for q in qs:
        pieces = [bare(p).strip(' .') for p in q.split('…') if p.strip(' .')]
        where_l = [s for s, t in LIVING.items() if all(p in t for p in pieces)]
        where_g = [s for s, t in GATHERING.items() if all(p in t for p in pieces)]
        if where_l: in_living += 1
        elif where_g: in_gathering += 1; print(f'    in a gathering file alone ({", ".join(where_g)}): {q[:90]}')
        else: print(f'    in no file of the set: {q[:110]}')
    say(in_living + in_gathering == len(qs),
        f'{in_living} found whole in a living file and {in_gathering} in a gathering file, of {len(qs)}')

print(f'\n{"each check is" if not bad else f"{bad} is-not"}')
