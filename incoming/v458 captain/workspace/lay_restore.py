import sys
repo = sys.argv[1]
g = repo + "/gathering-value/The_Prime_and_Other-than_Numbers.md"
t = open(g, encoding='utf-8').read().split("\n")
said = "i did not ask to change anything about the prior illustrating and i did not ask you to copy my wording. we are rigorizing. there can not be words on this not in all of the items in the prime and other project. every one of them is only about the numbers and the method of the living numbers living toegether on surface. we need to get back to bothboth on do no harm improving one thing at a time."
dS = ("- **An explaining** · **Rigorizing: no word on the drawing but a word in all of the items of the project, each item only about the numbers and the method of the living numbers living together on surface; each improving do no harm, one thing at a time, both agreeing.** As said, v458, 26 Dec 18:32: \"" + said + "\"· with it, the drawing Neighbours exchanging, its maker and its droplet are as they were, and the copy v458 wrote over it is out of the files · v458 · most likely: The Prime and Other-than Numbers, at Head, the whole file")
dH = ("- **An explaining** · *The words in each of the eight parts of the project's document.* Of the 492 different words of its parts ONE to EIGHT, seventeen are in each part: a, and, are, at, each, from, in, is, it, its, no, of, one, step, the, two, with. In seven of the eight: all, living, next, prime and same, with on, or and to. Number is in six parts and numbers in four, neither in ONE; method is in five; prior and other-than are each in four; surface is in three. `incoming/v428living-object/The_Prime_and_Other-than_Numbers.md`. · v458 · most likely: The Prime and Other-than Numbers, at Head, the whole file")
dW = ("- **An explaining** · *The words of the drawing Neighbours exchanging, each beside the eight parts of the project's document.* In each of the eight parts: and, is, the, a, no, of, one, at, its, two, with, each, not, it. In no part: ask, asked, asks, disorder, dot, exchange, exchanges, exchanging, fewer, neighbours, order, red, shaded, thirty-six, us. Its other words are in one to seven parts: number or numbers and next in seven, round in five, prior in four, pair in two. `incoming/v428living-object/The_Prime_and_Other-than_Numbers.md`, its parts ONE to EIGHT. · v458 · most likely: The Prime and Other-than Numbers, at 4.2 One binary, other-than-the-other-ing each other")
k = [n for n, l in enumerate(t) if l.startswith("- **An illustrating** · *Neighbours exchanging, each pair once, drawn.*")]
assert len(k) == 1
t.insert(k[0] + 1, dW)
i = next(n for n, x in enumerate(t) if x.startswith("## Head"))
j = next(n for n in range(i + 1, len(t)) if t[n].startswith("### ") or t[n].startswith("## "))
last = max(n for n in range(i + 1, j) if t[n].strip())
t[last + 1:last + 1] = [dS, dH]
open(g, 'w', encoding='utf-8').write("\n".join(t))
p = repo + "/The_now_v456-next.md"
s = open(p, encoding='utf-8').read()
a = "the drawing Double double bubble bubbling of The Prime and Other-than Numbers, at 4.2, `gathering-value/drawings/The_Prime_and_Other-than_Numbers_double_double_bubble_bubbling.svg`, its labels numbers, natural names and the words of the rows of the numbers; its prior is beside it with a leading zzz."
b = "the drawing Neighbours exchanging of The Prime and Other-than Numbers, at 4.2, `gathering-value/drawings/The_Prime_and_Other-than_Numbers_neighbours_exchanging_each_pair_once.svg`, as it was drawn; each improving of it do no harm and one at a time, the partner and v458 both agreeing, its words only words of the items of the project."
assert s.count(a) == 1
open(p, 'w', encoding='utf-8').write(s.replace(a, b))
print("laid")
