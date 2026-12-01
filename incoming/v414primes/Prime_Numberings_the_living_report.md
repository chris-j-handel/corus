Incoming · v414primes · 1 December 2026 · the living report on prime numberings, carried by v414primes; its home Exhibit THREE Natural Numbers

# Prime Numberings

**The Most Durable Interests, Concluded From Their Priors, Past Refuting at Lean's Kernel**

*No word here has authority: a sentence is all or none, its words named from the words before it, its concluding from its priors. A line's number is its theorem's at the report's Lean exhibit, `instruments/PrimeNumberings.lean`, Lean 4.33.1 with no library, gone through by `lean` and by `leanchecker --fresh`, exit 0 at both. The chain's lines are at `instruments/TheTwoWindowsOfTheSmallPrimes.lean`, the same way.*

## Priors

| Prior | Line |
|---|--:|
| *A prime is a number from two up that equal numbers add to only as ones or as one number alone.* | 16.191 |
| *A composite is equal numbers, each two or more, adding up, a multiplying, along, as a prime opens across: adding two numbers is across and multiplying them along.* | 16.192 |
| *Primes two to fifty-nine, seventeen, add to four hundred forty, and ring of four hundred forty is primes' own surface.* | 25.347 |
| *One to fifty-nine has seventeen primes, two to fifty-nine.* | 27.360 |
| *With twenty-four primes part, nine behind, two to twenty-three, and eight ahead, twenty-nine to fifty-nine.* | 27.361 |
| *About thirty, six prime pairs are a going each way with one station, each pair adding to sixty, 7 with 53, 13 with 47, 17 with 43, 19 with 41, 23 with 37 and 29 with 31.* | 27.363 |
| *Sixteen gaps are between seventeen primes, with four values, one once, two six times, four five times and six four times, and first gap of six, twenty-three to twenty-nine, is with apex.* | 27.371 |
| *Each prime from five on is one before a multiple of six or one after it, and fifteen primes five to fifty-nine part nine one before, 5, 11, 17, 23, 29, 41, 47, 53 and 59, and six one after, 7, 13, 19, 31, 37 and 43.* | 27.372 |

| The field's prior | Its Lean theorem | Its source |
|---|---|---|
| The primes have no last one. | Mathlib, `Nat.exists_infinite_primes`; here, with no library, 1.4 | Euclid |
| All numbers from two up are one product of primes, in one way. | Mathlib, `Nat.primeFactorsList` and its one way | Euclid; Gauss, 1801 |
| A prime lies between a number and its double. | Mathlib, `Nat.exists_prime_lt_and_le_two_mul` | Chebyshev, 1852 |
| A progression whose step and start have no factor in common has primes with no last one. | Mathlib, `Nat.setOf_prime_and_eq_mod_infinite` | Dirichlet, 1837 |
| The number of primes up to x grows as x over its natural logarithm. | the PrimeNumberTheoremAnd project, Kontorovich and Tao | Hadamard; de la Vallée Poussin, 1896 |
| All the zeta function's zeros other than the negative even numbers have real part 1/2. | Mathlib's `RiemannHypothesis`, proved by a Lean library of 20 November 2026, certified on 21 November by the Lean FRO and the Mathlib Initiative | Riemann, 1859; Alpöge, 2026 |

## Nows

### Is

| Concluding | Line |
|---|--:|
| **16.191, laid at the kernel word for word, is one with the kernel's prime.** | 1.2 |
| **The primes have no last one.** | 1.4 |
| **One to fifty-nine has seventeen primes, adding to four hundred forty, nine behind twenty-four and eight ahead.** | 2.1 to 2.3 |
| **Sixty is two primes added in six ways, 7 with 53 to 29 with 31, and in no other.** | 2.4 |
| **Sixteen gaps are between the seventeen: one once, two six times, four five times and six four times, the earliest six from 23 to 29.** | 2.5 |
| **All primes from five on are one before or one after a multiple of six; to fifty-nine, nine before and six after.** | 2.6, 2.7 |
| **At small numbers the kernel goes through Landau's four:** a prime between all squares to 30's and the next; all even numbers from 4 to 200 two primes added; twins past all numbers to 100; a prime one past a square past all numbers to 20. | 3.5 |
| **Below a square, a number past one that no prime below its side goes into is a prime; one line opens Legendre's window, and two lines open Goldbach's.** | *The Two Windows*, 2.2, 4.1 and 5.1 |

### Is-not

| Concluding | Line |
|---|--:|
| **The one-line route to Legendre's window is not open at 43:** one line of all the primes up to 43 covers 89 numbers in a row, against the 86 between 43's square and 44's. | *The Two Windows*, 4.4 |
| **Pólya's conjecture is not:** up to 906,150,257, of the numbers from 1, those with an even number of prime factors, repeats included, are more than those with an odd number. | the field: Haselgrove, 1958; Tanaka, 1980 |
| **Mertens's conjecture is not:** the Mertens function is not always below the square root of its number, and no number is known at which it is not. | the field: Odlyzko and te Riele, 1985 |

### Possiblings

| Possibling | Line |
|---|--:|
| **Legendre's: a prime between a square and the next square, at all squares.** | 3.1 |
| **Goldbach's: all even numbers from four up are two primes added.** | 3.2 |
| **The twin primes': primes two apart have no last pair.** | 3.3 |
| **Landau's fourth: primes one past a square have no last one.** | 3.4 |
| **The two-line bound at all primes p, for p's square less 3: is or is not?** Its is gives Goldbach's. | *The Two Windows*, 7.3 |

## Nexts

| A living report | Its line now |
|---|---|
| *The Two Windows of the Small Primes*: Goldbach's window opening by two lines, and Legendre's closing at 43 | in the set, its Lean exhibit at the kernel |
| *The windows of the twin primes and of n² + 1*: which window a covering opens, and which it closes | next |
| *Why primes number things*: one product of primes for all numbers past one; a prime's cycle in step with a shorter cycle only at their product; secrets in two primes | next |

## 1 A prime, and the primes with no last one

| Concluding | Line |
|---|--:|
| A **prime** is a number from 2 up that no number from 2 to just below it goes into; d **goes into** n: equal numbers d add to n with nothing over. `Prime` | 1.1 |
| 16.191, laid word for word, is one with the prime. `the_prime_of_16_191_is_the_prime_here` | 1.2 |
| All numbers past one have a prime going into them. `a_prime_goes_into_every_number_past_one` | 1.3 |
| **The primes have no last one: past all numbers up to n multiplied, and 1 more, a prime goes into that number, and no number from 2 up to n goes into it.** `the_primes_have_no_last_one` | 1.4 |

## 2 Exhibit THIRTY's seventeen primes, by the kernel's going through

| Concluding | Line |
|---|--:|
| One to fifty-nine has seventeen primes, two to fifty-nine, 27.360. `at_27_360` | 2.1 |
| They add to four hundred forty, 25.347. `at_25_347` | 2.2 |
| With twenty-four they part, nine behind and eight ahead, 27.361. `at_27_361` | 2.3 |
| Sixty is two primes added in six ways, 7 with 53, 13 with 47, 17 with 43, 19 with 41, 23 with 37 and 29 with 31, and in no other, 27.363. `at_27_363` | 2.4 |
| Sixteen **gaps** are between them: one once, two six times, four five times and six four times, the earliest six from 23 to 29, 27.371. `at_27_371` | 2.5 |
| All primes from five on are one before or one after a multiple of six, 27.372. `at_27_372_at_all_primes` | 2.6 |
| **To fifty-nine, nine before, 5 to 59, and six after, 7 to 43: Exhibit THIRTY's numbered prime sentences are all at the kernel, 27.372.** `at_27_372_to_fifty_nine` | 2.7 |

## 3 The most irresolvable: Landau's four of 1912, statements alone

| Concluding | Line |
|---|--:|
| **Legendre's**: a prime between a square and the next square, at all squares. `Legendre` | 3.1 |
| **Goldbach's**: all even numbers from four up are two primes added. `Goldbach` | 3.2 |
| **The twin primes'**: primes two apart have no last pair. `TwinPrimes` | 3.3 |
| **Landau's fourth**: primes one past a square have no last one. `OnePastASquare` | 3.4 |
| **At small numbers the kernel goes through all four: a prime between all squares to 30's and the next; all even numbers from 4 to 200 two primes added; twins past all numbers to 100; a prime one past a square past all numbers to 20.** `the_four_at_small_numbers` | 3.5 |

| The field's record | Its source |
|---|---|
| All four are open in 2026. | Landau, 1912; the field's record, 1 December 2026 |
| Their best results stop at numbers of at most two primes multiplied: Chen's for Goldbach's and the twins', 1973; Chen's for Legendre's at large squares, 1975; Iwaniec's for one past a square, 1978. | the field: the sieve's parity barrier |

## 4 The Lean exhibit

| Concluding | Line |
|---|--:|
| `instruments/PrimeNumberings.lean` lays the lines of 1 to 3, gone through by `lean`, about twenty seconds, and by `leanchecker --fresh`, about ninety seconds, exit 0 at both. | 4.1 |
| 1.2, 1.4, 2.1, 2.6 and 3.5 rest on propext and Quot.sound; 2.5 on propext alone; 2.2, 2.3, 2.4 and 2.7 on none. | 4.2 |
| **No line rests on Classical.choice, and none on a compiled evaluation; a possibling is a statement alone, its proof open.** | 4.3 |

## 5 To execute

From the repository's root:

```
lean incoming/v414primes/instruments/PrimeNumberings.lean
lean incoming/v414primes/instruments/TheTwoWindowsOfTheSmallPrimes.lean
```

Lean 4.33.1 is at its GitHub release, `lean-4.33.1-linux.zip`; `lean` executes with no library.
