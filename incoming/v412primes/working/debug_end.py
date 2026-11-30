import sys, io, contextlib
from math import isqrt
sys.argv = ["x", "."]
src = open("incoming/v412primes/instruments/the_third_number_a_set_within_x_of_y_and_the_end_of_co-chaining.py").read()
cut = src.index("far = [10 ** e")
g = {"__name__": "dbg"}
exec(compile(src[:cut], "inst", "exec"), g)
bad = []
far = [10 ** e for e in range(2, 13)] + [999999999989, 123456789012, 10 ** 12 - 61]
for y in far + list(range(2, 10001)):
    for x in ((60,) if y in far else (1, 7, 60)):
        lines = g["the_set"](y, x)
        end = g["end_of_co_chaining"](lines)
        if end is None or end > isqrt(y + x) + 1:
            bad.append((y, x, end, isqrt(y + x)))
print(len(bad), bad[:10])
