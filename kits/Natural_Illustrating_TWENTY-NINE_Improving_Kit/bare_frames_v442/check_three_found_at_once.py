"""The check of the drawing of Three found at once, for the bare frame at 1.2 of the storyboard.

    python3 -I check_three_found_at_once.py A_ROOT

Each answer is all or none at all. It reads Exhibit ONE Natural Resolver's table of the seventeen names for
all-parity with observing only, the project's gathering file for the three found together, and Exhibit TWENTY-NINE
Natural Illustrating's gathering file for the drawing waiting. It writes no file and decides nothing.
"""
import os, re, sys

def the_table(root):
    """Each name with its concept, its root and its three, from Exhibit ONE's own table."""
    page = open(os.path.join(root, "Exhibit_ONE_Natural_Resolver_v402mgr.md"), encoding="utf-8").read().split("\n")
    rows = {}
    for l in page:
        c = [x.strip() for x in l.split("|")[1:-1]]
        if len(c) == 6 and c[0].isdigit():
            rows[int(c[0])] = dict(name=c[1].strip("*"), concept=c[2], three=c[5].split("-"))
    return rows

def all_parity_names(root):
    """The names whose three opens with tri: all-parity, and what each is with."""
    t = the_table(root)
    return [(n, t[n]["concept"]) for n in sorted(t) if t[n]["three"][0] == "tri"]

def the_three(root):
    """The three of 1.2: no intelligence, all intelligence, and a self in the between."""
    return [("no intelligence", "a 0"),
            ("all intelligence", "all-parity with observing only"),
            ("a self in the between", "a me, a self's universal set")]

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    said = []
    def say(ok, line):
        said.append(ok); print(("is     " if ok else "is-not ") + line)
    ap = all_parity_names(root)
    say([n for n, _ in ap] == [7, 15], "all-parity is at 7 and 15 alone, by the file's own table of the seventeen names")
    say(all(c == "observing" for _, c in ap), "all-parity is with observing only, both of its names observing")
    t = the_table(root)
    say(len(t) == 17, "the table has the seventeen names, each with its concept and its three")
    g = open(os.path.join(root, "gathering-value", "The_Prime_and_Other-than_Numbers.md"), encoding="utf-8").read()
    say("no intelligence" in g and "all intelligence" in g,
        "the project's gathering file has no intelligence and all intelligence in its own words")
    say("found" in g and "none ahead" in g, "the project's gathering file has the three found with none ahead")
    i = open(os.path.join(root, "gathering-value", "Natural_Illustrating.md"), encoding="utf-8").read()
    say("A drawing of Three found at once needs to show no intelligence, all intelligence and a self in the between" in i,
        "the drawing waiting asks for no intelligence, all intelligence and a self in the between")
    say(len(the_three(root)) == 3 and len({a for a, _ in the_three(root)}) == 3,
        "the three are three things and no one of them is another")
    print()
    print(f"{sum(said)} of {len(said)} are is" if all(said) else f"{sum(said)} of {len(said)} are is, and one line is not")
