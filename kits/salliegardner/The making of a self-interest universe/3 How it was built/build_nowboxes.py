# Builds now-boxes.json for the film from the living files' sheet "The 441 now boxes" (read-only source).
# One array, one record per line: the first record is the sheet's own column headings, then nought to 440.
import csv, json, re, sys
SRC = '/home/claude/chris-j-handel/corus/managing-table-v456-next/16_The_441_now_boxes.csv'
OUT = '/home/claude/orbweb/now-boxes.json'
rows = list(csv.reader(open(SRC, encoding='utf-8')))
hdr, body = rows[1], rows[2:]
assert len(body) == 441 and [r[0] for r in body] == [str(i) for i in range(441)]
KEEP = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16]
ints = lambda s: [int(m) for m in re.findall(r'-?\d+', re.sub(r'\(.*?\)', '', s))]
NAME = r'(?:[1-8]-now|9-next|1[0-6]-next)-(?:co-)?(?:existing|possibling|observing|same-existing|discovering)'
CNAME = r'(?:' + NAME + r'|17-next-existing)'   # the cascaded naming also uses the seventeenth name
pat = {
 'span': re.compile(r'^(?:odd|even)(?:, (?:now|next))?$'),
 'form': re.compile(r'^(?:—|prime|\d+[²³⁴⁵⁶⁷⁸]?(?: · \d+[²³⁴⁵⁶⁷⁸]?)*)$'),
 'name': re.compile(r'^(?:' + NAME + r'(?:, sixteen up \d+)?)?$'),
 'num':  re.compile(r'^(?:\d+)?$'),
 'list': re.compile(r'^(?:-?\d+(?: \(itself\))?(?:, -?\d+(?: \(itself\))?)*)?$'),
 'why':  re.compile(r'^(?:each step of each number lands here: nought, before a first step'
                    r'|the one step, a direction; no place, and each place is so many of it'
                    r'|no step of a number before it but the one step lands here; its steps begin here, and each \d+ on is a place they land'
                    r'|\d+ of \d+: the steps of \d+ land here, and of the powers of \d+ no other place is this many'
                    r'|the first place where the steps of \d+(?:, of \d+)* and of \d+ land together; no place before it has each of them)$'),
 'casc': re.compile(r'^(?:no naming: nought|' + CNAME + r'(?:, \d+ up, of \d+)?(?: with ' + CNAME + r'(?:, \d+ up, of \d+)?)*)$'),
}
kinds = ['num', 'span', 'form', 'name'] + ['num'] * 7 + ['list', 'list', 'list', 'why', 'casc']
odd = 0
out = [[hdr[i] for i in KEEP]]
for n, r in enumerate(body):
    rec = [r[i] for i in KEEP]
    for v, k in zip(rec, kinds):
        if not pat[k].match(v):
            odd += 1; print('UNMATCHED', n, k, repr(v))
    C, O = set(ints(rec[11])), set(ints(rec[12]))
    for v in rec[4:11]:
        if v != '' and ((int(v) in C) == (int(v) in O)):
            odd += 1; print('PARTITION', n, v)
    if not (C | O) <= set(int(v) for v in rec[4:11] if v != ''):
        odd += 1; print('EXTRA', n)
    out.append(rec)
print('records', len(out) - 1, 'unmatched', odd)
text = '[\n' + ',\n'.join(json.dumps(rec, ensure_ascii=False, separators=(',', ':')) for rec in out) + '\n]\n'
assert json.loads(text) == out
if '--write' in sys.argv:
    open(OUT, 'w', encoding='utf-8').write(text); print('wrote', OUT, len(text.encode()), 'bytes')
for h in out[0]: print('  col:', h[:110])
