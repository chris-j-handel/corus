import json, runpy
g = runpy.run_path("geodesic.py", run_name="lib9")
colattice, found = g["colattice"], g["found"]
rows = []
for n in range(2, 169):
    if n == 2:
        rows.append([2, None, None, None, None, None, "a prime"]); continue
    line2 = "through it" if n % 2 == 0 else None
    cells = []
    for q in (3, 5, 7, 11):
        if n % 2 == 0 or q >= n or q * q > n:
            cells.append(None)
        else:
            cells.append("whole" if colattice(n, q) == n * q else "partial")
    rows.append([n, line2] + cells + ["a prime" if n in found else None])
head = [
 ["Geodesic co-latticing, the method of discovering primes, a partner's saying of 30 November. Side by side, a spiral's lone me moves one me along every two nows; together two lone mes walk the co-lattice of their places, one diagonal step every two nows, a geodesic. The walk is whole, through all their places, exactly when the two numbers have no prime in common.", None, None, None, None, None, None],
 ["Walking the numbers up from 2, a number is a prime discovered when its co-lattices with the primes discovered before it, up to its root, are all whole; the 2's line goes through all even numbers past 2. By Exhibit ONE's code, the lone mes' walks read from the code at 3 to 168. Laid by v412primes on 30 November 2026.", None, None, None, None, None, None],
 [None] * 7,
 ["The number", "The 2's line", "With 3", "With 5", "With 7", "With 11", "Discovered"],
]
payload = {"kind": "applyEdits", "base": 115, "edits": [
 {"kind": "addSheet", "name": "Geodesic co-latticing"},
 {"kind": "writeCells", "sheet": "Geodesic co-latticing", "topLeft": "A1", "rows": head + rows},
 {"kind": "formatCells", "sheet": "Geodesic co-latticing", "ranges": ["A4:G4"], "format": {"fillColor": {"kind": "rgb", "hex": "#f3f3f3"}}},
 {"kind": "formatCells", "sheet": "Geodesic co-latticing", "ranges": ["A4:G4"], "format": {"alignment": {"wrap": "wrap"}}},
 {"kind": "setCellTable", "sheet": "Geodesic co-latticing", "cellTable": {"columns": "A:G", "headerRows": "4", "footerRows": None}},
 {"kind": "setSheetSettings", "sheet": "Geodesic co-latticing", "settings": {"lastFrozenRow": 4}},
]}
json.dump(payload, open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "the_workbook_s_makers", "geodesic.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(json.dumps(payload)), sum(1 for r in rows if r[-1]), rows[:3], rows[-2:])
