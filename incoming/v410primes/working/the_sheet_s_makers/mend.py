import json, re
def mend(t):
    if not isinstance(t, str): return t
    t = t.replace("A pattern taking all the places round a me-parity", "A pattern at all the places round a me-parity")
    t = t.replace("A pattern taking all places round a me-parity", "A pattern at all places round a me-parity")
    t = t.replace("takes the places 0, 2 and 1 round 3", "is at the places 0, 2 and 1 round 3").replace("takes all places round 5", "is at all places round 5")
    t = t.replace("leaves a place open", "has a place open").replace("leaves place 1 open", "has place 1 open")
    t = re.sub(r"\bRuns\b", "Stretches", t); t = re.sub(r"\bruns\b", "stretches", t)
    t = re.sub(r"\bRun\b", "Stretch", t); t = re.sub(r"\brun\b", "stretch", t)
    t = t.replace("crossed stretch is crossed stretches", "crossed stretch is crossed stretches")
    return t
for f in ("cochains_a.json", "cochains_b.json", "cochains_c.json"):
    d = json.load(open(f))
    for c in d:
        c["title"] = mend(c["title"]); c["small"] = mend(c["small"])
        c["sentences"] = [[mend(a), mend(b)] for a, b in c["sentences"]]
    json.dump(d, open(f, "w"), ensure_ascii=False, indent=1)
S = json.load(open("surface.json")); S = [[mend(x) for x in r] for r in S]; json.dump(S, open("surface.json", "w"), ensure_ascii=False, indent=0)
