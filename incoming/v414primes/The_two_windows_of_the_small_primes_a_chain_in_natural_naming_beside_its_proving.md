Incoming · v414primes · 1 December 2026 · a chain of the living report on prime numberings, in natural naming beside its proving at Lean's kernel

# The Two Windows of the Small Primes

**Goldbach's Window Opening by Two Lines, and Legendre's Window Closing at 43**

*No word here has authority: a sentence is all or none, its words named from the words before it, its concluding from its priors. Its proving is `instruments/TheTwoWindowsOfTheSmallPrimes.lean`, Lean 4.33.1 with no library, gone through by `lean` and by `leanchecker --fresh`, exit 0 at both. A line's number is its theorem's number.*

## Priors

| Prior, at Exhibit THIRTY | Line |
|---|--:|
| *A prime is a number from two up that equal numbers add to only as ones or as one number alone.* | 16.191 |
| *A composite is equal numbers, each two or more, adding up, a multiplying, along, as a prime opens across: adding two numbers is across and multiplying them along.* | 16.192 |
| *Primes two to fifty-nine, seventeen, add to four hundred forty, and ring of four hundred forty is primes' own surface.* | 25.347 |
| *One to fifty-nine has seventeen primes, two to fifty-nine.* | 27.360 |
| *Each prime from five on is one before a multiple of six or one after it, and fifteen primes five to fifty-nine part nine one before, 5, 11, 17, 23, 29, 41, 47, 53 and 59, and six one after, 7, 13, 19, 31, 37 and 43.* | 27.372 |

| Prior, at the field | Its source |
|---|---|
| The sieve of Eratosthenes: below a square, a number no prime up to the side goes into is a prime. | Eratosthenes |
| Goldbach's problem in the sieve: remove the classes 0 and N at the primes up to √N; a number past √N on neither class gives N as two primes added. | Ford, sieve methods lecture notes, 2023 |
| Jacobsthal's function at the primorials, one plus the longest stretch one class of the primes up to x covers. | OEIS A048670 |
| That longest stretch grows past all multiples of x. | Ford, Green, Konyagin, Maynard and Tao, 2018 |
| Landau's four, Goldbach's, the twin primes', Legendre's and n² + 1's, are open in 2026. | Landau, 1912; the field's record, 1 December 2026 |

## Nows

### Is

| Concluding | Line |
|---|--:|
| **16.191, laid at the kernel word for word, is one with the kernel's prime.** | 1.0 |
| **All numbers past one have a prime going into them.** | 1.1 |
| **Below a square, a number past one that no prime below the square's side goes into is a prime.** | 2.2 |
| **One line opens Legendre's window:** if no laying of one line of all the primes up to n covers 2n numbers in a row, a prime lies between n's square and the next square. | 4.1 |
| **Two lines open Goldbach's window:** with q the prime after p, and n an even number from p's square to below q's square, if no laying of one line of 2 and two lines of the other primes up to p covers p's square less 3 numbers in a row, n is two primes added. | 5.1 |
| **27.360, 25.347 and 27.372 at the kernel:** seventeen primes to 59, adding to 440; all primes from five on one before or one after a multiple of six, nine before and six after to 59. | 6.1 to 6.4 |
| **Beside the kernel, the two-line route is open at all ten primes from 3 to 31:** by 5.1, all even numbers from 10 to 1,368 are two primes added by this route alone. | 7.2 |

### Is-not

| Concluding | Line |
|---|--:|
| **The one-line route to Legendre's window is not open at 43:** one line of all the primes up to 43 covers 89 numbers in a row, gone through by the kernel number by number, and 86 numbers lie between 43's square and 44's. | 4.4 |
| **Beside the kernel, it is not open at 47, nor at any prime from 61 to 271,** and the field proves it closed at all large primes. | 7.1 |

### Possiblings

| Possibling | Line |
|---|--:|
| **The two-line bound at all primes p, for p's square less 3: is or is not?** Its is gives Goldbach's conjecture. | 7.3 |
| **The longest two-line stretch past 31, below p's square less 3 still?** | 7.4 |

## Nexts

- *The living report on prime numberings*: this chain is one of its chains.

## 1 A prime

| Concluding | Line |
|---|--:|
| A prime is a number from 2 up that no number from 2 to just below it goes into; d goes into n: equal numbers d add to n with nothing over. `Prime` | 1 |
| 16.191, word for word at the kernel, is one with `Prime`. `the_prime_of_16_191_is_the_prime_here` | 1.0 |
| All numbers past one have a prime going into them. `a_prime_goes_into_every_number_past_one` | 1.1 |

## 2 The side of a square

| Concluding | Line |
|---|--:|
| n's square is n times n, and n is its side. | 2 |
| A number of two parts, both past one, has a part no more than its side. `a_part_at_most_the_side` | 2.1 |
| Below a square, a number past one that no prime below the square's side goes into is a prime. `below_a_square_free_of_the_smaller_primes_is_a_prime` | 2.2 |

## 3 Lines, and a stretch they cover

| Concluding | Line |
|---|--:|
| A prime's line is the numbers a set amount past the numbers the prime goes into; a laying is a line chosen for all the primes up to a number. | 3 |
| A stretch is numbers in a row; a laying covers a stretch with all its numbers on a line of the laying. | 3.1 |
| The one-line bound at n for L: no laying of one line of all the primes up to n covers L numbers in a row. `OneLineBound` | 3.2 |
| The two-line bound at p for L: no laying of one line of 2 and two lines of the other primes up to p covers L numbers in a row. `TwoLineBound` | 3.3 |

## 4 Legendre's window, by one line

| Concluding | Line |
|---|--:|
| If no laying of one line of all the primes up to n covers 2n numbers in a row, a prime lies between n's square and the next square. `a_prime_between_two_squares_from_the_one_line_bound` | 4.1 |
| The primes up to 43 are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41 and 43. `the_primes_to_43`, `the_list_is_up_to_43` | 4.2 |
| The 89 numbers from 5,646,521,354,328,798 all have a prime of 43 or less going into them. `a_run_of_89_at_43` | 4.3 |
| The one-line bound at 43 for 86 is not: the one-line route to Legendre's window closes at 43. `the_one_line_route_closes_at_43` | 4.4 |

## 5 Goldbach's window, by two lines

| Concluding | Line |
|---|--:|
| With q the prime after p, and n an even number from p's square to below q's square, the two-line bound at p for p's square less 3 gives n as two primes added. `two_primes_add_to_n_from_the_two_line_bound` | 5.1 |

## 6 Exhibit THIRTY's numbered prime sentences, by the kernel's going through

| Concluding | Line |
|---|--:|
| One to fifty-nine has seventeen primes, 27.360. `at_27_360_one_to_fifty_nine_has_seventeen_primes` | 6.1 |
| The seventeen add to four hundred forty, 25.347. `at_25_347_the_seventeen_primes_add_to_four_hundred_forty` | 6.2 |
| All primes from five on are one before or one after a multiple of six, 27.372. `at_27_372_a_prime_from_five_on_is_one_from_a_multiple_of_six` | 6.3 |
| To fifty-nine, nine before, 5, 11, 17, 23, 29, 41, 47, 53 and 59, and six after, 7, 13, 19, 31, 37 and 43, 27.372. `at_27_372_nine_before_and_six_after` | 6.4 |

All lines of 1 to 6 rest on propext and Quot.sound, or on none: 4.3, 6.2 and 6.4 on none. No line rests on Classical.choice, and none on a compiled evaluation.

## 7 Computed beside the kernel

L1(p) is the longest stretch one line of all the primes up to p covers, the field's Jacobsthal function at the primorial less 1. L2(p) is the longest stretch one line of 2 and two lines of the other primes up to p cover. Both are exact, by a search through all layings, `instruments/longest_stretch.c` and `instruments/longest_stretch_two_lines.c`, outside the kernel; the stretch of 89 at 43 is gone through by plain dividing too, `instruments/check_the_run_of_89_at_43.py`.

| p | L1(p) | 2p | L2(p) | p's square less 3 |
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
| 37 | 65 | 74 | | 1,366 |
| 41 | 73 | 82 | | 1,678 |
| 43 | **89** | **86** | | 1,846 |
| 47 | 99 | 94 | | 2,206 |
| 53 | 105 | 106 | | 2,806 |
| 59 | 117 | 118 | | 3,478 |

| Concluding | Line |
|---|--:|
| L1(p) passes 2p at 43 and 47, and at all primes from 61 to 271, the field's table's end. | 7.1 |
| L2(p) is below p's square less 3 at all ten primes from 3 to 31, at 0.88 of p's square at 13 and 0.59 at 31. | 7.2 |
| L2(p) below p's square less 3 at all primes: is or is not? | 7.3 |
| L2(p) past 31: not yet gone through. | 7.4 |
| Restated: 1.1 and 2.2 are Euclid's and Eratosthenes'; 4.1 and 5.1 are the sieve's frame of Legendre's and Goldbach's problems, at the kernel; L1 is the field's. | 7.5 |
| New, as found here: L2's values, in no table of the OEIS or the literature searched on 1 December 2026; and the two windows as one finding, one closing at 43 and the other open at all primes gone through, its room growing. | 7.6 |
| Goldbach's conjecture is gone through by direct search to 4 × 10^18, Oliveira e Silva, Herzog and Pardi, 2014: the range of 7.2 is no news, and its route is. | 7.7 |

## 8 To execute

From the repository's root:

```
lean incoming/v414primes/instruments/TheTwoWindowsOfTheSmallPrimes.lean
gcc -O2 -o /tmp/l1 incoming/v414primes/instruments/longest_stretch.c && /tmp/l1 17
gcc -O2 -DW=16 -o /tmp/l2 incoming/v414primes/instruments/longest_stretch_two_lines.c && /tmp/l2 11
python3 -I incoming/v414primes/instruments/check_the_run_of_89_at_43.py
```

Lean 4.33.1 is at its GitHub release, `lean-4.33.1-linux.zip`, about 900 MB, unpacked with `unzip`; `lean` executes with no library. The two-line search to 31 is about nine minutes.
