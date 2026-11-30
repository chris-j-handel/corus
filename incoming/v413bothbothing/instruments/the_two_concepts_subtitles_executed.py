"""Every subtitle of the page *Math and logic take turns into betweens* executed, in order, with one
place for all its names: a sentence's nand, and then its python naming. A subtitle is is when it
executes to its end, its assertions all holding. Last, the python naming's self entering is checked
against Exhibit ONE's code as it is in its living file, 1-now-existing, at all its inputs.

    python3 -I incoming/v413bothbothing/instruments/the_two_concepts_subtitles_executed.py .

Recorded on 30 November 2026, its returned beside it: all twelve sentences is, nand and python naming,
and the python naming's self entering is the code's own at all eight inputs.
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
page = root / "incoming/v413bothbothing/Math_and_logic_take_turns_into_betweens_two_concepts_with_nand_and_python_subtitles.md"
text = page.read_text(encoding="utf-8")

sections = re.split(r"^\*\*(\d+)\. (.+?)\*\*$", text, flags=re.M)
names = {}
all_is = True
print("The page:", page.name)
for k in range(1, len(sections), 3):
    number, sentence, body = sections[k], sections[k + 1], sections[k + 2]
    blocks = re.findall(r"```python\n(.*?)```", body, re.S)
    said = []
    for label, block in zip(("nand", "python naming"), blocks):
        try:
            exec(compile(block, f"{page.name}, sentence {number}, {label}", "exec"), names)
            said.append(f"{label} is")
        except Exception as e:
            said.append(f"{label} is-not ({type(e).__name__})")
            all_is = False
    if len(blocks) != 2:
        said.append(f"{len(blocks)} subtitles, two asked")
        all_is = False
    print(f"  {number:>2}. {sentence}\n      " + " · ".join(said))

code_page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
code = re.search(r"```python\n(.*?)```", code_page.read_text(encoding="utf-8"), re.S).group(1)
resolver = {}
exec(compile(code, str(code_page), "exec"), resolver)
one, S = resolver["_1_now_existing"], "one sharing"
same_as_code = True
for prior in (True, False):
    for arriving in ("nothing", "a 0", True, False):
        p = 1 if prior else -1
        possibling = [] if arriving == "nothing" else [(S, 0 if arriving == "a 0" else (1 if arriving else -1))]
        passed, observing = one([(S, p)], possibling)
        code_next = dict(observing)[S] > 0
        code_passed = dict(passed).get(S, 0)
        code_passed = None if code_passed == 0 else code_passed > 0
        said_next, said_passed = names["a_self_entering"](prior, None if arriving in ("nothing", "a 0") else arriving)
        same_as_code = same_as_code and (code_next, code_passed) == (said_next, said_passed)
print("  the python naming's self entering beside Exhibit ONE's 1-now-existing, all eight inputs:",
      "is" if same_as_code else "is-not")
print("is" if all_is and same_as_code else "is-not")
sys.exit(0 if all_is and same_as_code else 1)
