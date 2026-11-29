"""Eyes all-parity sensors, and living intelligence bounded by all-parity rate living: executed with the living files.

A partner's saying of 29 November at v410opusbio, as said:
    eyes are all-parity sensors limiting all-parity collective intelligence available for all possible co-chaining
    bi-moral-tunneling societies. the universes living intelligence is bounded by all-parity rate living
Read with Exhibit ONE Natural Resolver's table and code, Exhibit EIGHTEEN Natural Physics, Exhibit SEVENTEEN Natural
Biology, and a partner's sayings of all-parity's rate as this session's droplets page has them. A line says is or
is-not; the instrument decides nothing.

Usage, from the repository's root:  python3 -I incoming/v410opusbio/instruments/eyes_all_parity_sensors_by_exhibit_one_s_observing.py .
"""
import glob
import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'


def read(pattern):
    return open(sorted(glob.glob(os.path.join(root, pattern)))[0], encoding='utf-8').read().replace('*', '')


one = read('Exhibit_ONE_Natural_Resolver_v402mgr.md')
physics = read('Exhibit_EIGHTEEN_Natural_Physics_v402mgr.md')
biology = read('Exhibit_SEVENTEEN*.md')
droplets = read('incoming/v410opusbio/Natural_Biology_incoming_value_from_the_other_sessions_a_droplet_apiece.md')
rows = re.findall(r'^\| (\d+) \| ([^|]+)\|.*\| ((?:co|bi|tri)-(?:co|bi|tri)-(?:co|bi|tri)) \|$', one, re.M)
three = {int(n): t.split('-') for n, _, t in rows}
name = {int(n): nm.strip() for n, nm, _ in rows}
oks = []


def say(ok, line):
    print(('is     ' if ok else 'is-not ') + line)
    oks.append(bool(ok))


print('Eyes are all-parity sensors')
say("Our universe is now-existing of the universe of all-parity light" in read('incoming/v410opusbio/Natural_Biology_incoming_living_value.md'),
    "light is all-parity: this session's light sentence, both")
say('All-parity is with observing only, 7 and 15' in one and sorted(n for n, t in three.items() if t[0] == 'tri') == [7, 15]
    and all('observing' in name[n] for n in (7, 15)),
    "Exhibit ONE: all-parity is with observing only, its next slot at 7-now-observing and 15-next-observing: a sensing of all-parity is an observing")
say('Every vertebrate eye sees by retinal' in biology,
    'Natural Biology, as it is live: every vertebrate eye sees by retinal')

print('Limiting the all-parity collective intelligence available')
say('one parity at its time: prior over 3, now over 2, next over 10' in one,
    "Exhibit ONE's code at 7: one parity at its time, prior, now and next: an observing takes one parity at its time, a limiting")

print('Living intelligence bounded by all-parity rate living')
say("All-parity is a rate measuring a now's sequential length" in droplets and "an all-parity is a me-universe's living rate, other-thans unrelationings from it into slower geodesic discovering rates" in droplets,
    "a partner's sayings at v410primes and v408primes: all-parity a rate, a me-universe's living rate, other-thans slower from it")
say('Light measured constant for every observer is not a speed but phase-relation between couplings' in physics,
    'Natural Physics: light measured constant for every observer, a phase-relation between couplings: one all-parity rate for every observing living self')

print('Is-not, executed with it')
say(not any(t[0] == 'tri' for n, t in three.items() if 'observing' not in name[n]),
    'no name but an observing one has all-parity next: an all-parity sensing other than an observing is not in the table')
say('one parity at its time' in one and 'each parity at once' not in one and 'all parities at once' not in one,
    'no observing of all parities at once is in Exhibit ONE: an observing unlimited is not in it')
print('is     all lines' if all(oks) else 'is-not a line above')
