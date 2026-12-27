import sys, re
repo = sys.argv[1]
g = repo + "/gathering-value/The_Prime_and_Other-than_Numbers.md"
t = open(g, encoding='utf-8').read().split("\n")
d = ("- **An explaining** · *The drawing Neighbours exchanging beside the sheet The 441 now boxes, each statement naming a table, a row and a place, or a row and a column.* The drawing has a left table and a right table; a table has nine places, 0 to 8 from the prior side, and rows from a top row to a bottom row. The sheet has rows 0 to 440 and the columns Number, One before, One after, Two before, Two after and Its far side with 440. "
     "One: the bottom row of the left table and the bottom row of the right table have at place k the number k, the cell Number of row k, for k from 0 to 8. "
     "Two: in each bottom row place k − 1 has the cell One before of row k and place k + 1 has the cell One after of row k, for k from 1 to 7; place k − 2 has the cell Two before and place k + 2 the cell Two after, for k from 2 to 6; row 0 has the cells One before and Two before empty, as place 0 has no place on the prior side; row 8 has One after 9 and Two after 10 and row 7 has Two after 9, and a table has no place 9 or 10. "
     "Three: the top row of the left table has at place k the number 8 − k; the column Its far side with 440 has 440 − n at row n for n from 1 to 440 and 0 at row 0; with 8 for 440 the top row of the left table agrees at places 1 to 8 and parts at place 0, 8 in the table and 0 by the column. "
     "Four: each of the eight side-by-side pairs of the top row of the left table is a number n with n + 1, a One before with a One after, the One after on the prior side. "
     "Five: the side-by-side pairs that are a number n with n + 1, row by row from top row to bottom row, are 8, 4, 0, 0, 0, 0, 0, 0, 4, 8 with the left table and 0, 0, 1, 2, 4, 6, 7, 8 with the right table. "
     "Six: of the 36 pairs of numbers changing sides with the left table, 15 are one or two apart, each in a cell One before, One after, Two before or Two after; 21 are three to eight apart, in no cell of either number's row. "
     "Seven: a table of 441 places with top row 440, 439 to 0 has bottom row 0, 1 to 440 with 441 rounds, each of the 97,020 pairs of numbers changing sides once. "
     "`managing-table-v456-next/16_The_441_now_boxes.csv`; `gathering-value/drawings/The_Prime_and_Other-than_Numbers_neighbours_exchanging_each_pair_once.svg`. · v458 · most likely: The Prime and Other-than Numbers, at 4.2 One binary, other-than-the-other-ing each other")
body = d.replace("Its far side with 440", "")
found = re.findall(r"\b(it|its|they|their|them|this|these|those|i|my|you|your|we|our)\b", body, re.I)
assert not found, found
k = [n for n, l in enumerate(t) if l.startswith("- **An explaining** · *The drawing Neighbours exchanging beside the rows of the numbers, the sheet The 441 now boxes.*")]
assert len(k) == 1
t[k[0]] = t[k[0]].replace("- **An explaining** ·", "- **Prior now** ·", 1)
t.insert(k[0], d)
open(g, 'w', encoding='utf-8').write("\n".join(t))
n = repo + "/gathering-value/Natural_Naming.md"
s = open(n, encoding='utf-8').read().split("\n")
i = next(x for x, l in enumerate(s) if l.startswith("### 2.4 "))
j = next(x for x in range(i + 1, len(s)) if s[x].startswith("### ") or s[x].startswith("## "))
last = max(x for x in range(i + 1, j) if s[x].strip())
s.insert(last + 1, "- **An explaining** · **It and they: not precise enough to rigorize learning, understanding and explaining.** As said, v458, 27 Dec 08:50: \"it and they. none of this is precise enough to rigorze our learning understnading and explaining.\"· v458 · most likely: Natural Naming, at 2.4 Dissolved words, each with its saying")
open(n, 'w', encoding='utf-8').write("\n".join(s))
print("laid; no word of it, they, this or I in the statements")
