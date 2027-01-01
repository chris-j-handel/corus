# Her telling said with the score: how moved she is at each thing sets the movement of her pitch, its height, her pace, her loudness and the pause before.
# usage: scored.py <model> <voices> <clips.json> <score.json> <out dir>
import sys, os, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
model, voices, clipsf, scoref, out = sys.argv[1:6]; os.makedirs(out, exist_ok=True); k = Kokoro(model, voices); sr = 24000
clips = json.load(open(clipsf, encoding='utf-8')); SC = json.load(open(scoref))['units']
st = lambda n: k.get_voice_style(n).astype(np.float32)
lively, level = ['af_kore', 'af_sarah', 'bf_lily', 'bf_alice', 'af_sky'], ['bf_emma', 'af_nicole', 'bf_isabella', 'af_river', 'af_bella']
d = np.mean([st(v) for v in lively], 0) - np.mean([st(v) for v in level], 0); K, A_ = st('af_kore'), st('af_aoede'); C = .5 * K + .5 * A_
def style(beta, h):      # her timbre stays the centre of Kore and Aoede; her pitch height moves between the two, and its movement along the lively direction
    s = C.copy(); s[..., 128:] = (1 - h) * K[..., 128:] + h * A_[..., 128:] + beta * d[..., 128:]; return s
def params(cid, scored=True):
    q, kind = cid.split('_'); a, w = SC[int(q)]
    if not scored: return dict(A=0, W=0, beta=0.0, h=.5, pace=.95, gain=0.0, lead=0.0)
    if kind == 't': A, W, pm, lead = -0.3, 0, 1.0, .05
    elif kind in ('s0', 's'): A, W, pm, lead = .55 * a - .15, 0, 1.04, 0
    elif kind == 'n2': A, W, pm, lead = a - .15, 0, 1.0, 0
    elif kind == 'a1': A, W, pm, lead = .6 * a + .30, 0, 1.02, 0
    elif kind == 'a2': A, W, pm, lead = .6 * a + .45, 0, 1.0, .12
    else: A, W, pm, lead = a, w, 1.0, 0
    A = float(np.clip(A, -1, 1.15)); beta = .15 + .95 * A + (.25 * W if A > 0 else 0); h = float(np.clip(.5 + .35 * A, .1, .9))
    pace = .95 * (1 + (.09 if A > 0 else .12) * A) * pm * (1 - .06 * W); gain = 1.8 * A + 1.0 * W * (1 if A > 0 else -.5); lead += .30 * W
    return dict(A=round(A, 2), W=W, beta=round(beta, 2), h=round(h, 2), pace=round(pace, 3), gain=round(gain, 1), lead=round(lead, 2))
def say(cid, scored=True, text=None):
    p = params(cid, scored) if text is None else dict(A=0, W=0, beta=0.0, h=.5, pace=.95, gain=0.0, lead=0.0)
    a, _ = k.create(text or clips[cid], voice=style(p['beta'], p['h']).astype(np.float32), speed=p['pace'], lang='en-us', sentence_pause=.40, clause_pause=.13); s = np.asarray(a, dtype=np.float32)
    e = np.abs(s); thr = max(1e-4, e.max() * .012); idx = np.where(e > thr)[0]; s = s[max(0, idx[0] - int(.04 * sr)):idx[-1] + int(.07 * sr)].copy(); f = int(.008 * sr); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    v = s[np.abs(s) > thr]; s = s * (10 ** ((-22 + p['gain']) / 20) / float(np.sqrt((v * v).mean()))); s = s * min(1.0, 10 ** (-1.0 / 20) / float(np.abs(s).max())); return s, p
def build(name, passages, scored=True, label=None):
    parts = []; man = []; t = 0.0
    def add(x): 
        nonlocal t; parts.append(x); t += len(x) / sr
    if label: s, _ = say('0_n', text=label); add(s); add(np.zeros(int(.7 * sr), dtype=np.float32))
    for P in passages:
        for i, cid in enumerate(P):
            kind = cid.split('_')[1]; s, p = say(cid, scored); br = 0 if i == 0 else .40 + (.18 if kind[0] == 'n' else .14 if kind == 'a1' else 0) + p['lead']
            add(np.zeros(int(br * sr), dtype=np.float32)); man.append(dict(id=cid, start=round(t, 3), end=round(t + len(s) / sr, 3), words=len(clips[cid].split()), **p)); add(s)
        add(np.zeros(int(2.4 * sr), dtype=np.float32))
    x = np.concatenate(parts); sf.write(os.path.join(out, name + '.wav'), x, sr, subtype='PCM_16'); json.dump(man, open(os.path.join(out, name + '.json'), 'w')); print(name, round(len(x) / sr, 1), 's,', len(man), 'sentences'); return x
TELL = [['0_n0', '1_a1', '2_a2'], ['2_s0', '3_n', '4_a1', '5_a2'], ['5_s0', '6_s', '7_n', '8_a1', '9_a2'], ['9_s0', '10_n', '11_a1', '12_a2'], ['12_s0', '13_n', '14_a1', '15_a2'], ['15_s0', '16_s', '17_n', '18_a1', '19_a2'], ['19_s0', '20_s', '21_n', '22_a1', '23_a2'], ['23_s0', '23_t', '24_n']]
TWO = [['9_s0', '11_n', '12_a1', '15_a2'], ['17_s0', '18_n', '19_a1', '20_a2']]
what = sys.argv[6] if len(sys.argv) > 6 else 'all'
if what in ('all', 'two'):
    a = build('two_level', TWO, False, 'First, level.'); b = build('two_scored', TWO, True, 'Now, with the score.'); sf.write(os.path.join(out, 'level_then_scored.wav'), np.concatenate([a, b]), sr, subtype='PCM_16')
if what in ('all', 'tell'): build('telling_scored', TELL, True)
if what == 'film':      # each sentence she can say, as a file of its own, with the pause before an arrival at its head
    import time; fd = os.path.join(out, 'film'); os.makedirs(fd, exist_ok=True); t0 = time.time(); made = 0; P = {}
    for cid in clips:
        p = os.path.join(fd, cid + '.wav'); P[cid] = params(cid)
        if os.path.exists(p): continue
        s, pr = say(cid); s = np.concatenate([np.zeros(int(pr['lead'] * sr), dtype=np.float32), s]); sf.write(p + '.part.wav', s, sr, subtype='PCM_16'); os.replace(p + '.part.wav', p); made += 1
    json.dump(P, open(os.path.join(out, 'film_params.json'), 'w')); print(json.dumps({'made': made, 'took_s': round(time.time() - t0, 1)}))
if what == 'extra':      # her introduction and her closing, in the same voice, each with its own place in the score
    X = {'i0': ("I am a garden cross spider with natural intelligence.", .25, .4, 0), 'i1': ("Today, the Natural Intelligence Living Expedition is sharing my method of webbing an intelligent food aiming surface.", .35, 0, 0),
         'c0': ("I hope explaining my journey today has been helpful.", .05, .3, 0), 'c1': ("I am an ordinary garden spider and all of us know how to do what I showed you today.", .2, 0, 0), 'c2': ("I wonder why this amazes humans?", .45, .5, .25)}
    fd = os.path.join(out, 'extra'); os.makedirs(fd, exist_ok=True)
    for cid, (txt, A, W, lead) in X.items():
        beta = .15 + .95 * A + (.25 * W if A > 0 else 0); h = float(np.clip(.5 + .35 * A, .1, .9)); pace = .95 * (1 + .09 * A) * (1 - .06 * W); gain = 1.8 * A + 1.0 * W
        a, _ = k.create(txt, voice=style(beta, h).astype(np.float32), speed=pace, lang='en-us', sentence_pause=.40, clause_pause=.13); s = np.asarray(a, dtype=np.float32)
        e = np.abs(s); thr = max(1e-4, e.max() * .012); idx = np.where(e > thr)[0]; s = s[max(0, idx[0] - int(.04 * sr)):idx[-1] + int(.07 * sr)].copy(); f = int(.008 * sr); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
        v = s[np.abs(s) > thr]; s = s * (10 ** ((-22 + gain) / 20) / float(np.sqrt((v * v).mean()))); s = s * min(1.0, 10 ** (-1.0 / 20) / float(np.abs(s).max()))
        s = np.concatenate([np.zeros(int((lead + .30 * W) * sr), dtype=np.float32), s]); sf.write(os.path.join(fd, cid + '.wav'), s, sr, subtype='PCM_16'); print(cid, round(len(s) / sr, 2), 's', '| words/s', round(len(txt.split()) / (len(s) / sr), 2))
