Incoming · v425primeplan · 14 December 2026 · the plan of the primes from no thing: one method, its claims each as one sentence of is ending is-or-is-not, each count with its maker beside it, and a checked file under the claims

# The plan of the primes from no thing

*A session's plan, laid in its own folder. No word here has authority. Each claim is one sentence ending is-or-is-not, with this session's is beside it and the maker of each count beside the count, so a second hand executes it and finds it the same. A claim marked checked is accepted by the proof checker in `instruments/LivingPrimes.lean`; its answer is `instruments/LivingPrimes_returned.txt`. A claim marked by an instrument is executed to a bound and is not a proving.*

## 1. From no thing

- ~~**There are no steps from no thing; there is other-than directioning: no thing is 0, +1 is the direction from it, the living direction away from no parity, and −1 is the direction from this next 0 through the prior 0, next, now, prior** ( is-or-is-not? ) · is, the partner's word, re-said from this session's first sentence of steps. The counting in the checked file is the living direction counted, and no second count of numbers is owed.~~ → gathered into Natural Intelligence, its gathering file beside 2.1, by v427captain; the project's Part TWO 765 to 767 and Part THREE 3.1, by v428living-object.
- ~~**From no thing there is one direction, next, and no prior; from each other place there are two, next and one prior, the place through which it was reached** ( is-or-is-not? ) · is, checked, sentence 13 of the file, resting on no axiom.~~ → gathered into Natural Intelligence, its gathering file beside 2.1, by v427captain; the project's Part TWO 765 to 767 and Part THREE 3.1, by v428living-object.
- ~~**Wherever one stands is now, one place behind is prior, one place ahead is next** ( is-or-is-not? ) · is.~~ → gathered into Natural Intelligence, its gathering file beside 2.1, by v427captain; the project's Part TWO 765 to 767 and Part THREE 3.1, by v428living-object.
- ~~**Two is the alternation itself, odd then even then odd, and not a place on one side** ( is-or-is-not? ) · is. The loop of 2 lands on every second number; 2 is where it first lands.~~ → gathered into Natural Intelligence, its gathering file beside 2.1, by v427captain; the project's Part TWO 765 to 767 and Part THREE 3.1, by v428living-object.

## 2. Loops and the living numbers

- **A loop of a number k lands on k, 2k, 3k and on, and each loop first lands on its own number** ( is-or-is-not? ) · is. Maker: `instruments/the_loops_landing_and_the_living.py`.
- **A number from 2 on is living when no loop lands on it but the loop of 1 and its own** ( is-or-is-not? ) · is. The living numbers from 2 to 30 are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, by that maker. Their common name is the prime numbers.
- **The loops of 2 and 3 tell the living exactly as far as 24, the loops to 5 as far as 48, and the loops to 23 as far as 840, each reach one less than the next living number by itself** ( is-or-is-not? ) · is, by that maker. The first place the loops of 2, 3 and 5 leave that is not living is 49.
- **Each origin, a living number by itself, stands one more than a whole count of twenty-fours, and so does 1** ( is-or-is-not? ) · is: 1, 25, 49, 121, 169 are 0, 1, 2, 5, 7 twenty-fours and one, by that maker.

## 3. The method

- ~~**The method is: go along the numbers from 2 one next at a time; where no loop has landed, the number is living and its loop starts; where a loop has landed, go on** ( is-or-is-not? ) · is.~~ → gathered into Natural Intelligence, its gathering file beside 1.4, by v427captain; the project's Part FOUR 4.1, by v430 help prime.
- ~~**The method uses two things and nothing else, next from counting and same from logic, and a landing is a same** ( is-or-is-not? ) · is.~~ → gathered into Natural Intelligence, its gathering file beside 1.4, by v427captain; the project's Part FOUR 4.1, by v430 help prime.
- ~~**Only living numbers need a loop, since wherever the loop of a non-living number would land a living loop has landed already** ( is-or-is-not? ) · is, checked, sentence 2 of the file.~~ → gathered into Natural Intelligence, its gathering file beside 1.4, by v427captain; the project's Part FOUR 4.1, by v430 help prime.

## 4. The thirteen sentences, checked

Each is proved in `instruments/LivingPrimes.lean` under the name beside it, with nothing imported, by the checker at version 4.34.1. Living in the file is a number from 2 on that nothing goes into but 1 and itself.

| # | Sentence ( is-or-is-not? ) · is, checked | Name in the file |
|---|---|---|
| 1 | Counting is unique: a start and a next, where next does not return to the start, no two share a next and nothing is apart from what next reaches, matches the numbering place for place in one way only | `numbering_unique` |
| 2 | Every number from 2 on has a living number going into it | `living_reaches` |
| 3 | The living numbers are the one least set that does this, inside every set that does | `living_is_the_least_method`, `least_method_unique` |
| 4 | A number from 2 on is living exactly when no living p, with p by p not past it, goes into it | `living_iff_left` |
| 5 | Each number from 2 on is exactly one of two things, living or a by b with a and b from 2 on, not both and not neither | `living_or_crossing` |
| 6 | A procedure that finishes at each number, using nothing but that number, says living exactly where the number is living | `isLiving_iff` |
| 7 | Past every number there is a living number | `living_past_every_place` |
| 8 | In any sequencing with its own beside and by, each built up by next, a place is living exactly when the count arriving at it is a living number | `living_same_in_every_sequencing` |
| 9 | Whatever is true of the living numbers is true of what the method leaves, a restatement of 6 | `method_holds_all` |
| 10 | The living numbers are the only set that fits sentence 3, so no other set fits all that is true of them, a restatement of 3 | `method_is_the_only_set` |
| 11 | There is exactly one method: one set reaches every number from 2 on and lies inside every set that does | `exactly_one_method` |
| 12 | Any two procedures that say living exactly at the living numbers say the same at every number | `procedures_agree` |
| 13 | From no thing there is one direction, next, and no prior; from each other place there are two, next and one prior, the place through which it was reached | `the_two_directions` |

- **Sentences 1 and 13 rest on no axiom; sentences 6, 8, 9, 12 rest on propext and Quot.sound; the rest also on Classical.choice** ( is-or-is-not? ) · is, by `instruments/LivingPrimes_returned.txt`.
- **The file counts in the living direction from 0, and the prior direction is in it as sentence 13, direction and not a second count** ( is-or-is-not? ) · is.
- **The thirteen are simple and long established, and 9 and 10 restate 6 and 3** ( is-or-is-not? ) · is.

## 5. What can be seen for oneself

- **A number from 2 on is living exactly when its dots make no rectangle with at least two rows and two columns** ( is-or-is-not? ) · is, sentence 5 in dots.
- **Short loops are enough: to test a number only the loops of living numbers not past its root are needed** ( is-or-is-not? ) · is, sentence 4.
- **The living numbers go on: one past the place where all the loops found so far land together is living, or a living number not yet found lands on it** ( is-or-is-not? ) · is, sentence 7.
- **Everyone gets the same ones, one set and no other** ( is-or-is-not? ) · is, sentences 11 and 12.
- **The prior direction goes back through the places reached, and no mirror count of numbers is in the plan** ( is-or-is-not? ) · is, by the partner's word; this session's earlier sentence of −2, −3, −5 and −7 is withdrawn.

## 6. The betweens and the stable form

- **At each living number arriving, the spacing of the betweens is laid down that many times and the two betweens beside each landing join, and nothing else is done** ( is-or-is-not? ) · is, as far as 13: the spacing 4 2 of the ring of 6, laid five times with two joins, is 6 4 2 4 2 4 6 2, the spacing of the ring of 30; then 48, 480 and 5760 betweens for the rings of 210, 2310 and 30030. Maker: `instruments/the_spacing_of_the_betweens_laid_and_joined.py`.
- **Each between of the living holds an odd count of non-living, is two-kind, four-kind or same, and two-kind and four-kind take turns** ( is-or-is-not? ) · is to a million, by that maker, and not a proving.
- **Each thirty has eight open places, 1 7 11 13 17 19 23 29, so a thirty is one row of eight bits, and the 0 of each living ring passes through each of the eight places one time within its own count of thirties** ( is-or-is-not? ) · is for 7 to 31, by `instruments/the_eight_bits_of_each_thirty.py`.
- **Eight bits rolled by a fixed other-than step come round to same, after 255 steps for one such step, and so a fixed count of bits is a ring and not the living row** ( is-or-is-not? ) · is, by that maker.

## 7. Inversioning

- **On the ring of a living number each place other than 0 has a partner that by it comes back to 1, only 1 and −1 are their own partner, and all the places by each other leave −1** ( is-or-is-not? ) · is, to 3000, by `instruments/inversioning_on_each_ring.py`.
- **On the ring of a non-living number some place has no partner, and all the places by each other leave 0, with the ring of 4 apart, leaving 2** ( is-or-is-not? ) · is, to 3000, by that maker.

## 8. Two rings wired across

- ~~**Two rings, p across and q along, wired as one torus, are filled by the numbering one time per round of p by q exactly when p and q share nothing, and otherwise in the part p by q over the shared factor** ( is-or-is-not? ) · is, by `instruments/the_two_rings_wired_across.py`.~~ → gathered into Natural Intelligence, its gathering file beside 3.5 and 3.2, by v427captain; the project's Part FIVE 5.5 and Part SIX 6.1, by v428living-object.
- ~~**With six across and ten along the filled cells are exactly those where the two remainders agree in parity, thirty of sixty** ( is-or-is-not? ) · is, by that maker. This is the numbering's surface of sixty cells, a thing beside, and not, the torus of selves whose two sharings Exhibit ONE names 6 and 10: one name for two things, kept apart.~~ → gathered into Natural Intelligence, its gathering file beside 3.5 and 3.2, by v427captain; the project's Part FIVE 5.5 and Part SIX 6.1, by v428living-object.

## 9. The cell of two priors

- **The partner's cell, a prior of two sides with an observing, gives as next what is seen when it is one-sided and otherwise the prior turned over, in all sixteen cases, and left alone it alternates** ( is-or-is-not? ) · is, by `instruments/the_cell_of_two_priors.py`.

## 10. The walls kept standing

- **The method settles which numbers are living and says nothing of how they are spaced** ( is-or-is-not? ) · is. Whether pairs with one number between them are found past every number is open, and the method does not depend on which way it is.
- **The method generates the living numbers by going on, and the same procedure read at one number is the test; the factors of a given number are other, and not a step of this plan** ( is-or-is-not? ) · is.
- **No explaining tells every sentence about the living numbers, and this one is no exception** ( is-or-is-not? ) · is, an established limit, not in the file.
