"""v410illustrating · this session's notes laid at the gathering files of the next version, a note a droplet.

Usage, from the repository's root:
  python3 -I incoming/v410illustrating/instruments/the_notes_laid_at_the_gathering_files_of_the_next_version.py THE_NEXT_VERSION [--lay]

THE_NEXT_VERSION is a copy of the next version, its gathering files in gathering-value. With no --lay it writes in no
file: it says a note, the gathering file it is for, and laid or not laid. With --lay it lays a note not yet laid at
the end of its gathering file's head, the whole file, as v409mgr's droplet of 28 November is laid; a note laid
already is passed over. It takes the notes from this session's own page, a part of the page a gathering file.

Do no harm: it adds a line and removes none; it writes in a gathering file alone, and in no living file. By
v409mgr's line of 28 November a session's notes are its own offer into the next version, a second hand going
through it.
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = HERE.parent / "The_notes_of_v410illustrating_for_the_gathering_files_a_note_a_droplet.md"
FILES = {1: "Natural_Illustrating", 2: "Natural_Numbers", 3: "Natural_Resolver", 4: "Co-Chaining_Logic_Registry", 5: "Living_File_Registry", 6: "Natural_Naming", 7: "Natural_Transmissioning"}

def notes():
    out, part = {n: [] for n in FILES}, None
    for l in PAGE.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"## (\d) For ", l)
        if m: part = int(m.group(1)); continue
        if l.startswith("## "): part = None
        if part and re.match(r"- \*\*(Possible exploring|Possible incohering|An explaining)\*\* · ", l) and l.rstrip().endswith("*(v410illustrating)*"): out[part].append(l.rstrip())
    return out

def main():
    root = Path(sys.argv[1]).resolve(); lay = "--lay" in sys.argv[2:]; N = notes(); laid = already = 0
    for part, name in FILES.items():
        g = root / "gathering-value" / f"{name}.md"; T = g.read_text(encoding="utf-8").split("\n")
        h = [i for i, l in enumerate(T) if l.startswith("## Head")]
        if len(h) != 1: print("no one head:", name); return 1
        new = [n for n in N[part] if n not in T]; already += len(N[part]) - len(new)
        nx = next(i for i in range(h[0] + 1, len(T) + 1) if i == len(T) or T[i].startswith("## ") or T[i].startswith("### "))
        at = nx
        while at > h[0] + 1 and not T[at - 1].strip(): at -= 1
        print(f"{name}: {len(N[part])} notes; {len(N[part]) - len(new)} laid already; {len(new)} {'laid now' if lay else 'not laid'}, at the end of its head, line {at + 1}")
        if lay and new:
            T[at:at] = new; g.write_text("\n".join(T), encoding="utf-8"); laid += len(new)
    total = sum(len(v) for v in N.values())
    print(f"\n{total} notes for {len(FILES)} gathering files; {already} laid already; {laid} laid now")
    return 0

if __name__ == "__main__": sys.exit(main())
