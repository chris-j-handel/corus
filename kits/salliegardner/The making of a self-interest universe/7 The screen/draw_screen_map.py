# The film's real screen, as filmed at her now 220, with each zone outlined, numbered and named.
# Places are the page's own (read by look.js); shares are those the measuring cell printed (shares.json).
import json, math
from PIL import Image, ImageDraw, ImageFont
K = 1920 / 1728
o = json.load(open('/tmp/zones/look.json'))['views']['web']
sh = json.load(open('/tmp/zones/shares.json'))
S = sh['shares']; bub = sh['bubble']
def F(sz, bold=False):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans' + ('-Bold' if bold else '') + '.ttf', sz)
BG, INK, DIM = (12, 20, 17), (233, 239, 233), (157, 176, 165)
CORAL, BLUE, YEL, GREY, SILK = (255, 111, 79), (143, 208, 230), (255, 210, 87), (157, 176, 165), (233, 239, 233)
b = lambda k: o[k]['box']
uni = lambda *ks: (lambda L: [min(x[0] for x in L), min(x[1] for x in L), max(x[0] + x[2] for x in L) - min(x[0] for x in L), max(x[1] + x[3] for x in L) - min(x[1] for x in L)])([b(k) for k in ks])
fold = b('main')[1] + b('main')[3]
nbw = b('nbw'); nbw = [nbw[0], nbw[1], nbw[2], fold - nbw[1]]
top = uni('nbh2', '.nbtop')
pct = lambda v: f"{v * 100:.1f}%"
Z = [  # number, box, colour, name, what, share
 (1, b('tbox'), GREY, 'Title box', 'title and subtitle', pct(S['title box'])),
 (2, b('stg'), GREY, 'Stage name', 'which of her seven stages she is in', pct(S['stage name'])),
 (3, b('src'), GREY, 'Source line', 'whose observing this moment follows', pct(S['source line'])),
 (4, b('cv'), SILK, 'Her web', 'her, her threads, her track, the name of her move, a small diamond beside her', pct(S["Her web: the drawing, with what lies over it"] - S['her story (top left)'] - S['round close view (bottom left), its circle'])),
 (5, b('sty'), YEL, 'Her story', 'the film\'s own name · five lines: two before, the line now, two after · type size 15', pct(S['her story (top left)'])),
 (6, bub, BLUE, 'Her close view', 'no name on the screen · "the bubble" · the same moment drawn closer, round her', pct(S['round close view (bottom left), its circle'])),
 (7, uni('vox', 'sgx', 'snd'), GREY, 'Voice, Strings, Sound', 'three switches', pct(S['three chips: Voice, Strings, Sound'])),
 (8, top, CORAL, 'The diamond', '"The now box of 220" · it points her way; her now in the middle, six numbers round it', pct(S["diamond, its square"])),
 (9, b('npri'), CORAL, 'Her next', 'from here and her two priors: is, or is not · type size 13', pct(S['her next: two is-or-is-nots'])),
 (10, b('nbr'), CORAL, 'The rows', 'two before to two after, and her far sides, each with its primes and its naming · type size 13', pct(S['the rows'])),
 (11, b('e8'), BLUE, 'Her eight legs, eight selves', 'two sets, one then the other · the drawing itself ' + pct(S['her eight legs, the drawing']), pct(S['her eight legs, with its words'])),
 (12, nbw, CORAL, 'How and why it is here', 'cut by the box\'s edge: 31% of the now box lies below it', pct(S['how and why, as shown']) + ' shown'),
 (13, uni('bar', 'names'), GREY, 'Timeline', 'seven stages, six of them named here, and where she is among them', pct(S['timeline bar'])),
 (14, uni('play', 'rst', 'spd', 'view', 'trk', 'lab', 'nbx'), GREY, 'Buttons', 'Play, Restart, Pace, View, Track, Move names, Now box', ''),
]
im = Image.open('/tmp/zones/view_web.png').convert('RGB')
W, H = im.size; LEG = 664
out = Image.new('RGB', (W, H + LEG), BG); out.paste(im, (0, 0))
d = ImageDraw.Draw(out, 'RGBA')
def badge(x, y, n, col):
    r = 17; d.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,), outline=BG + (255,), width=2)
    t = str(n); f = F(19, True); w = d.textlength(t, font=f); d.text((x - w / 2, y - 12), t, fill=BG + (255,), font=f)
for n, bx, col, name, what, share in Z:
    x0, y0, x1, y1 = bx[0] * K, bx[1] * K, (bx[0] + bx[2]) * K, (bx[1] + bx[3]) * K
    if n == 6:
        d.ellipse((x0 - 3, y0 - 3, x1 + 3, y1 + 3), outline=col + (255,), width=4); badge(x0 + 26, y0 + 26, n, col)
    elif n == 4:
        d.rectangle((x0 + 4, y0 + 4, x1 - 4, y1 - 4), outline=col + (150,), width=2); badge((x0 + x1) / 2 + 150, y0 + 30, n, col)
    else:
        pad = 4 if n not in (2, 3) else 7
        d.rounded_rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad), radius=10, outline=col + (255,), width=4 if col != GREY else 3)
        bxp, byp = x0 - pad, y0 - pad
        if n in (8, 9, 10, 11, 12): bxp = x0 - pad - 20; byp = y0 + 18          # badges of the now box, to its left
        if n == 1: bxp = x0 - pad - 20; byp = y0 + 30
        if n == 3: bxp = x0 - 26; byp = (y0 + y1) / 2
        if n == 2: bxp = x1 + 30; byp = (y0 + y1) / 2
        if n == 13: bxp = x0 - 26; byp = (y0 + y1) / 2
        if n == 14: bxp = x1 + 30; byp = (y0 + y1) / 2
        if n == 7: bxp = x0 - 22; byp = y0 + 20
        badge(bxp, byp, n, col)
# the legend
y = H + 22
d.text((40, y), "The film's screen as it is, zone by zone", fill=INK + (255,), font=F(34, True))
d.text((40, y + 46), "As filmed, at her now 220, in the view Whole web. The share is of the whole screen.", fill=DIM + (255,), font=F(21))
cols = [(40, Z[:7]), (980, Z[7:])]
for cx, items in cols:
    yy = y + 96
    for n, bx, col, name, what, share in items:
        badge(cx + 18, yy + 16, n, col)
        d.text((cx + 48, yy), name, fill=INK + (255,), font=F(23, True))
        wn = d.textlength(name, font=F(23, True))
        if share: d.text((cx + 48 + wn + 14, yy + 3), share, fill=col + (255,), font=F(20, True))
        # the what line, wrapped to the column
        words, line, lines, f = what.split(' '), '', [], F(18)
        for wd in words:
            if d.textlength((line + ' ' + wd).strip(), font=f) > 850: lines.append(line); line = wd
            else: line = (line + ' ' + wd).strip()
        lines.append(line)
        for i, ln in enumerate(lines[:2]): d.text((cx + 48, yy + 30 + i * 22), ln, fill=DIM + (255,), font=f)
        yy += 60 + (22 if len(lines) > 1 else 0)
ex = S['her story (top left)'] + S['diamond, its square'] + S['her next: two is-or-is-nots'] + S['the rows']
bands = S['Top band: title, stage, source line'] + S['Bottom band: timeline, names, buttons']
yy = H + LEG - 74
d.text((40, yy), f"Her story, the diamond, her next and the rows together: {ex * 100:.1f}% of the screen.   The top band and the bottom band together: {bands * 100:.1f}%.", fill=INK + (255,), font=F(20))
d.text((40, yy + 28), "Not on this screen: The rows as a score, The coil of nows and The web as a tube are in the view Side by side.", fill=DIM + (255,), font=F(20))
out.save('/home/claude/zones/The film screen as it is - zone by zone.png')
print(out.size, 'explainers together', round(ex * 100, 1), 'bands', round(bands * 100, 1))
