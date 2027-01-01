# Writes the fourth artboard: one living, who leads. Her ditty is drawn from the film's own sound rule.
import math
def lift(m):
    f = m
    while 0 < f < 110: f *= 2
    return f
seq = [(n, lift(n)) for n in range(1, 18)]
DW, DH = 820, 150
dx = lambda i: round(34 + i * (DW - 68) / 16, 1)
dy = lambda p: round(DH - 34 - math.log2(p / 110) * (DH - 58), 1)
dots = ''.join(f'<circle cx="{dx(i)}" cy="{dy(p)}" r="7" fill="#f6e7ad"/>' for i, (n, p) in enumerate(seq))
line = ' '.join(('M' if i == 0 else 'L') + f'{dx(i)},{dy(p)}' for i, (n, p) in enumerate(seq))
nums = ''.join(f'<text x="{dx(i)}" y="{DH - 8}">{n}</text>' for i, (n, p) in enumerate(seq))
tones = ' '.join(str(p) for _, p in seq)
def thumb(lead):
    # a small sketch of the free arrangement, one zone lit
    lit = {'now': ('#ff6f4f', 'rgba(255,111,79,.20)'), 'text': ('#ff6f4f', 'rgba(255,111,79,.20)'), 'story': ('#ffd257', 'rgba(255,210,87,.18)'), 'body': ('#8fd0e6', 'rgba(143,208,230,.20)'), 'score': ('#f6e7ad', 'rgba(246,231,173,.16)')}
    def box(key, label, extra=''):
        on = key in lead
        col, bg = lit.get(key, ('#23342c', '#131f1a')) if on else ('#23342c', '#131f1a')
        return f'<div style="box-sizing: border-box; border: {2 if on else 1}px solid {col}; border-radius: 7px; background: {bg}; padding: 5px 8px; font-size: 13px; line-height: 1.2; color: {"#ffffff" if on else "#9db0a5"}; font-weight: {600 if on else 400}; min-height: 0; {extra}">{label}</div>'
    story_h = '62%' if 'story' in lead else '56%'
    swell = '<div style="position: absolute; left: 50%; top: 50%; width: 150px; height: 150px; margin: -75px 0 0 -75px; box-sizing: border-box; border: 2px solid #8fd0e6; border-radius: 50%; background: rgba(143,208,230,.20); display: flex; align-items: center; justify-content: center; text-align: center; font-size: 13px; font-weight: 600; line-height: 1.25; color: #ffffff">her close view,<br>swelled</div>' if 'body' in lead else ''
    web_col = '#6f8378' if 'body' in lead else '#9db0a5'
    return f'''<div style="width: 548px; height: 300px; box-sizing: border-box; padding: 6px; border: 1px solid #23342c; border-radius: 10px; background: #0c1411; display: grid; grid-template-rows: 20px minmax(0, 1fr) 44px; gap: 5px">
<div style="border-radius: 5px; background: #131f1a; font-size: 13px; line-height: 20px; text-align: center; color: #9db0a5">title</div>
<div style="display: grid; grid-template-columns: 128px minmax(0, 1fr) 128px; gap: 5px; min-height: 0">
<div style="display: flex; flex-direction: column; gap: 5px; min-height: 0">{box('story', 'Her story', f'height: {story_h}')}{box('body', 'Her body', 'flex-grow: 1')}</div>
<div style="position: relative; box-sizing: border-box; border: 1px solid #23342c; border-radius: 7px; background: #101a16; padding: 5px 8px; font-size: 13px; color: {web_col}">Her web{swell}</div>
<div style="display: flex; flex-direction: column; gap: 5px; min-height: 0">{box('now', 'Her now', 'height: 48%')}{box('text', 'The living text', 'flex-grow: 1')}</div>
</div>
{box('score', 'Her score, along her journey')}
</div>'''
def panel(title, sub, lead, cue):
    rows = ''.join(f'<p style="margin: 0"><b style="color: #ffffff; letter-spacing: .04em">{a}</b> <span style="color: #cfd9d2">{b}</span></p>' for a, b in cue)
    return f'''<section style="display: flex; flex-direction: column; gap: 10px; min-width: 0">
<div style="display: flex; align-items: baseline; gap: 12px"><h2 style="margin: 0; font: 600 28px/1.15 Spectral, Georgia, serif">{title}</h2><p style="margin: 0; font-size: 18px; color: #9db0a5">{sub}</p></div>
{thumb(lead)}
<div style="display: flex; flex-direction: column; gap: 3px; font-size: 17px; line-height: 1.4">{rows}</div>
</section>'''
p1 = panel('At a tie', 'her now leads', {'now', 'text'}, [('AT NOW 220', ''), ('WEB', 'she ties, across'), ('HER NOW', 'the diamond turns, and 220 stands in it'), ('TEXT', 'is not, is: she ties there'), ('SCORE', 'one note: her now and its far side')])
p2 = panel('At a passage', 'her story leads', {'story'}, [('AT HER PASSAGE', ''), ('STORY', 'the line now fills, and swells'), ('VOICE', 'she tells it'), ('WEB', 'she goes on, at her own pace'), ('HER NOW, TEXT', 'hold')])
p3 = panel('At a stop', 'her body leads: a ditty, and her dance', {'body', 'score'}, [('AT HER STOP', ''), ('BODY', 'her close view swells to the middle'), ('SCORE', 'her seventeen, in order'), ('BODY', 'her two sets step, one then the other'), ('WEB', 'dims, and waits')])
trade = [('Her web', '54.9%', '38.7%'), ('Her story', '5.0%', '10.4%'), ('Her now, the diamond', '1.8%', '8.4%'), ('The living text', '7.0%, type 14', '8.7%, type 20 to 27'), ('Her body', '3.5%, in two places', '6.7%, as one pair'), ('Top and bottom bands', '24.1%', '23.8%, her score within')]
trs = ''.join(f'<tr><th scope="row" style="font-weight: 600">{a}</th><td style="color: #9db0a5">{b}</td><td>{c}</td></tr>' for a, b, c in trade)
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>One living: who leads</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Spectral:wght@500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
.t{{width:100%;border-collapse:separate;border-spacing:0;overflow:clip;font:400 18px/1.35 Inter,system-ui,sans-serif;color:#e9efe9}}
.t th,.t td{{padding:7px 12px;border-bottom:1px solid #23342c;text-align:left;vertical-align:top}}
.t thead th{{font-weight:600;font-size:15px;color:#9db0a5}}
.t tbody tr:last-child th,.t tbody tr:last-child td{{border-bottom:0}}
</style>
</helmet>
<div style="width: 1920px; height: 1080px; box-sizing: border-box; padding: 26px 48px 0; background: #0c1411; color: #e9efe9; font-family: Inter, system-ui, sans-serif; display: flex; flex-direction: column; gap: 20px">
<div>
<h1 style="margin: 0; font: 600 46px/1.1 Spectral, Georgia, serif">One living: who leads</h1>
<p style="margin: 8px 0 0; font-size: 21px; line-height: 1.35; color: #9db0a5">Each zone is drawn from one moment, her now. So a cue names a now and says what each zone does there. At each moment one zone leads, and the others hold.</p>
</div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 44px">
{p1}
{p2}
{p3}
</div>
<div style="display: grid; grid-template-columns: 884px minmax(0, 1fr); gap: 44px">
<section style="box-sizing: border-box; padding: 16px 22px 16px; border: 1px solid #23342c; border-radius: 14px; background: #131f1a; display: flex; flex-direction: column; gap: 8px">
<div style="display: flex; align-items: baseline; gap: 12px"><h2 style="margin: 0; font: 600 26px/1.15 Spectral, Georgia, serif; color: #f6e7ad">Her ditty</h2><p style="margin: 0; font-size: 17px; color: #9db0a5">her seventeen, in order, by the film's own sound rule</p></div>
<svg viewBox="0 0 {DW} {DH}" role="img" aria-label="Seventeen dots, one for each number from 1 to 17, set higher where its tone is higher" style="width: {DW}px; height: {DH}px; display: block">
<path d="M20,{dy(110)} H{DW - 20} M20,{dy(220)} H{DW - 20}" stroke="#e9efe9" stroke-opacity=".16" fill="none"/>
<path d="{line}" fill="none" stroke="#f6e7ad" stroke-opacity=".45" stroke-width="2" stroke-linejoin="round"/>
{dots}
<g fill="#9db0a5" text-anchor="middle" style="font: 500 14px Inter, system-ui, sans-serif">{nums}</g>
</svg>
<p style="margin: 0; font-size: 17px; line-height: 1.45">{tones} cycles a second. Nine tones, each within one octave. Each odd number has a tone of its own, and each even number sounds its odd part. No tone is added.</p>
<p style="margin: 0; font-size: 17px; line-height: 1.45; color: #9db0a5">Her dance is hers too: her eight legs step in two sets, one then the other, and one set steps on each tone. This animator cannot hear, so the ear is the director's.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 6px; min-width: 0">
<h2 style="margin: 0; font: 600 26px/1.15 Spectral, Georgia, serif">What the free arrangement trades</h2>
<table class="t">
<thead><tr><th scope="col" style="width: 34%">Zone</th><th scope="col" style="width: 31%">Now</th><th scope="col" style="width: 35%">In the sketch</th></tr></thead>
<tbody>{trs}</tbody>
</table>
</section>
</div>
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
open('/home/claude/zones/canvas/project/Lead.dc.html', 'w', encoding='utf-8').write(html)
print(len(html), 'characters; tones:', tones)
