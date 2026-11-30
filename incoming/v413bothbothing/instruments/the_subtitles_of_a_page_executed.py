"""The subtitles of a page executed, in order, with one place for all their names: under a line, a
bold line alone, its nand, and then its python naming. A subtitle is is when it executes to its end,
its assertions all holding. Where the python naming says a self entering, `a_self_entering`, it is
checked last against Exhibit ONE's code as it is in its living file, 1-now-existing, at all its inputs.

    python3 -I incoming/v413bothbothing/instruments/the_subtitles_of_a_page_executed.py PAGE

Recorded on 30 November 2026 at the page From nothing: math and logic, alternating and bi-folding,
its returned beside it: all lines is, nand and python naming, and the self entering is the code's own.
"""
import re
import sys
from pathlib import Path

page = Path(sys.argv[1])
root = next(p for p in [page.resolve(), *page.resolve().parents] if (p / "files.json").exists())
text = page.read_text(encoding="utf-8")

sections = re.split(r"^\*\*(.+?)\*\*$", text, flags=re.M)
names = {}
all_is = True
lines = 0
print("The page:", page.name)
for k in range(1, len(sections), 2):
    line, body = sections[k], sections[k + 1]
    blocks = re.findall(r"```python\n(.*?)```", body, re.S)
    if not blocks:
        continue
    lines += 1
    said = []
    for label, block in zip(("nand", "python naming"), blocks):
        try:
            exec(compile(block, f"{page.name}: {line} ({label})", "exec"), names)
            said.append(f"{label} is")
        except Exception as e:
            said.append(f"{label} is-not ({type(e).__name__}: {e})")
            all_is = False
    if len(blocks) != 2:
        said.append(f"{len(blocks)} subtitles, two asked")
        all_is = False
    print(f"  {line}\n      " + " · ".join(said))

same_as_code = True
if "a_self_entering" in names:
    code_page = next(root.glob("Exhibit_ONE_Natural_Resolver_*.md"))
    code = re.search(r"```python\n(.*?)```", code_page.read_text(encoding="utf-8"), re.S).group(1)
    resolver = {}
    exec(compile(code, str(code_page), "exec"), resolver)
    one, S = resolver["_1_now_existing"], "one sharing"
    for prior in (True, False):
        for arriving in ("nothing", "a 0", True, False):
            p = 1 if prior else -1
            possibling = [] if arriving == "nothing" else [(S, 0 if arriving == "a 0" else (1 if arriving else -1))]
            passed, observing = one([(S, p)], possibling)
            code_next = dict(observing)[S] > 0
            code_passed = dict(passed).get(S, 0)
            code_passed = None if code_passed == 0 else code_passed > 0
            said = names["a_self_entering"](prior, None if arriving in ("nothing", "a 0") else arriving)
            same_as_code = same_as_code and (code_next, code_passed) == said
    print("  the python naming's self entering beside Exhibit ONE's 1-now-existing, all eight inputs:",
          "is" if same_as_code else "is-not")
print(f"{lines} lines")
print("is" if all_is and same_as_code and lines else "is-not")
sys.exit(0 if all_is and same_as_code and lines else 1)
