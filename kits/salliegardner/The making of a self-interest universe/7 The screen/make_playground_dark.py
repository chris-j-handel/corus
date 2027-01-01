# The screen as one whole, sorted by what a viewer comes for.
# Above the screen: all that is in the film today. On the screen: its fourteen zones, each by number and name, and nothing else.
# Below the screen: all we wish were in. One column for each kind of viewer; a column above and its column below are one kind.
# Places of the zones are the page's own (zones.json, read from the film as filmed). The words are kinds.json. Nothing of the film is changed.
import json
from PIL import Image, ImageDraw, ImageFont
K = json.load(open('/home/claude/zones/kinds.json'))
ZB = [z for z in json.load(open('/home/claude/zones/zones.json')) if z['shape'] != 'offer']
KIND = {k['key']: k for k in K['kinds']}
D = '/usr/share/fonts/truetype/dejavu/DejaVuSans'
def F(sz, bold=False, cond=False, obl=False):
    return ImageFont.truetype(D + ('Condensed' if cond else '') + ('-' + ('Bold' if bold else '') + ('Oblique' if obl else '') if (bold or obl) else '') + '.ttf', sz)
PAGE, SCREEN, PANEL, LINE, INK, DIM = (8, 13, 11), (12, 20, 17), (19, 31, 26), (44, 64, 55), (233, 239, 233), (157, 176, 165)
probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def wrap(text, font, width):
    out, line = [], ''
    for w in text.split(' '):
        t = (line + ' ' + w).strip()
        if probe.textlength(t, font=font) > width and line: out.append(line); line = w
        else: line = t
    out.append(line); return out

W, M, GAP, NCOL = 2560, 40, 18, len(K['kinds'])
CW = (W - 2 * M - (NCOL - 1) * GAP) / NCOL
fName, fVoice, fItem, fRoom = F(24, True), F(18, cond=True, obl=True), F(20, cond=True), F(17, cond=True)
LH = 25; IG = 8; TW = CW - 22                                  # line height of an item, gap between items, width of an item's words

def items_height(items): return sum(len(wrap(t, fItem, TW)) * LH + IG for t in items)
NL = 1                                                          # lines kept for a kind's name
HEAD_HAVE = 6 + 14 + NL * 30 + 6 + 2 * 22 + 10 + 34 + 26 + 16       # rule, name, voice (two lines kept), badges, room
HEAD_WISH = 6 + 14 + NL * 30 + 14
H_HAVE = HEAD_HAVE + max(items_height(k['have']) for k in K['kinds']) + 6
H_WISH = HEAD_WISH + max(items_height(k['wish']) for k in K['kinds']) + 6
S = 0.75; SW, SH = int(1920 * S), int(1080 * S); SX = (W - SW) // 2
Y_TITLE = 34; Y_B1 = 150; Y_HAVE = Y_B1 + 52; Y_SLAB = Y_HAVE + H_HAVE + 30; Y_SCR = Y_SLAB + 50
Y_B2 = Y_SCR + SH + 40; Y_WISH = Y_B2 + 52; H = Y_WISH + H_WISH + 64
im = Image.new('RGB', (W, H), PAGE); d = ImageDraw.Draw(im)

def badge(x, y, n, col, r=15, f=None):
    f = f or F(int(r * 1.12), True); d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    t = str(n); w = d.textlength(t, font=f); bb = d.textbbox((0, 0), t, font=f); d.text((x - w / 2, y - (bb[1] + bb[3]) / 2), t, fill=PAGE, font=f)
def dashed(x0, x1, y, col, on=14, off=8, width=6):
    x = x0
    while x < x1: d.line((x, y, min(x + on, x1), y), fill=col, width=width); x += on + off
def band_title(y, big, small):
    d.text((M, y), big, fill=INK, font=F(30, True)); w = d.textlength(big, font=F(30, True))
    d.text((M + w + 22, y + 9), small, fill=DIM, font=F(20)); d.line((M, y + 44, W - M, y + 44), fill=LINE, width=2)

# heading
d.text((M, Y_TITLE), 'The screen as one whole', fill=INK, font=F(46, True))
d.text((M, Y_TITLE + 62), 'Sorted by what a viewer comes for: one column for each kind of viewer. Above the screen, all that is in today. Below it, all we wish were in. On it, only its zones, each by number and name.', fill=DIM, font=F(21))

zone_of = {}
for z in K['zones']: zone_of.setdefault(z['kind'], []).append(z['n'])

def column(i, k, y, have):
    x = M + i * (CW + GAP); col = tuple(k['color'])
    if have: d.line((x, y + 3, x + CW, y + 3), fill=col, width=6)
    else: dashed(x, x + CW, y + 3, col)
    yy = y + 6 + 14
    for ln in wrap(k['name'], fName, CW - 4)[:NL]: d.text((x, yy), ln, fill=col, font=fName); yy += 30
    yy = y + 6 + 14 + NL * 30
    if have:
        yy += 6
        for ln in wrap('“' + k['voice'] + '”', fVoice, CW - 4)[:2]: d.text((x, yy), ln, fill=DIM, font=fVoice); yy += 22
        yy = y + 6 + 14 + NL * 30 + 6 + 2 * 22 + 10
        ns = zone_of.get(k['key'], [])
        if ns:
            bx = x + 15
            for n in ns: badge(bx, yy + 16, n, col); bx += 38
            d.text((x, yy + 38), k['room'], fill=DIM, font=fRoom)
        else:
            d.text((x, yy + 6), k['room'], fill=col, font=F(20, cond=True, obl=True))
        yy = y + HEAD_HAVE
    else:
        yy = y + HEAD_WISH
    for t in (k['have'] if have else k['wish']):
        if have: d.ellipse((x + 2, yy + 9, x + 10, yy + 17), fill=col)
        else: d.ellipse((x + 1, yy + 8, x + 11, yy + 18), outline=col, width=2)
        for ln in wrap(t, fItem, TW): d.text((x + 22, yy), ln, fill=INK, font=fItem); yy += LH
        yy += IG

band_title(Y_B1, 'ALL WE ALREADY HAVE IN', 'the film as it runs today, its 29th version')
for i, k in enumerate(K['kinds']): column(i, k, Y_HAVE, True)

# the screen: only its zones, each by number and name
lab = 'THE SCREEN'; fl = F(24, True); wl = d.textlength(lab, font=fl)
sub = 'fourteen zones, each by number and name'; fs = F(20); ws = d.textlength(sub, font=fs)
x0 = (W - (wl + 18 + ws)) / 2; d.text((x0, Y_SLAB), lab, fill=INK, font=fl); d.text((x0 + wl + 18, Y_SLAB + 4), sub, fill=DIM, font=fs)
d.rectangle((SX - 3, Y_SCR - 3, SX + SW + 3, Y_SCR + SH + 3), fill=SCREEN, outline=LINE, width=3)
rows = []
for z, zk in zip(ZB, K['zones']):
    x, y, w, h = [v * S for v in z['box']]
    rows.append((z, zk, SX + x, Y_SCR + y, w, h, tuple(KIND[zk['kind']]['color'])))
for z, zk, x, y, w, h, col in rows:
    if z['shape'] == 'web': d.rounded_rectangle((x, y, x + w, y + h), radius=6, outline=col, width=3)
    elif z['shape'] == 'round': d.ellipse((x, y, x + w, y + h), fill=PANEL, outline=col, width=4)
    else: d.rounded_rectangle((x, y, x + w, y + h), radius=9, fill=PANEL, outline=col, width=4)
def zone_label(cx, cy, n, name, col, size, width, r=None):
    f = F(size, True); r = r or int(size * 0.74); lines = wrap(name, f, width - 2 * r - 10); lh = size * 1.22
    wide = max(d.textlength(l, font=f) for l in lines); total = 2 * r + 10 + wide; tall = len(lines) * lh
    xs = cx - total / 2; ys = cy - tall / 2
    badge(xs + r, ys + lh / 2, n, col, r=r)
    for j, l in enumerate(lines):
        bb = d.textbbox((0, 0), l, font=f); d.text((xs + 2 * r + 10, ys + j * lh + (lh - (bb[1] + bb[3])) / 2), l, fill=INK, font=f)
SIZE = {1: 27, 3: 21, 4: 44, 5: 26, 6: 20, 7: 15, 8: 26, 9: 23, 10: 22, 11: 19, 12: 17, 13: 24, 14: 22}
for z, zk, x, y, w, h, col in rows:
    n, name = zk['n'], zk['name']
    if z['shape'] == 'beside':                                  # her stage: a small box, its name beside it
        f = F(21, True); badge(x + w + 26, y + h / 2, n, col, r=15); d.text((x + w + 50, y + h / 2 - 13), name, fill=INK, font=f); continue
    if z['shape'] == 'web': zone_label(x + w * 0.50, y + h * 0.47, n, name, col, SIZE[n], 420); continue
    if z['shape'] == 'round': zone_label(x + w / 2, y + h / 2, n, name, col, SIZE[n], w * 0.86); continue
    zone_label(x + w / 2, y + h / 2, n, name, col, SIZE[n], w - (26 if n == 7 else 14))

band_title(Y_B2, 'ALL WE WISH WERE IN', 'each waits in the pen until an idea chooses it')
for i, k in enumerate(K['kinds']): column(i, k, Y_WISH, False)
d.text((M, H - 44), 'Each line is an offering. The nine kinds of viewer are a proposing of the animators’ room: a better list bumps it. Nothing of the film is changed.', fill=DIM, font=F(19))
out = '/home/claude/zones/The screen as one whole.png'
im.save(out); im.resize((W // 2, H // 2), Image.LANCZOS).save('/tmp/zones/playground_small.png'); print(im.size, 'have band', H_HAVE, 'wish band', H_WISH, 'column', round(CW))
