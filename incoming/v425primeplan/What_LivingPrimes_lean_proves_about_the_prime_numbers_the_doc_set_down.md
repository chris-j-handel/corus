→ gathered into `gathering-value/The_Prime_and_Other-than_Numbers.md` at 8.1; the page stays whole, read as prior.

Incoming · v425primeplan · 14 December 2026 · the working document the partner opened, titled What LivingPrimes.lean proves about the prime numbers, its four tabs set down whole as they stand: the front page From no thing to the living numbers, and three exhibits

# What LivingPrimes.lean proves about the prime numbers, the doc set down

*This is one of this session's objects made outside the set, a working document with four tabs. Its contents follow, tab by tab, as they stand on 14 December 2026. The picture it shows is `illustrations/the_method_illustrated.png`; the file it describes is `instruments/LivingPrimes.lean`.*

---

## Tab 1 · Prime Numbers

*The Universal Method of Orienting Intelligence from Nothing*

*The title and subtitle the partner gave on 14 December; before them the tab was headed From no thing to the living numbers. The front page's sentences of steps and of the mirror stand as they stood; the plan re-says them as direction.*

Start with no thing and one step. From only that, some numbers turn out to be living, and one simple method finds every one of them.

### From no thing

- **No thing.** Before anything is counted there is no thing. Its mark is 0.
- **A step.** A step away from no thing is +1. A step has a direction.
- **The step back.** The same step in the opposite direction is −1. It undoes +1, and +1 undoes it.
- **On and on.** Another step in the +1 direction arrives at 2, another at 3, and so on. The other direction goes the same way: −2, −3, and on.

That is all a number is here: no thing, and steps in a direction. Wherever you stand is now. One step behind is prior, and one step ahead is next.

### Loops

Pick a number, say 2, and step along two at a time: 2, 4, 6, 8. Call this the loop of 2. Each place it comes down, it lands.

The loop of 3 lands on 3, 6, 9, 12. The loop of 1 lands everywhere. Every number has a loop, and each loop first lands on its own number.

### The living numbers

Look at 7. The loop of 2 passes over it. So do the loops of 3, 4, 5 and 6. Only two loops land on 7: the loop of 1 and its own.

Now look at 6. The loop of 2 lands on it, and so does the loop of 3.

A number from 2 on is **living** when no loop lands on it but the loop of 1 and its own. The living numbers begin 2, 3, 5, 7, 11, 13. Their usual name is the prime numbers.

### The method

1. Go along the numbers from 2, one next at a time.
2. If no loop has landed where you stand, the number is living. Start its loop.
3. If a loop has landed there, the number is not living. Go on.

Only living numbers need a loop. Wherever the loop of 6 would land, the loops of 2 and 3 have landed already.

The method uses two ideas and nothing else. **Next** takes a step. **Same** is a loop landing where you stand.

### See it

`illustrations/the_method_illustrated.png`: the numbers 0 to 30 on a line, with loops of 2, 3 and 5 landing on them and pointers labelled in the words of the sentences. The filled numbers are living. The picture with its labels is Exhibit 3.

### What you can now see for yourself

- **Living, or a rectangle.** Six dots make 2 rows of 3. Seven dots make only a single row. A number from 2 on is living exactly when its dots make no rectangle with at least two rows and at least two columns.
- **Short loops are enough.** To test 97 you need only the loops of 2, 3, 5 and 7. A rectangle of 97 dots with one side 11 or more would have its other side less than 11, since 11 rows of 11 is already 121.
- **The living numbers go on.** Take all the living numbers found so far. Somewhere all their loops land together. One step after that place none of them lands, because no loop of 2 or more lands on two numbers in a row. So that next number is living, or a living number not yet found lands on it. Either way there is another.
- **Everyone gets the same ones.** However the method is carried out, it says the same at every number. There is one set of living numbers and no other.
- **The other direction is the mirror.** The loops run both ways from no thing, so −2, −3, −5 and −7 mirror 2, 3, 5 and 7.

### Checked by a machine

The statements above about the +1 direction have been written out in a language a computer can check, step by step, and the computer accepts every step. That check is Exhibit 1. The mirror direction is next to be added to it.

### What nobody knows yet

Some living numbers stand in pairs with one number between them: 3 and 5, 5 and 7, 11 and 13, 17 and 19. Nobody knows whether such pairs are found past every number. The method finds every pair there is, and it does not say whether there is always another. More of what is known is in Exhibit 2.

### The exhibits

| Exhibit | What it is |
|---|---|
| 1 | The Lean proving: twelve sentences the checker accepts |
| 2 | The living requirings: known things about the primes, sorted into the one requiring and what follows |
| 3 | The method illustrated in one picture, with pointers labelled in the words of the sentences |

### How this stays cohering

No new discovery can break the method. What a new discovery changes is the list of known things, not the method.

When a known thing surfaces:

1. It is sorted in Exhibit 2 as a form of the one requiring, or as something that follows.
2. A form of the requiring enters Exhibit 1 only when the checker accepts it.
3. Each line in the exhibits carries one of three marks: checked in the file, established and not yet in the file, or open.

### Choices to settle together

- [x] Title and subtitle, given: Prime Numbers; The Universal Method of Orienting Intelligence from Nothing.
- [x] Direction in the checked file, sentence 13, by the partner's word: no steps from no thing, +1 the living direction and −1 the direction back through the prior 0.
- [ ] Say "living" throughout, with "prime" given once as the usual name, as this page now does?
- [ ] The file counts 2 as living. Keep it so, or state 2 apart as the alternation of odd and even?
- [ ] What to add to the file next: forms 5 to 12 of the requiring, the spacing step, or the sixteen cases of the cell?
- [ ] Format.

---

## Tab 2 · Exhibit 1: The Lean proving

Thirteen sentences about the prime numbers are proved in the file LivingPrimes.lean. The Lean checker accepts the whole file with no errors, no warnings and no placeholders.

### The twelve sentences

Each sentence is proved in the file under the name beside it.

| # | Sentence | Known as | Theorem in the file |
|---|---|---|---|
| 1 | Counting is unique. Anything that goes from a start by next, where next does not return to the start, no two places share a next, and nothing lies outside what next reaches, matches the natural numbers place for place, in one way only. | uniqueness of the natural numbers | `numbering_unique` |
| 2 | Every number from 2 on has a prime going into it. | existence of a prime divisor | `living_reaches` |
| 3 | The primes are the one least set that does this. Any set of numbers that has, for each number from 2 on, a member from 2 on going into it, contains every prime. Only the primes both do this and lie inside every such set. | follows from 2 and the definition of prime | `living_is_the_least_method`, `least_method_unique` |
| 4 | A number from 2 on is prime exactly when no prime p, with p by p not past it, goes into it. | trial division up to the square root | `living_iff_left` |
| 5 | Each number from 2 on is exactly one of two things: a prime, or a by b for two numbers a and b from 2 on. It is not both and not neither. | prime or composite | `living_or_crossing` |
| 6 | A procedure that finishes at each number, using nothing but that number, says "prime" exactly when the number is prime. | primality is decidable | `isLiving_iff` |
| 7 | Past every number there is a prime. | infinitude of the primes | `living_past_every_place` |
| 8 | The primes are the same wherever counting is done. In any system that counts and has its own beside and by, each built up by next, a place is prime exactly when the count that arrives at it is a prime number. | primality is kept by every matching of counting systems | `living_same_in_every_sequencing` |
| 9 | The method gives exactly the primes, so any fact about the primes is a fact about what the method gives. | a restatement of sentence 6; it adds nothing new | `method_holds_all` |
| 10 | The primes are the only set of numbers that fits sentence 3, so no other set can fit everything known about the primes. | a restatement of sentence 3; it adds nothing new | `method_is_the_only_set` |
| 11 | There is exactly one method. One set of numbers reaches every number from 2 on and lies inside every set that does. It exists, and any set that does this is that set. | existence and uniqueness, from 2 and 3 | `exactly_one_method` |
| 12 | Any two procedures that say prime exactly at the primes say the same at every number. | two procedures for one set agree everywhere | `procedures_agree` |
| 13 | From no thing there is one direction, next, and no prior. From each other place there are two: next, and one prior, the place through which it was reached. | each number but 0 has exactly one predecessor | `the_two_directions` |

### What the sentences rest on

- **Checker.** Lean, version 4.34.1.
- **Nothing imported.** The file stands on Lean's own natural numbers and no library.
- **"Prime" in the file.** A number from 2 on that nothing goes into but 1 and itself.
- **To check it.** Run `lean LivingPrimes.lean` with Lean 4.34.1.
- **The file checked.** 521 lines; SHA-256 begins `f38a740306d327d0`.

| Sentences | Lean axioms they rest on |
|---|---|
| 1, 13 | none |
| 6, 8, 9, 12 | propext, Quot.sound |
| 2, 3, 4, 5, 7, 10, 11 | propext, Quot.sound, Classical.choice |

### What the proof covers

In plain terms the twelve sentences come to four things.

- **Counting works in one way only.** Sentences 1 and 8.
- **Every number from 2 on is a prime or a product of two smaller numbers, never both.** Sentences 2 and 5.
- **The method gives exactly the primes.** It misses none and adds none, and there is no other set it could give. Sentences 3, 4, 6, 11 and 12.
- **The primes never run out.** Sentence 7.

Sentences 9 and 10 add nothing new. They restate sentences 6 and 3.

The file counts 2 as a prime. Sentence 8 is proved for prime, plus and times.

The file counts in the living direction from 0. The prior direction is in it as sentence 13, direction and not a second count: from no thing there is one direction, next, and no prior; from each other place there are two.

### Words used

| Word here or in the file | Ordinary term |
|---|---|
| living | prime |
| goes into | divides, written `∣` in the file |
| a by b | a times b, written `a * b` |
| beside | plus |
| not past | at most, written `≤` |
| the loop of p lands on n | p divides n |
| sequencing | a start and a next meeting the three conditions in sentence 1 |
| reaches | has, for each number from 2 on, a member from 2 on that divides it |
| crossing | a times b for two numbers from 2 on |
| the set the method leaves | the numbers the procedure in sentence 6 says are prime |

### The footing

A new discovery cannot break the method. The method gives exactly the primes, so a true fact about the primes cannot go against it.

A proof that no method is possible would be a contradiction in the checker's logic itself. Inside that logic the method is exhibited: sentence 11 says it exists and is the only one.

A logic that can carry counting and holds no contradiction cannot prove that from inside. That limit is proven, and all of mathematics stands on the same footing.

---

## Tab 3 · Exhibit 2: The living requirings

Everything known about the prime numbers reduces to one all-or-none requiring on a method: at each number from 2 on, it says prime exactly when the number is prime. The requiring can be said in twelve forms, and each form alone is the whole of it.

### The test for a proposed method

1. **The requiring.** At each number from 2 on, does the method say prime exactly when one of the twelve forms holds? It does at every number, or it does not.
2. **If it does.** It gives exactly the primes, so every known fact about the primes is a fact about what it gives.
3. **If it does not, at even one number.** It gives a different set of numbers, and that set is not the primes.

### The one requiring, in twelve forms

Each form picks out the same numbers, so meeting one is meeting all twelve. Each is said of a number n from 2 on.

| # | n is prime exactly when | In the file |
|---|---|---|
| 1 | nothing goes into n but 1 and n | the definition |
| 2 | n is not a by b for two numbers from 2 on | sentence 5 |
| 3 | no prime p, with p by p not past n, goes into n | sentence 4 |
| 4 | n belongs to the least set that reaches every number from 2 on | sentence 3 |
| 5 | whenever n goes into a by b, it goes into a or into b | not yet |
| 6 | n belongs to the one set by which each number from 2 on is told as members taken by each other, in one way only | not yet |
| 7 | on the round of n, each place other than 0 has a partner that brings it back to 1 | not yet |
| 8 | on the round of n, all the places other than 0, taken by each other, leave one less than 0 | not yet |
| 9 | the count of numbers below n that share nothing with n is n less one | not yet |
| 10 | n goes into each inner entry of row n of the triangle of counts | not yet |
| 11 | on the round of n, x beside 1 taken by itself n times is x taken by itself n times, beside 1 | not yet |
| 12 | some place on the round of n first comes back to 1 after n less one takings by itself | not yet |

Forms 5 to 12 are established theorems. Each can be added to the file and checked the same way.

### What follows and adds no requiring

Each of these is true of the primes. None is a requiring by itself, because other sets of numbers have the same property.

| Family | Known thing | In the file |
|---|---|---|
| Count | Past every number there is a prime. | sentence 7 |
| Count | Between a number from 2 on and its double there is a prime. | not yet |
| Count | The count of primes up to x runs as x over its natural logarithm. | not yet |
| Count | The sum of one over each prime grows past every bound. | not yet |
| Progressions | A progression that starts at a and steps by m, with a and m sharing nothing, holds a prime past every number, and such progressions share the primes evenly. | not yet |
| Progressions | There are runs of equally spaced primes of every length. | not yet |
| Gaps | A gap of at most 246 between neighbouring primes is found past every number. | not yet |
| Gaps | There are gaps past every size. | not yet |
| Gaps | The sum of one over each twin prime stays under a bound. | not yet |
| Sums | Each odd number from 7 on is three primes beside each other. | not yet |
| Sums | Each large enough even number is a prime beside a number told by at most two primes. | not yet |
| Shapes | An odd prime is two squares beside each other exactly when it stands one more than a count of fours. | not yet |
| Shapes | For two odd primes, whether each is a square on the other's round is tied by one law that reads only their remainders on four. | not yet |
| Rounds | On the round of a prime p, each place other than 0, taken by itself p less one times, comes to 1. | not yet |
| Formulas | An expression in several variables has exactly the primes as its positive values. No expression in one variable gives only primes. | not yet |
| Tellings | Whether a number is prime is settled in a count of steps bounded by a fixed power of its length. | sentence 6 gives the finite procedure; the bound is not yet in the file |
| Sameness | The primes are the same in every system that counts. | sentence 8 |

### Open or newly claimed

These add no requiring either way. Each is true or it is not, and the method does not depend on which.

- Twin primes are found past every number.
- Each even number from 4 on is two primes beside each other.
- The zeros are level.
- The twelve statements of the December 2026 report, as that report gives them.

---

## Tab 4 · Exhibit 3: The method, illustrated

One picture holds the whole method: loops set out from the start, and a number from 2 on is prime where no loop lands but its own.

`illustrations/the_method_illustrated.png`: the numbers 0 to 30 on a line, with loops of 2, 3 and 5 landing on them and pointers labelled in the words of the sentences.

Loops of 2, 3 and 5 are drawn. They tell the primes exactly as far as 48. The loop of 7 first lands on a place no smaller loop reaches at 49.

### Where each label comes from

| Label in the picture | Sentence |
|---|---|
| start; prior, now, next | 1 |
| loop of 2, loop of 3, loop of 5; goes into; come round to same | 2 and 4 |
| prime: no loop lands but its own | 3 and 4 |
| 3 by 5: two loops land, so not prime | 5 |
| 5 by 5: the loop of 5 lands where no smaller loop does | 4 |
| past every number there is a prime | 7 |
