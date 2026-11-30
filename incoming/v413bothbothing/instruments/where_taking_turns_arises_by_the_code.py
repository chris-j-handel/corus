"""Where taking turns arises: the moments 0 to 6 from all-parity, three ways side by side, the two
ways of Exhibit ONE's code executed by the code as it is in its living file, no line altered.

  1. The cell of WhereTakingTurnsArises.lean, re-said at one parity, checked against the code's own
     1-now-existing at all its inputs: a prior + or −, and nothing, a 0, + or − arriving.
  2. The moments 0 to 6 from all-parity, ++: the right spiral step, (−Q, P); the code's two selves
     entering one and then the other, A and then B; and the code's two selves resolving together,
     by 17-next-existing, A along to B and B along to A, Exhibit THIRTY's step 47.
  3. Four other-thans from an origin, one a moment, all sixteen ways.

    python3 -I incoming/v413bothbothing/instruments/where_taking_turns_arises_by_the_code.py .

Recorded on 30 November 2026, its returned at where_taking_turns_arises_by_the_code_returned.txt:
the re-said cell is the code's at all eight inputs; the turn passes at 2 at the right spiral step and
at the code's entering one and then the other; at 3 the two part, the right spiral step's A inverting
again and the code's A passing a 0; the origin at 4 at the right spiral step, at 5 at the code's
entering, its four other-thans A, B, B, A; together, both invert and both rest, in turn, one relation.
"""
import re
import sys
from itertools import product
from pathlib import Path

S = "one sharing"
SYM = {1: "+", -1: "−"}


def the_code(root):
    page = next(Path(root).glob("Exhibit_ONE_Natural_Resolver_*.md"))
    code = re.search(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S).group(1)
    names = {}
    exec(compile(code, str(page), "exec"), names)
    return names, page.name


def cell_re_said(p, r):
    """The Lean file's cell: r is None for nothing or a 0, else a parity."""
    if r is not None:
        return (p, None) if r == p else (-p, -p)
    return (-p, -p)


def form(pa, pb):
    return SYM[pa] + SYM[pb]


if __name__ == "__main__":
    names, page = the_code(sys.argv[1] if len(sys.argv) > 1 else ".")
    one, step = names["_1_now_existing"], names["_17_next_existing"]
    print("The resolver:", page, "its python block, as it is")
    print()

    print("1. The re-said cell beside the code's 1-now-existing, at one parity")
    cell_is = True
    for p in (1, -1):
        for arriving in ("nothing", 0, 1, -1):
            possibling = [] if arriving == "nothing" else [(S, arriving)]
            passed, observing = one([(S, p)], possibling)
            code_next = dict(observing)[S]
            code_passed = dict(passed).get(S, 0) or None
            r = None if arriving in ("nothing", 0) else arriving
            said_next, said_passed = cell_re_said(p, r)
            same = (code_next, code_passed) == (said_next, said_passed)
            cell_is = cell_is and same
            shown = arriving if arriving == "nothing" else SYM.get(arriving, "0")
            print(f"   prior {SYM[p]}, arriving {shown}: next {SYM[code_next]}, passing {SYM.get(code_passed or 0, '0')} · {'is' if same else 'is-not'}")
    print()

    print("2. The moments 0 to 6 from all-parity, ++: the form, then who inverts")
    rs_forms, rs_who = [(1, 1)], []
    for _ in range(6):
        p, q = rs_forms[-1]
        n = (-q, p)
        rs_who.append(("A" if n[0] != p else "") + ("B" if n[1] != q else "") or "0")
        rs_forms.append(n)
    pri, last = {0: 1, 1: 1}, {0: [], 1: []}
    en_forms, en_who = [(1, 1)], []
    for e in range(6):
        s = e % 2
        out, obs = one([(S, pri[s])], list(last[1 - s]))
        new = dict(obs)[S]
        en_who.append(("AB"[s] if new != pri[s] else "0"))
        pri[s], last[s] = new, out
        en_forms.append((pri[0], pri[1]))
    soc = {0: ([(S, 1)], []), 1: ([(S, 1)], [])}
    tg_forms, tg_who = [(1, 1)], []
    for _ in range(6):
        nx = step(soc, {(0, 9): 1, (1, 9): 0})
        a0, b0 = dict(soc[0][0])[S], dict(soc[1][0])[S]
        a1, b1 = dict(nx[0][0])[S], dict(nx[1][0])[S]
        tg_who.append(("A" if a1 != a0 else "") + ("B" if b1 != b0 else "") or "0")
        tg_forms.append((a1, b1))
        soc = nx
    print("   moment                      " + "  ".join(f"{k:>3}" for k in range(7)))
    for title, forms, who in (
        ("the right spiral step", rs_forms, rs_who),
        ("the code, one then the other", en_forms, en_who),
        ("the code, together, step 47", tg_forms, tg_who),
    ):
        print(f"   {title:<28}" + "  ".join(f"{form(*f):>3}" for f in forms))
        print(f"   {'':<28}     " + "  ".join(f"{w:>3}" for w in who))
    print()
    ok_moments = (
        rs_who[:5] == ["A", "B", "A", "B", "A"] and rs_forms[4] == (1, 1)
        and en_who == ["A", "B", "0", "B", "A", "0"] and en_forms[5] == (1, 1)
        and tg_who == ["AB", "0", "AB", "0", "AB", "0"] and all(a == b for a, b in tg_forms)
    )

    print("3. Four other-thans from an origin, one a moment, all sixteen ways")
    def walk(seq, s=(1, 1)):
        out = [s]
        for w in seq:
            p, q = out[-1]
            out.append((-p, q) if w == "A" else (p, -q))
        return out
    kinds = {}
    for seq in product("AB", repeat=4):
        f = walk(seq)
        both = 0 < seq.count("A") < 4
        if f[4] != f[0]:
            kind = "the origin not regained"
        elif not both:
            kind = "one self alone, the other still"
        elif len(set(f[:4])) == 4:
            kind = "four forms, the alternations"
        elif f[2] == f[0]:
            kind = "a self folding on itself, the origin at 2"
        else:
            kind = "folded out and folded back, the pleats"
        kinds.setdefault(kind, []).append("".join(seq))
    for kind, seqs in kinds.items():
        print(f"   {kind}: {len(seqs)}: {' '.join(seqs)}")
    ok_ways = (
        sorted(kinds["four forms, the alternations"]) == ["ABAB", "BABA"]
        and sorted(kinds["folded out and folded back, the pleats"]) == ["ABBA", "BAAB"]
        and sorted(kinds["a self folding on itself, the origin at 2"]) == ["AABB", "BBAA"]
        and sorted(kinds["one self alone, the other still"]) == ["AAAA", "BBBB"]
    )
    print()
    print("is" if cell_is and ok_moments and ok_ways else "is-not")
