import json, runpy
ns = runpy.run_path("podal_payload.py")
notes_p, sentences, notes_b, table, hdr_g, a3, fill = ns["notes_p"], ns["sentences"], ns["notes_b"], ns["table"], ns["hdr_g"], ns["a3"], ns["fill"]
s = ns["s"]
# update 1: names and headers
u1 = {"kind": "applyEdits", "base": 106, "edits": [
 {"kind": "writeCells", "sheet": "0 to 128", "topLeft": "A3", "rows": a3},
 {"kind": "writeCells", "sheet": "0 to 128", "topLeft": "G4", "rows": hdr_g},
 {"kind": "formatCells", "sheet": "0 to 128", "ranges": ["G4:L4"], "format": fill},
 {"kind": "setCellTable", "sheet": "0 to 128", "cellTable": {"columns": "A:L", "headerRows": "4", "footerRows": None}},
 {"kind": "addSheet", "name": "Podalings"},
 {"kind": "writeCells", "sheet": "Podalings", "topLeft": "A1", "rows": notes_p},
 {"kind": "formatCells", "sheet": "Podalings", "ranges": ["A5:F5"], "format": fill},
 {"kind": "setCellTable", "sheet": "Podalings", "cellTable": {"columns": "A:F", "headerRows": "5", "footerRows": None}},
 {"kind": "setSheetSettings", "sheet": "Podalings", "settings": {"lastFrozenRow": 5}},
 {"kind": "addSheet", "name": "Podal pairs by between"},
 {"kind": "writeCells", "sheet": "Podal pairs by between", "topLeft": "A1", "rows": notes_b},
 {"kind": "formatCells", "sheet": "Podal pairs by between", "ranges": ["A4:J4"], "format": fill},
 {"kind": "setCellTable", "sheet": "Podal pairs by between", "cellTable": {"columns": "A:J", "headerRows": "4", "footerRows": None}},
 {"kind": "setSheetSettings", "sheet": "Podal pairs by between", "settings": {"lastFrozenRow": 4}},
]}
# the seam-by-seam co-chain on the surface map, values: spread, and living at seams 2, 6, 30, 210, 2310
from math import gcd
g = []
for n in range(23, 106):
    row = [abs(n - 64)]
    for M in (2, 6, 30, 210, 2310):
        row.append("living" if gcd(n, M) == 1 and gcd(128 - n, M) == 1 else None)
    g.append(row)
u2 = {"kind": "applyEdits", "base": None, "edits": [
 {"kind": "writeCells", "sheet": "0 to 128", "topLeft": "G5", "rows": g},
 {"kind": "writeCells", "sheet": "Podalings", "topLeft": "A6", "rows": sentences},
 {"kind": "formatCells", "sheet": "Podalings", "ranges": ["B6:C14", "E6:E14"], "format": {"alignment": {"wrap": "wrap"}}},
 {"kind": "setColumnWidths", "sheet": "Podalings", "columns": "B", "widthInPixels": 400},
 {"kind": "setColumnWidths", "sheet": "Podalings", "columns": "C", "widthInPixels": 220},
 {"kind": "setColumnWidths", "sheet": "Podalings", "columns": "E", "widthInPixels": 300},
 {"kind": "writeCells", "sheet": "Podal pairs by between", "topLeft": "A5", "rows": table},
]}
L = [r[5] for r in g]
print("living at 2310:", [n for n, r in zip(range(23, 106), g) if r[5]])
json.dump(u1, open("u1.json", "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(u2, open("u2.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(json.dumps(u1, ensure_ascii=False, separators=(",", ":"))), len(json.dumps(u2, ensure_ascii=False, separators=(",", ":"))))
