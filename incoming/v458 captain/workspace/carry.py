import sys, glob, os, re
G = "/home/claude/corus/gathering-value/"
P = "The Prime and Other-than Numbers"
plan = {  # ordinal: (gathering file it lies with, its aim)
 1: None,
 2: ("Geodesic_Improving_Method.md", "Geodesic Improving Method, at 2.9 Opening a session at a repository"),
 3: ("Natural_Illustrating.md", "Natural Illustrating, at 4.5 Co-chaining a plaza, bi-tunneling a crowd"),
 4: ("Natural_Illustrating.md", "Natural Illustrating, at Head, the whole file"),
 5: ("Geodesic_Improving_Method.md", "Geodesic Improving Method, at 2.4 Each improving deciding at do-no-harming, and a rule staying local"),
 6: ("Natural_Explaining.md", "Natural Explaining, at 1.4 Origin co-chaining each sentence, a finding at two sides, and no voice but the file's"),
 7: ("Geodesic_Improving_Method.md", "Geodesic Improving Method, at 1.6 A going on current at each closing, and no history in it"),
 8: ("Geodesic_Improving_Method.md", "Geodesic Improving Method, at 2.4 Each improving deciding at do-no-harming, and a rule staying local"),
 9: ("Natural_Explaining.md", "Natural Explaining, at 1.4 Origin co-chaining each sentence, a finding at two sides, and no voice but the file's"),
 10: ("Natural_Explaining.md", "Natural Explaining, at 3.7 Gate, and a next at its opening"),
 11: ("Geodesic_Improving_Method.md", "Geodesic Improving Method, at 2.9 Opening a session at a repository"),
 12: ("Natural_Naming.md", "Natural Naming, at 4.11 One root and its directional prefixing"),
 13: (None, P + ", at 6.3 The box of now, and its four places"),
 14: (None, P + ", at 6.3 The box of now, and its four places"),
 15: (None, P + ", at 6.3 The box of now, and its four places"),
 16: (None, P + ", at 2.3 A number a location, and one set of numbers"),
 17: (None, P + ", at 3.5 No rank among the numbers, and the opening 0, +1, −1, 2, 3, 5, 4, 6"),
 18: (None, P + ", at 6.3 The box of now, and its four places"),
 19: (None, P + ", at 6.3 The box of now, and its four places"),
 20: (None, P + ", at 6.3 The box of now, and its four places"),
 21: (None, P + ", at 2.3 A number a location, and one set of numbers"),
 22: (None, P + ", at 6.1 Seventeen names, every part of the device"),
 23: (None, P + ", at 6.2 The device on its sheet, links of 37 and 43"),
 24: (None, P + ", at 6.2 The device on its sheet, links of 37 and 43"),
 25: (None, P + ", at 4.5 The aimings in prime-length sequencings"),
 26: (None, P + ", at 3.5 No rank among the numbers, and the opening 0, +1, −1, 2, 3, 5, 4, 6"),
 27: (None, P + ", at 3.1 Two, the alternation; three parities and no more"),
 28: ("Natural_Explaining.md", "Natural Explaining, at 3.5 Clocking, laying a pace over a momentarying whose pace is its own"),
 29: (None, P + ", at 1.1 No thing, all thing, and intelligence in the between"),
 30: (None, P + ", at 5.4 The fives, a stable form of two sides"),
 31: (None, P + ", at 2.3 A number a location, and one set of numbers"),
 32: (None, P + ", at 5.2 Five from six, two changing and three not-changing"),
 33: (None, P + ", at 4.1 Loops, a reaching a same"),
 34: ("Geodesic_Improving_Method.md", "Geodesic Improving Method, at Head, the whole file, with the droplet standard"),
 35: ("Natural_Naming.md", "Natural Naming, at 2.4 Dissolved words, each with its saying"),
 36: (None, P + ", at 6.3 The box of now, and its four places"),
 37: (None, P + ", at 2.3 A number a location, and one set of numbers"),
 38: ("Geodesic_Improving_Method.md", "Geodesic Improving Method, at 4.3 A file's own sentences at its file"),
 39: (None, P + ", at 6.3 The box of now, and its four places"),
 40: (None, P + ", at 8.2 Checked by calculation, a maker beside each"),
 41: ("Natural_Naming.md", "Natural Naming, at Head, the whole file"),
 42: ("Natural_Explaining.md", "Natural Explaining, at 1.4 Origin co-chaining each sentence, a finding at two sides, and no voice but the file's"),
 43: ("Natural_Mathematics.md", "Natural Mathematics, at 2.7 One, two, four and eight, the doubling that divides"),
 44: (None, P + ", at 5.4 The fives, a stable form of two sides"),
 45: (None, P + ", at 2.3 A number a location, and one set of numbers"),
 46: ("Natural_Intelligence.md", "Natural Intelligence, at 1.2 Prior, now and next"),
 47: ("Natural_Intelligence.md", "Natural Intelligence, at 1.2 Prior, now and next"),
 48: (None, P + ", at 4.2 One binary, other-than-the-other-ing each other"),
 49: (None, P + ", at 1.4 Co-intelligencing in the between, and an aiming born"),
 50: (None, P + ", at 3.2 All-parity universal, and not in a me's now"),
 51: (None, P + ", at 3.4 The two jobs, betweening and alonging"),
 52: (None, P + ", at 6.3 The box of now, and its four places"),
 53: ("Natural_Explaining.md", "Natural Explaining, at 3.1 No cause and effect, and no birth and death"),
 54: (None, P + ", at 4.1 Loops, a reaching a same"),
}
new = [
 ("Natural_Numbers.md", "- **An explaining** · **439 and 443 are primes, and 440, 441 and 442 between them hold the primes 2, 3, 5, 7, 11, 13 and 17, each one and no other.** 440 is 2 × 2 × 2 × 5 × 11, 441 is 3 × 3 × 7 × 7 and 442 is 2 × 13 × 17. They are the highest three numbers in a row made only of primes up to 17. · v458 · most likely: Natural Numbers, at 4.3 Three hundred sixty and four hundred forty, consecutive seams"),
 ("Natural_Numbers.md", "- **An explaining** · **With 1 a prime, the seventeen primes 1, 3, 5 to 59 add to 439, a prime.** Adding them one and then the next, the adding is a prime at seventeen and at no lower count above one: at each even count it is even, and at 3, 5, 7, 9, 11, 13 and 15 it is a multiple of 3. Taken two at a time from 7, each two are one prime one after a six and one prime one before a six, as far as 43 and 47; 53 and 59 are each one before a six. · v458 · most likely: Natural Numbers, at 7.1 Seventeen primes, two to fifty-nine, and returning from sixty-one"),
 ("Natural_Numbers.md", "- **An explaining** · **Nought to 17, each number with 17 less it and with the number 8 away, are three rings of four and one ring of six.** The rings of four are 2, 10, 7, 15 and 3, 11, 6, 14 and 4, 12, 5, 13, each adding to 34. The ring of six is 0, 8, 16, 1, 9, 17, tied across at 8 with 9: two rings of four, 0, 8, 9, 17 and 1, 9, 8, 16, sharing the between of 8 and 9. · v458 · most likely: Natural Numbers, at 5.7 Each nine one nine"),
 ("Natural_Numbers.md", "- **An explaining** · **On nought to 440, each number with 440 less it, 15 pairs are a prime with a prime.** With 1 a prime they are 1 with 439, 7 with 433, 19 with 421, 31 with 409, 43 with 397, 61 with 379, 67 with 373, 73 with 367, 103 with 337, 109 with 331, 127 with 313, 157 with 283, 163 with 277, 199 with 241 and 211 with 229. 56 pairs are a prime with an other-than, 149 are an other-than with an other-than, and 220 is with itself. · v458 · most likely: Natural Numbers, at 7.4 Six prime pairs podal about thirty"),
 ("Natural_Numbers.md", "- **An explaining** · **For each two numbers the four is-or-is-nots, next, since, then, prior, give three answers and no other.** With prior all lower, next all higher, since the number and all higher, and then the number and all lower, a lower number answers 0011, the number itself 0110, and a higher number 1100. The lower and the higher are each the other inverted, and the number itself is its own mirror. Prior and next add to 440 with the number in neither; since and then add to 442 with the number in both. · v458 · most likely: Natural Numbers, at 8.2 Either but not both is parity, and pairings overlap"),
 ("Natural_Numbers.md", "- **A possible incohering** · *An even number divides whole and an odd number has a middle holding nothing* · its cohering re-saying beside it: there is no division in nature; the steps of 2 land on each even number, and an odd number has a middle holding nothing. · v458 · most likely: Natural Numbers, at 8.3 An odd number has a middle holding nothing"),
 ("Natural_Intelligence.md", "- **A possible incohering** · *A geodesic is a surface's own dividing. Each self's changing is dividing its surface.* · beside it: there is no division in nature. · v458 · most likely: Natural Intelligence, at 3.1 Geodesic, a surface's own dividing"),
 ("Natural_Explaining.md", "- **An explaining** · **Weight is a ghost accounting, and *with no weight* and *and no more* are hedges.** Set beside a pattern, each marks a reservation that holds no content. A cohering pattern is carried whole with its neighbours while it coheres with them by co-chaining. · v458 · most likely: Natural Explaining, at 3.12 A hedge in an edge's words, and the except-here seam"),
]
files = sorted(glob.glob(G + "*.md")); L = {}
for f in files:
    t = open(f, encoding='utf-8', newline='').read(); assert "\r" not in t and t.endswith("\n"), f; L[f] = t.split("\n")
def place(f, line):                     # at the back of the file's Droplets
    ls = L[G + f]; hs = [i for i, x in enumerate(ls) if x == "## Droplets"]; assert len(hs) == 1, f
    nxt = [i for i, x in enumerate(ls) if i > hs[0] and x.startswith("## ")]
    end = nxt[0] if nxt else len(ls)
    while end > hs[0] + 1 and ls[end-1].strip() == "": end -= 1
    ls.insert(end, line)
mode = sys.argv[1]
if mode == "aim":
    D = [(f, i) for f in files for i, x in enumerate(L[f]) if "v458" in x and x.startswith("- ")]
    assert len(D) == 54, len(D)
    assert "24 Dec 07:09" in L[D[1][0]][D[1][1]] and "Different has defer" in L[D[11][0]][D[11][1]] and "26 Dec 05:32" in L[D[53][0]][D[53][1]] and "26 Dec 03:40" in L[D[39][0]][D[39][1]]
    bodies = {}; out = []; gone = []
    for o, (f, i) in enumerate(D, 1):
        l = L[f][i]; k = l.rfind("most likely: "); body = l[:k]; bodies[o] = body.replace("· prior: empty ", "")
        if plan[o] is None: continue
        tgt, aim = plan[o]; old = l[k+len("most likely: "):].strip(); assert " · prior:" not in old
        n = body.replace("· prior: empty ", "") + f"most likely: {aim} · prior: {old}"
        if tgt is None or tgt == os.path.basename(f): L[f][i] = n
        else: gone.append((f, i)); out.append((tgt, n))
    for f, i in sorted(gone, key=lambda x: -x[1]): del L[f][i]
    for tgt, n in out: place(tgt, n)
    allt = {f: "\n".join(L[f]) for f in files}
    for o, b in bodies.items(): assert sum(t.count(b) for t in allt.values()) == 1, o
    assert sum(1 for f in files for x in L[f] if "v458" in x and x.startswith("- ")) == 54
    print("aimed in place:", 54 - len(gone) - 1, "| carried to its title's gathering:", len(gone), "| unchanged: 1")
elif mode == "lay":
    for tgt, n in new: place(tgt, n)
    print("laid:", len(new), "| droplets of v458 now:", sum(1 for f in files for x in L[f] if "v458" in x and x.startswith("- ")))
for f in files: open(f, 'w', encoding='utf-8', newline='').write("\n".join(L[f]))
