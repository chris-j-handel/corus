#!/usr/bin/env python3
"""The namings of -ing and of -ed watched, a living file a row.

A partner's saying of 30 November at v408natural: *we can watch the naming
-ing's go to logic and odd and the naming -ed's go to math*.

This instrument watches and says only a tally. It writes nothing in the set.

    python3 -I -B the_namings_of_ing_and_of_ed_watched.py ROOT [--csv OUT_DIR]

ROOT is a tree of the set with the living files at its root, the next
version's for the opening's lines of both.

A word of -ing: a word with a part, between its hyphens, of five letters or
more ending in "ing"; thing, things, nothing, something, anything and
everything are no words of -ing. A word of -ed: a word with a part of four
letters or more ending in "ed", but for the words in NOT_ED. A word its own
-ed with no "ed" said, as set, given, said or made, is not tallied. A fenced
block of code is passed over; all other words of a file are tallied, a
quotation's with them.
"""
import sys
sys.dont_write_bytecode = True
import collections
import csv
import glob
import importlib.util
import os
import re

W = re.compile(r"[A-Za-z][A-Za-z\-']*")
NOT_ING = {'thing', 'things', 'nothing', 'something', 'anything', 'everything'}
NOT_ED = {'need', 'indeed', 'seed', 'speed', 'feed', 'proceed', 'exceed',
          'succeed', 'hundred', 'hundreds', 'red', 'bed', 'shed', 'sacred',
          'naked', 'embed', 'pubmed', 'breed', 'interbreed', 'kindred'}


def of_ing(word):
    return any(len(p) > 4 and p.endswith('ing') and p not in NOT_ING
               for p in word.lower().strip("'").split('-'))


def of_ed(word):
    w = word.lower().strip("'")
    if w in NOT_ED:
        return False
    return any(len(p) > 3 and p.endswith('ed') and p not in NOT_ED
               for p in w.split('-'))


def tally(text):
    """The words, the words of -ing and the words of -ed of a text."""
    ing, ed, n = collections.Counter(), collections.Counter(), 0
    for w in W.findall(text):
        n += 1
        if of_ing(w):
            ing[w.lower()] += 1
        if of_ed(w):
            ed[w.lower()] += 1
    return n, ing, ed


def a_file_s_text(path):
    t = open(path, encoding='utf-8').read()
    return re.sub(r'```.*?```', '', t, flags=re.S)


def a_title(path):
    for line in open(path, encoding='utf-8'):
        if line.startswith('# '):
            return line[2:].strip()
    return os.path.basename(path)


def the_living_files(root):
    rows = []
    for f in sorted(glob.glob(os.path.join(root, '*_v4*.md'))):
        n, ing, ed = tally(a_file_s_text(f))
        if n < 300:
            continue
        rows.append({'file': os.path.basename(f), 'title': a_title(f), 'words': n,
                     'ing': sum(ing.values()), 'ed': sum(ed.values()),
                     'ing100': 100 * sum(ing.values()) / n,
                     'ed100': 100 * sum(ed.values()) / n,
                     'its_ed': ' · '.join(f'{w} {c}' for w, c in ed.most_common(6))})
    return rows


def the_lines(root):
    """The opening's lines of both, by v408chain's instrument, opened by path."""
    p = os.path.join(root, 'incoming', 'v408chain', 'instruments',
                     'a_sentence_co-chained_by_the_opening_s_lines.py')
    spec = importlib.util.spec_from_file_location('the_lines_of_both', p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    rows = []
    for n, s in m.the_lines(root):
        t = s.replace('*', '')
        said = re.match(r'(.*?)\b(is|are)\b(.*)', t)
        saying = said.group(3) if said else t
        _, ing, ed = tally(t)
        rows.append({'line': n, 'sentence': t,
                     'ing': ' · '.join(sorted(ing)), 'ed': ' · '.join(sorted(ed)),
                     'other_thans': len(re.findall(r'other-than', saying.lower()))})
    return rows


def a_group(sentences, said):
    g = [s for s in sentences if said(s.lower())]
    n = i = e = 0
    for s in g:
        a, b, c = tally(s)
        n += a
        i += sum(b.values())
        e += sum(c.values())
    return len(g), (100 * i / n if n else 0.0), (100 * e / n if n else 0.0)


def the_sentences(path):
    t = a_file_s_text(path).replace('*', '')
    return [s for s in re.split(r'(?<=[.;:])\s+|\n+', t) if len(s.split()) > 3]


def the_steps(path):
    t = open(path, encoding='utf-8').read()
    return [s.replace('*', '') for _, s in re.findall(r'^(\d+)\. (.+)$', t, flags=re.M)]


def one(root, pattern):
    f = sorted(glob.glob(os.path.join(root, pattern)))
    return f[-1] if f else None


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    root = argv[1]
    out = argv[argv.index('--csv') + 1] if '--csv' in argv else None

    files = the_living_files(root)
    print(f'The living files at the root: {len(files)}, a file a row, most -ed ahead')
    for r in sorted(files, key=lambda r: -r['ed100']):
        print(f"  -ing {r['ing100']:5.1f}  -ed {r['ed100']:5.2f}  a 100 words | "
              f"{r['words']:6} | {r['title'][:52]:52} | {r['its_ed']}")

    lines = the_lines(root)
    kinds = collections.Counter()
    for r in lines:
        kind = ('both' if r['ing'] and r['ed'] else 'of -ed only' if r['ed']
                else 'of -ing only' if r['ing'] else 'neither')
        k = r['other_thans']
        kinds[(kind, 'no other-than' if k == 0 else 'an odd number' if k % 2 else 'an even number')] += 1
    print(f'\nThe opening\'s lines of both: {len(lines)}')
    for k in sorted(kinds):
        print(f'  {k[0]:13} | other-thans in its saying: {k[1]:14} | {kinds[k]}')
    all_ed = collections.Counter(w for r in lines for w in r['ed'].split(' · ') if w)
    print('  its words of -ed, a line a tally:', dict(all_ed))
    print('  lines with both:', [r['line'] for r in lines if r['ing'] and r['ed']])

    numbers = one(root, 'Exhibit_THREE_Natural_Numbers_v*.md')
    if numbers:
        S = the_sentences(numbers)
        print(f'\nNatural Numbers, its sentences: {len(S)}')
        for name, said in (
                ('all', lambda s: True),
                ('saying odd and no even', lambda s: re.search(r'\bodd\b', s) and not re.search(r'\beven\b', s)),
                ('saying even and no odd', lambda s: re.search(r'\beven\b', s) and not re.search(r'\bodd\b', s)),
                ('saying a prime', lambda s: re.search(r'\bprimes?\b', s))):
            k, i, e = a_group(S, said)
            print(f'  {name:24} | {k:5} | -ing {i:5.1f}  -ed {e:5.2f}  a 100 words')

    thirty = one(root, 'Exhibit_THIRTY_Co-Chaining_Logic_Registry_v*.md')
    if thirty:
        S = the_steps(thirty)
        print(f'\nExhibit THIRTY, its steps: {len(S)}')
        for name, said in (
                ('all', lambda s: True),
                ('saying is-or-is-not', lambda s: 'is-or-is-not' in s),
                ('saying living', lambda s: re.search(r'\bliving\b', s)),
                ('saying a number', lambda s: re.search(r'\bnumbers?\b', s))):
            k, i, e = a_group(S, said)
            print(f'  {name:24} | {k:5} | -ing {i:5.1f}  -ed {e:5.2f}  a 100 words')

    if out:
        os.makedirs(out, exist_ok=True)
        p = os.path.join(out, 'The_namings_of_ing_and_of_ed_watched_a_living_file_a_row.csv')
        with open(p, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['The living file', 'Its words', 'Its words of -ing', 'Of -ing a 100 words',
                        'Its words of -ed', 'Of -ed a 100 words', 'Its words of -ed said most'])
            for r in sorted(files, key=lambda r: -r['ed100']):
                w.writerow([r['title'], r['words'], r['ing'], f"{r['ing100']:.1f}",
                            r['ed'], f"{r['ed100']:.2f}", r['its_ed']])
        p = os.path.join(out, 'The_opening_s_lines_with_their_words_of_ing_and_of_ed.csv')
        with open(p, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(['Line', 'The line', 'Its words of -ing', 'Its words of -ed',
                        'Other-thans in its saying'])
            for r in lines:
                w.writerow([r['line'], r['sentence'], r['ing'], r['ed'], r['other_thans']])
        print(f'\nTwo tables written at {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
