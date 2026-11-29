#!/usr/bin/env python3
"""A line's own name, and the later lines saying it. Opens one page and writes nothing.

Use, from the set's root:
    python3 -I incoming/v408chain/instruments/a_line_s_name_and_the_later_lines_saying_it.py .

The lines are the table of the lines of both in
incoming/v406all2/The_window_of_the_opening_as_v406all2_goes_on_with_it.md,
in the window's order. A line's own name is its words in bold.

 1  a line's own name, and the later lines of both saying it: a line with none is printed with NONE
 2  a line with no name in bold
 3  the words of 'other-than' in a line: after 4, is it beside a name of things, or beside a word of no line
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
page = root / 'incoming/v406all2/The_window_of_the_opening_as_v406all2_goes_on_with_it.md'
text = page.read_text(encoding='utf-8')

# the table of the lines of both: the opening table with the heads Sentence and Line
lines = []
in_table = False
for row in text.split('\n'):
    if re.match(r'^\|\s*Sentence\s*\|\s*Line\s*\|', row):
        if lines:
            break
        in_table = True
        continue
    if in_table:
        if not row.startswith('|'):
            if lines:
                break
            continue
        cells = [c.strip() for c in row.strip().strip('|').split('|')]
        if len(cells) < 2 or set(cells[0]) <= set('-: '):
            continue
        if not re.fullmatch(r'\d+', cells[1]):
            continue
        lines.append((int(cells[1]), cells[0]))

if not lines:
    sys.exit('the table of the lines of both is not found in ' + str(page))


def plain(s):
    return re.sub(r'\*+', '', s)


def stem(name):
    """A name with its plural and its possessive away, lower case."""
    n = name.lower().strip(' .,')
    n = re.sub(r"'s$", '', n)
    return n


def says(sentence, name):
    s = plain(sentence).lower()
    n = stem(name)
    forms = {n, n + 's', n + "'s"}
    if n.endswith('y'):
        forms.add(n[:-1] + 'ies')
    if n.endswith('f'):
        forms.add(n[:-1] + 'ves')
    if n.endswith('-'):                       # a prefix, co-
        return re.search(r'(?<![a-z])' + re.escape(n) + r'[a-z]', s) is not None
    for f in forms:
        if re.search(r'(?<![a-z-])' + re.escape(f) + r'(?![a-z])', s):
            return True
        if re.search(r'(?<![a-z])' + re.escape(f) + r'(?=-)', s) or re.search(r'(?<=-)' + re.escape(f) + r'(?![a-z])', s):
            return True
    return False


print(f'{len(lines)} lines of both, from {lines[0][0]} to {lines[-1][0]} in the window\'s order')
print()
print("1. A line's own name, and the later lines saying it")
none_after, no_name = [], []
for i, (num, sent) in enumerate(lines):
    names = re.findall(r'\*\*([^*]+)\*\*', sent)
    name = ' '.join(n.strip() for n in names).strip()
    name = re.sub(r'\s+', ' ', name)
    if not name:
        no_name.append(num)
        continue
    # a name of two words, as 'Other-than things' or 'living me-parity': its opening word is the name sought
    sought = name.split(' ')[0] if name.lower() not in ('universal set',) else name
    if name.lower() == 'living me-parity':
        sought = 'living'
    later = [n2 for (n2, s2) in lines[i + 1:] if says(s2, sought)]
    mark = ', '.join(str(x) for x in later) if later else 'NONE'
    print(f'   {num:>3}  {name:<26} {mark}')
    if not later:
        none_after.append(num)
print()
print('   a name no later line of both says, at lines', none_after)
print()
print('2. A line with no name in bold:', no_name)
print()
print("3. Other-than in a line's saying, after its own line 4: the word beside it")
i4 = [n for n, _ in lines].index(4)
for num, sent in lines[i4 + 1:]:
    s = plain(sent)
    for m in re.finditer(r'[Oo]ther-than[- ]([A-Za-z\'-]+)', s):
        print(f'   {num:>3}  other-than {m.group(1)}')
