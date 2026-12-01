"""No ingressing past the agreed priors: a report's words used without defining, all among the agreed prior words at its top.

python3 -I no_ingressing_past_the_agreed_priors.py REPORT [THIRTY] [--open WORD,WORD] [--common WORD,WORD]

A report's top carries three lists:

  *Agreed prior words:* the words the report uses without defining, agreed.
  *Agreed prior sentences:* Exhibit THIRTY's sentences for its linked words,
  word for word in plain italics, a table of Concluding and Line.
  *Open priors:* the terms not yet cohering, placed with their lines, or none.

With --open and --common, the carrier's own choices at the rigorizer's walk
are the instrument's too: a word named with --open is placed among the open
priors, and a word named with --common is agreed in its common meaning.

The three lists' names are in italics, as names; a bold name is read too.

The words a report uses without defining are walked at the rules of
v413bothbothing's rigorize_a_file_top_to_bottom.py, its walk loaded from its
folder and not executed apart. A word used without defining, not among the
agreed prior words and not placed among the open priors at the top, is an
ingressing, returned with its line: from the lists' placing on, no word enters a
report unasked. Open priors are a method of placing less than cohering things
into a living file, and pattern matching is their discovering.

With no list at the top and THIRTY given, the instrument prints the three lists
to place there: the linked words and the words in their common meaning agreed,
the linked words' sentences, and the open words. Given the set's root alone, or
no argument, it walks the team's object at v413bothbothing's folder, Logic, math &
prime numbers are now living, its report and not its stored sentences, with its
walk and THIRTY at hand. Its walk's rows are given to the pass at THIRTY, and a
word of a two-word name THIRTY gives links to that name, as at the carrier's own
walk.
It opens its files and writes no file.
"""
import glob
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def the_walk(root):
    p = os.path.join(root, 'incoming', 'v413bothbothing', 'instruments', 'rigorize_a_file_top_to_bottom.py')
    if not os.path.exists(p):
        return None
    spec = importlib.util.spec_from_file_location('rigorize_walk', p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def choices(argv):
    args, opened, commoned = [], set(), set()
    i = 0
    while i < len(argv):
        a = argv[i]
        name, _, value = a.partition('=')
        if name in ('--open', '--common'):
            if not value and i + 1 < len(argv):
                i += 1
                value = argv[i]
            words = {w.strip().lower() for w in value.split(',') if w.strip()}
            (opened if name == '--open' else commoned).update(words)
        else:
            args.append(a)
        i += 1
    return args, opened, commoned


def places(args):
    if len(args) >= 1 and args[0].endswith('.md'):
        report = args[0]
        thirty = args[1] if len(args) >= 2 else None
        root = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
        return root, report, thirty
    root = os.path.abspath(args[0]) if len(args) == 1 else os.path.abspath(os.path.join(HERE, '..', '..', '..'))
    found = []
    for pattern in ('Logic_math_and_prime_numbers_are_now_living*.md', 'Logic_and_Math_Are_Living_Now_in_the_Primes*.md'):
        found = sorted(f for f in glob.glob(os.path.join(root, 'incoming', 'v413bothbothing', pattern))
                       if 'Stored' not in os.path.basename(f))
        if found:
            break
    thirty = sorted(glob.glob(os.path.join(root, 'Exhibit_THIRTY_Co-Chaining_Logic_Registry_*.md')))
    return root, (found[-1] if found else None), (thirty[-1] if thirty else None)


def agreed_words(text):
    m = re.search(r'^\*{1,2}Agreed prior words:\*{1,2}\s*(.*)$', text, flags=re.M)
    if not m:
        return None
    return {w.strip().strip('.').lower() for w in m.group(1).split(',') if w.strip().strip('.')}


def main():
    args, opened, commoned = choices(sys.argv[1:])
    root, report, thirty = places(args)
    mod = the_walk(root)
    if report is None or mod is None or not os.path.exists(report):
        print('asks its places: a report, its walk at v413bothbothing\'s instruments, and Exhibit THIRTY')
        return
    rows, priors, ahead, concludings, missing, key, groups, namings = mod.walk(report)
    text = open(report, encoding='utf-8').read()
    agreed = agreed_words(text)
    print(f'report: {os.path.basename(report)}')
    print(f'words used without defining: {len(priors)}')
    if agreed is not None:
        def at(w):
            return w in agreed or any(f in agreed for f in groups.get(w, [w]))
        m = re.search(r'^\*{1,2}Open priors:\*{1,2}\s*(.*)$', text, flags=re.M)
        placed = set()
        if m:
            for part in m.group(1).split(';'):
                w = part.split(',')[0].strip().strip('.').lower()
                if w and w != 'none':
                    placed.add(w)
        ingressing = sorted(((w, ln) for w, ln in priors.items() if not at(w) and w not in placed), key=lambda x: key(x[1]))
        print(f'agreed prior words at its top: {len(agreed)}')
        print(f'open priors placed at its top: {len(placed)}' + (': ' + ', '.join(sorted(placed)) if placed else ''))
        print(f'ingressing: {len(ingressing)}')
        for w, ln in ingressing:
            print(f'  {w}\t{ln}')
        return
    if not thirty:
        print('no list at its top, and no Exhibit THIRTY given to make one')
        return
    try:
        link, open_, common, both = mod.pass_at_thirty(priors, groups, namings, thirty, opened, commoned, rows)
    except TypeError:
        link, open_, common, both = mod.pass_at_thirty(priors, groups, namings, thirty, opened, commoned)
    words = sorted(set(link) | set(common))
    print()
    print('*Agreed prior words:* ' + ', '.join(words) + '.')
    print()
    print('*Agreed prior sentences:*')
    print()
    print('| Concluding | Line |')
    print('|---|--:|')
    seen = set()
    for w, (ln, steps) in sorted(link.items(), key=lambda x: key(x[1][1][0][0])):
        line, sentence = steps[0]
        if line in seen:
            continue
        seen.add(line)
        print(f'| *{re.sub(r"[*]", "", sentence)}* | {line} |')
    print()
    print('*Open priors:* ' + ('; '.join(f'{w}, {ln}' for w, ln in sorted(open_.items(), key=lambda x: key(x[1]))) or 'none') + '.')


if __name__ == '__main__':
    main()
