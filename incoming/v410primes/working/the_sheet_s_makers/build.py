import json, csv, sys
try:
    import openpyxl
except Exception as e:
    print("openpyxl is not here:", e); sys.exit(1)
A = json.load(open("cochains_a.json")); B = json.load(open("cochains_b.json")); C = json.load(open("cochains_c.json")); D = json.load(open("cochains_d.json"))
ALL = A + B + C + D
S = json.load(open("surface.json"))
key1 = "Co-chains of 27 November 2026: the seam and the universe; the all-or-none cores of the rows of more competency possible; the interests past the 63 rows; and two-part numbers round a named number. A row is one sentence of a co-chain, with its standing and the sentences rested on."
key2 = "Laid in the table's own names. A second self's proving of the co-chains is not now-existing. A sentence in small numbers is beside a co-chain, and proves nothing past its numbers. No standing of the table is altered."
rows = [[key1, "", "", "", ""], [key2, "", "", "", ""], ["", "", "", "", ""], ["", "", "", "", ""],
        ["Row", "The co-chain of", "Sentence", "The sentence", "The standing, and the sentences rested on"]]
for c in ALL:
    for i, (t, st) in enumerate(c["sentences"], 1):
        rows.append([c["rows"], c["title"], i, t, st])
    rows.append([c["rows"], c["title"], "small numbers", c["small"], ""])
wb = openpyxl.Workbook()
ws = wb.active; ws.title = "Co-chains anew"
for r in rows: ws.append(r)
ws2 = wb.create_sheet("The surface of 27 November")
for r in S: ws2.append(r)
wb.save("v410primes_of_27_November.xlsx")
for w in ("is or is-not.", "is or is-not,", "Not laid", "not laid", "one through", "xecuted", "v410", "session", "sitting", "offered", "?"):
    n = (" ".join(str(x) for r in rows for x in r) + " " + " ".join(str(x) for r in S[:-1] for x in r)).count(w)
    if n: print("   an asking or a story word:", w, n)
with open("The_co-chains_of_v410primes_of_27_November.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f).writerows(rows)
with open("The_surface_of_the_prime_universes.csv", "w", newline="", encoding="utf-8") as f: csv.writer(f).writerows(S)
print("co-chains:", len(ALL), "; sentences:", sum(len(c["sentences"]) for c in ALL), "; sheet rows:", len(rows), "; surface rows:", len(S))
# the words of the sitting, by the lists: the rose's words and the session's own list, in the co-chains and the surface
import re
txt = " ".join(str(x) for r in rows for x in r) + " " + " ".join(str(x) for r in S[:-1] for x in r)
for w in ("stem", "leaf", "leaves", "turn", "turns", "bare", "lean", "leanest", "born", "birth", "births", "my", "reason", "twin", "twins", "loop", "again"):
    n = len(re.findall(r"\b" + w + r"\b", txt, flags=re.I))
    if n: print("  ", w, n)
print("   lean, as the curve's lean, the table's own name of row 54:", len(re.findall(r"curve's lean|the lean ", txt)))
rw = {l.strip().lower() for l in open("/home/claude/corus/kits/Living_File_Registry_TWENTY-SIX_Improving_Kit/released_words.txt", encoding="utf-8") if l.strip() and not l.startswith("#")}
found = {}
for w in re.findall(r"[A-Za-z]+", txt):
    if w.lower() in rw: found[w.lower()] = found.get(w.lower(), 0) + 1
print("released words in the two sheets:", found)
