import csv, sys
csv.field_size_limit(10**9)
path = sys.argv[1]
start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
end = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
maxc = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
with open(path, newline='', encoding='utf-8') as f:
    rows = list(csv.reader(f))
print(f"## {path.split('/')[-1]}: {len(rows)} rows, max cols {max(len(r) for r in rows)}")
for i, r in enumerate(rows):
    if i < start or i >= end: continue
    cells = [(j, c) for j, c in enumerate(r) if c.strip()]
    if not cells: continue
    print(f"--- row {i}")
    for j, c in cells:
        c = c.strip()
        if len(c) > maxc: c = c[:maxc] + f" …[+{len(c)-maxc} chars]"
        print(f"  [{j}] {c}")
