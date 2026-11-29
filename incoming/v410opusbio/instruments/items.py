"""Parse a gathering-value file into its notes, a note a dict: name, section, kind, at (its living sentence), text.

Usage: python3 items.py GATHERING.md [OUT.json]
A note's name is its gathering file's title and six letters of its note's opening, as the main list names a line.
"""
import hashlib, json, re, sys

KINDS = [(r'^- \*\*Possible exploring\*\* · ', 'exploring'), (r'^- \*\*Possible incohering\*\* · ', 'incohering'),
         (r'^- \*\*An explaining\*\* · ', 'explaining'), (r'^- \*\*A reading\*\* · ', 'reading')]
TAILS = [(r'\*\(possible exploring\)\*', 'exploring'), (r'\*\(possible incohering\)\*', 'incohering'),
         (r'\*\(an explaining\)\*', 'explaining'), (r'\*\(a reading\)\*', 'reading')]
AT = re.compile(r' — at "(.+)"\s*$')


def parse(path, title='Natural Biology'):
    L = open(path, encoding='utf-8').read().split('\n')
    sec, out, seen = None, [], {}
    for n, l in enumerate(L, 1):
        m = re.match(r'^#{2,3} (.*)', l)
        if m:
            sec = m.group(1).strip(); continue
        if not l.startswith('- '):
            continue
        kind, body = 'plain', l[2:]
        for pat, k in KINDS:
            if re.match(pat, l):
                kind, body = k, re.sub(pat, '', l); break
        else:
            for pat, k in TAILS:
                if re.search(pat, l):
                    kind = k + '*'; break
        at, quoted = '', ''
        q = re.match(r'"(.+?)" → (.*)$', body) if kind.startswith('incohering') else None
        if q:
            quoted = q.group(1)
        a = AT.search(l)
        if a:
            at = a.group(1)
        opening = (quoted + ' → ' + q.group(2)[:120]) if q else body[:200]
        name = hashlib.sha1(opening.encode('utf-8')).hexdigest()[:6]
        seen[name] = seen.get(name, 0) + 1
        if seen[name] > 1:
            name = f'{name}-{seen[name]}'
        out.append({'name': name, 'line': n, 'section': sec, 'kind': kind, 'at': at, 'quoted': quoted,
                    'words': len(l.split()), 'text': l})
    count = {}                                   # a note's place in this listing: its section's number and its order there
    for i in out:
        s = i['section']
        s = s.split(' ')[0] if s[0].isdigit() else ('H' if s.startswith('Head') else 'D')
        count[s] = count.get(s, 0) + 1
        i['ref'] = f'{s}#{count[s]}'
    return out


if __name__ == '__main__':
    items = parse(sys.argv[1])
    if len(sys.argv) > 2:
        json.dump(items, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
    print(len(items), 'notes')
