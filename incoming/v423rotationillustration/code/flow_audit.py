
import re, pathlib, os
import matplotlib.pyplot as _plt
import matplotlib.text as mtext
_scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"
FLOW_CONCEPTS = [("the one 0", r"only one 0|the one 0"), ("all-parity", r"all[- ]parity"), ("other-than", r"other[- ]than"), ("bi-coupling", r"bi[- ]?coupling"), ("me", r"\bme\b"), ("+1", r"\+1"),
                 ("now", r"\bnows?\b"), ("next", r"\bnexts?\b"), ("prior", r"\bpriors?\b"), ("same", r"\bsame\b"), ("living", r"\bliving\b"), ("birthing, born, conceived", r"birth|\bborn\b|conceiv"),
                 ("prime", r"\bprim"), ("single", r"\bsingles?\b"), ("twin", r"\btwins?\b"), ("odd, even", r"\bodds?\b|\bevens?\b"), ("in twos, binary", r"in twos|binary"),
                 ("the line", r"\bthe line\b"), ("ring", r"\brings?\b"), ("plane", r"\bplanes?\b"), ("link", r"\blink"), ("unit", r"\bunits?\b"), ("the six", r"\bsix\b"), ("the five", r"\bfive\b"), ("the walk", r"\bwalk"),
                 ("surface", r"surface"), ("diamond", r"diamond"), ("strip", r"\bstrips?\b"), ("edge", r"\bedges?\b"), ("crossing", r"\bcross"), ("aiming", r"\baim"), ("across", r"\bacross\b"), ("bi-moral", r"bi[- ]?moral"),
                 ("torusing", r"torus"), ("mask", r"\bmask"), ("span, seam, marker", r"\bspans?\b|\bseams?\b|\bmarkers?\b"), ("the cell", r"\bcells?\b|resolv"), ("spin axis", r"\bspin"), ("universe", r"univers"),
                 ("podalings", r"podal"), ("co-zero", r"co[- ]?zero"), ("bothbothing", r"bothboth"), ("geodesic", r"geodesic"), ("flapper, flipper", r"flapp|flipp"), ("inversioning, inverse", r"inversion|\binverse\b"), ("possibling", r"possibl(?!y)"), ("further, farther", r"further|farther"), ("no thing", r"\bno[- ]thing\b"), ("bump", r"\bbumps?\b"), ("co-sequencing", r"co[- ]?sequenc"), ("orthogonal", r"orthogonal"), ("inbounding, outbounding", r"inbound|outbound"), ("betweening", r"betweening|\bbetweens\b"), ("inside out, outside in", r"inside out|outside in"), ("spiraling", r"spiral"), ("alonging", r"alonging"), ("numbering", r"numbering"), ("direction", r"\bdirection"), ("no-parity, same-parity", r"\bno[- ]parity|same[- ]parity"), ("parallel", r"parallel"), ("the box of now", r"box of now")]
def flow_audit():
    """run the code of every sheet but sheet 6, read all their lettering, and say for each word which parts of sheet 1 and which modules use it"""
    def run(name):
        ns = {}; exec(compile((_scratch / name).read_text(encoding="utf-8"), name, "exec"), ns); return ns
    def words(ns):
        return [(t.get_position()[1], t.get_text()) for t in ns["fig"].findobj(mtext.Text) if t.get_text().strip()]
    where, last = {}, 0
    ns0 = run("sheet0_code.py")
    where["contact"] = [s for y, s in words(ns0)]
    _plt.close(ns0["fig"])
    ns1 = run("sheet_code.py")
    b1, b2 = -10.5 - ns1["DIAMOND_H"], -10.5 - ns1["DIAMOND_H"] - ns1["PARTS_H"]
    for y, s in words(ns1):
        where.setdefault("device" if y > -10.5 else "diamonds" if y > b1 else "parts list" if y > b2 else "foot strip", []).append(s)
    _plt.close(ns1["fig"])
    groups = [("sheet 0", 0, 0), ("sheet 1", 1, 4)]
    for k, name, key in ((2, "sheet2_code.py", "MODULE_Y"), (3, "sheet3_code.py", "MODULE3"), (4, "sheet4_code.py", "MODULE4"), (5, "sheet5_code.py", "MODULE5"), (7, "sheet7_code.py", "MODULE7"), (8, "sheet8_code.py", "MODULE8"), (9, "sheet9_code.py", "MODULE9"), (10, "sheet10_code.py", "MODULE10")):
        ns = run(name)
        mods = list(enumerate(ns[key], start=1)) if key == "MODULE_Y" else [(n, y) for n, y in ns[key]]
        for y, s in words(ns):
            hit = [n for n, ym in mods if ym + 1.6 >= y]
            if hit: where.setdefault(hit[-1], []).append(s)
        groups.append((f"sheet {k}", 4 + mods[0][0], 4 + mods[-1][0])); last = mods[-1][0]
        _plt.close(ns["fig"])
    cols = ["contact", "device", "diamonds", "parts list", "foot strip"] + list(range(1, last + 1))
    rows = [(lab, [i for i, c in enumerate(cols) if re.search(pat, " \n ".join(where.get(c, [])).replace("−", "-"), flags=re.I)]) for lab, pat in FLOW_CONCEPTS]
    return cols, rows, groups
