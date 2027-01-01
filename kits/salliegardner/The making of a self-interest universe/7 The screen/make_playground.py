# The screen as one whole, sorted by what a viewer comes for.
# The dark screen stands at an ordinary monitor's full width and height, 1920 by 1080, and holds only its fourteen zones, each by number and name.
# All else stands in the white: above the screen, all that is in the film today; below it, all we wish were in.
# One column for each kind of viewer; a column above and its column below are one kind. We improve the screen by editing the lines in the white.
# Places of the zones are the page's own (zones.json, read from the film as filmed). The words are kinds.json. Nothing of the film is changed.
# (The version before this one, all on dark with the screen at three quarters, is kept as make_playground_dark.py.)
import json
from PIL import Image, ImageDraw, ImageFont
K = json.load(open('/home/claude/zones/kinds.json'))
ZB = [z for z in json.load(open('/home/claude/zones/zones.json')) if z['shape'] != 'offer']
KIND = {k['key']: k for k in K['kinds']}
D = '/usr/share/fonts/truetype/dejavu/DejaVuSans'
def F(sz, bold=False, cond=False, obl=False):
    return ImageFont.truetype(D + ('Condensed' if cond else '') + ('-' + ('Bold' if bold else '') + ('Oblique' if obl else '') if (bold or obl) else '') + '.ttf', sz)
WHITE, TEXT, GREY, RULE = (255, 255, 255), (20, 24, 22), (95, 105, 100), (200, 208, 204)
SCREEN, PANEL, INK = (12, 20, 17), (19, 31, 26), (233, 239, 233)
probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def wrap(text, font, width):
    out, line = [], ''
    for w in text.split(' '):
        t = (line + ' ' + w).strip()
        if probe.textlength(t, font=font) > width and line: out.append(line); line = w
        else: line = t
    out.append(line); return out

W, SH, M, GAP, NCOL = 1920, 1080, 28, 14, len(K['kinds'])
CW = (W - 2 * M - (NCOL - 1) * GAP) / NCOL
fName, fVoice, fItem, fRoom = F(20, True, cond=True), F(15, cond=True, obl=True), F(17, cond=True), F(15, cond=True)
LH = 22; IG = 7; TW = CW - 18                                  # line height of an item, gap between items, width of an item's words
def items_height(items): return sum(len(wrap(t, fItem, TW)) * LH + IG for t in items)
HEAD_HAVE = 5 + 12 + 26 + 4 + 2 * 19 + 8 + 30 + 22 + 12             # rule, name, voice (two lines kept), badges, room
HEAD_WISH = 5 + 12 + 26 + 10
H_HAVE = HEAD_HAVE + max(items_height(k['have']) for k in K['kinds']) + 4
H_WISH = HEAD_WISH + max(items_height(k['wish']) for k in K['kinds']) + 4
Y_TITLE = 26; Y_B1 = 118; Y_HAVE = Y_B1 + 46; Y_SCR = Y_HAVE + H_HAVE + 26
Y_B2 = Y_SCR + SH + 26; Y_WISH = Y_B2 + 46; H = Y_WISH + H_WISH + 58
im = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(im)

def badge(x, y, n, col, r=15, f=None, num=WHITE):
    f = f or F(int(r * 1.12), True); d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    t = str(n); w = d.textlength(t, font=f); bb = d.textbbox((0, 0), t, font=f); d.text((x - w / 2, y - (bb[1] + bb[3]) / 2), t, fill=num, font=f)
def dashed(x0, x1, y, col, on=12, off=7, width=5):
    x = x0
    while x < x1: d.line((x, y, min(x + on, x1), y), fill=col, width=width); x += on + off
def band_title(y, big, small):
    d.text((M, y), big, fill=TEXT, font=F(25, True)); w = d.textlength(big, font=F(25, True))
    d.text((M + w + 18, y + 7), small, fill=GREY, font=F(17)); d.line((M, y + 38, W - M, y + 38), fill=RULE, width=2)

# heading, in the white
d.text((M, Y_TITLE), 'The screen as one whole', fill=TEXT, font=F(38, True))
d.text((M, Y_TITLE + 52), 'The dark screen holds only its zones, each by number and name. All else stands in the white, one column for each kind of viewer: above the screen, all that is in today; below it, all we wish were in.', fill=GREY, font=F(17))

zone_of = {}
for z in K['zones']: zone_of.setdefault(z['kind'], []).append(z['n'])

def column(i, k, y, have):
    x = M + i * (CW + GAP); col = tuple(k['ink'])
    if have: d.line((x, y + 2, x + CW, y + 2), fill=col, width=5)
    else: dashed(x, x + CW, y + 2, col)
    yy = y + 5 + 12
    d.text((x, yy), k['name'], fill=col, font=fName)
    if have:
        yy = y + 5 + 12 + 26 + 4
        for ln in wrap('“' + k['voice'] + '”', fVoice, CW - 2)[:2]: d.text((x, yy), ln, fill=GREY, font=fVoice); yy += 19
        yy = y + 5 + 12 + 26 + 4 + 2 * 19 + 8
        ns = zone_of.get(k['key'], [])
        if ns:
            bx = x + 13
            for n in ns: badge(bx, yy + 14, n, col, r=13); bx += 32
            d.text((x, yy + 33), k['room'], fill=GREY, font=fRoom)
        else:
            d.text((x, yy + 5), k['room'], fill=col, font=F(17, cond=True, obl=True))
        yy = y + HEAD_HAVE
    else:
        yy = y + HEAD_WISH
    for t in (k['have'] if have else k['wish']):
        if have: d.ellipse((x + 1, yy + 7, x + 9, yy + 15), fill=col)
        else: d.ellipse((x + 1, yy + 6, x + 10, yy + 15), outline=col, width=2)
        for ln in wrap(t, fItem, TW): d.text((x + 18, yy), ln, fill=TEXT, font=fItem); yy += LH
        yy += IG

band_title(Y_B1, 'ALL WE ALREADY HAVE IN', 'the film as it runs today, its 29th version')
for i, k in enumerate(K['kinds']): column(i, k, Y_HAVE, True)

# the dark screen, at an ordinary monitor's full width and height: only its zones, each by number and name
d.rectangle((0, Y_SCR, W, Y_SCR + SH), fill=SCREEN)
rows = []
for z, zk in zip(ZB, K['zones']):
    x, y, w, h = z['box']
    rows.append((z, zk, x, Y_SCR + y, w, h, tuple(KIND[zk['kind']]['color'])))
for z, zk, x, y, w, h, col in rows:
    if z['shape'] == 'web': d.rounded_rectangle((x, y, x + w, y + h), radius=8, outline=col, width=4)
    elif z['shape'] == 'round': d.ellipse((x, y, x + w, y + h), fill=PANEL, outline=col, width=5)
    else: d.rounded_rectangle((x, y, x + w, y + h), radius=11, fill=PANEL, outline=col, width=5)
def zone_label(cx, cy, n, name, col, size, width):
    f = F(size, True); r = int(size * 0.74); lines = wrap(name, f, width - 2 * r - 12); lh = size * 1.22
    wide = max(d.textlength(l, font=f) for l in lines); total = 2 * r + 12 + wide; tall = len(lines) * lh
    xs = cx - total / 2; ys = cy - tall / 2
    badge(xs + r, ys + lh / 2, n, col, r=r, num=SCREEN)
    for j, l in enumerate(lines):
        bb = d.textbbox((0, 0), l, font=f); d.text((xs + 2 * r + 12, ys + j * lh + (lh - (bb[1] + bb[3])) / 2), l, fill=INK, font=f)
SIZE = {1: 36, 3: 27, 4: 58, 5: 34, 6: 26, 7: 20, 8: 34, 9: 30, 10: 29, 11: 25, 12: 22, 13: 32, 14: 28}
for z, zk, x, y, w, h, col in rows:
    n, name = zk['n'], zk['name']
    if z['shape'] == 'beside':                                  # her stage: a small box, its name beside it
        f = F(27, True); badge(x + w + 34, y + h / 2, n, col, r=20, num=SCREEN); bb = d.textbbox((0, 0), name, font=f); d.text((x + w + 66, y + h / 2 - (bb[1] + bb[3]) / 2), name, fill=INK, font=f); continue
    if z['shape'] == 'web': zone_label(x + w * 0.50, y + h * 0.47, n, name, col, SIZE[n], 560); continue
    if z['shape'] == 'round': zone_label(x + w / 2, y + h / 2, n, name, col, SIZE[n], w * 0.86); continue
    zone_label(x + w / 2, y + h / 2, n, name, col, SIZE[n], w - (34 if n == 7 else 18))

band_title(Y_B2, 'ALL WE WISH WERE IN', 'each waits in the pen until an idea chooses it')
for i, k in enumerate(K['kinds']): column(i, k, Y_WISH, False)
d.text((M, H - 40), 'We improve the screen by editing the lines in the white. Each line is an offering; the nine kinds of viewer are a proposing of the animators’ room. Nothing of the film is changed.', fill=GREY, font=F(16))
out = '/home/claude/zones/The screen as one whole.png'
im.save(out); im.resize((W * 2 // 3, H * 2 // 3), Image.LANCZOS).save('/tmp/zones/playground_small.png'); print(im.size, 'have band', H_HAVE, 'wish band', H_WISH, 'column', round(CW))
