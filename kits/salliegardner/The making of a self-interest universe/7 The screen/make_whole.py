# The screen as one whole: each zone with its single purpose as a concept teaching, coloured by the root it is offered under.
# The four roots of one step are the living file's (Natural Intelligence 4.8). Each line on a zone is an offering.
import json
from PIL import Image, ImageDraw, ImageFont
Z = [z for z in json.load(open('/home/claude/zones/zones.json')) if z['shape'] != 'offer']
OBS, POS, SAME, NEXT, NAME, WHOLE = (143, 208, 230), (255, 111, 79), (255, 210, 87), (150, 222, 170), (233, 239, 233), (157, 176, 165)
T = {  # (title, the zone's place among same-tagged zones) -> teaching of ..., colour
 'title': ('the whole: a self aiming its interest universe', WHOLE), 'stage': ('then', NEXT), 'source': ('observing: what each observing reports', OBS),
 'web': ('co-existing: a surface made of her ties', NEXT), 'story': ('same-existing: she, the same, through before, now and after', SAME),
 'body0': ('a self at its moment', NEXT), 'switches': ('parities surfacing', OBS), 'now': ('now-existing: her now, with six round it', POS),
 'next': ('discovering: is or is not, directionally', NEXT), 'text': ('naming: each now, one of seventeen names', NAME),
 'body1': ('selves sharing: plus, minus, nought', SAME), 'why': ('no-other-possibling: here and no other place', OBS),
 'journey': ('seventeen, a next one: her end is her next beginning', NEXT), 'buttons': ("an other's hand on her universe, and none on her", POS)}
BG, FILL, INK, DIM = (12, 20, 17), (17, 28, 24), (233, 239, 233), (157, 176, 165)
F = lambda z, bold=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans' + ('-Bold' if bold else '') + '.ttf', z)
probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))
def wrap(text, font, width):
    lines, line = [], ''
    for w in text.split(' '):
        t = (line + ' ' + w).strip()
        if probe.textlength(t, font=font) > width and line: lines.append(line); line = w
        else: line = t
    lines.append(line); return lines
def fit(title, sub, w, h, ts, ss):
    while True:
        tl, sl = wrap(title, F(ts, True), w), wrap(sub, F(ss), w)
        tall = len(tl) * ts * 1.18 + 5 + len(sl) * ss * 1.28
        wide = max([probe.textlength(x, font=F(ts, True)) for x in tl] + [probe.textlength(x, font=F(ss)) for x in sl])
        if (tall <= h and wide <= w) or ts <= 12: return ts, ss, tl, sl, tall
        ts -= 1; ss = max(11, ss - (1 if ss > 11 and ts % 2 == 0 else 0))
W, H = 1920, 1250
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
seen = {}
rows = []
for z in Z:
    k = z['tag']
    if k == 'body': k = 'body%d' % seen.get('body', 0); seen['body'] = seen.get('body', 0) + 1
    rows.append((z, ) + T[k])
for z, teach, col in rows:
    x, y, w, h = z['box']
    if z['shape'] == 'web': d.rounded_rectangle((x, y, x + w, y + h), radius=6, outline=col, width=3)
    elif z['shape'] == 'round': d.ellipse((x, y, x + w, y + h), fill=FILL, outline=col, width=4)
    else: d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=FILL, outline=col, width=4)
for z, teach, col in rows:
    x, y, w, h = z['box']; sub = 'teaching of ' + teach
    if z['shape'] == 'beside':
        d.text((x + w + 12, y + h / 2 - 11), z['title'], fill=INK, font=F(16, True))
        d.text((x + w + 12 + probe.textlength(z['title'], font=F(16, True)) + 10, y + h / 2 - 9), '· ' + sub, fill=col, font=F(14)); continue
    if z['shape'] == 'web': bx, by, bw, bh = 600, 420, 720, 200
    elif z['shape'] == 'round': bx, by, bw, bh = x + w * .12, y + h * .2, w * .76, h * .6
    else: bx, by, bw, bh = x + 9, y + 4, w - 18, h - 8
    ts, ss, tl, sl, tall = fit(z['title'], sub, bw, bh, z['titleSize'], max(z['subtitleSize'], 12) + (1 if z['shape'] in ('web',) else 0))
    yy = by + (bh - tall) / 2
    for ln in tl: d.text((bx + (bw - probe.textlength(ln, font=F(ts, True))) / 2, yy), ln, fill=INK, font=F(ts, True)); yy += ts * 1.18
    yy += 5
    for ln in sl: d.text((bx + (bw - probe.textlength(ln, font=F(ss))) / 2, yy), ln, fill=col, font=F(ss)); yy += ss * 1.28
# the legend: one step of her universe, by its four roots, and the room each has on the screen today
y0 = 1098
d.text((40, y0), "One whole: one step of her universe, by the four roots of Natural Intelligence 4.8", fill=INK, font=F(24, True))
leg = [(OBS, 'Observing, prior-existing', '2.0% of the screen'), (POS, 'Possibling, now-existing', '5.5%'), (SAME, 'Same-existing', '6.5%'), (NEXT, 'Existing and discovering, next-existing', '62.7%'), (NAME, 'The names of each', '5.5%'), (WHOLE, 'The whole, named', '3.4%')]
x = 40; yy = y0 + 44
for i, (col, name, share) in enumerate(leg):
    if i == 3: x = 40; yy += 38
    d.rounded_rectangle((x, yy + 2, x + 26, yy + 24), radius=5, outline=col, width=4)
    d.text((x + 36, yy), name, fill=INK, font=F(19, True)); wn = probe.textlength(name, font=F(19, True))
    d.text((x + 36 + wn + 10, yy + 1), share, fill=DIM, font=F(18)); x += 36 + wn + 10 + probe.textlength(share, font=F(18)) + 46
d.text((40, yy + 44), "Each line on a zone is an offering, for the writers and the captain to bump. Nothing of the film is changed.", fill=DIM, font=F(18))
im.save('/home/claude/zones/The screen as one whole - each zone a concept teaching.png')
im.resize((1344, 875), Image.LANCZOS).save('/tmp/zones/whole_small.png'); print(im.size)
