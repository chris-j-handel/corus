# Two artboards for the canvas "The screen, zone by zone", from the same small tables as the picture (kinds.json, zones.json):
#   Play.dc.html  : the screen as one whole. The dark screen at an ordinary monitor's full width and height, with only its numbered and named zones.
#                   All else in the white: above it, all that is in today; below it, all we wish were in; one column for each kind of viewer.
#                   We improve the screen by editing the lines in the white.
#   Score.dc.html : the competing today, zone by zone: its room, how often it changes as she goes, and whether it answers a press.
# The numbers of Score are those the measuring cells printed (shares.json, alive_by_stage.json). Nothing of the film is changed.
import json, html
K = json.load(open('/home/claude/zones/kinds.json'))
ZB = [z for z in json.load(open('/home/claude/zones/zones.json')) if z['shape'] != 'offer']
KIND = {k['key']: k for k in K['kinds']}
e = html.escape
hexc = lambda c: '#%02x%02x%02x' % tuple(c)
zone_of = {}
for z in K['zones']: zone_of.setdefault(z['kind'], []).append(z['n'])
DARK = 'background: #080d0b; color: #e9efe9; padding: 34px 40px 0;'
WHITE = 'background: #ffffff; color: #141816;'

def page(doc_title, width, height, body, style):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{e(doc_title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Spectral:wght@500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position: relative; width: {width}px; height: {height}px; box-sizing: border-box; {style} font-family: Inter, system-ui, sans-serif; overflow: hidden">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{width},"height":{height}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

def badge(n, col, size=30, fs=16, num='#080d0b'):
    return f'<span style="display: inline-flex; flex: none; align-items: center; justify-content: center; width: {size}px; height: {size}px; border-radius: 50%; background: {col}; color: {num}; font: 700 {fs}px/1 Inter, system-ui, sans-serif">{n}</span>'

# the white: one column for each kind of viewer, in its darker shade
def column(k, have):
    col = hexc(k['ink']); rule = f'5px solid {col}' if have else f'5px dashed {col}'
    out = [f'<section style="border-top: {rule}; padding-top: 10px; min-width: 0">', f'<h3 style="margin: 0; font: 700 19px/1.25 Inter, system-ui, sans-serif; color: {col}">{e(k["name"])}</h3>']
    if have:
        out.append(f'<p style="margin: 3px 0 0; min-height: 39px; font: italic 400 15px/1.3 Inter, system-ui, sans-serif; color: #5f6964">“{e(k["voice"])}”</p>')
        ns = zone_of.get(k['key'], [])
        if ns:
            out.append('<div style="display: flex; gap: 6px; margin-top: 8px; min-height: 26px">' + ''.join(badge(n, col, size=26, fs=14, num='#ffffff') for n in ns) + '</div>')
            out.append(f'<p style="margin: 5px 0 0; min-height: 20px; font: 400 15px/1.3 Inter, system-ui, sans-serif; color: #5f6964">{e(k["room"])}</p>')
        else:
            out.append(f'<p style="margin: 8px 0 0; min-height: 51px; font: italic 400 17px/1.5 Inter, system-ui, sans-serif; color: {col}">{e(k["room"])}</p>')
    dot = (lambda: f'<span style="flex: none; width: 8px; height: 8px; margin-top: 7px; border-radius: 50%; background: {col}"></span>') if have else (lambda: f'<span style="flex: none; box-sizing: border-box; width: 10px; height: 10px; margin-top: 6px; border-radius: 50%; border: 2px solid {col}"></span>')
    out.append('<ul style="list-style: none; margin: 12px 0 0; padding: 0; display: grid; gap: 7px">')
    for t in (k['have'] if have else k['wish']):
        out.append(f'<li style="display: flex; gap: 8px; font: 400 16px/1.32 Inter, system-ui, sans-serif; color: #141816">{dot()}<span>{e(t)}</span></li>')
    out.append('</ul></section>')
    return '\n'.join(out)

def band(title, small, have):
    head = f'<div style="display: flex; align-items: baseline; gap: 18px; padding-bottom: 7px; border-bottom: 2px solid #c8d0cc"><h2 style="margin: 0; font: 700 25px/1.2 Inter, system-ui, sans-serif; letter-spacing: .01em; color: #141816">{e(title)}</h2><p style="margin: 0; font: 400 17px/1.2 Inter, system-ui, sans-serif; color: #5f6964">{e(small)}</p></div>'
    grid = '<div style="display: grid; grid-template-columns: repeat(9, minmax(0, 1fr)); gap: 14px; margin-top: 12px">\n' + '\n'.join(column(k, have) for k in K['kinds']) + '\n</div>'
    return head + '\n' + grid

# the dark screen: an ordinary monitor's full width and height, with only its zones, each by number and name
SIZE = {1: 36, 2: 26, 3: 26, 4: 58, 5: 34, 6: 25, 7: 19, 8: 34, 9: 30, 10: 28, 11: 23, 12: 21, 13: 32, 14: 28}
def screen():
    parts = []
    for z, zk in zip(ZB, K['zones']):
        x, y, w, h = z['box']; col = hexc(KIND[zk['kind']]['color']); n = zk['n']; fs = SIZE[n]
        nm = e(zk["name"]).replace('Her body, close up', 'Her body,<br>close up')
        lab = f'{badge(n, col, size=round(fs * 1.45), fs=round(fs * 0.82))}<span style="font: 700 {fs}px/1.2 Inter, system-ui, sans-serif; color: #e9efe9">{nm}</span>'
        base = f'position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box;'
        if z['shape'] == 'web':
            parts.append(f'<div style="{base} border: 4px solid {col}; border-radius: 8px"><div style="position: absolute; left: 0; right: 0; top: 46%; transform: translateY(-50%); display: flex; align-items: center; justify-content: center; gap: 16px">{lab}</div></div>')
        elif z['shape'] == 'beside':
            parts.append(f'<div style="{base} border: 5px solid {col}; border-radius: 11px; background: #131f1a"><div style="position: absolute; left: {w + 10}px; top: 50%; transform: translateY(-50%); display: flex; align-items: center; gap: 10px; white-space: nowrap">{lab}</div></div>')
        else:
            rad = '50%' if z['shape'] == 'round' else '11px'; pad = '10px 12px' if z['shape'] == 'round' else '2px 10px'
            parts.append(f'<div style="{base} border: 5px solid {col}; border-radius: {rad}; background: #131f1a; padding: {pad}; display: flex; align-items: center; justify-content: center; gap: {10 if fs < 24 else 12}px">{lab}</div>')
    return '<div style="position: relative; width: 1920px; height: 1080px; background: #0c1411">\n' + '\n'.join(parts) + '\n</div>'

H8 = 2480
body8 = '\n'.join([
 '<div style="padding: 24px 28px 26px">',
 '<h1 style="margin: 0; font: 600 38px/1.15 Spectral, Georgia, serif; color: #141816">The screen as one whole</h1>',
 '<p style="margin: 8px 0 22px; font: 400 17px/1.35 Inter, system-ui, sans-serif; color: #5f6964">The dark screen holds only its zones, each by number and name. All else stands in the white, one column for each kind of viewer: above the screen, all that is in today; below it, all we wish were in.</p>',
 band('ALL WE ALREADY HAVE IN', 'the film as it runs today, its 29th version', True),
 '</div>',
 screen(),
 '<div style="padding: 26px 28px 0">',
 band('ALL WE WISH WERE IN', 'each waits in the pen until an idea chooses it', False),
 '<p style="margin: 26px 0 0; font: 400 16px/1.35 Inter, system-ui, sans-serif; color: #5f6964">We improve the screen by editing the lines in the white. Each line is an offering; the nine kinds of viewer are a proposing of the animators’ room. Nothing of the film is changed.</p>',
 '</div>'])
open('/home/claude/zones/canvas/project/Play.dc.html', 'w', encoding='utf-8').write(page('The screen as one whole', 1920, H8, body8, WHITE))

# the competing today, zone by zone
A = json.load(open('/tmp/alive/alive_by_stage.json')); per = A['per']
Sh = json.load(open('/tmp/zones/shares.json'))['shares']; o = json.load(open('/tmp/zones/look.json'))['views']['web']
def uni(*ks):
    L = [o[k]['box'] for k in ks]; x0 = min(x[0] for x in L); y0 = min(x[1] for x in L)
    return (max(x[0] + x[2] for x in L) - x0) * (max(x[1] + x[3] for x in L) - y0)
web = Sh['Her web: the drawing, with what lies over it'] - Sh['her story (top left)'] - Sh['round close view (bottom left), its circle']
room = {1: Sh['title box'], 2: Sh['stage name'], 3: Sh['source line'], 4: web, 5: Sh['her story (top left)'], 6: Sh['round close view (bottom left), its circle'], 7: Sh['three chips: Voice, Strings, Sound'],
        8: Sh['diamond, its square'] + Sh['now of 440, step buttons, key'], 9: Sh['her next: two is-or-is-nots'], 10: Sh['the rows'], 11: Sh['her eight legs, with its words'], 12: Sh['how and why, as shown'], 13: Sh['timeline bar'],
        14: uni('play', 'rst', 'spd', 'view', 'trk', 'lab', 'nbx') / (1728 * 972)}
changes = {int(k.split()[0]): sum(v.values()) for k, v in per.items()}
press = {1: None, 2: None, 3: None, 4: 'a touch on a sticky thread: it sounds, and her now box answers', 5: 'closed, and opened again', 6: 'follow her, or her whole web', 7: 'three switches',
         8: 'Six on the web; one now back; one now on', 9: None, 10: None, 11: None, 12: None, 13: 'a press or a drag goes to a moment', 14: 'seven controls'}
note = {9: 'dashes until her sticky spiral; there, one sentence at 433 of her 447 ties', 11: 'its four buttons stand in a lesson, not on this screen', 12: 'cut by the edge of the now box', 14: 'its one change: Play, at her last moment'}
rows = []
for zk in K['zones']:
    n = zk['n']; k = KIND[zk['kind']]; col = hexc(k['color'])
    yes = press[n] is not None
    rows.append(f'<tr><th scope="row" style="padding: 9px 12px; border-bottom: 1px solid #23342c; text-align: left; font-weight: 400">{badge(n, col, size=30, fs=16)}</th>'
                f'<td style="padding: 9px 12px; border-bottom: 1px solid #23342c; font-weight: 600">{e(zk["name"])}</td>'
                f'<td style="padding: 9px 12px; border-bottom: 1px solid #23342c; color: {col}">{e(k["name"])}</td>'
                f'<td style="padding: 9px 12px; border-bottom: 1px solid #23342c; text-align: right; font-variant-numeric: tabular-nums">{room[n] * 100:.1f}%</td>'
                f'<td style="padding: 9px 12px; border-bottom: 1px solid #23342c; text-align: right; font-variant-numeric: tabular-nums">{changes[n]} of 300</td>'
                f'<td style="padding: 9px 12px; border-bottom: 1px solid #23342c">{"yes" if yes else "no"}</td>'
                f'<td style="padding: 9px 12px; border-bottom: 1px solid #23342c; color: #9db0a5">{e(press[n] or note.get(n, ""))}{("; " + e(note[n])) if (yes and n in note) else ""}</td></tr>')
th = lambda t, w, right=False: f'<th scope="col" style="width: {w}%; padding: 10px 12px; border-bottom: 2px solid #2c4037; text-align: {"right" if right else "left"}; font: 600 17px/1.25 Inter, system-ui, sans-serif; color: #9db0a5">{t}</th>'
table = ('<table style="width: 100%; margin-top: 22px; border-collapse: separate; border-spacing: 0; overflow: clip; font: 400 19px/1.3 Inter, system-ui, sans-serif; color: #e9efe9">'
         '<thead><tr>' + th('', 4) + th('Zone', 17) + th('Who comes for it', 15) + th('Its room on the screen', 11, True) + th('It changes, as she goes', 12, True) + th('It answers a press', 9) + th('What a press does, or a note', 32) + '</tr></thead><tbody>\n' + '\n'.join(rows) + '\n</tbody></table>')
found = ['The title and the three switches stay as they are from her first line to her last. The buttons change once, at her last moment: Play becomes Replay.',
         'Her next, the zone that carries her choosing, shows dashes through the first 47% of her journey. Across her 447 ties it reads one sentence 433 times: On, the same way: she ties there. It says other words 14 times: at her first tie, at her six folds and her six turns the other way round, each before her now 54, and at her last tie. After her now 53 it reads the same for 386 ties in a row.',
         'Seven of the fourteen zones answer a press, and seven do not. The buttons hold 2.6% of the screen; a viewer’s hand is answered in six zones more.',
         'Whose observing, across her journey: reported behaviour at 72% of the moments, reported and simplified here at 25%, this film’s own assumption at 3%.']
body9 = '\n'.join([
 '<h1 style="margin: 0; font: 600 40px/1.15 Spectral, Georgia, serif">The competing today, zone by zone</h1>',
 '<p style="margin: 10px 0 0; max-width: 1700px; font: 400 19px/1.4 Inter, system-ui, sans-serif; color: #9db0a5">Measured beside the film, with nothing of it changed: its page, as filmed, sent to 301 moments spread evenly over its own pace, in its whole-web view with the now box open. A zone changes at a step when its words or its picture differ from the step before. Each press was tried on the page or read from it.</p>',
 table,
 '<ul style="margin: 26px 0 0; padding: 0 0 0 22px; display: grid; gap: 10px; max-width: 1760px; font: 400 20px/1.4 Inter, system-ui, sans-serif">' + ''.join(f'<li>{e(t)}</li>' for t in found) + '</ul>'])
H9 = 1240
open('/home/claude/zones/canvas/project/Score.dc.html', 'w', encoding='utf-8').write(page('The competing today, zone by zone', 1920, H9, body9, DARK))
print('boards written', H8, H9)
