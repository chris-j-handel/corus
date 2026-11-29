"""A drawn search, 5 to 7 selves: orders of turns with one me's other-than in all other selves sooner than a co-chain.
A laying it finds is exact, all openings executed. That none is sooner is said by no search: its lines are sized alone.

    python3 -I incoming/v409pvnp/instruments/a_drawn_search_for_orders_of_turns_ahead_of_a_co_chain.py .
"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fast_turns import cases, unparted
import math, time

def anneal(S, T, longest, seconds, rng, args):
    t0 = time.time(); tries = 0; best = None
    while time.time() - t0 < seconds:
        order = list(range(S)); rng.shuffle(order); turns = [None] * S
        for i, s in enumerate(order): turns[s] = [order[(i + 1) % S]]
        cost = unparted(turns, S, T, *args); temp = 0.02 * args[0]
        for step in range(30000):
            tries += 1
            s = rng.randrange(S); old = turns[s]; new = list(old); r = rng.random()
            if r < 0.5: new[rng.randrange(len(new))] = rng.randrange(S)
            elif r < 0.72 and len(new) < longest: new.insert(rng.randrange(len(new) + 1), rng.randrange(S))
            elif r < 0.87 and len(new) > 1: new.pop(rng.randrange(len(new)))
            else: rng.shuffle(new)
            turns[s] = new
            c = unparted(turns, S, T, *args)
            if c <= cost or rng.random() < math.exp((cost - c) / temp): cost = c
            else: turns[s] = old
            temp = max(0.3, temp * 0.9996)
            best = cost if best is None else min(best, cost)
            if cost == 0: return [tuple(x) for x in turns], tries
            if time.time() - t0 > seconds: break
    return None, tries

rng = random.Random(17)
for S in (5, 6, 7):
    args = cases(S); T = 2 * (S - 1)
    while T > 2:
        found, tries = anneal(S, T - 1, min(S, 6), 25, rng, args)
        if not found:
            print(f"{S} selves: none found by moment {T - 1}, {tries:,} drawn layings tried; a co-chain's moment is {2 * (S - 1)}", flush=True); break
        T -= 1
        print(f"{S} selves: all by moment {T}, a co-chain's {2 * (S - 1)}: {found}, {tries:,} tried", flush=True)
