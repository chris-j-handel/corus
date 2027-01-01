# The method in one picture: the screen's zones as the contents, the pen beside them, and each element either in a zone or waiting.
# Zones come from the one small table (zones.json). Elements: the producer's eleven recorded rows, by tag and title, and nine from this session.
import json, html
from PIL import Image, ImageDraw, ImageFont
Z = [z for z in json.load(open('/home/claude/zones/zones.json')) if z['shape'] != 'offer']
WRITERS = [('others', 'Her others'), ('team', 'What the team has gathered'), ('sound', 'Her web as sound'), ('craft', 'What film makers hold'), ('first-picture', 'The first moving picture'),
           ('gaffer', 'Gaffer'), ('darwin', 'Darwin'), ('bubble', 'The bubble, and the frozen moment'), ('twist', 'A twist, a fold, and a late return'),
           ('stray-right', 'Straying right, and a return enjoyed'), ('pause', 'The wrong chord, and the pause')]
ANIM = [('breeze', 'A breeze chosen before she starts'), ('numbering', 'Her numbering follows her past 440'), ('room', 'A room view, with larger words'), ('titles', 'A title on each zone'),
        ('move', 'Zones that follow a press and a drag'), ('scroll', 'The other scroll, told two ways'), ('ditty', 'Her ditty, her seventeen in order'), ('dance', 'Her dance, her two sets'), ('sides', 'Her two sides, one holds while one threads')]
CHOSEN = {'first-picture': (21, 392, 317), 'pause': (1583, 748, 320), 'bubble': (254, 872, 300), 'others': (760, 770, 300)}   # an idea has chosen it, offered: where its chip stands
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
W, H = 2360, 1150
im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
for z in Z:
    x, y, w, h = z['box']
    if z['shape'] == 'web': d.rounded_rectangle((x, y, x + w, y + h), radius=6, outline=(47, 66, 57), width=2)
    elif z['shape'] == 'round': d.ellipse((x, y, x + w, y + h), fill=FILL, outline=EDGE, width=2)
    else: d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=FILL, outline=EDGE, width=2)
for z in Z:
    x, y, w, h = z['box']; ts, ss = z['titleSize'], z['subtitleSize']
    if z['shape'] == 'beside':
        d.text((x + w + 12, y + h / 2 - ts * .62), z['title'], fill=INK, font=F(ts, True)); continue
    if z['shape'] == 'web': bx, by, bw, bh = 600, 420, 720, 200
    elif z['shape'] == 'round': bx, by, bw, bh = x + w * .14, y + h * .2, w * .72, h * .6
    else: bx, by, bw, bh = x + 9, y + 4, w - 18, h - 8
    tl, sl = wrap(z['title'], F(ts, True), bw), wrap(z['subtitle'], F(ss), bw)
    tall = len(tl) * ts * 1.18 + 5 + len(sl) * ss * 1.28
    up = 34 if z['tag'] in ('story', 'text') else 0            # room for a chip under the words
    yy = by + (bh - tall) / 2 - up
    for ln in tl: d.text((bx + (bw - probe.textlength(ln, font=F(ts, True))) / 2, yy), ln, fill=INK, font=F(ts, True)); yy += ts * 1.18
    yy += 5
    for ln in sl: d.text((bx + (bw - probe.textlength(ln, font=F(ss))) / 2, yy), ln, fill=DIM, font=F(ss)); yy += ss * 1.28
chips = []
def chip(x, y, w, tag, title, chosen):
    f1, f2 = F(15, True), F(14)
    tw = probe.textlength(tag, font=f1)
    lines = wrap(title, f2, w - 28 - tw - 14)
    h = 16 + len(lines) * 19
    d.rounded_rectangle((x, y, x + w, y + h), radius=12, fill=(23, 35, 30), outline=(YEL if chosen else (91, 114, 102)), width=3 if chosen else 2)
    d.text((x + 13, y + 8), tag, fill=(YEL if chosen else INK), font=f1)
    for i, ln in enumerate(lines): d.text((x + 13 + tw + 12, y + 9 + i * 19), ln, fill=DIM, font=f2)
    chips.append((tag, title, chosen, [x, y, w, h])); return h
for tag, (x, y, w) in CHOSEN.items(): chip(x, y, w, tag, dict(WRITERS)[tag], True)
# the pen
px, pw = 1950, 392
d.rounded_rectangle((px - 12, 8, px + pw + 12, 1072), radius=14, outline=EDGE, width=2)
d.text((px, 22), 'The pen', fill=INK, font=F(32, True))
yy = 64
for ln in wrap('each entering element waits here until an idea chooses it', F(15), pw): d.text((px, yy), ln, fill=DIM, font=F(15)); yy += 20
for head, items in (("From the writers' room, as the producer recorded them", [t for t in WRITERS if t[0] not in CHOSEN]), ("From the animators' room", ANIM)):
    yy += 16
    for ln in wrap(head, F(15, True), pw): d.text((px, yy), ln, fill=INK, font=F(15, True)); yy += 20
    yy += 6
    for tag, title in items: yy += chip(px, yy, pw, tag, title, False) + 8
d.text((40, 1100), "The method in one picture. Each element enters the pen. When an idea chooses it, it goes to a zone: four are set in zones here, each an offering. Nothing of the film is changed.", fill=DIM, font=F(20))
im.save('/home/claude/zones/The pen and the zones - the method in one picture.png')
im.resize((1416, 690), Image.LANCZOS).save('/tmp/zones/pen_small.png')
json.dump({'chips': chips}, open('/tmp/zones/pen_chips.json', 'w'))
# the same as a board whose chips can be moved by hand
parts = []
for z in Z:
    x, y, w, h = z['box']; ts, ss = z['titleSize'], z['subtitleSize']
    Hh = 'h1' if z['tag'] == 'title' else 'h2'
    head = f'<{Hh} style="margin: 0; font: 600 {ts}px/1.18 Spectral, Georgia, serif; color: #e9efe9">{html.escape(z["title"])}</{Hh}>'
    para = f'<p style="margin: 0; font: 400 {ss}px/1.28 Inter, system-ui, sans-serif; color: #9db0a5">{html.escape(z["subtitle"])}</p>'
    base = f'position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box;'
    if z['shape'] == 'web': parts.append(f'<div style="{base} border: 2px solid #2f4239; border-radius: 6px"><div style="position: absolute; left: 596px; top: 380px; width: 720px; display: flex; flex-direction: column; gap: 6px; text-align: center">{head}{para}</div></div>')
    elif z['shape'] == 'beside': parts.append(f'<div style="{base} border: 2px solid #4a6157; border-radius: 10px; background: #111c18"><div style="position: absolute; left: {w + 10}px; top: 6px; display: flex; align-items: baseline; gap: 10px; white-space: nowrap">{head}{para}</div></div>')
    else:
        rad = '50%' if z['shape'] == 'round' else '10px'; pad = '18px 30px' if z['shape'] == 'round' else ('4px 9px 44px' if z['tag'] in ('story', 'text') else '4px 9px')
        parts.append(f'<div style="{base} border: 2px solid #4a6157; border-radius: {rad}; background: #111c18; padding: {pad}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 5px; text-align: center">{head}{para}</div>')
parts.append(f'<div style="position: absolute; left: {px - 12}px; top: 8px; width: {pw + 24}px; height: 1064px; box-sizing: border-box; border: 2px solid #4a6157; border-radius: 14px; padding: 12px 12px 0"><h2 style="margin: 0; font: 600 32px/1.15 Spectral, Georgia, serif">The pen</h2><p style="margin: 6px 0 0; font-size: 15px; line-height: 1.3; color: #9db0a5">each entering element waits here until an idea chooses it</p></div>')
for tag, title, chosen, (x, y, w, h) in chips:
    parts.append(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; box-sizing: border-box; padding: 7px 13px 8px; border: {"3px solid #ffd257" if chosen else "2px solid #5b7266"}; border-radius: 12px; background: #17231e; font-size: 14px; line-height: 1.35; color: #9db0a5"><b style="color: {"#ffd257" if chosen else "#e9efe9"}; font-size: 15px">{html.escape(tag)}</b>&nbsp;&nbsp;{html.escape(title)}</div>')
body = '\n'.join(parts)
open('/home/claude/zones/canvas/project/Pen.dc.html', 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The pen and the zones</title>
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
<div style="position: relative; width: 2360px; height: 1080px; box-sizing: border-box; background: #0c1411; color: #e9efe9; font-family: Inter, system-ui, sans-serif">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":2360,"height":1080}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
''')
print('chips', len(chips), 'in zones', sum(1 for c in chips if c[2]), 'in the pen', sum(1 for c in chips if not c[2]), '; lowest chip ends at', max(c[3][1] + c[3][3] for c in chips if not c[2]))
