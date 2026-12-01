"""Concluding lines risen to a top, with links: a file in the one pattern, and the expedition's top from many.

v413bothbothing, 1 December 2026. Python 3, no library beyond its own.

The one pattern: a section is a table of its lines, a line one sentence with its new name in bold, and its
number at the right side, its section's number and its line (1.1.20 under "## 1.1 ...", 2.4 under
"## 2 · ..."). A section's concluding line is its last statement, all in bold; after it, a line of code
names its proof, and a line asking is-or-is-not? is its section's frontier. A file's top carries its
decided: its concluding lines, numbered, with their lines.

This instrument goes through a file's sections and tables, one and then the next, and gives:

  1. the file's Now: its concluding lines, and its possiblings, lines asking is-or-is-not?, a line number
     apiece linked to its section, by the
     section names corus.me's reader gives a living file's headings at the set's root, and GitHub's for a
     page in a folder, the two the same at a plain heading;
  2. the pattern as it stands: sections in it, lines, concluding lines, and the places a line number
     breaks its run, a section has no concluding line or has it short of its end, or a cell may carry
     two sentences;
  3. with --csv, a row a concluding line for the expedition's top: file, section, line, concluding, and
     its place, corus.me's reader's path in the site for a living file and the set's path for a page,
     no address.

Usage:
  python3 -I concluding_lines_risen_to_a_top_with_links.py FILE.md [FILE.md ...] [--ref REF] [--csv OUT.csv]

With --ref, a file is read at that git ref (git show REF:FILE), from the working directory's repository.
"""

import csv
import re
import subprocess
import sys
import unicodedata

LINE_NUMBER = re.compile(r"^\d+(?:\.\d+)+$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
SECTION_NUMBER = re.compile(r"^(\d+(?:\.\d+)*)\b")
FENCE = re.compile(r"^\s*(```|~~~)")
# a sentence's end inside a cell: . ! or ? then a space, then a capital, a digit or a bold opening
TWO_SENTENCES = re.compile(r"[.!?](?:\*\*)?\s+(?:\*\*)?[A-Z0-9]")
ABBREVIATIONS = ("e.g.", "i.e.", "vs.", "cf.", "St.", "Dr.", "Mr.", "Ms.", "No.", "al.")


def rendered_text(markdown):
    """A heading's words as a reader shows them: links to their words, marks and code ticks out."""
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", markdown)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "")
    text = re.sub(r"(\*\*|__)(.+?)\1", r"\2", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", text)
    return text


def section_name(text, seen):
    """corus.js's own naming of a heading: lower case, letters, numbers, _ - and spaces kept, a run of
    spaces or _ one -, ends trimmed, and -2, -3 on a repeated name."""
    base = text.lower()
    base = "".join(c for c in base if unicodedata.category(c)[0] in "LN" or c in "_-" or c.isspace())
    base = re.sub(r"[\s_]+", "-", base).strip("-") or "section"
    seen[base] = seen.get(base, 0) + 1
    return base if seen[base] == 1 else f"{base}-{seen[base]}"


def github_slug(text, seen):
    """GitHub's naming of a heading, for a page read in the set: lower case, letters, numbers, marks, _ and -
    kept, a space apiece a -, and -1, -2 on a repeated name."""
    base = "".join(c for c in text.lower() if unicodedata.category(c)[0] in "LNM" or c in "_- ")
    base = base.replace(" ", "-")
    count = seen.get(base, 0)
    seen[base] = count + 1
    return base if count == 0 else f"{base}-{count}"


def all_bold(cell):
    inner = cell.strip()
    return len(inner) > 4 and inner.startswith("**") and inner.endswith("**") and "**" not in inner[2:-2]


def plain(cell):
    return re.sub(r"\*\*(.+?)\*\*", r"\1", cell).strip()


def may_be_two_sentences(cell):
    if cell.strip().startswith("`"):
        return False
    text = plain(cell)
    for abbreviation in ABBREVIATIONS:
        text = text.replace(abbreviation, abbreviation.replace(".", ""))
    text = re.sub(r"\([^)]*\)", "()", text)
    return bool(TWO_SENTENCES.search(text))


def read_file(path, ref):
    if ref:
        return subprocess.run(["git", "show", f"{ref}:{path}"], check=True, capture_output=True,
                              text=True).stdout
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def go_through(text, naming=None):
    """Sections in heading order, a section with its heading, its name and its pattern lines."""
    naming = naming or section_name
    sections, seen, fenced = [], {}, False
    current = {"heading": None, "number": None, "name": None, "lines": []}
    sections.append(current)
    header, in_table = None, False
    for raw in text.splitlines():
        if FENCE.match(raw):
            fenced = not fenced
            continue
        if fenced:
            continue
        heading = HEADING.match(raw)
        if heading:
            words = rendered_text(heading.group(2))
            number = SECTION_NUMBER.match(words)
            current = {"heading": words, "number": number.group(1) if number else None,
                       "name": naming(words, seen), "lines": []}
            sections.append(current)
            in_table = False
            continue
        row = raw.strip()
        if not (row.startswith("|") and row.endswith("|") and row.count("|") >= 3):
            in_table = False
            continue
        cells = [c.strip() for c in row.strip("|").split("|")]
        if not in_table:
            # a table's opening row is its header: a top's table, Concluding or Decided, is no section's lines
            header, in_table = cells[0].lower(), True
            continue
        if header.startswith(("concluding", "decided", "clustering", "aiming", "possibling")):
            continue
        sentence, _, last = row.strip("|").rpartition("|")
        last = last.strip()
        if LINE_NUMBER.match(last):
            current["lines"].append((last, sentence.strip()))
    return [s for s in sections if s["lines"]]


def title_of(text, path):
    found = re.search(r"^#{1,6} (.+)$", text, re.M)
    return rendered_text(found.group(1)).strip() if found else path


def main(argv):
    paths, ref, csv_path = [], None, None
    arguments = iter(argv)
    for argument in arguments:
        if argument == "--ref":
            ref = next(arguments)
        elif argument == "--csv":
            csv_path = next(arguments)
        else:
            paths.append(argument)
    if not paths:
        print(__doc__)
        return 2
    rows, in_pattern = [], 0
    for path in paths:
        text = read_file(path, ref)
        # a living file at the set's root is read at corus.me's reader; a page in a folder is read in the set
        sections = go_through(text, section_name if "/" not in path else github_slug)
        title = title_of(text, path)
        in_pattern += bool(sections)
        if not sections and len(paths) > 1:
            print(f"== {path}: no section in the pattern yet")
            continue
        filename = path.rsplit("/", 1)[-1]
        print(f"== {path}" + (f"  (at {ref})" if ref else ""))
        print(f"   {title}: {len(sections)} sections in the pattern, "
              f"{sum(len(s['lines']) for s in sections)} lines")
        notes, top, possiblings = [], [], []
        for section in sections:
            numbers = [n for n, _ in section["lines"]]
            prefix = section["number"]
            for position, number in enumerate(numbers, start=1):
                head, _, tail = number.rpartition(".")
                if prefix and head != prefix:
                    notes.append(f"{number}: its section is {prefix}")
                if tail != str(position):
                    notes.append(f"{number}: the run of {prefix or head} wants {head}.{position} here")
                    break
            concluding = [(n, s) for n, s in section["lines"] if all_bold(s)]
            for number, sentence in section["lines"]:
                if sentence.endswith("is-or-is-not?"):
                    possiblings.append((number, plain(sentence), section))
            if not concluding:
                notes.append(f"{prefix or numbers[0]}: no concluding line all in bold")
            # after a concluding line, a line of code names its proof and an is-or-is-not? is its frontier
            statements = [n for n, s in section["lines"] if not s.startswith("`") and not s.endswith("is-or-is-not?")]
            last_statement = statements[-1] if statements else numbers[-1]
            for number, sentence in concluding:
                if number != last_statement:
                    notes.append(f"{number}: a concluding line short of its section's last statement, {last_statement}")
                top.append((number, plain(sentence), section))
            for number, sentence in section["lines"]:
                if may_be_two_sentences(sentence):
                    notes.append(f"{number}: its cell may carry two sentences")
        print()
        print("## Nows")
        print()
        print("| Concluding | Line |")
        print("|---|--:|")
        for number, sentence, section in top:
            print(f"| {sentence} | [{number}](#{section['name']}) |")
        if possiblings:
            print()
            print("### Possiblings")
            print()
            print("| Possibling | Line |")
            print("|---|--:|")
            for number, sentence, section in possiblings:
                print(f"| {sentence} | [{number}](#{section['name']}) |")
        for count, (number, sentence, section) in enumerate(top, start=1):
            place = (f"read.html?file={filename}#{section['name']}" if "/" not in path
                     else f"the set: {path}#{section['name']}")
            rows.append([path, title, section["heading"], number, sentence, place])
        print()
        print(f"   concluding lines risen: {len(top)}; possiblings risen: {len(possiblings)}")
        print(f"   places to look: {len(notes)}")
        for note in notes:
            print(f"     {note}")
        print()
    if len(paths) > 1:
        print(f"{in_pattern} of {len(paths)} files with a section in the pattern; concluding lines risen: {len(rows)}")
    if csv_path:
        with open(csv_path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["File", "Title", "Section", "Line", "Concluding",
                             "Its place: corus.me's reader for a living file, the set's path for a page"])
            writer.writerows(rows)
        print(f"{len(rows)} rows for the expedition's top: {csv_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
