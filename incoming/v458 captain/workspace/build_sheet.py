import csv, re, sys
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo
S = list(csv.reader(open("/home/claude/corus/managing-table-v456-next/16_The_441_now_boxes.csv", encoding='utf-8', newline='')))
Z = list(csv.reader(open("/home/claude/corus/incoming/v458 captain/zzz_The_440_rows_each_number_with_its_names.csv", encoding='utf-8', newline='')))
SH, SR = S[1], {int(r[0]): r for r in S[2:]}; ZH, ZR = Z[1], {int(r[0].replace("−", "-")): r for r in Z[2:]}
assert sorted(SR) == list(range(441))
s = lambda h: SH.index(h); z = lambda h: ZH.index(h)
F = "Arial"; body = Font(name=F, size=10); bold = Font(name=F, size=10, bold=True); head = Font(name=F, size=10, bold=True); title = Font(name=F, size=11, bold=True)
fill = PatternFill("solid", start_color="F3F3F3"); wrap = Alignment(wrap_text=True, vertical="top"); wrapc = Alignment(wrap_text=True, vertical="top", horizontal="center")
def val(x, text=False):
    x = x.strip() if isinstance(x, str) else x
    if x == "" or x is None: return None
    if not text and isinstance(x, str) and re.fullmatch(r"-?\d+", x): return int(x)
    return x
def sheet(wb, name, ttl, heads, rows, widths, text_cols=(), bold_rows=(), tname=None, freeze="B3"):
    ws = wb.create_sheet(name); ws.append([ttl]); ws["A1"].font = title; ws["A1"].alignment = Alignment(wrap_text=False, vertical="top")
    ws.append(heads)
    for c in range(1, len(heads)+1):
        k = ws.cell(2, c); k.font = head; k.fill = fill; k.alignment = wrap
    for i, row in enumerate(rows, start=3):
        for c, x in enumerate(row, start=1):
            k = ws.cell(i, c); k.value = val(x, text=(c-1) in text_cols); k.font = bold if (c == 1 or (i-3) in bold_rows and c <= 3) else body; k.alignment = wrap
            if (c-1) in text_cols: k.number_format = "@"
    for c, w in enumerate(widths, start=1): ws.column_dimensions[ws.cell(2, c).column_letter].width = w
    ws.freeze_panes = freeze
    t = Table(displayName=tname, ref=f"A2:{ws.cell(2, len(heads)).column_letter}{len(rows)+2}"); t.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=False); ws.add_table(t)
    return ws
wb = Workbook(); wb.remove(wb.active); N = range(441)
primes = {n for n in N if SR[n][s("Its form")].strip() == "prime"}
h1 = ["Number", "Odd or even, and its span", "Its form", "How many numbers' steps land here, with v458", "How many places, nought to four hundred forty, its own steps land, with v458", "Its far side with 440", "Its radius from the waist", "Its far side with 120", "The row less one, in 0s and 1s"]
sheet(wb, "Each number", "The 441 now boxes, nought to 440, a row each: each number, its form and its far sides. A showing of the living sheet with the number columns of v458, clustered for reading, 26 December.",
      h1, [[n] + [SR[n][s(h)] for h in h1[1:8]] + [ZR[n][z("The row less one, in 0s and 1s")]] for n in N], [8, 12, 12, 10, 12, 8, 8, 8, 12], text_cols=(8,), bold_rows={n for n in primes}, tname="EachNumber")
h2 = ["Number", "Two before", "One before", "One after", "Two after", "Closed with: each names the other", "Open with: one way", "Outside nought to four hundred forty"]
sheet(wb, "Either side", "Each number with its two before and its two after, and what it is closed with and open with.", h2, [[n] + [SR[n][s(h)] for h in h2[1:]] for n in N], [8, 8, 8, 8, 8, 30, 13, 11], tname="EitherSide")
h3 = ["Number", "Its name by rounds of sixteen", "Its name, in the naming", "With 1 a prime: the name with it", "With 1 a prime: its place within the name", "With 1 a prime: lower or higher than the middle of its name", "The row's word-hyphen name, the one column all universes cross to"]
sheet(wb, "Its name", "Each number with its names: by rounds of sixteen, as the living sheet has it; and with the seventeen primes laid from 2 and laid with 1 a prime, as the rows of v458 have it.",
      h3, [[n, SR[n][s(h3[1])]] + [ZR[n][z(h)] for h in h3[2:]] for n in N], [8, 24, 22, 20, 10, 12, 26], tname="ItsName")
h4 = ["Number", "how and why it is here and no other place", [h for h in SH if h.startswith("its naming cascaded")][0], "A box of its appearings"]
sheet(wb, "Here and why", "Each number, how and why it is here and no other place, and its naming cascaded with the primes.", h4, [[n] + [SR[n][s(h)] for h in h4[1:]] for n in N], [8, 46, 40, 22], tname="HereAndWhy")
num = lambda t: int(re.match(r"(\d+)-", t).group(1)) if re.match(r"(\d+)-", t) else None
by2, by1 = {}, {}
for n in N:
    a, b = num(ZR[n][z("The name with it")]), num(ZR[n][z("With 1 a prime: the name with it")])
    if a: by2.setdefault(a, []).append(n)
    if b: by1.setdefault(b, []).append(n)
h5 = ["The name", "The name's root", "Now or next", "Co or one", "The name's four-cycling", "The name's three", "The name's number less one, four binary digits", "The name's prime", "Rows with it, the primes laid from 2", "Its prime, with 1 a prime", "Rows with it, with 1 a prime"]
rows5 = []
for k in range(1, 18):
    r = ZR[by2[k][0]]; p1 = ZR[by1[k][0]][z("With 1 a prime: its place within the name")].split(" of ")[1]
    rows5.append([r[z("The name with it")]] + [r[z(h)] for h in h5[1:8]] + [f"{by2[k][0]} to {by2[k][-1]}", p1, f"{by1[k][0]} to {by1[k][-1]}" if len(by1[k]) > 1 else str(by1[k][0])])
sheet(wb, "The seventeen names", "The seventeen names, one row each, as Exhibit ONE has them, with the rows each is with.", h5, rows5, [24, 12, 7, 6, 9, 10, 9, 7, 11, 7, 11], text_cols=(6, 8, 10), tname="SeventeenNames", freeze="B3")
rel = [h for h in ZH[24:48]]; rows6 = []
for k in range(1, 18):
    r = ZR[by2[k][0]]; nm = r[z("The name with it")]
    rows6.append([nm, "Code with the name", r[z("Code with the name, as Exhibit ONE has it")]])
    for part in [x for x in r[z("Is-or-is-nots with the name, as Exhibit ONE has them")].split(" ‖ ") if x.strip()]:
        rows6.append([nm, "An is-or-is-not with the name", " · ".join(c.strip() for c in part.strip().strip("|").split("|") if c.strip())])
    for h in rel:
        if r[z(h)].strip(): rows6.append([nm, h.replace(", as Exhibit ONE has it", ""), r[z(h)]])
sheet(wb, "Each name's relations", "Each name with its code, its is-or-is-nots and its relations, a row each, as Exhibit ONE has them. Filter the first column for one name.", ["The name", "The relation", "As Exhibit ONE has it"], rows6, [24, 20, 52], text_cols=(2,), tname="NameRelations")
out = sys.argv[1]; wb.save(out)
w2 = load_workbook(out); print([(w.title, w.max_row, w.max_column) for w in w2.worksheets]); print("cells:", sum(w.max_row*w.max_column for w in w2.worksheets))
print("rows of relations:", len(rows6), "| e.g.", rows6[40]); print("seventeen names, 5 and 17:", rows5[4], rows5[16])
