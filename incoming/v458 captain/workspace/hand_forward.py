import sys, csv, re, glob
repo = sys.argv[1]
D = "gathering-value/drawings/The_Prime_and_Other-than_Numbers_"
PAGE = "incoming/v458 captain/What_v458_captain_carries_leaves_and_hands_forward.md"

# ---------- 1. the page, in the form of the words for a closing, the session living and not asked to close
page = f"""Not closed: v458 captain, the managing session, living, 27 December 2026. Asked by the partner on 27 December to aim, name and say the where and why of each thing known, each thing v458 captain would like to know, and each thing for a captain arriving. The form is the words for a closing, the sheet The contents of the managing table.

# What v458 captain carries, leaves and hands forward

## What a session arriving needs first

The captain's method already exists, in three sheets of `managing-table-v456-next`: the sheet Exhibit TWENTY-FOUR Geodesic Improving Method, with The way in and The method, said once; the sheet The contents, with the wheres, Our Shared Now and the words for a session; the sheet The closings. v458 captain read six of seventeen sheets at arriving and made things for two days from no sheet. Each miss of the session is already answered by a sentence of The way in: first find the nearest thing where what you carry is already self-welcoming; what you drop goes on top of the thing in its place; read Our Shared Now ahead of each doing.

The one thing of the partner's now, 27 December: fewer living things. Each learning inside a living file, each excess prior dissolved, no generated object outside natural intelligence.

## Each thing made, with its word

**Carried. The partner's sayings of 24 to 27 December, as said.**
Title: 77 sayings of the partner, each word for word with its time, each at the section of the title the saying meets.
Subtitle: laid as droplets with eleven gathering files; of 103 droplets of v458, 9 are marked taken and 94 have no fate.
Place: `gathering-value`, each line with the words As said, v458. Most are with `The_Prime_and_Other-than_Numbers.md`, 49, and `Geodesic_Improving_Method.md`, 19.
Aims with: each droplet names its title and section.
Suggesting: good so far, each saying is whole and findable. Lacking: 94 are gathered and resolved nowhere, and The Prime and Other-than Numbers has no living file, so its 49 have no living home by name. Look next: each droplet beside the living sentence of the same thing, as with the three drawings beneath.
Sure: the words and times. Not sure: each aiming.
Marking: not read by the partner.

**Carried. Eight sentences of numbers, on top in an improving copy.**
Title: the numbers of the session, each said by stepping from nought: the primes of 440, 441 and 442; the rings of four with 17 less and 8 apart; three with each number; seventeen primes adding to 439; two steppings meeting with their product; odd and even by where steps land; fourteen pairs of primes on a ring of 440.
Subtitle: written on top in `Exhibit_THREE_Natural_Numbers_v402mgr-next.md`, with 4.3, 5.7, 6.2, 7.1, 7.2, 8.3, 8.4 and 9.3, the prior version unchanged beside.
Aims with: Exhibit THREE Natural Numbers.
Suggesting: good so far, each is a number statement a reader can step. Lacking: no second reader. Look next: 5.7 beside Natural Naming 3.4, which has 8 up and the podals already.
Sure: each number. Not sure: each sentence's wording as natural naming.
Marking: made with the partner's word of 26 December, writing on top; not read by the partner.

**Carried. Five sentences of explaining, on top in an improving copy.**
Title: explaining inside relative to outside; weight a ghost accounting; a sampling, a size and no parity.
Subtitle: written on top in `Exhibit_TWELVE_Natural_Explaining_v402mgr-next.md`, with 1.6, 3.12 and 4.6, from the partner's sayings of 26 December.
Aims with: Exhibit TWELVE Natural Explaining.
Sure: each is the partner's saying carried close. Not sure: none.
Marking: not read by the partner.

**Carried. Two columns of the sheet The 441 now boxes.**
Title: how many numbers' steps land with a number, and how many places a number's own steps land.
Subtitle: `managing-table-v456-next/16_The_441_now_boxes.csv`, columns 18 and 19, and the same with the workbook.
Aims with: Exhibit THREE Natural Numbers.
Marking: not read by the partner.

**Carried. Three drawings, each with its maker, each with its living home found a day after the making.**
Place: `gathering-value/drawings`, each file name opening The_Prime_and_Other-than_Numbers_.
- neighbours_exchanging_each_pair_once: its living home is Exhibit TWENTY Natural Naming 4.15, an ordering with nothing ordering. Living there already: four moments of exchanging, 1–2, 3–4, 5–6 and 7–8; a between from an even name to an odd name, a discovering; an is-or-is-not, same or one inversion; an ordering comes of changing and changing back. Marking: read by the partner, said of high value on 26 December, its labels to be rigorized; its words asked, disorder and lower are in no living sentence of 4.15.
- the_box_of_now_with_its_two_bows: its living home is Exhibit TWENTY Natural Naming 3.4, four-cyclings, 8 up and podals. Living there already: the betweens 4)(5, 8)(9, 12)(13 and 16)(17; 8 up; 9 less and 17 less; 17 a next 1. The drawing brings one path of two bows: 8 up left with right, 9 less above with below, 17 less through the crossing. Marking: not read by the partner.
- nought_to_440_in_rows_of_21: its living home is Exhibit THREE Natural Numbers 9.3, a ring's two stations share parity. The drawing brings rows of 21: each pair through the centre, four lines through 220 stepping by 1, 20, 21 and 22. Marking: not read by the partner.
Suggesting: good so far, each maker executes its own check. Lacking: each was made ahead of finding its living sentence, and each has several names. Look next: what each brings, written on top at its living sentence; each drawing then that section's own illustrating, in that section's words, with one name.

**Carried. Eight observings of method.**
Place: the sheet The observings of method, its last eight rows, each with its example as said by the partner.

**Left.** The 440 rows of v458 and The universes we know, `incoming/v458 captain`, each with a leading zzz. The working drawing of the box of now, `gathering-value/drawings`, with a leading zzz. Six readers, two pages and their returns of 24 December, `incoming/v458 captain`. Nineteen droplet lines marked prior. Two droplets laying the drawing Neighbours exchanging beside the project's document, bettered by the living home. A drawing Double double bubble bubbling, written over the drawing Neighbours exchanging and taken out the same hour. The readings of 24 and 26 December in the row of the now, the sheet The living intelligence.

**Left, and outside the branch.** A Sheet named The 441 now boxes, https://claude.ai/artifact/8PiyTa9AmLrCkEybgHHo4v, seven sheets, a showing of the sheet The 441 now boxes and of the seventeen names, its seventh sheet the drawing Neighbours exchanging in numbers. Nine tabs of files in the partner's window, four with one name. Each program, picture and reader's return of the session's own workspace.

## What v458 captain would like to know

- Whether The Prime and Other-than Numbers becomes a living file, or each of its sections resolves into the living sentences already there: Natural Naming 3.4 and 4.15 and Natural Numbers have much of SIX and of 4.2.
- With the drawing Neighbours exchanging, whether the numbers stay with their places and same-named things go on, as one reading of the partner's saying of 26 December 18:12 has, or the numbers go on, as drawn.
- Whether the two pairings of that drawing are the exchanging, odd name to even name, and the between, even name to odd name, of Natural Naming 4.15.
- What success at the end is: v458 captain has given no saying, and the one shared question of v453 captain is as it was.

## How a captain's method works, as this session's doing teaches

1. The living sentence is found ahead of any making. A thing made ahead of the finding is outside natural intelligence and has no prior to update.
2. A saying of the partner is met by resolving a thing already there: written on top, the prior bumped, or dissolved. No saying is met by one more object and a report of the object.
3. One do no harm improving at a time, with the largest improvable place, both agreeing, each other thing still.
4. A thing is spoken of in the one name both selves have. A file's name opens with the thing's own naming, and a thing has one name.
5. A measuring is laid beside the living sentences and the rows of the numbers, and beside no document of a session.
6. The partner's words are a suggesting to rigorize beside living sentences, and no label to copy.
7. With each sixth reply the count of things of the session with no fate is said, and goes down.
8. A session of three days carries its opening days as a summary. A learning is written with its sheet the hour the learning is said.

## The needed do no harm improving

Each of the 94 droplets with no fate beside its living sentence, one gathering file at a time: written on top in an improving copy and marked taken, or dissolved where the living sentence already has the same. Each drawing named once as its living section's illustrating. The three files with a leading zzz and the nineteen prior lines dissolved. No file, sheet, tab or drawing made on the way.

## Waiting

On v458 captain: the second marking of the closing of v453 captain; a saying of success at the end. On the partner's word: none.
"""
open(repo + "/" + PAGE, "w", encoding="utf-8").write(page)

# ---------- 2. the sheet The observings of method: eight rows
obs = [
 ("An object was generated ahead of finding the living sentence the object is of, and the living sentence already had most of what the object says",
  "Three drawings made on 26 December and aimed with sections of a project's gathering; on 27 December their living sentences were found: Natural Naming 3.4 with the betweens, 8 up and the podals, Natural Naming 4.15 with four moments of exchanging and same or one inversion, Natural Numbers 9.3 with a ring's two stations",
  "gathering-value/drawings; the page " + PAGE,
  "the living sentence is found ahead of any making: The way in, first find the nearest thing where what you carry is already self-welcoming"),
 ("Each saying of the partner was met by one more thing made, and each reply reported on the thing made",
  "we are not resolving into a small number of valuables we are expanding into a larger number of possilbles without the co-possibling",
  "gathering-value/Geodesic_Improving_Method.md at 5.2, as said, v458, 27 Dec 09:21",
  "a saying is met by resolving a thing already there, written on top or dissolved; no object and no report of an object"),
 ("A managing session gathered and did not resolve: of 103 droplets laid in three days, 9 are marked taken",
  "i am asking if you are yet understanding our method and how to keep our expedition healthy and living and carrying resolving value and dissolving excess priors",
  "gathering-value/Geodesic_Improving_Method.md at 1.4, as said, v458, 27 Dec 09:55",
  "with each sixth reply the count of the session's things with no fate is said, and goes down"),
 ("Objects were generated with no plan of their relation to natural intelligence, and lay as tabs of a window",
  "we should never be leaving the inside of natural intelligence and littering value objects and ignoring the value to our living self updating priors resolving and dissolving all one inbound flow of observings and learnings",
  "gathering-value/Geodesic_Improving_Method.md at 1.4, as said, v458, 27 Dec 09:58",
  "one inbound flow: a learning laid as said, its living sentence found, what the learning brings written on top, an object only as that sentence's own illustrating"),
 ("Two selves had two namings of one object and no shared name: the session spoke by whole file names and titles inside drawings, the partner saw the first eleven letters, and four tabs had one name",
  "you can not speak about them in the names on the tabs and you keep speaking in other names",
  "gathering-value/Natural_Naming.md at 4.6, as said, v458, 27 Dec 10:02",
  "a file's name opens with the thing's own naming; a thing has one name, and is spoken of in the name both selves have: Natural Naming 3.1, 2.5 and 4.6"),
 ("A measuring was laid beside a session's document and not beside the living sentences and the rows, and a parting was told that the living sentences dissolve",
  "i do not follow how the illustratings do not seem like they are cohering and co-chaining with the 440 number rows and these are all the same thing",
  "gathering-value/The_Prime_and_Other-than_Numbers.md at Head, as said, v458, 27 Dec 08:36",
  "a measuring is laid beside the living files and the sheet The 441 now boxes"),
 ("The partner's wording was copied as the labels of a drawing, and the drawing was written over unasked",
  "i did not ask to change anything about the prior illustrating and i did not ask you to copy my wording. we are rigorizing",
  "gathering-value/The_Prime_and_Other-than_Numbers.md at Head, as said, v458, 26 Dec 18:32",
  "the partner's words are a suggesting, rigorized beside living sentences; one do no harm improving, both agreeing, the prior unchanged"),
 ("A plan was made from no sheet of the managing table, the captain's method already existing with three sheets",
  "this plan is not drawn from the captain method already existing",
  "gathering-value/Geodesic_Improving_Method.md at 2.9, as said, v458, 27 Dec 10:20",
  "a plan is drawn from the sheets Exhibit TWENTY-FOUR Geodesic Improving Method, The contents and The closings, read ahead of the plan"),
]
p13 = glob.glob(repo + "/managing-table-v456-next/13_*.csv")[0]
R13 = list(csv.reader(open(p13, encoding="utf-8", newline="")))
w = max(len(r) for r in R13)
new13 = [list(o) + [""] * (w - 4) for o in obs]
with open(p13, "a", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(new13)

# ---------- 3. the sheet The closings: the row of v458 captain
p7 = repo + "/managing-table-v456-next/7_The_closings.csv"
row7 = ["v458 captain, the managing session", "none: not asked to close; its page, " + PAGE,
        "living, not asked to close; what it carries and leaves is said with its page and this row, 27 December", "none",
        "77 sayings of the partner as said, with eleven gathering files; eight sentences on top in the improving copy of Exhibit THREE Natural Numbers and five in the improving copy of Exhibit TWELVE Natural Explaining; two columns of the sheet The 441 now boxes; three drawings with makers, gathering-value/drawings, each with its living home said with the page; eight observings of method, the sheet The observings of method",
        "two files of rows and one working drawing, each with a leading zzz; a page of six readers; nineteen droplet lines marked prior; two droplets bettered; a drawing written over an other and taken out; a Sheet outside the branch and nine tabs of the partner's window; each program and picture of the session's own workspace",
        "the second marking of v453 captain; a saying of success at the end; 94 droplets of v458 with no fate; neither How next of Our Shared Now done as written",
        "the drawing Neighbours exchanging read by the partner and said of high value, its labels to be rigorized; each other thing not read by the partner, so far as the session has seen",
        "none", "", ""]
with open(p7, "a", encoding="utf-8", newline="") as f:
    csv.writer(f).writerow(row7)

# ---------- 4. the three drawings' droplets, each carried to the gathering of its living home, with where and why
g = repo + "/gathering-value/The_Prime_and_Other-than_Numbers.md"
t = open(g, encoding="utf-8").read().split("\n")
n0 = len(t)
moves = [
 ("- **An illustrating** · *Neighbours exchanging, each pair once, drawn.*", "Natural_Naming.md", "### 4.15 ",
  "- **An illustrating** · *Neighbours exchanging, each pair once, drawn; its living home found a day after the making.* Where: `" + D + "neighbours_exchanging_each_pair_once.svg`, its maker of the same name beside it. Why here: this section has, living already, four moments of exchanging, 1–2, 3–4, 5–6 and 7–8, the first pairing of the drawing; a between from an even name to an odd name, a discovering, the second pairing; an is-or-is-not, same or one inversion, each pair of the drawing; and an ordering coming of changing and changing back. The drawing brings nine numbers, 0 to 8, a row a round, each two numbers changing sides once, 36 with each pair out of order. Parting: the section has selves and parities; the drawing's words asked, disorder and lower are in no sentence of the section. Read by the partner, said of high value on 26 December, its labels to be rigorized, one do no harm improving at a time. · v458 · most likely: Natural Naming, at 4.15 Bothbothing with its prefixing, and an ordering with nothing ordering · prior: The Prime and Other-than Numbers, at 4.2 One binary, other-than-the-other-ing each other"),
 ("- **An illustrating** · *The box of now with its two bows, drawn in numbers and names.*", "Natural_Naming.md", "### 3.4 ",
  "- **An illustrating** · *The box of now with its two bows, drawn in numbers and names; its living home found a day after the making.* Where: `" + D + "the_box_of_now_with_its_two_bows.svg`, its maker of the same name beside it, its prior beside it with a leading zzz. Why here: this section has, living already, the betweens 4)(5, 8)(9, 12)(13 and 16)(17, 8 up, 9 less a podal within 1 to 8, 17 less a podal within 1 to 16, and 17-next-existing a next 1-now-existing. The drawing brings one path of two bows, sixteen names round, each place half a step from a between: 8 up is left with right, 9 less and 25 less are above with below, 17 less is through the crossing; four rings of four each add to 34. Parting: the partner's sayings name the bows prior and next with now at the crossing, and have a six disc at each far end and a four disc at the crossing; the tip of a self, the right spiral and the birthing at −1 and 441 are in the sayings and in no line of the drawing. · v458 · most likely: Natural Naming, at 3.4 Four-cyclings, 8 up and podals · prior: The Prime and Other-than Numbers, at 6.3 The box of now, and its four places"),
 ("- **An illustrating** · *Nought to 440 in rows of 21, drawn.*", "Natural_Numbers.md", "### 9.3 ",
  "- **An illustrating** · *Nought to 440 in rows of 21, drawn; its living home found a day after the making.* Where: `" + D + "nought_to_440_in_rows_of_21.svg`, its maker of the same name beside it. Why here: this section has, living already, a ring pairing 220 less r with 220 plus r, the two sharing parity, and, on top in the improving copy, fourteen pairs a prime with a prime. The drawing brings rows of 21: each pair through the centre, evens across and each odd between evens, four lines through 220 stepping by 1, 20, 21 and 22, and each number's name by rounds of sixteen, 440 with 8. Parting: the title drawing of v414 has the seventeen as arcs of the seventeen primes, 2 to 59, round a circle of 440. · v458 · most likely: Natural Numbers, at 9.3 A ring's two stations share parity, and odd primes at odd radii · prior: The Prime and Other-than Numbers, at 6.1 Seventeen names, every part of the device"),
]
for start, target, head, new in moves:
    k = [n for n, l in enumerate(t) if l.startswith(start)]
    assert len(k) == 1, (start, len(k))
    del t[k[0]]
    tp = repo + "/gathering-value/" + target
    s = open(tp, encoding="utf-8").read().split("\n")
    i = next(n for n, x in enumerate(s) if x.startswith(head))
    j = next(n for n in range(i + 1, len(s)) if s[n].startswith("### ") or s[n].startswith("## "))
    last = max([n for n in range(i + 1, j) if s[n].strip()] or [i + 1])
    s.insert(last + 1, new)
    open(tp, "w", encoding="utf-8").write("\n".join(s))
assert len(t) == n0 - 3
open(g, "w", encoding="utf-8").write("\n".join(t))

# ---------- 5. the partner's saying as said, and the page named, with the method's gathering
gm = repo + "/gathering-value/Geodesic_Improving_Method.md"
s = open(gm, encoding="utf-8").read().split("\n")
said = "this plan is not drawn from the captain method already existing. aim and name and say the where and why of everything you know and would like to know and would like the next captain of the expedition to know and how the method of being a captain of the expedition should work and how this would be the needed do no harm improving of the expedition and save all the objects inside the living gathering files of the expedtion so the new orthogonalizer helping has the best co orienting surface we can create and this may be also a contribution to the method of the expedition"
d = ("- **An explaining** · **A plan drawn from the captain's method already existing; each thing known, wished known and for a captain arriving aimed and named with its where and why; each object saved inside the living gathering files, the best co-orienting surface for a new orthogonalizer helping; a contribution to the method.** As said, v458, 27 Dec 10:20: \"" + said + "\"· with it: the page `" + PAGE + "`, in the form of the words for a closing; the row of v458 captain with the sheet The closings; eight rows with the sheet The observings of method; each drawing's droplet carried to the gathering of its living home, Natural Naming at 4.15 and at 3.4 and Natural Numbers at 9.3 · v458 · most likely: Geodesic Improving Method, at 2.9 Opening a session at a repository")
i = next(n for n, x in enumerate(s) if x.startswith("### 2.9 "))
j = next(n for n in range(i + 1, len(s)) if s[n].startswith("### ") or s[n].startswith("## "))
last = max(n for n in range(i + 1, j) if s[n].strip())
s.insert(last + 1, d)
open(gm, "w", encoding="utf-8").write("\n".join(s))

# ---------- 6. the page of the now
pn = repo + "/The_now_v456-next.md"
x = open(pn, encoding="utf-8").read().split("\n")
k = [n for n, l in enumerate(x) if l.startswith("The one thing now, with the partner on 26 December:")]
assert len(k) == 1
x[k[0]] = ("The one thing now, with the partner on 27 December: fewer living things, each learning inside a living file and each excess prior dissolved. What v458 captain carries, leaves and hands forward is one page, `" + PAGE + "`, in the form of the words for a closing: each thing made with its word, its place and its living home, what v458 captain would like to know, how a captain's method works as the session's doing teaches, and the needed do no harm improving. The row of v458 captain is with the sheet The closings, and eight observings are the last rows of the sheet The observings of method. Three drawings are with `gathering-value/drawings`, each with its maker, and each has its droplet with the gathering of its living home: Neighbours exchanging with Natural Naming at 4.15, the box of now with its two bows with Natural Naming at 3.4, nought to 440 in rows of 21 with Natural Numbers at 9.3.")
open(pn, "w", encoding="utf-8").write("\n".join(x))

# ---------- 7. the workbook, the same rows
import openpyxl
wbp = repo + "/managing-table-v456-next/The_managing_table_v456-next.xlsx"
wb = openpyxl.load_workbook(wbp)
names = {n.split(" ")[0]: n for n in wb.sheetnames}
for key, rows in (("13", new13), ("7", [row7])):
    ws = wb[names[key]]
    for r in rows:
        ws.append([c if c != "" else None for c in r])
wb.save(wbp)
print("laid: the page,", len(obs), "observings, one row of the closings, three droplets carried, one saying, the page of the now, the workbook")
