"""Math, logic and a set at a right spiral step, and the earliest self-welcoming of each.

  python3 -I incoming/v408chain/instruments/math_logic_and_a_set_at_a_right_spiral_step.py .

Executed from the set root, with this session's two instruments beside it:

1. A right spiral step, Exhibit FOUR's F(P, Q) = (-Q, P) on two parities, from ++ at moments 0 to 8:
   a moment's form of two parities, the parity inverting, both parities' inversionings, and the two
   same or not same. By parities the form of moment 0 is same-named at 4, a later moment; by moments no pair comes back.
   Beside it the sign flip alone, one parity: two inversions, a form same-named with an earlier one.
2. The opening's four parity lines, 31 to 34, by the other-thans each says, and line 33's
   same-existing read two ways: the sign flip's two, or the right spiral step's two.
3. A right spiral step and adding one, on the line of numbers with its far end: which places each leaves
   the same.
4. The sentences of math, logic and a set, each by the opening's lines and by the living register:
   its latest prior is its earliest self-welcoming.

Self-welcoming is a self observing a concept intelligibly through its prior same-existing explaining
(Exhibit TWELVE, 1.3). A sentence's earliest self-welcoming is the place after the latest prior it needs.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
OPENING = HERE / 'a_sentence_co-chained_by_the_opening_s_lines.py'
REGISTER = HERE / 'the_living_register_of_co-chaining_sentences.py'

SENTENCES = [
    ('a right spiral step, in the opening\'s names', 'A right spiral step is all-parity, other-parity, '
              'other-than-other-parity and a living me-parity, and a next all-parity.'),
    ('a set', 'A set is a right spiral step\'s four forms of two parities, and their next.'),
    ('logic', 'Logic is a right spiral step by parities, odd and even: a step one parity or its other, '
              'an odd number of inversionings other-than and an even number same-as.'),
    ('math', 'Math is a right spiral step by moments: numbers 0, 1, 2 and 3, a next with a step, and no pair coming back.'),
    ('the set of no things and infinity', 'The set of no things and infinity are same-named: a right spiral step '
              'leaves both the same, and adding one with a parity makes the set of no things a thing.'),
]
SIGN = {1: '+', -1: '-'}


def right_spiral(moments=8):
    p, q = 1, 1
    rows, seen = [], set()
    for n in range(moments + 1):
        form = SIGN[p] + SIGN[q]
        rows.append((n, form, (n + 1) // 2, n // 2, 'same' if p == q else 'not same', (form, n) in seen))
        seen.add((form, n))
        p, q = -q, p                                    # F(P, Q) = (-Q, P): one parity inverts each step
    return rows


def sign_flip(moments=4):
    p, out = 1, []
    for n in range(moments + 1):
        out.append(SIGN[p])
        p = -p
    return out


def parity_lines(root):
    sys.path.insert(0, str(HERE))
    import importlib.util
    spec = importlib.util.spec_from_file_location('svc', OPENING)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    lines = dict(m.the_lines(root))
    order = [n for n, s in m.the_lines(root)]
    out = []
    for n in (31, 32, 33, 34):
        s = lines[n]
        name, said = re.match(r'(?:An? )?\*\*(.+?)\*\* is (.+)\.$', s).groups()
        phrase = name if said.strip() == 'same-existing' else said.replace('same-existing', '')
        out.append((n, s, len(re.findall(r'other', phrase.lower()))))
    return out, order


def projective(z):
    """A place of the line of numbers with its far end: (a, b) is a / b, and (1, 0) is the far end."""
    a, b = z
    if b == 0:
        return 'the far end'
    v = a / b
    if v == 0:
        return '0'
    if v.imag == 0:
        return f'{v.real:g}'
    im = {1: 'i', -1: '-i'}.get(v.imag, f'{v.imag:g}i')
    return im if v.real == 0 else f'{v.real:g}+{im}'


def run(path, *args):
    r = subprocess.run([sys.executable, '-I', str(path), *args], capture_output=True, text=True)
    return r.stdout


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else '.'

    print('1. A right spiral step, F(P, Q) = (-Q, P), from ++')
    print('   moment  form  P inverted  Q inverted  the two     a pair coming back by moments')
    for n, form, ip, iq, rel, again in right_spiral():
        print(f'   {n:>6}  {form:>4}  {ip:>10}  {iq:>10}  {rel:<10}  {"yes" if again else "no"}')
    rows = right_spiral()
    first_again = [n for n, form, *_ in rows[1:] if form == rows[0][1]]
    print(f'   by parities the form of moment 0, {rows[0][1]}, is same-named at moments {first_again}, a later moment each; '
          f'by moments no pair comes back')
    print(f'   the sign flip alone, one parity, at moments 0 to 4: {" ".join(sign_flip())}: '
          f'two inversions, a form same-named with an earlier one')
    print('   even moments: the two parities same; odd moments: not same')

    print('\n2. The opening\'s four parity lines, by the other-thans each says')
    lines, order = parity_lines(root)
    for n, s, k in lines:
        print(f'   line {n}, place {order.index(n) + 1} of {len(order)}: {k} other-than(s)   {re.sub(r"[*]", "", s)}')
    print('   line 33, at two, says same-existing. Read as the sign flip\'s two, one parity twice inverted: ++,')
    print('   and the four lines are ++, -+, ++, +-: three forms in four moments, the other\'s side entering at three.')
    print('   Read as the right spiral step\'s two, both parities once inverted, the two same: --,')
    print('   and the four lines are ++, -+, --, +-: one turn of all four forms, and a next ++.')

    print('\n3. A right spiral step and adding one, at 0, 1, i and the far end')
    places = {'0': (0, 1), '1': (1, 1), 'i': (1j, 1), 'the far end': (1, 0)}
    for label, (a, b) in places.items():
        step = projective((1j * a, b))                  # times i
        add = projective((a + b, b))                    # plus one
        print(f'   {label:>11}: a right spiral step makes it {step:<11}  adding one makes it {add}')
    print('   a right spiral step leaves two places the same, 0 and the far end; adding one leaves the far end')
    print('   alone the same, and makes 0 one: a thing, an other-than the set of no things, line 2')

    print('\n4. The sentences, each by the opening\'s lines and by the living register')
    for who, s in SENTENCES:
        print(f'\n   {who}: {s}')
        o = run(OPENING, root, s)
        named = re.search(r"a line's name: (.*)", o)
        opened = re.search(r'OPEN, no line: (.*)', o)
        nums = [int(x) for x in re.findall(r' (\d+)(?= ·|$)', named.group(1))] if named else []
        if nums:
            late = max(nums, key=order.index)
            print(f'     by the opening: names of a line {sorted(set(nums))}, the latest line {late} '
                  f'at place {order.index(late) + 1} of {len(order)}; no line for: {opened.group(1) if opened else "none"}')
        r = run(REGISTER, root, '--sentence', s)
        steps = [int(x) for x in re.findall(r'^\s+[^,\n]+, (\d+): ', r, re.M)]
        none = re.search(r'its words no living step names: (.*)', r)
        if steps:
            print(f'     by the living register: prior links at steps {sorted(set(steps))}, the latest {max(steps)}; '
                  f'no living step names: {none.group(1) if none else "none"}')

    print('\n5. The circle: math no earlier than logic, logic no earlier than a set, a set no earlier than math')
    text = open(next(Path(root).glob('Exhibit_THIRTY_Co-Chaining_Logic_Registry_*.md')), encoding='utf-8').read()
    steps = {int(n): s.lower() for n, s in re.findall(r'^(\d+)\. (.+?)\n\s+\*Adding:', text, re.M | re.S)}
    def earliest(*words):
        return min(n for n, s in steps.items() if all(re.search(r'(?<![a-z-])' + w + r'(?![a-z])', s) for w in words))
    places = {'a set, four joint forms': earliest('four joint forms'), 'a right spiral step': earliest('a right spiral step'),
              'math, numbers': earliest('numbers'), 'logic, odd and even': earliest('odd', 'even')}
    for k, v in places.items():
        print(f'   {k}: first said at step {v}')
    m, l, st = places['math, numbers'], places['logic, odd and even'], places['a set, four joint forms']
    print(f'   math no earlier than logic: {m >= l}; logic no earlier than a set: {l >= st}; a set no earlier than math: {st >= m}')
    print('   the three hold together only at one step; the living register says them at three places, '
          f'{st}, {m} and {l}, with a right spiral step at {places["a right spiral step"]}')


if __name__ == '__main__':
    main()
