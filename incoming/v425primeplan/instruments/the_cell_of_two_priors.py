# v425primeplan · the partner's cell: a prior of two sides, observing, and a next; read in all sixteen cases
# usage: python3 -I the_cell_of_two_priors.py
# either, both and other_than are or, and, not.

either = lambda a, b: a or b
both = lambda a, b: a and b
other_than = lambda a: not a

def a_cell(prior, observing):
    a_plus = a_minus = False
    for plus, minus in observing:
        a_plus = either(a_plus, plus)
        a_minus = either(a_minus, minus)
    surfacing_plus = both(a_plus, other_than(a_minus))
    surfacing_minus = both(a_minus, other_than(a_plus))
    prior_plus, prior_minus = prior
    no_prior = both(other_than(prior_plus), other_than(prior_minus))
    gives_plus = either(both(no_prior, surfacing_plus), both(prior_minus, other_than(surfacing_minus)))
    gives_minus = either(both(no_prior, surfacing_minus), both(prior_plus, other_than(surfacing_plus)))
    next_plus = either(gives_plus, both(prior_plus, surfacing_plus))
    next_minus = either(gives_minus, both(prior_minus, surfacing_minus))
    return (next_plus, next_minus), (gives_plus, gives_minus)

name = {(False, False): "none", (True, False): "plus", (False, True): "minus", (True, True): "both"}
seen = {"nothing": [], "plus only": [(True, False)], "minus only": [(False, True)], "plus and minus": [(True, False), (False, True)]}
for prior in name:
    for label, obs in seen.items():
        nxt, gives = a_cell(prior, obs)
        one_sided = label in ("plus only", "minus only")
        short = (label == "plus only", label == "minus only") if one_sided else (prior[1], prior[0])
        assert nxt == short
        print(f"prior {name[prior]:5} | sees {label:14} -> next {name[nxt]:5} | gives {name[gives]:5}")
print("all sixteen cases: next is what is seen when it is one-sided, otherwise the prior turned over; gives is what is new")
for start in name:
    s, path = start, [name[start]]
    for _ in range(4):
        s = a_cell(s, [])[0]; path.append(name[s])
    print("left alone from", name[start], ":", " -> ".join(path))
