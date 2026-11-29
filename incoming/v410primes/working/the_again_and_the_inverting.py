import importlib.util
spec = importlib.util.spec_from_file_location("w", "/home/claude/v410primes/with_exhibit_one.py")
import io, contextlib
w = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(w)
res = []
for n in list(range(1, 22)) + [59]:
    M = 12*n + 40
    sh, pr = w.run(*w.spiral(n), M)
    rows = [tuple(sh[i][m] for i in sorted(sh)) for m in range(M)]
    late = range(2*n+8, M - 4*n - 4)
    again = next(P for P in range(1, 4*n+5) if all(rows[m+P] == rows[m] for m in late))
    inv = next((P for P in range(1, 4*n+5) if all(tuple(-x for x in rows[m]) == rows[m+P] for m in late)), None)
    res.append((n, again, inv))
print("number of selves: (again, all sharings inverting):", {n:(a,i) for n,a,i in res})
print("odd: again at four times, inverting at twice:", all(a == 4*n and i == 2*n for n,a,i in res if n % 2 == 1))
print("even: again at 2, inverting at 1:", all(a == 2 and i == 1 for n,a,i in res if n % 2 == 0))
