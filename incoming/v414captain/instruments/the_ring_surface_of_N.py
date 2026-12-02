"""The ring surface of N: a ring of N selves as Exhibit ONE opens a spiral of selves, and each smaller
ring's own opening laid along it, by the set's own functions as they are.

Usage:  python3 -I the_ring_surface_of_N.py <the set's root> [<N> ...]
        with no N given, the four N of the starting version: 15, 21, 35, 77

Every function here is v406Reiman's, imported unchanged from incoming/v406Reiman/instruments/:
resolver_as_it_is.py executes Exhibit ONE's code as it is in its living file, and opens a spiral
of selves as Exhibit ONE opens it; primes_on_the_resolvers_surface.py lays a smaller ring's own
opening along a ring and counts its moments to again. Nothing is divided. It writes no file.
"""
import os
import sys
import time

root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "incoming/v406Reiman/instruments"))
from resolver_as_it_is import resolver  # noqa: E402
from primes_on_the_resolvers_surface import laid_along, own_again  # noqa: E402

names, page = resolver(root)
step = names["_17_next_existing"]
print(f"Exhibit ONE's code, as it is in {page}; the rings opened as Exhibit ONE opens a spiral of selves")
for N in [int(a) for a in sys.argv[2:]] or [15, 21, 35, 77]:
    t0 = time.perf_counter()
    back = [r for r in range(2, N) if laid_along(step, N, r) == own_again(step, r)]
    print(f"  the ring of {N} selves: the smaller rings laid along it that come back with their own moments: {back}  "
          f"({time.perf_counter() - t0:.1f} s)")
