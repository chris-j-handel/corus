"""Cells of Exhibit ONE, their couplings laid by hand: a not-both, and wirings of it, at all openings stepped.

Usage, from the set's root: python3 -I incoming/v412pvnp/instruments/cells_with_their_couplings_laid_by_hand.py .

Exhibit ONE's own code is opened from its living file and executed as it is: _1_now_existing is a cell,
_17_next_existing steps all selves a moment, and _5_now_co_existing, a self's bi-couplings, is laid by hand:
a self reaches three others at most, by its 6, 10 and 9. One name is carried, k. No file is written.

The laying of a given, this instrument's own: is, a self laying none, with no prior; is-not, a self with
prior -, - at even moments and + at odd. A gate is a self with no prior, observing its inputs and one self
+ at even moments that reaches it at the moment its inputs do. The self listed is listed as its inputs are laid.
A listing is this instrument's: openings executed apart, an is or an is-not set beside the self listed at all
of them. No self observes a listing: no self is in two openings.
"""
import itertools
import random
import sys

import glob
import os
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
EXHIBIT_ONE = sorted(glob.glob(os.path.join(ROOT, "Exhibit_ONE_Natural_Resolver_*.md")))[-1]
text = open(EXHIBIT_ONE, encoding="utf-8").read()
code = text.split("```python", 1)[1].split("```", 1)[0]
ns = {}
exec(compile(code, "Exhibit_ONE_Natural_Resolver", "exec"), ns)
CELL = ns["_1_now_existing"]
STEP = ns["_17_next_existing"]
K = "k"
PORTS = (6, 10, 9)
lines = []


def say(sentence, ok):
    lines.append(ok)
    print(("is      " if ok else "is-not  ") + sentence)


# 1 · The cell, at all its cases -------------------------------------------------------------
def sign(v):
    return 1 if v > 0 else -1


cases = 0
ok_prior_one_sign = ok_prior_none_or_both = ok_no_prior = True
for prior in (1, -1, None):
    for n in range(5):
        for observed in itertools.product((1, -1, 0), repeat=n):
            cases += 1
            laid, nxt = CELL([(K, prior)] if prior else [], [(K, v) for v in observed])
            laid, nxt = dict(laid).get(K), dict(nxt).get(K)
            signs = {sign(v) for v in observed if v != 0}
            if prior and len(signs) == 1:
                o = signs.pop()
                ok_prior_one_sign &= nxt == o and laid == (0 if o == prior else o)
            elif prior:
                ok_prior_none_or_both &= nxt == -prior and laid == -prior
            elif len(signs) == 1:
                o = signs.pop()
                ok_no_prior &= nxt == o and laid == o
            elif len(signs) == 2:
                ok_no_prior &= nxt is None and laid == 0
            else:
                ok_no_prior &= nxt is None and laid is None
print(f"The cell, {cases} cases: a prior of +, - or none, with none to four observed of +, - and 0.")
say("1.1 A self with a prior, observing one parity alone, is that parity next; it lays it if other-than its prior, and lays 0 if the same.", ok_prior_one_sign)
say("1.2 A self with a prior, observing none or a + and a - together, is the other-than of its prior next, and lays it.", ok_prior_none_or_both)
say("1.3 A self with no prior, observing one parity alone, is it next and lays it; observing a + and a - together it lays 0 and has no prior; observing none it lays none.", ok_no_prior)


# 2 · A surface of cells, Exhibit ONE's _17_next_existing with given couplings ----------------
class Surface:
    def __init__(self):
        self.prior = {}
        self.reach = {}

    def self_(self, prior=None):
        s = len(self.prior)
        self.prior[s] = prior
        self.reach[s] = []
        return s

    def couple(self, a, b):
        if len(self.reach[a]) >= 3:
            raise ValueError("a self reaches three others at most, by its 6, 10 and 9")
        self.reach[a].append(b)

    def run(self, moments):
        couplings = {(s, PORTS[i]): t for s, ts in self.reach.items() for i, t in enumerate(ts)}
        state = {s: ([(K, p)] if p else [], []) for s, p in self.prior.items()}
        history = []
        for _ in range(moments):
            state = STEP(state, couplings)
            history.append({s: dict(state[s][0]).get(K) for s in state})
        return history


def lay(surface, value):
    """A given's one is-or-is-not, laid as a self: is, none; is-not, - at even moments."""
    return surface.self_(None if value else -1)


def constant_reaching_at(surface, depth):
    """A self that is + at even moments and first reaches a gate at depth `depth` when its inputs do."""
    if depth == 1:
        return surface.self_(1)
    source = surface.self_(1 if (depth - 1) % 2 == 0 else -1)
    prev = source
    for _ in range(depth - 1):
        nxt = surface.self_(None)
        surface.couple(prev, nxt)
        prev = nxt
    return prev


def gate(surface, inputs, depth):
    g = surface.self_(None)
    for i in inputs:
        surface.couple(i, g)
    surface.couple(constant_reaching_at(surface, depth), g)
    return g


def read(history, s, last=4):
    """is: no prior at all the last moments; is-not: - at even moments; else unread."""
    tail = [(m + 1, h[s]) for m, h in enumerate(history)][-last:]
    if all(p is None for _, p in tail):
        return True
    if all(p == (-1 if m % 2 == 0 else 1) for m, p in tail):
        return False
    return "unread"


# 3 · One gate: not-both of its inputs, one to four inputs, all openings ---------------------
ok_gate = True
for n in range(1, 5):
    for given in itertools.product((True, False), repeat=n):
        surface = Surface()
        ins = [lay(surface, v) for v in given]
        g = gate(surface, ins, 1)
        ok_gate &= read(surface.run(8), g) == (not all(given))
say("3.1 A self with no prior, observing one to four selves laid and a self + at even moments: with all laid none, it is - at even moments; with one or more laid -, it lays 0 and stays with no prior. All 30 openings.", ok_gate)


# 4 · All listings of one to three selves laid, as a wiring of cells two deep -----------------------
def wiring_of_listing(listing, given):
    """not-both over the listing's is-openings, of not-both over each yes-opening's own is-or-is-nots."""
    n = len(given)
    surface = Surface()
    firsts = []
    for opening in itertools.product((True, False), repeat=n):
        if not listing[opening]:
            continue
        ins = []
        for i in range(n):
            # the yes-opening's i-th is-or-is-not, as is when the given's i-th matches it
            ins.append(lay(surface, given[i] if opening[i] else not given[i]))
        firsts.append(gate(surface, ins, 1))
    out = gate(surface, firsts, 2)
    return surface, out


def check_listings(n, listings):
    count = 0
    ok = True
    openings = list(itertools.product((True, False), repeat=n))
    for listing_bits in listings:
        listing = dict(zip(openings, listing_bits))
        for given in openings:
            surface, out = wiring_of_listing(listing, given)
            ok &= read(surface.run(8), out) == listing[given]
        count += 1
    return count, ok


total = 0
all_ok = True
for n in (1, 2, 3):
    listings = itertools.product((True, False), repeat=2 ** n)
    c, ok = check_listings(n, listings)
    total += c
    all_ok &= ok
say(f"4.1 All {total} listings of the openings of one, two and three selves laid: for all of them a society of cells two deep has a self that is - at even moments or none as listed, at all openings.", all_ok)

rng = random.Random(20261129)
for n, count in ((4, 300), (5, 60)):
    listings = [tuple(rng.random() < 0.5 for _ in range(2 ** n)) for _ in range(count)]
    c, ok = check_listings(n, listings)
    say(f"4.2 Drawn listings of {n} selves laid, {c} of them, the same, at all {2 ** n} openings of a listing.", ok)

# 5 · Not-both wirings of depth 3 to 6, each layer reading only the layer before ---------------
def nand_wiring(n, depth, rng):
    """Layer 1 reads the given's is-or-is-nots and their other-thans; a self is read by three at most."""
    layers = []
    width = [rng.randint(2, 4) for _ in range(depth - 1)] + [1]
    first = []
    for _ in range(width[0]):
        k = rng.randint(1, 3)
        first.append([(rng.randrange(n), rng.random() < 0.5) for _ in range(k)])
    layers.append(first)
    for d in range(1, depth):
        uses = [0] * len(layers[-1])
        layer = []
        for _ in range(width[d]):
            free = [i for i in range(len(uses)) if uses[i] < 3]
            picks = rng.sample(free, min(len(free), rng.randint(1, 2)))
            for i in picks:
                uses[i] += 1
            layer.append(picks)
        layers.append(layer)
    return layers


def evaluate(layers, given):
    vals = [not all((given[i] if pos else not given[i]) for i, pos in g) for g in layers[0]]
    for layer in layers[1:]:
        vals = [not all(vals[i] for i in g) for g in layer]
    return vals[0]


def made_of_cells(layers, given):
    surface = Surface()
    prev = [gate(surface, [lay(surface, given[i] if pos else not given[i]) for i, pos in g], 1) for g in layers[0]]
    for d, layer in enumerate(layers[1:], start=2):
        prev = [gate(surface, [prev[i] for i in g], d) for g in layer]
    return surface, prev[0]


rng = random.Random(29)
count, ok, answers = 0, True, set()
for n in (3, 4, 5):
    for depth in (3, 4, 5, 6):
        for _ in range(25):
            layers = nand_wiring(n, depth, rng)
            for given in itertools.product((True, False), repeat=n):
                surface, out = made_of_cells(layers, given)
                want = evaluate(layers, given)
                got = read(surface.run(depth + 6), out)
                ok &= got == want
                answers.add(want)
            count += 1
say(f"5.1 Drawn wirings of not-both, 3 to 6 deep, over 3 to 5 selves laid, {count} wirings, made of cells a self for a gate: the self listed is as the wiring is, at all openings, is and is-not both found: {answers == {True, False}}.", ok and answers == {True, False})


# 6 · Two controls, each expected to break ----------------------------------------------------
def gate_early(surface, inputs, depth):
    g = surface.self_(None)
    for i in inputs:
        surface.couple(i, g)
    surface.couple(constant_reaching_at(surface, max(1, depth - 1)), g)
    return g


def gate_with_prior(surface, inputs, depth):
    g = surface.self_(1)
    for i in inputs:
        surface.couple(i, g)
    surface.couple(constant_reaching_at(surface, depth), g)
    return g


for name, variant in (("a + self reaching a gate a moment early", gate_early), ("gates opened with a prior of +", gate_with_prior)):
    broken = 0
    for listing_bits in itertools.product((True, False), repeat=4):
        openings = list(itertools.product((True, False), repeat=2))
        listing = dict(zip(openings, listing_bits))
        for given in openings:
            surface = Surface()
            firsts = []
            for opening in openings:
                if listing[opening]:
                    ins = [lay(surface, given[i] if opening[i] else not given[i]) for i in range(2)]
                    firsts.append(variant(surface, ins, 1))
            out = variant(surface, firsts, 2)
            broken += read(surface.run(8), out) != listing[given]
    say(f"6.x Control, {name}: the 16 listings of two selves laid are other than listed at {broken} of 64 openings, as a wiring off its moments is.", broken > 0)

# 7 · The other way: a cell is a wiring of not-both, at all 363 cases ------------------------
def nand(*xs):
    return not all(xs)


def cell_by_nand(prior, observed):
    """Two wires a parity, + and -; observed wires gathered by not-both of not-boths; then two deep."""
    pp, pm = prior == 1, prior == -1
    op = nand(*[nand(v == 1) for v in observed]) if observed else False   # some + observed
    om = nand(*[nand(v == -1) for v in observed]) if observed else False  # some - observed
    no_p = nand(nand(nand(pp), nand(pm)))                                   # no prior
    only_p = nand(nand(op, nand(om)))                                       # + alone
    only_m = nand(nand(om, nand(op)))                                       # - alone
    alone = nand(nand(only_p), nand(only_m))                                # one parity alone
    same = nand(nand(only_p, pp), nand(only_m, pm))                         # alone, and the prior's own
    nxt_p = nand(nand(only_p), nand(pm, nand(alone)))                       # next +: + alone, or prior - with none alone
    nxt_m = nand(nand(only_m), nand(pp, nand(alone)))                       # next -: - alone, or prior + with none alone
    lay_p = nand(nand(nxt_p, nand(same)))                                   # lays +: next +, and changed
    lay_m = nand(nand(nxt_m, nand(same)))                                   # lays -: next -, and changed
    both = nand(nand(op, om))                                               # a + and a - together
    lay_0 = nand(nand(same), nand(no_p, both))                              # lays 0: same, or no prior with both
    nxt = 1 if nxt_p else (-1 if nxt_m else None)
    laid = 1 if lay_p else (-1 if lay_m else (0 if lay_0 else None))
    return laid, nxt


ok7 = True
for prior in (1, -1, None):
    for n in range(5):
        for observed in itertools.product((1, -1, 0), repeat=n):
            laid, nxt = CELL([(K, prior)] if prior else [], [(K, v) for v in observed])
            ok7 &= (dict(laid).get(K), dict(nxt).get(K)) == cell_by_nand(prior, list(observed))
say("7.1 A cell is a wiring of not-both alone: its laying and its next, at all 363 of its cases.", ok7)

print(f"\n{sum(lines)} lines is, {len(lines) - sum(lines)} is-not.")
