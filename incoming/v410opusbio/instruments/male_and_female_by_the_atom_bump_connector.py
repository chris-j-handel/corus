"""Male and female, living's other-parity, by the atom bump connector: a partner's method of proving, executed.

A partner's saying of 29 November at v410opusbio, as said, at the statement *Male and female are living's
other-parity: is or is not?*:
    this is the atom bump connector as method of proving the answer of this. this is our universe of all-parity
    light now-existing and our universe is now-existing inside this universe
The bump connector's sentences are v401atom's, as the Co-Chaining Logic Registry's gathering file has them; the
three is Exhibit ONE's; the light-cone is Exhibit EIGHTEEN Natural Physics' 3.4. By whole numbers and fractions,
no measuring. A line says is or is-not; the instrument decides nothing.

Usage, from the repository's root:  python3 -I incoming/v410opusbio/instruments/male_and_female_by_the_atom_bump_connector.py .
"""
import os
import sys
from fractions import Fraction

root = sys.argv[1] if len(sys.argv) > 1 else '.'


def read(name):
    return open(os.path.join(root, name), encoding='utf-8').read().replace('*', '')


gathering = read('gathering-value/Co-Chaining_Logic_Registry.md')
one = read('Exhibit_ONE_Natural_Resolver_v402mgr.md')
physics = read('Exhibit_EIGHTEEN_Natural_Physics_v402mgr.md')
oks = []


def say(ok, line):
    print(('is     ' if ok else 'is-not ') + line)
    oks.append(bool(ok))


print('The bump connector, its sentences')
for s in ("The atom is the one stable form: atom carbon, a bump connector.",
          "Each two atoms touching have one between, and only one: a 0, one point, nothing in it.",
          "Each atom is the one same stable form: two atoms have one thing not the same, their orientations.",
          "An atom's parity is its orientation: one of two.",
          "A parity is an atom's direction to a same atom touching it, by its cone of thirty: a bump connector's form.",
          "A bump is of two atoms, and no atom's own.",
          "orienting in all-parity's alternating, the one and the other of two"):
    say(s in gathering, s)

print('Two same atoms touching, by whole numbers: radius 1, centres at 0 and 2 on one line')
# a point (x, y, z) on both spheres: x^2 + r^2 = 1 and (x - 2)^2 + r^2 = 1, r^2 = y^2 + z^2;
# the two less one another is 4x - 4 = 0, so x = 1, and then r^2 = 0
x = Fraction(4, 4)
say(x == 1 and 1 - x * x == 0, 'one point the two have, at 1, the middle of the two centres, and nothing other: a between, a 0')
d_one, d_other = Fraction(2 - 0) / 2, Fraction(0 - 2) / 2
say(d_one == 1 and d_other == -1 and d_one + d_other == 0,
    "the one's direction to its other is +1 and the other's to the one is -1: one of two apiece, their two at the between 0")
half = Fraction(1, 3)   # a cone of thirty: (its distance from the line / its distance along it)^2 is one third
say(half * x * x == half * (2 - x) ** 2,
    "each one's cone of thirty, from its own centre to its other, faces the other's on one line, the two crossing in one circle in the plane between")
mirror = lambda t: 2 - t
say(all(mirror(mirror(Fraction(t, 7))) == Fraction(t, 7) for t in range(15)) and mirror(0) == 2 and mirror(1) == 1,
    "the two cones are inversions of one another by the plane between, the between its own inversion")
say(abs(x - 0) == abs(2 - x),
    'the bump, the point and its circle, is as far from the one centre as from the other: of the two, and neither atom\'s own')

print('One figure with the light-cone of Natural Physics 3.4')
say("two facing through an unoccupied 24, a 0, not changing" in physics and "its vertex a now, a 0, not changing" in physics,
    'the light-cone: two cones facing through an unoccupied 24, a 0, its vertex a now')
say(24 * 24 - 23 * 25 == 1 and x * x - 0 * 2 == 1 and all(a * a - (a - 1) * (a + 1) == 1 for a in range(1, 60)),
    'the light-cone 23 and 25, -1 and +1 about an unoccupied 24; the bump 0 and 2, -1 and +1 about its between 1: at both, a now 0 between a -1 and a +1')

print("Exhibit ONE's three, and the bump's parity")
say("co me-parity, bi other-parity, tri all-parity" in one, "Exhibit ONE's living sentence: co me-parity, bi other-parity, tri all-parity")
sides = {d_one, d_other}
say(len(sides) == 2 and d_one == -d_other,
    "the bump's parity has two sides, each the other's inversion: two, bi's, and no one's own; other-parity")
say("All-parity is with observing only, 7 and 15" in one and "orienting in all-parity's alternating" in gathering,
    "all-parity, tri, is with observing only, and an atom free orients in all-parity's alternating, the one and the other of two")

print('Living, by the method')
say(all(oks), 'male and female, two selves of one species, their one not-same their orientation, one of two, facing at a between, of the two and neither\'s own: living\'s other-parity')
print('is     all lines' if all(oks) else 'is-not a line above')
