#!/usr/bin/env python3
"""A cohering across two sessions, executed: Natural Biology's frame is a self with prime 37 scale with a
same-existing-society with prime 31 scale, v410opusbio's; two spirals of mes observing one another is
v411illustrating's 76th drawing. Here the 76th's own check, its functions as they are, at a 31 and a 37.
usage, from the repository's root: python3 -I incoming/v409mgr/instruments/natural_biology_s_frame_as_two_spirals_of_mes_observing_one_another.py . [A B]
It writes no file."""
import importlib.util, os, sys
root = sys.argv[1]
A, B = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (31, 37)
p = os.path.join(root, 'incoming/v411illustrating/instruments/check_two_spirals_of_mes_observing_one_another.py')
spec = importlib.util.spec_from_file_location('the_76th_check', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
name, src, ns = m.the_code(root)
cap = 8 * A * B + 100
lines = []
ra, _ = m.the_round(ns, *m.spiral(A, 'A'), cap=cap)
rb, _ = m.the_round(ns, *m.spiral(B, 'B'), cap=cap)
rs, ms = m.the_round(ns, *m.two(A, B, 'side by side'), cap=cap)
lines.append(('is' if (ra, rb, rs) == (4 * A, 4 * B, 4 * A * B) else 'is-not',
              f"side by side, a {A} and a {B}: their own rounds {ra} and {rb}, and both one round of {rs}, four by {A} by {B}"))
r1, m1 = m.the_round(ns, *m.two(A, B, 'one observing'), cap=cap)
lines.append(('found', f"one observing: a round of {r1}, from the moment {m1}"))
r2, m2 = m.the_round(ns, *m.two(A, B, 'both observing'), cap=cap)
lines.append(('is' if m2 == 2 * (A + B) - 1 else 'is-not',
              f"both observing: a round of {r2}, from the moment {m2}; twice the sum less 1 is {2 * (A + B) - 1}"))
soc, routes = m.two(A, B, 'both observing')
for _ in range(m2 - 1):
    soc = ns['_17_next_existing'](soc, routes)
pa, pb = m.priors(soc, 'A', A), m.priors(soc, 'B', B)
soc2 = ns['_17_next_existing'](soc, routes)
qa, qb = m.priors(soc2, 'A', A), m.priors(soc2, 'B', B)
inv = all(x == -y for x, y in zip(pa + pb, qa + qb))
lines.append(('is' if inv else 'is-not', "at the two, all priors of both spirals are inverting at a next moment"))
lines.append(('is' if pa[0] == -pb[0] else 'is-not', "at the two, me 1 of the one and me 1 of the other are inverse: a bi-parity"))
print(f"Exhibit ONE's code from {name}; the 76th's check from incoming/v411illustrating")
for k, t in lines:
    print(f"  {k}: {t}")
print(f"the centre of {A} and {B} is {(A + B) // 2}; their sum {A + B}; their between {B - A}")
sys.exit(0 if all(k != 'is-not' for k, _ in lines) else 1)
