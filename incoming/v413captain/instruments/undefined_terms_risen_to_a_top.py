"""Undefined terms risen to a top: a report's terms, each linked to its prior or left to dissolve.

python3 -I undefined_terms_risen_to_a_top.py REPORT.md THIRTY.md

Given the set's root alone, or nothing, it goes through Method of Expedition
Leading at its folder and the set's own Exhibit THIRTY at the root.

A term is a name a line gives in bold. Exhibit THIRTY gives its names in bold
at its steps; a report gives its own names in bold at its lines.

For a report, the instrument says, a term at a time:
  link      the report uses a name Exhibit THIRTY gives, and gives it no line
            of its own: its prior is a step of Exhibit THIRTY giving it, at its
            line, group and step; the first is named, and the others after it.
            A term in its common meaning dissolves, as a session judges it.
  dissolve  the report gives the name a line of its own, and Exhibit THIRTY
            gives it too: the report's line can dissolve into the prior, or
            stand as the report's own naming.
  open      a hyphenated name the report uses, given in bold nowhere: a
            prior to find, or a line to give it.

It reads its two files and writes nothing; it prints its findings.
"""
import glob
import os
import re
import sys

STOP = {'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine',
        'ten', 'free', 'self', 'selves', 'other', 'now', 'next', 'prior'}


def norm(t):
    t = re.sub(r'[*_`]', '', t).strip().lower()
    return re.sub(r'[^a-z0-9\- ]', '', t).strip()


def thirty_terms(path):
    """First line at Exhibit THIRTY giving each name in bold."""
    terms, group = {}, None
    for raw in open(path, encoding='utf-8'):
        g = re.match(r'^## (\d+) ', raw)
        if g:
            group = int(g.group(1))
            continue
        s = re.match(r'^(\d+)\. (.*)', raw)
        if not s or group is None:
            continue
        step, text = int(s.group(1)), s.group(2).strip()
        for b in re.findall(r'\*\*(.+?)\*\*', text):
            n = norm(b)
            if len(n) < 4 or n in STOP:
                continue
            terms.setdefault(n, []).append((f'{group}.{step}', text))
    return terms


def report_parts(path):
    """The report's own bold names, and its words outside its Priors and its code."""
    text = open(path, encoding='utf-8').read()
    m = re.search(r'^## Priors\n.*?(?=^## )', text, flags=re.S | re.M)
    if m:
        text = text[:m.start()] + text[m.end():]
    text = re.sub(r'`[^`]*`', ' ', text)
    own = {norm(b) for b in re.findall(r'\*\*(.+?)\*\*', text)}
    plain = ' ' + re.sub(r'[*_|]', ' ', text).lower() + ' '
    return own, plain


def uses(plain, term):
    return re.search(r'(?<![a-z\-])' + re.escape(term) + r's?(?![a-z\-])', plain) is not None


def places():
    if len(sys.argv) >= 3:
        return sys.argv[1], sys.argv[2]
    if len(sys.argv) == 2:
        root = os.path.abspath(sys.argv[1])
    else:
        root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
    report = os.path.join(root, 'incoming', 'v413captain', 'Method_of_Expedition_Leading_a_living_report.md')
    thirty = sorted(glob.glob(os.path.join(root, 'Exhibit_THIRTY_Co-Chaining_Logic_Registry_*.md')))
    if not thirty or not os.path.exists(report):
        return None, None
    return report, thirty[-1]


def main():
    report, thirty = places()
    if report is None:
        print('asks its two places: a report, and Exhibit THIRTY')
        return
    terms = thirty_terms(thirty)
    own, plain = report_parts(report)
    link, dissolve = [], []
    for term, lines in sorted(terms.items(), key=lambda kv: [int(x) for x in kv[1][0][0].split('.')]):
        if not uses(plain, term):
            continue
        line, sentence = lines[0]
        more = ', '.join(l for l, _ in lines[1:6])
        (dissolve if any(term == o or term in o.split() for o in own) else link).append((term, line, sentence, more))
    given = set(terms) | own
    hyphened = sorted({w.strip('-') for w in re.findall(r'[a-z]+(?:-[a-z]+)+', plain)})
    open_ = [w for w in hyphened if w not in given and not any(w in g for g in given)]
    print(f'report: {report}')
    print(f'names Exhibit THIRTY gives: {len(terms)}; names the report gives: {len(own)}')
    print(f'link: {len(link)}')
    for term, line, sentence, more in link:
        also = f' (also at {more})' if more else ''
        print(f'  {line}\t{term}{also}\t{re.sub(r"[*]", "", sentence)}')
    print(f'dissolve: {len(dissolve)}')
    for term, line, _, more in dissolve:
        also = f' (also at {more})' if more else ''
        print(f'  {line}\t{term}{also}')
    print(f'open: {len(open_)}')
    for w in open_:
        print(f'  {w}')


if __name__ == '__main__':
    main()
