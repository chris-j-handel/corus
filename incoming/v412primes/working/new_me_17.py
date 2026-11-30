import runpy
g = runpy.run_path("sharing_7_15.py", run_name="lib")  # loads setup, sharings, step, m
setup, sharings, step, m = g["setup"], g["sharings"], g["step"], g["m"]
def from_when(a, b, cap=3000):
    soc, routes = setup(a, b, 1, 1)
    first_all_new, t = None, 0
    seen = {}
    while t < cap:
        s = sharings(soc)
        if s["same"] == 0 and s["none"] == 0:
            if first_all_new is None: first_all_new = t + 1
        else:
            first_all_new = None
        k = m.key(soc)
        if k in seen: break
        seen[k] = t
        soc = step(soc, routes); t += 1
    return first_all_new
for a, b in [(23, 128), (105, 128), (61, 64), (7, 160), (3, 5)]:
    print(a, b, "a new me at every me, other-than at 7 and 15, from the now", from_when(a, b), "| twice the sum less 1:", 2 * (a + b) - 1)
