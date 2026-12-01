#!/usr/bin/env python3
"""A sentence co-chained by the opening's lines: a name of it a prior line's, a given concept, a plain
joining word, or open, with no line. A service for a session: it opens pages and writes nothing.

Use, from the set's root:

  python3 -I incoming/v408chain/instruments/a_sentence_co-chained_by_the_opening_s_lines.py . "Me is a same-named living self."
        one sentence, its names a row apiece
  python3 -I ... . "Me is a same-named living self." --at 26
        the same, for the place of line 26: a name of a line at 26's place or after it is said AFTER
  python3 -I ... . --page incoming/a_folder/a_page.md
        the sentences in italics of one page, a sentence a line
  python3 -I ... . --sessions
        the sentences in italics of all folders of incoming: a folder a row, and the names many folders say
        with no line of the opening
  python3 -I ... . --sessions --csv OUT_DIRECTORY
        the same, with two tables written in OUT_DIRECTORY, a directory outside the set
  python3 -I ... . --whole [--csv OUT_DIRECTORY]
        the sentences in italics of all folders that are whole by the lines, two names of a line or more,
        and are no line of both: a folder, the sentence, its names
  python3 -I ... . --chain incoming/a_folder/a_page.md
        a page laid a sentence a line, its new names in bold, from its own top with nothing given: a
        sentence living, all its words named in bold by it or by a sentence before it, or plain joining
        words; or arriving, with its words no sentence before it names. The opening's lines are not
        ahead of it: a page carrying them carries them as its own sentences.

The lines are the table of the lines of both in
incoming/v406all2/The_window_of_the_opening_as_v406all2_goes_on_with_it.md, in the window's order.
A line's own name is its words in bold. The given concepts are a partner's four, existing, moment, set
and name, with named, names and naming as name's. The plain joining words are v406all2's instrument's.

What it says of a word of a sentence:
  LINE n   a name of line n, by itself, in a plural, in a possessive, or as a part of a joined name
  AFTER    with --at: a name of a line at that place or after it; the place's own name is said as its own
  GIVEN    one of the four given concepts
  PLAIN    a plain joining word
  OPEN     no line names it; a word the window's holes know is said with KNOWN

It decides nothing. A sentence co-chaining at all its names is not by that a line of both: a line is
both's, by a partner's word and a session's going through. A joined name is parted greedily, its
longest part of a line's name ahead: a joined name with two partings is said with one.
"""
import csv
import os
import re
import sys
from pathlib import Path

GIVEN = {"existing", "moment", "moments", "set", "sets", "name", "names", "named", "naming"}
PLAIN = {"a", "an", "the", "is", "are", "of", "and", "or", "as", "by", "with", "from", "to", "its", "their",
         "in", "both", "all"}
KNOWN = {"no", "not", "same", "ending", "beginning", "two", "only"}      # the window's words with no line
# words of a sentence's frame, passed over in the ranking of the folders' open names alone
FRAME = {"at", "on", "for", "it", "this", "that", "these", "those", "be", "been", "was", "were", "has", "have",
         "had", "one", "than", "then", "there", "here", "which", "who", "what", "when", "where", "how", "why",
         "if", "so", "but", "nor", "into", "through", "each", "every", "any", "some", "such", "can",
         "may", "will", "would", "does", "do", "did", "also", "more", "most", "less", "out", "up", "down",
         "over", "under", "about", "after", "before", "while", "per", "s", "t", "i", "we", "you", "they", "he",
         "she", "our", "your", "his", "her", "them", "us", "itself", "them", "his", "whose", "other", "own",
         "without", "within", "again", "once", "yet", "still", "just", "very", "too", "new", "first", "second"}


def the_lines(root):
    page = Path(root) / 'incoming/v406all2/The_window_of_the_opening_as_v406all2_goes_on_with_it.md'
    lines, in_table = [], False
    for row in page.read_text(encoding='utf-8').split('\n'):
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
            if len(cells) >= 2 and re.fullmatch(r'\d+', cells[1]):
                lines.append((int(cells[1]), cells[0]))
    if not lines:
        sys.exit('the table of the lines of both is not found in ' + str(page))
    return lines


def the_names(lines):
    """A line's own name -> its line, and the line's place in the window's order."""
    names, place = {}, {}
    for i, (num, sent) in enumerate(lines):
        place[num] = i
        bold = ' '.join(b.strip() for b in re.findall(r'\*\*([^*]+)\*\*', sent)).lower().strip(' .,')
        bold = re.sub(r'\s+', ' ', bold)
        if not bold:
            continue
        if bold in ('universal set', 'living me-parity'):
            names[bold] = num
        else:
            names[bold.split(' ')[0]] = num           # other-than things -> other-than
    if 'co-' in names:
        names['co'] = names.pop('co-')
    return names, place


def singular(w):
    """A word with its possessive and its plural away."""
    w = re.sub(r"(’|')s$", '', w)
    w = re.sub(r"s(’|')$", 's', w)
    out = [w]
    if w.endswith('selves'):
        out.append(w[:-6] + 'self')
    if w.endswith('ies'):
        out.append(w[:-3] + 'y')
    if w.endswith('es'):
        out.append(w[:-2])
    if w.endswith('s') and not w.endswith('ss'):
        out.append(w[:-1])
    return out


def one_word(w, names):
    for f in singular(w):
        if f in names:
            return ('LINE', names[f], f)
    for f in singular(w):
        if f in GIVEN:
            return ('GIVEN', None, f)
    if w in PLAIN:
        return ('PLAIN', None, w)
    return None


def part(token, names):
    """A token of a sentence, parted: a list of (word, kind, line)."""
    got = one_word(token, names)
    if got:
        return [(token, got[0], got[1])]
    if '-' not in token:
        return [(token, 'OPEN', None)]
    pieces = [p for p in token.split('-') if p]
    out, i = [], 0
    while i < len(pieces):
        for j in range(len(pieces), i, -1):                       # the longest part ahead
            cand = '-'.join(pieces[i:j])
            got = one_word(cand, names)
            if got and (got[0] == 'LINE' or j == i + 1):
                out.append((cand, got[0], got[1]))
                i = j
                break
        else:
            out.append((pieces[i], 'OPEN', None))
            i += 1
    return out


def words_of(sentence):
    s = re.sub(r'\*+|`', '', sentence)
    s = s.replace('—', ' ').replace('–', ' ')
    toks = re.findall(r"[A-Za-z0-9+−][A-Za-z0-9'’+−-]*", s)
    return [t.lower().strip("-'’") for t in toks if t.strip("-'’")]


def co_chain(sentence, names, place=None, at=None):
    toks = words_of(sentence)
    rows, i = [], 0
    while i < len(toks):
        two = ' '.join(toks[i:i + 2])
        hit = None
        for f in singular(two):
            if f in names:
                hit = f
        if hit:                                                   # universal set, living me-parity
            rows.append((two, 'LINE', names[hit]))
            i += 2
            continue
        rows.extend(part(toks[i], names))
        i += 1
    if at is not None and place is not None and at in place:
        rows = [(w, ('OWN' if n == at else 'AFTER') if k == 'LINE' and place[n] >= place[at] else k, n)
                for (w, k, n) in rows]
    return rows


def say(sentence, rows):
    print('  ' + sentence.strip())
    line = [f'{w} {n}' for (w, k, n) in rows if k == 'LINE']
    after = [f'{w} {n}' for (w, k, n) in rows if k == 'AFTER']
    own = [w for (w, k, n) in rows if k == 'OWN']
    if own:
        print('     its own name: ' + ', '.join(dict.fromkeys(own)))
    given = sorted({w for (w, k, n) in rows if k == 'GIVEN'})
    opens = [w + (' (KNOWN)' if w in KNOWN else '') for (w, k, n) in rows if k == 'OPEN']
    print('     a line\'s name: ' + (' · '.join(dict.fromkeys(line)) or 'none'))
    if after:
        print('     AFTER its place: ' + ' · '.join(dict.fromkeys(after)))
    if given:
        print('     given: ' + ', '.join(given))
    print('     OPEN, no line: ' + (', '.join(dict.fromkeys(opens)) or 'none'))


ITALIC = re.compile(r'(?<![*\w])\*(?!\*)([A-Z][^*\n]{12,330}?[.?])\*(?!\*)')


def sentences_of(text):
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    out = []
    for m in ITALIC.finditer(text):
        s = m.group(1).strip()
        n = len(s.split())
        if 3 <= n <= 40 and not s.startswith(('For ', 'No word here', 'An idea is')):
            out.append(s)
    return list(dict.fromkeys(out))


def chain_sentences(text):
    """A page's sentences laid a line apiece: no heading, list, table, code, a file's path, tag or note in
    italics, no line in bold alone, and a line ending its sentence."""
    out, code = [], False
    for raw in text.split('\n'):
        s = raw.strip()
        if s.startswith('```'):
            code = not code
            continue
        if code or not s or s.startswith(('#', '|', '- ', '* ', '<', '>', '`', 'Incoming ·')):
            continue
        if s.startswith('*') and not s.startswith('**'):
            continue                                              # a note in italics
        if s.startswith('**') and s.endswith('**') and s.count('**') == 2:
            continue                                              # a title in bold
        if not s.endswith(('.', '?')) or len(words_of(s)) < 3:
            continue
        out.append(s)
    return out


def chain_page(text):
    """A sentence living: all its words named in bold by it or before it, or plain, nothing given."""
    ss = chain_sentences(text)
    names, living, need = {}, 0, {}
    for i, s in enumerate(ss, 1):
        for b in re.findall(r'\*\*([^*]+)\*\*', s):
            b = re.sub(r'\s+', ' ', b.lower().strip(' .,:;?'))
            for w in [b] + b.split(' '):
                w = w.strip('-')                                  # co- -> co, as the opening's own
                if w:
                    names.setdefault(w, i)
        rows = co_chain(s, names)
        arriving = list(dict.fromkeys(w for (w, k, _) in rows if k in ('OPEN', 'GIVEN')))
        living += not arriving
        for w in arriving:
            need.setdefault(w, []).append(i)
        said = re.sub(r'\*', '', s)
        print(f'{i:>4}  ' + ('living' if not arriving else 'arriving: ' + ', '.join(arriving))
              + '   · ' + (said if len(said) <= 90 else said[:89] + '…'))
    print(f'\n{len(ss)} sentences, a line apiece; living, all their words named before them or by them: {living}')
    print('The words no sentence before them names, with the sentences saying them:')
    for w, at in sorted(need.items(), key=lambda r: (-len(r[1]), r[0])):
        print(f'   {w:<24}{len(at):>4}   ' + ', '.join(map(str, at[:12])) + (' …' if len(at) > 12 else ''))


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    root = args[0]
    lines = the_lines(root)
    names, place = the_names(lines)
    rest = args[1:]
    if rest and not rest[0].startswith('--'):
        at = int(rest[rest.index('--at') + 1]) if '--at' in rest else None
        say(rest[0], co_chain(rest[0], names, place, at))
        return
    if rest and rest[0] == '--page':
        text = Path(rest[1]).read_text(encoding='utf-8')
        ss = sentences_of(text)
        whole = 0
        for s in ss:
            rows = co_chain(s, names)
            say(s, rows)
            whole += not any(k == 'OPEN' for (_, k, _) in rows)
        print(f'\n{len(ss)} sentences in italics; co-chaining at all their words: {whole}')
        return
    if rest and rest[0] == '--chain':
        chain_page(Path(rest[1]).read_text(encoding='utf-8'))
        return
    if rest and rest[0] == '--sessions':
        out_dir = rest[rest.index('--csv') + 1] if '--csv' in rest else None
        inc = Path(root) / 'incoming'
        folders, open_by = [], {}
        for d in sorted(os.listdir(inc)):
            if not (inc / d).is_dir():
                continue
            ss = []
            for p in sorted((inc / d).rglob('*.md')):
                try:
                    ss += sentences_of(p.read_text(encoding='utf-8'))
                except (UnicodeDecodeError, OSError):
                    pass
            ss = list(dict.fromkeys(ss))
            whole, named, words, mine = 0, 0, 0, {}
            for s in ss:
                rows = co_chain(s, names)
                opens = {w for (w, k, _) in rows if k == 'OPEN'}
                whole += not opens
                named += sum(1 for (_, k, _) in rows if k in ('LINE', 'GIVEN'))
                words += sum(1 for (_, k, _) in rows if k != 'PLAIN')
                for w in opens:
                    mine[w] = mine.get(w, 0) + 1
                    open_by.setdefault(w, {}).setdefault(d, 0)
                    open_by[w][d] += 1
            top = sorted((w for w in mine if w not in FRAME and (not w.isdigit() or w == '0')), key=lambda w: -mine[w])[:8]
            folders.append((d, len(ss), whole, named, words, top))
        print(f"{'folder':<20}{'sentences':>10}{'whole':>7}{'named of its words':>20}   its open names said most")
        for d, n, whole, named, words, top in folders:
            share = f'{100 * named // words}%' if words else '-'
            print(f'{d:<20}{n:>10}{whole:>7}{share:>20}   ' + ', '.join(top))
        print(f"\n{len(folders)} folders; {sum(f[1] for f in folders)} sentences in italics; "
              f"{sum(f[2] for f in folders)} with no open word, the lines' own quotations among them")
        ranked = sorted(((w, len(f), sum(f.values())) for w, f in open_by.items()
                         if w not in FRAME and (w == '0' or (not w.isdigit() and len(w) > 1))), key=lambda r: (-r[1], -r[2]))
        print('\nA name many folders say, with no line of the opening: the name, its folders, its sentences')
        for w, nf, ns in ranked[:70]:
            print(f'   {w:<26}{nf:>4}{ns:>7}' + ('   KNOWN' if w in KNOWN else ''))
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, 'The_folders_of_incoming_by_the_opening_s_lines.csv'), 'w', newline='', encoding='utf-8') as f:
                c = csv.writer(f)
                c.writerow(['Folder', 'Sentences in italics', 'Co-chaining at all their words', 'Named of their words', 'Its open names said most'])
                for d, n, whole, named, words, top in folders:
                    c.writerow([d, n, whole, f'{100 * named // words}%' if words else '', ', '.join(top)])
            with open(os.path.join(out_dir, 'A_name_many_folders_say_with_no_line_of_the_opening.csv'), 'w', newline='', encoding='utf-8') as f:
                c = csv.writer(f)
                c.writerow(['Name', 'Folders saying it', 'Sentences saying it', 'The folders'])
                for w, nf, ns in ranked[:300]:
                    c.writerow([w, nf, ns, ' '.join(sorted(open_by[w]))])
        return
    if rest and rest[0] == '--whole':
        inc = Path(root) / 'incoming'
        own = {re.sub(r'[^a-z0-9]+', ' ', re.sub(r'\*+', '', s).lower()).strip() for (_, s) in lines}
        seen, n = set(), 0
        out_dir = rest[rest.index('--csv') + 1] if '--csv' in rest else None
        table = []
        for d in sorted(os.listdir(inc)):
            if not (inc / d).is_dir():
                continue
            for p in sorted((inc / d).rglob('*.md')):
                try:
                    ss = sentences_of(p.read_text(encoding='utf-8'))
                except (UnicodeDecodeError, OSError):
                    continue
                for s in ss:
                    key = re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
                    if key in own or key in seen:
                        continue
                    rows = co_chain(s, names)
                    if any(k == 'OPEN' for (_, k, _) in rows):
                        continue
                    if sum(1 for (_, k, _) in rows if k == 'LINE') < 2:
                        continue
                    seen.add(key)
                    n += 1
                    said = ' · '.join(dict.fromkeys(f'{w} {m}' for (w, k, m) in rows if k == 'LINE'))
                    print(f'{d} | {s} | {said}')
                    table.append([d, s, said])
        print(f'\n{n} sentences in italics, whole by the lines, and no line of both')
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, 'The_sessions_sentences_whole_by_the_opening_s_lines_and_no_line_of_both.csv'), 'w', newline='', encoding='utf-8') as f:
                c = csv.writer(f)
                c.writerow(['Folder', 'Sentence', 'Its names of a line'])
                c.writerows(table)
        return
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
