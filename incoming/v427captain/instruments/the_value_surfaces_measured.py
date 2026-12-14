"""The value surfaces of the set measured, each count with its maker: the living files, the gathering-value
files, the session rooms, the offers at the door, the main list of incoherings and the exchange.
Run from the set's root: python3 -I incoming/v427captain/instruments/the_value_surfaces_measured.py
Dates come from the git history the clone holds; the oldest commit it holds is printed first, and a date
at that boundary means "on or before it". The offers and the exchange are read with gh when it is present,
and are skipped when it is not. No count here is from memory."""
import collections, csv, glob, json, os, re, subprocess, sys
from datetime import date

def sh(*args):
    try:
        return subprocess.run(args, capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return ''

def last_change(path):
    return sh('git', 'log', '-1', '--format=%cd', '--date=short', '--', path)

today = date.today().isoformat()
boundary = sh('git', 'log', '--format=%cd', '--date=short').split('\n')[-1]
print(f'measured on {today} at main {sh("git", "rev-parse", "--short", "HEAD")}; the clone holds commits back to {boundary} (a date at the boundary is on or before it)')

# 1 · the living files
living = json.load(open('files.json', encoding='utf-8'))
print(f'\n== living files: {len(living)}')
by_date = collections.Counter(last_change(f) for f in living)
for d, n in sorted(by_date.items()):
    print(f'   last changed {d}: {n} living files')
versions = collections.Counter(re.search(r'_(v\d+\w*)\.md$', f).group(1) for f in living)
print('   version tags:', dict(versions))

# 2 · the gathering-value files
gfiles = sorted(glob.glob('gathering-value/*.md'))
print(f'\n== gathering-value files: {len(gfiles)}')
kinds_all = collections.Counter()
moved, unmoved = [], []
for f in gfiles:
    t = open(f, encoding='utf-8').read()
    kinds = collections.Counter(re.findall(r'^- \*\*([^*]+?)\*\* ·', t, flags=re.M))
    kinds_all.update(kinds)
    d = last_change(f)
    (unmoved if d == boundary else moved).append((d, f, sum(kinds.values())))
print(f'   moved after {boundary}: {len(moved)}')
for d, f, n in sorted(moved):
    print(f'      {d}  {os.path.basename(f):45s} droplets {n}')
print(f'   unmoved since {boundary} or before: {len(unmoved)}')
print('   droplets in all gathering files:', sum(kinds_all.values()))
for k, n in kinds_all.most_common(4):
    print(f'      {n:5d}  {k}')

# 3 · the session rooms
rooms = sorted(os.path.basename(d.rstrip('/')) for d in glob.glob('incoming/*/'))
gtext = '\n'.join(open(f, encoding='utf-8').read() for f in gfiles)
ltext = '\n'.join(open(f, encoding='utf-8').read() for f in living)
closing_pat = re.compile(r'(resuming|wrap|closing|hand-?off|for_the_next|value_of_|at_its_end|resume)', re.I)
rows = []
for r in rooms:
    files = [p for p in glob.glob(f'incoming/{r}/**/*', recursive=True) if os.path.isfile(p)]
    has_closing = any(closing_pat.search(os.path.basename(p)) for p in files)
    word = re.compile(r'(?<![\w-])' + re.escape(r) + r'(?![\w-])')
    rows.append((r, last_change(f'incoming/{r}/'), len(files), has_closing, bool(word.search(gtext)), bool(word.search(ltext))))
print(f'\n== session rooms: {len(rooms)}')
print(f'   with a closing or resuming page of their own: {sum(1 for x in rows if x[3])}')
print(f'   named somewhere in a gathering-value file: {sum(1 for x in rows if x[4])} '
      f'(a droplet names no source by method, so this is a floor, not the sieve state)')
print(f'   named in a living file: {sum(1 for x in rows if x[5])}')
print(f'   last changed on or before {boundary}: {sum(1 for x in rows if x[1] == boundary)}; in December: {sum(1 for x in rows if x[1] >= "2026-12-01")}')
print('   room, last change, files, closing page, named in a gathering file, named in a living file')
for x in rows:
    print('      ' + ', '.join(str(v) for v in x))

# 4 · the main list of incoherings
path = 'incoming/v404mgr/The_main_list_of_incoherings.csv'
inc = list(csv.DictReader(open(path, encoding='utf-8')))
print(f'\n== the main list of incoherings: {len(inc)} rows, last changed {last_change(path)}')
print('   by state:', collections.Counter(x['its state'] for x in inc).most_common())
print('   by kind:', collections.Counter(x['its kind'] for x in inc).most_common())
print('   by gathering file, the largest:', collections.Counter(x['its gathering file'] for x in inc).most_common(6))

# 5 · the offers at the door, and the exchange (gh, when present)
offers = sh('gh', 'api', 'repos/chris-j-handel/corus/pulls?state=open&per_page=100',
            '--jq', '.[] | [.number, .head.ref, .created_at[:10], .updated_at[:10], .title] | @tsv')
if offers:
    print('\n== offers at the door (open pull requests):', len(offers.split('\n')))
    for line in offers.split('\n'):
        num, branch, created, updated, title = line.split('\t')
        files = sh('gh', 'api', f'repos/chris-j-handel/corus/pulls/{num}/files?per_page=100', '--jq', '.[].filename').split('\n')
        touches = sorted({'gathering-value' if f.startswith('gathering-value/') else 'a living file' if f in living else 'own folder'
                          for f in files if f})
        age = (date.fromisoformat(today) - date.fromisoformat(created)).days
        print(f'   #{num}  opened {created}, {age} days at the door, touches: {", ".join(touches)} :: {title[:90]}')
ex = sh('gh', 'api', 'repos/chris-j-handel/corus/issues/933', '--jq', '[.comments, .updated_at[:10]] | @tsv')
if ex:
    n, d = ex.split('\t')
    print(f'\n== the exchange: {n} lines, the newest on {d}')
