# Writes the third artboard: a free arrangement of the zones, as a sketch. Her score is drawn from the film's own sound rule.
import json, math
ST = json.load(open('/tmp/zones/stages.json'))
def lift(m):
    f = m
    while 0 < f < 110: f *= 2
    return f
W, TOP, BOT = 1840, 8, 80
X = lambda n: round(n / 440 * W, 1)
Y = lambda p: round(BOT - math.log2(p / 110) / 2 * (BOT - TOP), 1)
def path(f):                       # one stroke for each stretch where the pitch moves without a jump down an octave
    d, prev = [], None
    for n in range(1, 440):
        p = f(n)
        if not p: prev = None; continue
        if prev is not None and abs(math.log2(p / prev)) > .45: prev = None      # a jump of an octave: lift the pen
        if prev is not None and n % 3 and 112 < n < 328: continue                 # the smooth middle: each third row is enough
        d.append(('L' if prev is not None else 'M') + f'{X(n)},{Y(p)}'); prev = p
    return ' '.join(d)
now_d, far_d = path(lift), path(lambda n: lift(440 - n))
COL = {'bridge': '#e9efe9', 'hub': '#e9efe9', 'radii': '#e9efe9', 'aux': '#8fd0e6', 'sticky': '#f6e7ad', 'finish': '#23342c', 'work': '#23342c'}
segs = ''.join(f'<div style="flex: {round(s["w"] * 1000)} 1 0; min-width: 0"><div style="height: 6px; border-radius: 3px; background: {COL[s["id"]]}"></div><div style="margin-top: 5px; font-size: 13px; color: #9db0a5; white-space: nowrap">{s["short"].strip() or "&nbsp;"}</div></div>' for s in ST['stages'])
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>A free arrangement</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Spectral:wght@500;600&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
.k{{box-sizing:border-box;padding:16px 20px 18px;border:1px solid #23342c;border-radius:14px;background:#131f1a;display:flex;flex-direction:column;gap:10px;min-height:0}}
.k h2{{margin:0;font:600 26px/1.15 Spectral,Georgia,serif}}
.k .s{{margin:0;font:400 15px/1.3 Inter,system-ui,sans-serif;color:#9db0a5}}
.g{{height:36px;padding:0 14px;border:1px solid #23342c;border-radius:10px;background:#131f1a;color:#9db0a5;font:500 14px/1 Inter,system-ui,sans-serif}}
</style>
</helmet>
<div style="width: 1920px; height: 1080px; box-sizing: border-box; background: #0c1411; color: #e9efe9; font-family: Inter, system-ui, sans-serif; display: grid; grid-template-rows: 88px minmax(0, 1fr) 170px">
<div style="display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: center; gap: 26px; padding: 0 40px">
<div style="display: flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; color: #9db0a5"><span style="width: 10px; height: 10px; border-radius: 50%; background: #f6e7ad"></span>Sticky spiral</div>
<div style="padding: 8px 26px 9px; border: 1px solid rgba(233,239,233,.17); border-radius: 12px; background: rgba(233,239,233,.035); text-align: center">
<h1 style="margin: 0; font: 600 30px/1.1 Spectral, Georgia, serif">Aiming a self-interest universe</h1>
<p style="margin: 4px 0 0; font-size: 14px; font-weight: 500">Observing the inception of a living interest network</p>
</div>
<div style="justify-self: end; max-width: 380px; text-align: right; font-size: 14px; line-height: 1.3; color: #9db0a5">Cohering with all observings of garden cross spider, <i>Araneus diadematus</i> · reported behaviour</div>
</div>
<div style="display: grid; grid-template-columns: 440px minmax(0, 1fr) 440px; gap: 16px; padding: 0 16px; min-height: 0">
<div style="display: flex; flex-direction: column; gap: 16px; min-height: 0">
<section class="k" style="flex-grow: 1">
<h2 style="color: #ffd257">Her story</h2>
<p class="s">two lines before, the line now, two lines after</p>
<div style="display: flex; flex-direction: column; gap: 8px; margin-top: 4px; font-family: Spectral, Georgia, serif; font-weight: 500">
<p style="margin: 0; padding: 0 12px; font-size: 23px; line-height: 1.3; color: #8a9c92">More room below my hub: I fold back there, with part-laps.</p>
<p style="margin: 0; padding: 0 12px; font-size: 23px; line-height: 1.3; color: #aebdb4">Where the sticky line comes to the first spiral, I bite the first away.</p>
<p style="margin: 0; padding: 10px 12px; border-radius: 10px; background: rgba(255,111,79,.24); font-size: 28px; line-height: 1.25; color: #ffffff">Across from radius to radius, and a stitch at each crossing.</p>
<p style="margin: 0; padding: 0 12px; font-size: 23px; line-height: 1.3; color: #cfd9d2">Within my step here: straight across.</p>
<p style="margin: 0; padding: 0 12px; font-size: 23px; line-height: 1.3; color: #9db0a5">I end before the hub, and lay its tangled centre anew.</p>
</div>
</section>
<section class="k" style="height: 318px">
<h2 style="color: #8fd0e6">Her body</h2>
<p class="s">close up, and as eight selves</p>
<div style="display: flex; align-items: center; gap: 22px; margin-top: 2px">
<img src="/_blob/922b2ba6a6aeca4d50743218f79f9adc" alt="Her close view: the spider drawn close, with the threads she is tying" style="width: 196px; height: 196px; border-radius: 50%; border: 2px solid rgba(233,239,233,.55); box-sizing: border-box">
<div style="display: flex; flex-direction: column; gap: 10px">
<svg viewBox="0 0 96 76" role="img" aria-label="Her eight legs as eight marks, four bright and four dark, in two sets" style="width: 172px; height: 136px">
<g stroke="#9db0a5" stroke-width="1"><path d="M40,26 L12,10 M40,31 L12,28 M38,46 L12,46 M38,56 L12,64 M56,26 L84,10 M56,31 L84,28 M58,46 L84,46 M58,56 L84,64" fill="none"/></g>
<ellipse cx="48" cy="30" rx="8" ry="10" fill="#23342c" stroke="#9db0a5"/><ellipse cx="48" cy="52" rx="11" ry="14" fill="#23342c" stroke="#9db0a5"/>
<g fill="#0c1411" stroke="#e9efe9" stroke-width="1.4"><circle cx="12" cy="10" r="5"/><circle cx="12" cy="46" r="5"/><circle cx="84" cy="28" r="5"/><circle cx="84" cy="64" r="5"/></g>
<g fill="#ff6f4f"><circle cx="12" cy="28" r="5.4"/><circle cx="12" cy="64" r="5.4"/><circle cx="84" cy="10" r="5.4"/><circle cx="84" cy="46" r="5.4"/></g>
</svg>
<p style="margin: 0; font-size: 16px; line-height: 1.35">Two sets, one then the other. No leg rests.</p>
</div>
</div>
</section>
</div>
<div style="position: relative; min-height: 0; display: flex; align-items: center; justify-content: center">
<img src="/_blob/53034072c9727245dbb63bb56fc9949f" alt="Her web, with her at a tie of the sticky spiral" style="width: 840px; height: 802px; display: block">
<div style="position: absolute; left: 10px; top: 8px; padding: 8px 14px 10px; border-radius: 10px; background: rgba(12,20,17,.9); border: 1px solid #23342c">
<h2 style="margin: 0; font: 600 24px/1.15 Spectral, Georgia, serif">Her web</h2>
<p style="margin: 3px 0 0; font-size: 15px; color: #9db0a5">each thread, a now she tied</p>
</div>
</div>
<div style="display: flex; flex-direction: column; gap: 16px; min-height: 0">
<section class="k" style="height: 396px">
<h2 style="color: #ff6f4f">Her now</h2>
<p class="s">where she is, of 440, with six numbers round her</p>
<svg viewBox="-170 -140 340 280" role="img" aria-label="A large diamond pointing the way she is heading, with 220 in its middle and the numbers 222, 221, 220, 219, 218 and 20 round it" style="width: 100%; height: 256px">
<g transform="rotate(14)"><path d="M0,-90 L72,0 L0,90 L-72,0 Z" fill="#0c1411" stroke="#e9efe9" stroke-width="3" stroke-linejoin="round"/><path d="M0,-90 L20.4,-64.5 L-20.4,-64.5 Z" fill="#ff6f4f"/></g>
<text x="0" y="4" text-anchor="middle" dominant-baseline="middle" fill="#ffffff" style="font: 600 54px Spectral, Georgia, serif">220</text>
<g fill="#e9efe9" text-anchor="middle" dominant-baseline="middle" style="font: 600 24px Inter, system-ui, sans-serif"><text x="112" y="-118">222</text><text x="84" y="-78">221</text><text x="-112" y="-58">220</text><text x="-84" y="82">219</text><text x="-112" y="120">218</text><text x="112" y="60">20</text></g>
</svg>
<p style="margin: 0; font-size: 17px; text-align: center">now 220 of 440 · Sticky spiral</p>
</section>
<section class="k" style="flex-grow: 1">
<h2 style="color: #ff6f4f">The living text</h2>
<p class="s">her next, and the naming of her now</p>
<div style="display: flex; flex-direction: column; gap: 8px; margin-top: 4px">
<div style="display: flex; justify-content: space-between; gap: 16px; font-size: 20px; line-height: 1.3; color: #cfd9d2"><span>On her one prior’s radius</span><b style="color: #ffffff; white-space: nowrap">is not</b></div>
<div style="display: flex; justify-content: space-between; gap: 16px; font-size: 20px; line-height: 1.3; color: #cfd9d2"><span>A place ahead, at this lap</span><b style="color: #ffffff">is</b></div>
<p style="margin: 2px 0 0; font: 600 27px/1.2 Spectral, Georgia, serif; color: #ffffff">On, the same way: she ties there.</p>
</div>
<div style="height: 1px; background: #23342c; margin: 6px 0 2px"></div>
<div style="display: flex; align-items: baseline; gap: 14px"><b style="font-size: 32px; line-height: 1">220</b><span style="font-size: 20px; color: #9db0a5">2² · 5 · 11 · even, next</span></div>
<p style="margin: 0; font-size: 21px; font-weight: 500; line-height: 1.3">12-next-co-same-existing, sixteen up 13</p>
<p style="margin: 0; font-size: 15px; color: #9db0a5">The eight rows open on a touch.</p>
</section>
</div>
</div>
<div style="padding: 6px 40px 0; display: flex; flex-direction: column; gap: 6px; min-height: 0">
<div style="display: flex; align-items: baseline; gap: 14px">
<h2 style="margin: 0; font: 600 24px/1.15 Spectral, Georgia, serif; color: #f6e7ad">Her score</h2>
<p style="margin: 0; font-size: 15px; color: #9db0a5; flex-grow: 1">each tie sounds its row: now across, pitch up · her now and its far side with 440 are one note at 220</p>
<div style="display: flex; gap: 8px"><button class="g" type="button">Play</button><button class="g" type="button">Pace</button><button class="g" type="button">View</button></div>
</div>
<svg viewBox="0 0 1840 88" role="img" aria-label="Her score for the rows 0 to 440: the pitch of each now rising to the right, the pitch of its far side falling, the two crossing at 220 where a line marks her now" style="width: 1840px; height: 88px; display: block">
<g stroke="#e9efe9" stroke-opacity=".16" stroke-width="1"><path d="M0,{Y(110)} H1840 M0,{Y(220)} H1840 M0,{Y(440)} H1840" fill="none"/></g>
<path d="{far_d}" fill="none" stroke="#8fd0e6" stroke-opacity=".75" stroke-width="1.6" stroke-linejoin="round"/>
<path d="{now_d}" fill="none" stroke="#f6e7ad" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M{X(220)},2 V86" stroke="#ff6f4f" stroke-width="2.5"/><circle cx="{X(220)}" cy="{Y(220)}" r="6" fill="#ff6f4f"/>
<g fill="#cfd9d2" stroke="#0c1411" stroke-width="5" paint-order="stroke" style="font: 600 13px Inter, system-ui, sans-serif" text-anchor="end"><text x="1836" y="{Y(440) + 12}">440</text><text x="1836" y="{Y(220) - 5}">220</text><text x="1836" y="{Y(110) - 5}">110</text></g>
</svg>
<div style="display: flex; gap: 6px">{segs}</div>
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
open('/home/claude/zones/canvas/project/Free.dc.html', 'w', encoding='utf-8').write(html)
print(len(html), 'characters;', 'now path', len(now_d), 'far path', len(far_d))
