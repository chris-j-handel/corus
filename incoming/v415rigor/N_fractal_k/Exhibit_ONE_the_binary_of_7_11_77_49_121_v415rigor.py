# v415 rigor: the binary of 7, 11, 77, 49 and 121, and the three products with and without carrying.
# From the partner, 18:18: *show me the binary of 7 11 77 49 121*


def word(n):
    return format(n, "b")


def ones_at_places(a, b):
    # b's word written at the 1s of a's word: how many 1s come to a place (place 0 lowest).
    places = [0] * (a.bit_length() + b.bit_length())
    for i in range(a.bit_length()):
        if a >> i & 1:
            for j in range(b.bit_length()):
                if b >> j & 1:
                    places[i + j] += 1
    while places and places[-1] == 0:
        places.pop()
    return places


def with_carrying(places):
    return sum(v << k for k, v in enumerate(places))


def without_carrying(places):
    # odd is 1, even is 0
    return sum((v & 1) << k for k, v in enumerate(places))


numbers = (7, 11, 77, 49, 121)
width = max(len(word(n)) for n in numbers)
for n in numbers:
    print(f"{n:>4} = {word(n):>{width}}")
print()

for a, b in ((7, 11), (7, 7), (11, 11)):
    places = ones_at_places(a, b)
    wc, nc = with_carrying(places), without_carrying(places)
    assert wc == a * b
    print(f"{a} x {b}: 1s at a place, from the highest place down: {' '.join(map(str, reversed(places)))}"
          f" | with carrying {word(wc)} = {wc} | without carrying {word(nc)} = {nc}")
print()

p, q = 7, 11
along, across = q + p, q - p
assert along ** 2 == p * p + 2 * p * q + q * q
assert across ** 2 == p * p - 2 * p * q + q * q
assert along ** 2 - across ** 2 == 4 * p * q
print(f"along^2 = ({p} + {q})^2 = {along ** 2} = {p * p} + 2 x {p * q} + {q * q}")
print(f"across^2 = ({q} - {p})^2 = {across ** 2} = {p * p} - 2 x {p * q} + {q * q}")
print(f"along^2 - across^2 = {along ** 2 - across ** 2} = 4 x {p * q}")
print(f"77 and 49 are different at the 1s of {77 ^ 49:07b}, the five places a carry arrives at in 7 x 11")
