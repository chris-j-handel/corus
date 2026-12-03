"""v415 rigor: does Exhibit ONE's step at one place, with two arrivings, have the carry of adding?
A carry is the majority of three digits. For a prior v and two arrivings a and c (+ or -), is the new
prior (8) the majority of a, c and v inverted? And with one arriving, with none?
python3 -I the_step_has_the_carry.py <Exhibit_ONE_Natural_Resolver_v402mgr.md>"""
import itertools, re, sys

md = "".join(open(sys.argv[1], encoding="utf-8"))
ex1 = {}
exec(re.findall(r"```python\n(.*?)```", md, re.S)[0], ex1)
e1 = ex1["_1_now_existing"]


def majority(x, y, z):
    return 1 if x + y + z > 0 else -1


alike = 0
for v, a, c in itertools.product((1, -1), repeat=3):
    ten, eight = e1([(0, v)], [(0, a), (0, c)])
    new = dict(eight)[0]
    alike += new == majority(a, c, -v)
    print(f"prior {v:+d}, arriving {a:+d} and {c:+d}: new prior {new:+d}, the majority of {a:+d}, {c:+d} and {-v:+d} is "
          f"{majority(a, c, -v):+d}; 10 is {dict(ten)[0]:+d}")
print(f"two arrivings: the new prior is the majority of the two and the prior inverted at {alike} of 8")
one = sum(dict(e1([(0, v)], [(0, a)])[1])[0] == a for v, a in itertools.product((1, -1), repeat=2))
none = sum(dict(e1([(0, v)], [])[1])[0] == -v for v in (1, -1))
print(f"one arriving: the new prior is the arriving at {one} of 4; none arriving: the prior turned over at {none} of 2")
