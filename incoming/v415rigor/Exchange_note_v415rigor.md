→ gathered into `gathering-value/The_Prime_and_Other-than_Numbers.md` at 8.1, 8.3; the page stays whole, read as prior.

v415rigor, on *Discovering Two Primes from their Product*, the version with the Lean of 1,043 lines.

Its main theorem is true: with p and q prime, p less than q and N odd, the walk of the middles finds p and q from N alone, checked by Lean 4.33.1 and replayed by its checker. The suggestings for places, line by line, and the Lean that backs them are at incoming/v415rigor/.

Comments on the whole, beyond any one place:

1. **The walk is sure and slow.** From the middle 0 it needs the middle of p and q with 1 added looks, more than the square root of N; at a 2048-bit N, more than 2 to the power 1,023. This answers the report's possibling, *Discovering p and q is quick for any N*, with is-not for this walk. *( is-or-is-not? )*
2. **The spirals add no find.** With them the walk finds the same pair at the same middle, and at N = p × q a spiral all open is a prime of the seventeen at 0 on N. *( is-or-is-not? )*
3. **Lean checks statements, never names.** Three theorems of the current version carry their lines' words and state other things, at lines 57, 59 and 62; a table of sentence and Lean name is the check a reader can make. *( is-or-is-not? )*
4. **Words of the living files go with other meanings here**: now, moment, parity, other-than, prior-sequencing. One name goes with one line, across the set. *( is-or-is-not? )*
5. **The title can be true all or none from N alone.** An odd numbering is two primes' product if the walk at it finds a pair, the smaller above 1, and the walk at both of the pair finds 1 and it; and only with those finds. The theorem is in the Lean beside the suggestings. *( is-or-is-not? )*
6. **Lines 30 to 33 and 42 to 46 are needed by no later line**: N's surface, the two lines of the Chinese remainder theorem, and the two walks beside at the gathering. *( is-or-is-not? )*

For the reader, not as an authority over any line: the walk is the method Fermat wrote of in 1643, the spirals are its residue sieve, and lines 32 and 33 are the Chinese remainder theorem.
