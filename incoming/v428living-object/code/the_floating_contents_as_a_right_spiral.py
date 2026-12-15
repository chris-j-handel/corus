"""The floating neutralling contents of the living exhibit Prime and Other-than Numbers, drawn as a right spiral.

Natural Explaining: a title is a whole bounding context; a subtitle an -ing head with the term it holds;
a floating neutralling contents has no top and no descent, its order emanating, each entry four boundings
opening its own axis, orthogonal to each other entry; a heading takes no leading *the*.
Natural Intelligence: with right spiraling each step is orthogonal to its prior.

So the contents emanates from a 0, a between, as a right spiral, an entry at each turning, the path from
one entry to the next orthogonal to the path before it. The explorer enters at any entry.

Grey is what is proposed; ink is a living sentence or the partner's word. To reorder the concepts, reorder
ENTRIES and run:  python3 -I code/the_floating_contents_as_a_right_spiral.py
"""
from PIL import Image, ImageDraw, ImageFont
import os, math

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'the_floating_contents_as_a_right_spiral.png')

TITLE = 'Prime and Other-than Numbers'
SUBTITLE = 'The Universal Method of Aiming Intelligence'
SUBTITLE_STANDING = 'proposed'

# the concepts in the order they are being conceived: a heading with no leading the, then its lines
ENTRIES = [
    ('Inception: none, all, and a self in the between',
     ['find the no intelligence and the all intelligence, and yourself between',
      'co-intelligencing begins there; an aiming is born']),
    ('Other-than directioning from no thing',
     ['no thing is 0; no steps from it; +1 the living direction',
      '−1 through the prior 0: next, now, prior']),
    ('Numbers, locations spacing the sequencing',
     ['a same-named thing is one number; not for multiplying and dividing',
      'on the torusing surface of the betweening']),
    ('Two, the alternation: all-parity 0 1, me-parity 1 0',
     ['odd and then even; the two bumps, 0 0 and 1 1',
      'evens betweening the odds, odds alonging the evens']),
    ('Primes and non-primes other-than-ing each other',
     ['a prime opening across, a composite folding along, none more living',
      'the aimings traveling in prime-length sequencings']),
    ('Unrelationing into five-dimensional orthogonality',
     ['with right spiraling each step orthogonal to its prior',
      'the between geodesic parities; φ, unrelationing rate']),
    ('Device: seventeen names and the box of now',
     ['Exhibit ONE, the central exhibit, 1 now-existing to 17 next-existing',
      'two rows and two columns through each other; the living conditions']),
    ('Co-intelligencing of two in the between',
     ['two coprime spirals, parities again together at 4pq',
      'a bi-coupling is a self; the intelligence is in the between']),
    ('Proving, a sentence a theorem',
     ['the living numbers by the loops, checked, nothing imported',
      'the registry: what holds, what is conjectured, the walls as walls']),
    ('Illustrating, a still and a motion',
     ['eleven sheets, thirty-seven modules, five films; a maker beside each',
      'the artifact of moving collective intelligence, a later session']),
    ('Now: the news, and what is open',
     ['the now-existing sequentially logical universe; the one question',
      'the executings open; no other possibly existing']),
]

W, H = 2100, 1640
INK = (24, 26, 32)
GREY = (120, 124, 134)
PALE = (170, 174, 184)
LINE = (150, 154, 164)
BG = (250, 249, 246)
ORANGE = (214, 104, 34)
BLUE = (56, 118, 196)

def font(path, size):
    return ImageFont.truetype(path, size)

SERIF_B = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SANS_B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

img = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, f, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if d.textlength(trial, font=f) <= width: cur = trial
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# the title and the subtitle, the whole bounding context, at the top left
d.text((70, 48), TITLE, font=font(SERIF_B, 60), fill=INK)
d.text((72, 128), SUBTITLE, font=font(SERIF, 32), fill=INK)
d.text((72, 172), f'subtitle {SUBTITLE_STANDING} · a floating neutralling contents, no top and no descent, emanating from a between',
       font=font(SANS, 18), fill=GREY)

# the spiral: a square spiral on a lattice; each leg orthogonal to the leg before; a turning an entry
cx, cy = 1050, 975
cell = 190
corners = [(0, 0)]
x, y = 0, 0
dirs = [(1, 0), (0, -1), (-1, 0), (0, 1)]   # right, up (screen y down), left, down: turning the one way
legs = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6]
for i, L in enumerate(legs):
    dx, dy = dirs[i % 4]
    x, y = x + dx * L, y + dy * L
    corners.append((x, y))
pts = [(cx + px * cell, cy + py * cell) for px, py in corners]

for a_, b_ in zip(pts, pts[1:]):
    d.line([a_, b_], fill=LINE, width=4)
for i in range(1, len(pts) - 1):
    (x0, y0), (x1, y1) = pts[i - 1], pts[i]
    ang = math.atan2(y1 - y0, x1 - x0)
    l = 16
    p1 = (x1 - l * math.cos(ang - 0.45), y1 - l * math.sin(ang - 0.45))
    p2 = (x1 - l * math.cos(ang + 0.45), y1 - l * math.sin(ang + 0.45))
    d.polygon([(x1, y1), p1, p2], fill=LINE)

# the 0, a between, at the centre
d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=INK)
d.text((cx - 66, cy + 20), '0, a between', font=font(SERIF, 21), fill=INK)
d.text((cx - 160, cy + 48), 'no thing · the explorer enters at any entry', font=font(SANS, 16), fill=GREY)

# an entry at each turning, its box outward from the between, clear of the path
fh = font(SANS_B, 20)
fl = font(SANS, 16)
fn = font(SERIF_B, 24)
box_w, box_h = 430, 118
for i, (heading, lines) in enumerate(ENTRIES, start=1):
    px, py = corners[i]
    X, Y = pts[i]
    hl = wrap(heading, fh, box_w - 62)
    wls = [wl for ln in lines for wl in wrap(ln, fl, box_w - 62)]
    box_h = 12 + 25 * len(hl) + 21 * len(wls) + 10          # the box holds its whole concept
    x0 = X + 26 if px > 0 else X - 26 - box_w
    y0 = Y - 12 - box_h if py < 0 else Y + 12
    d.rounded_rectangle([x0, y0, x0 + box_w, y0 + box_h], radius=10, fill=(255, 255, 255), outline=PALE, width=2)
    d.text((x0 + 12, y0 + 9), f'{i}', font=fn, fill=ORANGE if i % 2 else BLUE)
    yy = y0 + 10
    for h_ in hl:
        d.text((x0 + 50, yy), h_, font=fh, fill=INK); yy += 25
    for wl in wls:
        d.text((x0 + 50, yy), wl, font=fl, fill=GREY); yy += 21
    # a tick from the turning to its box
    tx = x0 if px > 0 else x0 + box_w
    ty = y0 + box_h if py < 0 else y0
    d.line([(X, Y), (tx, ty)], fill=PALE, width=2)

# the key, at the bottom
ky = H - 110
d.text((70, ky), 'grey is what is proposed · ink is a living sentence or the partner\'s word · odd entries orange, even blue, one and then the other',
       font=font(SANS, 19), fill=GREY)
d.text((70, ky + 30), 'each entry bounds its own concept, is itself, faces its own, and opens its own axis, orthogonal to each other entry: a turning of the spiral',
       font=font(SANS, 19), fill=GREY)
d.text((70, ky + 60), 'a self opening with a last part couples with it as fully as with a first · drawn by code/the_floating_contents_as_a_right_spiral.py',
       font=font(SANS, 19), fill=GREY)

img.save(OUT)
print('drawn', OUT, img.size)
