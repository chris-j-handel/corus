import json
REP = [("2 by itself that many times", "2 by itself the same number of times"), ("One of those numbers", "One of the numbers of sentence 1"),
 ("The shares of a named universe are apart, at the sheet's end.", "The numbers over numbers of a named universe are apart, at the sheet's end."),
 ("Apart from the co-chains: shares in a named universe", "Apart from the co-chains: a number over a number, in a named universe"),
 ("The share", "The number over the number"),
 ("a share, no all-or-none sentence; the field has a co-chain along the universes added, long", "a number over a number, and no all-or-none sentence; the field has a co-chain along the universes added, long"),
 ("a share; no carrying sentence", "a number over a number; no carrying sentence"), ("a share; a co-chain in the field, long", "a number over a number; a co-chain in the field, long"),
 ("The uncrossed places over the seam's share at a stretch opening at the opener by itself 1.5, 2, 2.5 and 3 times", "The uncrossed places of a stretch over the seam's uncrossed places by the stretch's length, the stretch opening at the opener by itself 1.5, 2, 2.5 and 3 times")]
def mend(t):
    if isinstance(t, str):
        for a, b in REP: t = t.replace(a, b)
    return t
for f in ("cochains_a.json", "cochains_b.json", "cochains_c.json"):
    d = json.load(open(f))
    for c in d:
        c["small"] = mend(c["small"]); c["sentences"] = [[mend(a), mend(b)] for a, b in c["sentences"]]
    json.dump(d, open(f, "w"), ensure_ascii=False, indent=1)
S = [[mend(x) for x in r] for r in json.load(open("surface.json"))]; json.dump(S, open("surface.json", "w"), ensure_ascii=False, indent=0)
