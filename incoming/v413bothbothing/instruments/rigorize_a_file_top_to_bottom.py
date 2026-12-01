#!/usr/bin/env python3
"""The rigorizer at a file in the one pattern, walked top to bottom, all or none at all.

At each line of a file's sections, in order:
  each word is a prior, used with no naming at or before its line, or named at a line at or
  before it; a word or a naming used ahead of its naming line is returned with both lines;
  each name in a code line is a theorem in the .lean files of the folders given by --lean-dir,
  or else is returned with the files of the set where it is found.
At each concluding, a line all in bold: with a code line after it in its section, it is decided at
Lean's kernel; with none, it is not, and a line ending is-or-is-not? after it is named, a possibling.

With --thirty, each prior links, dissolves or stays open, at a pass, by Exhibit THIRTY's names in
bold, the rule of v413captain's undefined_terms_risen_to_a_top.py (a name of four letters or more,
and not one of its common names):
  link      a prior, or a form of it, is a name Exhibit THIRTY gives in bold: its prior is the
            first step giving it, the others after it;
  open      a hyphened prior Exhibit THIRTY gives nowhere, or a word named with --open: a
            prior to find, or a line to give it;
  dissolve  any other prior, or a word named with --common, a word in its common meaning, as a
            session judges it, joining the common-meaning words.
A naming the file gives and Exhibit THIRTY gives too is returned with both lines: the file's line
can dissolve into its prior, or stand as the file's own naming.

A file's sections are its lines from its first heading of the form "N · Title" on; its top
quotes its sections' lines and is not walked. A line is a table row ending with its number, n.m.

Words, by fixed rules, the same at all files:
  lower case; a quotation in single-star italics and a code span are passed over;
  a numeral is a word;
  a word ending in an apostrophe and s is its word;
  a naming is a bold span in a line not all in bold: its words together are one name, at its line;
  a hyphened word named whole is one word; otherwise it is its parts when each part is a word
  the file uses on its own, a longest hyphened part the file uses on its own taken whole;
  otherwise it is one word;
  forms of one word are one word: two words of the file are one when one is the other with -s,
  -es, -ies for -y, -ves for -f, -ing, -ed or -en, an -e dropped or a last letter doubled, the
  part before the ending holding a vowel, or when both are one base with such endings; its name
  is its form used first.

python3 -I rigorize_a_file_top_to_bottom.py FILE [--lean-dir DIR ...] [--set ROOT]
    [--thirty THIRTY.md] [--open WORD,WORD] [--common WORD,WORD] [--md OUT]
"""
import argparse
import os
import re
import sys

ROW = re.compile(r'^\| (.*) \| \[?(\d+)\.(\d+)\]?(?:\([^)]*\))? \|$')
SECTION = re.compile(r'^#{1,6} (?:\*\*)?(\d+) · (.+?)(?:\*\*)?$')
TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’\-]*[A-Za-z0-9]|[A-Za-z0-9]")
THEOREM = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?(?:theorem|lemma|def|abbrev|instance)\s+([A-Za-z_][A-Za-z0-9_\'.]*)', re.M)


def rows_of(text):
    lines = text.split('\n')
    start = next((i for i, l in enumerate(lines) if SECTION.match(l)), None)
    if start is None:
        return []
    out, section = [], None
    for l in lines[start:]:
        s = SECTION.match(l)
        if s:
            section = s.group(1)
            continue
        m = ROW.match(l)
        if m and section is not None:
            out.append((f'{m.group(2)}.{m.group(3)}', m.group(1)))
    return out


def is_concluding(text):
    s = text.strip()
    return s.startswith('**') and s.endswith('**') and s.count('**') == 2


def code_names(text):
    s = text.strip()
    names = re.findall(r'`([^`]+)`', s)
    rest = re.sub(r'`[^`]+`', '', s).replace(',', '').strip()
    return names if names and not rest else []


def passed_over(text):
    t = re.sub(r'`[^`]*`', ' ', text)
    return re.sub(r'(?<![*\w])\*(?!\*)([^*]+?)(?<!\*)\*(?![*\w])', ' ', t)


def surface(text):
    out = []
    for w in TOKEN.findall(text.replace('**', ' ')):
        w = w.lower().replace('’', "'")
        if w.endswith("'s"):
            w = w[:-2]
        elif w.endswith("'"):
            w = w[:-1]
        out.append(w)
    return out


ENDINGS = (('ies', ['y']), ('ves', ['f']), ('ing', ['', 'e', '<']), ('ed', ['', 'e', '<']),
           ('en', ['', 'e']), ('es', ['']), ('s', ['']))


def bases(w):
    out = {w}
    if w.isdigit():
        return out
    for end, reps in ENDINGS:
        if w.endswith(end) and len(w) - len(end) >= 2:
            stem = w[:-len(end)]
            if not re.search(r'[aeiouy]', stem.split('-')[-1]):
                continue
            for r in reps:
                if r == '<':
                    if len(stem) >= 3 and stem[-1] == stem[-2]:
                        out.add(stem[:-1])
                else:
                    out.add(stem + r)
    return {b for b in out if len(b) >= 2 or b == w}


class Forms:
    """Forms of one word, by the fixed endings, as one word named by its form used first."""

    def __init__(self, order):
        self.parent = {w: w for w in order}
        self.first = {w: i for i, w in enumerate(order)}
        by_base = {}
        for w in order:
            for b in bases(w):
                by_base.setdefault(b, []).append(w)
        for b, ws in by_base.items():
            if b in self.parent:
                ws = ws + [b]
            for x in ws[1:]:
                self.union(ws[0], x)

    def find(self, w):
        while self.parent[w] != w:
            self.parent[w] = self.parent[self.parent[w]]
            w = self.parent[w]
        return w

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            if self.first[rb] < self.first[ra]:
                ra, rb = rb, ra
            self.parent[rb] = ra

    def word(self, w):
        return self.find(w) if w in self.parent else w

    def all_forms(self):
        groups = {}
        for w in self.parent:
            groups.setdefault(self.find(w), []).append(w)
        return groups


THIRTY_COMMON = {'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine',
                 'ten', 'free', 'self', 'selves', 'other', 'now', 'next', 'prior'}


def thirty_names(path):
    """Each name Exhibit THIRTY gives in bold, with the steps giving it, first first."""
    def norm(t):
        t = re.sub(r'[*_`]', '', t).strip().lower()
        return re.sub(r'[^a-z0-9\- ]', '', t).strip()
    names, group = {}, None
    for raw in open(path, encoding='utf-8'):
        g = re.match(r'^## (\d+) ', raw)
        if g:
            group = int(g.group(1))
            continue
        st = re.match(r'^(\d+)\. (.*)', raw)
        if not st or group is None:
            continue
        for b in re.findall(r'\*\*(.+?)\*\*', st.group(2).strip()):
            n = norm(b)
            if len(n) >= 4 and n not in THIRTY_COMMON:
                names.setdefault(n, []).append((f'{group}.{st.group(1)}', st.group(2).strip()))
    return names


def walk(path, lean_dirs=(), set_root=None):
    rows = rows_of(open(path, encoding='utf-8').read())
    order = []
    seen = set()
    phrase_spans = []
    for ln, t in rows:
        t2 = passed_over(t)
        for w in surface(t2):
            if w not in seen:
                seen.add(w)
                order.append(w)
        if not is_concluding(t):
            for b in re.findall(r'\*\*([^*]+)\*\*', t2):
                phrase_spans.append((ln, surface(b)))
    forms = Forms(order)
    vocab = set(order)
    named_whole = {w for _, ws in phrase_spans for w in ws if '-' in w and len(ws) == 1}
    compounds = sorted((w for w in vocab if '-' in w), key=lambda w: -w.count('-'))

    def split(w):
        if w in named_whole or '-' not in w:
            return [w]
        parts, out, i = w.split('-'), [], 0
        while i < len(parts):
            took = False
            for c in compounds:
                k = c.count('-') + 1
                if c != w and '-'.join(parts[i:i + k]) == c:
                    out.append(c)
                    i += k
                    took = True
                    break
            if not took:
                if parts[i] not in vocab:
                    return [w]
                out.append(parts[i])
                i += 1
        return out

    def words_of(text):
        out = []
        for s in surface(passed_over(text)):
            out += [forms.word(x) for x in split(s)]
        return out

    def key(ln):
        a, b = ln.split('.')
        return (int(a), int(b))

    namings = {}
    for ln, ws in phrase_spans:
        name = tuple(forms.word(x) for w in ws for x in split(w))
        if name and (name not in namings or key(ln) < key(namings[name])):
            namings[name] = ln
    names_longest = sorted(namings, key=lambda n: -len(n))

    priors, ahead, uses = {}, {}, {}
    for ln, t in rows:
        ws = words_of(t)
        i = 0
        while i < len(ws):
            hit = None
            for n in names_longest:
                if tuple(ws[i:i + len(n)]) == n:
                    hit = n
                    break
            if hit:
                if key(ln) < key(namings[hit]):
                    ahead.setdefault(' '.join(hit), (ln, namings[hit]))
                i += len(hit)
                continue
            priors.setdefault(ws[i], ln)
            i += 1

    theorems = {}
    for d in lean_dirs:
        for f in sorted(os.listdir(d)):
            if f.endswith('.lean'):
                for nm in THEOREM.findall(open(os.path.join(d, f), encoding='utf-8').read()):
                    theorems.setdefault(nm, os.path.join(d, f))
    elsewhere = {}
    if set_root:
        for dp, dn, fn in os.walk(set_root):
            dn[:] = [x for x in dn if not x.startswith('.')]
            for f in fn:
                if f.endswith('.lean'):
                    p = os.path.join(dp, f)
                    for nm in THEOREM.findall(open(p, encoding='utf-8', errors='replace').read()):
                        elsewhere.setdefault(nm, []).append(os.path.relpath(p, set_root))

    concludings, missing = [], []
    for i, (ln, t) in enumerate(rows):
        names = code_names(t)
        if names and lean_dirs:
            missing += [(ln, n, elsewhere.get(n, [])) for n in names if n not in theorems]
        if is_concluding(t):
            nxt = rows[i + 1] if i + 1 < len(rows) and rows[i + 1][0].split('.')[0] == ln.split('.')[0] else None
            if nxt and code_names(nxt[1]):
                concludings.append((ln, "decided at Lean's kernel", nxt[0], ', '.join(code_names(nxt[1]))))
            elif nxt and nxt[1].rstrip().endswith('is-or-is-not?'):
                concludings.append((ln, "not decided at Lean's kernel; a possibling after it", nxt[0], ''))
            else:
                concludings.append((ln, "not decided at Lean's kernel", '', ''))
    groups = forms.all_forms()
    return rows, priors, ahead, concludings, missing, key, groups, namings


def pass_at_thirty(priors, groups, namings, thirty, opened, commoned=(), rows=None):
    """Given the rows too, a word used inside a two-word name Exhibit THIRTY gives, at the line it is first
    used, links to that name, as stable form or geodesic method; without rows, each word alone."""
    names = thirty_names(thirty)
    text_at = dict(rows) if rows else {}
    link, open_, common = {}, {}, {}
    for w, ln in priors.items():
        if w in commoned:
            common[w] = ln
            continue
        hit = None
        if ln in text_at:
            ws = re.findall(r"[a-z0-9][a-z0-9\-']*", re.sub(r'[*_`]', '', text_at[ln]).lower())
            for a, b in zip(ws, ws[1:]):
                if w in (a, b) and f'{a} {b}' in names:
                    hit = (f'{a} {b}', names[f'{a} {b}'])
                    break
        for f in ([] if hit else [w] + sorted(x for x in groups.get(w, [w]) if x != w)):
            if f in names:
                hit = (f, names[f])
                break
        if hit:
            link[w] = (ln, hit[1])
        elif '-' in w or w in opened:
            open_[w] = ln
        else:
            common[w] = ln
    both = {}
    for n, ln in namings.items():
        t = ' '.join(n)
        if t in names:
            both[t] = (ln, names[t])
    return link, open_, common, both


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--lean-dir', action='append', default=[])
    ap.add_argument('--set')
    ap.add_argument('--thirty')
    ap.add_argument('--open', default='')
    ap.add_argument('--common', default='')
    ap.add_argument('--md')
    a = ap.parse_args()
    rows, priors, ahead, concludings, missing, key, groups, namings = walk(a.file, a.lean_dir, a.set)
    out = []
    say = out.append
    say(f'The rigorizer at {os.path.basename(a.file)}, top to bottom: {len(rows)} lines.')
    say('')
    say(f'Priors, the words used without defining: {len(priors)}.')
    say('')
    by_line = {}
    for w, ln in priors.items():
        others = sorted(x for x in groups.get(w, [w]) if x != w)
        by_line.setdefault(ln, []).append(w + (f' ({", ".join(others)})' if others else ''))
    say('| Words | Line |')
    say('|---|--:|')
    for ln in sorted(by_line, key=key):
        say(f'| {", ".join(sorted(by_line[ln]))} | {ln} |')
    say('')
    say(f'Namings used ahead of their naming line: {len(ahead)}.')
    say('')
    if ahead:
        say('| Naming | Used | Named |')
        say('|---|--:|--:|')
        for w, (u, n) in sorted(ahead.items(), key=lambda x: key(x[1][0])):
            say(f'| {w} | {u} | {n} |')
        say('')
    k = sum(1 for c in concludings if c[1] == "decided at Lean's kernel")
    say(f"Concludings: {len(concludings)}; decided at Lean's kernel, {k}; not decided at Lean's kernel, {len(concludings) - k}.")
    say('')
    say('| Concluding | After it | Its line | Code |')
    say('|--:|---|--:|---|')
    for ln, kind, nx, names in concludings:
        say(f'| {ln} | {kind} | {nx} | {names} |')
    say('')
    if a.lean_dir:
        say(f'Code names not a theorem of {", ".join(a.lean_dir)}: {len(missing)}.')
        say('')
        for ln, nm, where in missing:
            say(f'- {ln}: {nm}' + (f', at {", ".join(where)}' if where else ', at no file of the set'))
    if a.thirty:
        opened = {x.strip() for x in a.open.split(',') if x.strip()}
        commoned = {x.strip() for x in a.common.split(',') if x.strip()}
        link, open_, common, both = pass_at_thirty(priors, groups, namings, a.thirty, opened, commoned, rows)
        say('')
        say(f'Named open by this pass: {", ".join(sorted(opened)) or "none"}; named in their common meaning by '
            f'this pass: {", ".join(sorted(commoned)) or "none"}.')
        say('')
        say(f'The priors at a pass, at {a.thirty}: linked, {len(link)}; open, {len(open_)}; '
            f'dissolved in their common meaning, {len(common)}.')
        say('')
        say('| Linked | Line | Exhibit THIRTY |')
        say('|---|--:|---|')
        for w, (ln, steps) in sorted(link.items(), key=lambda x: key(x[1][1][0][0])):
            more = ', '.join(l for l, _ in steps[1:6])
            say(f'| {w} | {ln} | {steps[0][0]}' + (f', also {more}' if more else '') + f': *{re.sub(r"[*]", "", steps[0][1])}* |')
        say('')
        say('| Open | Line |')
        say('|---|--:|')
        for w, ln in sorted(open_.items(), key=lambda x: key(x[1])):
            say(f'| {w} | {ln} |')
        say('')
        by_line = {}
        for w, ln in common.items():
            by_line.setdefault(ln, []).append(w)
        say('| Dissolved in their common meaning | Line |')
        say('|---|--:|')
        for ln in sorted(by_line, key=key):
            say(f'| {", ".join(sorted(by_line[ln]))} | {ln} |')
        say('')
        say(f'Namings the file gives and Exhibit THIRTY gives too: {len(both)}.')
        say('')
        say('| Naming | Line | Exhibit THIRTY |')
        say('|---|--:|--:|')
        for t, (ln, steps) in sorted(both.items(), key=lambda x: key(x[1][0])):
            say(f'| {t} | {ln} | {", ".join(l for l, _ in steps[:6])} |')
    text = '\n'.join(out) + '\n'
    sys.stdout.write(text)
    if a.md:
        open(a.md, 'w', encoding='utf-8').write(text)


if __name__ == '__main__':
    main()
