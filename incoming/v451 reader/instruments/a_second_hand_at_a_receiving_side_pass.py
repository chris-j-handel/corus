#!/usr/bin/env python3
"""v451 reader · a second hand's instrument at a receiving side's pass.

Usage, from the repository's root:
  python3 -I "incoming/v451 reader/instruments/a_second_hand_at_a_receiving_side_pass.py" . <commit> <gathering file> <living file stem> [-v]
  e.g.  . 2b83b6d gathering-value/Natural_Physics.md Exhibit_EIGHTEEN_Natural_Physics

For each droplet the pass changed: its words before its aim unchanged; the sentence its aim quotes, *its sentence
...*, word for word at the newest version of the living file with bold and italics read through; and the section its
aim names a heading of the living file. With -v each droplet is printed beside its sentence for the reading.
Do no harm: it reads git and two files and writes in no file.
"""
import glob, re, subprocess, sys, os
repo, commit, gfile, stem = sys.argv[1:5]
lf = max(glob.glob(os.path.join(repo, stem + '_v*.md')), key=lambda f: int(re.search(r'_v(\d+)', f).group(1)))
living = open(lf, encoding='utf-8').read()
flat = re.sub(r'\s+', ' ', living.replace('*', '').replace('\\\n', ' '))
heads = [re.sub(r'^#+ ', '', l).strip() for l in living.split('\n') if l.startswith('#')]
diff = subprocess.run(['git', '-C', repo, 'show', commit, '-U0', '--format=', '--', gfile], capture_output=True, text=True).stdout.split('\n')
minus = [l[1:] for l in diff if l.startswith('-- ')]; plus = [l[1:] for l in diff if l.startswith('+- ')]
print(os.path.basename(lf), len(minus), 'out', len(plus), 'in')
ok_all = True
gone = 0
for k, (a, b) in enumerate(zip(minus, plus), 1):
    pa, pb = a.split(' · most likely: ')[0], b.split(' · most likely: ')[0]
    aim = b.split(' · most likely: ', 1)[1].split(' · prior: ')[0]
    m = re.search(r'its sentence \*(.+?)\*, drawn in by', aim)
    sec = re.search(r'^[^,]+?, at (.+?), its sentence', aim)
    sent = m.group(1) if m else None
    s_ok = sent is not None and re.sub(r'\s+', ' ', sent.replace('*', '')) in flat
    sec_name = sec.group(1).strip('*') if sec else None
    h_ok = sec_name is not None and any(h == sec_name or h.startswith(sec_name) or sec_name.startswith(h) for h in heads)
    same = pa == pb
    oe = a.split(' · most likely: ', 1)[1] if ' · most likely: ' in a else ''
    older = oe.split(' · prior: ', 1)[1] if ' · prior: ' in oe else ''
    kept = (not older) or b.endswith(older)
    gone += 0 if kept else 1
    ok = same and s_ok and h_ok; ok_all &= ok
    print(f"{k:2d} {'OK ' if ok else 'NO '} unchanged={same} sentence={s_ok} section={h_ok} older-prior-kept={kept} :: {sec_name}")
    if not ok or '-v' in sys.argv: print('    droplet:', pb[:300]); print('    sentence:', (sent or '')[:300])
print('ALL OK' if ok_all else 'SOME NO', '·', gone, 'with an older prior aiming gone')
