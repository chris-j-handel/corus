"""Words a new sentence of a living file carries, checked: released words and words of no natural naming,
outside italics and code, as the reader checks read them. Deciding nothing. A page's part headed
"## Science's side" is science's own words, retained apart, and is passed over.

Usage: python3 wordcheck.py TEXTFILE        (one new text a paragraph, or a JSON list of edits with "new")
"""
import json, re, sys

import os
ROOT = os.environ.get('CORUS_ROOT', '.')
RELEASED = [w.strip() for w in open(os.path.join(ROOT, 'kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/released_words.txt'),
                                    encoding='utf-8') if w.strip() and not w.startswith('#')]
# *within* and *inside*: the page of 18 November, *of* for a set, *with* for a coupling, *from inward* for a direction
NO_NATURAL = ['within', 'inside', 'empty', 'first', 'exactly', 'ring', 'rings', 'quarter turn', 'joint', 'meeting', 'meet', 'meets',
              'agreeing', 'agree', 'agrees', 'warning', 'wrapper', 'caution', 'cautioning', 'fills', 'zone', 'must', 'requires',
              'almost', 'nearly', 'usually', 'often', 'largely', 'partly', 'mostly', 'some', 'many', 'few', 'most',
              'reading', 'reads', 'advancing', 'is with no', 'are with no', 'goes along', 'going along', 'is of one', 'are of one',
              # a partner's sayings of 28 and 29 November at other sessions: nothing is beside anything (v410primes);
              # no alike in nature, only other-than (v411illustrating); nothing comes again in nature (v410illustrating)
              'beside', 'alike', 'again',
              # a partner's saying of 29 November at v411illustrating: lay, stepped and goes are no natural naming
              'lay', 'laid', 'laying', 'lays', 'goes', 'stepped',
    # a partner's word of 29 November, for all the sessions: there are no rounds in resolving, as now never returns
    'round', 'rounds']
SOFT = ['each', 'sharing', 'changing', 'improving']
ITALIC = re.compile(r'(?<!\*)\*(?!\*)[^*\n]+?(?<!\*)\*(?!\*)')


def bare(t):
    t = ITALIC.sub('', t)
    return re.sub(r'`[^`]*`', '', t)


def found(t):
    b = bare(t).lower()
    out = []
    for w in RELEASED + NO_NATURAL:
        if re.search(r'(?<![A-Za-z\-])' + re.escape(w) + r'(?![A-Za-z\-])', b):
            out.append(w)
    return out


if __name__ == '__main__':
    src = open(sys.argv[1], encoding='utf-8').read()
    try:
        edits = json.loads(src)
        texts = [(e.get('id', ''), e['new']) for e in edits if e.get('new')]
    except json.JSONDecodeError:
        texts, head = [], ''
        for p in src.split('\n\n'):
            if p.startswith('## '):
                head = p
            if p.strip() and not head.startswith("## Science's side"):
                texts.append(('', p))
    for i, t in texts:
        f = found(t)
        soft = [w for w in SOFT if re.search(r'(?<![A-Za-z])' + w + r'(?![A-Za-z])', bare(t).lower())]
        if soft: f = f + ['~' + w for w in soft]
        if f:
            print(i, f, '|', t[:100].replace('\n', ' '))
