# The film's screen, empty: each zone where it stands as filmed, with its title and its subtitle, and nothing else.
# One small table of zones (zones.json) feeds the two pictures and the two artboards alike.
import json, math, html
from PIL import Image, ImageDraw, ImageFont
K = 1920 / 1728
o = json.load(open('/tmp/zones/look.json'))['views']['web']
bub = json.load(open('/tmp/zones/shares.json'))['bubble']
room = json.load(open('/tmp/zones/open_room.json'))['room']
b = lambda k: o[k]['box']
def uni(*ks):
    L = [b(k) for k in ks]; x0 = min(x[0] for x in L); y0 = min(x[1] for x in L)
    return [x0, y0, max(x[0] + x[2] for x in L) - x0, max(x[1] + x[3] for x in L) - y0]
fold = b('main')[1] + b('main')[3]; nbw = b('nbw'); nbw = [nbw[0], nbw[1], nbw[2], fold - nbw[1]]
px = lambda bx, pad=0: [round(bx[0] * K - pad), round(bx[1] * K - pad), round(bx[2] * K + 2 * pad), round(bx[3] * K + 2 * pad)]
Z = [  # tag, title, subtitle, box on a screen 1920 by 1080, shape, starting sizes of title and subtitle
 ('title', 'The title', 'Aiming a self-interest universe · Observing the inception of a living interest network', px(b('tbox'), 4), 'box', 26, 16),
 ('stage', 'Her stage', 'which of seven she is in', px(b('stg'), 8), 'beside', 16, 14),
 ('source', 'Whose observing', 'how far this moment is reported', px(b('src'), 8), 'box', 17, 13),
 ('web', 'Her web', 'each thread, a now she tied', [4, 125, 1556, 812], 'web', 46, 24),
 ('story', 'Her story', 'two lines before, the line now, two lines after', px(b('sty'), 4), 'box', 28, 17),
 ('body', 'Her body', 'close up', px(bub, 3), 'round', 24, 16),
 ('switches', 'Voice, Strings, Sound', 'three switches', px(uni('vox', 'sgx', 'snd'), 4), 'box', 17, 13),
 ('now', 'Her now', 'where she is, of 440, with six numbers round her', px(uni('nbh2', '.nbtop'), 4), 'box', 28, 17),
 ('next', 'Her next', 'from here and her two priors: is, or is not', px(b('npri'), 4), 'box', 21, 14),
 ('text', 'The living text', 'the naming of her now, and of its neighbours', px(b('nbr'), 4), 'box', 28, 17),
 ('body', 'Her body', 'as eight selves', px(b('e8'), 4), 'box', 21, 14),
 ('why', 'How and why', 'why her now is here and no other place', px(nbw, 4), 'box', 14, 11),
 ('journey', 'Her journey', 'seven stages, one web', px(uni('bar', 'names'), 4), 'box', 24, 15),
 ('buttons', 'The buttons', 'Play, Restart, Pace, View, Track, Move names, Now box', px(uni('play', 'rst', 'spd', 'view', 'trk', 'lab', 'nbx'), 4), 'box', 17, 13),
]
OFFER = ('scroll', 'The other scroll', 'the gems that did not get in, told two ways', px(room, 0), 'offer', 24, 15)
BG, FILL, EDGE, INK, DIM, YEL = (12, 20, 17), (17, 28, 24), (74, 97, 87), (233, 239, 233), (157, 176, 165), (255, 210, 87)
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
def dashed(d, box, col, r=10, dash=14, gap=9, width=3):
    x0, y0, x1, y1 = box
    for (ax, ay, bx_, by) in ((x0 + r, y0, x1 - r, y0), (x1, y0 + r, x1, y1 - r), (x1 - r, y1, x0 + r, y1), (x0, y1 - r, x0, y0 + r)):
        n = max(1, int(math.hypot(bx_ - ax, by - ay) // (dash + gap)))
        for i in range(n + 1):
            t0 = i * (dash + gap) / math.hypot(bx_ - ax, by - ay); t1 = min(1, t0 + dash / math.hypot(bx_ - ax, by - ay))
            if t0 < 1: d.line((ax + (bx_ - ax) * t0, ay + (by - ay) * t0, ax + (bx_ - ax) * t1, ay + (by - ay) * t1), fill=col, width=width)
laid = []
def draw(zones, foot, path):
    im = Image.new('RGB', (1920, 1150), BG); d = ImageDraw.Draw(im)
    for tag, title, sub, (x, y, w, h), shape, ts0, ss0 in zones:
        if shape == 'web': d.rounded_rectangle((x, y, x + w, y + h), radius=6, outline=(47, 66, 57), width=2)
        elif shape == 'round': d.ellipse((x, y, x + w, y + h), fill=FILL, outline=EDGE, width=2)
        elif shape == 'offer': d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=FILL); dashed(d, (x, y, x + w, y + h), YEL)
        else: d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=FILL, outline=EDGE, width=2)
    for tag, title, sub, (x, y, w, h), shape, ts0, ss0 in zones:
        if shape == 'beside':                      # too small for its words: they stand at its right
            ts, ss = ts0, ss0; tx = x + w + 12
            d.text((tx, y + h / 2 - ts * .62), title, fill=INK, font=F(ts, True))
            d.text((tx + probe.textlength(title, font=F(ts, True)) + 10, y + h / 2 - ss * .6), '· ' + sub, fill=DIM, font=F(ss))
            laid.append((tag, title, sub, [x, y, w, h], shape, ts, ss, 1, 1)); continue
        if shape == 'web': bx, by, bw, bh = 600, 420, 720, 200
        elif shape == 'round': bx, by, bw, bh = x + w * .14, y + h * .2, w * .72, h * .6
        else: bx, by, bw, bh = x + 9, y + 4, w - 18, h - 8
        ts, ss, tl, sl, tall = fit(title, sub, bw, bh, ts0, ss0)
        yy = by + (bh - tall) / 2
        for ln in tl:
            d.text((bx + (bw - probe.textlength(ln, font=F(ts, True))) / 2, yy), ln, fill=(YEL if shape == 'offer' else INK), font=F(ts, True)); yy += ts * 1.18
        yy += 5
        for ln in sl:
            d.text((bx + (bw - probe.textlength(ln, font=F(ss))) / 2, yy), ln, fill=DIM, font=F(ss)); yy += ss * 1.28
        laid.append((tag, title, sub, [x, y, w, h], shape, ts, ss, len(tl), len(sl)))
    d.text((40, 1100), foot, fill=DIM, font=F(20))
    im.save(path); return im
draw(Z, "The film's screen, empty: its fourteen zones as they stand now, each with its title and its subtitle. Nothing else is drawn.", '/home/claude/zones/The screen empty - zones with titles and subtitles.png')
n1 = len(laid)
im2 = draw(Z + [OFFER], "The same, with one zone offered in the open room under her story: the other scroll. It is not in the film.", '/home/claude/zones/The screen empty - with the other scroll offered.png')
rows = laid[n1:]
json.dump([{'tag': t, 'title': ti, 'subtitle': su, 'box': bx, 'shape': sh, 'titleSize': ts, 'subtitleSize': ss} for t, ti, su, bx, sh, ts, ss, a, c in rows], open('/home/claude/zones/zones.json', 'w'), indent=1, ensure_ascii=False)
# the two artboards, from the same rows
def board(rows, doc_title):
    parts = []
    for t, ti, su, (x, y, w, h), sh, ts, ss, a, c in rows:
        H = 'h1' if t == 'title' else 'h2'
        head = f'<{H} style="margin: 0; font: 600 {ts}px/1.18 Spectral, Georgia, serif; color: {"#ffd257" if sh == "offer" else "#e9efe9"}">{html.escape(ti)}</{H}>'
        para = f'<p style="margin: 0; font: 400 {ss}px/1.28 Inter, system-ui, sans-serif; color: #9db0a5">{html.escape(su)}</p>'
        base = f'position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box;'
        if sh == 'web':
            parts.append(f'<div style="{base} border: 2px solid #2f4239; border-radius: 6px"><div style="position: absolute; left: 596px; top: 380px; width: 720px; display: flex; flex-direction: column; gap: 6px; text-align: center">{head}{para}</div></div>')
        elif sh == 'beside':
            parts.append(f'<div style="{base} border: 2px solid #4a6157; border-radius: 10px; background: #111c18"><div style="position: absolute; left: {w + 10}px; top: 6px; display: flex; align-items: baseline; gap: 10px; white-space: nowrap">{head}{para}</div></div>')
        else:
            edge = 'border: 3px dashed #ffd257' if sh == 'offer' else 'border: 2px solid #4a6157'
            rad = '50%' if sh == 'round' else '10px'
            pad = '18px 30px' if sh == 'round' else '4px 9px'
            parts.append(f'<div style="{base} {edge}; border-radius: {rad}; background: #111c18; padding: {pad}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 5px; text-align: center">{head}{para}</div>')
    body = '\n'.join(parts)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{doc_title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Spectral:wght@500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position: relative; width: 1920px; height: 1080px; box-sizing: border-box; background: #0c1411; color: #e9efe9; font-family: Inter, system-ui, sans-serif">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1920,"height":1080}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open('/home/claude/zones/canvas/project/Empty.dc.html', 'w', encoding='utf-8').write(board(rows[:-1], 'The screen, empty'))
open('/home/claude/zones/canvas/project/EmptyOffer.dc.html', 'w', encoding='utf-8').write(board(rows, 'The screen, empty, with the other scroll offered'))
for t, ti, su, bx, sh, ts, ss, a, c in rows: print(f'{t:9s} {str(bx):26s} {sh:7s} title {ts:2d} on {a} line(s), subtitle {ss:2d} on {c} line(s)')
im2.resize((1280, 767), Image.LANCZOS).save('/tmp/zones/empty_small.png')
