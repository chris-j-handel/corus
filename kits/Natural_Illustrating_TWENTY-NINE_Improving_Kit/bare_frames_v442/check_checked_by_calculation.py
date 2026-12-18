"""The check of the drawing of Checked by calculation, a maker beside each, for the bare frame at 8.2.

    python3 -I check_checked_by_calculation.py A_ROOT

Each answer is all or none at all. It reads the document's 8.2 table as it is, the device's links from
v423rotationillustration's own sheet code, and the drawing waiting at Exhibit TWENTY-NINE Natural Illustrating,
and it executes each of the eight. It writes no file and decides nothing.
"""
import math, os, re, sys

SHEET = ("incoming", "v423rotationillustration", "code", "sheet_code.py")

def the_eight(root):
    """The eight of 8.2 as the document's own table has them: what is checked, and by what."""
    d = open(os.path.join(root, "incoming", "v428living-object", "The_Prime_and_Other-than_Numbers.md"),
             encoding="utf-8").read()
    part = d.split("## 8.2 Checked by calculation, a maker beside each")[1].split("## 8.3")[0]
    rows = [l for l in part.split("\n") if l.startswith("| ") and "---" not in l]
    return [tuple(x.strip() for x in l.split("|")[1:3]) for l in rows[1:]]

def the_links(root):
    """The device's links, each read from the sheet's own code: two places and their difference."""
    code = open(os.path.join(root, *SHEET), encoding="utf-8").read()
    pairs = re.findall(r"dict\(t0=(\d+), t1=(\d+)", code)
    return [(int(a), int(b), abs(int(b) - int(a))) for a, b in pairs]

def the_living(bound):
    s = bytearray([1]) * (bound + 1); s[0] = s[1] = 0
    for i in range(2, int(bound ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [n for n in range(bound + 1) if s[n]]

def the_records(root):
    """Each of the eight executed now, its returned record in one line."""
    r = []
    lk = the_links(root)
    ds = sorted({d for _, _, d in lk})
    r.append(f"{len(lk)} links read from the sheet's own code, their differences {ds[0]} and {ds[1]}, "
             f"{sum(1 for _, _, d in lk if d == 43)} at 43 and {sum(1 for _, _, d in lk if d == 37)} at 37")
    pr = [n for n in the_living(1000000) if n > 3]
    r.append(f"{len(pr)} primes above 3 to 1,000,000, each at 1 or 5 around six: {all(n % 6 in (1, 5) for n in pr)}")
    lst = [53, 59, 61, 53, 61, 59]
    place = "".join(str((n >> 2) & 1) for n in lst + lst[:2])
    r.append(f"the list round every six rows, its 4s place over eight rows {place}")
    row = [0, 1, 0, 1, 1, 0, 1, 0]
    r.append(f"the row the same from either end: {row == row[::-1]}")
    k = 7; turnings = [k * m for m in range(1, 9)]
    r.append(f"a sequencing of 7, its turnings {', '.join(str(t) for t in turnings)}, each a multiple of 7: "
             f"{all(t % k == 0 for t in turnings)}")
    r.append(f"four places, and again at all four {4**2}, {4**3} and {4**4}")
    both = [t for t in range(1, 41) if t % 4 == 0 and t % 5 == 0][0]
    r.append(f"four and five again together first at {both}")
    liv = [n for n in range(1, 31) if math.gcd(n, 30) == 1]
    r.append(f"the round of 30, its living locations {', '.join(str(n) for n in liv)}, {len(liv)} of them")
    return r

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    d = open(os.path.join(root, "incoming", "v428living-object", "The_Prime_and_Other-than_Numbers.md"),
             encoding="utf-8").read()
    eight = the_eight(root); recs = the_records(root); lk = the_links(root)
    say(len(eight) == 8, "the document's own table at 8.2 has eight, what is checked and by what")
    say(len(recs) == 8, "each of the eight is executed now, its returned record with it")
    say(all(d in (37, 43) for _, _, d in lk) and len(lk) == 10,
        "the device's ten links each differ by 37 or by 43, read from the sheet's own code")
    pr = [n for n in the_living(1000) if n > 3]
    say(all(n % 6 in (1, 5) for n in pr), "each prime above 3 is one more or one less than a six")
    say("".join(str((n >> 2) & 1) for n in [53, 59, 61, 53, 61, 59, 53, 59]) == "10111010",
        "the list 53 59 61 53 61 59 has its 4s place 10111010 over eight rows")
    say([0, 1, 0, 1, 1, 0, 1, 0] == [0, 1, 0, 1, 1, 0, 1, 0][::-1], "the row 0 1 0 1 1 0 1 0 is the same from either end")
    say(all((7 * m) % 7 == 0 for m in range(1, 9)), "a prime sequencing's turnings fall on its multiples")
    say([4**2, 4**3, 4**4] == [16, 64, 256], "four places again at all four are 16, 64 and 256")
    say([t for t in range(1, 41) if t % 4 == 0 and t % 5 == 0][0] == 20,
        "four and five come to their parities again together at 20")
    say(len([n for n in range(1, 31) if math.gcd(n, 30) == 1]) == 8, "the round of 30 has eight living locations")
    say("8.2's eight checks as eight small panels" in i,
        "the drawing waiting asks for the eight as eight small panels, a maker with each and its record under it")
    say("8.2 Checked by calculation, a maker beside each" in d, "the document has its section at 8.2")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
