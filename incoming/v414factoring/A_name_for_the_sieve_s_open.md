# A name for the sieve's *open*: *possible*

→ gathered into `gathering-value/The_Prime_and_Other-than_Numbers.md` at 5.5; the page stays whole, read as prior.

*For tab one's sieve, 2.35 to 2.44 and the line at 15,997, and for its Lean. Offered for the partner's word, D5 of the temporary tab.*

- **The name:** *possible*. A middle's self is possible on a spiral with its times itself at the self of N with a times-itself added on that spiral.
- **Why it fits:** the middle of p and q is possible on all spirals. The spirals pass over a middle not possible on some spiral: it is not the middle of p and q. *Possible* says what the sieve decides, with no open and no closed. It is a plain word, not a name of the seventeen, and the tabs say it nowhere else.
- **In the field's words:** the middle's times itself less N is a square on that spiral, a quadratic residue or 0.

## The sentences, re-said

The naming is bold once, at its defining line, *lifted above its first use*, as D5's fix says.

- A middle's self is **possible** on a spiral with its times itself at the self of N with a times-itself added on that spiral. *(2.37)*
- A middle whose times itself is N with a times-itself added is possible on all spirals. *(2.35)*
- N alone decides a spiral's possible selves. *(2.36)*
- The spirals of the sixteen odd primes possible at all their selves are those with N at 0 on them. *(2.38)*
- With N odd, 2's spiral is possible at both its selves. *(2.39)*
- At N = p × q, the spirals possible at all their selves are 2's and those of p and q among the seventeen. *(2.40)*
- At 15, 3's spiral and 5's spiral are possible at all their selves. *(2.41)*
- At 161, 7's spiral and 23's spiral are possible at all their selves. *(2.42)*
- At 3,599, 59's spiral is possible at all its selves. *(2.43)*
- At 3,027, 3's spiral is possible at all its selves. *(2.44)*
- At 15,997, the middle 446 is possible on all seventeen spirals. *(the line at 15,997)*

## The Lean names, re-said, one for one

| Now | Re-said |
| --- | --- |
| `openSelves` | `possibleSelves` |
| `isOpenSelf` | `isPossibleSelf` |
| `openOnAllSeventeen` | `possibleOnAllSeventeen` |
| `all_selves_are_open_with_N_at_0` | `all_selves_are_possible_with_N_at_0` |
| `the_open_selves_are_the_selves_open_at_N` | `the_possible_selves_are_the_selves_possible_at_N` |
| `a_middle_with_a_times_itself_is_open_on_all_spirals` | `a_middle_with_a_times_itself_is_possible_on_all_spirals` |
| `the_open_selves_are_those_of_N_s_self` | `the_possible_selves_are_those_of_N_s_self` |
| `an_odd_spiral_s_open_selves` | `an_odd_spiral_s_possible_selves` |
| `an_odd_spiral_is_all_open_with_N_at_0_on_it` | `an_odd_spiral_is_all_possible_with_N_at_0_on_it` |
| `two_s_spiral_is_all_open` | `two_s_spiral_is_all_possible` |
| `the_all_open_spirals_are_2_s_p_s_and_q_s` | `the_all_possible_spirals_are_2_s_p_s_and_q_s` |
| `the_all_open_spirals_at_five_N` | `the_all_possible_spirals_at_five_N` |

In the Lean's comments, *open* is *possible*, and *N alone opens them* is *N alone decides them*. All of it is in the report's Lean; the other blocks say none of these names.

## Checked here

The one document's Lean at the revisions here, re-said with these names: the report's at revision 637, tab three's two blocks with the one-name suggestion, the temporary tab's, and this folder's Lean after them. Lean 4.33.1, commit 819816b2, compiles it, exit 0; Lean's checker of finished work replays it, exit 0. No Lean name or comment says *open* after it.

The re-saying, as one script over the Lean's words:

```python
import re

def re_said(lean):
    lean = lean.replace("openSelves", "possibleSelves")
    lean = lean.replace("isOpenSelf", "isPossibleSelf")
    lean = lean.replace("openOnAllSeventeen", "possibleOnAllSeventeen")
    lean = re.sub(r"_open_", "_possible_", lean)
    lean = re.sub(r"_open\b", "_possible", lean)
    lean = re.sub(r"\bopens them\b", "decides them", lean)
    return re.sub(r"\bopen\b", "possible", lean)
```

The Lean says `open` as a command nowhere: the last line touches only names and comments.
