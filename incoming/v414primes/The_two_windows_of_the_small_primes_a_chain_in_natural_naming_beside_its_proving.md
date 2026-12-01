Incoming · v414primes · 1 December 2026 · a chain in natural naming beside its proving at Lean's kernel

# The Two Windows of the Small Primes

**Goldbach's Window Opening by Two Lines, and Legendre's Window Closing at 43**

*No word here has authority: a sentence is all or none, its words named from the words before it, and its concluding drawn from its priors. The proving beside it is `instruments/TheTwoWindowsOfTheSmallPrimes.lean`, Lean 4.33.1 with no library, gone through twice, by `lean` and by `leanchecker --fresh`, exit 0 at both.*

## Prior

- 16.191: *A prime is a number from two up that equal numbers add to only as ones or as one number alone.*
- 16.192: *A composite is equal numbers, each two or more, adding up, a multiplying, along, as a prime opens across: adding two numbers is across and multiplying them along.*

Exhibit THIRTY's steps, word for word, at its next version. Equal numbers d adding to n is d going into n with nothing over: 16.191 is laid at the kernel word for word, and 1.0 proves it one with the kernel's `Prime`.

## Now

1. **All numbers past one have a prime going into them.** 1.1
2. **Below a square, a number past one that no prime below the square's side goes into is a prime.** 2.2
3. **One line opens Legendre's window:** if no laying of one line of all the primes up to n covers 2n numbers in a row, a prime lies between n's square and the next square. 4.1
4. **At 43 the one-line route closes:** one line of all the primes up to 43 covers 89 numbers in a row, and 86 numbers lie between 43's square and 44's. 4.3 and 4.4
5. **Two lines open Goldbach's window:** with q the prime after p, and n an even number from p's square to below q's square, if no laying of one line of 2 and two lines of the other primes up to p covers p's square less 3 numbers in a row, n is two primes added. 5.1
6. **Computed beside the kernel, the two-line route is open at all primes from 3 to 31:** the longest two-line stretch is 5, 17, 29, 65, 149, 191, 257, 365, 449 and 569, below p's square less 3 at all ten. By sentence 5, all even numbers from 10 to 1,368 are two primes added by this route alone.
7. **Open, the next: is the two-line bound at all primes, or is it not?** Its is gives Goldbach's conjecture.

## Next

- The longest two-line stretch past 31, by a faster search; and the two-line bound at the small primes brought to the kernel by going through all layings.
- The two windows for the twins and for n² + 1: which window a covering can open, and which it closes.
- The durable interests of primes in the numbering of things, a chain apiece, said twice: in natural naming, and at the kernel.

## 1 The words, a word with its priors

| Word | Its saying | Its priors | At the kernel |
|---|---|---|---|
| number | 0, or the next of a number | the kernel's own | `Nat` |
| goes into | d goes into n: equal numbers d add to n, with nothing over | number, adding | `n % d = 0` |
| prime | a number from 2 up that no number from 2 to just below it goes into, 16.191 | number, goes into | `Prime` |
| square, side | n's square is n times n, and n is its side | number, multiplying | `n * n` |
| a prime's line | the numbers a set amount past the numbers the prime goes into | prime, goes into | `x % r = a r` |
| laying | a line chosen for all the primes up to a number | a prime's line | `a : Nat → Nat` |
| stretch | numbers in a row, from s to s + L less 1 | number | `s ≤ x ∧ x < s + L` |
| covers | a laying covers a stretch: all its numbers on a line of the laying | laying, stretch | the bounds below, negated |
| one-line bound at n for L | no laying of one line of all the primes up to n covers L numbers in a row | covers | `OneLineBound n L` |
| two-line bound at p for L | no laying of one line of 2 and two lines of the other primes up to p covers L numbers in a row | covers | `TwoLineBound p L` |
| two primes added | n is x and y added, x and y primes | prime, adding | `∃ x y, Prime x ∧ Prime y ∧ x + y = n` |

## 2 The chain, a sentence apiece beside its theorem

| | The sentence | Concluded from | Its theorem | It rests on |
|---|---|---|---|---|
| 1.0 | 16.191, a number from two up that equal numbers add to only as ones or as one number alone, is a prime: no number from 2 to just below it goes into it. | 16.191 | `the_prime_of_16_191_is_the_prime_here` | propext, Quot.sound |
| 1.1 | All numbers past one have a prime going into them. | prime | `a_prime_goes_into_every_number_past_one` | propext, Quot.sound |
| 2.1 | A number of two parts, both past one, has a part no more than its side. | square, side | `a_part_at_most_the_side` | propext, Quot.sound |
| 2.2 | Below a square, a number past one that no prime below the square's side goes into is a prime. | 1.1, 2.1 | `below_a_square_free_of_the_smaller_primes_is_a_prime` | propext, Quot.sound |
| 4.1 | If no laying of one line of all the primes up to n covers 2n numbers in a row, a prime lies between n's square and the next square. | 2.2 | `a_prime_between_two_squares_from_the_one_line_bound` | propext, Quot.sound |
| 4.2 | The primes up to 43 are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41 and 43, gone through one by one. | prime | `the_primes_to_43`, `the_list_is_up_to_43` | propext, Quot.sound; none |
| 4.3 | The 89 numbers from 5,646,521,354,328,798 all have a prime of 43 or less going into them, gone through one by one. | 4.2 | `a_run_of_89_at_43` | none |
| 4.4 | The one-line bound at 43 for 86 is not: the one-line route to Legendre's window closes at 43. | 4.2, 4.3 | `the_one_line_route_closes_at_43` | propext, Quot.sound |
| 5.1 | With q the prime after p, and n an even number from p's square to below q's square, the two-line bound at p for p's square less 3 gives n as two primes added. | 2.2 | `two_primes_add_to_n_from_the_two_line_bound` | propext, Quot.sound |

No theorem rests on Classical.choice, and none on a compiled evaluation: the kernel itself goes through 4.2 and 4.3, number by number.

## 3 Computed beside the kernel

L1(p) is the longest one-line stretch: the most numbers in a row one line of all the primes up to p covers, the field's Jacobsthal function at the primorial less 1. L2(p) is the longest two-line stretch: the most numbers in a row one line of 2 and two lines of the other primes up to p cover. Both are exact, by a search through all layings with nothing passed over by a guess, `instruments/longest_stretch.c` and `instruments/longest_stretch_two_lines.c`, and both are outside the kernel. A laying that covers L1(p) at 43 is gone through by plain dividing at `instruments/check_the_run_of_89_at_43.py`, and at the kernel at 4.3.

| p | L1(p) | 2p, Legendre's window | L2(p) | p's square less 3, Goldbach's window |
|--:|--:|--:|--:|--:|
| 2 | 1 | 4 | 1 | 1 |
| 3 | 3 | 6 | 5 | 6 |
| 5 | 5 | 10 | 17 | 22 |
| 7 | 9 | 14 | 29 | 46 |
| 11 | 13 | 22 | 65 | 118 |
| 13 | 21 | 26 | 149 | 166 |
| 17 | 25 | 34 | 191 | 286 |
| 19 | 33 | 38 | 257 | 358 |
| 23 | 39 | 46 | 365 | 526 |
| 29 | 45 | 58 | 449 | 838 |
| 31 | 57 | 62 | 569 | 958 |
| 37 | 65 | 74 | past nine minutes, not yet | 1,366 |
| 41 | 73 | 82 | | 1,678 |
| 43 | **89** | **86** | | 1,846 |
| 47 | 99 | 94 | | 2,206 |
| 53 | 105 | 106 | | 2,806 |
| 59 | 117 | 118 | | 3,478 |

The one-line stretch passes Legendre's window at 43 and 47, and at all primes from 61 to the field's table's end, 271; the two-line stretch is below Goldbach's window at all ten primes gone through, at 0.88 of p's square at 13 and 0.59 at 31.

## 4 Restated, and new

- **Restated:** 1.1 and 2.2 are Euclid's and Eratosthenes'. 4.1 and 5.1 are the sieve's own frame for Legendre's and Goldbach's problems, said at the kernel. The one-line values are the field's.
- **New, as found here:** the two-line stretch's values, not found in the OEIS or the literature searched on 1 December 2026; and the two windows as one finding, one closing at 43 at the kernel, and the other open at all primes gone through, its room growing.

## 5 Science's side, apart, in science's own words

- Landau's four problems of 1912, Goldbach's, the twin primes', Legendre's and n² + 1's, are all unresolved in 2026.
- Jacobsthal's function at the primorials is OEIS A048670; the one-line values here match it to 59. Ford, Green, Konyagin, Maynard and Tao (2018) prove it larger than any multiple of x for large x. Legendre's conjecture is out of reach even under the Riemann hypothesis (arXiv:2602.14340).
- The sieve frame of Goldbach's problem removes the classes 0 and N at the primes up to √N (Ford, sieve methods lecture notes, 2023); L2 is that frame's worst laying.
- Goldbach's conjecture is checked by direct search to 4 × 10^18 (Oliveira e Silva, Herzog and Pardi, 2014): the range of sentence 6 is no news, and the route is.

## 6 To execute

From the repository's root:

```
lean incoming/v414primes/instruments/TheTwoWindowsOfTheSmallPrimes.lean
gcc -O2 -o /tmp/l1 incoming/v414primes/instruments/longest_stretch.c && /tmp/l1 17
gcc -O2 -DW=16 -o /tmp/l2 incoming/v414primes/instruments/longest_stretch_two_lines.c && /tmp/l2 11
python3 -I incoming/v414primes/instruments/check_the_run_of_89_at_43.py
```

Lean 4.33.1 is at its GitHub release, `lean-4.33.1-linux.zip`, about 900 MB, unpacked with `unzip`; `lean` executes with no library. The two-line search to 31 is about nine minutes.
