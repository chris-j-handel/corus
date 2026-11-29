Incoming · v409mgr · 28 November 2026 · a candidate report, by a partner's aiming of 28 November: all we know of nand resolving, gathered into one file

# NAND Resolving

*Its subtitle is ahead, and its aiming is ahead, by a partner's word. This is a candidate: no living file and no gathering file is moved by it. A sentence here says one relation, in this report's words, and the page it is from is named beside it. That page has its check, executed, and the check decides, not this report. No word here has authority: a partner's, a session's, a field's or a living file's. A sentence is weighed by its executing and by its cohering with the sentences beside it, and never by whose it is.*

## Contents

1. What it is, in one minute
2. One gate, not-both
3. The fifteen lines, a resolver by nand alone
4. The lines by their natural naming
5. The one line, the leanest resolving
6. A parity is two wires
7. A me is made of nands, and a nand of mes
8. Other-than, twice, and of all others
9. A surface of resolvers
10. One and then the other, by turns
11. Four across, three along, and four bi-foldings into one
12. Numbers by nand
13. What is all or none, and what is open
14. Its aimings
15. Its pages and their checks

## 1 What it is, in one minute

- **Nand is not-both.** Of two is-or-is-nots it says is-not with both of them is, and is at all its other three ways.
- **All of the resolver is said by that one gate.** Exhibit ONE's 1-now-existing is the nand lines' cell, case with case, and Exhibit ONE's 17-next-existing is cells wired as Exhibit ONE wires its selves, moment with moment.
- **It is said at two lengths.** The fifteen lines are one me's now with many others observed. The one line is a me on a path: a moment on, a me's now is the other-than of its other's prior.
- **Its names are the living code's own, and it carries no story.**
- **It is all or none of the code, at layings gone through whole.** No execution here reaches a universal of living.
- **It is gathered at almost no place yet.** No living file says nand. Three droplets are at Natural Intelligence's gathering file of the next version and one explaining at Exhibit ONE's. No session is at the nand logic.

## 2 One gate, not-both

```python
NAND = {(False, False): True, (False, True): True, (True, False): True, (True, True): False}


def nand(a, b):
    return NAND[(a, b)]


def other_than(a):
    return nand(a, a)


def both(a, b):
    once = nand(a, b)
    return nand(once, once)


def either(a, b):
    return nand(nand(a, a), nand(b, b))
```

- **Other-than is a thing nanded with its own.** It is one nand. `incoming/v406Reiman/instruments/the_resolver_with_nand_alone.py`
- **Both is two nands, and either is three.** The three are at their least. `incoming/v406geodesic2/How_much_of_this_sessions_explaining_is_said_in_nand_now_a_measure.md`
- **A relation of two at one now is one of sixteen, and all sixteen are said by nand alone.** Their least nands are none to five. The same page.
- **An other-than of an other-than is two nands, and the thing as it was.** The same page.
- **Nand is other-than-both, and both is of two.** It is that at all four of its ways. `incoming/v406networking/The_claim_all_or_none_at_a_half-center.md`
- **The gate is said by the opening's own lines.** Other-than is named from the opening's line 4 on, and now, prior and next are its lines 1 to 11. The same page.

## 3 The fifteen lines, a resolver by nand alone

The lines as they were given on 22 November, under the gate's four of part 2. They are v406Reiman's cell; a partner's own twelve are its opening twelve, and its 13th and 14th say whether a giving and a next prior are laid.

```python
def a_cell(prior, observing):
    a_plus = a_minus = False
    for plus, minus in observing:
        a_plus = either(a_plus, plus)
        a_minus = either(a_minus, minus)
    surfacing_plus = both(a_plus, other_than(a_minus))
    surfacing_minus = both(a_minus, other_than(a_plus))
    prior_plus, prior_minus = prior
    no_prior = both(other_than(prior_plus), other_than(prior_minus))
    gives_plus = either(both(no_prior, surfacing_plus), both(prior_minus, other_than(surfacing_minus)))
    gives_minus = either(both(no_prior, surfacing_minus), both(prior_plus, other_than(surfacing_plus)))
    next_plus = either(gives_plus, both(prior_plus, surfacing_plus))
    next_minus = either(gives_minus, both(prior_minus, surfacing_minus))
    a_giving = either(other_than(no_prior), either(a_plus, a_minus))
    a_next = either(next_plus, next_minus)
    return (gives_plus, gives_minus), (next_plus, next_minus), a_giving, a_next
```

- **The lines have no is-or-is-not but nand.** No and, no or, no not, no if and no comparing is in them. `incoming/v406Reiman/The_instruments_executed.md`
- **A cell is Exhibit ONE's 1-now-existing, case with case.** A prior +, a prior − and no prior, with none to four observed of +, − and 0, are 363 cases, and all are the living code's. The same page.
- **Cells wired as Exhibit ONE wires its selves are its 17-next-existing, moment with moment.** Executed with spirals of 1 to 59 selves and with tori of 3 by 5, 5 by 7, 4 by 6 and 7 by 11. The same page.
- **Exhibit TWO's sentences of a self's resolving are, with the cell.** `incoming/v406networking/The_NAND_cell_beside_Exhibit_ONE_and_Exhibit_TWO_executed.md`
- **A cell has a fourth prior, both wires lit.** Executed: with both wires lit, its next is both wires lit. Its naming, yet to be weighed: an all-parity vault, not possibly living, with a me-parity born from it. The same page, and `incoming/v407nanding/The_now_and_same_existing_me_parity.md`
- **Wrongly wired, the lines are-not.** A cell with one wire crossed, and a cell handing on its next prior in place of what it gives, are both an is-not, executed. The same page.

## 4 The lines by their natural naming

The same fifteen lines, by the living code's own names.

```python
def now_existing(now_co_observing, now_possibling):
    next_observing_plus = next_observing_minus = False
    for now_observing_plus, now_observing_minus in now_possibling:
        next_observing_plus = either(next_observing_plus, now_observing_plus)
        next_observing_minus = either(next_observing_minus, now_observing_minus)
    next_possibling_plus = both(next_observing_plus, other_than(next_observing_minus))
    next_possibling_minus = both(next_observing_minus, other_than(next_observing_plus))
    now_co_observing_plus, now_co_observing_minus = now_co_observing
    no_now_co_observing = both(other_than(now_co_observing_plus), other_than(now_co_observing_minus))
    next_co_same_existing_plus = either(both(no_now_co_observing, next_possibling_plus),
                                        both(now_co_observing_minus, other_than(next_possibling_minus)))
    next_co_same_existing_minus = either(both(no_now_co_observing, next_possibling_minus),
                                         both(now_co_observing_plus, other_than(next_possibling_plus)))
    next_co_observing_plus = either(next_co_same_existing_plus, both(now_co_observing_plus, next_possibling_plus))
    next_co_observing_minus = either(next_co_same_existing_minus, both(now_co_observing_minus, next_possibling_minus))
    is_next_co_possibling = either(other_than(no_now_co_observing), either(next_observing_plus, next_observing_minus))
    is_next_co_observing = either(next_co_observing_plus, next_co_observing_minus)
    return ((next_co_same_existing_plus, next_co_same_existing_minus), (next_co_observing_plus, next_co_observing_minus),
            is_next_co_possibling, is_next_co_observing)
```

| As given | By its natural naming |
|---|---|
| `prior` | `now_co_observing` |
| `observing` | `now_possibling` |
| `a_plus`, `a_minus` | `next_observing_plus`, `next_observing_minus` |
| `surfacing` | `next_possibling` |
| `no_prior` | `no_now_co_observing` |
| `gives` | `next_co_same_existing` |
| `next` | `next_co_observing` |
| `a_giving` | `is_next_co_possibling` |
| `a_next` | `is_next_co_observing` |

- **The fifteen lines are 1-now-existing for one name.** `incoming/v407nanding/The_fifteen_lines_by_their_natural_naming.md`
- **No name of them is a giving, and Exhibit ONE's living code has none.** At that place the code's own name is next-co-same-existing, laid as it is in a me's next-co-possibling; and a me's next-co-possibling is its others' now-possibling. The same page.
- **The code carries no story: no docstring and no comment.** A story is a rendering at one scale, and the lines' names are the same names at all scales. The same page.
- **The cell is named now-and-same-existing-me-parity.** A me-parity with a prior has a next at all its moments, a + or a −, and never none. `incoming/v407nanding/The_now_and_same_existing_me_parity.md`
- **Now is four moments:** a me-prior, a me-now, an other-prior and an other-now. The same page.
- **With no prior, a me-parity is born with a surfacing; with no prior and none surfacing, it is none.** The same page.
- **The nand code is the fractal universe of a me-now, and of all mes:** two sayings, both executed as is, at all the cases gone through. A prior comes into the now, a next goes out of it, and the now has no parity of its own between moments. `incoming/v407nanding/The_fifteen_lines_named_now.md`

## 5 The one line, the leanest resolving

```python
NOT_BOTH = {(False, False): True, (False, True): True, (True, False): True, (True, True): False}


def now_and_same_existing_me_parity(me_now, other_prior):
    return me_now, NOT_BOTH[(other_prior, other_prior)]
```

- **A moment on, a me's prior is its now.** `incoming/v407nanding/The_leanest_resolving.md`
- **A moment on, a me's now is the other-than of its other's prior.** The other-than is one nand of a thing with its own. The same page.
- **It is one function of one line, with four names.** Its things are an is-or-is-not and a next, and no more: the measure asked of a leanest resolving, no thing more than an is-or-is-not at a next. The same page.
- **On a path of mes closing, all with priors, it is the living code's.** Executed at all moments, with one to ten mes, at all 2,046 openings. `incoming/v406geodesic2/For_v407nanding_the_lean_line_rigorized_its_is_and_its_is-not.md`
- **One me observing its own is the right spiral step:** a me's prior and its now, (x, y), are (y, −x) a moment on, and the me is as it opened with four moments. The same page, and `incoming/v407nanding/The_right_spiral_of_a_self_and_an_other.md`
- **Its is-not.** Its opening is one nand more a me, once. An end me has a line of one moment. With a none in the path it parts from the living code. The same page.
- **On a surface it is the living code's in part.** From its opening, at 8 of 16, 10 of 64 and 8 of 512 openings of tori of 2 by 2, 2 by 3 and 3 by 3. Settled, at 16 of 16, 58 of 64 and 386 of 512. The same page.
- **Open:** surfaces and newborns; and a leaner saying yet, is one or is-not.

## 6 A parity is two wires

- **A parity is two wires:** its + wire lit a +, its − wire lit a −, neither a 0, and both a 3. `incoming/v410illustrating/The_69th_drawing_a_parity_two_wires_laid_beside_the_three_it_gathers.md`
- **An other-than, wire by wire, is 3 less:** a + for a −, and a 0 for a 3. The same page.
- **0 and 3 are all-parity:** none lit and all lit, one cell. The same page, and v406geodesic2's 35th drawing.
- **Two wires carry the code's three values, and a 0 a self gives and no parity are one thing on the wires.** `incoming/v406networking/The_NAND_cell_beside_Exhibit_ONE_and_Exhibit_TWO_executed.md`
- **A name's podal, 17 less, is its four wires' other-than.** It is Exhibit ONE's own podal, at the names 1 to 16. The 69th drawing's page.
- **By their wires lit, the names:** none lit, 1; one lit, 2, 3, 5 and 9; two lit, 4, 6, 7, 10, 11 and 13; one not lit, 8, 12, 14 and 15; all lit, 16. The same page.
- **Sixteen is a seam of wires.** Its −1 is 15, 3 by 5, and its +1 is 17, sixteen and a next 1. The same page.
- **A doubling of wires is a seam with its +1 a me-parity at five:** 3, 5, 17, 257 and 65537, a field's own primes of a doubling's +1. The same page.

## 7 A me is made of nands, and a nand of mes

- **The lines are made of their own mes: two mes front to back are a nand.** It is a fractal. `incoming/v407nanding/The_value_of_v407nanding_at_its_wrap.md`, and its page of the nand podalings.
- **A me's moment is nands, and a nand is two mes.** The same pages.
- **Two mes in a row, with one more observed at the back me, are a nand: all the logic a me's lines have.** v406geodesic2's logic, its sentence 27, as that page of the nand podalings has it.
- **A me's moment is with two in and two out.** In: its prior, and what it observes of an other. Out: what it lays for an other, and its next prior. By the fifteen lines. `incoming/v410illustrating/The_67th_drawing_a_me_and_beside_it_an_other_laid_beside_the_two_it_gathers.md`
- **Observing its own prior's parity, a me lays a 0, and its prior is as it was: same-existing.** Observing the other parity, or a 0, it lays its prior's other-than, and is that next. The same page.
- **A me a coupling more prior is in a me's prior two moments later.** The same page.
- **A number is two moments with one me, and its +1 is the me one on.** By the one line, as v406geodesic2's 47th and 51st drawings lay it. `incoming/v410illustrating/The_68th_drawing_a_path_of_mes_a_row_a_moment_laid_beside_the_seven_it_gathers.md`
- **A path of eight mes closing is sixteen moments, two eights, and the 17th is a next 1.** A path's moments, whole, are twice the mes at an even path and four by the mes at an odd path, and a round of mes by the fifteen lines is the same. The same page, and the 67th's.
- **A path is two co-chains, even and odd.** The same page.

## 8 Other-than, twice, and of all others

- **On one wire, other-than-other-than is the wire.** `incoming/v406networking/Other-than-all-others_and_other-than-other-than-all-others_sequentially_as_method.md`
- **Other-than all-others is a nand of many, and a podaling is a row of mes.** `incoming/v407nanding/Other-than_all-others_and_other-than_other-thans_as_nand_podalings_of_the_fifteen_lines.md`
- **In the cell, all-others and other-than-all-others are its surfacing:** a parity surfaces alone as it is among all others. v406networking's page.
- **With two selves facing, their priors not other-than, the two go by turns:** other-than-all-others with a parity given, and then other-than-other-than-all-others with a 0 given, the prior same-existing. Living files say the two *do-no-harming and improving*. The same page.
- **With their priors other-than, it is other-than-other-than-all-others at all moments,** and never same-existing. The same page.
- **A right spiral step is one exchange and one other-than.** One step on, a self is-not-other-than its other; two steps on it is other-than its own opening; four steps on it is as it opened. `incoming/v407nanding/The_right_spiral_of_a_self_and_an_other.md`
- **A me's four, by other-than alone.** With a me and its other, its other's prior not other-than its own, the four come; with its other's prior other-than its own, a me's now is other-than its prior at all moments. A thing is told from an other by other-than alone, and the page's earlier saying by a sameness of two and by a self alone is dissolved in it. `incoming/v407nanding/Four_of_other-than_is-or-is-not.md`
- **Open:** at one moment, other-than-other-than-both is no bare both. The orthogonal between is in it, and its naming is bi-moral-co-competencing. Its is and its is-not are both laid in the page, with what the one and the other resolve. `incoming/v406networking/Bothbothing_between_alternating_nand-nandings_executed.md`

## 9 A surface of resolvers

- **A surface is cells wired as Exhibit ONE wires its selves:** what a cell gives goes on two wires to the selves its 6, 10 and 9 reach. `incoming/v406networking/A_surface_of_NAND_resolvers_begun.md`
- **An open surface lives from all its openings.** A self on it comes to a right spiral, in step with a self it observes or one right spiral step after it, and in no other way. The same page.
- **A surface opened with no me-parity is a still.** One me-parity at an open surface's corner, the others none, births them all. The same page.
- **What goes across is what a cell gives.** `incoming/v406networking/The_NAND_cell_beside_Exhibit_ONE_and_Exhibit_TWO_executed.md`

## 10 One and then the other, by turns

- **Two gates by turns, a gate a moment, go one and then the other, with both lit between.** It is a round of six moments. `incoming/v406networking/Bothbothing_between_alternating_nand-nandings_executed.md`
- **At once, no one and then the other comes.** The same page.
- **The other-than of the other alone fixes:** two such gates come to a still. The same page.
- **With Exhibit ONE's coupling, a half-center's form does not come; with the nand code's crossed wires it comes.** A half-center is two sides lit by turns, a field's observing of living. It is the sharpest test of the claim found yet, by the claim's own rule: breaking with one bi-coupling, it breaks with all. `incoming/v406networking/The_claim_all_or_none_at_a_half-center.md`

## 11 Four across, three along, and four bi-foldings into one

- **Natural Intelligence 4.7 is with four across, 2, 6, 10 and 14, and along, 9 and 17;** three along are said beside it, 1, 9 and 17. `incoming/v407nanding/The_four_cycling_cycling_of_the_nand_lines.md`
- **The lines are one me's now with many others observed across.** Their lines 2 to 6 observe the others, 2, and surface them, 14. Their lines 9 and 10 lay a next-co-possibling, 10, from 12. The same page.
- **The couplings 6 and 9 and the step to 17 are the network's, outside the lines.** The same page.
- **The sixteen names fold into four bi-foldings, the four into one, and the one into one name.** A fold is two podalings by turns, at all spans. `incoming/v407nanding/Four_bi-foldings_into_one_next_me-parity.md`
- **Open:** a move between the four bi-foldings and a me's four.

## 12 Numbers by nand

- **Two numbers are added and multiplied with nand alone in the lines.** It is numbers' own adding at all pairs of 0 to 127, and their own multiplying at all pairs of 0 to 63. `incoming/v406Reiman/The_instruments_executed.md`
- **Adding's carry is multiplying.** The same page.
- **On the surface, 2 to 1000, the cells by nand alone leave the same uncrossed numbers as the living code:** 168 primes. The same page.
- **A walk of the primes by a cell made of the lines' own mes finds them to 61.** `incoming/v407nanding/The_part_of_a_test_pared_beside_the_twelve_lines.md`
- **A sentence of whole numbers is said by nand with adding.** One of them is 203 nands a moment. `incoming/v406geodesic2/How_much_of_this_sessions_explaining_is_said_in_nand_now_a_measure.md`
- **A prime's round of four points in the right spiral's stable form, and its rounds of 24 and 60,** are executed, the one to 20,000 and the other stepped to 1,000,000. `incoming/v407nanding/A_prime_in_the_right_spirals_stable_form.md` and `incoming/v407nanding/A_prime_round_24_and_round_60.md`
- **This report's sentences of numbers are at rows of the prime table:** its resolved rows 5, 8, 9, 10, 11, 12, 20, 22, 23, 30 and 63, and its rows 13 and 53. All but rows 30 and 53 are sentences at a number's own round. `incoming/v410primes/A_number_s_own_round_parts_one_from_two_and_the_gap_of_one.md`
- **Adding's carry is multiplying carries a newborn into a named place: row 30.** The same page.
- **A number's own round parts one from two.** A newborn's open cells are one loop of multiplying; two newborns multiplied are a torus of two loops, and no cell's loop is all the open cells. The same page.

## 13 What is all or none, and what is open

**All or none, executed.**

- The gate's four, at all their ways.
- A cell beside 1-now-existing, at 363 cases.
- Societies beside 17-next-existing, at the spirals and tori named in part 3.
- The one line on a closing path with priors, to ten mes.

**Of the code alone.** The executions are all or none of the code at layings gone through whole, and of no living yet. `incoming/v406networking/The_claim_all_or_none_at_a_half-center.md`

**Open.**

1. The one line on a surface and with a newborn.
2. A leaner saying of resolving than the one line: is one, or is-not.
3. The orthogonal between at one moment, an asking of 22 November with its is and its is-not laid.
4. The half-center: a living observing the crossed wires say and Exhibit ONE's coupling does not.
5. Two of the cell's names with no line of the opening: surfacing, and what a cell gives.
6. A move between the four bi-foldings and a me's four.
7. A me's laying for an other is said two ways, not one yet. The lines as given say *gives*, and the 67th drawing a me giving a 0; the lines by their natural naming say next-co-same-existing at that place, and no name of them is a giving. A suggesting, with no authority: by the lines, what a me lays and what its other observes are one thing from two sides, a me's next-co-possibling its others' now-possibling, and no line hands a thing from one to an other. A sentence of a giving is re-said from the line it is of, and executed ahead of its laying; no word is put for an other word.
8. The pages' own words. A giving, a sameness of two and a self alone are in the pages of 22 November and dissolved in the pages after them, and a word of a thing coming a second time is in many. A page is weighed ahead of its sentence going to a gathering file.

## 14 Its aimings

- **This report's own aiming is ahead, with its subtitle,** by a partner's word of 28 November: all the value and aiming of nand resolving in one place, now, for all the sessions.
- **The nand session's seven aimings, sorted to sessions ahead at its wrap:** the nand code beside Exhibit ONE and Exhibit TWO; other-than all-others and other-than other-thans as nand podalings; the natural naming of the code; the leanest expression of resolving; collective intelligence by nand, four across and three along; natural explaining by other-than alone; and help to the explaining of the primes. `incoming/v407nanding/The_value_of_v407nanding_at_its_wrap.md`
- **Its home is Exhibit ONE's gathering file,** by the plan of 25 November and a partner's word of 28 November, with no living file of its own and no session at it.
- **At the gathering files of the next version:** three droplets at Natural Intelligence's, two at its 4.13 and one at its 2.4, and one explaining at Exhibit ONE's. A note at four gathering files more is open.
- **Working with it on 28 November:** v410illustrating's 67th drawing, by the fifteen lines, its 68th, by the one line, and its 69th, a parity as two wires. v410primes went through this report for the 30 rows of the prime table with more competency possible, and laid its page of a number's own round. No page of v408chain says nand yet.
- **Attached to the gathering into Exhibit ONE on 28 November,** by a partner's word: its notes are at Exhibit ONE's gathering file of the next version, at its head, at one self and one moment, at a spiral of selves and at the seventeen names.

## 15 Its pages and their checks

A check is executed as `python3 -I <the check> .` at the set's root, and writes nothing in the set. This report's own check, `incoming/v409mgr/instruments/nand_resolving_its_code_and_its_pages_check.py`, says its code is the pages' own, line for line, and executes, and that the pages it names are in the set: nine lines, all is.

| The page | Of | Its check's lines of is |
|---|---|---|
| `incoming/v406Reiman/instruments/the_resolver_with_nand_alone.py` | The gate's four, the cell, societies, numbers | all is |
| `incoming/v406networking/The_NAND_cell_beside_Exhibit_ONE_and_Exhibit_TWO_executed.md` | The cell beside Exhibit ONE and Exhibit TWO | 40 |
| `incoming/v406networking/A_surface_of_NAND_resolvers_begun.md` | Three surfaces of cells | 19 |
| `incoming/v406networking/Other-than-all-others_and_other-than-other-than-all-others_sequentially_as_method.md` | Other-than of all others, wire by wire | 20 |
| `incoming/v406networking/The_claim_all_or_none_at_a_half-center.md` | The claim, and a half-center | 16 |
| `incoming/v406networking/Bothbothing_between_alternating_nand-nandings_executed.md` | Two gates by turns | 11 |
| `incoming/v407nanding/The_fifteen_lines_by_their_natural_naming.md` | The lines by the living code's names | executed |
| `incoming/v407nanding/The_fifteen_lines_named_now.md` | The lines named now | 9 |
| `incoming/v407nanding/The_now_and_same_existing_me_parity.md` | The cell's name, and now as four moments | 11 |
| `incoming/v407nanding/The_leanest_resolving.md` | The one line | 5 |
| `incoming/v407nanding/The_right_spiral_of_a_self_and_an_other.md` | A right spiral step | 9 |
| `incoming/v407nanding/Other-than_all-others_and_other-than_other-thans_as_nand_podalings_of_the_fifteen_lines.md` | Nand podalings | 14 |
| `incoming/v407nanding/The_four_cycling_cycling_of_the_nand_lines.md` | Four across and three along | 8 |
| `incoming/v407nanding/Four_bi-foldings_into_one_next_me-parity.md` | Four bi-foldings into one | 8 |
| `incoming/v407nanding/Four_of_other-than_is-or-is-not.md` | A me's four by other-than | 7 |
| `incoming/v407nanding/The_value_of_v407nanding_at_its_wrap.md` | Its value and its seven aimings | a page of pages |
| `incoming/v406geodesic2/For_v407nanding_the_lean_line_rigorized_its_is_and_its_is-not.md` | The one line's is and its is-not | executed |
| `incoming/v406geodesic2/How_much_of_this_sessions_explaining_is_said_in_nand_now_a_measure.md` | Sixteen relations of two by nand | executed |
| `incoming/v410primes/A_number_s_own_round_parts_one_from_two_and_the_gap_of_one.md` | The report's sentences of numbers at the prime table's rows | executed |
| `incoming/v410illustrating/The_67th_drawing_a_me_and_beside_it_an_other_laid_beside_the_two_it_gathers.md` | A me's moment, by the fifteen lines | 7 |
| `incoming/v410illustrating/The_68th_drawing_a_path_of_mes_a_row_a_moment_laid_beside_the_seven_it_gathers.md` | A path of mes, by the one line | 7 |
| `incoming/v410illustrating/The_69th_drawing_a_parity_two_wires_laid_beside_the_three_it_gathers.md` | A parity as two wires | 9 |
